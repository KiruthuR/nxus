# Product and technical specification

**Product:** nxus Evidence Room  
**Version:** 0.1.0  
**Date:** 29 December 2026  
**Live:** https://nxus-pi.vercel.app/assessment.html  
**Status:** Working browser-side demonstrator; not a production customer deployment.

## 1. Product definition

The Evidence Room is a static, dependency-free browser application that helps a buyer's sourcing reviewer move from a set of sources and claims to a transparent, testable position on one Kenyan coffee lot.

It has one case, one decision, six criteria and a ledger of evidence. It does not produce a price, valuation, certification, legal opinion or composite score. It shows:

- what is sourced, reported, illustrative or not known;
- what is direct evidence and what is only country/context information;
- the criterion position under a stated rule;
- the conditions that remain before a buyer can rely on the record;
- a decision memo and a local export.

The cooperative, buyer, lot and direct records are synthetic. Four World Bank indicators and one SAFIC sector estimate are real and cited. The product is visibly labelled as illustrative.

## 2. Users and workflow

| Role in the demonstration | What they do |
|---|---|
| Buyer's sourcing reviewer | Reviews the record and uses the memo in a supplier or programme decision. |
| Seller/exporter (illustrative) | Would commission the assessment and supply or confirm records. |
| Cooperative and producer (illustrative) | Would consent to data use, provide records and have access/correction. |
| Assessor (the user in this demonstration) | Classifies evidence, records sources and limitations, and maintains the memo. |

The working workflow is:

1. Open the case overview and read the decision question.
2. Open **Evidence ledger**; review 16 items; filter by status and level.
3. Open an item's **Method, limitation and meaning**.
4. Add a new evidence item; the form validates title, criterion, status, level, scope and limitation. A verified item also needs a source and a method/review note. A not-known item cannot carry a value.
5. Open **Assessment**; six criteria are assessed from direct evidence only. Context indicators never support a criterion.
6. Open **Decision memo**; read the position, direct evidence, conditions and caveats.
7. Print the memo or export the current case as JSON.
8. Use **Reset demonstration** to restore the 16-item seed case.

Edits are stored in the browser with localStorage key `nxus-evidence-room-v1`. A version mismatch or malformed saved record is discarded and the seed case is restored. No data leaves the browser; no server, accounts, API or analytics are used.

## 3. Architecture

```text
data/assessment/kenya-coffee.json
        │
        ├── scripts/build_assessment.py ──► web/assessment.html
        │                                  └► web/assets/assessment-data.js
        │
        └── web/assets/assessment-data.js
                    │
                    ├── web/assets/assessment-logic.js  (pure rules; Node-compatible)
                    ├── web/assets/assessment.js        (UI and browser state)
                    ├── web/assets/assessment.css       (product styles and print styles)
                    └── web/assets/tests/assessment-logic.test.js
```

- **Generation:** `scripts/build_assessment.py` reads the JSON data and uses the site chrome helper to emit the static page, the browser data and the shared navigation/footer/scripts.
- **Runtime:** `assessment-data.js` defines `window.nxus_ASSESSMENT`; `assessment-logic.js` defines `window.nxus_ASSESSMENT_LOGIC` and also exports CommonJS for Node tests; `assessment.js` renders panels, handles tabs, forms, filters, persistence, export and print.
- **Build order:** `scripts/build_all.py` runs `build_assessment.py` last, after `fieldify.py`. `scripts/fieldify.py` treats `assessment.html` as a generated product page and skips rewriting it.
- **Hosting:** the repository deploys the static `web/` directory to Vercel with `vercel.json` output directory `web`. No build command is needed at deploy time because generated output is committed.
- **Dependencies:** none external. Fonts, icons and artwork are local. The page has no CDN, no analytics and no third-party script.
- **Compatibility:** classic script (no ES modules at runtime), `file://`-compatible, light theme default and the existing Instrument dark theme through `localStorage`.

