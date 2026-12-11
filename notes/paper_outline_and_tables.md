# Paper Outline & Verified Comparison Tables (Target: 10–11 Pages, Springer `svproc` LNNS)

**Working Title:** Understanding AI Hallucinations: Causes, Types, Impacts, and Mitigation Strategies – A Concise Review and Lightweight Empirical Benchmark  
**Target Venue:** CML 2027 (Springer LNNS, `svproc.cls`, 10–12 pages, <20% similarity)

## Section Architecture (Aligned 1:1 with Requested Progression)
1. **Introduction** (~0.8 page)
   - Motivation: rapid adoption of LLMs in healthcare, education, and research synthesis despite persistent confabulation.
   - Scope & Contributions: (i) synthesis of 38+ predominantly 2023–2026 peer-reviewed and open-access studies; (ii) unified Definition → Causes → Types → Impacts → Detection → Mitigation → Open Challenges narrative; (iii) comparative matrices of detection/mitigation techniques and domain risks; (iv) transparent, pre-registered 3-model / 50-prompt empirical benchmark evaluating hallucination vs. calibrated abstention in lightweight open-weight LLMs (1.5B–3.1B) runnable on free Colab GPUs.
2. **Definitions and Conceptual Boundaries** (~0.7 page)
   - Origins in clinical psychology vs. NLG formalization (Ji et al. 2023; Huang et al. 2025).
   - Distinction from related failure modes: creative fiction, benign stylistic paraphrasing, malicious adversarial toxicity, and systematic *confabulation* (Farquhar et al. 2024).
   - Reference to industry/educational framings (IBM 2025; OpenAI 2025; GeeksforGeeks 2025).
3. **Root Causes Across the AI Lifecycle** (~1.5 pages)
   - **3.1 Statistical & Computability Limits:** Xu et al. (2024), Banerjee et al. (2024), Kalai & Vempala (2024), Kalai et al. (2025 IIV + binary grading incentives).
   - **3.2 Pretraining Corpora & Knowledge Boundaries:** Imitative falsehoods, social biases, long-tail sparsity, temporal staleness, copyright exclusions (Huang et al. 2025).
   - **3.3 Post-Training Alignment, Sycophancy, & Mechanistic Circuits:** New-knowledge SFT inducing hallucinations (Gekhman et al. 2024), RLHF preference bias toward sycophancy (Sharma et al. 2024), latent truth-output dissonance (Orgad et al. 2025), and sparse pre-trained over-compliance circuits (<0.1% FFN *H-Neurons*, Gao et al. 2025).
   - **3.4 Decoding Dynamics & Reasoning-Model Failures:** Exposure bias, stochastic sampling tail errors, softmax bottleneck, Reversal Curse, *Flaw Repetition* and *Think-Answer Mismatch* in LRMs (Yao et al. 2025), constraint-feature hallucination (Heyman & Zylberberg 2025), and RLVR abstention degradation (Kirichenko et al. 2025).
   - **Figure 1:** End-to-end taxonomy & lifecycle causal flow (vector diagram generated cleanly via matplotlib/TikZ).
4. **Types and Manifestations of Hallucinations** (~0.9 page)
   - Intrinsic vs. Extrinsic (Ji et al. 2023).
   - Factuality Hallucinations (entity/relation contradiction, unverifiability, overclaim) vs. Faithfulness Hallucinations (instruction, context, and logical inconsistency) (Huang et al. 2025; Zhang et al. 2025).
   - Bibliographic/Citation Fabrication (Walters & Wilder 2023; Chelli et al. 2024) and Multimodal Visual Hallucinations (Bai et al. 2024).
   - **Table 1:** Unified Taxonomy of AI Hallucination Types with Concrete Examples and Primary Triggers.
