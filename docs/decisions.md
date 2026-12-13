# Decision log

Significant technical and product decisions, with the reasoning, so that a later reader can
disagree with the reasoning rather than guess at it. New decisions are appended; old entries are
not rewritten. Each entry states whether it is revisitable.

**D-01 · One public repository, not a rebuilt archive.** · 13 Dec 2026 · Revisitable
The public project is a single `nxus/` repository containing only current, relevant and
publishable material. Prior work (schemas, decks, research documents) stays in the private
archive and is referenced from `audit-existing-material.md`, not copied in. *Why:* the repository
should be readable end to end; an archive with three competing framings would confuse a reviewer
and would force us to publish third-party material we cannot license.

**D-02 · Standard library only on the Python side.** · 13 Dec 2026 · Revisitable if performance
becomes binding
The prior engine depended on NumPy and SciPy. The port implements the simplex directly (~150
lines, Bland's rule) and requires nothing but Python 3.10+. *Why:* a model that determines what a
limit is worth should be verifiable by someone who is not a Python developer, and a reviewer
should be able to run it anywhere. The correctness cost is covered by a test that checks 200
random small problems against brute-force vertex enumeration to 1e-7. *Trade-off:* slower and
less numerically robust than HiGHS on large problems. Acceptable at 4 variables and 4 constraints;
not acceptable if the model grows.

**D-03 · The browser dashboard is an independent second implementation.** · 13 Dec 2026 ·
Revisitable
The dashboard reimplements the optimiser in JavaScript rather than calling Python. It shares no
code with `engine/`. `data/fixtures.json` is the contract: produced by Python, cross-checked by
the dashboard test suite to 1e-6. *Why:* a reviewer should be able to move a slider and see a
price without installing anything, and two independent implementations agreeing is stronger
evidence than one implementation asserting itself. *Cost:* the model must be changed in two
places; a test detects drift but does not prevent it.

**D-04 · Shadow prices by finite-difference re-solve, not solver duals.** · 13 Dec 2026 ·
Revisitable
The price of a constraint is computed as `(V(b+ε) − V(b)) / ε`, floored at zero, with ε relative
(1e-4 × |limit|). *Why:* the re-solve is explainable to a non-specialist and is displayed
verbatim on the dashboard, including V(b), V(b+ε), ΔV and ε. Solver duals would be faster but
would present a number without a visible derivation. *Known limitations:* one-sided (right-hand)
derivative; a degenerate model may have multiple optimal bases; near a basis change the finite
difference can straddle a kink (the dashboard has a documented example near the water threshold).
These are documented in `limitations.md` and in the model documentation.

**D-05 · The project is described as "concept stage" even though the code runs.** · 13 Dec 2026 ·
Revisitable by the project owner
The repository contains a working reference implementation, but there is no product, no pilot and
no user. Calling the project a working prototype would overstate what a producer could do with it
today. Copy therefore says "concept stage" and "working reference implementation" together, and
traction statements lead with zeros. *Why:* the project's credibility depends on not being caught
overstating; a first-year fellowship application that says "no users yet" and can prove what does
exist is weaker as marketing and stronger as evidence.

**D-06 · No blockchain, token, stablecoin, wallet or exchange in the MVP.** · 13 Dec 2026 ·
Revisitable only with a specific, documented requirement
The original nxus thesis centres on a multi-tiered unit of account. That thesis is preserved as
research direction and explicitly excluded from the implementation. *Why:* a currency requires
decisions about issuance, redemption, reserves, liquidity, monetary governance and legal
character that are all unresolved; building the instrument before the valuation it depends on
would be building the roof first. The chain from accounting to claims to clearing is the part
that can be validated now.

**D-07 · A scenario designed to have two binding and two slack constraints.** · 13 Dec 2026 ·
Revisitable
The cotton scenario's coefficients and limits were chosen so that land and net emissions bind
while water and working capital have headroom. *Why:* a demonstration in which every limit binds
teaches nothing about scarcity. The zero prices are the pedagogically important result: they show
that a limit with headroom has no marginal value, and they make the interaction visible when the
water slider crosses its threshold.

**D-08 · Two synthetic datasets, deliberately unreconciled.** · 13 Dec 2026 · Q1 roadmap item
`data/scenario.json` holds stylised per-hectare activity coefficients for the optimiser;
`data/synthetic/cotton_farm_data.csv` holds plot-level records for the resource account. They are
not derived from one another. *Why:* deriving the optimiser coefficients from the plot data would
change the demonstration's numbers, break the fixtures and desynchronise the dashboard for no gain
at this stage. *Cost:* a reader may reasonably ask which numbers are "the data". The honest answer
is neither: both are synthetic illustrations of different layers, and unifying the pipeline is Q1
work.

**D-09 · MIT for code, CC BY 4.0 for documentation and data.** · 13 Dec 2026 · Revisitable
MIT for software; Creative Commons Attribution for prose, documentation and datasets. *Why:* the
project needs to be open in a way that requires no explanation and no legal reading. Apache-2.0
was considered for its patent grant and rejected as unnecessary at this stage of a reference
implementation; that judgement should be revisited if code with patentable mechanisms is
contributed.

**D-10 · The site is static with relative links and no purchased domain.** · 13 Dec 2026 ·
Revisitable
No frameworks, no build step, no CDN, no analytics, no trackers, no fonts loaded from a third
party. Internal links are relative so the same files work from `file://`, GitHub Pages and Vercel.
*Why:* the reviewers we most want to reach may be on slow or restricted connections, and a
project about not extracting value from people should not begin by sending their browsing data to
an advertising network. Deployment choices (Pages vs Vercel) are deliberately left to the owner
to decide.

**D-11 · Resource accounting stays in native units.** · 13 Dec 2026 · Revisitable
`models/resource_accounting.py` performs only arithmetic on recorded quantities: sums, per-hectare
and per-tonne ratios, and differences. It does **not** convert soil carbon to CO₂e, attach a
carbon price, or apply an ecosystem-service coefficient. *Why:* the conversion is a modelling
choice with a defensible but non-universal factor; mixing it silently into the accounting layer
would make an assumption look like a measurement. The optimiser's coefficients are explicitly
modelled, and labelled as such.

**D-12 · The dashboard states its own limitations on the page.** · 13 Dec 2026 · Revisitable
A permanent banner reads "Illustrative data. Model outputs, not measurements." Assumptions and
limitations sit at the foot of the dashboard, not in a separate policy page. *Why:* the interface
is where a number gets used; if the caveat is not there, it will not travel with the number.
