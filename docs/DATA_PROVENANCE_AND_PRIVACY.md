# Data Provenance, Customer Privacy & Honest Scope Disclosure

Blackfrost AI publishes benchmark scores alongside exact sample sizes, test dates, provenance rules, and known limits so independent engineers and enterprise reviewers can judge the evidence directly.

---

## 1. Zero Customer Data & Zero PII Guarantee

- **Zero live customer traces are included in this repository.** Every trace under `traces/` is either:
  1. Drawn from our 100% synthetic, frozen public evaluation mirror (`traces/aa_v21_mirror/aa_mirror_eval_v21.jsonl`), or
  2. Generated from explicitly labeled synthetic zero-PII fixtures using RFC 2606 / RFC 5737 reserved documentation domains and IPs (`*.example`, `*.invalid`, `198.51.100.0/24`) in `traces/live_enterprise_and_locate/omni_live_traces.jsonl`.
- **Clean-room training data:** `IceWall-Omni` was trained strictly on clean-room open-licensed (`MIT`, `Apache-2.0`, `CC-BY-4.0`) and Blackfrost-owned synthetic data — **zero live customer payloads, zero closed-API distillation, and zero overlap with any public benchmark test split**.
- **Hosted decision payloads.** Blackfrost processes raw decision inputs in memory and discards them during the request. It does not use raw decision payloads for training. [Decision receipts](https://icewall.blackfrostai.com/docs) retain metadata such as the input digest, endpoint, pack version, outcome, policy keys, scores and token counts.
- **Consultation requests.** The zero-day decision payload policy applies to inference. Licensing inquiries include contact details for follow-up. Only provide a public description of your deployment requirements.

---

## 2. Published Limits & Honest Scope

1. **Deployment and access.** IceWall-Omni is available through the [hosted API](https://icewall.blackfrostai.com/docs/quickstart). Enterprises and government teams can [request a Sovereign Model Licensing consultation](https://icewall.blackfrostai.com/#licensing) for an annual private deployment license. This repository contains no model weights.
2. **Internal Mirror vs. Official Third-Party Submission:** The `83.11` AA Decision Index v2.1 score (`FP8 83.22` · `NVFP4 82.89`) reflects Blackfrost's frozen `n = 5,200` internal mirror (`traces/aa_v21_mirror/aa_mirror_eval_v21.jsonl`, December 28, 2026) implementing the published six-pillar formula. All `13` OpenRouter native `/api/v1/decisions` rivals were evaluated on the exact same frozen file (with Google `gemini-decision-2` scoring `78.73` vs. `79` on the public AA board, and LiquidAI `d1.3-ultra` / `d1.3` scoring `76.12` / `75.16` vs. `76` / `75`), and their full raw prediction caches are committed in `traces/aa_v21_mirror/openrouter/` for one-command offline reproduction (`python3 eval/verify_receipts.py`).
3. **Frontier Exam Reasoning (`HLE-MultiChoice`) & Generalist Suites:** On graduate-level STEM multiple-choice items (`HLE-MultiChoice`), `IceWall-Omni` leads all 16 tested native models at `30.91` (`48.50%` accuracy, `15.75%` calibrated abstention vs. `0.00` on stock Meta Muse-1.5). On external third-party generalist benchmarks outside its enterprise/security focus, `IceWall-Omni` scores `93.65%` on Decision Bench `bench-v4` (`122/122` = `100.0%` vision, `54.9 ms` p50), `76.22` on Jev Decision Index `0.3` Public Vision (`10/11` ungated, beating `Mobius-1` `76.21`, winning `R-Bench-M` `+22.20`, `BLINK` `+5.80`, `Moderation` `+5.11`, and `CV-Bench` `+2.27`), and `60.60` on Jev Decision Index `0.3` Public Text (`36/37` ungated, winning `MMLU-Pro` `+12.84`, `When2Call MCQ` `+4.88`, `cfcolor` `+1.00`, `HellaSwag` `+0.50`, and `BFCL` `+0.31`), trailing generalist models on non-security NLI and niche Jev subsets.
4. **Advisory Decision Signal:** `IceWall-Omni` outputs calibrated probabilities and token-level `locate` evidence spans. Final enforcement, regulatory compliance, and human-in-the-loop sign-off remain under customer control.
5. **U.S. Origin vs. Contractual Data Residency:** Blackfrost AI is a veteran-founded U.S. company and `IceWall-Omni` is built on 100% American-origin Apache-2.0 base weights (`Meta Muse-Glimmer-1.5-30B`). Contractual regional data residency requires pinning to U.S. deployment regions or running the single-GPU Sovereign VPC appliance inside the customer's own cloud or on-premise infrastructure.
