"""Build the nxus Evidence Room product page and its data script.

The page is static HTML. It posts no data and has no server dependency. The
case is a clearly labelled synthetic demonstration; public indicators are real
and cited. The browser script saves edits only in localStorage.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

from site_chrome import page

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "assessment" / "kenya-coffee.json"
WEB = ROOT / "web"
OUT_HTML = WEB / "assessment.html"
OUT_DATA = WEB / "assets" / "assessment-data.js"


def esc(value: object) -> str:
    return html.escape(str(value or ""), quote=True)


def case_strip(data: dict) -> str:
    case = data["case"]
    product = case["product"]
    decision = case["decision"]
    return f"""
    <div class="assessment-case-line">
      <div><span class="assessment-micro">Seller</span><p>{esc(case['seller'])}</p></div>
      <div><span class="assessment-micro">Buyer</span><p>{esc(case['buyer'])}</p></div>
      <div><span class="assessment-micro">Product</span><p>{esc(product['name'])} · lot {esc(product['lot'])}</p></div>
      <div><span class="assessment-micro">Decision</span><p>{esc(decision['type'])}</p></div>
    </div>"""


def method_panel() -> str:
    return """
<div class="assessment-method">
  <p class="field-kicker">How to read this room</p>
  <h2 class="assessment-h2">Evidence is classified before it is used.</h2>
  <p>The room separates what is sourced from what is claimed, what is illustrative and what is not known. It also separates country-level context from direct records about the lot or production unit.</p>

  <div class="assessment-method-grid">
    <div>
      <h3>Evidence labels</h3>
      <p><span class="badge badge--verified">Verified source</span> A documented source or statistic reviewed and cited with scope, period and limitations.</p>
      <p><span class="badge badge--reported">Reported claim</span> Supplied by a seller, cooperative or buyer but not independently verified.</p>
      <p><span class="badge badge--illustrative">Illustrative</span> Synthetic demonstration material. It does not count toward a supported criterion.</p>
      <p><span class="badge badge--unknown">Not known</span> No reviewed source or measurement is present. A gap is not zero and not a pass.</p>
    </div>
    <div>
      <h3>Direct and context</h3>
      <p><strong>Direct</strong> evidence describes the lot, production unit, cooperative or engagement. <strong>Context</strong> describes a country, region or sector and cannot support a claim about this lot on its own.</p>
      <h3>The criterion rule</h3>
      <p>A criterion is <strong>supported</strong> when it has at least one direct verified item. It is <strong>conditional</strong> when it has a direct reported claim but no direct verification. It is <strong>not yet supported</strong> when it has only illustrative or unknown direct items.</p>
      <p>There is no composite score. The output is a structured position, a decision memo and a list of conditions.</p>
    </div>
  </div>

  <div class="assessment-method-notes">
    <h3>What this demonstration is</h3>
    <p>This is a working demonstration of the evidence workflow, not a live assessment of a real cooperative, lot or buyer. The cooperative, buyer, product record and direct records are synthetic. The four World Bank indicators and the SAFIC sector estimate are real and linked in the ledger.</p>
    <p>The room records claims and source status; it does not certify, verify, price or value a product. A live pilot would require signed data terms, appropriate verification and Kenyan counsel review.</p>
    <p>The browser stores edits only in local storage. Clearing the browser data or pressing <em>Reset demonstration</em> restores the synthetic case.</p>
  </div>

  <p class="assessment-method-links"><a href="methodology.html">Read the nxus methodology</a> · <a href="for-business.html">See the business proposition</a></p>
</div>"""


def build_page(data: dict) -> str:
    case = data["case"]
    meta = data["meta"]
    body = f"""
<section class="assessment-hero">
  <div class="wrap">
    <p class="eyebrow">nxus evidence room · illustrative demonstration</p>
    <h1>Know what the record supports.</h1>
    <p class="lede">A working evidence and assessment space for one Kenyan coffee lot. Review what is sourced, what is still a claim and what the buyer's decision still requires.</p>
    <p class="assessment-notice">{esc(meta['notice'])}</p>
    {case_strip(data)}
    <div class="assessment-hero-actions">
      <button class="btn" type="button" data-open-tab="evidence">Review the ledger</button>
      <button class="btn btn--ghost" type="button" data-open-tab="decision">Read the decision memo</button>
    </div>
  </div>
