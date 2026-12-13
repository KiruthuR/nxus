# Worked calculation: synthetic public simulator

**Synthetic worked example · model outputs, not measurements**

This is the baseline for the open resource-and-allocation simulator. It is a single-period digital-service scenario with invented activity benefits, resource coefficients, limits and allocation shares. It does not represent a service provider, user, community or actual resource use.

## Inputs

| Activity | Modeled benefit | Energy use | Water use | Maximum |
|---|---:|---:|---:|---:|
| Basic service | 10 MVU per unit | 2 kWh per unit | 1 L per unit | 100 units |
| High-compute service | 18 MVU per unit | 5 kWh per unit | 3 L per unit | 100 units |

Baseline limits: `300 kWh` energy and `180 L` water. MVU means “modeled value unit”, not currency, revenue, social value or a market price.

## Optimization

Let `b` be basic-service units and `h` be high-compute units:

```text
maximize 10b + 18h

subject to:
  2b + 5h <= 300 kWh
  b + 3h <= 180 L
  0 <= b <= 100
  0 <= h <= 100
```

Basic service returns `10 / 2 = 5 MVU/kWh`, compared with `18 / 5 = 3.6 MVU/kWh` for high-compute service. Under the energy limit, the optimizer first uses the 100-unit basic-service cap:

1. Basic service: `100` units, producing `100 × 10 = 1,000 MVU`.
2. Energy remaining: `300 − 100 × 2 = 100 kWh`.
3. High-compute service: `100 / 5 = 20` units, producing `20 × 18 = 360 MVU`.
4. Total modeled objective: `1,000 + 360 = 1,360 MVU`.
5. Energy use: `100 × 2 + 20 × 5 = 300 kWh`, so energy binds.
6. Water use: `100 × 1 + 20 × 3 = 160 L`, leaving `20 L` headroom.

## Marginal values

For each constraint `r`, the implementation solves at the current limit and again after increasing that limit by `ε = 0.0001 × limit`:

```text
shadow_price_r = ( V(b + ε e_r) − V(b) ) / ε
```

Energy is binding. In this regime one additional kWh can support `1/5` of a high-compute service unit, worth `18/5 = 3.6 MVU`. Water is slack; a small increase does not change the optimum, so its marginal value is zero. The simulator computes these values by re-solving and exposes the arithmetic in its downloaded run record.

These are conditional, local model outputs. The values depend on the objective, coefficients and limits. They do not describe what energy or water is worth in the world.

## Allocation-rule comparison

Apply each rule after optimization. The activity mix and modeled total stay at 100 basic units, 20 high-compute units and 1,360 MVU:

| Rule | Operator | Contributors |
|---|---:|---:|
| Operator 80% / contributors 20% | `1,360 × 0.80 = 1,088 MVU` | `1,360 × 0.20 = 272 MVU` |
| Equal 50% / 50% | `1,360 × 0.50 = 680 MVU` | `1,360 × 0.50 = 680 MVU` |

The allocation rules are authored scenario assumptions. They do not change the optimizer's result and do not establish fairness, ownership, consent, entitlement or payment. The fixture records “Scenario author” as authority, version 1, and states that affected users have not reviewed the rules.

## Sensitivity example

If energy is raised to `400 kWh` and water to `300 L`, the model retains 100 basic-service units and can allocate the remaining `200 kWh` to 40 high-compute units. The modeled objective becomes `100 × 10 + 40 × 18 = 1,720 MVU`. This illustrates how changing inputs changes a modeled result; it is not a forecast.

## Reproduce

From the repository root:

```bash
node web/app/tests/public-simulator.test.js
```

The test checks parity between `data/public-scenario.json`, the static download file and the embedded browser input, then checks the baseline, feasibility, marginal values, allocation calculations and the changed-limit result. The dashboard at `web/app/` recalculates locally and can download the current inputs and outputs as JSON.

## What this example can and cannot show

It can show that a reader can trace invented inputs through a linear optimization, a finite-difference marginal-value calculation and two explicit distribution rules.

It cannot show actual resource consumption, service quality, user outcomes, fairness, a legitimate authority, a market price, a payment, ownership, impact or demand for a commercial product. Independent and affected-user review remains outstanding.

The earlier agricultural example is separate and reserved for its demonstration video. See [`farmer-video-use-case.md`](farmer-video-use-case.md) for that use boundary.
