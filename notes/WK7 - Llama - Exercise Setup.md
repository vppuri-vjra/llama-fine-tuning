# WK7 - Llama Fine-Tuning Exercise

## Objective

Run the Week 7 feedback-classification and engineering-insight workflow with Meta Llama 3.1 8B Instruct, establish a baseline, fine-tune the model, and compare the results.

## Local environment

| Item | Configuration |
|---|---|
| Computer | Apple Silicon Mac |
| Base model | `meta-llama/Llama-3.1-8B-Instruct` |
| Local model build | `mlx-community/Llama-3.1-8B-Instruct-4bit` |
| Local runtime | MLX-LM |
| Workflow | `Llama - Week - 7 Fine Tuning n8n` |
| Evaluation | DeepEval |
| Public tunnel | ngrok |

The 4-bit MLX model was selected because it represents the instructor's Llama 3.1 8B Instruct model in a format suitable for Apple Silicon.

## Model location

```text
/Users/vipin/.codex/.chatgpt-projects/g-p-6a0b40b74b04819180d20dffba9d6e04/week7-llama-work/models/llama-3.1-8b-instruct-4bit
```

The downloaded model occupies approximately 4.2 GB. The `models` directory can be removed after the exercise to reclaim the space.

## n8n connection

n8n connects through ngrok to a local OpenAI-compatible adapter. The adapter:

1. Presents `gpt-3.5-turbo` as a compatibility alias to n8n.
2. Replaces that alias with the local Llama model path.
3. Relays streamed Chat Completions responses correctly.

Both n8n LLM nodes use this model expression:

```text
{{ 'gpt-3.5-turbo' }}
```

Although the compatibility alias contains `gpt-3.5-turbo`, inference is performed locally by Llama 3.1 8B Instruct. No OpenAI model is used by these nodes.

## Connection issues resolved

| Issue | Cause | Resolution |
|---|---|---|
| `404 MODEL_NOT_FOUND` | n8n initially called the unsupported `/v1/responses` route | Used a legacy model alias to select Chat Completions |
| Hugging Face repository error for `gpt-3.5-turbo` | MLX treated the compatibility alias as a Hugging Face repository name | Added a local adapter that maps the alias to the downloaded Llama model |
| `terminated` | The adapter buffered a response that n8n expected to receive as a live stream | Changed the adapter to relay Server-Sent Events as they arrive |

## Current checkpoint

| Stage | Status |
|---|---|
| Prepare Apple Silicon environment | Complete |
| Obtain Hugging Face access | Complete |
| Download and verify Llama model | Complete |
| Start local Llama API | Complete |
| Configure ngrok | Complete |
| Import and configure n8n workflow | Complete |
| Confirm end-to-end n8n execution | Complete |
| Capture F1 baseline | Complete |
| Capture F2-F8 baselines | Next |
| Fine-tune Llama adapters | Pending |
| Run post-fine-tuning evaluation | Pending |

