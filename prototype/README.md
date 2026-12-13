# Prototype

The interactive prototype already exists. It lives in [`../web/app/`](../web/app/index.html) and
is not a mock-up: it runs the model in the browser.

This file records what it is, what it deliberately is not, and what the intended experience should
become. Keeping the record here means the next person does not have to reverse-engineer the design
intent from the code.

## What exists now

`web/app/` is a single static page with three panels:

1. **What the limits are worth.** Sliders for the water limit, the net-emissions limit, working
   capital and a hypothetical regenerative premium. Every input event re-solves the linear program
   and re-renders the activity mix, the total value, and each constraint's use, headroom, binding
   state and shadow price.
2. **How the price is calculated.** For each constraint: V(b), V(b+ε), ΔV, ε and the division that
   produces the price — the actual arithmetic, with the numbers from the live solve. Also names the
   activities in the optimal basis, and states that this is a marginal value under stated
   assumptions, not a market price.
3. **From contribution to claim, and obligations to settlement.** The 40-hectare switch from
   conventional to regenerative cotton through additionality, permanence and leakage to a priced
   claim with a conversion limit; then four bilateral obligations netted to a settlement figure,
   with both efficiency metrics.

A permanent banner states that the data is illustrative and the numbers are model outputs.

## What it is not

- Not connected to any real farm, database or API.
- Not a product: no accounts, no roles, no persistence, no audit trail, no export.
- Not a recommendation to any producer. The scenario is invented.

## The intended experience (and what is built)

| Step | Intended | Built |
|---|---|---|
| 1. View an illustrative farm profile | Fields, area, practice, season | Partly — the scenario is a cooperative aggregate, not a per-field profile |
| 2. Inspect production and resource information | Yield, water, soil carbon, fertiliser, energy, cost | Yes, on the method page and in `data/synthetic/cotton_farm_data.csv`; not yet joined to the dashboard |
| 3. Adjust selected assumptions | Limits, margins, discounts | Yes — four controls; discounts are fixed and editable only in code |
| 4. Compare alternative production scenarios | A baseline plan vs an alternative plan | In the model (`models/shadow_price_model.py`), not yet in the interface |
| 5. See the resulting changes | Value, resource use, prices | Yes, live |
| 6. Understand the commercial opportunity | Which claim, for whom, worth what | Partly — the claim panel shows value; the counterparty and the decision are not represented |

## Design constraints for the next iteration

1. **The model must not be hidden behind the interface.** Any number shown must be reachable from
   a displayed calculation. This is why panel 2 exists.
2. **A zero is a result.** A constraint with headroom has no price; the interface must show that
   rather than omit it.
3. **No build step, no framework, no network.** The prototype must remain openable by a reviewer on
   a slow connection with nothing installed. If a future version needs a server, that is a
   different artefact with a different justification.
4. **Synthetic stays labelled.** If real data is introduced, the banner changes; it does not
   disappear.
5. **Accessible by construction.** Keyboard operable, labelled, `aria-live` on recomputed results,
   state never communicated by colour alone.

## What would make it a real prototype

- A per-field profile joined to the resource ledger, so a user sees the plot records behind the
  aggregate.
- An explicit plan comparison: hold two plans side by side and see the trade-off in value, water,
  emissions and claim value.
- An export: a signed, human-readable claim summary with its assumptions and its provenance hash.
- A contest control: a way to record a disagreement with a valuation and see what would change it.

None of these requires a new stack. They require a real dataset and a counterparty, which is a
question about the pilot, not the prototype.
