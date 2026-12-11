# Reproducible Hallucination & Abstention Benchmark (CML 2027)

This directory contains the pre-registered empirical evaluation comparing three open-weight, Apache-2.0 instruction-tuned language models (`Qwen/Qwen2.5-3B-Instruct`, `HuggingFaceTB/SmolLM2-1.7B-Instruct`, and `allenai/OLMo-2-0425-1B-Instruct`) on 50 pre-registered prompts under two prompting regimes (`baseline` and `abstention_incentivized`).

## Files
- `evaluation_protocol.json`: Locked decoding configuration, model list, prompting templates, and outcome labeling rubric created prior to running inference.
- `questions.json`: 50 balanced prompts (25 verifiable answerable items + 25 unanswerable/false-premise/fabricated-citation traps across General Factuality, Abstention Probes, Healthcare, and Education/Citations).
- `run_benchmark.py`: Deterministic (`do_sample=False`, seed=42) evaluation script runnable on an 8 GB local GPU or free Google Colab T4 GPU.
- `results/`: Saved raw outputs (`raw_responses.json`, `raw_responses.csv`), environment metadata (`run_metadata.json`), model timings (`model_timings.json`), and human-audited/rule-verified labels.

## Running on Free Google Colab (T4 GPU)
```bash
pip install -r requirements.txt
python run_benchmark.py
```
