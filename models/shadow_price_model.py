"""Score fixed activity plans against the synthetic cotton scenario.

The optimiser is reused, not reimplemented. :func:`solve_baseline` calls
:func:`engine.shadow_price.solve` to get the baseline optimum and its shadow
prices. :func:`evaluate_plan` then scores a fixed hectares-per-activity plan
with plain arithmetic against the scenario's coefficients and limits. It is a
plan comparison, not a second optimiser: there is no search, no pivoting and
no shadow price for the plans.

Run from the repository root (``nxus/``):

    python models/shadow_price_model.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.shadow_price import Activity, Constraint, ValueResult, solve  # noqa: E402

SCENARIO_PATH = ROOT / "data" / "scenario.json"

# A plan puts more land into the higher-margin conventional crop.
PLAN_A = {"conventional_cotton": 700.0, "regenerative_cotton": 300.0}
# B trades some margin for less water and lower net emissions.
PLAN_B = {"conventional_cotton": 400.0, "regenerative_cotton": 600.0}

# A plan is within a limit when it exceeds it by no more than this. The plans
# are exact multiples of the coefficients, so the tolerance only guards
# floating-point noise.
TOLERANCE = 1e-6


def load_scenario(path: str | Path = SCENARIO_PATH) -> dict:
    """Load the synthetic scenario JSON."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _model_from(scenario: dict) -> tuple[list[Activity], list[Constraint]]:
    activities = [
        Activity(
            id=item["id"],
            benefit=float(item["benefit"]),
            resource_use={key: float(value) for key, value in item["resource_use"].items()},
            upper_bound=None if item.get("upper_bound") is None else float(item["upper_bound"]),
        )
        for item in scenario["activities"]
    ]
    constraints = [
        Constraint(id=item["id"], limit=float(item["limit"]))
        for item in scenario["constraints"]
    ]
    return activities, constraints


def solve_baseline(scenario: dict | None = None) -> ValueResult:
    """Solve the scenario's linear program and return the engine result."""
    if scenario is None:
        scenario = load_scenario()
    activities, constraints = _model_from(scenario)
    return solve(activities, constraints)


def evaluate_plan(plan: dict[str, float], scenario: dict | None = None) -> dict:
    """Score a fixed plan against the scenario's coefficients and limits.

    ``plan`` maps activity ids to hectares; activities that are absent are
    zero. The result carries the plan's value, the use of every constraint,
    each constraint's headroom (negative when breached) and breach size, any
    activity upper-bound breaches, and a ``feasible`` flag.
    """
    if scenario is None:
        scenario = load_scenario()
    activities, constraints = _model_from(scenario)

    by_id = {activity.id: activity for activity in activities}
    levels: dict[str, float] = {}
    for activity_id, hectares in plan.items():
        if activity_id not in by_id:
            raise ValueError(
                "unknown activity %r; the scenario has: %s"
                % (activity_id, ", ".join(activity.id for activity in activities))
            )
        hectares = float(hectares)
        if hectares < 0:
            raise ValueError("plan hectares cannot be negative (%s: %r)" % (activity_id, hectares))
        levels[activity_id] = hectares

    value_usd = sum(by_id[activity_id].benefit * hectares for activity_id, hectares in levels.items())

    constraint_rows: dict[str, dict[str, float | bool]] = {}
    breaches: list[str] = []
    for constraint in constraints:
        used = sum(
            activity.resource_use.get(constraint.id, 0.0) * levels.get(activity.id, 0.0)
            for activity in activities
        )
        headroom = constraint.limit - used
        within_limit = used <= constraint.limit + TOLERANCE
        if not within_limit:
            breaches.append(constraint.id)
        constraint_rows[constraint.id] = {
            "limit": constraint.limit,
            "used": used,
            "headroom": headroom,
            "breach": max(0.0, used - constraint.limit),
            "within_limit": within_limit,
        }

    bound_breaches: list[str] = []
    for activity_id, hectares in levels.items():
        bound = by_id[activity_id].upper_bound
        if bound is not None and hectares > bound + TOLERANCE:
            bound_breaches.append(activity_id)

    return {
        "plan": levels,
        "value_usd": value_usd,
        "constraints": constraint_rows,
        "breaches": breaches,
        "breaches_by": {
            cid: constraint_rows[cid]["breach"] for cid in breaches
        },
        "bound_breaches": bound_breaches,
        "feasible": not breaches and not bound_breaches,
    }


