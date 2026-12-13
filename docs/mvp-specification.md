# Nxus MVP: resource-aware money and exchange

**One continuous vision · synthetic prototype · no live currency or exchange**

Nxus is one vision: an interoperable monetary and market system that incorporates ecological
carrying capacity into value formation and enables lower-friction exchange of products and
services. The existing simulator demonstrates an early resource-valuation mechanism. It is not a
separate product, and it does not yet implement the Nxus unit or an exchange.

## Candidate comparison

These are qualitative research directions, not market findings. “Evidence available” means
evidence in the repository, not proof of user demand.

| Stage | Potential question | Evidence available | Current status |
|---|---|---|---|
| Current mechanism proof | Do synthetic resource constraints generate inspectable marginal values and allocation outcomes? | Browser simulator, synthetic digital-service scenario, tests and documentation | Implemented; does not represent Nxus money or exchange |
| Next MVP increment | Can a declared ecological scarcity signal change a synthetic Nxus reference value and an exchange quote between two services? | Existing shadow-price model and founder's currency/resource-aware concept materials | Proposed; rules, index and stability target must be specified |
| Longer-term Nxus | Can a resource-aware monetary reference support interoperable exchange with less conversion friction? | Founder vision and archived concept materials | Ambition; liquidity, convertibility, governance, legal treatment and benefits unproven |
| Agricultural example | Can resource accounting be explained through a focused case? | Synthetic code and calculations only | Video-only illustration; no real farmer, field data, buyer or verification |

## The MVP boundary

The MVP should connect the ecological valuation mechanism to a monetary reference and a simulated
exchange. It should not pretend the full global currency system is already built. The current
simulator is the first testable component in the same product journey.

The next synthetic prototype should:

- state a synthetic baseline reference basket or unit;
- state a synthetic ecological scarcity index and how it changes the reference value;
- define what “stable” means (for example, stable against a declared basket or a dynamic
  resource-adjusted index); do not imply simultaneous fixed-USD stability and ecological
  revaluation;
- show one exchange quote between two synthetic products or services before and after a change in
  resource scarcity;
- expose all arithmetic, parameters, sensitivity and limitations, including who sets the index;
- keep transactions simulated, with no live money, tokens, reserves, customer records or settlement.

This formula is a design hypothesis, not a market price:

```text
synthetic Nxus reference value
  = declared baseline basket value
  × declared resource-scarcity adjustment
```

The MVP must show how each term is chosen and what changes under alternative assumptions. A
shadow price is conditional on the model; it does not become a real-world market price merely by
appearing in this formula.

## Current implementation: open resource-and-allocation simulator

### Audience and user journey

The demonstrator is for researchers, developers, educators, public-interest technologists,
community organisations and people affected by allocation rules.

1. Open the published synthetic digital-service scenario and inspect activity options, resource
   coefficients, hard limits and modeled benefit.
2. Change the energy or water limit.
3. Inspect the resulting activity mix, resource use, headroom, objective and finite-difference
   marginal values.
4. Compare two published allocation rules applied to the same modeled objective.
5. Review the rule authority, assumptions, limitations and contest question.
6. Download the scenario or current run record for local reproduction.

### Implemented scope

**Included:** one synthetic, single-period scenario; two activities; two hard resource constraints;
a declared objective; two post-optimization allocation rules; a deterministic browser solver;
local sensitivity controls; source, data, documentation, fixtures and tests.

**Excluded:** real service, producer or community data; forecasts and AI; arbitrary scenario
authoring; multi-period dynamics; a generalized world model; user accounts; a live registry; legal
ownership; tokenization; voting or DAO execution; live payment or settlement; claims of fairness
or verified impact.

### Synthetic-only validation criteria

- A second implementation reproduces the synthetic baseline within a stated tolerance.
- The exchange quote changes predictably when only one synthetic resource constraint changes.
- Reviewers can trace each conversion term and identify assumptions, failure cases and omitted
  factors.
- The code, synthetic scenario and method remain usable without a paid Nxus service.

The implementation and tests establish calculation reproducibility only. They do not validate
resource measurements, market demand, reduced fees, fairness, public benefit or real-world impact.

## Shared principles across the stages

| Principle | Nxus exchange vision | Current simulator |
|---|---|---|
| Explicit units and assumptions | Define a synthetic reference unit, scarcity adjustment and exchange quote | State synthetic activity coefficients and resource units |
| Reproducible calculations | Test an agreed decision process | Reproduce optimization, marginal values and distribution |
| Provenance and limits | Define data origin, access and retention | Label synthetic inputs and model limitations |
| Contestability | Requires a real institution and dispute route | Exposes rule authority and a question for critique |

The stages share one purpose but have different evidence boundaries. The current project uses
synthetic data only; do not add live FX, customer, loyalty, financial or ecological records.

## Evidence sequence

1. Specify the synthetic unit-of-value rule and its stability target.
2. Connect the existing shadow-price calculation to a simulated exchange quote between two
   synthetic services.
3. Test sensitivity, reproducibility and failure cases; publish the formula, source and limitations.
4. Keep the broader business and public-benefit claims labelled as hypotheses until supported.

This sequence has no committed dates and does not promise a commercial pilot, partner or real-data
access.
