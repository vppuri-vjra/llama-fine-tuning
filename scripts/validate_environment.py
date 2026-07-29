from __future__ import annotations

import json
import os
import platform
from pathlib import Path

from dotenv import load_dotenv


ROOT = Path(__file__).resolve().parents[1]
DATASETS = (
    ROOT / "data" / "training_data_classifier.jsonl",
    ROOT / "data" / "training_data_insight.jsonl",
)


def validate_dataset(path: Path) -> int:
    count = 0
    with path.open(encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            if not raw_line.strip():
                continue
            record = json.loads(raw_line)
            messages = record.get("messages")
            if not isinstance(messages, list) or len(messages) != 3:
                raise ValueError(
                    f"{path.name}:{line_number} must contain exactly 3 messages"
                )
            roles = [message.get("role") for message in messages]
            if roles != ["system", "user", "assistant"]:
                raise ValueError(
                    f"{path.name}:{line_number} has unexpected roles: {roles}"
                )
            if any(not str(message.get("content", "")).strip() for message in messages):
                raise ValueError(
                    f"{path.name}:{line_number} contains an empty message"
                )
            count += 1
    return count


def main() -> None:
    load_dotenv(ROOT / ".env")

    print(f"Architecture: {platform.machine()}")
    print(f"Python: {platform.python_version()}")

    if platform.machine() != "arm64":
        raise RuntimeError("MLX-LM requires an Apple Silicon arm64 environment")

    import mlx.core as mx

    print(f"MLX device: {mx.default_device()}")

    for dataset in DATASETS:
        count = validate_dataset(dataset)
        print(f"{dataset.name}: {count} valid examples")

    print(
        "HF token configured:",
        "yes" if os.getenv("HF_TOKEN") else "no (add it privately to .env)",
    )
    print(
        "OpenAI key configured:",
        "yes" if os.getenv("OPENAI_API_KEY") else "no (needed later for DeepEval)",
    )
    print("Environment validation complete.")


if __name__ == "__main__":
    main()
