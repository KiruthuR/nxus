/* nxus lp tests — run from the repository root (nxus/):

       node web/app/tests/lp.test.js

   No test framework, no dependencies. Exits 0 when every check passes and 1
   otherwise.

   What is covered:
   1. the analytic LP from the brief: max 3x + 2y  s.t.  x + y <= 10, x <= 8
      -> objective 28, duals 2 and 1 (both from the tableau and from the
      finite-difference re-solve);
   2. a non-binding constraint -> shadow price 0;
   3. finite upper bounds are respected, can bind the optimum, and missing
      bounds mean unbounded; a negative bound is infeasible against x >= 0;
   4. 200 seeded random LPs (2-4 variables, 2-4 constraints, finite bounds)
      whose simplex objective is compared with brute-force vertex enumeration
      to 1e-7;
   5. the embedded cotton scenario reproduces the brief's baseline;
   6. claim arithmetic and clearing match the brief;
   7. if nxus/data/fixtures.json exists, the JS solve is cross-checked against
      the Python engine's output (1e-6; 5e-5 for the two ratios the engine
      rounds to four decimal places);
   8. if nxus/data/scenario.json exists, the embedded scenario.js numbers are
      checked field by field against it.
*/
"use strict";

var assert = require("assert");
var fs = require("fs");
var path = require("path");

var lp = require("../lp.js");
var scenario = require("../scenario.js");
var app = require("../app.js");

/* ------------------------------------------------------------------ */
/* Tiny test harness                                                   */
/* ------------------------------------------------------------------ */

var passed = 0;
var failed = 0;

function test(name, fn) {
  try {
    fn();
    passed += 1;
    console.log("ok   " + name);
  } catch (error) {
    failed += 1;
    console.log("FAIL " + name);
    console.log("     " + (error && error.message ? error.message : String(error)));
  }
}

function close(actual, expected, tolerance, label) {
  if (typeof actual !== "number" || !isFinite(actual)) {
    throw new Error(label + ": expected a finite number, got " + actual);
  }
  var difference = Math.abs(actual - expected);
  if (!(difference <= tolerance)) {
    throw new Error(
      label + ": expected " + expected + " (±" + tolerance + "), got " + actual +
      " (|difference| " + difference + ")"
    );
  }
}

/* 1e-6 absolute-or-relative, used for the fixtures cross-check. */
function closeRelative(actual, expected, relative, label) {
  close(actual, expected, relative * Math.max(1, Math.abs(expected)), label);
}

/* ------------------------------------------------------------------ */
/* Helpers                                                             */
/* ------------------------------------------------------------------ */

function dot(a, b) {
  var total = 0;
  for (var i = 0; i < a.length; i++) total += a[i] * b[i];
  return total;
}

function activityById(id) {
  for (var i = 0; i < scenario.activities.length; i++) {
    if (scenario.activities[i].id === id) return scenario.activities[i];
  }
  return null;
}

function resultMap(result) {
  var map = {};
  result.constraints.forEach(function (constraint) {
    map[constraint.id] = constraint;
  });
  return map;
}

function mixMap(result) {
  var map = {};
  result.activities.forEach(function (activity) {
    map[activity.id] = activity.hectares;
  });
  return map;
}

/* ------------------------------------------------------------------ */
/* Seeded PRNG (mulberry32) and brute-force vertex enumeration        */
/* ------------------------------------------------------------------ */

