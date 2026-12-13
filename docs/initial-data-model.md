# Initial data model for the public simulator

**Implemented synthetic fixture · version 0.1**

The schema is a small contract for the open resource-and-allocation simulator. It makes the scenario's units, status, rule authority and limitations visible enough to reproduce. It is not a production registry, legal claim schema, personal-data store or governance system.

The canonical JSON file is [`../data/public-scenario.json`](../data/public-scenario.json). The browser downloads the static copy at `web/app/scenario-data.json`; tests verify exact parity with both that file and the embedded JavaScript scenario.

## Records and fields

| Record | Fields in the current fixture | Purpose and boundary |
|---|---|---|
| `scenario` | `id`, `title`, `version`, `status`, `period`, `synthetic`, `value_unit`, `source_note`, `audience`, `rule_authority`, `rule_version`, `review_note`, `limitations` | Names the case, labels it synthetic and explains its authority and limits. The authority label is “Scenario author”; affected users have not reviewed it. |
| `activities[]` | `id`, `label`, `modeled_benefit`, `benefit_unit`, `activity_unit`, `resource_use`, `upper_bound` | Defines each modeled option, its fixed objective coefficient, per-unit resource use and cap. |
| `constraints[]` | `id`, `label`, `limit`, `unit`, `hard`, `authority`, `rule_version` | Defines resource limits and their units and metadata. The simulator supports hard limits only. |
| `allocation_rules[]` | `id`, `version`, `title`, `shares`, `formula`, `authority`, `contest_note` | Declares the post-optimization distribution rule. Shares are assumptions, not a fairness finding. |
| `controls` | Per-constraint `min`, `max`, `step`, `value` | Defines the bounded local controls exposed in the browser. |
| `baseline_expectations` | `status`, `objective_value`, `activity_levels`, `resource_use`, `slack`, `shadow_prices`, `allocations` | Publishes values the test suite checks against the implementation. It is a test fixture, not measured evidence. |

The current fixture has two actor roles—`operator` and `contributors`—inside each allocation rule. These labels describe scenario roles, not identities or legal rights.

## Units and arithmetic rules

- Modeled benefit is expressed in **MVU**, a modeled value unit. It is not currency, revenue, social value or market price.
- Activity levels are service units. The model permits fractional levels because it is a continuous linear program.
- Resource use is stated per service unit: energy in kWh and water in L. The resource limits use those same units.
- The marginal value of a limit is expressed in `MVU / constraint unit`.
- Allocation shares are non-negative and sum to 1. Each result is `modeled objective × declared share`.
- Unknown values or units are errors. The implementation must not silently substitute zero.

## Worked baseline

The published inputs are two activities:

| Activity | Benefit | Energy | Water | Upper bound |
|---|---:|---:|---:|---:|
| Basic service | 10 MVU/unit | 2 kWh/unit | 1 L/unit | 100 units |
| High-compute service | 18 MVU/unit | 5 kWh/unit | 3 L/unit | 100 units |

The limits are 300 kWh of energy and 180 L of water. The solution is 100 basic units and 20 high-compute units, for 1,360 MVU. Energy is fully used; water use is 160 L with 20 L headroom. The energy marginal value is 3.6 MVU/kWh; water is 0 MVU/L at baseline.

The two rules allocate the same 1,360 MVU:

| Rule | Operator | Contributors |
|---|---:|---:|
| 80% / 20% | 1,088 MVU | 272 MVU |
| 50% / 50% | 680 MVU | 680 MVU |

This demonstrates arithmetic only. The model cannot establish that either split is fair, legitimate, owned, consented to or paid.

## Downloaded run record

The browser download is a calculation record, not an independent audit or signed proof. It contains:

- `record_type` and scenario identity/version/status;
- current limits, activity coefficients and both allocation rules;
- solver status and objective value;
- activity levels;
- resource use, limit, slack, unit and shadow price;
- the finite-difference step `epsilon`, base value, perturbed value and change;
- both allocation outcomes and a caveat that the result is synthetic.

The current run format deliberately includes no personal data, wall-clock timestamp or hash. The data contract does not treat a hash as evidence that input values are true.

## Provenance, validation and reproducibility

Keep these properties distinct:

1. **Input provenance:** the scenario states that its values were invented for illustration; it does not originate from a real system.
2. **Validation:** no affected-user or independent review has confirmed whether its assumptions are appropriate.
3. **Calculation reproducibility:** the code and tests can reproduce the published baseline from the same inputs.

Passing the calculation test establishes only the third property. It does not upgrade synthetic data into observed evidence or validate the authority of an allocation rule.

The repository also retains a separate legacy agricultural reference and its claim arithmetic for a demonstration video. That data is not part of the public simulator model described here.
