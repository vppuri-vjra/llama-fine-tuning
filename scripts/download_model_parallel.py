from __future__ import annotations

import concurrent.futures
import hashlib
import json
import os
import threading
import time
from pathlib import Path

import requests
from dotenv import load_dotenv
from huggingface_hub import HfApi


ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models" / "llama-3.1-8b-instruct-4bit"
DOWNLOAD_DIR = MODEL_DIR / ".cache" / "huggingface" / "download"
FINAL_FILE = MODEL_DIR / "model.safetensors"
STATE_FILE = DOWNLOAD_DIR / "parallel-download-state.json"
URL = (
    "https://huggingface.co/mlx-community/"
    "Llama-3.1-8B-Instruct-4bit/resolve/main/model.safetensors"
)
CHUNK_SIZE = 32 * 1024 * 1024
WORKERS = 16
MAX_RETRIES = 6


def probe(token: str) -> tuple[int, str]:
    model_info = HfApi(token=token).model_info(
        "mlx-community/Llama-3.1-8B-Instruct-4bit",
        files_metadata=True,
    )
    model_file = next(
        sibling
        for sibling in model_info.siblings
        if sibling.rfilename == "model.safetensors"
    )
    if model_file.lfs is None:
        raise RuntimeError("The Hub did not return authoritative LFS metadata")

    response = requests.get(
        URL,
        headers={
            "Authorization": f"Bearer {token}",
            "Range": "bytes=0-0",
        },
        allow_redirects=True,
        timeout=60,
    )
    response.raise_for_status()
    if response.status_code != 206:
        raise RuntimeError(f"Server does not support ranges: {response.status_code}")
    content_range = response.headers.get("Content-Range", "")
    total_size = int(content_range.rsplit("/", 1)[1])
    if total_size != model_file.lfs.size:
        raise RuntimeError("Range endpoint size does not match Hub LFS metadata")
    return total_size, model_file.lfs.sha256


def locate_partial_file() -> Path:
    candidates = list(DOWNLOAD_DIR.glob("*.incomplete"))
    if len(candidates) != 1:
        raise RuntimeError(
            f"Expected one partial safetensors file, found {len(candidates)}"
        )
    return candidates[0]


def save_state(state: dict) -> None:
    temporary = STATE_FILE.with_suffix(".tmp")
    temporary.write_text(json.dumps(state, indent=2), encoding="utf-8")
    os.replace(temporary, STATE_FILE)


def download_range(
    token: str,
    file_descriptor: int,
    start: int,
    end: int,
) -> tuple[int, int]:
    expected_length = end - start + 1
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(
                URL,
                headers={
                    "Authorization": f"Bearer {token}",
                    "Range": f"bytes={start}-{end}",
                },
                allow_redirects=True,
                timeout=180,
            )
            if response.status_code != 206:
                raise RuntimeError(f"Unexpected HTTP status {response.status_code}")
            content_range = response.headers.get("Content-Range", "")
            if not content_range.startswith(f"bytes {start}-{end}/"):
                raise RuntimeError(f"Unexpected Content-Range: {content_range}")
            if len(response.content) != expected_length:
                raise RuntimeError(
                    f"Expected {expected_length} bytes, received {len(response.content)}"
                )
            os.pwrite(file_descriptor, response.content, start)
            return start, end
        except Exception:
            if attempt == MAX_RETRIES:
                raise
            time.sleep(min(2**attempt, 20))
    raise AssertionError("unreachable")


def calculate_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(16 * 1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    load_dotenv(ROOT / ".env")
    token = os.getenv("HF_TOKEN", "").strip()
    if not token:
        raise RuntimeError("HF_TOKEN is missing from .env")

    total_size, expected_sha256 = probe(token)
    partial_file = locate_partial_file()

    if STATE_FILE.exists():
        state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        if (
            state.get("total_size") != total_size
            or state.get("sha256") != expected_sha256
            or state.get("partial_file") != partial_file.name
        ):
            raise RuntimeError("Saved download state does not match the remote file")
    else:
        existing_prefix = partial_file.stat().st_size
        if existing_prefix <= 0 or existing_prefix >= total_size:
            raise RuntimeError(f"Unexpected existing partial size: {existing_prefix}")
        state = {
            "total_size": total_size,
            "sha256": expected_sha256,
            "partial_file": partial_file.name,
            "existing_prefix": existing_prefix,
            "completed": [],
        }
        save_state(state)

    completed = {tuple(item) for item in state["completed"]}
    existing_prefix = int(state["existing_prefix"])
    ranges = []
    cursor = existing_prefix
    while cursor < total_size:
        end = min(cursor + CHUNK_SIZE - 1, total_size - 1)
        if (cursor, end) not in completed:
            ranges.append((cursor, end))
        cursor = end + 1

    with partial_file.open("r+b") as handle:
        handle.truncate(total_size)

    state_lock = threading.Lock()
    downloaded_bytes = sum(end - start + 1 for start, end in completed)
    remaining_bytes = total_size - existing_prefix
    print(
        f"Existing verified prefix: {existing_prefix / 1024**3:.2f} GiB\n"
        f"Remaining: {remaining_bytes / 1024**3:.2f} GiB in {len(ranges)} ranges"
    )

    file_descriptor = os.open(partial_file, os.O_RDWR)
    started_at = time.time()
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as executor:
            futures = {
                executor.submit(
                    download_range, token, file_descriptor, start, end
                ): (start, end)
                for start, end in ranges
            }
            for future in concurrent.futures.as_completed(futures):
                start, end = future.result()
                with state_lock:
                    completed.add((start, end))
                    downloaded_bytes += end - start + 1
                    state["completed"] = sorted([list(item) for item in completed])
                    save_state(state)
                    elapsed = max(time.time() - started_at, 0.001)
                    percentage = (
                        (existing_prefix + downloaded_bytes) / total_size * 100
                    )
                    rate = downloaded_bytes / elapsed / 1024**2
                    print(f"{percentage:5.1f}% complete - {rate:.1f} MiB/s")
    finally:
        os.close(file_descriptor)

    actual_sha256 = calculate_sha256(partial_file)
    if actual_sha256 != expected_sha256:
        raise RuntimeError(
            "SHA-256 mismatch; the partial file was retained for diagnosis"
        )

    os.replace(partial_file, FINAL_FILE)
    STATE_FILE.unlink(missing_ok=True)
    print(f"Verified model saved to: {FINAL_FILE}")


if __name__ == "__main__":
    main()