function mulberry32(seed) {
  var state = seed >>> 0;
  return function () {
    state = (state + 0x6d2b79f5) >>> 0;
    var t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function randomInt(rng, low, high) {
  return low + Math.floor(rng() * (high - low + 1));
}

/* Solve an n x n linear system with partial pivoting. Returns null if the
   system is singular at floating-point precision. */
function solveLinearSystem(matrix, rhs) {
  var n = rhs.length;
  var m = [];
  var x = [];
  var i, j, k;
  for (i = 0; i < n; i++) {
    m.push(matrix[i].slice());
    x.push(rhs[i]);
  }

  for (var column = 0; column < n; column++) {
    var pivotRow = column;
    for (i = column + 1; i < n; i++) {
      if (Math.abs(m[i][column]) > Math.abs(m[pivotRow][column])) pivotRow = i;
    }
    if (Math.abs(m[pivotRow][column]) < 1e-12) return null;
    if (pivotRow !== column) {
      var swapRow = m[pivotRow];
      m[pivotRow] = m[column];
      m[column] = swapRow;
      var swapValue = x[pivotRow];
      x[pivotRow] = x[column];
      x[column] = swapValue;
    }
    var pivot = m[column][column];
    for (i = column + 1; i < n; i++) {
      var factor = m[i][column] / pivot;
      if (factor !== 0) {
        for (j = column; j < n; j++) m[i][j] -= factor * m[column][j];
        x[i] -= factor * x[column];
      }
    }
  }

  var solution = new Array(n);
  for (i = n - 1; i >= 0; i--) {
    var value = x[i];
    for (j = i + 1; j < n; j++) value -= m[i][j] * solution[j];
    solution[i] = value / m[i][i];
  }
  return solution;
}

function forEachCombination(total, choose, callback) {
  var indices = [];
  function recurse(start) {
    if (indices.length === choose) {
      callback(indices.slice());
      return;
    }
    for (var i = start; i < total; i++) {
      indices.push(i);
      recurse(i + 1);
      indices.pop();
    }
  }
  recurse(0);
}

/* Enumerate every vertex of { x >= 0, A x <= b, x <= u } by choosing n active
   inequalities, solving for x, and keeping the feasible solutions. Returns the
   best objective value found, or null if no vertex was found. */
function bruteForceValue(problem) {
  var n = problem.c.length;
  var A = problem.A_ub;
  var b = problem.b;
  var upper = problem.u;
  var i;

  var rows = [];
  for (i = 0; i < A.length; i++) rows.push({ coeff: A[i].slice(), rhs: b[i] });
  for (i = 0; i < n; i++) {
    var upperCoeff = [];
    var lowerCoeff = [];
    for (var j = 0; j < n; j++) {
      upperCoeff.push(i === j ? 1 : 0);
      lowerCoeff.push(i === j ? 1 : 0);
    }
    rows.push({ coeff: upperCoeff, rhs: upper[i] });
    rows.push({ coeff: lowerCoeff, rhs: 0 });
  }

  var best = null;
  forEachCombination(rows.length, n, function (combination) {
    var matrix = [];
    var rhs = [];
    for (var k = 0; k < combination.length; k++) {
      matrix.push(rows[combination[k]].coeff);
      rhs.push(rows[combination[k]].rhs);
    }
    var x = solveLinearSystem(matrix, rhs);
    if (!x) return;

    for (var v = 0; v < n; v++) {
      if (x[v] < -1e-7) return;
      if (x[v] > upper[v] + 1e-7) return;
    }
    for (var row = 0; row < A.length; row++) {
      if (dot(A[row], x) > b[row] + 1e-7) return;
    }

    var value = dot(problem.c, x);
    if (best === null || value > best) best = value;
  });
  return best;
}

/* ------------------------------------------------------------------ */
/* 1. The analytic case from the brief                                */
/* ------------------------------------------------------------------ */

console.log("nxus linear-program tests — node " + process.version);
console.log("");

test("analytic: max 3x + 2y  s.t.  x + y <= 10, x <= 8  ->  28 with duals 2 and 1", function () {
  var problem = { c: [3, 2], A_ub: [[1, 1], [1, 0]], b: [10, 8] };
  var solution = lp.solve(problem);

  assert.strictEqual(solution.status, "optimal", solution.message);
  close(solution.value, 28, 1e-9, "objective");
  close(solution.x[0], 8, 1e-9, "x");
  close(solution.x[1], 2, 1e-9, "y");
  close(solution.duals[0], 2, 1e-9, "tableau dual of x + y <= 10");
  close(solution.duals[1], 1, 1e-9, "tableau dual of x <= 8");

  var priced = lp.shadowPrices(problem);
  close(priced.constraints[0].price, 2, 1e-6, "finite-difference price of x + y <= 10");
  close(priced.constraints[1].price, 1, 1e-6, "finite-difference price of x <= 8");
  close(priced.constraints[0].eps, 10 * 1e-4, 1e-15, "epsilon = 1e-4 of the limit");
  close(priced.constraints[1].eps, 8 * 1e-4, 1e-15, "epsilon = 1e-4 of the second limit");
});

/* ------------------------------------------------------------------ */
/* 2. Slack constraints are worth nothing                             */
/* ------------------------------------------------------------------ */

test("a constraint with slack has a zero shadow price", function () {
  var problem = { c: [3, 2], A_ub: [[1, 1], [1, 0], [0, 1]], b: [10, 8, 50] };
  var solution = lp.solve(problem);
  assert.strictEqual(solution.status, "optimal", solution.message);
  close(solution.value, 28, 1e-9, "objective is unchanged by the slack row");

  var priced = lp.shadowPrices(problem);
  close(priced.constraints[2].price, 0, 1e-9, "shadow price of y <= 50");
  close(priced.constraints[2].delta, 0, 1e-9, "delta V for the slack row");
  close(priced.constraints[2].vPerturbed, priced.constraints[2].vBase, 1e-9, "V(b + eps) equals V(b)");
  close(priced.constraints[0].price, 2, 1e-6, "binding price is still reported");
});

/* ------------------------------------------------------------------ */
/* 3. Finite upper bounds                                             */
/* ------------------------------------------------------------------ */

test("finite upper bounds are respected and can bind the optimum", function () {
  var atBounds = lp.solve({ c: [5, 4], A_ub: [], b: [], u: [2, 3] });
  assert.strictEqual(atBounds.status, "optimal", atBounds.message);
  close(atBounds.value, 22, 1e-9, "value at the bounds");
  close(atBounds.x[0], 2, 1e-9, "x at its upper bound");
  close(atBounds.x[1], 3, 1e-9, "y at its upper bound");

  var boundTighterThanConstraint = lp.solve({ c: [5], A_ub: [[1]], b: [10], u: [4] });
  assert.strictEqual(boundTighterThanConstraint.status, "optimal");
  close(boundTighterThanConstraint.value, 20, 1e-9, "x <= 4 dominates x <= 10");
  close(boundTighterThanConstraint.x[0], 4, 1e-9, "x sits at its bound");

  var mixture = lp.solve({ c: [4, 1], A_ub: [[1, 1]], b: [3], u: [2, Infinity] });
  assert.strictEqual(mixture.status, "optimal");
  close(mixture.value, 9, 1e-9, "mixed finite and infinite bounds (4 x 2 + 1 x 1)");
  close(mixture.x[0], 2, 1e-9, "finite bound used first");
  close(mixture.x[1], 1, 1e-9, "remaining capacity allocated");
});

test("unbounded and infeasible problems are detected", function () {
  var unbounded = lp.solve({ c: [1], A_ub: [[-1]], b: [0] });
  assert.strictEqual(unbounded.status, "unbounded", "x - s = 0 with a positive objective is unbounded");

  var infeasible = lp.solve({ c: [1], A_ub: [], b: [], u: [-1] });
  assert.strictEqual(infeasible.status, "infeasible", "x <= -1 contradicts x >= 0");
});

/* ------------------------------------------------------------------ */
/* 4. Brute force on random small LPs                                 */
/* ------------------------------------------------------------------ */

test("brute-force vertex enumeration matches the simplex on 200 random LPs", function () {
  var rng = mulberry32(20261213);
  var cases = 200;

  for (var caseIndex = 0; caseIndex < cases; caseIndex++) {
    var n = randomInt(rng, 2, 4);
    var m = randomInt(rng, 2, 4);
    var problem = { c: [], A_ub: [], b: [], u: [] };
    var i, j;

    for (j = 0; j < n; j++) problem.c.push(randomInt(rng, -5, 12));
    for (i = 0; i < m; i++) {
      var row = [];
      for (j = 0; j < n; j++) row.push(randomInt(rng, -4, 8));
      problem.A_ub.push(row);
      problem.b.push(randomInt(rng, 0, 15)); /* b >= 0, as the solver requires */
    }
    for (j = 0; j < n; j++) problem.u.push(randomInt(rng, 1, 10)); /* finite bounds */

    var solution = lp.solve(problem);
    if (solution.status !== "optimal") {
      throw new Error("case " + caseIndex + " status " + solution.status + ": " + JSON.stringify(problem));
    }

    for (j = 0; j < n; j++) {
      if (solution.x[j] < -1e-7 || solution.x[j] > problem.u[j] + 1e-7) {
        throw new Error("case " + caseIndex + " violates bounds: x = " + JSON.stringify(solution.x));
      }
    }
    for (i = 0; i < m; i++) {
      if (dot(problem.A_ub[i], solution.x) > problem.b[i] + 1e-7) {
        throw new Error("case " + caseIndex + " violates constraint " + i);
      }
    }
    close(dot(problem.c, solution.x), solution.value, 1e-7, "case " + caseIndex + " objective equals c.x");

    var bruteForce = bruteForceValue(problem);
    if (bruteForce === null) throw new Error("case " + caseIndex + ": brute force found no vertex");
    close(solution.value, bruteForce, 1e-7, "case " + caseIndex + " simplex vs brute-force objective");
  }
});

/* ------------------------------------------------------------------ */
/* 5. The cotton scenario and the brief's baseline                    */
/* ------------------------------------------------------------------ */

test("baseline cotton scenario reproduces brief section 9", function () {
  var values = app.defaultControlValues(scenario);
  var result = app.evaluate(scenario, values, lp);
  assert.strictEqual(result.status, "optimal", result.message);

  /* objective: 900 * (1600/3.5) + 780 * (1900/3.5) */
  closeRelative(result.value, 834857.1428571429, 1e-9, "objective");
  close(result.value, 834857.1429, 1e-4, "objective ~ 834,857 USD");

  var mix = mixMap(result);
  close(mix.conventional_cotton, 1600 / 3.5, 1e-7, "conventional hectares");
  close(mix.regenerative_cotton, 1900 / 3.5, 1e-7, "regenerative hectares");
  close(mix.solar_lease, 0, 1e-9, "solar hectares");
  close(mix.restoration, 0, 1e-9, "revegetation hectares");

  var constraints = resultMap(result);
  close(constraints.land.price, 2862 / 3.5, 1e-6, "land shadow price ~ 817.71 USD/ha");
  close(constraints.carbon.price, 120 / 3.5, 1e-6, "carbon shadow price ~ 34.29 USD/tCO2e");
  close(constraints.water.price, 0, 1e-9, "water shadow price is zero");
  close(constraints.capital.price, 0, 1e-9, "capital shadow price is zero");

  assert.strictEqual(constraints.land.binding, true, "land binds");
  assert.strictEqual(constraints.carbon.binding, true, "carbon binds");
  assert.strictEqual(constraints.water.binding, false, "water has headroom");
  assert.strictEqual(constraints.capital.binding, false, "capital has headroom");

  close(constraints.land.used, 1000, 1e-6, "land used");
  close(constraints.carbon.used, 500, 1e-6, "net carbon used");
  close(constraints.water.used, 6022857.142857143, 1e-3, "water used");
  close(constraints.water.slack, 477142.857142857, 1e-3, "water headroom");
  close(constraints.capital.used, 663428.5714285714, 1e-3, "capital used");
  close(constraints.capital.slack, 236571.4285714286, 1e-3, "capital headroom");
});

test("water transitions: bind at 6.02m m3, carbon zero only below 4.61m m3, restoration below 3.93m", function () {
  var base = app.defaultControlValues(scenario);

  /* Above the threshold water has headroom and the baseline prices hold. */
  var above = resultMap(app.evaluate(scenario, Object.assign({}, base, { water: 6050000 }), lp));
  assert.strictEqual(above.water.binding, false, "water has headroom above baseline use");
  close(above.water.price, 0, 1e-9, "water price is zero above the threshold");
  close(above.carbon.price, 120 / 3.5, 1e-6, "carbon price is the baseline price above the threshold");

  /* Immediately below it, land, water and carbon all bind. */
  var justBelow = resultMap(app.evaluate(scenario, Object.assign({}, base, { water: 6000000 }), lp));
  assert.strictEqual(justBelow.land.binding, true, "land binds just below the water threshold");
  assert.strictEqual(justBelow.water.binding, true, "water binds just below the threshold");
  assert.strictEqual(justBelow.carbon.binding, true, "carbon still binds just below the threshold");
  close(justBelow.water.price, 0.0491903, 1e-4, "water price ~ 0.0492 USD/m3 just below the threshold");
  close(justBelow.carbon.price, 8.98785425, 1e-3, "carbon price ~ 8.99 USD/tCO2e just below the threshold");

  /* Carbon reaches zero only once solar reaches its 250 ha cap (~4.61m m3).
     In this regime water is worth about 6.7 cents per cubic metre. */
  var carbonSlack = resultMap(app.evaluate(scenario, Object.assign({}, base, { water: 4600000 }), lp));
  assert.strictEqual(carbonSlack.carbon.binding, false, "carbon is slack below ~4.61m m3");
  close(carbonSlack.carbon.price, 0, 1e-9, "carbon price is zero once solar reaches its cap");
  close(carbonSlack.water.price, 0.0666667, 1e-4, "water price ~ 0.0667 USD/m3 in this regime");
  close(mixMap(app.evaluate(scenario, Object.assign({}, base, { water: 4600000 }), lp)).solar_lease, 250, 1e-4, "solar at its upper bound");

  /* Below ~3.93m m3 revegetation enters and the water price rises. */
  var low = app.evaluate(scenario, Object.assign({}, base, { water: 3900000 }), lp);
  var lowConstraints = resultMap(low);
  assert.ok(mixMap(low).restoration > 0, "revegetation enters below ~3.93m m3");
  assert.strictEqual(lowConstraints.water.binding, true, "water binds");
  assert.strictEqual(lowConstraints.land.binding, true, "land still binds at 3.9m m3");
  close(lowConstraints.water.price, 0.140816, 1e-3, "water price rises to ~0.1408 USD/m3");

  /* At the bottom of the slider the mix is solar-heavy. */
  var dry = app.evaluate(scenario, Object.assign({}, base, { water: 3500000 }), lp);
  close(mixMap(dry).solar_lease, 250, 1e-4, "solar lease sits at its upper bound at the slider minimum");
});

/* ------------------------------------------------------------------ */
/* 6. Claim arithmetic and clearing                                   */
/* ------------------------------------------------------------------ */

test("claim arithmetic matches the brief: 140 -> 80.64 tCO2e, 20% -> 16.128", function () {
  var result = app.evaluate(scenario, app.defaultControlValues(scenario), lp);
  var claim = result.claim;
  var carbonPrice = 120 / 3.5;

  close(claim.grossDelta, 140, 1e-9, "gross change 40 ha x (2.4 + 1.1)");
  close(claim.quantity, 80.64, 1e-9, "quantity 140 x 0.8 x 0.8 x 0.9");
  close(claim.price, carbonPrice, 1e-6, "claim is priced at the live carbon shadow price");
  close(claim.value, 80.64 * carbonPrice, 1e-6, "claim value");
  close(claim.value, 2764.8, 1e-4, "claim value ~ 2,764.80 USD");
  close(claim.convertibleQuantity, 16.128, 1e-9, "convertible quantity 80.64 x 20%");
  close(claim.convertibleValue, 16.128 * carbonPrice, 1e-6, "convertible value");
  close(claim.convertibleValue, 552.96, 1e-4, "convertible value ~ 552.96 USD");

  /* When the carbon limit goes slack the claim keeps its quantity and loses
     its marginal value: the model is behaving, not the field changing. */
  var slackResult = app.evaluate(
    scenario,
    Object.assign({}, app.defaultControlValues(scenario), { water: 4250000 }),
    lp
  );
  close(slackResult.claim.quantity, 80.64, 1e-9, "quantity is unchanged when carbon is slack");
  close(slackResult.claim.value, 0, 1e-9, "claim value is zero at a zero carbon price");
});

test("clearing: gross 2,400 nets to 400, with the two efficiency measures", function () {
  var result = app.evaluate(scenario, app.defaultControlValues(scenario), lp);
  var clearing = result.clearing;

  close(clearing.gross, 2400, 1e-12, "gross obligations");
  close(clearing.settled, 400, 1e-12, "net value settled");
  close(clearing.absoluteNet, 800, 1e-12, "absolute net exposure");
  close(clearing.settlementEfficiency, 1 - 400 / 2400, 1e-12, "settlement efficiency = 1 - settled/gross");
  close(clearing.exposureReduction, 1 - 800 / 2400, 1e-12, "exposure reduction = 1 - abs net/gross");

  var nets = {};
  clearing.participants.forEach(function (participant) {
    nets[participant.id] = participant.net;
  });
  close(nets.cooperative, -400, 1e-12, "cooperative net position");
  close(nets.buyer, 50, 1e-12, "buyer net position");
  close(nets.input_supplier, 300, 1e-12, "input supplier net position");
  close(nets.lender, 50, 1e-12, "lender net position");

  assert.strictEqual(clearing.obligations.length, 4, "four bilateral obligations");
});

/* ------------------------------------------------------------------ */
/* 7. Cross-check against the Python engine's fixtures                */
/* ------------------------------------------------------------------ */

var fixturesPath = path.join(__dirname, "..", "..", "..", "data", "fixtures.json");
if (fs.existsSync(fixturesPath)) {
  test("embedded scenario agrees with nxus/data/fixtures.json to 1e-6", function () {
    var fixtures = JSON.parse(fs.readFileSync(fixturesPath, "utf8"));
    var result = app.evaluate(scenario, app.defaultControlValues(scenario), lp);
    var constraints = resultMap(result);
    var mix = mixMap(result);
    var claim = result.claim;
    var clearing = result.clearing;

    assert.strictEqual(scenario.id, fixtures.scenario_id, "scenario id");
    assert.strictEqual(fixtures.synthetic, true, "fixtures are marked synthetic");
    assert.strictEqual(fixtures.checks.value_matches, true, "engine's own value check passed");

    closeRelative(result.value, fixtures.solved.value, 1e-6, "objective");

    Object.keys(fixtures.solved.activities).forEach(function (id) {
      closeRelative(mix[id], fixtures.solved.activities[id], 1e-6, "hectares " + id);
    });

    fixtures.constraints.forEach(function (expected) {
      var actual = constraints[expected.id];
      assert.ok(actual, "constraint " + expected.id + " is present");
      closeRelative(actual.limit, expected.limit, 1e-6, expected.id + " limit");
      closeRelative(actual.used, expected.used, 1e-6, expected.id + " used");
      closeRelative(actual.slack, expected.slack, 1e-6, expected.id + " slack");
      assert.strictEqual(actual.binding, expected.binding, expected.id + " binding state");
      closeRelative(actual.price, expected.shadow_price, 1e-6, expected.id + " shadow price");
    });

    var expectedClaim = fixtures.claim;
    closeRelative(claim.grossDelta, expectedClaim.gross_delta, 1e-6, "claim gross delta");
    closeRelative(claim.quantity, expectedClaim.quantity, 1e-6, "claim quantity");
    closeRelative(claim.price, expectedClaim.shadow_price, 1e-6, "claim shadow price");
    closeRelative(claim.value, expectedClaim.value, 1e-6, "claim value");
    closeRelative(claim.conversionLimit, expectedClaim.conversion_limit, 1e-6, "conversion limit");
    closeRelative(claim.convertibleQuantity, expectedClaim.convertible_quantity, 1e-6, "convertible quantity");
    closeRelative(claim.convertibleValue, expectedClaim.convertible_value, 1e-6, "convertible value");

    var expectedClearing = fixtures.clearing;
    closeRelative(clearing.gross, expectedClearing.gross, 1e-6, "clearing gross");
    closeRelative(clearing.settled, expectedClearing.settlement_value, 1e-6, "clearing settlement value");
    closeRelative(clearing.absoluteNet, expectedClearing.abs_net, 1e-6, "clearing absolute net exposure");
    /* The engine rounds these two ratios to four decimal places by design. */
    close(clearing.settlementEfficiency, expectedClearing.settlement_efficiency, 5e-5, "settlement efficiency");
    close(clearing.exposureReduction, expectedClearing.exposure_reduction, 5e-5, "exposure reduction");

    var nets = {};
    clearing.participants.forEach(function (participant) {
      nets[participant.id] = participant.net;
    });
    Object.keys(expectedClearing.net_positions).forEach(function (id) {
      closeRelative(nets[id], expectedClearing.net_positions[id], 1e-6, "net position " + id);
    });
  });
} else {
  console.log("skip fixtures cross-check: nxus/data/fixtures.json not present");
}

/* ------------------------------------------------------------------ */
/* 8. Cross-check against nxus/data/scenario.json                     */
/* ------------------------------------------------------------------ */

var scenarioJsonPath = path.join(__dirname, "..", "..", "..", "data", "scenario.json");
if (fs.existsSync(scenarioJsonPath)) {
  test("embedded scenario.js agrees with nxus/data/scenario.json", function () {
    var data = JSON.parse(fs.readFileSync(scenarioJsonPath, "utf8"));

    assert.strictEqual(scenario.id, data.scenario_id, "scenario id");
    assert.strictEqual(scenario.synthetic, true, "scenario is marked synthetic");

    /* activities: benefit, all four coefficients, and the upper bound */
    data.activities.forEach(function (expected) {
      var actual = activityById(expected.id);
      assert.ok(actual, "scenario.js has activity " + expected.id);
      close(actual.benefit, expected.benefit, 1e-12, expected.id + " benefit");
      close(actual.upperHa, expected.upper_bound, 1e-12, expected.id + " upper bound");
      ["land", "water", "carbon", "capital"].forEach(function (key) {
        close(actual.use[key], expected.resource_use[key], 1e-12, expected.id + " " + key);
      });
    });

    /* constraints */
    data.constraints.forEach(function (expected) {
      var actual = null;
      scenario.constraints.forEach(function (constraint) {
        if (constraint.id === expected.id) actual = constraint;
      });
      assert.ok(actual, "scenario.js has constraint " + expected.id);
      close(actual.limit, expected.limit, 1e-12, expected.id + " limit");
      assert.strictEqual(actual.label, expected.label, expected.id + " label");
      assert.strictEqual(actual.unit, expected.unit, expected.id + " unit");
    });

    /* claim: the gross delta is derived from the coefficients, and must equal
       the contribution delta written in the data file. */
    var derived = app.computeClaim(scenario, 0);
    close(derived.grossDelta, data.claim.contribution.delta, 1e-9, "claim gross delta");
    close(derived.additionality, data.claim.contribution.additionality, 1e-12, "additionality");
    close(derived.permanence, data.claim.contribution.permanence, 1e-12, "permanence");
    close(derived.leakage, data.claim.contribution.leakage, 1e-12, "leakage");
    close(derived.conversionLimit, data.claim.conversion_limit, 1e-12, "conversion limit");
    assert.strictEqual(scenario.claim.label, data.claim.contribution.label, "claim label");

    /* clearing: same four obligations and the same netting result */
    var expectedObligations = data.clearing.obligations.map(function (obligation) {
      return [obligation.from, obligation.to, obligation.value];
    }).sort();
    var actualObligations = scenario.obligations.map(function (obligation) {
      return [obligation.from, obligation.to, obligation.amount];
    }).sort();
    assert.deepStrictEqual(actualObligations, expectedObligations, "clearing obligations");

    var fromJson = app.computeClearing({
      participants: scenario.participants,
      obligations: data.clearing.obligations.map(function (obligation, index) {
        return {
          id: "json_" + index,
          from: obligation.from,
          to: obligation.to,
          label: obligation.label,
          amount: obligation.value
        };
      })
    });
    var fromEmbedded = app.computeClearing(scenario);
    close(fromEmbedded.gross, fromJson.gross, 1e-12, "clearing gross");
    close(fromEmbedded.settled, fromJson.settled, 1e-12, "clearing settled");
    close(fromEmbedded.absoluteNet, fromJson.absoluteNet, 1e-12, "clearing absolute net");
    close(fromEmbedded.settlementEfficiency, fromJson.settlementEfficiency, 1e-12, "settlement efficiency");
    close(fromEmbedded.exposureReduction, fromJson.exposureReduction, 1e-12, "exposure reduction");
    fromJson.participants.forEach(function (expected) {
      var actual = null;
      fromEmbedded.participants.forEach(function (participant) {
        if (participant.id === expected.id) actual = participant;
      });
      assert.ok(actual, "participant " + expected.id);
      close(actual.net, expected.net, 1e-12, "net position " + expected.id);
    });
  });
} else {
  console.log("skip scenario.json cross-check: nxus/data/scenario.json not present");
}

/* ------------------------------------------------------------------ */
/* Summary                                                            */
/* ------------------------------------------------------------------ */

console.log("");
console.log(passed + " passed, " + failed + " failed.");
if (failed > 0) {
  process.exitCode = 1;
}
