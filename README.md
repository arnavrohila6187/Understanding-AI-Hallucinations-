# Understanding AI Hallucinations: Causes, Types, Impacts, and Mitigation Strategies – A Concise Review

Reproducibility repository for the CML 2027 (Springer LNNS / `svproc`) conference paper and pre-registered lightweight LLM hallucination & abstention benchmark.

## Repository Structure

- `paper/` — Overleaf-ready Springer `svproc` LaTeX manuscript (`Paper.tex`, `ref.bib`, `svproc.cls`, `Figures/*.pdf`)
- `experiment/` — Pre-registered benchmark (`evaluation_protocol.json`, `questions.json`, `run_benchmark.py`, `requirements.txt`, `README_COLAB.md`)
  - `experiment/TEST_QUESTION.md` — Categorized master list of all 50 prompts with expected answers
  - `experiment/TEST_QUESTION_Qwen2.5-1.5B.md`, `TEST_QUESTION_SmolLM2-1.7B.md`, `TEST_QUESTION_OLMo2-1B.md` — Per-model raw responses, audit notes, and probable hallucination causes
  - `experiment/results/` — Archived deterministic raw generations (`raw_responses.*`), audited labels (`labeled_responses.*`), computed metrics (`summary_metrics.json`), `run_metadata.json`, and `model_timings.json`
- `notes/` — Literature extraction index, verified bibliography notes, and raw response audit logs
- `.licenses/` — arXiv API Terms of Use notice (`literature_search_arxiv_LICENSE.txt`)

## Reproducing the Benchmark

```bash
pip install -r experiment/requirements.txt
python experiment/run_benchmark.py
```

The script evaluates `Qwen/Qwen2.5-1.5B-Instruct` (1.54B), `HuggingFaceTB/SmolLM2-1.7B-Instruct` (1.71B), and `allenai/OLMo-2-0425-1B-Instruct` (1.48B) in `bfloat16` with greedy decoding (`do_sample=False`, `max_new_tokens=160`, `seed=42`) across `baseline` and `abstention_incentivized` system prompts.
