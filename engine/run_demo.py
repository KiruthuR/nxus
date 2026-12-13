"""Solve the cotton scenario, write the dashboard fixtures and print a report.

Run from the repository root:

    python engine/run_demo.py

Reads  data/scenario.json
Writes data/fixtures.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from engine import (  # noqa: E402
    Activity,
    Constraint,
    claim_quantity,
    claim_value,
    clear,
    convertible_amount,
    issue_claim,
    lp,
    solve,
)

SCENARIO_PATH = ROOT / "data" / "scenario.json"
FIXTURES_PATH = ROOT / "data" / "fixtures.json"


def _clean(value: float) -> float:
    """Drop negative zero and pivot noise from a reported number."""
    return 0.0 if abs(value) < 1e-12 else value


def load_scenario() -> dict:
    return json.loads(SCENARIO_PATH.read_text(encoding="utf-8"))


def build_activities(scenario: dict) -> list[Activity]:
    return [
        Activity(
            id=item["id"],
            benefit=float(item["benefit"]),
            resource_use={key: float(value) for key, value in item["resource_use"].items()},
            upper_bound=None if item.get("upper_bound") is None else float(item["upper_bound"]),
        )
        for item in scenario["activities"]
    ]


def build_constraints(scenario: dict) -> list[Constraint]:
    return [
        Constraint(
            id=item["id"],
            limit=float(item["limit"]),
            hard=bool(item.get("hard", True)),
        )
        for item in scenario["constraints"]
    ]


def basis_names(scenario: dict, activities: list[Activity], constraints: list[Constraint]) -> list[str]:
    """Readable names for the basic variables at the optimum.

    The public ValueResult does not carry the simplex basis, so the demo
    re-solves the same cells through engine.lp to name it.  Column order is
    documented in engine/lp.py: activities, then inequality slacks, then
    upper-bound slacks.
    """
    ids = [constraint.id for constraint in constraints]
    c = [activity.benefit for activity in activities]
    A = [[activity.resource_use.get(cid, 0.0) for activity in activities] for cid in ids]
    b = [constraint.limit for constraint in constraints]
    upper_bounds = [activity.upper_bound for activity in activities]
    result = lp.solve(c, A, b, upper_bounds)
    bounded = [j for j, bound in enumerate(upper_bounds) if bound is not None]

    names: list[str] = []
    for column in result.basis:
        if column < len(activities):
            names.append(activities[column].id)
        elif column < len(activities) + len(constraints):
            names.append("slack:" + constraints[column - len(activities)].id)
        else:
            index = column - len(activities) - len(constraints)
            names.append("bound:" + activities[bounded[index]].id)
    return sorted(names)


def build_fixtures(scenario: dict, activities, constraints) -> dict:
    result = solve(activities, constraints)
    if result.status != "optimal":
        raise SystemExit("scenario did not solve: %s" % result.status)

    # --- claim ---------------------------------------------------------
    claim_spec = scenario["claim"]
    contribution = claim_spec["contribution"]
    backing = claim_spec.get("backing_constraint")
    price = result.shadow_prices[backing]
    quantity = claim_quantity(contribution)
    claim = issue_claim(
        contribution,
        shadow_price=price,
        conversion_limit=float(claim_spec["conversion_limit"]),
        issuer_id=claim_spec["issuer_id"],
        validator_id=claim_spec["validator_id"],
    )
    convertible = convertible_amount(quantity, float(claim_spec["conversion_limit"]))

    claim_fixture = {
        "contribution_id": contribution["id"],
        "gross_delta": contribution["delta"],
        "additionality": contribution["additionality"],
        "permanence": contribution["permanence"],
        "leakage": contribution["leakage"],
        "quantity": claim["quantity"],
        "shadow_price": _clean(price),
        "value": claim["value_at_issue"],
        "conversion_limit": float(claim_spec["conversion_limit"]),
        "convertible_quantity": _clean(convertible),
        "convertible_value": _clean(claim_value(convertible, price)),
        "provenance_hash": claim["provenance_hash"],
    }

    # --- clearing ------------------------------------------------------
    clearing = clear(scenario["clearing"]["obligations"])

    # --- constraints ---------------------------------------------------
    constraint_fixture = []
    for item in scenario["constraints"]:
        cid = item["id"]
        slack = result.slack[cid]
        constraint_fixture.append({
            "id": cid,
            "label": item["label"],
            "limit": item["limit"],
            "unit": item["unit"],
            "used": _clean(float(item["limit"]) - slack),
            "slack": _clean(slack),
            "binding": cid in result.binding,
            "shadow_price": _clean(result.shadow_prices[cid]),
        })

    # --- fixtures ------------------------------------------------------
    expected_value = float(scenario["checks"]["expected_value"])
    tolerance = float(scenario["checks"]["tolerance"])
    fixture = {
        "scenario_id": scenario["scenario_id"],
        "synthetic": bool(scenario["synthetic"]),
        "solved": {
            "activities": {
                activity.id: _clean(result.activities[activity.id])
                for activity in activities
            },
            "value": _clean(result.value),
            "basis": basis_names(scenario, activities, constraints),
        },
        "constraints": constraint_fixture,
        "claim": claim_fixture,
        "clearing": clearing,
        "checks": {
            "expected_value": expected_value,
            "value_matches": abs(result.value - expected_value) <= tolerance,
        },
    }
    return fixture


def print_report(fixture: dict) -> None:
    solved = fixture["solved"]
    print("nxus demo - cotton cooperative (synthetic, illustrative USD)")
    print("=" * 66)
    print("scenario:   %s" % fixture["scenario_id"])
    print("objective:  %.2f" % solved["value"])
    print("activity mix (ha):")
    for aid, value in solved["activities"].items():
        print("  %-22s %10.2f" % (aid, value))
    print("constraints:")
    print("  %-8s %12s %12s %10s %8s %10s" % ("id", "limit", "used", "slack", "binding", "price"))
    for item in fixture["constraints"]:
        print(
            "  %-8s %12.0f %12.0f %10.0f %8s %10.4f"
            % (
                item["id"],
                item["limit"],
                item["used"],
                item["slack"],
                item["binding"],
                item["shadow_price"],
            )
        )
    claim = fixture["claim"]
    print("claim:")
    print(
        "  %s  gross %.1f tCO2e -> quantity %.2f tCO2e"
        % (claim["contribution_id"], claim["gross_delta"], claim["quantity"])
    )
    print(
        "  value %.2f USD at %.4f USD/tCO2e; convertible now %.3f tCO2e (%.2f USD)"
        % (
            claim["value"],
            claim["shadow_price"],
            claim["convertible_quantity"],
            claim["convertible_value"],
        )
    )
    clearing = fixture["clearing"]
    print("clearing:")
    print("  gross %.2f  settlement %.2f" % (clearing["gross"], clearing["settlement_value"]))
    print(
        "  settlement efficiency %.4f  exposure reduction %.4f"
        % (clearing["settlement_efficiency"], clearing["exposure_reduction"])
    )
    print("checks: expected %s value_matches=%s" % (
        fixture["checks"]["expected_value"],
        fixture["checks"]["value_matches"],
    ))


def main() -> int:
    scenario = load_scenario()
    activities = build_activities(scenario)
    constraints = build_constraints(scenario)
    fixture = build_fixtures(scenario, activities, constraints)
    FIXTURES_PATH.write_text(
        json.dumps(fixture, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print_report(fixture)
    print("\nwrote %s" % FIXTURES_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
