# WK7 Llama — Activity Timeline and Hours Invested

## Summary

- Date: **July 29, 2026**
- Session start: approximately **7:03 AM PDT**
- Timeline captured through: **12:35 PM PDT**
- Total wall-clock investment: approximately **5 hours 32 minutes**

This is elapsed session time, not a claim of continuous hands-on typing. It includes time spent waiting for model downloads, local inference, LoRA training, n8n executions, troubleshooting, and DeepEval API calls.

## Activity timeline

| Activity | Start | Finish | Elapsed | Evidence and confidence |
|---|---:|---:|---:|---|
| Review updated guide, confirm Mac hardware, choose Llama approach | 7:03 AM | 7:14 AM | 11 min | Screenshot filenames; high confidence |
| Hugging Face account, gated-model access request, token setup | 7:14 AM | 7:26 AM | 12 min | Screenshot sequence from 7:14–7:25; high confidence |
| Prepare local environment and download/verify Llama model | 7:26 AM | 8:38 AM | 1 hr 12 min | Download completion marker at 8:37:56; high confidence |
| Install and configure ngrok | 8:38 AM | 8:52 AM | 14 min | Screenshot sequence from 8:46–8:51; medium confidence for start |
| Connect local Llama endpoint to n8n and troubleshoot model routing | 8:52 AM | 9:18 AM | 26 min | n8n screenshots from 9:01–9:18; medium confidence for start |
| Run and capture baseline F1–F8 outputs | 9:18 AM | 9:54 AM | 36 min | n8n screenshots and saved baseline notes from 9:40–9:53; high confidence |
| Run baseline DeepEval and document results | 9:54 AM | 10:07 AM | 13 min | Baseline DeepEval result timestamp at 10:07; high confidence |
| Prepare training data, train both LoRA adapters, validate adapters | 10:07 AM | 11:08 AM | 1 hr 1 min | Insight adapter at 10:46, classifier adapter at 11:06, training note at 11:08; high confidence |
| Switch n8n to fine-tuned adapters and debug the classifier-to-writer handoff | 11:08 AM | 11:49 AM | 41 min | Flow documentation at 11:15 and subsequent prompt/model testing; medium confidence |
| Run and capture post-fine-tuning F1–F8 | 11:49 AM | 12:09 PM | 20 min | Individual post-fine-tuning notes from 11:49–12:09; high confidence |
| Run post-fine-tuning DeepEval and create comparison | 12:09 PM | 12:14 PM | 5 min | Evaluation completed at 12:12; comparison note at 12:13; high confidence |
| Review guide requirements and consolidate documentation | 12:14 PM | 12:35 PM | 21 min | Final evaluation review and activity-log creation; high confidence |

## Time by work category

| Category | Approximate time |
|---|---:|
| Guide, account, and access setup | 23 min |
| Environment, model download, and ngrok | 1 hr 26 min |
| n8n integration and initial troubleshooting | 26 min |
| Baseline execution and evaluation | 49 min |
| Fine-tuning and adapter validation | 1 hr 1 min |
| Fine-tuned integration and handoff debugging | 41 min |
| Post-fine-tuning execution and evaluation | 25 min |
| Documentation and final review | 21 min |
| **Total** | **5 hr 32 min** |

## Major machine-wait activities

The following elapsed times include substantial automated waiting:

- Downloading and verifying the approximately 4.2 GB model
- Running local Llama inference for two n8n agents
- Training the classifier and insight-writer LoRA adapters
- Running the GPT-4o DeepEval judge before and after fine-tuning

## Deliverables produced during the session

- Local Llama 3.1 8B Instruct 4-bit model
- Two fine-tuned LoRA adapters
- n8n two-agent workflow connected to the local models
- Eight baseline outputs
- Baseline DeepEval results
- Eight post-fine-tuning outputs
- Post-fine-tuning DeepEval results and comparison
- Training-results note
- Fine-tuning flow explanation
- This activity and effort log

## Accuracy note

Times backed by generated files or named screenshots are reliable to within roughly one or two minutes. A few phase boundaries are inferred because work flowed directly from one activity into the next; those rows are marked as medium confidence.

