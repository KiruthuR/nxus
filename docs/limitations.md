# Limitations and unresolved questions

The public simulator is an open, synthetic research artifact. These limitations define what its results can and cannot support.

## What exists

- A browser reference implementation that solves one synthetic, one-period resource-constrained allocation problem.
- Two declared allocation rules applied to the modeled objective after optimization.
- A method, data file, downloadable run record and tests for reproducibility.
- A separate earlier synthetic agricultural reference, reserved for its focused demonstration video.

The public simulator is not a market, governance institution, ownership platform, financial product, payment system or validated decision tool.

## Limitations

### 1. Synthetic inputs, not observations

The public scenario values are invented. No provider, user, community, actual service quality, energy use or water use is represented. Passing the baseline test confirms calculation parity, not truth.

### 2. One period and linear relationships

The model assumes fixed benefit and resource coefficients, divisible activity levels and one period. It omits uncertainty, timing, quality, capacity interactions, changing returns and impacts over time.

### 3. The objective is a choice

The coefficients 10 and 18 define a modeled objective in MVU. They are not revenue, social value, welfare, market prices or facts inferred from service users.

### 4. Marginal values are local and conditional

The simulator computes a right-hand finite difference with `ε = 1e-4 × limit`. It reports the value of a small relaxation under the current inputs. Prices can change when a different constraint binds, and degeneracy can permit more than one valid marginal value. A shadow price is not an intrinsic resource value or market price.

### 5. Allocation rules are not fairness findings

The 80/20 and 50/50 splits are authored assumptions. The simulator cannot decide who deserves value or establish consent, ownership, legitimacy, entitlement or a real distributional effect.

### 6. Rule authority is placeholder metadata

The fixture records “Scenario author”, version 1, and a contest question. That label does not represent a legitimate authority. Affected-user review has not taken place.

### 7. A reproducible run is not a verified input

The downloaded JSON records inputs and outputs for repetition. It does not independently validate the source, authenticate a participant or prove that a real resource was used.

### 8. No commercial direction has been selected

Nxus has no selected commercial problem, user, payer, partner, data access, pilot or willingness-to-pay evidence. Loyalty conversion remains a separate candidate from earlier exploration, not the current Nxus wedge. No business outcome is guaranteed.

### 9. The interface is a demonstration

The page runs locally and has automated tests. It has not been evaluated with independent reviewers or affected users. Its usability and public benefit remain to be tested.

### 10. No live transactions or legal mechanism

There are no accounts, live points balances, conversion, token, wallet, exchange, ownership registry, payment or settlement in Nxus. No legal opinion establishes rights or financial treatment.

## Questions that could change the design

1. **Who can set and challenge a rule?** The simulator exposes a placeholder authority and contest question but does not provide a process.
2. **Which assumptions would affected users reject?** No user review has identified exclusions, missing roles or harmful outcomes yet.
3. **Can independent readers reproduce the public case?** Tests cover implementation consistency; external reproduction remains outstanding.
4. **Which resource-aware decision matters to a user and payer?** No affected user or payer has validated a commercial problem.
5. **What evidence would justify any live use?** Data permissions, legal analysis, security, fraud controls, operations and a governance route remain unaddressed.
6. **When should the project stop?** If public review finds the simulator misleading or discovery fails to identify an affected user and payer for a consequential problem, publish that finding rather than expand by default.

## How to challenge the work

Open a repository issue with the scenario version, input or rule you changed, the result you reproduced and the limitation or omission you identified. Do not include personal data, private account records, credentials or unconsented data.

The older agricultural example has separate assumptions and limits; its video-only presentation boundary is documented in [`farmer-video-use-case.md`](farmer-video-use-case.md).
