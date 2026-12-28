# Deployment record

**Product:** nxus Evidence Room 0.1.0  
**Record date:** 29 December 2026  
**Status:** Published and verified on the production domain.

## 1. Repository and branch

- Repository: https://github.com/KiruthuR/nxus
- Canonical branch: `main`
- Baseline before this work: `a30b7ae` (Record client-facing website publication)
- Implementation branch: `product/evidence-room`, retained for history
- Implementation commit: `1924400d46e2efbb490a0f9cd5d31dd12698be07`
- Pull request: https://github.com/KiruthuR/nxus/pull/3
- Merge commit on `main`: `a24ee4ee8788e325301acbb438086bdcc429fbbe` (merged 28 December 2026, 19:39 UTC; 29 December in Nairobi)
- Locsafe repository: separate; no merge, no code copied

## 2. Hosting

- Host: Vercel, from the GitHub repository.
- Production origin: https://nxus-pi.vercel.app
- Product route: https://nxus-pi.vercel.app/assessment
- The generated file is `web/assessment.html`; Vercel's `cleanUrls` serves the public route as `/assessment` and returns a 308 from `/assessment.html` to `/assessment`. Internal site links use the relative `.html` file path so the site still works from `file://`.
- Configuration: `vercel.json` has `outputDirectory: "web"` and `cleanUrls: true`; the repository commits generated output, so Vercel needs no build command.
- All assets are same-origin and local. No CDN, remote font, analytics script or third-party runtime call is used.

## 3. Local verification before publication

- `python scripts/build_all.py` — completed successfully; it regenerated the site and the Evidence Room.
- `python tests/test_lens_data.py` — 10 tests passed.
- `node web/assets/tests/assessment-logic.test.js` — 11 checks passed.
- `python tests/test_models.py` — 13 tests passed.
- `python engine/tests/test_lp.py` — 5 tests passed.
- `python engine/tests/test_engine.py` — 7 tests passed.
- `node web/assets/tests/compare-logic.test.js` — 13 checks passed.
- `node web/app/tests/lp.test.js` — 11 checks passed.
- `node web/app/tests/public-simulator.test.js` — passed.
- `python scripts/check_links.py` — all local links resolved.
- Browser runtime review of 19 site pages: no runtime exceptions; local Newsreader, Archivo and IBM Plex Mono fonts loaded.
- Responsive review at 390, 768, 1200 and 1440 px: no horizontal overflow.
- Evidence Room interaction review: tab switching, adding a direct verified evidence item, persistence keyed by `nxus-evidence-room-v1`, reload persistence, confirmation-gated reset, light/dark theme switch, filters, validation, JSON export, print media, print-to-PDF and direct `file://` loading all worked.
- No external network requests were made by the product.
- Accessibility is limited to basic semantics (tab roles, labels, `aria-live`, skip link and form labels). No formal accessibility or security audit was performed.

Detailed results and limitations are in [product-and-technical-specification.md](product-and-technical-specification.md).

## 4. Preview

Vercel built the branch preview:

- Preview URL: https://nxus-git-product-evidence-room-symposium-4603s-projects.vercel.app
- Vercel check: success; comment "Ready".
- Preview access: the URL redirects to a Vercel login page when requested anonymously. The branch preview was therefore built but could not be independently opened from this environment. Local build and browser checks were completed before merge.

## 5. Production verification

After the merge, the following were verified:

- Vercel production deployment completed.
- `https://nxus-pi.vercel.app/assessment` returned HTTP 200.
- The live browser title was "Evidence room — nxus"; the page had the five tabs, 16 seed evidence items, the Conditional next-step decision and no runtime errors.
- The four local fonts loaded; no external runtime requests were observed.
- The page had no horizontal overflow at 1440 px or 390 px; the rail switches to a static layout on mobile.
- The production home page links to the product and shows "Open the evidence room"; the footer includes "Evidence room".
- `https://nxus-pi.vercel.app/assessment.html` returns a 308 to `/assessment`.

## 6. Rollback

If the product or its site links cause a regression, revert the relevant merge commit on `main` and let Vercel redeploy the previous commit. Do not force-push. The Locsafe repository is untouched and is not part of this release.

## 7. Scope of the release

This release publishes a working browser-side product demonstration and its reconstruction record. It does not publish a claim of customer validation, revenue, partnership or production security. The demo's data, limitations and co-founder decisions are documented in the [reconstruction README](README.md).
