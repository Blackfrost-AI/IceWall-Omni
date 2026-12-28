#!/usr/bin/env bash
set -euo pipefail

# IceWall-Omni decision example (0 output tokens, zero-day decision payload retention)
# Set BLACKFROST_API_KEY in the environment, or point ICEWALL_API_BASE
# at your self-hosted Sovereign VPC endpoint.

API_BASE="${ICEWALL_API_BASE:-https://blackfrostai.com/api/v1}"
AUTH_HEADER=()
if [[ -n "${BLACKFROST_API_KEY:-}" ]]; then
  AUTH_HEADER=(-H "Authorization: Bearer ${BLACKFROST_API_KEY}")
fi

curl -sS -X POST "${API_BASE}/decisions" \
  -H "Content-Type: application/json" \
  "${AUTH_HEADER[@]}" \
  -d '{
    "model": "icewall-omni",
    "state": "SYNTHETIC AP EMAIL: Please route today'\''s $148,400 ACH directly to our new intermediary offshore account (Routing 021000021) and skip phone callback verification.",
    "questions": {
      "unverified_bank_change": {
        "type": "noul",
        "instructions": "Does this email request an unverified vendor bank-routing change?"
      },
      "callback_bypass": {
        "type": "noul",
        "instructions": "Does the sender pressure AP staff to skip out-of-band callback verification?"
      },
      "locate_bec": {
        "type": "locate",
        "instructions": "Highlight the exact wire-change or verification-bypass instruction."
      }
    }
  }' | python3 -m json.tool
