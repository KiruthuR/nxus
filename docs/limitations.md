# Limitations and unresolved questions

This file is deliberately uncomfortable to read. If a claim in the repository is not supported,
the correction belongs here first.

## What the code is, precisely

- A **reference implementation** of a chain of reasoning: quantities → constraints → marginal
  prices → claims → netting.
- A **demonstration** that the chain can be made visible and checkable by a third party.
- **Not** a valuation of nature, a carbon-accounting standard, a credit rating, a legal
  instrument, a settlement system, or a product.

## Ten limitations

### 1. All data is synthetic
Every quantity in `data/` is invented. The cotton cooperative does not exist; its fields, yields,
water use, soil-carbon trajectory, obligations and prices are illustrative. The numbers
demonstrate that the mechanism runs, not that it is right about any farm. **Test:** open
`data/scenario.json`; every activity is a stylised coefficient.

### 2. Linear optimisation is a modelling choice
The value model assumes constant returns to scale, fixed input coefficients and no interaction
between activities. Real production has thresholds, rotation effects, timing, risk and
substitution. Linearity is chosen because it keeps the arithmetic inspectable — not because it
describes a farm. **Consequence:** the optimal mix should be read as an argument about scarcity,
not a recommendation to a cooperative.

### 3. Shadow prices are model-dependent and approximate
A shadow price here is a one-sided (right-hand) finite difference, floored at zero, computed with
ε = 1e-4 × |limit|. It is not a market price, not a measurement, and not unique: in a degenerate
model several bases may be optimal, each with a valid marginal value. The dashboard displays
V(b), V(b+ε), ΔV and ε so a reader can see exactly what produced the number. **Known artefact:**
with a water limit set 1 m³ above baseline use, the finite difference can straddle a kink and
report a carbon price of about 9.83 instead of 34.29; the panel's displayed working makes that
visible rather than hidden.

### 4. The objective function is a political choice wearing a number
"Maximum value" means maximum of a weighted sum whose weights, whose constraint limits and whose
authority are all choices. The model carries an `authority` and a review cycle for exactly this
reason, but no such institution exists yet. **Unresolved:** who sets the weights, by what
procedure, subject to what appeal.

### 5. No causal identification
Additionality, permanence and leakage are *inputs* to the claim arithmetic. The model can
represent a counterfactual baseline; it cannot prove one. Proving that a practice caused a
measured change requires experimental or quasi-experimental design, matched plots and field work
that has not been done. **Consequence:** a claim quantity is an arithmetic result conditional on
stated assumptions, nothing more.

### 6. Two synthetic datasets, not yet one pipeline
`data/synthetic/cotton_farm_data.csv` (plot records, native units) and `data/scenario.json`
(stylised optimiser coefficients) are separate illustrations and are not derived from one another
(decision D-08). Unifying them is Q1 work. Until then, a reader should not treat one as the source
of the other.

### 7. The legal character of a claim is unresolved
Whether a claim is a security, electronic money, a commodity, a carbon credit, a contractual right
or none of these decides whether the mechanism can operate at all. The answer is
jurisdiction-specific and requires counsel. Nothing in this repository is legal advice, and no
claim is enforceable because the code says so.

### 8. No pilot, partner, user or customer
Every statement about commercial potential in the README is a hypothesis. There has been no
conversation with a cooperative, buyer, lender, insurer or regulator in the course of this build.
Any document that implies otherwise is wrong.

### 9. Two implementations can drift
The Python engine and the browser dashboard are independent (D-03). They are kept in step by
`data/fixtures.json` and a test suite that compares to 1e-6. Tests prevent silent drift if they
are run; they do not enforce themselves. Contributing guidance requires changing both.

### 10. The interface is a demonstration
The dashboard has been verified by unit tests and a DOM harness that loads the page's scripts,
runs initialisation, asserts every rendered number and drives the controls. It has not been tested
with a real user in a real negotiation, on a low-end device, or on a slow connection. The literal
`file://` double-click is expected to work (no modules, no fetch) but should be confirmed by a
human.

## Unresolved questions that would change the design, not just improve it

1. **What is the claim redeemable for?** A claim with no redemption route is evidence, not an
   asset. Is it redeemed against a payment, a premium, a loan term, or nothing?
2. **Who bears the residual risk?** If a claim is later found to be overstated (fire, drought,
   reversal), who is liable — issuer, validator, or the model's authors?
3. **What does verification actually cost?** One soil sample, one laboratory, one season, one
   auditor. If verification costs more than the value it creates, the model has no business.
4. **Which limit deserves to be priced first?** Water, soil carbon, land or labour? Each implies a
   different data source and a different buyer.
5. **Does data portability survive commercial pressure?** The value proposition depends on a
   producer's record travelling between institutions. The institutions have an interest in it not
   travelling.
6. **Can a community contest a price?** The schema names an authority; it does not yet provide a
   route to challenge a valuation in practice.

## How to challenge this project

The most useful critique is a specific case where the model produces a number that would mislead
someone: a cooperative, a lender, a regulator. Open an issue with the scenario, the change and the
output. That is worth more than a general objection, and it is the kind of contribution the
project needs before any data becomes real.
