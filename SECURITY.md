# Security Policy — IceWall by Blackfrost

## Defensive-Only Scope

`IceWall-Omni` is part of the **Blackfrost-Pro** defensive decision series. It is a non-generative, single-forward-pass decision and evidence-attribution (`locate`) engine built to protect enterprise AI workflows, payment pipelines, and autonomous infrastructure.

## Reporting a Vulnerability or Adversarial Bypass

If you discover:
- an adversarial evasion or prompt-injection bypass against `IceWall-Omni`,
- a cross-question bleed anomaly or calibration regression, or
- a security issue in our evaluation harness or client examples,

please report it privately to **`security@blackfrostai.com`** (or via GitHub Private Vulnerability Reporting) with:
1. Minimal sanitized reproduction payload (no real customer data or live credentials),
2. Expected vs. observed probabilities / `locate` spans, and
3. Model version (`IceWall-Omni v2`) and precision (`BF16`, `FP8`, or `NVFP4`).

We acknowledge security reports within 48 hours and publish verified adversarial regressions transparently alongside fixes.
