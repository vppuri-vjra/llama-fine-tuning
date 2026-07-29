# Llama 3.1 8B — Feedback-to-Engineering-Insight Fine-Tuning

Interview Kickstart AI PM/TPM Program — Week 7 Fine-Tuning exercise, run locally on
Apple Silicon with **Meta Llama 3.1 8B Instruct** instead of the course's default
OpenAI path (see the companion [gpt-fine-tuning](https://github.com/vppuri-vjra/gpt-fine-tuning)
repo for that variant).

## Objective

Run a two-agent n8n workflow — **Feedback Classifier → Engineering Insight Writer**
— entirely on a local Llama 3.1 8B Instruct model, establish a baseline, fine-tune
two small LoRA adapters (one per agent role), and compare before/after behavior
using DeepEval with `gpt-4o` as the judge.

```text
Raw user feedback
      ↓
Feedback Classifier   (category, severity, system, platform, sentiment, ...)
      ↓
Engineering Insight Writer   (title, summary, affected components, priority, ...)
```

## Business problem

When the base model (`meta-llama/Llama-3.1-8B-Instruct`) receives vague feedback
like *"This app is garbage"*, it tends to invent technical details — fabricated
system names, made-up reproduction steps, imaginary root causes. This is
hallucination: the model generates a confident, professional-looking engineering
ticket from nothing.

Fine-tuning is meant to teach each agent the correct behavior instead: the
Classifier should flag vague feedback as `UNCLEAR` with `AFFECTED_SYSTEM: UNKNOWN`,
and the Insight Writer should output "Insufficient feedback for engineering
action" and recommend reaching out to the user rather than fabricating a ticket.
The training data reflects this directly — 10 detailed examples with grounded
outputs, plus 5 corrected vague-feedback examples that teach the "insufficient
data" response. See `docs/fine_tuning_demo_guide.pdf` (the course-provided demo
guide) for the full assignment brief.

## Environment

| Item | Configuration |
|---|---|
| Computer | Apple Silicon Mac |
| Base model | `meta-llama/Llama-3.1-8B-Instruct` |
| Local model build | `mlx-community/Llama-3.1-8B-Instruct-4bit` (~4.2 GB) |
| Local runtime | MLX-LM |
| Workflow | n8n (`workflows/Llama - Week - 7 Fine Tuning n8n.json`) |
| Evaluation | DeepEval 4.1.4, judge = `gpt-4o` |
| Public tunnel | ngrok |

n8n talks to the local model through a small FastAPI compatibility adapter
(`scripts/n8n_model_adapter.py`) that exposes the two fine-tuned services under
friendly aliases (`classifier-llama`, `insight-llama`) and relays streamed Chat
Completions responses so n8n's LLM nodes work unmodified.

## Fine-tuning approach

LoRA adapters were trained locally with MLX-LM — one per agent role, so a single
8B base model can be reused with two small specializations instead of retraining
the whole network per task.

| Item | Configuration |
|---|---|
| Method | LoRA, rank 8, scale 20 |
| Trainable parameters | 10.486M of 8.03B total (**0.131%**) |
| Training examples | 15 per adapter (instructor-supplied) |
| Batch size | 1 |
| Max sequence length | 1,024 |
| Learning rate | `1e-5` |
| Trainable layers | 16 |
| Prompt loss | Masked (only the assistant answer is trained on) |
| Adapter size | ~40 MB each |

**Classifier adapter** — 60 iterations, final validation loss 0.013 (from 1.413
initial). Two versions exist: `adapters/classifier` was trained on the
instructor's shorter system prompt and adapters/classifier-n8n was retrained with
the exact n8n `Feedback Classifier` system prompt after the first version behaved
differently at inference time (see *Key lesson* below).

**Insight-writer adapter** — 60 iterations + a 30-iteration continuation (the
first pass stopped before the priority section), final validation loss 0.042.

## Key lesson: training prompts must match inference prompts

