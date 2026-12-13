"use strict";

var assert = require("assert");
var fs = require("fs");
var path = require("path");
var lp = require("../lp.js");
var scenario = require("../public-scenario.js");
var simulator = require("../simulator.js");

var repoRoot = path.join(__dirname, "..", "..", "..");
var canonicalPath = path.join(repoRoot, "data", "public-scenario.json");
var hostedPath = path.join(__dirname, "..", "scenario-data.json");
var canonical = JSON.parse(fs.readFileSync(canonicalPath, "utf8"));
var hosted = JSON.parse(fs.readFileSync(hostedPath, "utf8"));

assert.deepStrictEqual(hosted, canonical, "static download is an exact copy of the repository scenario");
assert.deepStrictEqual(scenario, canonical, "embedded browser scenario matches the published JSON");
assert.strictEqual(scenario.scenario.synthetic, true, "scenario is explicitly synthetic");
assert.strictEqual(scenario.scenario.value_unit, "MVU (modeled value unit; not currency)");
assert.ok(scenario.scenario.audience.includes("public-interest technologists"));
assert.strictEqual(scenario.allocation_rules.length, 2, "exactly two allocation rules are published");

var limits = simulator.defaultLimits(scenario);
var baseline = simulator.evaluate(scenario, limits, lp);
assert.strictEqual(baseline.status, "optimal");
assert.ok(Math.abs(baseline.objectiveValue - 1360) < 1e-7);

var levels = {};
baseline.activities.forEach(function (activity) {
  levels[activity.id] = activity.level;
});
assert.ok(Math.abs(levels.basic_service - 100) < 1e-7);
assert.ok(Math.abs(levels.high_compute_service - 20) < 1e-7);

var resources = {};
baseline.constraints.forEach(function (constraint) {
  resources[constraint.id] = constraint;
});
assert.ok(Math.abs(resources.energy.used - 300) < 1e-7);
assert.strictEqual(resources.energy.slack, 0);
assert.ok(Math.abs(resources.energy.shadowPrice - 3.6) < 1e-6);
assert.ok(Math.abs(resources.water.used - 160) < 1e-7);
assert.strictEqual(resources.water.slack, 20);
assert.strictEqual(resources.water.shadowPrice, 0);

var allocations = {};
baseline.allocations.forEach(function (allocation) {
  allocations[allocation.id] = allocation;
  var total = allocation.roles.operator + allocation.roles.contributors;
  assert.ok(Math.abs(total - baseline.objectiveValue) < 1e-7, allocation.id + " preserves the modeled total");
});
assert.strictEqual(allocations.operator_contributor_80_20_v1.roles.operator, 1088);
assert.strictEqual(allocations.operator_contributor_80_20_v1.roles.contributors, 272);
assert.strictEqual(allocations.equal_operator_contributor_50_50_v1.roles.operator, 680);
assert.strictEqual(allocations.equal_operator_contributor_50_50_v1.roles.contributors, 680);

var changedLimits = Object.assign({}, limits, { energy: 400, water: 300 });
var changed = simulator.evaluate(scenario, changedLimits, lp);
assert.strictEqual(changed.status, "optimal");
assert.ok(changed.objectiveValue > baseline.objectiveValue, "relaxing binding energy raises the modeled objective");
assert.ok(Math.abs(changed.objectiveValue - 1720) < 1e-6);
assert.ok(Math.abs(changed.allocations[0].roles.operator - changed.objectiveValue * 0.8) < 1e-7);
changed.constraints.forEach(function (constraint) {
  assert.ok(constraint.used <= constraint.limit + 1e-7, constraint.id + " remains feasible after changing a limit");
});

console.log("Public simulator tests passed: data parity, synthetic status, baseline, shadow prices, allocation rules and sensitivity.");
