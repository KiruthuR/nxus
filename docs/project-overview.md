# Project overview

nxus develops interoperable economic infrastructure connecting ecological value, productive
activity and financial exchange. This stage concerns one agricultural case, one model and one
public demonstration.

## The proposition in one paragraph

Production depends on ecological conditions — water, soil, land, climate — that economic decisions
rarely price. As a result, a producer can deplete the resource base of their own business without
any signal reaching the buyer, the lender or the price. nxus makes those conditions legible as
*marginal values under stated assumptions* (shadow prices), shows the arithmetic behind every
number, and connects verified improvements to claims that can be recognised and eventually
exchanged. The first case is cotton; the long-term question is what economic infrastructure would
look like if ecological limits were a first-class input to price, credit and trade.

## Why this stage is deliberately small

The project has a large thesis and a small implementation, on purpose. The thesis — a different
architecture for valuing plural contributions — cannot be validated in a year or by one person.
The implementation can be: one scenario, one model, one claim type, one chain of arithmetic,
published openly and tested.

The test of this stage is not whether the model is impressive. It is whether a reader can open the
repository, run one command, and understand exactly what was assumed, what was computed, and what
remains unknown.

## What exists today

| Layer | Artefact | State |
|---|---|---|
| Accounting | `models/resource_accounting.py`, `data/synthetic/cotton_farm_data.csv` | Working |
| Value model | `engine/lp.py`, `engine/shadow_price.py`, `data/scenario.json` | Working, tested |
| Claims | `engine/claim.py` | Working, tested |
| Clearing | `engine/claim.py`, `data/fixtures.json` | Working, tested |
| Interfaces | `web/app/` (dashboard), `web/` (site) | Working, static |
| Documentation | `README.md`, `docs/` | Written |

## What does not exist

A pilot, a partner, a user, a customer, real field data, a legal opinion, an implemented currency,
a token, a settlement system, or a validated commercial model. The README says this in the same
sentence as the claims, every time.

## Intended users

The primary user is a producer or producer organisation whose economic position the project exists
to improve. The paying user, if there is one, is more likely a buyer, lender, insurer or programme
that needs verifiable ecological evidence. The field — researchers and developers — is a
deliberate third audience, because an open method is the point.

## Where the project is going

Four quarters: freeze and ground the model (Q1); make it real with one dataset and a published
verification report (Q2); run one pilot with one claim type and one season (Q3); open release,
standards comment and a decision about institutional form (Q4). See `roadmap.md`.

The original ambition — a multi-tiered unit of account reflecting currencies, commodities and
ecological constraints — is preserved as a research direction and explicitly excluded from this
implementation. See `decisions.md` D-06 and `research-foundations.md`.
