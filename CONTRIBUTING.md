# Contributing to nxus

nxus is early, and the most useful contribution right now is not code. It is a
question the model cannot answer, a number it gets wrong, or a reason a
cooperative would not use it.

## The three things that help most

1. **Break the model.** Run the tests, change an assumption, and tell us where
   the result stops making sense. Open an issue with the scenario, the change
   and the output you got.
2. **Challenge the economics.** Point at a place where the model quietly
   assumes something it should not: a constant that ought to be a parameter, a
   constraint that is treated as natural when it is a policy choice, a margin
   that ignores a cost.
3. **Bring a real case.** One season, one cooperative, one soil laboratory. If
   you have data and permission to share a de-identified version, that is worth
   more than a thousand lines of code.

## Before you open a pull request

- **Run the tests.** From the repository root:
  - `python engine/tests/test_engine.py`
  - `python engine/tests/test_lp.py`
  - `python models/resource_accounting.py`
  - `python models/shadow_price_model.py`
  - `python tests/test_models.py`
  - `node web/app/tests/lp.test.js` (if you changed the dashboard)
- **Keep the two implementations in step.** The Python engine and the browser
  dashboard compute the same model independently. If you change the model in
  one, change the other, and the fixtures in `data/fixtures.json` with them.
- **Keep it dependency-free.** The Python side uses the standard library only.
  The web side uses no frameworks, no build step and no CDN. That is a design
  constraint, not an accident: a reviewer should be able to read every line.
- **Be honest in writing.** British spelling. Define jargon the first time.
  Never describe a model output as a measurement. If a number is synthetic,
  say so in the same sentence.
- **One change per pull request**, with a sentence saying what it changes and
  why.

## What we will not merge

- Anything that presents the model as a valuation of nature, or a shadow price
  as a market price.
- Blockchain, token, stablecoin or wallet code. There is no justified
  requirement for it yet (see `docs/decisions.md`, D-06).
- Analytics, trackers or third-party scripts on the website.
- Any data that cannot be openly licensed, or that identifies a person without
  their consent.

## Decisions and conduct

Significant technical decisions are recorded in `docs/decisions.md` with the
date and the reasoning. If your change contradicts one, add a new entry rather
than editing the old one. Be direct and be kind; this is infrastructure for
people who are usually not in the room, and the tone we use with each other
tends to become the tone we use with them.
