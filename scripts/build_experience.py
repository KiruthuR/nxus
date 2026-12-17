"""Write the public-interactive coffee record page.

The page uses the local, dependency-free coffee.js extracted from the Phase 1
prototype. The JS is shared with the prototype; the page uses Field chrome.
"""
from __future__ import annotations

from pathlib import Path

from site_chrome import page

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"


def body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">Explore · Interactive coffee record</p>
    <h1>Highland Roast</h1>
    <p class="lede">Buna Ridge Coffee (illustrative) · Yirgacheffe, Ethiopia · roasted coffee. A fictional brand and product placed in a real producing region.</p>
    <div class="field-meta"><span>Illustrative product profile</span><span>Verified national indicators</span><span>Working demonstrator</span></div>
    <p class="small" style="margin-top:1rem"><a href="experience.html">Open the economic system explorer</a></p>
  </div>
</header>

<div class="coffee">
  <div class="wrap">
    <p class="coffee-intro">This record demonstrates how one product can be investigated through the four bearings. The evidence shown is national context, not a farm measurement. The production system, participant roles and teaching model are illustrative.</p>
    <nav class="coffee-tabs" role="tablist" aria-label="The four bearings">
      <button type="button" role="tab" id="tab-source" aria-controls="panel-source" aria-selected="true" tabindex="0">
        <span class="num">01 · South</span><span class="name">Source</span><span class="q">Where it originates</span>
      </button>
      <button type="button" role="tab" id="tab-weigh" aria-controls="panel-weigh" aria-selected="false" tabindex="-1">
        <span class="num">02 · West</span><span class="name">Weigh</span><span class="q">What the evidence supports</span>
      </button>
      <button type="button" role="tab" id="tab-navigate" aria-controls="panel-navigate" aria-selected="false" tabindex="-1">
        <span class="num">03 · North</span><span class="name">Navigate</span><span class="q">What it may mean economically</span>
      </button>
      <button type="button" role="tab" id="tab-exchange" aria-controls="panel-exchange" aria-selected="false" tabindex="-1">
        <span class="num">04 · East</span><span class="name">Exchange</span><span class="q">How value circulates</span>
      </button>
    </nav>
    <p class="coffee-hint">Move between the bearings. The product remains in view. This page requires JavaScript for the interactive elements; the underlying record is available in the product library.</p>
    <noscript><div class="no-js">The interactive elements require JavaScript. The full evidence record is available on the <a href="explore.html">product library</a> page.</div></noscript>

    <section id="panel-source" class="coffee-panel" role="tabpanel" aria-labelledby="tab-source" tabindex="0">
      <div class="panel-head">
        <p class="field-kicker">01 · South · Source</p>
        <h2>Start with what a coffee lot depends on.</h2>
        <p>Select a stage or a condition. The map is an illustrative view of dependencies, not a life-cycle assessment. The evidence at right is national context and never a measurement of this product.</p>
      </div>
      <div class="coffee-source-grid">
        <div>
          <div class="coffee-block">
            <h3>Production system map</h3>
            <p>Click a column heading to inspect a stage; click a row heading to inspect a condition; click a cell to inspect both. Symbols describe dependency, not performance.</p>
            <div class="coffee-matrix-wrap">
              <table class="coffee-matrix" id="dependency-matrix">
                <caption>Illustrative coffee dependency map — invented for the demonstrator; not a life-cycle assessment</caption>
                <thead id="matrix-head"></thead>
                <tbody id="matrix-body"></tbody>
              </table>
            </div>
            <div class="coffee-legend" aria-label="Legend">
              <span><strong>●</strong> Direct use or dependency</span>
              <span><strong>◐</strong> Indirect or uncertain</span>
              <span><strong>◇</strong> Ecological context</span>
              <span><strong>—</strong> Not modelled</span>
            </div>
          </div>
          <div class="detail-grid">
            <div class="detail-box">
              <span class="label">Stage</span>
              <h2 id="stage-title">Growing</h2>
              <p id="stage-desc"></p>
              <div class="small" id="stage-note"></div>
            </div>
            <div class="detail-box">
              <span class="label">Condition</span>
              <h2 id="resource-title">Water</h2>
              <p id="resource-desc"></p>
              <div class="small" id="resource-note"></div>
            </div>
          </div>
        </div>
        <aside class="evidence-panel">
          <h3>Evidence in view</h3>
          <p>Verified national indicators held for this profile. Select one to inspect its source, scope and limits.</p>
          <ul class="ev-list" id="evidence-list"></ul>
          <div class="evidence-detail" id="evidence-detail" aria-live="polite"></div>
        </aside>
      </div>
    </section>

    <section id="panel-weigh" class="coffee-panel" role="tabpanel" aria-labelledby="tab-weigh" tabindex="0" hidden>
      <div class="panel-head">
        <p class="field-kicker">02 · West · Weigh</p>
        <h2>Interpretation begins with a question, not a score.</h2>
        <p>Choose an assessment question. The current demonstrator does not publish a score; it shows what the evidence can support, what it cannot, and what a defensible assessment would require.</p>
      </div>
      <div class="weigh-grid">
        <div>
          <div class="question-list" id="question-list" role="group" aria-label="Assessment questions"></div>
          <div class="assessment-box" id="assessment-box" aria-live="polite"></div>
          <div class="status-block" aria-label="Evidence status legend">
            <span><span class="tag green">Verified</span> a source with recorded scope, period and method</span>
            <span><span class="tag">Reported</span> a stated claim, not independently checked here</span>
            <span><span class="tag">Illustrative</span> invented for the demonstrator</span>
            <span><span class="tag rust">Not known</span> a gap, not a verdict</span>
          </div>
        </div>
        <aside class="assessment-side">
          <h3>No score is published.</h3>
          <p>The current demonstrator covers evidence and comparison. Assessment scoring is in development. This panel is a design for the question, not a product score.</p>
          <p>A number would imply a common unit and a settled weighting. Neither exists for this profile. Weigh is assessment; it is not the same thing as monetary valuation.</p>
          <p class="small">The national indicators on this page describe Ethiopia. They do not describe this farm, this cooperative or this lot.</p>
        </aside>
      </div>
    </section>

    <section id="panel-navigate" class="coffee-panel" role="tabpanel" aria-labelledby="tab-navigate" tabindex="0" hidden>
      <div class="panel-head">
        <p class="field-kicker">03 · North · Navigate</p>
        <h2>Economic significance, with the assumptions visible.</h2>
        <p>No coffee product has been valued. The interaction below is an invented teaching model that demonstrates how changing one assumption changes an output. It is not the nxus value model, not a coffee model and not a price.</p>
      </div>
      <div class="model-grid">
        <div class="model-control">
          <p class="warn">Teaching model · all numbers invented · not evidence · not a valuation · not the nxus value model</p>
          <label for="water-slider">Illustrative water available</label>
          <input id="water-slider" type="range" min="300" max="900" step="10" value="700">
          <div class="range-meta"><span>300 units</span><span id="water-value">700 units</span><span>900 units</span></div>
          <p class="small" style="font-size:.8rem;margin:.9rem 0 0">Land is fixed at 100 units. Two deliberately invented production plans are available: Plan A is worth more but uses more water; Plan B uses less water and is worth less. The model chooses a mix of the two.</p>
          <div class="model-output" aria-live="polite">
            <div class="stat"><span>Model value</span><strong id="model-value">—</strong><em>illustrative units</em></div>
            <div class="stat"><span>Water shadow price</span><strong id="shadow-value">—</strong><em>illustrative units per water unit</em></div>
            <div class="stat"><span>Land used</span><strong id="land-value">—</strong><em>of 100 units</em></div>
            <div class="stat"><span>Water used</span><strong id="water-used">—</strong><em>of availability</em></div>
          </div>
          <div class="mix" aria-label="Optimiser plan mix">
            <h4>Illustrative optimiser mix</h4>
            <div class="mix-row"><span>Plan A</span><div class="mix-bar"><i id="bar-a"></i></div><span id="mix-a">—</span></div>
            <div class="mix-row"><span>Plan B</span><div class="mix-bar alt"><i id="bar-b"></i></div><span id="mix-b">—</span></div>
          </div>
        </div>
        <aside class="model-provided">
          <h3>Why this is a teaching model</h3>
          <p>The repository's value model is a synthetic cotton scenario with its own engine, fixtures and tests. It uses a linear program to derive resource-constrained shadow prices. It is not a coffee model, and it has not been changed here.</p>
          <p>The interaction demonstrates a small part of the intended Navigate experience: move an assumption, observe the effect, and keep the source and limits in view. A product-level coffee valuation would require a validated model, evidence and assumptions that do not yet exist.</p>
          <div class="model-note">
            <p>Resource limits can make the economic value of one more unit visible. They can also make a coffee lot look more precise than the evidence allows. The design should show the first without pretending the second.</p>
            <p><a href="valuation.html">Read the valuation research</a> · <a href="methodology.html">How the evidence is treated</a></p>
          </div>
        </aside>
      </div>
    </section>

    <section id="panel-exchange" class="coffee-panel" role="tabpanel" aria-labelledby="tab-exchange" tabindex="0" hidden>
      <div class="panel-head">
        <p class="field-kicker">04 · East · Exchange</p>
        <h2>Value moves through relationships.</h2>
        <p>Select an illustrative participant. The record does not yet hold product-level data about any participant; the roles and relationships are a design map, not a claim about an actual supply chain.</p>
      </div>
      <div class="exchange-grid">
        <div>
          <div class="participants" id="participant-list" role="group" aria-label="Illustrative participants"></div>
          <div class="participant-detail" id="participant-detail" aria-live="polite"></div>
        </div>
        <aside class="exchange-side">
          <h3>Who might participate in the value?</h3>
          <p>A wider research question sits behind this product view: if qualifying stakeholders help create an economic ecosystem, could they hold a defined right to participate in value generated by it?</p>
          <p>That question is a research and development workstream, not a product feature. No entitlement, token, financial instrument, currency or guaranteed return is offered. Any right would be owed by nxus itself, not a claim on a producer's or supplier's assets.</p>
          <p><a class="link" href="stakeholder-rights.html">Explore the stakeholder-rights proposition</a></p>
          <p class="small" style="font-size:.75rem;margin-top:.9rem"></p>
        </aside>
      </div>
    </section>
  </div>
</div>
"""


def main() -> int:
    output = page(
        "Interactive coffee record — nxus",
        "Investigate one illustrative coffee product through Source, Weigh, Navigate and Exchange. Evidence, system relationships, an illustrative teaching model and a participant view.",
        "experience",
        body(),
        extra_css='<link rel="stylesheet" href="assets/coffee.css">',
        extra_scripts='<script src="assets/coffee.js" defer></script>',
    )
    (WEB / "coffee-record.html").write_text(output, encoding="utf-8")
    print("wrote web/coffee-record.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
