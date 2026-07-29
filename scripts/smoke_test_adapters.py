"""Run a two-stage local sanity check of the trained LoRA adapters."""

import json
import sys
from pathlib import Path

from mlx_lm import generate, load
from mlx_lm.sample_utils import make_sampler


ROOT = Path(__file__).resolve().parents[1]
MODEL = str(ROOT / "models" / "llama-3.1-8b-instruct-4bit")


def n8n_system_prompt(node_name: str) -> str:
    workflow = json.loads((ROOT / "original" / "Fine Tuning n8n.json").read_text())
    node = next(node for node in workflow["nodes"] if node["name"] == node_name)
    return node["parameters"]["options"]["systemMessage"].removeprefix("=")


def run_adapter(adapter: str, system: str, user: str, max_tokens: int) -> str:
    model, tokenizer = load(MODEL, adapter_path=str(ROOT / "adapters" / adapter))
    prompt = tokenizer.apply_chat_template(
        [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        tokenize=False,
        add_generation_prompt=True,
    )
    return generate(
        model,
        tokenizer,
        prompt=prompt,
        max_tokens=max_tokens,
        sampler=make_sampler(temp=0),
        verbose=False,
    )


feedback = " ".join(sys.argv[1:]) or "Meh. It's fine I guess."
classifier_system = n8n_system_prompt("Feedback Classifier")
classification = run_adapter(
    "classifier-n8n",
    classifier_system,
    feedback,
    max_tokens=300,
)

insight_system = n8n_system_prompt("Engineering Insight Writer")
insight_input = f"Original feedback: {feedback}\n\nClassification:\n{classification}"
insight = run_adapter(
    "insight",
    insight_system,
    insight_input,
    max_tokens=700,
)

print("=== CLASSIFIER ADAPTER ===")
print(classification)
print("\n=== INSIGHT ADAPTER ===")
print(insight)
