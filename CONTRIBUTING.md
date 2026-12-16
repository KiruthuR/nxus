# Contributing to nxus

nxus is early, and the most useful contribution right now is not code. It is a question the
evidence cannot answer, a number it gets wrong, or a reason a product reader would not trust it.

## The three things that help most

1. **Break the evidence model.** Run the tests, change an observation or source, and tell us
   where the result stops making sense. Open an issue with the data file and the output.
2. **Challenge the comparability rules.** Point at a place where two values are compared that
   should not be, or where a genuine comparison is refused unnecessarily. The rules are in
   `web/assets/compare-logic.js` and tested in `web/assets/tests/compare-logic.test.js`.
3. **Bring a real case.** A producer, buyer or category with data you can share under an open
   licence. One real profile is worth more than a hundred illustrative ones — with consent,
   provenance and the right to withdraw.

## Before you open a pull request

- **Rebuild the data-driven pages** if you changed `data/lens/`:
  `python scripts/build_lens.py`
- **Run the tests** from the repository root:
  - `python tests/test_lens_data.py` (data integrity, evidence rules, retrieved values)
  - `node web/assets/tests/compare-logic.test.js` (comparability rules)
  - `python tests/test_models.py` (Valuation Lab models layer)
  - `python engine/tests/test_lp.py`
  - `python engine/tests/test_engine.py`
  - `node web/app/tests/lp.test.js` (simulator optimiser)
  - `node web/app/tests/public-simulator.test.js`
  - `python scripts/check_links.py` (all local links)
- **Keep it dependency-free.** Python uses the standard library only. The site uses no
  frameworks, build step, CDN or third-party trackers. A reviewer should be able to read every
  line and open any page directly.
- **Be honest in writing.** British spelling. Define jargon the first time. Never describe a
  model estimate as a farm measurement. Label a fictional product or claim as fictional in the
  same place it appears.
- **Do not compare what cannot be compared.** Numeric comparisons require same indicator, unit,
  observation type, source/method family, geographic scope level and reporting year.
- **Never treat a missing observation as good or poor performance.** Gaps stay gaps.
- **One change per pull request**, with a sentence saying what it changes and why.

## What we will not merge

- Anything that adds a sustainability score, a ranking, a price or a valuation to Product Lens
  (see `docs/decisions.md`, D-05).
- Blockchain, token, stablecoin or wallet code — the Lab is research and keeps MVU as a
  modelled unit, not money.
- Analytics, cookies, trackers or third-party scripts on the website.
- Any data that cannot be openly licensed, or that identifies a person, farm or supplier
  without consent.
- Stock photography or real brand marks in the illustrative profiles.

## Decisions and conduct

Significant technical decisions are recorded in `docs/decisions.md` with the date and reasoning.
If your change contradicts one, add a new entry rather than editing the old one. Be direct and
be kind: this is evidence meant for people who are usually not in the room.
