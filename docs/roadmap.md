# Roadmap

Twelve months, four quarters, one public release note at the end of each. The sequence is
deliberately: freeze what exists, make it real, test it where it matters, then open it and decide
what it should become.

## Q1 — Freeze and ground

**Objective:** make the model trustworthy enough to take to a partner.

- Freeze the value model and publish the method, data dictionary and limitations. The method is
  currently documented; it is not yet frozen against change.
- Reconcile the two synthetic datasets (`data/scenario.json` and the plot CSV) into one pipeline so
  a reader is not left asking which numbers are "the data" (decision D-08).
- Systematic literature search to establish whether the operational join is novel, and publish a
  short position paper either way.
- Decide the legal question with counsel: what *is* a claim in Kenya, and in the jurisdiction of a
  prospective buyer?
- Choose the pilot domain: one crop, one region, one claim type, one buyer or lender.

**Exit criterion:** a methodology document and a legal opinion you could show a cooperative without
embarrassment.

## Q2 — Make it real

**Objective:** replace synthetic inputs with one season of real (or de-identified historical) data.

- Release v1 of the engine and dashboard to a small group of reviewers, including at least one
  producer-facing organisation and one technical reviewer who is not sympathetic.
- Obtain one dataset: one cooperative, one soil laboratory, one season. Audit its quality openly —
  missing plots, inconsistent units, sample size, laboratory method.
- Publish a verification report: baseline method, uncertainty, what could not be established, and
  what failed.
- Define the claim specification that a buyer would actually act on: quantity, unit, confidence
  interval, validity, conversion limit, liability.

**Exit criterion:** a third party can reproduce a claim from the record without re-doing the
measurement.

## Q3 — Pilot

**Objective:** test the whole chain once, in the world, with a real counterparty.

- One producer, one buyer or lender, one claim type, one season.
- Measure: cost to verify one claim; time to verify; whether the counterparty acted (paid, lent,
  adjusted terms); what they did not trust and why.
- Run a contest exercise: put the valuation in front of the people whose land it describes and ask
  them to attack it.
- Publish the result, including a negative result.

**Exit criterion:** evidence either that a claim changed a decision, or a documented reason it did
not. Both are publishable outcomes.

## Q4 — Open release and decide

**Objective:** leave behind something others can use, and choose the next institutional form on
evidence.

- Open release: engine, dataset (licensed), API documentation, methodology, worked example.
- Public workshop with producers, technologists and at least one sceptical economist.
- Submit the method to one standards body for comment.
- Decide the next form: a company, a cooperative, a public institution, a standard, or a research
  programme. The decision should follow the pilot, not the pitch.

**Exit criterion:** a reader can take the method and use it without speaking to us.

## Kill criteria

The project should stop, or change fundamentally, if:

1. **Verification costs more than the claim is worth** to any counterparty. Then the economics are
   wrong, not the marketing.
2. **No counterparty will act on a claim** even when it is verified. Then the problem was never
   information.
3. **Producers will not grant the data rights** the model needs, for reasons that are legitimate.
   Then the consent design is wrong, and the project must not proceed by weakening it.
4. **The legal character of a claim cannot be established** in any usable jurisdiction. Then the
   project can still be a research and measurement contribution, but not an economic one.

Each of these is a real possibility. The roadmap is built so that each is discovered early and
cheaply rather than late and expensively.

## Beyond twelve months

The original nxus thesis — a multi-tiered unit of account reflecting currencies, commodities and
ecological constraints, with volatility translated from price to supply — is preserved as a research
direction and is explicitly out of scope here (decision D-06). It becomes relevant only after the
claim layer is validated, because a currency built on an unvalidated valuation would be a
mechanism for distributing a mistake.

The world-model direction is treated the same way: a research question about how ecological and
economic systems interact over time, not a feature to build now. The single-period model is honest
about being single-period.

## What is not on the roadmap

A token, a wallet, an exchange, a consumer app, a marketplace, a mobile application, a data
marketplace, or a global currency. Each is a distribution or licensing decision that follows the
validation work; none is a validation of the model.
