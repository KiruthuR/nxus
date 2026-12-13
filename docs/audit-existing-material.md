# Audit of existing nxus material

**Date:** 13 December 2026 · **Scope:** everything visible in the workspace, the Desktop `nxus`
folder, the `ORACLE` archive and the pre-existing `nxus-engine` directory.

**Purpose:** to recover work that already existed, establish what is implemented versus
designed versus merely proposed, and record what was reused, what was rebuilt, and what was
deliberately left untouched. Nothing in this audit deletes or overwrites prior work.

---

## 1. What existed before this build

### 1.1 Implemented functionality (working code)

| Path | What it is | State on inspection |
|---|---|---|
| `nxus-engine/engine/shadow_price.py` | LP value model; shadow prices as finite differences over a SciPy `linprog` solve | Working, but required NumPy + SciPy |
| `nxus-engine/engine/claim.py` | Claim quantity (delta × additionality × permanence × leakage), conversion limit, SHA-256 provenance, multilateral netting | Working; behavioural port kept |
| `nxus-engine/engine/demo_run.py` | Validates a demo model against JSON Schema, computes claims and clearing, writes `demo_output.json` | Working; required `jsonschema` |
| `nxus-engine/engine/tests/test_engine.py` | Four plain-Python tests: duals, zero price when slack, claim arithmetic, clearing | Passing |
| `nxus-engine/schema/value_model.schema.json` | 39 KB, 13-entity JSON Schema (governance, objective, basket, actor, state variable, method, observation, contribution, constraint, shadow price, claim, conversion rule, settlement) | Valid, documented |
| `nxus-engine/schema/demo_model.json` | A validated instance: soil carbon, care, consumer participation, clearing cycle | Valid |
| `nxus-engine/dashboard/index.html` + `serve.py` | Read-only dashboard rendering `demo_output.json`; standard-library HTTP server; `.replit` config | Working, no write access |
| `nxus-engine/parser/build_corpus.py`, `show_doc.py`, `render_schema.py` | Corpus extraction/indexing from PDF, DOCX, PPTX; data-dictionary generator | Working |
| `nxus-engine/docs/model_card.md` | 256-line formal model: state variables, contribution, shadow prices, claims, basket unit, clearing, limitations, source mapping | Strong; the intellectual core of the prior engine |
| `nxus-engine/docs/architecture.md`, `data_dictionary.md` | Pipeline, deployment, threat model; generated field dictionary | Working |
| `deliverables/*` | NTU research proposal (DOCX/PDF), Arch architecture specification (DOCX/PDF + diagram), strategy memo, convertibility deck (PPTX/PDF), research proposals, literature map, founder brief, `PROJECT_INDEX.md` | Complete documents, not code |

### 1.2 Conceptual designs (specified, not implemented)

- **The nxus white paper** (`oracle/00-sources/nxus/nxus - White Paper.docx`): multi-tiered
  stablecoin reflecting fiat, virtual currencies and commodities; volatility translated from
  price to supply; airline-miles index idea; TAM/SAM/SOM analysis. A venture thesis, not a system.
- **The pitch deck** (10 slides) and **Lean Canvas**: the commercial framing of the stablecoin
  thesis.
- **The Arch architecture** (`deliverables/Arch_Architecture_From_Recognition_to_Settlement.docx`):
  eight-stage recognition chain, separation-of-powers matrix, two-key rule, Aqua Polis governance,
  shadow-price interface into smart contracts. A design specification with no executable code.
- **Atlantis / Aurora / Neptune / Poseidon / Governance-Aware Finance** source material
  (`oracle/00-sources/nxus/`): governance and financial-architecture essays that supply the
  constitutional framing ("infrastructure is constitutional", authority and review cycles).
- **`nxus-engine/docs/model_card.md` §2.5** specifies a basket unit and a rebasing rule
  (price–supply translation with a constant-product invariant). Specified in mathematics only.

### 1.3 Proposed but unimplemented

- The **basket unit / multi-tiered currency** itself; no issuance, redemption, reserves,
  liquidity or monetary-stability mechanism exists in code.
- Any **world-model or scenario-simulation layer**; the prior engine is static, single-period.
- **Live settlement, tokens, wallets or exchanges**; the prior work explicitly defers all of them.
- The **legal character of a claim** (security, e-money, commodity, carbon credit, contractual
  right); identified as decisive and unresolved in `model_card.md` §9.
