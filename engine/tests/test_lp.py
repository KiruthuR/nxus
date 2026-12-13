"""Plain-python tests for the LP solver.

Run from the repository root:

    python engine/tests/test_lp.py

The important test is test_random_lps_against_brute_force: it enumerates every
vertex of 200 small random polytopes and checks that the simplex objective
matches the best vertex objective.  A simplex that is wrong in a corner will
fail there, which is the only convincing proof that the solver is correct.
"""

from __future__ import annotations

import random
import sys
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from engine import lp  # noqa: E402

SEED = 20261213
TOL = 1e-7


def solve_linear(matrix: list[list[float]], rhs: list[float]) -> list[float] | None:
    """Solve a square linear system by Gaussian elimination, or return None."""
    size = len(matrix)
    augmented = [list(matrix[i]) + [rhs[i]] for i in range(size)]
    for column in range(size):
        pivot = max(range(column, size), key=lambda row: abs(augmented[row][column]))
        if abs(augmented[pivot][column]) < 1e-12:
            return None  # singular: this choice of active constraints is no vertex
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        pivot_value = augmented[column][column]
        for row in range(column + 1, size):
            factor = augmented[row][column] / pivot_value
            if factor:
                for k in range(column, size + 1):
                    augmented[row][k] -= factor * augmented[column][k]
    solution = [0.0] * size
    for i in range(size - 1, -1, -1):
        remainder = augmented[i][size] - sum(
            augmented[i][j] * solution[j] for j in range(i + 1, size)
        )
        solution[i] = remainder / augmented[i][i]
    return solution


def brute_force_max(c, A, b, upper_bounds) -> float:
    """Maximum of a bounded polytope by enumerating all vertices.

    Rows of the inequality system are: the model constraints, then x_j >= 0
    written as -x_j <= 0, then x_j <= u_j.  A vertex is the solution of n
    independent rows taken as equalities.
    """
    n = len(c)
    rows = [(list(row), float(limit)) for row, limit in zip(A, b)]
    for j in range(n):
        row = [0.0] * n
        row[j] = -1.0
        rows.append((row, 0.0))
    for j in range(n):
        row = [0.0] * n
        row[j] = 1.0
        rows.append((row, float(upper_bounds[j])))

    best: float | None = None
    for subset in combinations(range(len(rows)), n):
        matrix = [rows[i][0] for i in subset]
        point = solve_linear(matrix, [rows[i][1] for i in subset])
        if point is None:
            continue
        if any(point[j] < -1e-9 for j in range(n)):
            continue
        if any(point[j] > upper_bounds[j] + 1e-9 for j in range(n)):
            continue
        if any(
            sum(row[j] * point[j] for j in range(n)) > limit + 1e-9
            for row, limit in zip(A, b)
        ):
            continue
        value = sum(c[j] * point[j] for j in range(n))
        if best is None or value > best:
            best = value
    if best is None:
        raise AssertionError("brute force found no feasible vertex")
    return best


def check_optimum(c, A, b, upper_bounds) -> None:
    result = lp.solve(c, A, b, upper_bounds)
    assert result.status == "optimal", result.status
    expected = brute_force_max(c, A, b, upper_bounds)
    assert abs(result.objective - expected) < TOL, (result.objective, expected)

    # The returned point must itself be feasible and attain the objective.
    n = len(c)
    for i, row in enumerate(A):
        used = sum(row[j] * result.x[j] for j in range(n))
        assert used <= b[i] + 1e-7, (i, used, b[i])
    for j in range(n):
        assert -1e-9 <= result.x[j] <= upper_bounds[j] + 1e-7, (j, result.x[j])
    recomputed = sum(c[j] * result.x[j] for j in range(n))
    assert abs(recomputed - result.objective) < 1e-7, (recomputed, result.objective)


def test_analytic_two_variable_lp() -> None:
    """max 3x + 2y, x + y <= 10, x <= 8: x = 8, y = 2, value 28."""
    result = lp.solve([3.0, 2.0], [[1.0, 1.0], [1.0, 0.0]], [10.0, 8.0])
    assert result.status == "optimal", result.status
    assert abs(result.objective - 28.0) < 1e-9, result.objective
    assert abs(result.x[0] - 8.0) < 1e-9 and abs(result.x[1] - 2.0) < 1e-9, result.x


def test_upper_bounds_are_respected() -> None:
    # Constraint allows 100, the bound allows 10: the bound must win.
    result = lp.solve([5.0], [[1.0]], [100.0], [10.0])
    assert abs(result.x[0] - 10.0) < 1e-9, result.x
    assert abs(result.objective - 50.0) < 1e-9, result.objective

    # Two variables with different finite bounds: y is worth more, so the
    # land limit (4 ha) and y's bound (4 ha) decide the answer: 3 x 4 = 12.
    result = lp.solve([2.0, 3.0], [[1.0, 1.0]], [4.0], [1.0, 4.0])
    assert abs(result.objective - 12.0) < 1e-9, result.objective
    assert result.x[0] <= 1.0 + 1e-9 and result.x[1] <= 4.0 + 1e-9, result.x


def test_unbounded_and_infeasible() -> None:
    unbounded = lp.solve([1.0], [], [])
    assert unbounded.status == "unbounded", unbounded.status

    infeasible = lp.solve([1.0], [], [], [-1.0])
    assert infeasible.status == "infeasible", infeasible.status


def test_degenerate_lp_terminates() -> None:
    # Three limits meet at the same point: a degenerate optimum that would
    # cycle under a naive pivoting rule.  Bland's rule must terminate.
    result = lp.solve(
        [1.0, 1.0],
        [[1.0, 1.0], [1.0, 0.0], [0.0, 1.0]],
        [2.0, 1.0, 1.0],
    )
    assert result.status == "optimal", result.status
    assert abs(result.objective - 2.0) < 1e-9, result.objective


def test_random_lps_against_brute_force() -> None:
    """200 random small LPs; the best vertex must equal the simplex optimum."""
    rng = random.Random(SEED)
    for case in range(200):
        n = rng.randint(2, 4)
        m = rng.randint(2, 4)
        c = [rng.choice([-4, -3, -2, -1, 0, 1, 2, 3, 5, 7, 9, 10]) for _ in range(n)]
        A = [[rng.randint(-3, 5) for _ in range(n)] for _ in range(m)]
        b = [rng.randint(0, 20) for _ in range(m)]
        upper_bounds = [float(rng.randint(1, 8)) for _ in range(n)]
        try:
            check_optimum(c, A, b, upper_bounds)
        except AssertionError as error:  # add the failing case to the message
            raise AssertionError("case %d: %s; c=%r A=%r b=%r u=%r"
                                 % (case, error, c, A, b, upper_bounds)) from error
    print("  200 random LPs matched brute-force vertex enumeration to %g" % TOL)


def main() -> int:
    tests = [(name, value) for name, value in sorted(globals().items()) if name.startswith("test_")]
    for name, test in tests:
        test()
        print("ok %s" % name)
    print("%d tests passed" % len(tests))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
