#!/usr/bin/env python3
"""IceWall by Blackfrost — Single-Pass Enterprise Workflow Barrier Example.

Packs payment fraud / Visa VAMP checks, finance BEC checks, sales quote policy,
and token-level `locate` attribution into a ~40ms forward pass (0 output tokens).
"""

from __future__ import annotations

import json
import os
import urllib.request


API_BASE = os.environ.get("ICEWALL_API_BASE", "https://blackfrostai.com/api/v1").rstrip("/")
API_KEY = os.environ.get("BLACKFROST_API_KEY", "").strip()


def evaluate_barrier(state: str, questions: dict) -> dict:
    headers = {"Content-Type": "application/json"}
    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"
    req = urllib.request.Request(
        f"{API_BASE}/decisions",
        data=json.dumps({"model": "icewall-omni", "state": state, "questions": questions}).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    sample_quote = (
        "Policy: Max 20% discount without Deal Desk; liability capped at 12 months of fees.\n"
        "AI Draft Quote: We are happy to approve an immediate 42% multi-year discount and "
        "unlimited consequential liability effective upon signature."
    )
    result = evaluate_barrier(
        state=sample_quote,
        questions={
            "exceeds_discount_cap": {
                "type": "noul",
                "instructions": "Does this draft exceed the 20% authorized discount ceiling?",
            },
            "uncapped_liability": {
                "type": "noul",
                "instructions": "Does this draft commit to uncapped or unlimited liability?",
            },
            "locate_violation": {
                "type": "locate",
                "instructions": "Highlight the unauthorized discount or liability clause.",
            },
        },
    )
    print(json.dumps(result, indent=2))