def compare_plans(
    plan_a: dict[str, float] | None = None,
    plan_b: dict[str, float] | None = None,
    scenario: dict | None = None,
) -> dict:
    """Evaluate two plans and their differences (``B - A``).

    Plans default to :data:`PLAN_A` and :data:`PLAN_B`. The comparison is
    arithmetic on the two evaluations; no model is re-solved.
    """
    if scenario is None:
        scenario = load_scenario()
    if plan_a is None:
        plan_a = PLAN_A
    if plan_b is None:
        plan_b = PLAN_B

    evaluation_a = evaluate_plan(plan_a, scenario)
    evaluation_b = evaluate_plan(plan_b, scenario)

    value_delta = evaluation_b["value_usd"] - evaluation_a["value_usd"]
    value_delta_pct = (
        None if evaluation_a["value_usd"] == 0 else value_delta / abs(evaluation_a["value_usd"]) * 100
    )
    constraint_deltas = {
        constraint.id: {
            "used_delta": evaluation_b["constraints"][constraint.id]["used"]
            - evaluation_a["constraints"][constraint.id]["used"],
            "headroom_delta": evaluation_b["constraints"][constraint.id]["headroom"]
            - evaluation_a["constraints"][constraint.id]["headroom"],
        }
        for constraint in _model_from(scenario)[1]
    }

    return {
        "A": evaluation_a,
        "B": evaluation_b,
        "value_delta": value_delta,
        "value_delta_pct": value_delta_pct,
        "constraint_deltas": constraint_deltas,
        "feasibility_changed": evaluation_a["feasible"] != evaluation_b["feasible"],
    }


def _print_plan(label: str, evaluation: dict) -> None:
    print("plan %s: %s" % (label, ", ".join(
        "%s %.1f ha" % (activity_id, hectares)
        for activity_id, hectares in evaluation["plan"].items()
    ) or "all zero"))
    print("  value: {:,.2f} USD".format(evaluation["value_usd"]))
    print("  %-8s %12s %12s %12s %10s" % ("limit", "limit", "used", "headroom", "state"))
    for constraint_id, row in evaluation["constraints"].items():
        state = "within" if row["within_limit"] else "BREACH"
        print(
            f"  {constraint_id:<8} {row['limit']:>12,.0f} {row['used']:>12,.0f} "
            f"{row['headroom']:>12,.0f} {state:>10}"
        )
    if evaluation["bound_breaches"]:
        print("  activity upper bounds breached: %s" % ", ".join(evaluation["bound_breaches"]))
    print("  feasible: %s" % evaluation["feasible"])


def main() -> int:
    scenario = load_scenario()
    baseline = solve_baseline(scenario)
    comparison = compare_plans(scenario=scenario)

    print("nxus plan comparison - synthetic cotton scenario")
    print("Illustrative data. Model outputs, not measurements.")
    print()
    print("baseline (optimiser, engine.shadow_price.solve):")
    print("  status: %s" % baseline.status)
    print("  value: {:,.2f} USD".format(baseline.value))
    print("  mix: %s" % ", ".join(
        "%s %.2f ha" % (activity_id, hectares)
        for activity_id, hectares in baseline.activities.items()
    ))
    print("  binding: %s" % (", ".join(baseline.binding) or "none"))
    print("  shadow prices: %s" % ", ".join(
        "%s %.4f" % (constraint_id, price)
        for constraint_id, price in baseline.shadow_prices.items()
    ))
    print()
    _print_plan("A (700 conventional / 300 regenerative)", comparison["A"])
    print()
    _print_plan("B (400 conventional / 600 regenerative)", comparison["B"])
    print()
    print("difference (B - A):")
    print("  value: {:+,.2f} USD ({:+,.2f}%)".format(comparison["value_delta"], comparison["value_delta_pct"]))
    for constraint_id, delta in comparison["constraint_deltas"].items():
        print(
            f"  {constraint_id:<8} used {delta['used_delta']:+,.0f}, "
            f"headroom {delta['headroom_delta']:+,.0f}"
        )
    print()

    evaluation_a = comparison["A"]
    evaluation_b = comparison["B"]
    print("why they differ:")
    print(
        "  Plan A puts {:.0f} more hectares into conventional cotton than plan B.".format(
            comparison["A"]["plan"].get("conventional_cotton", 0.0)
            - comparison["B"]["plan"].get("conventional_cotton", 0.0)
        )
    )
    print(
        "  Conventional cotton earns {:,.0f} USD/ha more, so A earns {:,.0f} USD more.".format(
            _benefit(scenario, "conventional_cotton") - _benefit(scenario, "regenerative_cotton"),
            -comparison["value_delta"],
        )
    )
    print(
        "  But A uses {:,.0f} m3 more water and nets {:,.0f} tCO2e more emissions.".format(
            evaluation_a["constraints"]["water"]["used"] - evaluation_b["constraints"]["water"]["used"],
            evaluation_a["constraints"]["carbon"]["used"] - evaluation_b["constraints"]["carbon"]["used"],
        )
    )
    carbon_a = evaluation_a["constraints"]["carbon"]
    print(
        "  A is {:,.0f} tCO2e over the carbon limit, so it is not a feasible plan; B is within all four limits.".format(
            carbon_a["breach"]
        )
    )
    print(
        "  The trade is therefore {:,.0f} USD of value for a plan the limits allow.".format(
            -comparison["value_delta"]
        )
    )
    print()
    print("Plans are scored by arithmetic against the scenario coefficients, not re-optimised.")
    return 0


def _benefit(scenario: dict, activity_id: str) -> float:
    for item in scenario["activities"]:
        if item["id"] == activity_id:
            return float(item["benefit"])
    raise KeyError(activity_id)


if __name__ == "__main__":
    raise SystemExit(main())
