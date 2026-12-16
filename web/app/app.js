/* nxus app.js — the dashboard.

   Behaviour only: build the model from the embedded scenario, solve it, and
   paint the three panels. All numbers come from lp.js on every control change;
   nothing is fetched, stored or hardcoded. The page works from file://.

   This file also exposes its pure functions (buildProblem, computeClaim,
   computeClearing, evaluate, formatters) as window.nxus.app in the browser and
   as module.exports under Node, so tests/lp.test.js exercises exactly the code
   the dashboard runs. DOM work only starts when a document exists.
*/
(function (root) {
  "use strict";

  var MINUS = "\u2212"; /* proper minus sign for display */
  var PRICE_DP = 4;
  var MONEY_DP = 2;

  /* ================================================================== */
  /* Formatting — no libraries, no locale surprises.                    */
  /* ================================================================== */

  function isNumber(value) {
    return typeof value === "number" && isFinite(value);
  }

  function groupThousands(integerText) {
    return integerText.replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  }

  function formatNumber(value, decimals) {
    if (!isNumber(value) || decimals == null) return "\u2014";
    var dp = Math.max(0, Math.min(20, decimals));
    var negative = value < 0;
    var fixed = Math.abs(value).toFixed(dp);
    var parts = fixed.split(".");
    var text = groupThousands(parts[0]);
    if (dp > 0) text += "." + parts[1];
    if (negative && parseFloat(fixed) !== 0) text = MINUS + text;
    return text;
  }

  /* Format a small quantity (epsilon, a difference) without pointless zeros. */
  function formatSmart(value, maxDecimals) {
    if (!isNumber(value)) return "\u2014";
    var max = maxDecimals == null ? 6 : maxDecimals;
    var abs = Math.abs(value);
    var dp = max;
    if (abs >= 1) dp = Math.min(max, 2);
    else if (abs >= 0.01) dp = Math.min(max, 6);
    var text = formatNumber(value, dp);
    if (text.indexOf(".") >= 0) {
      text = text.replace(/0+$/, "").replace(/\.$/, "");
    }
    return text;
  }

  function formatPercent(fraction, decimals) {
    if (!isNumber(fraction)) return "\u2014";
    return formatNumber(fraction * 100, decimals == null ? 2 : decimals) + "%";
  }

  function formatSigned(value, decimals) {
    if (!isNumber(value)) return "\u2014";
    var text = formatNumber(value, decimals);
    return value > 0 ? "+" + text : text;
  }

  var CONSTRAINT_DECIMALS = { land: 1, water: 0, carbon: 1, capital: 0 };

  function constraintDecimals(constraint) {
    return Object.prototype.hasOwnProperty.call(CONSTRAINT_DECIMALS, constraint.id)
      ? CONSTRAINT_DECIMALS[constraint.id]
      : 2;
  }

  /* The scenario data uses plain "m3" so it can stay identical to
     nxus/data/scenario.json; the page renders the superscript. */
  function displayUnit(unit) {
    return unit === "m3" ? "m\u00B3" : unit;
  }

  function formatConstraintValue(constraint, value) {
    if (!isNumber(value)) return "\u2014";
    return formatNumber(value, constraintDecimals(constraint)) + " " + displayUnit(constraint.unit);
  }

  function priceUnit(constraint) {
    if (constraint.id === "capital") return "USD/USD";
    return "USD/" + displayUnit(constraint.unit);
  }

  /* ================================================================== */
  /* Pure model code (shared with the tests).                           */
  /* ================================================================== */

  function defaultControlValues(scenario) {
    var values = {};
    Object.keys(scenario.controls).forEach(function (key) {
      values[key] = scenario.controls[key].value;
    });
    return values;
  }

  function activityById(scenario, id) {
    for (var i = 0; i < scenario.activities.length; i++) {
      if (scenario.activities[i].id === id) return scenario.activities[i];
    }
    return null;
  }

  /* Turn the scenario plus the current control values into the LP that lp.js
     expects: maximise c.x subject to A_ub x <= b, 0 <= x <= u. */
  function buildProblem(scenario, controlValues) {
    var values = controlValues || {};
    var n = scenario.activities.length;

    var limits = scenario.constraints.map(function (constraint) {
      return constraint.limit;
    });

    var benefits = scenario.activities.map(function (activity) {
      return activity.benefit;
    });

    Object.keys(scenario.controls).forEach(function (key) {
      var control = scenario.controls[key];
      var value = values[key];
      if (!isNumber(value)) value = control.value;

      if (control.constraint) {
        for (var i = 0; i < scenario.constraints.length; i++) {
          if (scenario.constraints[i].id === control.constraint) {
            limits[i] = value;
          }
        }
      }
      if (control.activity) {
        for (var j = 0; j < n; j++) {
          if (scenario.activities[j].id === control.activity) {
            benefits[j] += value;
          }
        }
      }
    });

    var A = scenario.constraints.map(function (constraint) {
      return scenario.activities.map(function (activity) {
        return activity.use[constraint.id];
      });
    });

    var upper = scenario.activities.map(function (activity) {
      return activity.upperHa;
    });

    return { c: benefits, A_ub: A, b: limits, u: upper };
  }

  /* The claim panel: 40 ha of conventional -> regenerative against a
     conventional baseline. The gross change is derived from the activity
     carbon coefficients, never hardcoded. */
  function computeClaim(scenario, carbonPrice) {
    var claim = scenario.claim;
    var from = activityById(scenario, claim.from);
    var to = activityById(scenario, claim.to);
    if (!from || !to) throw new Error("claim activities are missing from the scenario");

    var grossDelta = claim.switchedHa * (from.use.carbon - to.use.carbon);
    var afterAdditionality = grossDelta * claim.additionality;
    var afterPermanence = afterAdditionality * claim.permanence;
    var afterLeakage = afterPermanence * (1 - claim.leakage);
    var price = isNumber(carbonPrice) ? carbonPrice : 0;

    var quantity = afterLeakage;
    var value = quantity * price;
    var convertibleQuantity = quantity * claim.conversionLimit;
    var convertibleValue = convertibleQuantity * price;

    return {
      switchedHa: claim.switchedHa,
      fromLabel: from.label,
      toLabel: to.label,
      fromCarbon: from.use.carbon,
      toCarbon: to.use.carbon,
      grossDelta: grossDelta,
      additionality: claim.additionality,
      afterAdditionality: afterAdditionality,
      permanence: claim.permanence,
      afterPermanence: afterPermanence,
      leakage: claim.leakage,
      afterLeakage: afterLeakage,
      quantity: quantity,
      price: price,
      value: value,
      conversionLimit: claim.conversionLimit,
      convertibleQuantity: convertibleQuantity,
      convertibleValue: convertibleValue
    };
  }

  /* Multilateral clearing: every bilateral obligation is replaced by one net
     position per participant. Definitions match the Python engine and the
     fixtures: settled value = sum of positive net positions; absolute net
     exposure = sum of |net positions|; settlement efficiency = 1 - settled /
     gross; exposure reduction = 1 - absolute net exposure / gross. */
  function computeClearing(scenario) {
    var nets = {};
    scenario.participants.forEach(function (participant) {
      nets[participant.id] = {
        id: participant.id,
        label: participant.label,
        pays: 0,
        receives: 0,
        net: 0
      };
    });

    var gross = 0;
    scenario.obligations.forEach(function (obligation) {
      gross += obligation.amount;
      var payer = nets[obligation.from];
      var payee = nets[obligation.to];
      if (!payer || !payee) throw new Error("obligation refers to an unknown participant");
      payer.pays += obligation.amount;
      payee.receives += obligation.amount;
    });

    var settled = 0;
    var absoluteNet = 0;
    var participants = scenario.participants.map(function (participant) {
      var entry = nets[participant.id];
      entry.net = entry.receives - entry.pays;
      if (entry.net > 0) settled += entry.net;
      absoluteNet += Math.abs(entry.net);
      return entry;
    });

    return {
      obligations: scenario.obligations.map(function (obligation) {
        return {
          id: obligation.id,
          from: obligation.from,
          to: obligation.to,
          fromLabel: nets[obligation.from].label,
          toLabel: nets[obligation.to].label,
          label: obligation.label,
          amount: obligation.amount
        };
      }),
      participants: participants,
      gross: gross,
      settled: settled,
      absoluteNet: absoluteNet,
      settlementEfficiency: gross > 0 ? 1 - settled / gross : 0,
      exposureReduction: gross > 0 ? 1 - absoluteNet / gross : 0
    };
  }

  /* Solve the model and assemble everything the page shows. */
  function evaluate(scenario, controlValues, lp) {
    var problem = buildProblem(scenario, controlValues);
    var priced = lp.shadowPrices(problem);
    var clearing = computeClearing(scenario);

    if (!priced || priced.status !== "optimal") {
      return {
        status: priced ? priced.status : "failure",
        message: priced ? priced.message : "solver unavailable",
        value: null,
        activities: [],
        constraints: [],
        claim: null,
        clearing: clearing,
        carbonPrice: 0,
        problem: problem
      };
    }

    var x = priced.x;
    var limits = problem.b;

    var activities = scenario.activities.map(function (activity, index) {
      var hectares = x[index];
      var benefit = problem.c[index];
      return {
        id: activity.id,
        label: activity.label,
        hectares: hectares,
        upperHa: activity.upperHa,
        benefit: benefit,
        contribution: benefit * hectares
      };
    });

    var constraints = scenario.constraints.map(function (constraint, index) {
      var used = 0;
      for (var k = 0; k < scenario.activities.length; k++) {
        used += scenario.activities[k].use[constraint.id] * x[k];
      }
      var limit = limits[index];
      var slack = limit - used;
      /* Scale-aware tolerance: the data runs from 1e0 to 1e7, so a relative
         1e-7 (about 0.6 m3 on the water limit) still separates a real metre of
         headroom from pivot noise, without calling a one-unit slack "binding". */
      var tolerance = Math.max(1e-6, 1e-7 * Math.abs(limit));
      if (Math.abs(slack) <= tolerance) slack = 0;
      var price = priced.constraints[index];
      return {
        id: constraint.id,
        label: constraint.label,
        unit: constraint.unit,
        limit: limit,
        used: used,
        slack: slack,
        binding: Math.abs(slack) <= tolerance,
        price: price && isNumber(price.price) ? price.price : null,
        eps: price ? price.eps : null,
        vBase: price ? price.vBase : null,
        vPerturbed: price ? price.vPerturbed : null,
        delta: price ? price.delta : null,
        solveStatus: price ? price.status : null
      };
    });

    var backingId = scenario.claim && scenario.claim.backingConstraint
      ? scenario.claim.backingConstraint
      : "carbon";
    var backingIndex = -1;
    for (var c = 0; c < constraints.length; c++) {
      if (constraints[c].id === backingId) backingIndex = c;
    }
    var carbonPrice = backingIndex >= 0 && isNumber(constraints[backingIndex].price)
      ? constraints[backingIndex].price
      : 0;

    return {
      status: "optimal",
      message: "optimal",
      value: priced.value,
      activities: activities,
      constraints: constraints,
      claim: computeClaim(scenario, carbonPrice),
      clearing: clearing,
      carbonPrice: carbonPrice,
      problem: problem
    };
  }

  /* ================================================================== */
  /* Browser wiring                                                     */
  /* ================================================================== */

  var state = {
    scenario: null,
    lp: null,
    scheduled: false
  };

  function byId(id) {
    return typeof document !== "undefined" ? document.getElementById(id) : null;
  }

  function setText(id, text) {
    var node = byId(id);
    if (node) node.textContent = text;
  }

  function clearNode(node) {
    if (!node) return;
    while (node.firstChild) node.removeChild(node.firstChild);
  }

  function element(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text != null) node.textContent = String(text);
    return node;
  }

  function cell(text, className, label) {
    var node = element("td", className || null, text);
    if (label) node.setAttribute("data-label", label);
    return node;
  }

  function appendRow(tbody, children) {
    if (!tbody) return;
    var row = document.createElement("tr");
    children.forEach(function (child) {
      row.appendChild(child);
    });
    tbody.appendChild(row);
  }

  function joinList(items) {
    if (items.length === 0) return "";
    if (items.length === 1) return items[0];
    if (items.length === 2) return items[0] + " and " + items[1];
    return items.slice(0, -1).join(", ") + " and " + items[items.length - 1];
  }

  function badge(text, binding) {
    var node = element("span", "badge " + (binding ? "badge-binding" : "badge-headroom"), text);
    return node;
  }

  var CONTROL_HELP = {
    water:
      "Water available for the season. Water first binds just below the baseline use of about 6,022,857 m\u00B3. As water tightens the carbon price falls, reaching zero only once solar lease reaches its 250 ha cap near 4,611,429 m\u00B3, where water prices at about 0.0667 USD/m\u00B3.",
    carbon:
      "Net emissions allowed: emissions from conventional cotton minus sequestration by regenerative cotton and revegetation. A lower limit forces fewer conventional hectares.",
    capital:
      "Working capital available. Solar leases and revegetation use little of it; conventional and regenerative cotton use most.",
    regenerativePremium:
      "An extra margin per regenerative hectare, added to the model's benefit coefficient. A hypothetical support payment, not a measurement."
  };

  function buildControls(scenario) {
    var grid = byId("controls-grid");
    if (!grid) return;
    clearNode(grid);

    Object.keys(scenario.controls).forEach(function (key) {
      var control = scenario.controls[key];
      var wrapper = element("div", "control");

      var head = element("div", "control-head");
      var label = element("label", null, control.label);
      label.setAttribute("for", "ctl-" + key);
      var output = element("output", "control-output");
      output.setAttribute("id", "out-" + key);
      output.setAttribute("for", "ctl-" + key);
      head.appendChild(label);
      head.appendChild(output);

      var input = document.createElement("input");
      input.type = "range";
      input.id = "ctl-" + key;
      input.min = String(control.min);
      input.max = String(control.max);
      input.step = String(control.step);
      input.value = String(control.value);
      input.setAttribute("data-control", key);
      input.setAttribute("aria-describedby", "help-" + key);

      var scale = element("p", "control-scale");
      scale.appendChild(element("span", null, formatNumber(control.min, 0) + " " + control.unit));
      scale.appendChild(element("span", null, formatNumber(control.max, 0) + " " + control.unit));

      var help = element("p", "control-help", CONTROL_HELP[key] || "");
      help.id = "help-" + key;

      wrapper.appendChild(head);
      wrapper.appendChild(input);
      wrapper.appendChild(scale);
      wrapper.appendChild(help);
      grid.appendChild(wrapper);
    });
  }

  function readControlValues(scenario) {
    var values = {};
    Object.keys(scenario.controls).forEach(function (key) {
      var input = byId("ctl-" + key);
      values[key] = input ? Number(input.value) : scenario.controls[key].value;
    });
    return values;
  }

  function updateControlOutputs(scenario, values) {
    Object.keys(scenario.controls).forEach(function (key) {
      var control = scenario.controls[key];
      var decimals = control.unit === "m\u00B3" || control.unit === "USD" ? 0 : 0;
      setText("out-" + key, formatNumber(values[key], decimals) + " " + control.unit);
    });
  }

  function renderMix(result) {
    var tbody = byId("mix-body");
    if (!tbody) return;
    clearNode(tbody);

    result.activities.forEach(function (activity) {
      var nameCell = cell(null, null, "Activity");
      nameCell.appendChild(document.createTextNode(activity.label));
      if (activity.hectares < 0.05) {
        nameCell.appendChild(document.createTextNode(" "));
        nameCell.appendChild(element("span", "tag", "not in the mix"));
      }

      appendRow(tbody, [
        nameCell,
        cell(formatNumber(activity.hectares, 1) + " ha", "numeric", "Hectares"),
        cell(formatNumber(activity.upperHa, 1) + " ha", "numeric", "Upper bound"),
        cell(formatNumber(activity.benefit, 0) + " USD/ha", "numeric", "Benefit"),
        cell(formatNumber(activity.contribution, 0) + " USD", "numeric", "Value")
      ]);
    });
  }

  function renderConstraints(result) {
    var tbody = byId("constraint-body");
    if (!tbody) return;
    clearNode(tbody);

    result.constraints.forEach(function (constraint) {
      var stateCell = document.createElement("td");
      stateCell.setAttribute("data-label", "State");
      var stateText = constraint.binding ? "Binding" : "Headroom";
      if (constraint.binding && (!isNumber(constraint.price) || Math.abs(constraint.price) < 5e-5)) {
        stateText = "Binding (zero marginal value)";
      }
      stateCell.appendChild(badge(stateText, constraint.binding));

      var priceText = isNumber(constraint.price)
        ? formatNumber(constraint.price, PRICE_DP) + " " + priceUnit(constraint)
        : "\u2014";

      appendRow(tbody, [
        cell(constraint.label, null, "Constraint"),
        cell(formatConstraintValue(constraint, constraint.limit), "numeric", "Limit"),
        cell(formatConstraintValue(constraint, constraint.used), "numeric", "Used"),
        cell(formatConstraintValue(constraint, constraint.slack), "numeric", "Slack / headroom"),
        stateCell,
        cell(priceText, "numeric", "Shadow price")
      ]);
    });
  }

  function renderArithmetic(result) {
    var container = byId("arithmetic");
    if (!container) return;
    clearNode(container);

    var constraints = result.constraints.slice().sort(function (a, b) {
      if (a.binding === b.binding) return 0;
      return a.binding ? -1 : 1;
    });

    constraints.forEach(function (constraint) {
      var card = element("article", "calc " + (constraint.binding ? "calc-binding" : "calc-slack"));

      var head = element("div", "calc-head");
      head.appendChild(element("h3", null, constraint.label));
      head.appendChild(
        badge(constraint.binding ? "Binding" : "Headroom", constraint.binding)
      );
      card.appendChild(head);

      var table = document.createElement("table");
      table.className = "calc-table";
      var rows = [
        ["V(b)", isNumber(constraint.vBase) ? formatNumber(constraint.vBase, 8) + " USD" : "\u2014"],
        ["V(b + \u03B5)", isNumber(constraint.vPerturbed) ? formatNumber(constraint.vPerturbed, 8) + " USD" : "\u2014"],
        ["\u0394V = V(b + \u03B5) \u2212 V(b)", isNumber(constraint.delta) ? formatNumber(constraint.delta, 8) + " USD" : "\u2014"],
        ["\u03B5 = 0.0001 \u00D7 limit", isNumber(constraint.eps) ? formatSmart(constraint.eps, 6) + " " + constraint.unit : "\u2014"],
        ["price = \u0394V \u00F7 \u03B5", isNumber(constraint.price) ? formatNumber(constraint.price, 8) : "\u2014"]
      ];
      rows.forEach(function (row) {
        var tr = document.createElement("tr");
        var th = element("th", null, row[0]);
        th.scope = "row";
        tr.appendChild(th);
        tr.appendChild(cell(row[1], "mono", ""));
        table.appendChild(tr);
      });
      card.appendChild(table);

      var answer = element("p", "calc-answer");
      answer.appendChild(document.createTextNode("Shadow price: "));
      answer.appendChild(
        element("strong", "mono", isNumber(constraint.price) ? formatNumber(constraint.price, PRICE_DP) : "\u2014")
      );
      answer.appendChild(document.createTextNode(" " + priceUnit(constraint)));
      card.appendChild(answer);

      card.appendChild(
        element(
          "p",
          "calc-note",
          constraint.binding
            ? "The limit is fully used. Raising it by \u03B5 raises the optimal value by \u0394V; dividing by \u03B5 gives the marginal value of the limit. Intermediate solve values are shown to eight decimal places so the subtraction is visible."
            : "The limit has headroom. V(b + \u03B5) equals V(b), so \u0394V is zero and the marginal value is zero at this point."
        )
      );

      container.appendChild(card);
    });
  }

  function renderBasis(result) {
    var container = byId("basis-list");
    if (!container) return;
    clearNode(container);

    var active = result.activities.filter(function (activity) {
      return activity.hectares > 1e-7;
    });
    var idle = result.activities.filter(function (activity) {
      return activity.hectares <= 1e-7;
    });

    container.appendChild(
      element(
        "p",
        null,
        active.length > 0
          ? "The optimal basis contains these activities, each at a positive level:"
          : "No activity is positive at these limits."
      )
    );

    if (active.length > 0) {
      var list = document.createElement("ul");
      list.className = "basis-list";
      active.forEach(function (activity) {
        var item = document.createElement("li");
        item.appendChild(element("strong", null, activity.label));
        item.appendChild(document.createTextNode(" ("));
        item.appendChild(element("code", null, activity.id));
        item.appendChild(document.createTextNode(") \u2014 " + formatNumber(activity.hectares, 1) + " ha"));
        list.appendChild(item);
      });
      container.appendChild(list);
    }

    if (idle.length > 0) {
      container.appendChild(
        element(
          "p",
          "basis-idle",
          "Not in the basis at zero: " +
            idle.map(function (activity) { return activity.label; }).join(", ") +
            ". Their columns cannot improve the objective at these limits."
        )
      );
    }

    container.appendChild(
      element(
        "p",
        "basis-note",
        "A basis has one variable per constraint row. The activities above are the structural columns that determine the mix; the remaining basic variables are slacks and upper-bound slacks. Where a basic slack is zero the optimum is degenerate, which is why a model like this can admit more than one optimal basis."
      )
    );
  }

  function renderClaim(result) {
    var tbody = byId("claim-body");
    var claim = result.claim;

    if (tbody) {
      clearNode(tbody);
      if (claim) {
        var carbonPriceText = formatNumber(claim.price, PRICE_DP) + " USD/tCO2e";
        var rows = [
          ["Land switched from conventional to regenerative", formatNumber(claim.switchedHa, 1) + " ha", "Fixed at " + formatNumber(claim.switchedHa, 1) + " ha: the contribution being claimed"],
          ["Gross change: avoided emissions + sequestration", formatNumber(claim.grossDelta, 2) + " tCO2e", formatNumber(claim.switchedHa, 1) + " ha \u00D7 (" + formatNumber(claim.fromCarbon, 1) + " + " + formatNumber(Math.abs(claim.toCarbon), 1) + ") tCO2e/ha"],
          ["After additionality (\u00D7 " + formatNumber(claim.additionality, 2) + ")", formatNumber(claim.afterAdditionality, 2) + " tCO2e", formatNumber(claim.grossDelta, 2) + " \u00D7 " + formatNumber(claim.additionality, 2)],
          ["After permanence (\u00D7 " + formatNumber(claim.permanence, 2) + ")", formatNumber(claim.afterPermanence, 2) + " tCO2e", formatNumber(claim.afterAdditionality, 2) + " \u00D7 " + formatNumber(claim.permanence, 2)],
          ["After leakage (\u00D7 (1 \u2212 " + formatNumber(claim.leakage, 2) + "))", formatNumber(claim.afterLeakage, 2) + " tCO2e", formatNumber(claim.afterPermanence, 2) + " \u00D7 (1 \u2212 " + formatNumber(claim.leakage, 2) + ")"],
          ["Claim quantity", formatNumber(claim.quantity, 2) + " tCO2e", "The physical quantity: " + formatNumber(claim.quantity, 2) + " tCO2e"],
          ["Carbon shadow price (live)", carbonPriceText, "From the carbon constraint in the solve above; not a market price"],
          ["Claim value at that marginal value", formatNumber(claim.value, MONEY_DP) + " USD", formatNumber(claim.quantity, 2) + " \u00D7 " + formatNumber(claim.price, PRICE_DP)],
          ["Conversion limit", formatPercent(claim.conversionLimit, 0), "Assumption in the scenario, not a standard"],
          ["Convertible quantity now", formatNumber(claim.convertibleQuantity, 3) + " tCO2e", formatNumber(claim.quantity, 2) + " \u00D7 " + formatPercent(claim.conversionLimit, 0)],
          ["Convertible value now", formatNumber(claim.convertibleValue, MONEY_DP) + " USD", formatNumber(claim.convertibleQuantity, 3) + " \u00D7 " + formatNumber(claim.price, PRICE_DP)]
        ];
        rows.forEach(function (row) {
          var step = cell(row[0], null, "Step");
          appendRow(tbody, [
            step,
            cell(row[1], "numeric", "Value"),
            cell(row[2], null, "Working")
          ]);
        });
      }
    }

    var note = byId("claim-note");
    if (note && claim) {
      if (claim.price > 5e-5) {
        note.textContent =
          "At the current carbon shadow price of " + formatNumber(claim.price, PRICE_DP) +
          " USD/tCO2e, the " + formatNumber(claim.quantity, 2) +
          " tCO2e claim is worth " + formatNumber(claim.value, MONEY_DP) +
          " USD, of which " + formatNumber(claim.convertibleQuantity, 3) +
          " tCO2e (" + formatNumber(claim.convertibleValue, MONEY_DP) +
          " USD) is convertible now. The quantity is fixed by the scenario and the discounts; only the price moves when the carbon limit moves.";
      } else {
        note.textContent =
          "The carbon limit currently has headroom, so the model's marginal value of carbon is zero. The physical quantity is still " +
          formatNumber(claim.quantity, 2) +
          " tCO2e, but its value at the margin is zero. That is a property of the model at these limits, not a statement about the field.";
      }
      note.textContent += " This is bookkeeping on stated discounts (additionality, permanence, leakage, conversion limit), not measurement and not an accredited carbon claim.";
    }
  }

  function renderClearing(result) {
    var clearing = result.clearing;

    var obligationsBody = byId("obligations-body");
    if (obligationsBody) {
      clearNode(obligationsBody);
      clearing.obligations.forEach(function (obligation) {
        appendRow(obligationsBody, [
          cell(obligation.fromLabel, null, "Payer"),
          cell(obligation.toLabel, null, "Payee"),
          cell(obligation.label, null, "Purpose"),
          cell(formatNumber(obligation.amount, MONEY_DP) + " USD", "numeric", "Amount")
        ]);
      });
    }

    var netsBody = byId("nets-body");
    if (netsBody) {
      clearNode(netsBody);
      clearing.participants.forEach(function (participant) {
        appendRow(netsBody, [
          cell(participant.label, null, "Participant"),
          cell(formatNumber(participant.pays, MONEY_DP) + " USD", "numeric", "Pays"),
          cell(formatNumber(participant.receives, MONEY_DP) + " USD", "numeric", "Receives"),
          cell(formatSigned(participant.net, MONEY_DP) + " USD", "numeric", "Net position")
        ]);
      });
    }

    setText("clear-gross", formatNumber(clearing.gross, MONEY_DP) + " USD");
    setText("clear-settled", formatNumber(clearing.settled, MONEY_DP) + " USD");
    setText("clear-absnet", formatNumber(clearing.absoluteNet, MONEY_DP) + " USD");
    setText("clear-efficiency", formatPercent(clearing.settlementEfficiency, 2));
    setText("clear-exposure", formatPercent(clearing.exposureReduction, 2));
  }

  function renderStatus(result) {
    var status = byId("status-line");
    if (!status) return;

    if (result.status !== "optimal") {
      status.textContent =
        "The model could not be solved at these limits (" + result.status + "). The numbers above are not current.";
      return;
    }

    var binding = result.constraints
      .filter(function (constraint) { return constraint.binding; })
      .map(function (constraint) { return constraint.label.toLowerCase(); });
    var headroom = result.constraints
      .filter(function (constraint) { return !constraint.binding; })
      .map(function (constraint) { return constraint.label.toLowerCase(); });

    var text = "Recalculated. Maximum value " + formatNumber(result.value, 0) + " USD. ";
    text += binding.length
      ? "Binding: " + joinList(binding) + ". "
      : "No limit is binding. ";
    text += headroom.length
      ? "Headroom: " + joinList(headroom) + "."
      : "Every limit is binding.";
    status.textContent = text;
  }

  function render(result) {
    if (result.status === "optimal") {
      setText("total-value", formatNumber(result.value, 0));
      renderMix(result);
      renderConstraints(result);
      renderArithmetic(result);
      renderBasis(result);
      renderClaim(result);
    } else {
      setText("total-value", "\u2014");
    }
    renderClearing(result);
    renderStatus(result);
  }

  function scheduleUpdate() {
    if (state.scheduled) return;
    state.scheduled = true;
    var run = function () {
      state.scheduled = false;
      runUpdate();
    };
    if (typeof requestAnimationFrame === "function") requestAnimationFrame(run);
    else setTimeout(run, 0);
  }

  function runUpdate() {
    if (!state.scenario || !state.lp) return;
    var values = readControlValues(state.scenario);
    updateControlOutputs(state.scenario, values);
    render(evaluate(state.scenario, values, state.lp));
  }

  function init() {
    var nxus = root.nxus || {};
    var scenario = nxus.scenario;
    var lp = nxus.lp;

    /* If the scripts are missing, do nothing rather than throw into the
       console; the page copy still explains the method. */
    if (!scenario || !lp || !byId("controls-grid")) return;

    state.scenario = scenario;
    state.lp = lp;

    buildControls(scenario);

    var controls = document.querySelectorAll('input[type="range"][data-control]');
    for (var i = 0; i < controls.length; i++) {
      controls[i].addEventListener("input", scheduleUpdate);
    }

    var reset = byId("reset-controls");
    if (reset) {
      reset.addEventListener("click", function () {
        var defaults = defaultControlValues(scenario);
        Object.keys(defaults).forEach(function (key) {
          var input = byId("ctl-" + key);
          if (input) input.value = String(defaults[key]);
        });
        runUpdate();
      });
    }

    runUpdate();
  }

  /* ================================================================== */
  /* Exports                                                            */
  /* ================================================================== */

  var api = {
    buildProblem: buildProblem,
    computeClaim: computeClaim,
    computeClearing: computeClearing,
    evaluate: evaluate,
    defaultControlValues: defaultControlValues,
    formatNumber: formatNumber,
    formatSmart: formatSmart,
    formatPercent: formatPercent,
    priceUnit: priceUnit
  };

  if (typeof module === "object" && module.exports) {
    module.exports = api;
  } else {
    root.nxus = root.nxus || {};
    root.nxus.app = api;
  }

  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", init);
    } else {
      init();
    }
  }
})(typeof self !== "undefined" ? self : this);
