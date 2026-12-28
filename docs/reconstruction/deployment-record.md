# Deployment record

**Product:** nxus Evidence Room 0.1.0  
**Record date:** 29 December 2026  
**Status:** Implementation verified locally; publication record below is being completed after the branch preview and production deployment.

## 1. Repository and branch

- Repository: https://github.com/KiruthuR/nxus
- Canonical branch: `main`
- Baseline before this work: `a30b7ae` (Record client-facing website publication)
- Implementation branch: `product/evidence-room`
- Preview branch: not yet pushed at the time of this draft
- Locsafe repository: separate; no merge, no code copied

## 2. Hosting

- Host: Vercel, from the GitHub repository.
- Production origin: https://nxus-pi.vercel.app
- Product route: https://nxus-pi.vercel.app/assessment.html
- Configuration: `vercel.json` has `outputDirectory: "web"` and `cleanUrls: true`; the repository commits generated output, so Vercel needs no build command.
- All assets are same-origin and local. No CDN, remote font, analytics script or third-party runtime call is used.

## 3. Local verification before publication

- `python scripts/build_all.py` — completed successfully; it regenerated the site and the Evidence Room.
- `python tests/test_lens_data.py` — 10 tests passed.
- `node web/assets/tests/assessment-logic.test.js` — 11 checks passed.
- `python scripts/check_links.py` — all local links resolved at the time of the check.
- Browser runtime review of 19 site pages: no runtime exceptions; local Newsreader, Archivo and IBM Plex Mono fonts loaded.
- Responsive review at 390, 768, 1200 and 1440 px: no horizontal overflow.
- Evidence Room interaction review: tab switching, adding a direct verified evidence item, persistence keyed by `nxus-evidence-room-v1`, reload persistence, confirmation-gated reset, light/dark theme switch and no external requests.
- Accessibility is limited to basic semantics (tab roles, labels, `aria-live`, skip link). No formal accessibility or security audit was performed.

Detailed results and limitations are in [product-and-technical-specification.md](product-and-technical-specification.md).

## 4. Publication record

To be completed after the preview and production checks:

- Implementation commit:
- GitHub compare/PR:
- Preview deployment:
- Preview verification:
- Production merge commit:
- Production deployment:
- Live product verification:
- Live status of surrounding routes:

## 5. Rollback

If the product or its site links cause a regression, revert the relevant merge commit on `main` and let Vercel redeploy the previous commit. Do not force-push. The Locsafe repository is untouched and is not part of this release.

## 6. Scope of the release

This release publishes a working browser-side product demonstration and its reconstruction record. It does not publish a claim of customer validation, revenue, partnership or production security. The demo's data, limitations and co-founder decisions are documented in the [reconstruction README](README.md).
