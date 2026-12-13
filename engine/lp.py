"""A small dense simplex solver, standard library only.

Solves

    maximise    c . x
    subject to  A_ub x <= b        (the caller guarantees b >= 0)
                0 <= x <= u        (u[j] may be None, meaning unbounded above)

The right-hand side precondition matters: with b >= 0 the all-slack basis is
feasible, so no phase 1 is needed.  A model whose limits can be negative must
be reparametrised by the caller before it reaches this solver.

Finite upper bounds are written as extra inequality rows (x[j] + s = u[j]),
which keeps the solver's only implicit bound the natural x >= 0.

Pivoting follows Bland's rule: the entering column is the lowest-indexed one
with a negative reduced cost, and ratio-test ties are broken by the
lowest-indexed basic variable.  Bland's rule rules out cycling, which matters
here because degenerate optima (several limits meeting at one point) are
common in the cotton scenario and in a dashboard whose sliders meet in
corners.

The result records the basis as column indices.  Columns 0..n-1 are the
decision variables, n..n+m-1 are the inequality slacks, and the remaining
columns are the upper-bound slacks, in the order of the finite bounds.
"""

from __future__ import annotations

from dataclasses import dataclass, field

# Tolerance for "is this number zero".  The data this solver sees is of order
# 1e0 to 1e7, so 1e-9 is comfortably below any meaningful coefficient and
# comfortably above floating-point noise from a handful of pivots.
EPS = 1e-9


@dataclass
class LPResult:
    """Outcome of one LP solve.

    ``status`` is "optimal", "unbounded" or "infeasible".
    ``basis`` holds one column index per tableau row (the basic variable in
    that row), and is empty when no tableau could be built.
    """

    status: str
    x: list[float] = field(default_factory=list)
    objective: float = float("nan")
    basis: list[int] = field(default_factory=list)


def _pivot(tableau: list[list[float]], leave: int, enter: int, ncols: int) -> None:
    """Divide the pivot row by the pivot and eliminate the entering column."""
    pivot_row = tableau[leave]
    pivot = pivot_row[enter]
    for j in range(ncols + 1):
        pivot_row[j] /= pivot
    for i, row in enumerate(tableau):
        if i == leave:
            continue
        factor = row[enter]
        if factor == 0.0:
            continue
        for j in range(ncols + 1):
            row[j] -= factor * pivot_row[j]


def solve(
    c: list[float],
    A: list[list[float]],
    b: list[float],
    upper_bounds: list[float | None] | None = None,
) -> LPResult:
    """Return the optimum of ``max c.x  s.t.  A x <= b, 0 <= x <= u``.

    ``A`` is a list of rows, one per inequality; ``b`` the matching limits;
    ``upper_bounds`` one entry per variable (``None`` for no finite bound).
    """
    n = len(c)
    m = len(A)
    if len(b) != m:
        raise ValueError("lp.solve: A and b must have the same number of rows")
    for row in A:
        if len(row) != n:
            raise ValueError("lp.solve: every row of A must have length len(c)")
    if upper_bounds is None:
        upper_bounds = [None] * n
    if len(upper_bounds) != n:
        raise ValueError("lp.solve: upper_bounds must have one entry per variable")
    for limit in b:
        if limit < 0.0:
            raise ValueError(
                "lp.solve: negative right-hand side %r; this solver starts from "
                "the slack basis and needs b >= 0" % (limit,)
            )

    # A negative upper bound is an empty interval, hence infeasible.
    if any(u is not None and u < 0.0 for u in upper_bounds):
        return LPResult("infeasible", [0.0] * n, float("nan"), [])

    bound_rows = [(j, float(u)) for j, u in enumerate(upper_bounds) if u is not None]
    ncols = n + m + len(bound_rows)
    nrows = m + len(bound_rows)

    # Row 0 is the objective row: z - c.x = 0, so a negative entry means a
    # reduced cost that is still worth improving.
    tableau = [[0.0] * (ncols + 1) for _ in range(nrows + 1)]
    for i in range(m):
        row = tableau[1 + i]
        for j in range(n):
            row[j] = float(A[i][j])
        row[n + i] = 1.0          # slack column
        row[-1] = float(b[i])     # right-hand side
    for r, (j, limit) in enumerate(bound_rows):
        row = tableau[1 + m + r]
        row[j] = 1.0              # x[j]
        row[n + m + r] = 1.0      # upper-bound slack
        row[-1] = limit
    for j in range(n):
        tableau[0][j] = -float(c[j])

    basis = [n + i for i in range(m)] + [n + m + r for r in range(len(bound_rows))]

    while True:
        # Bland's rule, entering: lowest column with a negative reduced cost.
        enter = -1
        for j in range(ncols):
            if tableau[0][j] < -EPS:
                enter = j
                break
        if enter < 0:
            break  # every reduced cost is non-negative: optimal

        # Ratio test, leaving: smallest ratio; ties to the lowest-index basic
        # variable (Bland), which is what makes cycling impossible.
        leave = -1
        best_ratio = 0.0
        for i in range(1, nrows + 1):
            coefficient = tableau[i][enter]
            if coefficient <= EPS:
                continue
            ratio = tableau[i][-1] / coefficient
            if leave < 0 or ratio < best_ratio - EPS:
                leave = i
                best_ratio = ratio
            elif abs(ratio - best_ratio) <= EPS and basis[i - 1] < basis[leave - 1]:
                leave = i
        if leave < 0:
            return LPResult("unbounded", [0.0] * n, float("inf"), list(basis))

        _pivot(tableau, leave, enter, ncols)
        basis[leave - 1] = enter

    x = [0.0] * n
    for i in range(1, nrows + 1):
        column = basis[i - 1]
        if column < n:
            x[column] = tableau[i][-1]
    # Clear negative zero and pivot noise from the reported point.
    x = [0.0 if abs(value) < EPS else value for value in x]
    objective = tableau[0][-1]
    return LPResult("optimal", x, objective, basis)
