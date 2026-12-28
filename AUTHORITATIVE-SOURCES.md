# Authoritative sources — nxus

**Purpose.** This file is the single index of authoritative sources for the nxus project. It records which version, document and branch governs a decision. Where sources conflict, the conflict is recorded rather than silently resolved.

**Last verified:** 29 December 2026 (Evidence Room 0.1.0 published)  
**Canonical repository:** https://github.com/KiruthuR/nxus  
**Canonical branch:** `main`  
**Canonical commit at last verification:** `a24ee4ee8788e325301acbb438086bdcc429fbbe`  
**Preview branches:** `preview/field-compass` and `preview/client-first` (both merged into `main`; retained for history); `product/evidence-room` (merged through PR #3; retained for history)

**Canonical movement:** PR #1 merged `experience/economic-system-explorer` into `main` at 16 December 2026, 23:43 UTC (commit `04e0360`) while the Field preview was being built. The Field preview was cut from `6762132`, merged with `04e0360`, and then approved and published to `main` at `1be2ff2` on 17 December 2026. The merged system explorer and research framework are preserved and restyled in the Field design (AUTH-08 and AUTH-09). The client-facing revision at `e86cb1b` applies the founder's public-content standard (AUTH-11) and is published to `main`. This register update is committed after that content commit.

On 29 December 2026, the Evidence Room 0.1.0 implementation (`1924400`) was merged through PR #3 at `a24ee4e` and verified live at https://nxus-pi.vercel.app/assessment. The branch preview built successfully but is login-protected; local build and browser checks were completed before merge. The co-founder handoff, strategy, technical and deployment records are in `docs/reconstruction/`.

## 1. Authority order

1. **The founder's current instruction** — for the current assignment, and any later correction. Recent instructions are recorded in `docs/decisions.md` where they change how the project is built.
2. **Master Website Reimagination Brief** — founder instructions of 17 December 2026. It governs the reimagination, its scope, its approved constraints and the design intent. It was supplied in the project session; it is not reproduced in this public repository.
3. **Ancillary Concept Note I — stakeholder rights** — the founder-supplied `nxus ancillary.docx`, 17 December 2026. It governs the stakeholder-right proposition and its mandatory research and design workstream. It is held in the project materials outside this public repository; request it from the founder if the original is needed. The website's public explanation must remain consistent with it, while using the concise public framing in `web/stakeholder-rights.html`.
4. **Ancillary Note II — Experience, Design and Technical Integrity** — the second part of the same founder-supplied note. It governs experience/design quality, interactive demonstration, authority of sources, file:// constraints and protected assets.
5. **Latest public treatise** — `nxus: Reconsidering Value — From economic information to participation in exchange` (Draft 1, public treatise, 2,876 words). The working copy is at `docs/sources/nxus-reconsidering-value.docx`; the public reading page is generated from it.
6. **Canonical repository (`main`)** — the authoritative source for existing technical functionality, data, models, scripts, tests and documentation.
7. **Live website** — the current public experience. It is a consequence of `main`, not an independent source of truth.
8. **GitHub branches** — only `main` is canonical. Preview and experiment branches are candidates, not sources of truth.
9. **Historical materials** — earlier briefs, the pre-Product-Lens archive and old notes are reference only.

## 2. What is canonical, and what is not

- The local folder `C:\Users\HomePC\Documents\deepseek-harness\default-workspace\nxus` is **not canonical**. It is an older, pre-Product-Lens snapshot without git history. Preserve it as historical reference.
- The public website is built from `main`. A preview branch is never authoritative until it is merged.
- `experience/economic-system-explorer` was merged into `main` through PR #1 on 16 December 2026 (merge commit `04e0360`). It is now part of canonical `main` and adds a system explorer at `/experience.html`, a research framework at `/research.html`, and `web/assets/experience.css` and `web/assets/experience.js`. The upstream version uses a separate visual system, imports Google Fonts and uses the brand name with an initial capital in places. The preview preserves its content and interaction logic but corrects those conflicts: the explorer is restyled into the Field/Instrument system, its typography is local, and the brand is lowercase. The research framework content is incorporated into the Field research page.
- `experience/interactive-treatise` (PR #2) was closed as superseded on 17 December 2026. The branch remains for history and is not authoritative.
- The `preview/field-compass` branch was merged into `main` on 17 December 2026 after founder approval. Its contents are canonical in `main`, and the branch remains for history. It includes the 25 pending review and East Africa changes and PR #1 from `04e0360`; the merged explorer is at `/experience.html`, the Field coffee record at `/coffee-record.html`, and the research framework at `/research.html`.

## 3. Founder-approved source decisions

| Ref | Decision | Date |
|---|---|---|
| AUTH-01 | The GitHub repository of the same name is the canonical source. | 17 Dec 2026 |
| AUTH-02 | Add this authoritative-sources index to the repository. | 17 Dec 2026 |
| AUTH-03 | Include the 25 pending review and East Africa changes in the preview branch. | 17 Dec 2026 |
| AUTH-04 | Use The Field as the base identity; the Compass serves as logo and a restrained wallpaper/navigation device; The Instrument is the dark mode. | 17 Dec 2026 |
| AUTH-05 | No paid image programme; use free resources and local/open assets. | 17 Dec 2026 |
| AUTH-06 | Formal public language; lead with the public-benefit proposition and the business model rather than legal caveats. | 17 Dec 2026 |
| AUTH-07 | Publication requires the explicit word "publish"; the founder asked for a preview before publication. | 17 Dec 2026 |
| AUTH-08 | Preserve and restyle the system explorer that was merged through PR #1; keep the Field coffee record at its own route. | 17 Dec 2026 |
| AUTH-09 | Publish the approved Field preview to `main`. | 17 Dec 2026 |
| AUTH-10 | Close PR #2 (`experience/interactive-treatise`) as superseded; keep the branch for history. | 17 Dec 2026 |
| AUTH-11 | Adopt the client-facing website content standard: research secondary, no prominent negative-capability statements, proportionate contextual disclosure. | 17 Dec 2026 |
| AUTH-12 | Make the Evidence Room the first working product expression: one illustrative Kenyan coffee buyer decision, with the exporting seller as initial payer hypothesis and no charge to producer-level cooperatives for their own data. Locsafe remains separate; only product-record and event concepts are adapted. | 29 Dec 2026 |
| AUTH-13 | Publish Evidence Room 0.1.0 to `main` through PR #3 and verify the production product at `/assessment`. The public explanation must keep the illustrative status, the unvalidated commercial position and the permissions/data limits explicit. | 29 Dec 2026 |

## 4. Documents and locations

| Document | Location | Authority |
|---|---|---|
| Master brief | Founder session materials | Controls the current assignment |
| Stakeholder-rights concept note | Founder-supplied `nxus ancillary.docx` | Controls the stakeholder-right proposition |
| Experience/design/technical note | Same file, Part II and Ancillary Note II | Controls experience/design/technical integrity |
| Public treatise | `docs/sources/nxus-reconsidering-value.docx`; web reading page | Public intellectual foundation |
| Data and evidence | `data/lens/*.json`, `data/*.json` | Canonical evidence data; do not change values for design |
| Evidence Room case | `data/assessment/kenya-coffee.json` | Synthetic coffee case for the working product; replace only with real data under agreed terms |
| Model | `engine/`, `models/` | Canonical technical model |
| Tests | `tests/`, `engine/tests/`, `web/app/tests/`, `web/assets/tests/` | Acceptance checks; preserve the 5/7/13/11 targets and 834857.14, plus the 11 Evidence Room checks |
| Evidence Room reconstruction | `docs/reconstruction/` | Product scope, co-founder handoff, validation, technical and deployment record |
| Feature and routing decisions | `docs/decisions.md` | Record of decisions; historical records do not override current instructions |
| Evidence rules | `docs/evidence-model.md`, `docs/data-governance.md`, `docs/limitations.md` | Data and evidence constraints |
| East Africa context | `docs/east-africa-context.md` | Regional legal and institutional evidence |
| Design system | `web/assets/field.css`, `web/assets/tokens.css`, `web/assets/lens.css` | Presentation code; cannot override data truth |
| Client-facing content standard | `docs/website-content-standard.md` | Controls the public site's content, disclosure and navigation; internal limitations remain in the project record |
| Public site | `web/*.html` | Public experience generated from `main` |

## 5. Conflict rules

1. A conflict between two authoritative sources is recorded in this file or `docs/decisions.md`; it is not resolved silently.
2. The current founder instruction governs the current task; an older file does not override it.
3. Evidence data and numerical values are not changed to fit a design. Unbuilt capabilities are not described as operational.
4. Branding is always lowercase `nxus`.
5. External dependencies, CDNs, remote fonts, trackers and network-based runtime dependencies are not added.
6. The official live URL remains the Vercel deployment from `main`; preview deployments are for review only.
7. Publication requires the explicit word "publish" from the founder after preview.

## 6. Maintenance

- Update the canonical commit in this file when `main` changes in a way that matters to the current work.
- Re-check `main` before merging a preview. If it has advanced, fetch and compare the new commits; record overlapping routes and merged contributions before rebasing.
- Record new founder instructions in `docs/decisions.md` and, where relevant, in this index.
- Do not put secrets, credentials or personal sensitive data in this repository.
- If a source is not present, request it rather than reconstructing it from memory or speculation.

## 7. Conflicts currently recorded

- **Stakeholder-right scope.** The earlier working-copy governance page is producer-first, non-transferable and excludes consumers. The later mandatory concept note includes producers, supply-chain participants, commercial customers, consumers and research/institutional participants, and leaves fungibility/transferability open. This preview uses the later note for the proposition and public explanation. The old page is retained only for history and redirects to the stakeholder-rights page.
- **Compass vocabulary.** Earlier pages use Data, Assessment, Valuation and Exchange. The current public framing uses Source, Weigh, Navigate and Exchange, with the older names retained only where referring to the treatise or the historical product architecture.
- **Merged explorer, resolved and published in `main`.** PR #1 merged `experience/economic-system-explorer` into `main` at 16 December 2026, 23:43 UTC (commit `04e0360`) while the Field preview was being built. The Field preview was merged with current `main`, approved and published at `1be2ff2`. Following the founder's direction, the system explorer and its research framework are preserved: `/experience.html` is restyled into Field/Instrument, `/research.html` incorporates the research framework content, and the Field coffee record moves to `/coffee-record.html`. The published version removes the upstream Google Fonts import, corrects brand casing and uses the Compass vocabulary. The upstream branch's own files remain available in history. The other branch, `experience/interactive-treatise`, was closed as superseded (PR #2) on 17 December 2026 and remains unmerged.
- **Old local root.** The folder `default-workspace/nxus` is not the repository; it is an archive.
- **Scenario checksum.** The canonical root and working line have identical parsed scenario values but different byte hashes. Fixture integrity is unchanged. See `docs/data-governance.md` and the protected-assets inventory from the Phase 1 audit.

## 8. Access request

If a needed source is not in this repository — in particular the master brief or the original ancillary note — ask the founder for it. Do not infer its text from this index or from memory.
