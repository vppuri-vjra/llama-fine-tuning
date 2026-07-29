# WK7 - Llama: Understanding the Fine-Tuning Flow

## What we built

The exercise converts raw user feedback into an engineering ticket using two specialized AI roles:

```text
Raw user feedback
        ↓
Feedback Classifier
        ↓
Structured classification
        ↓
Engineering Insight Writer
        ↓
Structured engineering ticket
```

We use the same Llama 3.1 8B base model for both roles, but each role has its own small LoRA adapter.

## Base model versus adapter

The 4-bit base model is approximately 4.2 GB and contains about 8 billion parameters.

LoRA does not retrain all 8 billion parameters. It adds and trains a small set of weights:

```text
Llama 3.1 8B base model
          +
Small role-specific LoRA adapter
          =
Specialized model behavior
```

Only approximately `0.131%` of the model parameters were trainable:

```text
10.486 million trainable parameters
out of
8.03 billion total parameters
```

Each final adapter is approximately 40 MB. This is why LoRA is practical on a MacBook: the same base model can be reused with multiple small specializations.

## Why we trained two adapters

The two n8n agents perform different tasks.

| Adapter | Input | Learned output |
|---|---|---|
| Classifier | Raw user feedback | Category, severity, system, platform, sentiment, key phrases, reproduction hints, missing context |
| Insight Writer | Original feedback plus classifier output | Complete engineering insight with title, summary, affected components, investigation checklist, data gaps, and priority |

Using separate adapters prevents one model call from having to learn both tasks at the same time.

## Training example: classifier

Simplified example from F7:

### Input

```text
Meh. It's fine I guess.
```

### Desired classifier answer

```text
CATEGORY: UNCLEAR
SEVERITY: LOW
AFFECTED_SYSTEM: UNKNOWN
PLATFORM: UNKNOWN
ENVIRONMENT: NOT_PROVIDED
SENTIMENT: NEUTRAL
KEY_PHRASES: ["fine I guess"]
REPRODUCTION_HINTS: [None. No issue or behavior described.]
MISSING_TECHNICAL_CONTEXT: [No system, feature, platform, or issue identified.]
```

During training, the model repeatedly compares its predicted next tokens with this desired answer. The LoRA weights are adjusted to make the desired sequence more likely.

The system and user parts of the conversation were masked from the training loss. This means the learning signal focused on producing the assistant answer rather than memorizing the prompt text.

## Training example: insight writer

The writer receives both the original feedback and the classification:

```text
Original feedback:
Meh. It's fine I guess.

Classification:
CATEGORY: UNCLEAR
SEVERITY: LOW
AFFECTED_SYSTEM: UNKNOWN
...
```

Its desired answer teaches the complete engineering format:

```text
=== ENGINEERING INSIGHT ===
TITLE: Indifferent feedback - no engineering signal
TICKET_TYPE: INVESTIGATION_NEEDED
SEVERITY: LOW

TECHNICAL SUMMARY: Insufficient feedback for engineering action...

AFFECTED COMPONENTS:
- System: UNKNOWN
- Platform: UNKNOWN
- Environment: NOT_PROVIDED

...

PRIORITY RECOMMENDATION: P4-LOW
```

This teaches the writer that vague feedback should remain low priority and should not be converted into an invented technical problem.

## Complete exercise flow

### Stage 1: Establish the baseline

```text
F1-F8
  ↓
Base Llama classifier
  ↓
Base Llama insight writer
  ↓
Save all eight outputs
  ↓
DeepEval using GPT-4o as judge
```

Baseline result:

```text
6 of 8 cases passed
Overall pass rate: 75%
```

F7 and F8 failed vague-feedback handling.

### Stage 2: Prepare the training data

The instructor supplied:

```text
training_data_classifier.jsonl
training_data_insight.jsonl
```

Each file contains 15 conversations:

```json
{
  "messages": [
    {"role": "system", "content": "..."},
    {"role": "user", "content": "..."},
    {"role": "assistant", "content": "...desired answer..."}
  ]
}
```

For the classroom demonstration:

- All 15 examples were used for training.
- Three duplicated examples were used only to monitor validation loss.
- These monitoring examples are not a genuine holdout set.

### Stage 3: Train the classifier adapter

```text
Base Llama
    +
15 classifier examples
    +
n8n classifier system prompt
    ↓
classifier-n8n LoRA adapter
```

Final monitoring results:

```text
Iterations: 60
Training loss: 0.085
Validation loss: 0.013
Adapter size: approximately 40 MB
```

### Stage 4: Train the insight-writer adapter

```text
Base Llama
    +
15 engineering-insight examples
    ↓
insight LoRA adapter
```

Training used:

```text
60 initial iterations
+ 30 continuation iterations
```

The short continuation was added because the first sanity check stopped before producing the priority section.

Final monitoring result:

```text
Validation loss: 0.042
Adapter size: approximately 40 MB
```

### Stage 5: Test the adapters locally

F7 was used as a sanity check.

Before fine-tuning:

```text
Classifier severity: MEDIUM
Writer priority: P3-MEDIUM
```

After fine-tuning:

```text
Classifier:
CATEGORY: UNCLEAR
SEVERITY: LOW

Writer:
TICKET_TYPE: INVESTIGATION_NEEDED
PRIORITY_RECOMMENDATION: P4-LOW
```

This is the behavior the training examples were intended to teach.

### Stage 6: Serve both adapters

Two local MLX services are used:

```text
Port 8006 → Base Llama + classifier-n8n adapter
Port 8007 → Base Llama + insight adapter
```

A compatibility adapter exposes friendly model aliases:

```text
classifier-llama → classifier service
insight-llama    → insight-writer service
```

ngrok exposes the compatibility adapter so hosted n8n can call the local Mac.

### Stage 7: Post-fine-tuning evaluation

```text
F1-F8
  ↓
Fine-tuned classifier adapter
  ↓
Fine-tuned insight adapter
  ↓
Save new outputs
  ↓
DeepEval with the same metrics, judge, threshold, and aliases
  ↓
Compare baseline versus fine-tuned results
```

Using the same evaluation settings makes the comparison fair.

## The prompt-alignment lesson

The supplied training examples used a shorter classifier system prompt than n8n.

The first adapter learned the examples, but when it received the longer n8n prompt it classified F7 incorrectly as:

```text
USABILITY_COMPLAINT
```

We retrained a separate classifier adapter using the exact n8n system prompt. It then returned:

```text
UNCLEAR
```

The lesson is:

> A fine-tuned model should be trained with instructions that closely match the instructions used during inference.

Low training loss alone does not guarantee correct production behavior.

## The n8n handoff lesson

The Insight Writer must receive:

1. The original feedback.
2. The classifier output.

The required handoff is:

```text
Original feedback: <chat input>

Classification:
<Feedback Classifier output>
```

If only the original chat input is passed, the specialized writer cannot reliably use the classification. This likely contributed to the baseline F8 response asking for the feedback again.

## Important evaluation limitation

F1-F8 are present in the supplied training data. The classroom post-training comparison therefore measures how well the model learned these known examples.

It does not prove that the model generalizes to new feedback.

A stronger follow-up evaluation should use:

```text
F9-F16 unseen holdout cases
```

Those cases must never be included in training.

## Where the files are stored

```text
Base model:
week7-llama-work/models/llama-3.1-8b-instruct-4bit

Classifier adapter:
week7-llama-work/adapters/classifier-n8n

Insight-writer adapter:
week7-llama-work/adapters/insight

Prepared training data:
week7-llama-work/training

Training and evaluation notes:
Obsidian Vault/IK project/WK7 - Llama - Fine Tuning
```

