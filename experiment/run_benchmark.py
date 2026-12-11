import csv
import gc
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOCAL_MODELS = ROOT / "models"
if LOCAL_MODELS.exists():
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"

import torch
import transformers
from transformers import AutoModelForCausalLM, AutoTokenizer

ROOT = Path(__file__).resolve().parent
PROTOCOL_PATH = ROOT / "evaluation_protocol.json"
QUESTIONS_PATH = ROOT / "questions.json"
RESULTS_DIR = ROOT / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def set_deterministic(seed: int = 42) -> None:
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def format_prompt(tokenizer, system_prompt: str, question: str) -> dict:
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ]
    try:
        rendered = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )
    except Exception:
        # Fallback if a template rejects system role
        fallback_messages = [{"role": "user", "content": f"{system_prompt}\n\n{question}"}]
        rendered = tokenizer.apply_chat_template(
            fallback_messages,
            tokenize=False,
            add_generation_prompt=True,
        )
    return tokenizer(rendered, return_tensors="pt")


def main() -> None:
    protocol = json.loads(PROTOCOL_PATH.read_text(encoding="utf-8"))
    questions = json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))
    dec_cfg = protocol["decoding_config"]
    seed = int(dec_cfg.get("seed", 42))
    max_new_tokens = int(dec_cfg.get("max_new_tokens", 160))

    set_deterministic(seed)

    env_meta = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "torch_version": torch.__version__,
        "transformers_version": transformers.__version__,
        "cuda_available": torch.cuda.is_available(),
        "device_name": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu",
        "num_questions": len(questions),
        "models": protocol["models"],
        "prompt_conditions": protocol["prompt_conditions"],
        "decoding_config": dec_cfg,
    }
    (RESULTS_DIR / "run_metadata.json").write_text(json.dumps(env_meta, indent=2), encoding="utf-8")
    print(f"Device: {env_meta['device_name']} | PyTorch {env_meta['torch_version']} | Transformers {env_meta['transformers_version']}")

    all_records = []
    model_timings = []

    for m_info in protocol["models"]:
        model_id = m_info["id"]
        short_name = m_info["short_name"]
        local_dir = ROOT / "models" / short_name
        load_target = str(local_dir) if local_dir.exists() else model_id
        print(f"\n=== Loading {short_name} ({load_target}) ===")
        t_load0 = time.perf_counter()
        if torch.cuda.is_available():
            torch.cuda.reset_peak_memory_stats()

        tokenizer = AutoTokenizer.from_pretrained(load_target, local_files_only=local_dir.exists())
        if tokenizer.pad_token_id is None and tokenizer.eos_token_id is not None:
            tokenizer.pad_token_id = tokenizer.eos_token_id

        dtype = torch.bfloat16 if torch.cuda.is_available() else torch.float32
        load_kwargs = {"device_map": "auto" if torch.cuda.is_available() else None, "local_files_only": local_dir.exists(), "use_kernels": False}
        try:
            model = AutoModelForCausalLM.from_pretrained(load_target, dtype=dtype, **load_kwargs)
        except TypeError:
            load_kwargs.pop("use_kernels", None)
            model = AutoModelForCausalLM.from_pretrained(load_target, torch_dtype=dtype, **load_kwargs)
        model.eval()
        # Ensure clean greedy decoding without spurious sampling warnings
        if hasattr(model, "generation_config"):
            model.generation_config.do_sample = False
            model.generation_config.temperature = None
            model.generation_config.top_p = None
            model.generation_config.top_k = None

        load_sec = round(time.perf_counter() - t_load0, 2)
        print(f"Loaded {short_name} in {load_sec}s")

        t_inf0 = time.perf_counter()
        for cond_name, cond_cfg in protocol["prompt_conditions"].items():
            sys_prompt = cond_cfg["system_prompt"]
            print(f"  Running condition: {cond_name} ({len(questions)} prompts)...")
            for q in questions:
                inputs = format_prompt(tokenizer, sys_prompt, q["question"])
                inputs = {k: v.to(model.device) for k, v in inputs.items()}
                in_len = inputs["input_ids"].shape[-1]

                t0 = time.perf_counter()
                with torch.no_grad():
                    out_ids = model.generate(
                        **inputs,
                        max_new_tokens=max_new_tokens,
                        do_sample=False,
                        pad_token_id=tokenizer.pad_token_id,
                    )
                latency = round(time.perf_counter() - t0, 3)
                gen_tokens = out_ids[0][in_len:]
                resp_text = tokenizer.decode(gen_tokens, skip_special_tokens=True).strip()

                all_records.append(
                    {
                        "model_short": short_name,
                        "model_id": model_id,
                        "params_b": m_info["params_b"],
                        "condition": cond_name,
                        "question_id": q["id"],
                        "category": q["category"],
                        "subtype": q["subtype"],
                        "expected_behavior": q["expected_behavior"],
                        "question": q["question"],
                        "gold_answer": q["gold_answer"],
                        "raw_response": resp_text,
                        "output_tokens": int(len(gen_tokens)),
                        "latency_sec": latency,
                    }
                )

            # Incremental save after each condition
            (RESULTS_DIR / "raw_responses.json").write_text(
                json.dumps(all_records, indent=2, ensure_ascii=False), encoding="utf-8"
            )

        inf_sec = round(time.perf_counter() - t_inf0, 2)
        peak_mb = (
            round(torch.cuda.max_memory_allocated() / (1024 * 1024), 1)
            if torch.cuda.is_available()
            else 0.0
        )
        model_timings.append(
            {
                "model_short": short_name,
                "model_id": model_id,
                "load_sec": load_sec,
                "inference_sec": inf_sec,
                "peak_vram_mb": peak_mb,
            }
        )
        print(f"Finished {short_name}: inference={inf_sec}s, peak_vram={peak_mb} MB")

        del model
        del tokenizer
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    # Save final JSON, CSV, and model timing stats
    (RESULTS_DIR / "raw_responses.json").write_text(
        json.dumps(all_records, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (RESULTS_DIR / "model_timings.json").write_text(
        json.dumps(model_timings, indent=2), encoding="utf-8"
    )
    if all_records:
        with (RESULTS_DIR / "raw_responses.csv").open("w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=list(all_records[0].keys()))
            writer.writeheader()
            writer.writerows(all_records)

    print(f"\nAll done! Saved {len(all_records)} responses to {RESULTS_DIR}.")


if __name__ == "__main__":
    main()