5. **High-Stakes Domain Impacts: Healthcare, Education, and Legal Synthesis** (~1.3 pages)
   - **5.1 Healthcare & Clinical Decision Support:** Asgari et al. (2025, 1.47% sentence hallucination rate but 44% major clinical risk; 3.45% omission rate), Hager et al. (2024, 2,400 MIMIC-IV cases worse than clinicians), Pal et al. (2023 Med-HALT), Pandit et al. (2025 MedHallu, 0.625 F1 on hard hallucinations; 53.7% in Psychiatry).
   - **5.2 Education, Academic Integrity, & Literature Review Automation:** Kasneci et al. (2023), García-López et al. (2025), García-López & Trujillo-Liñán (2025), Walters & Wilder (2023: 55% GPT-3.5 / 18% GPT-4 fabricated citations), Chelli et al. (2024: 28.6–91.4% reference hallucination), Adel & Alani (2025: 40–65% time savings vs. 4.6% precision floor and up to 91% hallucination, proposing SRPF).
   - **5.3 Cross-Domain Contrast (Legal Precedents):** Dahl et al. (2024: 58–88% hallucination on federal court cases, contra-factual compliance).
   - **Table 2:** Summary of Empirical Hallucination Findings Across Healthcare, Education/Research, and Legal Domains.
6. **Detection and Mitigation Strategies** (~1.6 pages)
   - **6.1 Detection Methods & Benchmarks:** Black-box consistency (SelfCheckGPT, Semantic Entropy), atomic/search-augmented verification (FActScore, SAFE), internal-state probing (INSIDE/EigenScore, Orgad et al., H-Neurons), and benchmarks (HaluEval, SimpleQA, AbstentionBench, MedHallu).
   - **6.2 Mitigation Paradigms:** Retrieval grounding (RAG survey, Self-RAG, CRAG) & RAG failure modes (noisy context, knowledge conflict, lost-in-the-middle, AI-generated web feedback loops); training-free decoding (DoLa, CAD, ITI, CoVe); alignment & behavioral calibration (FactTune/DPO, Idk-tuning, Calibration-tuning, Abstention frameworks; Tonmoy et al. 2024; Wen et al. 2025).
   - **Table 3:** Comparative Matrix of Representative Detection and Mitigation Approaches (5–6 popular methods: SelfCheckGPT, Semantic Entropy, FActScore/SAFE, Self-RAG/CRAG, DoLa/CAD, Behavioral Calibration/Abstention).
7. **Empirical Benchmark on Lightweight Open-Weight Models** (~2.0 pages)
   - **7.1 Pre-Registered Experimental Setup:** 3 Apache-2.0 models (Qwen2.5-3B-Instruct, SmolLM2-1.7B-Instruct, OLMo-2-0425-1B-Instruct), 50 pre-registered prompts (25 answerable, 25 unanswerable/false-premise/citation traps), greedy decoding (`do_sample=False`, `max_new_tokens=160`), Baseline vs. Abstention-Incentivized prompts, transparent AI-tool disclosure per CML 2027 guidelines.
   - **7.2 Quantitative Findings & Trade-Offs:** **Table 4** + **Figure 2** (Hallucination vs. Calibrated Refusal vs. Over-Abstention across models and prompt conditions) + **Figure 3** (Category-level breakdown across Factuality, Abstention Traps, Healthcare, and Education/Citations).
   - **7.3 Qualitative Error & Refusal Analysis:** Verbatim examples showing premise acceptance, fabricated citations, calibrated refusals, and over-abstention failures.
8. **Open Challenges and Study Limitations** (~1.0 page)
   - **8.1 Open Challenges:** Delineating parametric knowledge boundaries; resolving the reasoning-vs-abstention paradox; countering AI-generated corpus contamination in RAG; reforming binary benchmark incentives (Kalai et al. 2025); balancing H-Neuron/activation edits against helpfulness; multilingual & multimodal equity.
   - **8.2 Limitations of This Study & Literature Base:** Honest account of our benchmark scale (1B–3B models, 50 curated English prompts, zero-shot greedy decoding without external RAG) and recurring gaps across the cited literature (LLM-as-a-Judge subjectivity, English-centric benchmarks, dataset leakage, high cost of multi-sample detectors).
9. **Conclusion** (~0.4 page)
   - Summary of evidence: hallucination is a structural product of probabilistic prediction, imperfect alignment, and binary evaluation incentives—requiring layered retrieval verification, abstention-aware training/prompting, and mandatory human oversight in healthcare and education.
10. **References** (~1.2 pages, ~38–42 references in Springer `plain` format)