The first classifier adapter memorized the training examples perfectly but
misclassified live n8n input, because the training data used a shorter system
prompt than the one n8n actually sends. Retraining with the exact n8n prompt
fixed it. **Low training loss does not guarantee correct production behavior if
the training and inference prompts diverge.**

## Results — baseline vs. post-fine-tuning (DeepEval, judge = gpt-4o)

| Metric | Baseline | Post-fine-tuning | Change |
|---|---:|---:|---:|
| Overall test-case pass rate (8 cases) | 75% (6/8) | 75% (6/8) | No change |
| Detailed (F1–F4) Engineering Groundedness | 0.79 | 0.75 | −0.04 |
| Detailed (F1–F4) Engineering Usefulness | 0.95 | 0.86 | −0.09 |
| Detailed (F1–F4) Answer Relevancy | 0.94 | 0.93 | −0.01 |
| Vague (F5–F8) Vague Feedback Handling | 0.56 | 0.57 | +0.01 |
| Vague (F5–F8) Answer Relevancy | 0.68 | 0.76 | +0.08 |

Fine-tuning **did not raise the overall pass rate** in this run. It fixed the
exact F8 pattern the training data taught (`INVESTIGATION_NEEDED`, `P4-LOW`,
no invented context) almost perfectly, but F5/F6 — different negative phrasings
the training set didn't cover — still failed with `P1-CRITICAL` and invented
reproduction detail. With only 15 training examples per adapter, the model
learned the specific examples shown, not the general "don't invent detail on
vague feedback" rule.

### Important evaluation limitation

F1–F8 are present in the instructor-supplied training data, so this comparison
measures how well the model learned known examples — **not** whether it
generalizes to unseen feedback. A stronger follow-up would add an F9–F16 holdout
set that is never included in training.

## Repository layout

```text
scripts/     Apple Silicon-compatible Python scripts (download, prepare data,
             train/serve via the adapter, evaluate baseline + post-fine-tuning)
training/    MLX-LM LoRA training configs (classifier-config.yaml, insight-config.yaml)
data/        Instructor-supplied training data (15 examples per adapter, JSONL)
adapters/    LoRA adapter configs (adapter_config.json only — the ~40MB
             adapters.safetensors weight files are excluded from version control)
workflows/   The n8n workflow JSON (two-agent classifier → writer pipeline)
docs/        Course-provided demo guide (business problem, file manifest, setup steps)
results/     Raw DeepEval post-fine-tuning terminal output + model download state
notes/       Full working notes: exercise setup, baseline runs (F1–F8),
             baseline DeepEval results, LoRA training results, post-fine-tuning
             runs (F1–F8), post-fine-tuning DeepEval results, the fine-tuning
             flow explainer, activity/time log, and references
assets/      n8n execution screenshots for each baseline case (F1–F8)
```

## Reproducing this

1. Request Hugging Face access to `meta-llama/Llama-3.1-8B-Instruct` and set
   `HF_TOKEN` in `.env` (copy `.env.example`).
2. `scripts/validate_environment.py` then `scripts/download_model_parallel.py`
   to pull the 4-bit MLX build.
3. `scripts/prepare_mlx_training_data.py` to convert the instructor JSONL into
   MLX-LM's expected training/validation layout.
4. Train both adapters with `mlx_lm.lora --config training/classifier-config.yaml`
   and `--config training/insight-config.yaml`.
5. `scripts/smoke_test_adapters.py` for a quick local sanity check.
6. Serve both adapters and expose them via `scripts/n8n_model_adapter.py` +
   ngrok, import `workflows/Llama - Week - 7 Fine Tuning n8n.json` into n8n.
7. `scripts/evaluate_llama_baseline.py` / `scripts/evaluate_llama_post_finetuning.py`
   to reproduce the DeepEval comparison (requires `OPENAI_API_KEY` for the
   `gpt-4o` judge).

## Time invested

Approximately **5 hours 32 minutes** end to end — see
`notes/WK7 - Llama - Activity Timeline and Hours Invested.md` for the full
breakdown (setup, model download, n8n integration, baseline, LoRA training,
fine-tuned integration, post-fine-tuning evaluation, documentation).
