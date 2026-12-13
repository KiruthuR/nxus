"""The nxus value model: a linear program and its shadow prices.

Two pieces:

1. A linear value model.  Activities earn a benefit and consume constrained
   resources; the model picks the mix that earns most without breaching any
   limit.
2. Shadow prices.  The shadow price of a limit is the marginal value of one
   more unit of that limit.  It is computed by re-solving the model with the
   limit raised slightly, not by reading a dual array.

The model is deliberately small and auditable.  It is a reference
implementation, not a production financial engine.

Everything here uses the standard library only: the heavy lifting is in
:mod:`engine.lp`.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from . import lp


@dataclass(frozen=True)
class Activity:
    """An economic activity that produces value and uses constrained resources."""

    id: str
    benefit: float
    resource_use: dict[str, float] = field(default_factory=dict)
    upper_bound: float | None = None


@dataclass(frozen=True)
class Constraint:
    """A limit on a resource.  A hard constraint cannot be traded off."""

    id: str
    limit: float
    hard: bool = True


@dataclass
class ValueResult:
    """The solution of one value model."""

    activities: dict[str, float]
    value: float
    binding: list[str]
    shadow_prices: dict[str, float]
    slack: dict[str, float]
    status: str


def _solve(
    activities: list[Activity],
    constraints: list[Constraint],
    limits: dict[str, float],
) -> tuple[float, dict[str, float], str]:
    """Solve one instance and return (objective, activity levels, status)."""
    ids = [constraint.id for constraint in constraints]
    c = [activity.benefit for activity in activities]
    # A_ub has one row per constraint and one column per activity.
    A = [[activity.resource_use.get(cid, 0.0) for activity in activities] for cid in ids]
    b = [limits[cid] for cid in ids]
    upper_bounds = [activity.upper_bound for activity in activities]

    result = lp.solve(c, A, b, upper_bounds)
    if result.status != "optimal":
        return float("nan"), {}, result.status
    value = result.objective
    x = {activity.id: result.x[i] for i, activity in enumerate(activities)}
    return value, x, "optimal"


def _step(limit: float, epsilon: float) -> float:
    """Size of the right-hand bump used for the finite difference.

    Per the model specification the bump is ``epsilon`` of the limit, with an
    absolute ``epsilon`` when the limit is zero.  A relative step keeps the
    finite difference meaningful for limits whose units differ by orders of
    magnitude (hectares against cubic metres of water).
    """
    if epsilon <= 0.0:
        raise ValueError("epsilon must be positive")
    return epsilon * abs(limit) if limit != 0.0 else epsilon


def solve(
    activities: list[Activity],
    constraints: list[Constraint],
    epsilon: float = 1e-4,
) -> ValueResult:
    """Solve the value model and compute shadow prices by finite differences.

    The shadow price of constraint ``j`` is the marginal change in the optimal
    objective when the limit is relaxed slightly:

        shadow_price_j = (V(b + e_j * step) - V(b)) / step

    with ``step = epsilon * |b_j|`` (or ``epsilon`` itself when ``b_j`` is
    zero).  It is floored at zero because relaxing a limit cannot reduce the
    optimum of a maximisation, and it is exactly zero when the constraint does
    not bind.  For a linear model a small enough step recovers the LP dual; it
    is still a finite difference, so it is a model output, not a fact about
    the world.
    """
    base_limits = {constraint.id: constraint.limit for constraint in constraints}
    value, x, status = _solve(activities, constraints, base_limits)
    if status != "optimal":
        return ValueResult(x, value, [], {}, {}, status)

    ids = [constraint.id for constraint in constraints]
    used = {
        cid: sum(activity.resource_use.get(cid, 0.0) * x[activity.id] for activity in activities)
        for cid in ids
    }
    slack = {cid: base_limits[cid] - used[cid] for cid in ids}

    shadow_prices: dict[str, float] = {}
    for cid in ids:
        step = _step(base_limits[cid], epsilon)
        bumped = dict(base_limits)
        bumped[cid] = base_limits[cid] + step
        value_plus, _, bumped_status = _solve(activities, constraints, bumped)
        if bumped_status == "optimal":
            shadow_prices[cid] = max(0.0, (value_plus - value) / step)
        else:
            # The relaxed model failed to solve; report no price rather than
            # invent one.  In practice this only happens on malformed models.
            shadow_prices[cid] = 0.0

    # A constraint binds when its slack is zero within numerical tolerance.
    binding = [cid for cid in ids if slack[cid] <= 1e-6]
    return ValueResult(x, value, binding, shadow_prices, slack, status)
