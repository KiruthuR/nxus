"""Plain-python tests for the nxus models layer.

Run from the repository root (``nxus/``):

    python tests/test_models.py

No test framework is needed. Each test is a function named test_*, the script
prints one ``ok`` line per test, and it exits non-zero on the first failure.

The expected numbers below are hand calculations from the synthetic records, not
values read back out of the code. Worked through once:

Conventional (500 ha, 5 plots): 1,100 t cotton; 3,490,000 m3 water;
89,500 kg N; 1,195,000 kWh; SOC -1.10-1.05-1.15-0.90-1.20 = -5.40 t C/ha
x 100 ha = -540 t C; cost 99,500 USD; revenue 1,100 x 500 = 550,000 USD;
margin 450,500 USD.
Regenerative (500 ha, 5 plots): 950 t; 2,600,000 m3; 45,000 kg N;
700,000 kWh; SOC +0.65+0.60+0.70+0.55+0.45 = +2.95 t C/ha x 100 ha = +295 t C;
cost 85,000 USD; revenue 475,000 USD; margin 390,000 USD.
All plots: 1,000 ha; 2,050 t; yield 2.05 t/ha; 6,090,000 m3; 134,500 kg N;
1,895,000 kWh; SOC -245 t C; cost 184,500 USD; revenue 1,025,000 USD;
margin 840,500 USD (840.5 USD/ha, 410 USD/t).
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "data" / "synthetic"))

import build_cotton_farm_data  # noqa: E402
from models.resource_accounting import aggregate, compare_ledgers, load_plots  # noqa: E402
from models.shadow_price_model import (  # noqa: E402
    PLAN_A,
    PLAN_B,
    compare_plans,
    evaluate_plan,
    solve_baseline,
)

CSV_PATH = ROOT / "data" / "synthetic" / "cotton_farm_data.csv"


def _close(actual: float, expected: float, tolerance: float = 1e-6) -> bool:
    return abs(actual - expected) <= tolerance


def _plots() -> list:
    return load_plots(CSV_PATH)


def test_csv_loads_ten_plots_and_one_thousand_hectares() -> None:
    plots = _plots()
    assert len(plots) == 10, len(plots)
    assert sum(plot.area_ha for plot in plots) == 1000.0
    practices = [plot.practice for plot in plots]
    assert practices.count("conventional") == 5, practices
    assert practices.count("regenerative") == 5, practices
    assert {plot.season for plot in plots} == {"2026"}


def test_ledger_totals_and_ratios_match_hand_calculation() -> None:
    ledger = aggregate(_plots())
    assert ledger["plots"] == 10
    assert ledger["area_ha"] == 1000.0
    assert ledger["cotton_tonnes"] == 2050.0
    assert _close(ledger["yield_t_per_ha"], 2.05)
    assert ledger["water_m3"] == 6_090_000.0
    assert _close(ledger["water_m3_per_ha"], 6090.0)
    assert _close(ledger["water_m3_per_tonne"], 6_090_000 / 2050)
    assert ledger["fertiliser_n_kg"] == 134_500.0
    assert _close(ledger["fertiliser_n_kg_per_ha"], 134.5)
    assert ledger["energy_kwh"] == 1_895_000.0
    assert _close(ledger["energy_kwh_per_ha"], 1895.0)
    assert _close(ledger["soc_change_t"], -245.0)
    assert _close(ledger["soc_change_t_per_ha"], -0.245)
    assert ledger["cost_usd"] == 184_500.0
    assert _close(ledger["cost_usd_per_ha"], 184.5)
    assert ledger["revenue_usd"] == 1_025_000.0
    assert ledger["margin_usd"] == 840_500.0
    assert _close(ledger["margin_usd_per_ha"], 840.5)
    assert _close(ledger["margin_usd_per_tonne"], 410.0)
    assert _close(ledger["price_usd_per_tonne"], 500.0)


def test_each_plot_margin_is_yield_times_price_minus_cost() -> None:
    for plot in _plots():
        expected = plot.cotton_tonnes * plot.price_usd_per_tonne - plot.cost_usd
        assert _close(plot.margin_usd, expected), plot.plot_id
        assert plot.margin_usd > 0, plot.plot_id
        # A sensible margin per hectare, between 500 and 1,000 USD/ha.
        assert 500 < plot.margin_usd / plot.area_ha < 1000, plot.plot_id


def test_practice_ledgers_and_agricultural_direction() -> None:
    plots = _plots()
    conventional = aggregate([plot for plot in plots if plot.practice == "conventional"])
    regenerative = aggregate([plot for plot in plots if plot.practice == "regenerative"])

    assert conventional["area_ha"] == 500.0
    assert regenerative["area_ha"] == 500.0
    assert conventional["cotton_tonnes"] == 1100.0
    assert regenerative["cotton_tonnes"] == 950.0
    assert conventional["water_m3"] == 3_490_000.0
    assert regenerative["water_m3"] == 2_600_000.0
    assert _close(conventional["soc_change_t"], -540.0)
    assert _close(regenerative["soc_change_t"], 295.0)
    assert conventional["margin_usd"] == 450_500.0
    assert regenerative["margin_usd"] == 390_000.0

    # Conventional uses more water and more fertiliser per hectare, and loses
    # soil carbon; regenerative uses less of both and builds soil carbon.
    assert conventional["water_m3_per_ha"] > regenerative["water_m3_per_ha"]
    assert conventional["fertiliser_n_kg_per_ha"] > regenerative["fertiliser_n_kg_per_ha"]
    assert conventional["soc_change_t"] < 0 < regenerative["soc_change_t"]


def test_margin_can_use_an_explicit_price() -> None:
    plots = _plots()
    recorded = aggregate(plots)
    priced = aggregate(plots, price_usd_per_tonne=600)
    assert priced["revenue_usd"] == 1_230_000.0  # 2,050 t x 600 USD/t
    assert priced["margin_usd"] == 1_045_500.0   # minus 184,500 USD cost
    assert recorded["margin_usd"] == 840_500.0   # the recorded column was not mutated


def test_comparison_deltas_match_hand_calculation() -> None:
    plots = _plots()
    conventional = aggregate([plot for plot in plots if plot.practice == "conventional"])
    regenerative = aggregate([plot for plot in plots if plot.practice == "regenerative"])

    comparison = compare_ledgers(conventional, regenerative)
    assert comparison["cotton_tonnes"]["delta"] == -150.0
    assert comparison["water_m3"]["delta"] == -890_000.0
    assert _close(comparison["soc_change_t"]["delta"], 835.0)
    assert _close(comparison["margin_usd"]["delta"], -60_500.0)
    assert _close(comparison["margin_usd"]["pct_change"], -60_500 / 450_500 * 100)
    assert _close(comparison["water_m3"]["pct_change"], -890_000 / 3_490_000 * 100)
    assert comparison["area_ha"]["delta"] == 0.0

    reverse = compare_ledgers(regenerative, conventional)
    assert _close(reverse["margin_usd"]["delta"], 60_500.0)


def test_plan_a_hand_values() -> None:
    evaluation = evaluate_plan(PLAN_A)
    assert _close(evaluation["value_usd"], 864_000.0)  # 700 x 900 + 300 x 780
    assert _close(evaluation["constraints"]["land"]["used"], 1000.0)
    assert _close(evaluation["constraints"]["land"]["headroom"], 0.0)
    assert _close(evaluation["constraints"]["water"]["used"], 6_460_000.0)  # 700 x 7,000 + 300 x 5,200
    assert _close(evaluation["constraints"]["water"]["headroom"], 40_000.0)
    assert _close(evaluation["constraints"]["carbon"]["used"], 1350.0)  # 700 x 2.4 + 300 x -1.1
    assert _close(evaluation["constraints"]["carbon"]["breach"], 850.0)
    assert _close(evaluation["constraints"]["capital"]["used"], 644_000.0)  # 700 x 620 + 300 x 700
    assert _close(evaluation["constraints"]["capital"]["headroom"], 256_000.0)
    assert evaluation["feasible"] is False
    assert evaluation["breaches"] == ["carbon"], evaluation["breaches"]


def test_plan_b_hand_values() -> None:
    evaluation = evaluate_plan(PLAN_B)
    assert _close(evaluation["value_usd"], 828_000.0)  # 400 x 900 + 600 x 780
    assert _close(evaluation["constraints"]["land"]["used"], 1000.0)
    assert _close(evaluation["constraints"]["water"]["used"], 5_920_000.0)  # 400 x 7,000 + 600 x 5,200
    assert _close(evaluation["constraints"]["water"]["headroom"], 580_000.0)
    assert _close(evaluation["constraints"]["carbon"]["used"], 300.0)  # 400 x 2.4 + 600 x -1.1
    assert _close(evaluation["constraints"]["carbon"]["headroom"], 200.0)
    assert _close(evaluation["constraints"]["capital"]["used"], 668_000.0)  # 400 x 620 + 600 x 700
    assert evaluation["feasible"] is True
    assert evaluation["breaches"] == []


def test_deliberately_infeasible_plan_is_reported() -> None:
    # 1,500 ha of conventional cotton overruns land, water, carbon, capital
    # and the activity's own upper bound.
    evaluation = evaluate_plan({"conventional_cotton": 1500.0})
    assert evaluation["feasible"] is False
    for constraint_id in ("land", "water", "carbon", "capital"):
        assert constraint_id in evaluation["breaches"], constraint_id
    assert _close(evaluation["constraints"]["land"]["breach"], 500.0)
    assert _close(evaluation["constraints"]["water"]["breach"], 4_000_000.0)
    assert evaluation["bound_breaches"] == ["conventional_cotton"]

    try:
        evaluate_plan({"not_an_activity": 10.0})
    except ValueError:
        pass
    else:
        raise AssertionError("unknown activity should be rejected")


def test_plan_b_earns_less_but_uses_less_water_and_emits_less() -> None:
    comparison = compare_plans(PLAN_A, PLAN_B)
    a = comparison["A"]
    b = comparison["B"]

    assert b["value_usd"] < a["value_usd"]
    assert b["constraints"]["water"]["used"] < a["constraints"]["water"]["used"]
    assert b["constraints"]["carbon"]["used"] < a["constraints"]["carbon"]["used"]
    assert a["feasible"] is False
    assert b["feasible"] is True
    assert comparison["feasibility_changed"] is True

    assert _close(comparison["value_delta"], -36_000.0)
    assert _close(comparison["value_delta_pct"], -36_000 / 864_000 * 100)
    assert _close(comparison["constraint_deltas"]["water"]["used_delta"], -540_000.0)
    assert _close(comparison["constraint_deltas"]["carbon"]["used_delta"], -1050.0)


def test_baseline_reuses_the_engine() -> None:
    baseline = solve_baseline()
    assert baseline.status == "optimal", baseline.status
    assert _close(baseline.value, 834_857.142857, tolerance=1e-3)
    assert baseline.binding == ["land", "carbon"], baseline.binding
    assert _close(baseline.shadow_prices["carbon"], 34.2857142857, tolerance=1e-4)


def test_csv_matches_its_generator() -> None:
    committed = CSV_PATH.read_text(encoding="utf-8")
    assert committed == build_cotton_farm_data.csv_text()


def test_loader_rejects_negative_quantities_and_zero_area() -> None:
    """A negative recorded quantity is a data-entry error, not a fact.

    Raises ValueError. Zero production stays legal: ratios that would divide by
    it are reported as None instead of raising.
    """
    import tempfile

    lines = CSV_PATH.read_text(encoding="utf-8").splitlines()
    header = lines[0].split(",")
    water = header.index("water_m3")
    area = header.index("area_ha")

    def variant(column: int, bad_value: str) -> Path:
        rows = list(lines)
        cells = rows[1].split(",")
        cells[column] = bad_value
        rows[1] = ",".join(cells)
        handle = tempfile.NamedTemporaryFile(
            "w", suffix=".csv", delete=False, encoding="utf-8"
        )
        with handle:
            handle.write("\n".join(rows) + "\n")
        return Path(handle.name)

    negative = variant(water, "-1")
    try:
        try:
            load_plots(negative)
        except ValueError as exc:
            assert "cannot be negative" in str(exc), exc
        else:
            raise AssertionError("a negative water quantity was accepted")
    finally:
        negative.unlink()

    zero_area = variant(area, "0")
    try:
        try:
            load_plots(zero_area)
        except ValueError as exc:
            assert "greater than zero" in str(exc), exc
        else:
            raise AssertionError("a plot with zero area was accepted")
    finally:
        zero_area.unlink()


def main() -> int:
    tests = [(name, value) for name, value in sorted(globals().items()) if name.startswith("test_")]
    for name, test in tests:
        test()
        print("ok %s" % name)
    print("%d tests passed" % len(tests))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
