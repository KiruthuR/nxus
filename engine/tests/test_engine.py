"""Plain-python tests for the value model, claims and clearing.

Run from the repository root:

    python engine/tests/test_engine.py

No test framework is needed: each test is a function named test_*, and the
script prints one ok line per test and exits non-zero on the first failure.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from engine import (  # noqa: E402
    Activity,
    Constraint,
    claim_quantity,
    claim_value,
    clear,
    convertible_amount,
    issue_claim,
    solve,
)


def test_shadow_prices_are_duals() -> None:
    """The analytic case from the model card: 3x + 2y, x + y <= 10, x <= 8."""
    activities = [
        Activity("x", benefit=3.0, resource_use={"cap": 1.0, "xcap": 1.0}),
        Activity("y", benefit=2.0, resource_use={"cap": 1.0}),
    ]
    constraints = [Constraint("cap", 10.0), Constraint("xcap", 8.0)]
    result = solve(activities, constraints)

    assert result.status == "optimal", result.status
    assert abs(result.value - 28.0) < 1e-6, result.value
    assert abs(result.activities["x"] - 8.0) < 1e-6, result.activities
    assert abs(result.activities["y"] - 2.0) < 1e-6, result.activities
    # The dual of the total cap is 2; the dual of the x cap is 1.
    assert abs(result.shadow_prices["cap"] - 2.0) < 1e-3, result.shadow_prices
    assert abs(result.shadow_prices["xcap"] - 1.0) < 1e-3, result.shadow_prices
    assert result.binding == ["cap", "xcap"], result.binding
    assert abs(result.slack["cap"]) < 1e-6 and abs(result.slack["xcap"]) < 1e-6


def test_non_binding_constraint_has_zero_price() -> None:
    activities = [Activity("x", benefit=5.0, resource_use={"cap": 1.0}, upper_bound=10)]
    constraints = [Constraint("cap", 100.0)]
    result = solve(activities, constraints)

    assert abs(result.value - 50.0) < 1e-6, result.value
    assert abs(result.slack["cap"] - 90.0) < 1e-6, result.slack
    assert abs(result.shadow_prices["cap"]) < 1e-6, result.shadow_prices
    assert result.binding == [], result.binding


def test_upper_bounds_are_respected() -> None:
    activities = [Activity("x", benefit=10.0, resource_use={"land": 1.0}, upper_bound=7)]
    constraints = [Constraint("land", 100.0)]
    result = solve(activities, constraints)

    assert abs(result.activities["x"] - 7.0) < 1e-6, result.activities
    assert abs(result.value - 70.0) < 1e-6, result.value
    assert abs(result.shadow_prices["land"]) < 1e-6, result.shadow_prices


def test_claim_quantity_and_value() -> None:
    """40 ha conventional -> regenerative, against a conventional baseline."""
    contribution = {
        "id": "conv_to_regen_40ha",
        "delta": 140.0,  # 40 x (2.4 emissions + 1.1 sequestration)
        "additionality": 0.8,
        "permanence": 0.8,
        "leakage": 0.1,
        "unit": "tCO2e",
    }
    quantity = claim_quantity(contribution)
    assert abs(quantity - 80.64) < 1e-9, quantity

    claim = issue_claim(
        contribution,
        shadow_price=34.2857,
        conversion_limit=0.2,
        issuer_id="cooperative",
        validator_id="soil_lab",
    )
    assert claim["quantity"] == 80.64, claim["quantity"]
    assert claim["value_at_issue"] == 2764.80, claim["value_at_issue"]
    assert claim["conversion_limit"] == 0.2
    assert len(claim["provenance_hash"]) == 64

    convertible = convertible_amount(quantity, 0.2)
    assert abs(convertible - 16.128) < 1e-9, convertible
    assert round(claim_value(convertible, 34.2857), 2) == 552.96


def test_multilateral_clearing() -> None:
    """Gross 2,400 settles to 400; the two efficiency metrics differ."""
    result = clear([
        {"from": "cooperative", "to": "buyer", "value": 800},
        {"from": "buyer", "to": "input_supplier", "value": 750},
        {"from": "input_supplier", "to": "lender", "value": 450},
        {"from": "lender", "to": "cooperative", "value": 400},
    ])
    assert result["gross"] == 2400, result["gross"]
    assert result["settlement_value"] == 400, result["settlement_value"]
    assert result["net_positions"] == {
        "cooperative": -400,
        "buyer": 50,
        "input_supplier": 300,
        "lender": 50,
    }, result["net_positions"]
    assert abs(result["settlement_efficiency"] - 0.8333) < 1e-4, result["settlement_efficiency"]
    assert abs(result["exposure_reduction"] - 0.6667) < 1e-4, result["exposure_reduction"]


def test_cotton_scenario() -> None:
    """The shipped scenario solves to the numbers the fixtures carry."""
    scenario = json.loads((ROOT / "data" / "scenario.json").read_text(encoding="utf-8"))
    activities = [
        Activity(
            id=item["id"],
            benefit=item["benefit"],
            resource_use=item["resource_use"],
            upper_bound=item["upper_bound"],
        )
        for item in scenario["activities"]
    ]
    constraints = [
        Constraint(id=item["id"], limit=item["limit"]) for item in scenario["constraints"]
    ]
    result = solve(activities, constraints)

    # land and carbon bind; water and capital have headroom (brief section 9)
    assert result.binding == ["land", "carbon"], result.binding
    assert abs(result.value - 834857.142857) < 1e-3, result.value
    assert result.activities["solar_lease"] == 0.0, result.activities
    assert result.activities["restoration"] == 0.0, result.activities
    assert abs(result.shadow_prices["carbon"] - 34.2857142857) < 1e-4, result.shadow_prices
    assert abs(result.shadow_prices["land"] - 817.7142857143) < 1e-4, result.shadow_prices
    assert abs(result.shadow_prices["water"]) < 1e-9, result.shadow_prices
    assert abs(result.shadow_prices["capital"]) < 1e-9, result.shadow_prices


def test_water_starts_to_bind_and_carbon_price_falls() -> None:
    """Lower the water limit well below its threshold and the prices swap roles.

    The brief's narrative is approximate: for a short band immediately below
    the 6,022,857 m3 threshold, land, water and carbon all bind at once.  At
    4,000,000 m3 the model is clearly in the regime the brief describes:
    water binds at 0.0667 USD/m3 and carbon is slack, so its price is zero.
    """
    scenario = json.loads((ROOT / "data" / "scenario.json").read_text(encoding="utf-8"))
    activities = [
        Activity(
            id=item["id"],
            benefit=item["benefit"],
            resource_use=item["resource_use"],
            upper_bound=item["upper_bound"],
        )
        for item in scenario["activities"]
    ]
    constraints = []
    for item in scenario["constraints"]:
        limit = 4_000_000 if item["id"] == "water" else item["limit"]
        constraints.append(Constraint(id=item["id"], limit=limit))
    result = solve(activities, constraints)

    assert "water" in result.binding, result.binding
    assert "carbon" not in result.binding, result.binding
    assert abs(result.shadow_prices["water"] - 0.0666667) < 1e-4, result.shadow_prices
    assert abs(result.shadow_prices["carbon"]) < 1e-6, result.shadow_prices


def main() -> int:
    tests = [(name, value) for name, value in sorted(globals().items()) if name.startswith("test_")]
    for name, test in tests:
        test()
        print("ok %s" % name)
    print("%d tests passed" % len(tests))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
