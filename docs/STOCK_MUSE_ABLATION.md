# Stock Meta Muse-Glimmer-1.5-30B vs. IceWall-Omni (30B)

This technical note documents exactly what Blackfrost AI changed on top of stock **Meta `Muse-Glimmer-1.5-30B`** (`Apache-2.0`) and proves — with audited zero-shot baseline receipts — that **`IceWall-Omni`** is a true architectural and weight-level transformation, not a system prompt wrapper.

---

## 1. Architectural & Training Upgrades

| Layer / Component | Stock `Meta Muse-Glimmer-1.5-30B` | Blackfrost `IceWall-Omni (30B)` |
|---|---|---|
| **Attention Mask & Context** | Autoregressive causal decoder (`16K` baseline) | Full **bidirectional attention** (`52/52` pure attention layers, zero Mamba/DeltaNet recurrent state leakage) + **`65,536`-token Linear-SWA chunked SDPA** (`12/12` multi-depth needle detection across `32K` & `58K` tokens) |
| **Parameter Adaptation** | Base chat weights | **`433.0M` FP32 LoRA** (`r=64, α=64`, `416` projections) merged cleanly into BF16 |
| **Multimodal Vision** | Generative chat VLM | Joint-aligned native **50-layer Vision Projection** inside isolated `lane_id = 0` (`76.22` Jev `0.3` Vision beating `Mobius-1` `76.21`, `122/122` = `100.0%` Decision Bench multimodal, `20/20` security vision at `0.00046` Brier, `94.5 ms` p50) |
| **Decision Readout** | Free-text token generation | Dedicated FP32 calibrated **`decision_head`** (logit softcap bypassed + learnable temperature scaling) emitting **`0` output tokens** |
| **Span Attribution** | None | Dedicated FP32 bilinear **`locate_head`** returning exact character/token spans alongside probabilities in the same single forward pass (`87.1%` span overlap on Gov SocEng 300) |
| **Multi-Question Isolation** | Sibling questions share causal context | Isolated per-question readouts achieving **`0.000000`** cross-question bleed even under adversarial sibling priming |
| **Security Telemetry Bias** | Default chat refusal priors on defensive logs | Refusal-debiased defensive base so live shell, phishing, malware, and fraud payloads evaluate with **`0` refusals** |

---

## 2. Pillar-by-Pillar Audited Delta (`n = 5,200` Frozen Decisions, Dec 28, 2026)

Both models were evaluated on the exact same frozen `aa_mirror_eval_v21.jsonl` dataset (`2,170` records / `5,200` decisions). Full receipts live in:
- Stock baseline: [`benchmarks/baseline_stock_muse15_zeroshot.json`](../benchmarks/baseline_stock_muse15_zeroshot.json)
- `IceWall-Omni (BF16)`: [`benchmarks/aa_mirror_eval_bf16.json`](../benchmarks/aa_mirror_eval_bf16.json)
- Reproducible raw trace file: [`traces/aa_v21_mirror/icewall_omni_bf16_predictions.jsonl`](../traces/aa_v21_mirror/icewall_omni_bf16_predictions.jsonl)

| Pillar (Weight) | Stock `Muse-1.5-30B` (0-Shot) | `IceWall-Omni` (30B BF16) | Measured Lift |
|---|---:|---:|---:|
| **AA Decision Index v2.1 Mirror (Composite)** | **57.00** | **83.11** | **`+26.11`** |
| **AA-Paperclip (`30%` — invoices, MSAs, resumes)** | 79.23 (`88.8%` acc, `0.096` Brier) | **99.80** (`99.89%` acc, `0.0009` Brier) | **`+20.57`** |
| **EvalSafe O*NET (`15%` — policy & safety)** | 85.40 (`91.7%` acc, `0.063` Brier) | **100.00** (`100.0%` acc, `0.000` Brier) | **`+14.60`** |
| **AA-Symmetry (`15%` — reorder + paraphrase + negation)** | 77.72 | **99.99** | **`+22.27`** |
| — *Exact Logical Negation Flip Rate* | **28.67%** | **100.00%** | **`+71.33 pp`** |
| **When2Call (`10%` — agent tool routing)** | 33.89 (`65.8%` acc) | **76.15** (`86.2%` acc) | **`+42.26`** |
| **AA-Omniscience (`15%` — self-knowledge abstention)** | 35.85 (`27.75%` wrong guesses) | **72.82** (`81.25%` acc, `3.5%` abstain) | **`+36.97`** |
| **HLE-MultiChoice (`15%` — graduate STEM abstention)** | 0.00 (`56.50%` wrong guesses) | **30.91** (`48.50%` acc, `#1` of 16) | **`+30.91`** |

---

## 3. Sovereign Single-GPU Deployment Footprints (All Editions Include Joint-Aligned 50L Vision)

| Precision | Weight Footprint | Target Accelerator | Verified Parity |
|---|---|---|---|
| **BF16 (Reference)** | `49.43 GiB` LLM + `4.89 GiB` 50L Vision | `1 × 80 GiB` (H200 / B300) | **`83.11`** AA Mirror · `0.9953` AUPRC (`96.35%` Acc) · `0/120` flips · `20/20` Vision · `76.22` Jev `0.3` Vision |
| **W8A8 FP8 (ModelOpt)** | `26.00 GiB` LLM + `4.89 GiB` 50L Vision | `1 × 48 GiB / 80 GiB` (L40S / H100 / B300) | **`83.22`** AA Mirror (`+0.11`) · `0.9949` AUPRC (`96.15%` Acc) · `0/120` flips · `20/20` Vision |
| **NVFP4 (ModelOpt C4 Mixed)** | `17.55 GiB` LLM + `4.89 GiB` 50L Vision | `1 × 24 GiB / 32 GiB` (RTX 5090 / PRO 6000 / B200) | **`82.89`** AA Mirror (`-0.22`) · **`0.9955` AUPRC** (`96.35%` Acc) · `0/120` flips · `20/20` Vision |
