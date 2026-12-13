# Static-site release checklist

**Status: configuration reviewed; no production deployment performed.**

## Existing Vercel configuration

`vercel.json` is a static-site configuration:

- `outputDirectory` is `web/`.
- `buildCommand` is `null`; the site requires no build step.
- `cleanUrls` is enabled.
- All responses set `X-Content-Type-Options: nosniff` and `Referrer-Policy: strict-origin-when-cross-origin`.
- There are no rewrites, functions, API routes or environment-dependent build settings.

Because Vercel publishes only `web/`, every asset needed by the browser is inside that directory. The public simulator's downloadable input has a checked-in static copy at `web/app/scenario-data.json`; the canonical project input remains `data/public-scenario.json`.

## Routes and assets checked in this change

| Route or resource | Source under `web/` | Purpose |
|---|---|---|
| `/` | `index.html` | Project overview |
| `/method` | `method.html` | Data, formulas and limitations |
| `/application` | `application.html` | Commercial and public-interest paths |
| `/about` | `about.html` | Builder and project status |
| `/app/` | `app/index.html` | Interactive public simulator |
| `/app/scenario-data.json` | `app/scenario-data.json` | Downloadable synthetic fixture |
| `/assets/tokens.css`, `/assets/site.css`, `/assets/site.js` | `assets/` | Shared site styles and behavior |
| `/app/app.css`, `/app/lp.js`, `/app/public-scenario.js`, `/app/simulator.js` | `app/` | Simulator styles and local calculation code |

Internal navigation and stylesheet/script references use local relative paths. The project site uses no external font, analytics, tracker or third-party script. The run-record download is generated in the browser and does not send inputs to a server.

## Before any production release

- [ ] The project owner approves the specific production release; this checklist is not deployment approval.
- [ ] Confirm the correct Vercel project, repository branch, account and production domain.
- [ ] Review the final preview for `/`, `/method`, `/application`, `/about` and `/app/` at desktop and mobile widths.
- [ ] Open every local link, image, stylesheet, script and downloadable JSON file from the preview.
- [ ] Test simulator controls, reset, allocation comparison and run download in a real browser.
- [ ] Re-run `node web/app/tests/public-simulator.test.js` and the repository's relevant tests.
- [ ] Check keyboard navigation, visible focus, screen-reader labels/live updates, reduced motion and text alternatives to color.
- [ ] Confirm that no unpublished/private repository files are required by the static site.
- [ ] Confirm status labels and numerical values remain consistent across README, pages, simulator and pitch deck.
- [ ] Record the approved release target and review date.

Do not deploy, publish, commit or push as part of this task. A future production release requires separate approval.

