/* Public synthetic scenario. Keep in sync with data/public-scenario.json.
   This is a worked model, not a measured digital-service operation. */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else (root.nxus = root.nxus || {}), (root.nxus.publicScenario = factory());
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  return {
    scenario: {
      id: "digital_service_synthetic_v1",
      title: "Digital service under resource limits",
      version: "0.1",
      status: "synthetic worked example",
      period: "one modeled period",
      synthetic: true,
      value_unit: "MVU (modeled value unit; not currency)",
      source_note: "All coefficients and limits are invented for a reproducible public-interest simulator example.",
      audience: "Researchers, developers, educators, public-interest technologists, community organisations and people affected by allocation rules.",
      rule_authority: "Scenario author",
      rule_version: "1",
      review_note: "The scenario authority is illustrative and has not been validated by affected users.",
      limitations: [
        "Synthetic inputs; no service provider, user, community, or real resource use is represented.",
        "One modeled period with fixed linear coefficients and divisible service units.",
        "Modeled benefit is not revenue, social value, a market price, or a forecast.",
        "Allocation shares are stated choices, not a finding of fairness, ownership, or entitlement.",
        "Shadow prices are conditional marginal values produced by this model, not measurements or market prices."
      ]
    },
    activities: [
      {
        id: "basic_service",
        label: "Basic service",
        modeled_benefit: 10,
        benefit_unit: "MVU per service unit",
        activity_unit: "service unit",
        resource_use: { energy: 2, water: 1 },
        upper_bound: 100
      },
      {
        id: "high_compute_service",
        label: "High-compute service",
        modeled_benefit: 18,
        benefit_unit: "MVU per service unit",
        activity_unit: "service unit",
        resource_use: { energy: 5, water: 3 },
        upper_bound: 100
      }
    ],
    constraints: [
      { id: "energy", label: "Energy", limit: 300, unit: "kWh", hard: true, authority: "Scenario author", rule_version: "1" },
      { id: "water", label: "Water", limit: 180, unit: "L", hard: true, authority: "Scenario author", rule_version: "1" }
    ],
    allocation_rules: [
      {
        id: "operator_contributor_80_20_v1",
        version: "1",
        title: "Operator 80% / contributors 20%",
        shares: { operator: 0.8, contributors: 0.2 },
        formula: "modeled objective × declared role share",
        authority: "Scenario author",
        contest_note: "Who should set and contest this split?"
      },
      {
        id: "equal_operator_contributor_50_50_v1",
        version: "1",
        title: "Equal 50% / 50%",
        shares: { operator: 0.5, contributors: 0.5 },
        formula: "modeled objective × declared role share",
        authority: "Scenario author",
        contest_note: "Who should set and contest this split?"
      }
    ],
    controls: {
      energy: { min: 180, max: 500, step: 10, value: 300 },
      water: { min: 120, max: 300, step: 5, value: 180 }
    },
    baseline_expectations: {
      status: "optimal",
      objective_value: 1360,
      activity_levels: { basic_service: 100, high_compute_service: 20 },
      resource_use: { energy: 300, water: 160 },
      slack: { energy: 0, water: 20 },
      shadow_prices: { energy: 3.6, water: 0 },
      allocations: {
        operator_contributor_80_20_v1: { operator: 1088, contributors: 272 },
        equal_operator_contributor_50_50_v1: { operator: 680, contributors: 680 }
      }
    }
  };
});