</section>

<div class="wrap assessment-shell">
  <div class="assessment-layout">
    <aside class="assessment-rail" id="assessment-rail" aria-label="Case record">
      <p class="assessment-loading">Loading the case record…</p>
    </aside>

    <div class="assessment-main">
      <div class="assessment-toolbar">
        <div class="assessment-tabs" role="tablist" aria-label="Evidence room sections">
          <button class="assessment-tab" type="button" role="tab" id="tab-overview" aria-controls="panel-overview" aria-selected="true" tabindex="0" data-tab="overview">Overview</button>
          <button class="assessment-tab" type="button" role="tab" id="tab-evidence" aria-controls="panel-evidence" aria-selected="false" tabindex="-1" data-tab="evidence">Evidence ledger</button>
          <button class="assessment-tab" type="button" role="tab" id="tab-assessment" aria-controls="panel-assessment" aria-selected="false" tabindex="-1" data-tab="assessment">Assessment</button>
          <button class="assessment-tab" type="button" role="tab" id="tab-decision" aria-controls="panel-decision" aria-selected="false" tabindex="-1" data-tab="decision">Decision memo</button>
          <button class="assessment-tab" type="button" role="tab" id="tab-method" aria-controls="panel-method" aria-selected="false" tabindex="-1" data-tab="method">Method</button>
        </div>
        <p class="assessment-save-state" id="assessment-save-state" role="status" aria-live="polite"></p>
      </div>

      <section class="assessment-panel" id="panel-overview" role="tabpanel" aria-labelledby="tab-overview" tabindex="0"></section>
      <section class="assessment-panel" id="panel-evidence" role="tabpanel" aria-labelledby="tab-evidence" tabindex="0" hidden></section>
      <section class="assessment-panel" id="panel-assessment" role="tabpanel" aria-labelledby="tab-assessment" tabindex="0" hidden></section>
      <section class="assessment-panel" id="panel-decision" role="tabpanel" aria-labelledby="tab-decision" tabindex="0" hidden></section>
      <section class="assessment-panel" id="panel-method" role="tabpanel" aria-labelledby="tab-method" tabindex="0" hidden>
        {method_panel()}
      </section>
    </div>
  </div>

  <noscript>
    <p class="assessment-noscript">This evidence room needs JavaScript to show the case and its working controls. The case and method are also described in the product documentation.</p>
  </noscript>

  <section class="assessment-cta" aria-labelledby="assessment-cta-title">
    <p class="field-kicker">A focused pilot</p>
    <h2 id="assessment-cta-title">A record your buyer can use.</h2>
    <p>One coffee product line, one live decision, one sourced evidence record. Start with a scoped 90-day pilot.</p>
    <p class="assessment-pilot-note">Pilot model: the exporting seller commissions the assessment; the buyer or lender defines the decision; producer-level cooperatives and individual producers are not charged for access to their own records.</p>
    <div class="field-actions">
      <a class="btn" href="contact.html">Discuss a pilot</a>
      <a class="btn btn--ghost" href="for-business.html">See the business proposition</a>
    </div>
  </section>
</div>
"""
    return page(
        "Evidence room — nxus",
        "A working evidence and assessment space for one Kenyan coffee lot, showing source, status, gaps and the decision the record can support.",
        "business",
        body,
        extra_css='<link rel="stylesheet" href="assets/assessment.css">',
        extra_scripts='<script src="assets/assessment-data.js" defer></script><script src="assets/assessment-logic.js" defer></script><script src="assets/assessment.js" defer></script>',
        body_class="assessment-page",
    )


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    WEB.mkdir(exist_ok=True)
    OUT_DATA.parent.mkdir(parents=True, exist_ok=True)
    OUT_DATA.write_text(
        "// Generated by scripts/build_assessment.py from data/assessment/kenya-coffee.json. Do not edit by hand.\n"
        "window.nxus_ASSESSMENT = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    OUT_HTML.write_text(build_page(data), encoding="utf-8")
    print(f"wrote {OUT_HTML.relative_to(ROOT)} and {OUT_DATA.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
