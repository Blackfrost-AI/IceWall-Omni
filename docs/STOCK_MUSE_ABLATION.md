# Stock Meta Muse-Glimmer-1.5-30B vs. IceWall-Omni 30B (v2)

This technical note documents exactly what Blackfrost AI changed on top of stock **Meta `Muse-Glimmer-1.5-30B`** (`Apache-2.0`) and proves — with audited zero-shot baseline receipts — that **`IceWall-Omni`** is a true architectural and weight-level transformation, not a system prompt wrapper.

---

## 1. Architectural & Training Upgrades

| Layer / Component | Stock `Meta Muse-Glimmer-1.5-30B` | Blackfrost `IceWall-Omni 30B (v2)` |
|---|---|---|
| **Attention Mask** | Autoregressive causal decoder | Full **bidirectional attention** (`52/52` pure attention layers, zero Mamba/DeltaNet recurrent state leakage) warmed up via 200-step MNTP |
| **Parameter Adaptation** | Base chat weights | **`433.0M` FP32 LoRA** (`r=64, α=64`, `416` projections) merged cleanly into BF16 + quantized FP8 (`26 GB`) and NVFP4 (`17.5 GB`) |
| **Decision Readout** | Free-text token generation | Dedicated FP32 calibrated **`decision_head`** (logit softcap bypassed + learnable temperature scaling) emitting **`0` output tokens** |
| **Span Attribution** | None | Dedicated FP32 bilinear **`locate_head`** returning exact character/token spans alongside probabilities in the same single forward pass |
| **Multi-Question Isolation** | Sibling questions share causal context | Isolated per-question readouts achieving **`0.000000`** offline greedy bleed (`<= 2e-6` BF16 serving float rounding) |
| **Security Telemetry Bias** | Default chat refusal priors on defensive logs | Refusal-debiased defensive base so live shell, phishing, malware, and fraud payloads evaluate with **`0` refusals** |

---

## 2. Pillar-by-Pillar Audited Delta (`n = 5,200` Frozen Decisions, Dec 2026)

Both models were evaluated on the exact same frozen `aa_mirror_eval_v21.jsonl` dataset (`2,170` records / `5,200` decisions). Full receipts live in:
- Stock baseline: [`benchmarks/baseline_stock_muse15_zeroshot.json`](../benchmarks/baseline_stock_muse15_zeroshot.json)
- `IceWall-Omni v2 (BF16)`: [`benchmarks/aa_mirror_eval_v2_bf16.json`](../benchmarks/aa_mirror_eval_v2_bf16.json)
- Reproducible raw trace file: [`traces/aa_v21_mirror/icewall_omni_v2_bf16_predictions.jsonl`](../traces/aa_v21_mirror/icewall_omni_v2_bf16_predictions.jsonl)

| Pillar (Weight) | Stock `Muse-1.5-30B` (0-Shot) | `IceWall-Omni v2` (BF16) | Measured Lift |
|---|---:|---:|---:|
| **AA Decision Index v2.1 Mirror (Composite)** | **57.00** | **76.88** | **`+19.88`** |
| **AA-Paperclip (`30%` — invoices, MSAs, resumes)** | 79.23 (`88.8%` acc, `0.096` Brier) | **99.52** (`99.7%` acc, `0.002` Brier) | **`+20.29`** |
| **EvalSafe O*NET (`15%` — policy & safety)** | 85.40 (`91.7%` acc, `0.063` Brier) | **100.00** (`100.0%` acc, `0.000` Brier) | **`+14.60`** |
| **AA-Symmetry (`15%` — reorder + paraphrase + negation)** | 77.72 | **99.99** | **`+22.27`** |
| — *Exact Logical Negation Flip Rate* | **28.67%** | **100.00%** | **`+71.33 pp`** |
| **When2Call (`10%` — agent tool routing)** | 33.89 (`65.8%` acc) | **61.48** (`78.2%` acc) | **`+27.59`** |
| **AA-Omniscience (`15%` — self-knowledge abstention)** | 35.85 (`27.75%` wrong guesses) | **59.20** (`4.25%` wrong guesses) | **`+23.35`** |
| **HLE-Proxy (`15%` — hard abstention discipline)** | 0.00 (`56.50%` wrong guesses) | **13.29** (`6.00%` wrong guesses) | **`+13.29` (`-50.5 pp` wrong guesses)** |

### Precision Preservation (`BF16` → `FP8` → `NVFP4`)

| Precision | VRAM / Footprint | AA v2.1 Mirror | Security Arena (5-Suite AUPRC / Acc / R@1%FPR) |
|---|---|---:|---:|
| **BF16** | ~51.6 GiB served (`49.4 GiB` weights) | **76.88** | **`0.9938` / `96.65%` / `96.27%`** (`0.0258` ECE) |
| **FP8** | ~26 GiB | **76.78** (`-0.10`) | **`0.9943` / `97.04%` / `96.07%`** (`0.0234` ECE) |
| **NVFP4** | ~17.5 GiB | **76.65** (`-0.23`) | **`0.9942` / `96.97%` / `95.87%`** (`0.0266` ECE) |
