/* nxus lp.js — a small, dependency-free linear-programming solver.

   Problem form (build brief section 8):

       maximise    c . x
       subject to  A_ub x <= b            (b >= 0)
                   0 <= x_i <= u_i        (u_i finite where supplied)

   Upper bounds are handled as extra rows, so every variable starts in the
   slack basis of a feasible tableau. The simplex uses Bland's rule: the
   entering column is the lowest-index non-basic variable with a negative
   reduced cost, and ratio-test ties leave the basic variable with the lowest
   index. That tie-break is what stops the method from cycling on degenerate
   models.

   Shadow prices are NOT read off the final tableau as "the" answer. They are
   computed by re-solving the model with one limit raised by a small epsilon,
   exactly as the brief specifies:

       price_r = ( V(b + e_r * eps) - V(b) ) / eps,   eps = 1e-4 * |b_r|

   and eps = 1e-4 when b_r is zero. That is a right-hand finite difference: a
   marginal value under stated assumptions, which is a weaker and more honest
   object than a market price. Degenerate models can have more than one optimal
   basis, so the reported marginal value is one valid value rather than the
   unique truth.

   Works as a browser global (window.nxus.lp) and under Node
   (require("./lp.js")).

   Reference: build brief section 8. The model is deliberately plain: no
   sparse matrices, no LP library, no network.
*/
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else (root.nxus = root.nxus || {}), (root.nxus.lp = factory());
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  /* Pivot coefficients at or below this are treated as zero. */
  var PIVOT_EPS = 1e-9;
  /* A negative reduced cost must beat this to justify entering. */
  var REDUCED_COST_EPS = 1e-9;
  /* Relative tolerance used to decide whether two ratio-test ratios tie. */
  var RATIO_TIE_EPS = 1e-12;
  /* The brief's finite-difference step: one ten-thousandth of the limit. */
  var EPSILON_FRACTION = 1e-4;

  function fail(message) {
    throw new TypeError("lp.solve: " + message);
  }

  function checkFinite(value, what) {
    if (typeof value !== "number" || !isFinite(value)) {
      fail(what + " must be a finite number");
    }
    return value;
  }

  /* ------------------------------------------------------------------ */
  /* solve(problem)                                                      */
  /*   problem.c     array of n objective coefficients                   */
  /*   problem.A_ub  array of m rows, each a length-n coefficient array  */
  /*   problem.b     array of m right-hand sides (must be >= 0)          */
  /*   problem.u     optional array of n finite upper bounds             */
  /* Returns { status, value, x, duals, basis, iterations, message }     */
  /* ------------------------------------------------------------------ */
  function solve(problem) {
    if (!problem || typeof problem !== "object") {
      fail("expected a problem object { c, A_ub, b, u }");
    }

    var c = problem.c;
    if (!c || typeof c.length !== "number" || c.length === 0) {
      fail("c must be a non-empty array");
    }
    var n = c.length;
    var i, j, r;

    var A = problem.A_ub != null ? problem.A_ub : problem.A;
    if (A == null) A = [];
    if (typeof A.length !== "number") fail("A_ub must be an array of rows");
    var m = A.length;

    var b = problem.b != null ? problem.b : [];
    if (typeof b.length !== "number" || b.length !== m) {
      fail("b must have one entry per row of A_ub");
    }

    var suppliedUpper = problem.u != null ? problem.u : problem.upper;
    if (suppliedUpper == null) suppliedUpper = [];
    if (typeof suppliedUpper.length !== "number") fail("u must be an array");

    /* --- validate and copy the data --------------------------------- */
    var cost = new Array(n);
    for (j = 0; j < n; j++) cost[j] = checkFinite(c[j], "c[" + j + "]");

    var limits = new Array(m);
    for (r = 0; r < m; r++) limits[r] = checkFinite(b[r], "b[" + r + "]");

    var matrix = new Array(m);
    for (r = 0; r < m; r++) {
      var rowIn = A[r];
      if (!rowIn || typeof rowIn.length !== "number" || rowIn.length !== n) {
        fail("A_ub[" + r + "] must be an array of length " + n);
      }
      var row = new Array(n);
      for (j = 0; j < n; j++) {
        row[j] = checkFinite(rowIn[j], "A_ub[" + r + "][" + j + "]");
      }
      matrix[r] = row;
    }

    var upper = new Array(n);
    for (j = 0; j < n; j++) {
      var uj = suppliedUpper[j];
      if (uj == null) uj = Infinity;
      if (typeof uj !== "number" || isNaN(uj)) fail("u[" + j + "] must be a number");
      upper[j] = uj;
    }

    /* --- build the tableau rows: constraints, then finite bounds ------ */
    /* Each row is { coeff: number[n], rhs: number }.                    */
    var rows = [];
    for (r = 0; r < m; r++) {
      if (limits[r] < -1e-9) {
        return infeasibleResult(
          "b[" + r + "] is negative; this model assumes b >= 0 so that the slack basis is feasible"
        );
      }
      rows.push({ coeff: matrix[r], rhs: limits[r] === 0 ? 0 : limits[r] });
    }
    for (j = 0; j < n; j++) {
      if (upper[j] === Infinity) continue;
      if (upper[j] < -1e-9) {
        return infeasibleResult("u[" + j + "] is negative, but x >= 0");
      }
      var boundCoeff = new Array(n);
      for (i = 0; i < n; i++) boundCoeff[i] = i === j ? 1 : 0;
      rows.push({ coeff: boundCoeff, rhs: upper[j] === 0 ? 0 : upper[j] });
    }

    var rowCount = rows.length;
    var colCount = n + rowCount; /* structural variables + one slack per row */

    /* tableau rows 0..rowCount-1 are constraints; row rowCount is z. */
    var tableau = new Array(rowCount + 1);
    for (r = 0; r <= rowCount; r++) {
      tableau[r] = new Array(colCount + 1);
      for (j = 0; j <= colCount; j++) tableau[r][j] = 0;
    }

    for (r = 0; r < rowCount; r++) {
      var source = rows[r].coeff;
      for (j = 0; j < n; j++) tableau[r][j] = source[j];
      tableau[r][n + r] = 1; /* slack for this row */
      tableau[r][colCount] = rows[r].rhs;
    }
    for (j = 0; j < n; j++) tableau[rowCount][j] = -cost[j];

    /* --- initial basis: every row's slack --------------------------- */
    var basis = new Array(rowCount);
    for (r = 0; r < rowCount; r++) basis[r] = n + r;

    var iterations = 0;
    var maxIterations = 100 + 50 * (colCount + rowCount);

    /* --- revised-style dense simplex, Bland's rule ------------------- */
    for (;;) {
      var objective = tableau[rowCount];
      var entering = -1;
      for (j = 0; j < colCount; j++) {
        if (objective[j] < -REDUCED_COST_EPS) {
          entering = j;
          break;
        }
      }
      if (entering === -1) break; /* all reduced costs non-negative: optimal */

      if (iterations >= maxIterations) {
        return {
          status: "iteration_limit",
          value: null,
          x: null,
          duals: null,
          basis: basis.slice(),
          iterations: iterations,
          message: "Bland's rule did not converge within the iteration cap"
        };
      }

      /* Ratio test. Ties leave the lowest-index basic variable (Bland). */
      var leaving = -1;
      var bestRatio = Infinity;
      var tieTolerance = 0;
      for (r = 0; r < rowCount; r++) {
        var a = tableau[r][entering];
        if (a > PIVOT_EPS) {
          var ratio = tableau[r][colCount] / a;
          if (leaving === -1) {
            leaving = r;
            bestRatio = ratio;
            tieTolerance = RATIO_TIE_EPS * Math.max(1, Math.abs(ratio));
          } else {
            var diff = ratio - bestRatio;
            if (diff < -tieTolerance) {
              leaving = r;
              bestRatio = ratio;
              tieTolerance = RATIO_TIE_EPS * Math.max(1, Math.abs(ratio));
            } else if (diff <= tieTolerance && basis[r] < basis[leaving]) {
              leaving = r;
            }
          }
        }
      }

      if (leaving === -1) {
        return {
          status: "unbounded",
          value: Infinity,
          x: null,
          duals: null,
          basis: basis.slice(),
          iterations: iterations,
          message: "objective is unbounded above; add a finite upper bound or a bounding constraint"
        };
      }

      /* Pivot on (leaving, entering). */
      var pivotRow = tableau[leaving];
      var pivotElement = pivotRow[entering];
      for (j = 0; j <= colCount; j++) pivotRow[j] /= pivotElement;
      for (r = 0; r <= rowCount; r++) {
        if (r === leaving) continue;
        var target = tableau[r];
        var factor = target[entering];
        if (factor !== 0) {
          for (j = 0; j <= colCount; j++) target[j] -= factor * pivotRow[j];
        }
      }
      basis[leaving] = entering;
      iterations += 1;

      /* Clean tiny negative right-hand sides introduced by rounding. */
      for (r = 0; r < rowCount; r++) {
        var rhs = tableau[r][colCount];
        if (rhs < 0) {
          var tolerance = 1e-9 * (1 + Math.abs(rhs));
          if (rhs > -tolerance) tableau[r][colCount] = 0;
        }
      }
    }

    /* --- extract the solution ---------------------------------------- */
    var x = new Array(n);
    for (j = 0; j < n; j++) x[j] = 0;
    for (r = 0; r < rowCount; r++) {
      var basic = basis[r];
      if (basic < n) {
        var value = tableau[r][colCount];
        x[basic] = value > 0 ? value : 0;
      }
    }
    for (j = 0; j < n; j++) {
      if (x[j] < 0 && x[j] > -1e-12) x[j] = 0;
    }

    var objectiveValue = tableau[rowCount][colCount];
    if (Math.abs(objectiveValue) < 1e-12) objectiveValue = 0;

    /* At optimality the slack columns of the objective row hold the duals of
       the original constraints. They are reported for inspection; the shadow
       prices used by the dashboard come from shadowPrices() below, which
       re-solves as the brief requires. */
    var duals = new Array(m);
    for (r = 0; r < m; r++) {
      var dual = tableau[rowCount][n + r];
      if (dual < 0 && dual > -1e-9) dual = 0;
      duals[r] = dual;
    }

    return {
      status: "optimal",
      value: objectiveValue,
      x: x,
      duals: duals,
      basis: basis.slice(),
      iterations: iterations,
      message: "optimal"
    };
  }

  function infeasibleResult(message) {
    return {
      status: "infeasible",
      value: -Infinity,
      x: null,
      duals: null,
      basis: null,
      iterations: 0,
      message: message
    };
  }

  /* ------------------------------------------------------------------ */
  /* shadowPrices(problem)                                               */
  /*   Solves the model once, then once per constraint with that limit   */
  /*   raised by eps = 1e-4 * |limit| (1e-4 when the limit is zero).     */
  /* Returns { status, value, x, duals, constraints: [...] }.            */
  /*   Each constraints entry:                                           */
  /*     { index, limit, eps, vBase, vPerturbed, delta, price, status }  */
  /* ------------------------------------------------------------------ */
  function shadowPrices(problem) {
    var base = solve(problem);
    var result = {
      status: base.status,
      value: base.value,
      x: base.x,
      duals: base.duals,
      iterations: base.iterations,
      constraints: [],
      message: base.message
    };
    if (base.status !== "optimal") return result;

    var limits = problem.b != null ? problem.b : [];
    var m = limits.length;
    for (var r = 0; r < m; r++) {
      var limit = limits[r];
      var eps = limit === 0 ? EPSILON_FRACTION : Math.abs(limit) * EPSILON_FRACTION;
      var perturbedB = limits.slice();
      perturbedB[r] = limit + eps;

      var pert = solve({
        c: problem.c,
        A_ub: problem.A_ub != null ? problem.A_ub : problem.A,
        b: perturbedB,
        u: problem.u != null ? problem.u : problem.upper
      });

      var entry = {
        index: r,
        limit: limit,
        eps: eps,
        vBase: base.value,
        vPerturbed: null,
        delta: null,
        price: null,
        status: pert.status
      };

      if (pert.status === "optimal") {
        entry.vPerturbed = pert.value;
        entry.delta = pert.value - base.value;
        /* Rounding-level negative changes are not real: relaxing a limit
           cannot reduce the optimum. Treat |delta| < 1e-6 as exactly zero. */
        if (Math.abs(entry.delta) < 1e-6) entry.delta = 0;
        entry.price = entry.delta / eps;
        if (entry.price < 0 && entry.price > -1e-6) entry.price = 0;
        if (entry.delta === 0) entry.price = 0;
      }

      result.constraints.push(entry);
    }
    return result;
  }

  return {
    solve: solve,
    shadowPrices: shadowPrices,
    /* Exposed so callers and tests can reason about the finite-difference
       step without duplicating the constant. */
    epsilonFraction: EPSILON_FRACTION,
    tolerance: {
      pivot: PIVOT_EPS,
      reducedCost: REDUCED_COST_EPS,
      ratioTie: RATIO_TIE_EPS
    }
  };
});