- Any **real data, pilot, partner, user or field validation**.
- A **pilot pipeline** from plot records through to an issued claim.

### 1.4 Material that must not be published

- `nxus-engine/data/corpus.json` and `nxus-engine/data/cs50/` contain CS50 course text exported
  from Google Drive. Third-party teaching material is not ours to redistribute. It remains in
  the private workspace and is excluded from the public repository.
- Personal documents unrelated to the project are excluded from the repository.

---

## 2. New work produced during this build

| Path | What it is |
|---|---|
| `nxus/engine/lp.py` | Dense simplex, Bland's rule, standard library only |
| `nxus/engine/shadow_price.py` | Same public API as the prior engine, no SciPy; prices by finite-difference re-solve |
| `nxus/engine/claim.py` | Behavioural port of the prior claim and clearing logic |
| `nxus/engine/run_demo.py`, `engine/tests/*` | Demo runner and 12 tests, including 200 random LPs checked against brute-force vertex enumeration |
| `nxus/data/scenario.json`, `data/fixtures.json` | The 1,000-hectare cotton scenario and the Python output used as the browser cross-check |
| `nxus/models/resource_accounting.py` | Plot records → resource ledger; the accounting layer that did not previously exist |
| `nxus/models/shadow_price_model.py` | Baseline solve and fixed-plan comparison (A: 700/300, B: 400/600) |
| `nxus/data/synthetic/cotton_farm_data.csv` | Ten synthetic plots, native units only |
| `nxus/tests/test_models.py` | Tests for the accounting and comparison layers |
| `nxus/web/` | Static site (`index`, `method`, `about`) and interactive dashboard (`app/`) with three panels |
| `nxus/README.md`, `LICENSE`, `CONTRIBUTING.md`, `vercel.json`, `.gitignore`, `docs/` | The public project shell, documentation and decision log |

**Working notes, not published:** `work/brief.md` (source of truth for the build),
`work/application-draft.md` (Fellowship application copy), `work/check_limits.py` (word-limit
gate), `work/extracted/` (PDF text extraction), `work/shots/` (rendered page images).

---

## 3. What was reused, rebuilt, and deliberately not reused

**Reused (concept and behaviour):** the LP-dual framing of shadow prices; the claim formula with
additionality, permanence and leakage; the conversion-limit concept; the two clearing efficiency
metrics; the provenance-hash discipline; the authority-and-review-cycle governance fields; the
model card's limitations framing; the project name and the airport-to-field origin of the idea.

**Rebuilt (same semantics, new implementation):** the optimiser, because SciPy and NumPy made the
reference implementation heavier than its purpose justified. The result is ~150 readable lines
with a brute-force correctness test — a stronger claim to inspectability than a call to `linprog`.

**Not reused (deliberately):** the stablecoin issuance and rebasing mechanism in the MVP; the
multi-tiered basket unit; the corpus parser (it indexes third-party material); the JSON Schema
as an execution dependency (the concepts survive in the model documentation and in `claim.py`,
while the 39 KB schema remains in the private archive until the field set is frozen).

**Preserved untouched:** every file listed in §1.1–§1.3 remains where it was, unmodified. The
new repository is additive.

---

## 4. Decisions arising from the audit

- The public repository is one project, not a rebuilt archive: it contains only material that is
  ours, inspectable and relevant to the current proposition (see `decisions.md` D-01).
- Dependencies were removed rather than pinned, because the audience is a reader, not an installer
  (D-02).
- The stablecoin remains out of the MVP until a specific requirement justifies it (D-06).
- Two synthetic datasets exist for two different purposes and are not yet reconciled (D-08);
  this is recorded as a Q1 roadmap item rather than hidden.
- The original white paper and decks are treated as intellectual history. Where their claims
  outrun the code — a global currency, a stable unit, an implemented world model — the repository
  says so plainly.

---

## 5. Open recoverable material

The following prior work is relevant and has **not** yet been brought into the repository. It is
recoverable if the project needs it:

1. **The 13-entity JSON Schema** — worth reinstating once the field set is frozen with design
   partners, because it encodes governance, methods and conversion rules that the current code
   only partially represents.
2. **The Arch eight-stage recognition chain** — a clearer account of validation and authorisation
   than the current four-step chain; useful for the claims layer.
3. **The corpus parser** — useful privately for searching the archive; never for publication.
4. **The convertibility deck** — the long-term monetary thesis, useful for a research paper, not
   for a product page.