### Files

| File | Purpose |
|---|---|
| `data/assessment/kenya-coffee.json` | Case, product record, sources, criteria, 16 evidence items and activity seed. |
| `scripts/build_assessment.py` | Generates the page and browser data; integrates the product into the site chrome. |
| `web/assessment.html` | Generated product page. |
| `web/assets/assessment-data.js` | Generated `window.nxus_ASSESSMENT` data. |
| `web/assets/assessment-logic.js` | Pure status, criterion, decision, memo and validation logic. |
| `web/assets/assessment.js` | UI rendering, tab semantics, form/filter handlers, localStorage, JSON export and print. |
| `web/assets/assessment.css` | Product layout, components, responsive rules, dark-mode overrides and print styles. |
| `web/assets/tests/assessment-logic.test.js` | 11 Node checks for the assessment rules. |
| `tests/test_lens_data.py` | 10 Python checks, including the new case/page and site tests. |
| `scripts/fieldify.py`, `scripts/build_all.py`, `scripts/site_chrome.py` | Build integration, footer link and page generation. |

## 4. Data model

The record starts from the Locsafe product-record vocabulary and adapts it to a coffee lot. Fields with Locsafe lineage are adapted, not copied from code.

### Product record

```json
{
  "productName": "Washed Arabica AA",
  "productCategory": "Coffee",
  "batchNumber": "NH-2026-014",
  "manufacturerName": "Nyeri Highlands Coffee Cooperative (illustrative)",
  "originCountry": "Kenya",
  "currentStage": "Exporter",
  "supplyChainStages": ["Production", "Wet mill", "Dry mill", "Export"],
  "certifications": [],
  "authenticationMethod": "Evidence record, not a digital passport"
}
```

The record deliberately says "Evidence record, not a digital passport". The product is not a certification or passport.

### Case

- `seller` and `buyer` (illustrative)
- `product` (name, lot, origin and product record reference)
- `decision` (question, owner, timing, type)
- `recordTrail` (three illustrative events: cherry delivery, wet mill completion and warehouse intake)
- The case carries no transaction, value or price.

### Source

Each source has an id, organisation, title, URL where applicable, source type and access date. The seed includes:

| Source | Use | Limit |
|---|---|---|
| World Bank WDI | Four Kenya indicators: water stress, forest area, agricultural land and irrigated land | National indicators cannot support a lot-level claim. |
| SAFIC Kenya Agri Atlas | Coffee value chain, smallholder share and cooperative aggregation | Sector estimate; not this lot's terms. |
| Cooperative lot record | Illustrative commercial and production record | Fictional and unverified. |
| Cooperative self-report | Illustrative production and sourcing claims | Not independent. |
| Demonstration case record | Illustrative market, aflatoxin, labour and governance fields | Fictional. |
| `src-none` | Placeholder for not-known items | No reviewed source. |

### Criterion

Each criterion has id, name, description, `evidenceIds` and `nextEvidence`. The six criteria are:

1. Origin and provenance
2. Production conditions
3. Ecological dependency
4. Compliance readiness
5. Participation and data governance
6. Commercial context

### Evidence

An evidence item has:

- id and title;
- criterion ids and level (`direct` or `context`);
- status (`verified`, `reported`, `illustrative`, `unknown`);
- scope, value, unit, period and geography;
- method and source;
- limitation and a short statement of what it means.

User-added evidence is marked `addedBy: "demo-user"`, can be removed, is stored in localStorage and is included in the export. It cannot update the seed file.

### Activity

The activity log records events such as `evidence.added` and `evidence.removed`, with timestamp and detail. In the demo it is a local convenience log; it is not an auditable ledger.

## 5. Assessment rules

The rules are intentionally small enough to inspect.

