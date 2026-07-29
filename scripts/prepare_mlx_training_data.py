"""Prepare the instructor JSONL conversations for MLX-LM LoRA training."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data"
DESTINATION = ROOT / "training"
WORKFLOW = json.loads((ROOT / "original" / "Fine Tuning n8n.json").read_text())

DATASETS = {
    "classifier": (
        SOURCE / "training_data_classifier.jsonl",
        "Feedback Classifier",
    ),
    "insight": (
        SOURCE / "training_data_insight.jsonl",
        "Engineering Insight Writer",
    ),
}


def read_jsonl(path: Path) -> list[dict]:
    rows = []
    for line_number, line in enumerate(path.read_text().splitlines(), start=1):
        if not line.strip():
            continue
        row = json.loads(line)
        roles = [message.get("role") for message in row.get("messages", [])]
        if roles != ["system", "user", "assistant"]:
            raise ValueError(f"{path.name}:{line_number} has roles {roles}")
        rows.append(row)
    return rows


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
    )


def n8n_system_prompt(node_name: str) -> str:
    node = next(node for node in WORKFLOW["nodes"] if node["name"] == node_name)
    return node["parameters"]["options"]["systemMessage"].removeprefix("=")


for name, (source_path, node_name) in DATASETS.items():
    examples = read_jsonl(source_path)
    if len(examples) != 15:
        raise ValueError(f"{source_path.name} contains {len(examples)} rows, expected 15")

    aligned_system_prompt = n8n_system_prompt(node_name)
    for example in examples:
        example["messages"][0]["content"] = aligned_system_prompt

    output_dir = DESTINATION / name

    # The course demonstration intentionally trains on all supplied examples.
    write_jsonl(output_dir / "train.jsonl", examples)

    # MLX-LM needs validation data to report validation loss. These three
    # monitoring rows are duplicated from training and are not a holdout set.
    write_jsonl(output_dir / "valid.jsonl", examples[-3:])

    print(
        f"{name}: train={len(examples)}, valid={3} "
        "(validation rows duplicated for classroom monitoring)"
    )
