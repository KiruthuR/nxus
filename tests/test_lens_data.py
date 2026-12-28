"""nxus data and page integrity tests.

Run from the repository root (nxus/):
    python tests/test_lens_data.py

Plain python, no frameworks. Checks:
- the data files parse and agree with each other
- every product has all four resource dimensions represented
- evidence rules: unknown values are null with no source; reported claims are labelled
- the generated pages exist and include their values
- sources and access dates are present
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lens"
WEB = ROOT / "web"

STATUSES = {"verified", "reported", "illustrative", "unknown"}
DIMENSIONS = {"water", "soil", "land_ecosystems", "resilience"}
PRODUCTS = {"coffee", "cotton", "cocoa"}


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def test_files_parse_and_ids_unique() -> None:
    for name in [
        "products.json",
        "regions.json",
        "dimensions.json",
        "observations.json",
        "relationships.json",
        "sources.json",
    ]:
        items = load(name)
        assert isinstance(items, list) and items, name
        ids = [i["id"] for i in items]
        assert len(ids) == len(set(ids)), f"duplicate ids in {name}"


def test_three_products_slugs_and_dimensions() -> None:
    products = load("products.json")
    assert {p["slug"] for p in products} == PRODUCTS
    for p in products:
        assert p["data_status"] == "illustrative"
        assert "fictional" in p["data_note"].lower() or "illustrative" in p["data_note"].lower()
        assert p["origin_region_id"]

    dims = load("dimensions.json")
    assert {d["id"] for d in dims} == DIMENSIONS

    obs = load("observations.json")
    rels = load("relationships.json")
    obs_by_id = {o["id"]: o for o in obs}
    for p in products:
        linked = [obs_by_id[r["observation_id"]] for r in rels if r["product_id"] == p["id"]]
        covered = {o["dimension_id"] for o in linked}
        assert covered == DIMENSIONS, f"{p['slug']} missing dimensions: {DIMENSIONS - covered}"


def test_references_resolve() -> None:
    regions = {r["id"] for r in load("regions.json")}
    sources = {s["id"] for s in load("sources.json")}
    dimensions = {d["id"] for d in load("dimensions.json")}
    products = {p["id"] for p in load("products.json")}
    obs = {o["id"]: o for o in load("observations.json")}

    for p in load("products.json"):
        assert p["origin_region_id"] in regions
    for o in obs.values():
        assert o["region_id"] in regions
        assert o["dimension_id"] in dimensions
        assert o["source_id"] in sources
        assert o["evidence_status"] in STATUSES
        assert o["metric_id"]
        assert o["limitations"]
        assert o["what_it_means"]
    for r in load("relationships.json"):
        assert r["product_id"] in products
        assert r["observation_id"] in obs
        assert r["relationship_scope"]
        assert r["relationship_description"]


def test_evidence_rules() -> None:
    obs = load("observations.json")
    sources = {s["id"]: s for s in load("sources.json")}
    for o in obs:
        if o["evidence_status"] == "unknown":
            assert o["value"] is None, o["id"]
            assert o["source_id"] == "src-none", o["id"]
        if o["evidence_status"] == "verified":
            assert o["value"] is not None, o["id"]
            assert o["source_id"] != "src-none", o["id"]
            assert o["geographic_scope"], o["id"]
            assert o["period_start"], o["id"]
            assert o["limitations"], o["id"]
        if o["evidence_status"] == "reported":
            assert o["observation_type"] == "qualitative", o["id"]
    for s in sources.values():
        assert s["organisation"]
        assert s["title"]
        assert s["accessed_at"] == "2026-12-16"
        if s["id"] not in {"src-none", "src-brand-claim"}:
            assert s["url"].startswith("https://"), s["id"]


def test_retrieved_values_are_unchanged() -> None:
    """Guard against accidental edits to the retrieved World Bank and SoilGrids values."""
    by_id = {o["id"]: o for o in load("observations.json")}
    expected = {
        "obs-eth-water": 32.25718654,
        "obs-eth-forest": 23.8393996870964,
        "obs-eth-agri": 34.2712212472156,
        "obs-eth-irrigated": 0.471448509594268,
        "obs-ind-water": 66.49209283,
        "obs-ind-forest": 24.436043441556,
        "obs-ind-agri": 59.9423514810692,
        "obs-ind-irrigated": 46.2439681292784,
        "obs-ind-soil": 7.6,
        "obs-gha-water": 6.314734089,
        "obs-gha-forest": 30.8554803039559,
        "obs-gha-agri": 55.3897676381008,
        "obs-gha-irrigated": 1.82474014123621,
    }
    for oid, value in expected.items():
        assert oid in by_id, oid
        assert abs(by_id[oid]["value"] - value) < 1e-9, (oid, by_id[oid]["value"])
    assert by_id["obs-gha-shade"]["evidence_status"] == "reported"
    assert by_id["obs-eth-soil"]["evidence_status"] == "unknown"
    assert by_id["obs-gha-soil"]["evidence_status"] == "unknown"


def test_generated_pages_exist_and_are_current() -> None:
    for name in ["index.html", "explore.html", "compare.html", "for-business.html", "methodology.html", "about.html", "platform.html", "valuation.html", "contact.html", "governance.html", "passport-coffee.html", "lab.html", "deck.html", "research.html", "stakeholder-rights.html", "reconsidering-value.html", "experience.html", "coffee-record.html"]:
        assert (WEB / name).exists(), name
    for slug in PRODUCTS:
        page = (WEB / f"product-{slug}.html").read_text(encoding="utf-8")
        assert "badge badge--" in page
        assert "Source, method and limitations" in page
        assert "What we do not know" in page
    assert "32.3%" in (WEB / "product-coffee.html").read_text(encoding="utf-8")
    assert "7.6 g/kg" in (WEB / "product-cotton.html").read_text(encoding="utf-8")
    assert "66.5%" in (WEB / "product-cotton.html").read_text(encoding="utf-8")
    explore = (WEB / "explore.html").read_text(encoding="utf-8")
    for name in ["Highland Roast", "Field Cotton Tee", "Dark Chocolate 70%"]:
        assert name in explore, name
    assert (WEB / "assets" / "lens-data.js").exists()

    home = (WEB / "index.html").read_text(encoding="utf-8")
    for phrase in ["The field is part of the", "A price tells you what a product costs", "See what sits behind the product", "Know what you are sourcing", "The people who create the value should share in it"]:
        assert phrase in home, phrase
    assert "stakeholder-rights.html" in home
    assert "experience.html" in home and "coffee-record.html" in home

    platform = (WEB / "platform.html").read_text(encoding="utf-8")
    for phrase in ["Source", "Weigh", "Navigate", "Exchange", "Four connected bearings"]:
        assert phrase in platform, phrase

    research = (WEB / "research.html").read_text(encoding="utf-8")
    for phrase in ["Reconsidering Value", "Stakeholder rights", "East Africa", "Questions under investigation", "Distinctive research themes", "The immediate task remains practical", "Navigate"]:
        assert phrase in research, phrase

    stakeholder = (WEB / "stakeholder-rights.html").read_text(encoding="utf-8")
    for phrase in ["public-benefit business", "core part", "No right is currently issued", "Why rights are central", "Designed with integrity"]:
        assert phrase.lower() in stakeholder.lower(), phrase

    treatise = (WEB / "reconsidering-value.html").read_text(encoding="utf-8")
    assert "Reconsidering Value" in treatise and "2,876 words" in treatise
    experience = (WEB / "experience.html").read_text(encoding="utf-8")
    assert "Follow what makes" in experience and "experience.js" in experience and "system-explorer" in experience
    assert "Nxus" not in experience and "NXUS" not in experience
    coffee = (WEB / "coffee-record.html").read_text(encoding="utf-8")
    assert "Highland Roast" in coffee and "coffee.js" in coffee and "Source" in coffee
    assert (ROOT / "AUTHORITATIVE-SOURCES.md").exists()
    assert (ROOT / "docs" / "sources" / "nxus-reconsidering-value.docx").exists()
    assert (ROOT / "docs" / "website-content-standard.md").exists()
    assert (ROOT / "docs" / "archive" / "pitch-deck.html").exists()
    assert (ROOT / "docs" / "archive" / "product-passport-concept.html").exists()

    for css in ["field.css", "coffee.css", "experience.css", "assessment.css"]:
        text = (WEB / "assets" / css).read_text(encoding="utf-8")
        assert "@import" not in text
        assert "fonts.googleapis" not in text

    deck = (WEB / "deck.html").read_text(encoding="utf-8")
    assert "http-equiv=\"refresh\"" in deck and "about.html" in deck
    passport = (WEB / "passport-coffee.html").read_text(encoding="utf-8")
    assert "http-equiv=\"refresh\"" in passport and "explore.html" in passport

    gov = (WEB / "governance.html").read_text(encoding="utf-8")
    assert "stakeholder-rights.html" in gov
    assert "http-equiv=\"refresh\"" in gov

    business = (WEB / "for-business.html").read_text(encoding="utf-8")
    assert "plot or plot-group geolocation" in business
    assert "What you hold on day 90" in business
    assert "Kenyan coffee cooperative" in business

    methodology = (WEB / "methodology.html").read_text(encoding="utf-8")
    for phrase in ["How we treat evidence", "Evidence labels", "Comparable means comparable", "Data protection", "Scoped consent and national law"]:
        assert phrase in methodology, phrase

    assert "Nairobi" in home
    assert (ROOT / "docs" / "east-africa-context.md").exists()


def test_assessment_case_and_page() -> None:
    case = json.loads((ROOT / "data" / "assessment" / "kenya-coffee.json").read_text(encoding="utf-8"))
    assert case["meta"]["illustrative"] is True
    assert case["case"]["decision"]["question"]
    assert case["case"]["productRecord"]["batchNumber"] == "NH-2026-014"
    assert len(case["case"]["recordTrail"]) == 3

    source_ids = {source["id"] for source in case["sources"]}
    criterion_ids = {criterion["id"] for criterion in case["criteria"]}
    evidence_ids = {item["id"] for item in case["evidence"]}
    assert len(evidence_ids) == len(case["evidence"]) == 16
    assert {"src-none", "src-wb-water", "src-safic"} <= source_ids

    for item in case["evidence"]:
        assert item["status"] in STATUSES, item["id"]
        assert item["level"] in {"direct", "context"}, item["id"]
        assert item["sourceId"] in source_ids, item["id"]
        assert "limitations" in item and item["limitations"], item["id"]
        for criterion_id in item["criterionIds"]:
            assert criterion_id in criterion_ids, (item["id"], criterion_id)
        if item["status"] == "unknown":
            assert item["value"] is None, item["id"]
            assert item["sourceId"] == "src-none", item["id"]
        if item["status"] == "verified":
            assert item["sourceId"] != "src-none", item["id"]
            assert item["method"], item["id"]
            assert item["value"] is not None, item["id"]

    for criterion in case["criteria"]:
        assert criterion["nextEvidence"], criterion["id"]
        for evidence_id in criterion["evidenceIds"]:
            assert evidence_id in evidence_ids, (criterion["id"], evidence_id)

    page = (WEB / "assessment.html").read_text(encoding="utf-8")
    for phrase in [
        "nxus evidence room",
        "Know what the record supports",
        "Illustrative demonstration",
        "Review the ledger",
        "Decision memo",
        "assessment-data.js",
        "assessment-logic.js",
        "assessment.js",
        "assessment.css",
    ]:
        assert phrase in page, phrase
    assert "fonts.googleapis" not in page and "cdn." not in page
    assert (WEB / "assets" / "assessment-data.js").exists()
    assert "window.nxus_ASSESSMENT" in (WEB / "assets" / "assessment-data.js").read_text(encoding="utf-8")
    assert "assessment.html" in (WEB / "index.html").read_text(encoding="utf-8")
    assert "assessment.html" in (WEB / "for-business.html").read_text(encoding="utf-8")


def test_public_site_has_no_prominent_negative_capability_statements() -> None:
    blocked = [
        "What nxus does not do",
        "No live currency",
        "No product has been valued",
        "No coffee product has been valued",
        "No real users",
        "No valuation is used to score or rank",
        "Valuation is not part of the first Kenyan coffee pilot",
        "No entitlement is valued",
        "No assessment score yet",
        "No score is published",
        "The pilot is not yet underway",
        "No customers, pilots or partners",
        "Not yet:",
        "No entitlement is offered",
    ]
    for path in list(WEB.rglob("*.html")):
        if "tests" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        for phrase in blocked:
            assert phrase.lower() not in text, f"{path.relative_to(ROOT)} contains {phrase!r}"


def test_brand_is_always_lowercase() -> None:
    import re
    web_paths = list(WEB.rglob("*.html")) + list(WEB.rglob("*.css")) + list(WEB.rglob("*.js"))
    doc_paths = [ROOT / "README.md", ROOT / "CONTRIBUTING.md"] + list((ROOT / "docs").glob("*.md"))
    for path in web_paths + doc_paths:
        if "tests" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        bad = re.findall(r"Nxus|NXUS|NxUS", text)
        assert not bad, f"capitalised brand in {path.relative_to(ROOT)}: {bad[:3]}"
    # The retired "Product Lens" name may appear only in historical decision records.
    for path in web_paths + [ROOT / "README.md"]:
        if "tests" in path.parts:
            continue
        assert "Product Lens" not in path.read_text(encoding="utf-8", errors="ignore"), path.relative_to(ROOT)


def test_no_funder_or_application_mentions_in_public_files() -> None:
    paths = list(WEB.rglob("*.html")) + [ROOT / "README.md"] + list((ROOT / "docs").glob("*.md"))
    for path in paths:
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        assert "mozilla" not in text, f"unexpected funder mention in {path.relative_to(ROOT)}"


def main() -> int:
    tests = [(name, value) for name, value in sorted(globals().items()) if name.startswith("test_")]
    for name, test in tests:
        test()
        print("ok  " + name)
    print(f"{len(tests)} tests passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
