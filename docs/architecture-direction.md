# Architecture direction

**One continuous Nxus vision · synthetic prototype · staged implementation**

Nxus aims to connect ecological carrying capacity to monetary value and exchange, so products and
services can move across systems with less dependence on costly currency conversion. The existing
simulator demonstrates one early mechanism in that same vision: synthetic resource limits change a
modeled outcome, and explicit rules distribute it. The next synthetic stage must connect this
resource valuation to a stated Nxus reference value and an exchange quote.

`docs/technical-architecture.md` also records the retained synthetic agricultural reference. That
example is reserved for a focused demonstration video and is not loaded by the public simulator.

## Current mechanism: one synthetic resource decision

The interface should explain what a person can change, what the model calculates, how the modeled
benefit is distributed, and what remains unproven. Its current example is a one-period synthetic
digital-service scenario.

```text
Published synthetic scenario
  activities · resource use · limits · modeled benefit
                         │
                         ▼
             Recompute feasible activity mix
                         │
                         ▼
             Calculate resource use and slack
                         │
                         ├────────► Relax one limit and resolve
                         │           show finite-difference value
                         ▼
         Compare two declared allocation rules
                         │
                         ▼
       Show assumptions, status and limitations
                         │
                         ▼
             Download a local run record
```

The simulator shows “Scenario author” as fixture metadata. It does not create a legitimate
authority, appeal process, property right or governance institution.

## Proposed synthetic exchange architecture

```text
Synthetic resource scenario
  activities · resource use · carrying-capacity limits
                         │
                         ▼
          Optimizer and conditional shadow prices
                         │
                         ▼
      Declared reference basket and scarcity rule
                         │
                         ▼
   Synthetic Nxus quote for two products or services
                         │
                         ▼
      Simulated exchange and sensitivity report
                         │
                         ▼
  Units · assumptions · governance · limitations
```

Only the first two steps exist in the current browser model. The reference basket, scarcity
adjustment, exchange quote and simulated transaction are proposed work. They must not be described
as live money, a market price, or a functioning stablecoin. Define what the unit is stable against;
a resource-adjusted target is not automatically a fixed fiat peg.

## Current component responsibilities

1. **Scenario data:** one machine-readable synthetic fixture states the units, activity
   coefficients, hard resource limits, role shares, authority label and limitations.
2. **Local solver:** the browser implementation recomputes the activity levels and objective from
   the current energy and water limits. It has no server dependency.
3. **Marginal-value estimate:** each resource limit is relaxed by a small stated amount and the
   model is solved again. The interface and downloadable record expose the base and perturbed
   objective values.
4. **Allocation comparison:** two authored share rules distribute the same modeled objective
   after optimization. They do not alter the activity mix or establish fairness.
5. **Run record:** the browser creates a local JSON download with the scenario version, current
   inputs, outputs and marginal-value arithmetic. It contains no personal data, wall-clock
   timestamp or hash.
6. **Public interface:** units, synthetic status, assumptions and caveats appear next to the
   controls and results. The site has no account, analytics, network data request or persistent
   storage.

## One vision, separate implementation stages

The stablecoin/global-exchange ambition and the resource-aware valuation model are not separate
products. The model is a first technical proof; the next synthetic prototype should test how its
scarcity signal affects an exchange unit and quote. A potential business path remains unvalidated:
no customer, payer, partner, liquidity, fee reduction, legal approval or willingness-to-pay evidence
is established. This evidence boundary does not change the product vision.

## Architecture principles

- **Evidence:** name what supports a result and whether it is synthetic, observed or reviewed.
- **Authority:** state who selected the index and adjustment rule, which version applies and how it
  could be challenged.
- **Limits:** put carrying-capacity boundaries and model assumptions before the exchange output.
- **Reproducibility:** make the calculation and its inputs available for inspection.
- **Distribution:** disclose who receives the modeled value and that allocation is a choice, not a
  neutral consequence of arithmetic.
- **Stability:** identify the reference the unit tracks and how ecological scarcity can move it.
- **Exchange:** distinguish a synthetic quote from liquidity, payment, redemption or settlement.

## Current implementation versus future questions

| Capability | Current repository | Current simulator | Proposed Nxus exchange |
|---|---|---|---|
| Resource-constrained optimization | Synthetic scenarios and reference models | Digital-service example runs locally | Reuse as one model input |
| Marginal values | Finite-difference re-solves | Energy and water results shown with arithmetic | Candidate scarcity signal; not a market price |
| Nxus reference value | Not implemented | Not implemented | Synthetic basket and adjustment rule to be specified |
| Product/service exchange | Not implemented | Not implemented | Synthetic quote and simulated transaction only |
| Live money, accounts or settlement | Not implemented | Out of scope | Not in the application MVP |

## Data and privacy boundaries

The project uses synthetic inputs only. The public simulator runs in the browser. Its run record
contains model inputs and outputs, not user identity. Do not add real FX rates, customer or loyalty
records, field data, ecological measurements, reserves or payment transactions.

Do not add storage, accounts, analytics or external integrations without a specific approved
requirement. Any future real-data test must define its purpose, permission, access, retention,
correction and deletion rules before collecting data. Keep records from different domains and
purposes separate.

## Failure behavior and limits

- Invalid or infeasible inputs must fail visibly rather than produce a plausible substitute result.
- A marginal value is conditional on the current model assumptions; it is not a market price.
- Changing an allocation share changes the modeled distribution, not anyone’s legal ownership or
  receipt of money.
- Synthetic coefficients must remain labelled as synthetic in the interface and exports.
- Reproducing a calculation does not validate the truth, representativeness or fairness of inputs.
- The simulator and proposed exchange example are not suitable for decisions that depend on real
  ecological, economic or financial records.
- No automated legal agreement, rights-allocation or settlement system is implemented.
