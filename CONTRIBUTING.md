# Contributing to nxus

nxus is early, and the most useful contribution right now is a question the evidence cannot answer, a number it gets wrong, or a real product case we should test.

## The three things that help most

1. **Challenge the evidence and comparability.** Run the tests, change an observation or source, or point at a comparison that should be refused (or refused unnecessarily). The rules live in `web/assets/compare-logic.js` and `web/assets/tests/compare-logic.test.js`.
2. **Challenge the assessment and valuation design.** Ask where a method assumes something it should not: a constant that should be a parameter, a weight that hides a material difference, a valuation that reads like a market price. Open an issue with the calculation.
3. **Bring a real case.** A coffee exporter, cooperative, roaster or importer with data they can share under a licence and consent. One real product profile is worth more than a hundred illustrative ones.

## Before you open a pull request

- **Rebuild the pages** if you changed content or data:
  `python scripts/build_site.py` and `python scripts/build_lens.py`
- **Run the tests** from the repository root:
  - `python tests/test_lens_data.py` — data integrity, evidence rules, pages, brand lower-case
  - `node web/assets/tests/compare-logic.test.js` — comparability rules
  - `python tests/test_models.py`, `python engine/tests/test_lp.py`, `python engine/tests/test_engine.py` — value model
  - `node web/app/tests/lp.test.js`, `node web/app/tests/public-simulator.test.js` — simulator
  - `python scripts/check_links.py` — all local links
- **Keep the brand lowercase.** The company name is always `nxus`, never capitalised. A test enforces this across the public web files and docs.
- **Keep it dependency-free.** Python uses the standard library only; the site uses no framework, build step, CDN or third-party tracker.
- **Be honest in writing.** British spelling. Label what is implemented, demonstrated with public data, in development, designed or proposed. Never present a model estimate as a measurement; never present a fictional product or claim as real.
- **Do not compare what cannot be compared.** Numeric comparisons require the same indicator, unit, observation type, source/method family, geographic scope level and reporting year.
- **Never treat a missing observation as good or poor performance.** Gaps stay gaps.
- **One change per pull request**, with a sentence saying what it changes and why.

## What we will not merge

- A score, ranking, valuation or environmental-cost estimate that hides its inputs, assumptions, weights or uncertainty, or is presented as a market price.
- Consumer-facing claims that charge producers for access to their own data or make participation conditional on surrendering data rights.
- Blockchain, token, stablecoin or wallet code at this stage.
- Analytics, cookies, trackers or third-party scripts on the website.
- Any data that cannot be openly licensed, or that identifies a person, farm or supplier without consent.
- Stock photography or real brand marks in illustrative profiles.

## Decisions and conduct

Significant decisions are recorded in `docs/decisions.md` with the date and reasoning. If your change contradicts one, add a new entry rather than editing the old one. Be direct and be kind: this is evidence meant for people who are usually not in the room.
