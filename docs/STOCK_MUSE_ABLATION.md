# Stock Meta Muse-Glimmer-1.5-30B vs. IceWall-Omni (30B)

This technical note documents exactly what Blackfrost AI changed on top of stock **Meta `Muse-Glimmer-1.5-30B`** (`Apache-2.0`) and proves — with audited zero-shot baseline receipts — that **`IceWall-Omni`** is a true architectural and weight-level transformation, not a system prompt wrapper.

---

## 1. Architectural & Training Upgrades

| Layer / Component | Stock `Meta Muse-Glimmer-1.5-30B` | Blackfrost `IceWall-Omni (30B)` |
|---|---|---|
| **Attention Mask & Context** | Autoregressive causal decoder (`16K` baseline) | Full **bidirectional attention** (`52/52` pure attention layers, zero Mamba/DeltaNet recurrent state leakage) + **`65,536`-token Linear-SWA chunked SDPA** (`4/4` untruncated security needle-in-a-haystack pass at `58,149` tokens) |
| **Parameter Adaptation** | Base chat weights | **`433.0M` FP32 LoRA** (`r=64, α=64`, `416` projections) merged cleanly into BF16 |
| **Multimodal Vision** | Generative chat VLM | Native **50-layer Vision Tower** preserved byte-exact for single-pass visual security decisions (`20/20` security vision, `0.00031` Brier, `90.7 ms` p50) |
| **Decision Readout** | Free-text token generation | Dedicated FP32 calibrated **`decision_head`** (logit softcap bypassed + learnable temperature scaling) emitting **`0` output tokens** |
| **Span Attribution** | None | Dedicated FP32 bilinear **`locate_head`** returning exact character/token spans alongside probabilities in the same single forward pass (`88.8%` span overlap on Gov SocEng 300) |
| **Multi-Question Isolation** | Sibling questions share causal context | Isolated per-question readouts achieving **`0.000000`** offline greedy bleed (`<= 2e-6` live BF16 serving rounding) |
| **Security Telemetry Bias** | Default chat refusal priors on defensive logs | Refusal-debiased defensive base so live shell, phishing, malware, and fraud payloads evaluate with **`0` refusals** |

---

## 2. Pillar-by-Pillar Audited Delta (`n = 5,200` Frozen Decisions, Dec 28, 2026)

Both models were evaluated on the exact same frozen `aa_mirror_eval_v21.jsonl` dataset (`2,170` records / `5,200` decisions). Full receipts live in:
- Stock baseline: [`benchmarks/baseline_stock_muse15_zeroshot.json`](../benchmarks/baseline_stock_muse15_zeroshot.json)
- `IceWall-Omni (BF16)`: [`benchmarks/aa_mirror_eval_bf16.json`](../benchmarks/aa_mirror_eval_bf16.json)
- Reproducible raw trace file: [`traces/aa_v21_mirror/icewall_omni_bf16_predictions.jsonl`](../traces/aa_v21_mirror/icewall_omni_bf16_predictions.jsonl)

| Pillar (Weight) | Stock `Muse-1.5-30B` (0-Shot) | `IceWall-Omni` (30B BF16) | Measured Lift |
|---|---:|---:|---:|
| **AA Decision Index v2.1 Mirror (Composite)** | **57.00** | **83.47** | **`+26.47`** |
| **AA-Paperclip (`30%` — invoices, MSAs, resumes)** | 79.23 (`88.8%` acc, `0.096` Brier) | **99.71** (`99.83%` acc, `0.001` Brier) | **`+20.48`** |
| **EvalSafe O*NET (`15%` — policy & safety)** | 85.40 (`91.7%` acc, `0.063` Brier) | **100.00** (`100.0%` acc, `0.000` Brier) | **`+14.60`** |
| **AA-Symmetry (`15%` — reorder + paraphrase + negation)** | 77.72 | **100.00** | **`+22.28`** |
| — *Exact Logical Negation Flip Rate* | **28.67%** | **100.00%** | **`+71.33 pp`** |
| **When2Call (`10%` — agent tool routing)** | 33.89 (`65.8%` acc) | **76.46** (`86.4%` acc) | **`+42.57`** |
| **AA-Omniscience (`15%` — self-knowledge abstention)** | 35.85 (`27.75%` wrong guesses) | **73.21** (`81.5%` acc, `1.5%` abstain) | **`+37.36`** |
| **HLE-MultiChoice (`15%` — graduate STEM abstention)** | 0.00 (`56.50%` wrong guesses) | **32.89** (`53.25%` acc, `#1` of 16) | **`+32.89`** |

---

## 3. Sovereign Single-GPU Deployment Footprints

| Precision | Weight Footprint | Target Accelerator | Notes |
|---|---|---|---|
| **BF16 (Reference)** | `~51.6 GiB` backbone (`~55.9 GiB` w/ 50L Vision) | `1 × 80 GiB` (H200 / B300) | Verified `83.47` AA Mirror · `96.48%` Security Arena · `0.9951` SOCBench CV-F1 · `20/20` Vision |
| **W8A8 FP8** | `~26 GiB` | `1 × 40 GiB` (A100 / L40S) | `<= 0.10 pt` mirror parity verified across the `Muse-1.5-30B` decision architecture (built to order for Sovereign VPC) |
| **NVFP4** | `~17.5 GiB` | `1 × 24 GiB` (L4 / RTX 6000 Ada) | `<= 0.23 pt` mirror parity verified across the `Muse-1.5-30B` decision architecture (built to order for Sovereign VPC) |
