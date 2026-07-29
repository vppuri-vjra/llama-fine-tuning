# WK7 - Llama LoRA Training Results

## Status

Both specialized Llama 3.1 8B Instruct LoRA adapters were trained locally on the Apple Silicon Mac and passed an end-to-end sanity check.

## Training approach

| Item | Configuration |
|---|---|
| Base model | Llama 3.1 8B Instruct, MLX 4-bit |
| Fine-tuning method | LoRA |
| Trainable parameters | 10.486M of 8.03B (`0.131%`) |
| Training examples | 15 per adapter |
| Monitoring validation examples | 3 duplicated classroom examples |
| Batch size | 1 |
| Maximum sequence length | 1,024 |
| Learning rate | `1e-5` |
| Trainable layers | 16 |
| Prompt loss | Masked |
| Peak memory | Approximately 6.1 GB |

The three validation examples are duplicates used only to monitor whether the classroom run is learning. They are not a genuine holdout set.

## Classifier adapter

The first classifier run used the shorter system instruction stored in the supplied training data. It learned the examples but did not behave consistently when tested with the longer n8n system prompt.

A second classifier adapter was therefore trained with every example aligned to the exact n8n `Feedback Classifier` system prompt.

| Measurement | Result |
|---|---:|
| Iterations | 60 |
| Initial validation loss | 1.413 |
| Final validation loss | 0.013 |
| Final training loss | 0.085 |
| Peak memory | 6.067 GB |
| Adapter size | Approximately 40 MB |

Final adapter:

```text
adapters/classifier-n8n/adapters.safetensors
```

The original short-prompt adapter was preserved at:

```text
adapters/classifier/adapters.safetensors
```

## Insight-writer adapter

The insight adapter was trained for 60 iterations, then continued for a targeted 30-iteration pass after the first sanity check stopped before the priority section.

| Measurement | Result |
|---|---:|
| Initial run | 60 iterations |
| Continuation | 30 iterations |
| Initial validation loss | 2.396 |
| Validation loss after initial run | 0.083 |
| Final continuation validation loss | 0.042 |
| Final continuation training loss | 0.130 |
| Peak memory | Approximately 6.0 GB |
| Adapter size | Approximately 40 MB |

Final adapter:

```text
adapters/insight/adapters.safetensors
```

## Prompt-alignment finding

The instructor training datasets use shorter system prompts than the n8n agents. The first local test showed that an adapter can memorize the examples yet still change behavior when inference instructions differ.

The classifier training data was therefore aligned to the exact n8n system prompt. This improved the F7 sanity check from an incorrect `USABILITY_COMPLAINT` to the desired `UNCLEAR`.

This demonstrates an important fine-tuning principle:

> Training prompts and production inference prompts should match as closely as possible.

## Final local sanity check

Input:

```text
Meh. It's fine I guess.
```

Classifier result:

```text
CATEGORY: UNCLEAR
SEVERITY: LOW
AFFECTED_SYSTEM: UNKNOWN
PLATFORM: UNKNOWN
ENVIRONMENT: NOT_PROVIDED
SENTIMENT: NEUTRAL
```

Insight-writer result:

```text
TICKET_TYPE: INVESTIGATION_NEEDED
SEVERITY: LOW
PRIORITY_RECOMMENDATION: P4-LOW
```

The writer also returned the complete required structure, used unknown values, avoided inventing a technical issue, and recommended reaching out to the user.

## Next step

Run two local MLX inference services:

1. Classifier service using `classifier-n8n`
2. Insight-writer service using `insight`

The shared compatibility adapter will expose them to n8n using separate model aliases.