- **Direct vs context:** Only `direct` items can affect a criterion's status. `context` items are displayed and counted separately.
- **Criterion states:**
  - **Supported** — at least one direct item is `verified`.
  - **Conditional** — no direct verified item, but at least one direct item is `reported`.
  - **Not yet supported** — neither condition holds. Illustrative and unknown direct items are shown but do not support the criterion.
- **Decision states:**
  - **Ready for buyer decision** — all criteria are supported.
  - **Conditional next step** — not all criteria are supported, but no criterion is not-yet-supported.
  - **Not yet sufficient** — at least one criterion is not-yet-supported.
- **No composite score:** There is no weighted total. The criteria remain separate so a strong showing on one does not hide a gap on another.
- **No price or valuation:** The memo states that the record does not set a price, monetary valuation, certification or legal due-diligence statement.
- **No automatic verification:** A user can classify an added item as verified in the demonstration and record a source and method. The product does not independently verify it. A production system would need a separate verification and review workflow.

Seed position: 4 verified context indicators, 6 reported direct claims, 3 illustrative direct records, 2 unknown direct items, 1 reported context item. All six criteria are conditional. The decision state is **Conditional next step**. If a direct verified item is added to a criterion, that criterion becomes Supported. The decision becomes Ready only when all six have direct verified support.

The 11 Node checks cover this behaviour, including that verified direct evidence can make the case ready and that context or illustrative evidence cannot.

## 6. Interface and accessibility

- Five-tab tablist: Overview, Evidence ledger, Assessment, Decision memo, Method.
- Tabs use `role="tab"`, `aria-selected`, `aria-controls`, `tabindex` and a linked `role="tabpanel"`. Left/right arrows, Home and End move between tabs.
- Evidence items use native `<details>` for method/limitation disclosure.
- Form controls have labels; errors use `role="alert"`; save state uses an `aria-live` status.
- Buttons have visible text. The page has one `h1` and a working skip link through the site chrome.
- Status is not conveyed by colour alone: every badge has a text label, and evidence badges also use distinct fill and border symbols.
- The page works at 390, 768, 1200 and 1440 pixel widths without horizontal overflow.
- Dark mode uses the existing Instrument theme and is tested separately.
- Print styles hide the site chrome, rail, other panels and non-memo controls; the decision memo prints on its own.
- No formal WCAG audit, screen-reader testing or security audit has been performed. Those are production requirements, not claims.

## 7. Locsafe reuse matrix

The Locsafe audit is recorded in the earlier reconstruction review. No Locsafe source code is used in the Evidence Room.

| Locsafe element | Decision | Use in this build |
|---|---|---|
| Product/passport record fields (`productName`, `batchNumber`, `manufacturerName`, `originCountry`, `currentStage`, `supplyChainStages`, `certifications`, `authenticationMethod`) | **Adapted** | Field concepts and names inform the product record in the evidence room. |
| Shipment/event trail vocabulary (custody and location events) | **Adapted** | An illustrative record trail is displayed in the rail. It is not a chain of custody or an audited ledger. |
| Product-oriented display | **Reused as a design idea** | The room is built around one product record and its evidence. |
| Go/Gin backend, API and data model | **Abandoned for this product** | Too heavy for a browser demonstration; the product has no server. |
| React/Vite front end and product-studio UI | **Abandoned** | The nxus site is static; the product keeps the Field/Instrument language. |
| Firebase/JWT split, identity and login | **Abandoned** | Not safe or necessary for a synthetic demonstration; production identity is a later requirement. |
| Blockchain, chain anchors, smart-contract or payment sketches | **Abandoned** | No token, currency, smart contract or payment rail is needed for the first decision. |
| IoT/webhook ingestion and dashboards | **Abandoned** | No live operational data; no field hardware or ingestion requirement in the first case. |
| Product Studio brand and studio narrative | **Abandoned** | The product is a decision tool, not a studio presentation. |
| Locsafe code or tests | **Not reused** | No code was copied. Locsafe has no automated tests at the audited head. |

