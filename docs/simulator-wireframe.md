# Public simulator wireframe

## Audience and job

**Audience:** researchers, developers, educators, public-interest technologists, community organisations and people affected by allocation rules.

**Job:** inspect a small synthetic resource-constrained optimization, change a limit, compare two explicit allocation rules, and reproduce the calculation without trusting a black box.

This is a review-facing model demonstration, not an operator console, service-provider dashboard, user account or decision recommendation.

## Page flow

```text
Persistent status banner
  SYNTHETIC SCENARIO · MODEL OUTPUTS, NOT MEASUREMENTS
  No real provider, user, community or resource use represented

Project navigation

Intro
  Audience and purpose
  Concept-stage / version label

01 — Scenario and controls
  Scenario identity, period, synthetic status, authority and rule version
  Modeled objective value
  Energy and water limit controls + reset
  Activity mix table
  Constraint use / headroom / binding state / marginal value table

02 — Allocation comparison
  80% / 20% rule vs 50% / 50% rule
  Same optimized total; role shares and results
  Authority and contest question

03 — Inputs and formulas
  Synthetic activity coefficients and upper bounds
  Objective, constraints, finite-difference formula and baseline arithmetic

04 — Assumptions and reproduction
  Synthetic-data, linearity, unit, authority and distribution caveats
  Download current run record
  Download scenario JSON
  Links to method and source
```

## Interaction contract

1. The page loads the embedded fixture and runs the optimizer locally; no external request is required.
2. Moving either limit recalculates the objective, activity levels, resource use, slack, state and shadow prices.
3. The allocation comparison applies both fixed shares to the updated modeled objective; it does not alter the optimizer.
4. The reset action restores the published baseline.
5. The run download serializes the current inputs, scenario version, outputs and marginal-value arithmetic as JSON. It includes no personal data, timestamp-dependent hash or claim of independent validation.
6. Keyboard users can operate all controls; updated results are announced in a live region; binding state is text as well as color.

