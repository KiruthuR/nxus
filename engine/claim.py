"""Claim issuance and multilateral clearing for the nxus value model.

Two functions matter here:

- :func:`issue_claim` turns a verified contribution into a claim carrying a
  quantity, a provenance hash and a conversion limit.
- :func:`clear` nets a set of obligations before anything settles.

Both are deliberately small.  A claim is a data object until a legal
instrument says otherwise; this module does not decide its legal character.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timedelta, timezone
from typing import Any, Iterable


def canonical_hash(obj: Any) -> str:
    """Stable SHA-256 of a JSON-serialisable object."""
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def claim_quantity(contribution: dict[str, Any]) -> float:
    """Quantity of a claim after additionality, permanence and leakage.

    Confidence is deliberately *not* multiplied in: it is an uncertainty
    statement, not a discount.  A claim should carry its confidence interval.
    """
    delta = float(contribution["delta"])
    add = float(contribution.get("additionality", 1.0))
    perm = float(contribution.get("permanence", 1.0))
    leak = float(contribution.get("leakage", 0.0))
    return max(0.0, delta * add * perm * (1.0 - leak))


def claim_value(quantity: float, shadow_price: float) -> float:
    """Value of a claim at a given shadow price."""
    return max(0.0, quantity * shadow_price)


def convertible_amount(quantity: float, limit: float) -> float:
    """The share of a claim that may be converted now."""
    if not 0.0 <= limit <= 1.0:
        raise ValueError("conversion limit must be between 0 and 1")
    return quantity * limit


def issue_claim(
    contribution: dict[str, Any],
    *,
    shadow_price: float,
    conversion_limit: float,
    issuer_id: str,
    validator_id: str,
    claim_type: str = "ecological",
    unit: str | None = None,
    valid_days: int = 365,
    transferable: bool = True,
    issued_at: str | None = None,
) -> dict[str, Any]:
    """Issue a claim from a verified contribution.

    The claim is a transferable right to the verified contribution, with
    provenance and a conversion limit.  It is not a bearer currency.
    """
    q = claim_quantity(contribution)
    now = issued_at or datetime.now(timezone.utc).isoformat()
    try:
        base = datetime.fromisoformat(now.replace("Z", "+00:00"))
    except ValueError:
        base = datetime.now(timezone.utc)
    valid_until = (base + timedelta(days=valid_days)).isoformat()
    provenance = canonical_hash({
        "contribution": contribution,
        "shadow_price": shadow_price,
        "conversion_limit": conversion_limit,
    })
    return {
        "id": f"claim_{contribution['id']}",
        "contribution_id": contribution["id"],
        "issuer_id": issuer_id,
        "validator_id": validator_id,
        "claim_type": claim_type,
        "unit": unit or contribution.get("unit", "unit"),
        "quantity": round(q, 6),
        "backing": {"state_variable_id": contribution.get("state_variable_id")},
        "issued_at": now,
        "valid_until": valid_until,
        "conversion_limit": conversion_limit,
        "transferable": transferable,
        "holder_restrictions": ["no double counting", "retire on redemption"] if transferable else ["non-transferable"],
        "redemption": {"redeemable_for": "verified contribution", "jurisdictions": [], "conditions": []},
        "governance_rights": [],
        "status": "issued",
        "provenance_hash": provenance,
        "value_at_issue": round(claim_value(q, shadow_price), 2),
    }


def clear(obligations: Iterable[dict[str, Any]]) -> dict[str, Any]:
    """Multilateral netting of obligations.

    Each obligation is a dict with 'from', 'to' and 'value'.  The function
    returns net positions, the settlement value (the sum of net debits, which
    equals the sum of net credits), and two efficiency metrics:

    - settlement_efficiency: 1 - settlement_value / gross.  The share of gross
      obligations that never needs to settle.
    - exposure_reduction: 1 - sum(abs(net)) / gross.  A stricter measure that
      counts both sides of the book.
    """
    obligations = list(obligations)
    if not obligations:
        return {
            "participants": [],
            "gross": 0.0,
            "net_positions": {},
            "settlement_value": 0.0,
            "abs_net": 0.0,
            "settlement_efficiency": 1.0,
            "exposure_reduction": 1.0,
        }

    participants = sorted({o["from"] for o in obligations} | {o["to"] for o in obligations})
    net = {p: 0.0 for p in participants}
    gross = 0.0
    for o in obligations:
        v = float(o["value"])
        gross += v
        net[o["from"]] -= v
        net[o["to"]] += v

    # numerical hygiene: force the book to balance
    drift = sum(net.values())
    if abs(drift) > 1e-9:
        net[participants[0]] -= drift

    settlement = sum(-v for v in net.values() if v < 0)
    abs_net = sum(abs(v) for v in net.values())
    return {
        "participants": participants,
        "gross": round(gross, 2),
        "net_positions": {k: round(v, 2) for k, v in net.items()},
        "settlement_value": round(settlement, 2),
        "abs_net": round(abs_net, 2),
        "settlement_efficiency": round(1 - settlement / gross, 4) if gross else 1.0,
        "exposure_reduction": round(1 - abs_net / gross, 4) if gross else 1.0,
    }
