# Data Provenance, Customer Privacy & Honest Scope Disclosure

Blackfrost AI publishes benchmark scores alongside exact sample sizes, test dates, provenance rules, and known limits so independent engineers and enterprise reviewers can judge the evidence directly.

---

## 1. Zero Customer Data & Zero PII Guarantee

- **Zero live customer traces are included in this repository.** Every trace under `traces/` is either:
  1. Drawn from our 100% synthetic, frozen public evaluation mirror (`traces/aa_v21_mirror/aa_mirror_eval_v21.jsonl`), or
  2. Generated from explicitly labeled synthetic zero-PII fixtures using RFC 2606 / RFC 5737 reserved documentation domains and IPs (`*.example`, `*.invalid`, `198.51.100.0/24`) in `traces/live_enterprise_and_locate/omni_live_traces.jsonl`.
- **Clean-room training data:** `IceWall-Omni` was trained strictly on clean-room open-licensed (`MIT`, `Apache-2.0`, `CC-BY-4.0`) and Blackfrost-owned synthetic data — **zero live customer payloads, zero closed-API distillation, and zero overlap with any public benchmark test split**.
- **Strict Zero Data Retention (`0 days`) on Hosted Beta API:** Requests sent to Blackfrost's hosted `/api/v1/decisions` and `/api/v1/systemone` endpoints are evaluated in memory and never persisted to request logs, billing tables, or training corpora.

---

## 2. Published Limits & Honest Scope

1. **Private Beta Status:** `IceWall-Omni` is currently in **Private Beta** for design partners, subscriber previews, and enterprise VPC evaluations.
2. **Internal Mirror vs. Official Third-Party Submission:** The `76.88` AA Decision Index v2.1 score reflects Blackfrost's frozen `n = 5,200` internal mirror (`traces/aa_v21_mirror/aa_mirror_eval_v21.jsonl`, December 2026) implementing the published six-pillar formula. All 8 OpenRouter frontier and open-weights rivals were evaluated on the exact same frozen file and their full raw prediction caches are committed in `traces/aa_v21_mirror/openrouter/` for one-command offline reproduction (`python3 eval/verify_receipts.py`).
3. **Frontier Exam Reasoning (`HLE-Proxy`):** On ultra-hard graduate exam items (`HLE-Proxy`), `IceWall-Omni` scores `13.29` because it abstains on `76.25%` of questions rather than guessing (`6.0%` wrong guesses vs. `56.5%` wrong guesses on stock Meta Muse-1.5). It is engineered for calibrated operational gating — knowing when to escalate rather than hallucinating confidence.
4. **Advisory Decision Signal:** `IceWall-Omni` outputs calibrated probabilities and token-level `locate` evidence spans. Final enforcement, regulatory compliance, and human-in-the-loop sign-off remain under customer control.
5. **U.S. Origin vs. Contractual Data Residency:** Blackfrost AI is a veteran-founded U.S. company and `IceWall-Omni` is built on 100% American-origin Apache-2.0 base weights (`Meta Muse-Glimmer-1.5-30B`). Contractual regional data residency requires pinning to U.S. deployment regions or running the single-GPU Sovereign VPC appliance inside the customer's own cloud or on-premise infrastructure.
