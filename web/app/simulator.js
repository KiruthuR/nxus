/* Public resource-and-allocation simulator.
   All calculations run locally against the embedded, synthetic scenario. */
(function (root) {
  "use strict";

  function buildProblem(scenario, limits) {
    return {
      c: scenario.activities.map(function (activity) {
        return activity.modeled_benefit;
      }),
      A_ub: scenario.constraints.map(function (constraint) {
        return scenario.activities.map(function (activity) {
          return activity.resource_use[constraint.id];
        });
      }),
      b: scenario.constraints.map(function (constraint) {
        return limits[constraint.id];
      }),
      u: scenario.activities.map(function (activity) {
        return activity.upper_bound;
      })
    };
  }

  function evaluate(scenario, limits, lp) {
    var problem = buildProblem(scenario, limits);
    var solved = lp.shadowPrices(problem);
    if (!solved || solved.status !== "optimal") {
      return {
        status: solved ? solved.status : "failure",
        message: solved ? solved.message : "solver unavailable",
        problem: problem
      };
    }

    var activities = scenario.activities.map(function (activity, index) {
      return {
        id: activity.id,
        label: activity.label,
        level: solved.x[index],
        upperBound: activity.upper_bound,
        benefit: activity.modeled_benefit,
        contribution: activity.modeled_benefit * solved.x[index]
      };
    });

    var constraints = scenario.constraints.map(function (constraint, index) {
      var used = 0;
      scenario.activities.forEach(function (activity, activityIndex) {
        used += activity.resource_use[constraint.id] * solved.x[activityIndex];
      });
      var limit = limits[constraint.id];
      var slack = limit - used;
      var tolerance = Math.max(1e-7, Math.abs(limit) * 1e-9);
      if (Math.abs(slack) <= tolerance) slack = 0;
      var price = solved.constraints[index];
      return {
        id: constraint.id,
        label: constraint.label,
        unit: constraint.unit,
        limit: limit,
        used: used,
        slack: slack,
        binding: slack === 0,
        shadowPrice: price.price,
        epsilon: price.eps,
        valueBase: price.vBase,
        valuePerturbed: price.vPerturbed,
        delta: price.delta
      };
    });

    var allocations = scenario.allocation_rules.map(function (rule) {
      var roles = {};
      Object.keys(rule.shares).forEach(function (role) {
        roles[role] = solved.value * rule.shares[role];
      });
      return {
        id: rule.id,
        title: rule.title,
        version: rule.version,
        authority: rule.authority,
        formula: rule.formula,
        shares: rule.shares,
        roles: roles,
        contestNote: rule.contest_note
      };
    });

    return {
      status: "optimal",
      message: "optimal",
      objectiveValue: solved.value,
      activities: activities,
      constraints: constraints,
      allocations: allocations,
      problem: problem
    };
  }

  function defaultLimits(scenario) {
    var limits = {};
    scenario.constraints.forEach(function (constraint) {
      limits[constraint.id] = constraint.limit;
    });
    return limits;
  }

  function format(value, decimals) {
    if (typeof value !== "number" || !isFinite(value)) return "—";
    return new Intl.NumberFormat("en-GB", {
      maximumFractionDigits: decimals == null ? 2 : decimals,
      minimumFractionDigits: 0
    }).format(value);
  }

  function start() {
    var scenario = root.nxus.publicScenario;
    var lp = root.nxus.lp;
    if (!scenario || !lp) {
      var error = document.getElementById("simulator-error");
      if (error) error.hidden = false;
      return;
    }

    var currentLimits = defaultLimits(scenario);
    var controls = {};
    var controlHost = document.getElementById("limit-controls");
    var controlState = document.getElementById("control-state");
    var activityBody = document.getElementById("activity-results");
    var resourceBody = document.getElementById("resource-results");
    var allocationBody = document.getElementById("allocation-results");

    function make(tag, className, text) {
      var node = document.createElement(tag);
      if (className) node.className = className;
      if (text != null) node.textContent = String(text);
      return node;
    }

    function addCell(row, value, label, className) {
      var cell = make("td", className, value);
      if (label) cell.setAttribute("data-label", label);
      row.appendChild(cell);
    }

    function renderControls() {
      Object.keys(scenario.controls).forEach(function (key) {
        var config = scenario.controls[key];
        var constraint = scenario.constraints.filter(function (item) {
          return item.id === key;
        })[0];
        var wrapper = make("div", "control");
        var heading = make("div", "control-head");
        var label = make("label", "", constraint.label + " limit");
        var output = make("output", "control-output", format(config.value, 0) + " " + constraint.unit);
        var input = document.createElement("input");
        input.type = "range";
        input.id = "limit-" + key;
        input.min = String(config.min);
        input.max = String(config.max);
        input.step = String(config.step);
        input.value = String(config.value);
        input.setAttribute("aria-describedby", "help-" + key);
        label.htmlFor = input.id;
        output.htmlFor = input.id;
        output.id = "output-" + key;
        var help = make("p", "control-help", "Synthetic hard limit; changing it only changes this modeled scenario.");
        help.id = "help-" + key;
        heading.appendChild(label);
        heading.appendChild(output);
        wrapper.appendChild(heading);
        wrapper.appendChild(input);
        wrapper.appendChild(help);
        controlHost.appendChild(wrapper);
        controls[key] = input;
        input.addEventListener("input", function () {
          currentLimits[key] = Number(input.value);
          output.textContent = format(currentLimits[key], 0) + " " + constraint.unit;
          render();
        });
      });
    }

    function render() {
      var result = evaluate(scenario, currentLimits, lp);
      if (result.status !== "optimal") {
        controlState.textContent = "The model could not find an optimal result: " + result.message;
        return;
      }

      document.getElementById("objective-value").textContent = format(result.objectiveValue, 2) + " MVU";
      controlState.textContent =
        "Updated modeled objective: " + format(result.objectiveValue, 2) +
        " MVU. Model output, not a measurement.";

      while (activityBody.firstChild) activityBody.removeChild(activityBody.firstChild);
      result.activities.forEach(function (activity) {
        var row = document.createElement("tr");
        var name = make("th", "", activity.label);
        name.scope = "row";
        row.appendChild(name);
        addCell(row, format(activity.level, 2), "Modeled level");
        addCell(row, format(activity.upperBound, 0), "Upper bound");
        addCell(row, format(activity.benefit, 2) + " MVU / unit", "Benefit coefficient");
        activityBody.appendChild(row);
      });

      while (resourceBody.firstChild) resourceBody.removeChild(resourceBody.firstChild);
      result.constraints.forEach(function (constraint) {
        var row = document.createElement("tr");
        var name = make("th", "", constraint.label);
        name.scope = "row";
        row.appendChild(name);
        addCell(row, format(constraint.limit, 2) + " " + constraint.unit, "Limit");
        addCell(row, format(constraint.used, 2) + " " + constraint.unit, "Used");
        addCell(row, format(constraint.slack, 2) + " " + constraint.unit, "Headroom");
        addCell(row, constraint.binding ? "Binding" : "Headroom", "State", constraint.binding ? "state-binding" : "state-slack");
        addCell(row, format(constraint.shadowPrice, 4) + " MVU / " + constraint.unit, "Shadow price");
        resourceBody.appendChild(row);
      });

      while (allocationBody.firstChild) allocationBody.removeChild(allocationBody.firstChild);
      result.allocations.forEach(function (allocation) {
        var row = document.createElement("tr");
        var name = make("th", "", allocation.title);
        name.scope = "row";
        row.appendChild(name);
        addCell(row, format(allocation.shares.operator * 100, 0) + "%", "Operator share");
        addCell(row, format(allocation.roles.operator, 2) + " MVU", "Operator");
        addCell(row, format(allocation.shares.contributors * 100, 0) + "%", "Contributor share");
        addCell(row, format(allocation.roles.contributors, 2) + " MVU", "Contributors");
        allocationBody.appendChild(row);
      });
    }

    function runRecord() {
      var result = evaluate(scenario, currentLimits, lp);
      if (result.status !== "optimal") return null;
      return {
        record_type: "nxus_public_simulator_run",
        scenario: {
          id: scenario.scenario.id,
          version: scenario.scenario.version,
          status: scenario.scenario.status,
          synthetic: scenario.scenario.synthetic,
          source_note: scenario.scenario.source_note
        },
        inputs: {
          limits: Object.assign({}, currentLimits),
          activity_coefficients: scenario.activities,
          allocation_rules: scenario.allocation_rules
        },
        outputs: {
          status: result.status,
          objective_value: result.objectiveValue,
          activity_levels: result.activities.map(function (activity) {
            return { id: activity.id, level: activity.level, unit: "service units" };
          }),
          resource_use: result.constraints.map(function (constraint) {
            return {
              id: constraint.id,
              used: constraint.used,
              limit: constraint.limit,
              slack: constraint.slack,
              unit: constraint.unit,
              shadow_price: constraint.shadowPrice,
              shadow_price_unit: "MVU / " + constraint.unit,
              finite_difference: {
                epsilon: constraint.epsilon,
                value_at_limit: constraint.valueBase,
                value_after_relaxation: constraint.valuePerturbed,
                change_in_value: constraint.delta
              }
            };
          }),
          allocations: result.allocations
        },
        caveat: "Synthetic model outputs only. This record is not measured evidence, a market price, a payment, a fairness finding, or an ownership record."
      };
    }

    function downloadRecord() {
      var record = runRecord();
      if (!record) return;
      var blob = new Blob([JSON.stringify(record, null, 2) + "\n"], { type: "application/json" });
      var url = URL.createObjectURL(blob);
      var link = document.createElement("a");
      link.href = url;
      link.download = "nxus-synthetic-simulator-run.json";
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.setTimeout(function () {
        URL.revokeObjectURL(url);
      }, 1000);
    }

    document.getElementById("reset-controls").addEventListener("click", function () {
      Object.keys(scenario.controls).forEach(function (key) {
        currentLimits[key] = scenario.controls[key].value;
        controls[key].value = String(currentLimits[key]);
        var constraint = scenario.constraints.filter(function (item) {
          return item.id === key;
        })[0];
        document.getElementById("output-" + key).textContent =
          format(currentLimits[key], 0) + " " + constraint.unit;
      });
      render();
    });
    document.getElementById("download-run").addEventListener("click", downloadRecord);

    renderControls();
    render();
  }

  root.nxus = root.nxus || {};
  root.nxus.simulator = {
    buildProblem: buildProblem,
    evaluate: evaluate,
    defaultLimits: defaultLimits
  };

  if (typeof module === "object" && module.exports) {
    module.exports = root.nxus.simulator;
  } else if (typeof document !== "undefined") {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
    else start();
  }
})(typeof self !== "undefined" ? self : this);