No wholesale merge is recommended. Locsafe can be a future supplier of shipment/custody events or a separate product if both ventures have real customers. That would require explicit agreement, licensing/security review and an actual integration need.

## 8. Build and test record

Test results recorded at the release build:

- `python tests/test_lens_data.py` — 10 tests passed, including `test_assessment_case_and_page` and the brand/capability/link checks.
- `node web/assets/tests/assessment-logic.test.js` — 11 assessment checks passed.
- `python scripts/check_links.py` — all local links resolve.
- Browser review of all 19 public pages: no runtime exceptions; local Newsreader, Archivo and IBM Plex Mono fonts loaded.
- Responsive review at 390, 768, 1200 and 1440 px: no horizontal overflow on the site pages, including the Evidence Room.
- Interaction review: 5 tabs; 16 seed evidence cards; adding a direct verified item creates a 17th card, changes Origin and provenance to Supported, persists after reload and updates localStorage; reset with confirmation returns to 16 cards and Conditional; dark mode switches; no external network requests.
- Edge review: the status filter returns the two unknown items and restores 16; an incomplete submission shows a validation error and does not add an item; the JSON export contains meta, case, sources, criteria, evidence, assessment, memo and activity; print media hides the site chrome, rail and other panels and renders the decision memo; a PDF print route produced an 84 KB file; the page loads directly from `file://` with 16 cards and the five tabs.
- Screen captures: [case overview](assets/evidence-room-overview.png) and [decision memo](assets/evidence-room-decision.png).

These are builder checks, not independent certification. The product has not been security-tested or used by a real buyer, seller, lender or cooperative.

## 9. Limitations and production path

The current product is intentionally narrow and browser-only.

| Current limitation | Consequence | Required for a live pilot |
|---|---|---|
| No accounts or roles | Anyone with the page can edit a local copy; no division between reviewer, seller and data contributor. | Identity, roles, invitations and access control. |
| No server or database | Records live only in one browser and disappear if that browser profile is cleared. | Durable workspace, audit log, backups and retention. |
| No source verification | A user-entered source is not checked; a "verified" classification is only a label in this demo. | Verification procedure, reviewer sign-off, source retention and evidence policy. |
| Synthetic case and direct records | The workflow is demonstrated but no real commercial outcome is tested. | One real seller/product/decision under written terms. |
| No legal/data-protection review | Consent, cross-border transfer and personal-data implications are not settled. | Data-protection impact assessment, contracts, counsel and Kenyan law review. |
| No independent validation | The method has not been tested against expert judgment or outcomes. | Expert comparison and agreed assessment criteria. |
| No Locsafe integration | Shipment/custody events are illustrative only. | Explicit API/security agreement with Locsafe and a customer need. |
| No claims, rights or exchange | Stakeholder participation is only a design strand and a criterion. | Separate legal, economic and governance design. |
| No production security | Static demo only. | Threat model, dependency policy, secret management, penetration testing and monitoring. |

The next technical work should follow a customer commitment, not precede it. The plausible sequence is: one live case → authenticated workspace → verified data collection → decision memo used by a buyer/lender → repeat programme → optional integration and expansion.

## 10. Maintenance rules

- Treat `data/assessment` as synthetic case data. Do not add real personal or commercial data without a data agreement and a DPIA.
- Keep direct and context levels explicit. Do not let country indicators support lot-level claims.
- Do not add a composite score, price, valuation, certification or claims layer to this product without a new decision record.
- Keep the no-dependency/no-server posture for the demonstrator until authentication, storage and security are designed.
- Keep `web/assessment.html` and `web/assets/assessment-data.js` generated; edit the source data or `scripts/build_assessment.py`, then run `build_all.py`.
- Re-run Python and Node tests and browser checks after changes. The external runtime QA scripts used for the release are in `work/nxus-product-qa` in the working workspace; the repository tests are the durable gate.
- Do not deploy an illustrative page with a real customer name, claim or number. Mark synthetic records plainly.
