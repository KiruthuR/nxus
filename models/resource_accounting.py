"""Resource accounting over the synthetic cotton plot dataset.

This module does arithmetic on recorded values only: sums, per-hectare and
per-tonne ratios, and differences between two ledgers. It does not convert
tonnes of soil carbon to CO2e, does not price carbon or water, and does not
apply an ecological coefficient of any kind.

The one price in the ledger is the explicit ``price_usd_per_tonne`` recorded
for each plot, or an explicit override passed to :func:`aggregate`. That price
is an assumption, not a measurement.

Run from the repository root (``nxus/``):

    python models/resource_accounting.py
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

DEFAULT_CSV = (
    Path(__file__).resolve().parents[1] / "data" / "synthetic" / "cotton_farm_data.csv"
)

REQUIRED_COLUMNS = [
    "plot_id",
    "area_ha",
    "season",
    "practice",
    "cotton_tonnes",
    "water_m3",
    "fertiliser_n_kg",
    "energy_kwh",
    "soc_start_t_per_ha",
    "soc_end_t_per_ha",
    "cost_usd",
    "price_usd_per_tonne",
]

FLOAT_COLUMNS = [
    "area_ha",
    "cotton_tonnes",
    "water_m3",
    "fertiliser_n_kg",
    "energy_kwh",
    "soc_start_t_per_ha",
    "soc_end_t_per_ha",
    "cost_usd",
    "price_usd_per_tonne",
]

# Recorded quantities that cannot be negative. Soil-carbon change and margin are
# derived and may legitimately be negative (soil can lose carbon); these may not.
# A negative water or fertiliser figure is a data-entry error, not a fact.
NON_NEGATIVE_COLUMNS = [
    "cotton_tonnes",
    "water_m3",
    "fertiliser_n_kg",
    "energy_kwh",
    "soc_start_t_per_ha",
    "soc_end_t_per_ha",
    "cost_usd",
    "price_usd_per_tonne",
]


@dataclass(frozen=True)
class PlotRecord:
    """One plot's recorded bookkeeping for one season.

    All quantities are as recorded. The derived properties are plain
    arithmetic; none of them applies a conversion factor.
    """

    plot_id: str
    area_ha: float
    season: str
    practice: str
    cotton_tonnes: float
    water_m3: float
    fertiliser_n_kg: float
    energy_kwh: float
    soc_start_t_per_ha: float
    soc_end_t_per_ha: float
    cost_usd: float
    price_usd_per_tonne: float

    @property
    def soc_change_t(self) -> float:
        """Change in soil organic carbon over the plot, in tonnes of carbon."""
        return (self.soc_end_t_per_ha - self.soc_start_t_per_ha) * self.area_ha

    @property
    def revenue_usd(self) -> float:
        """Revenue at the recorded price. The price is an assumption."""
        return self.cotton_tonnes * self.price_usd_per_tonne

    @property
    def margin_usd(self) -> float:
        """Revenue minus recorded cost."""
        return self.revenue_usd - self.cost_usd

    @property
    def yield_t_per_ha(self) -> float:
        return _ratio(self.cotton_tonnes, self.area_ha)


def _ratio(numerator: float, denominator: float) -> float | None:
    """A ratio, or None when the denominator is zero (the ratio is undefined)."""
    if denominator == 0:
        return None
    return numerator / denominator


def _to_float(value: str, column: str, row_number: int) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        raise ValueError(
            "row %d: column %r is not a number: %r" % (row_number, column, value)
        ) from None


def load_plots(path: str | Path = DEFAULT_CSV) -> list[PlotRecord]:
    """Read the synthetic plot CSV into records.

    Raises ValueError if a required column is missing, a numeric cell cannot be
    parsed, a recorded quantity is negative, or a plot has no area. Zero
    production is allowed: ratios that would divide by it are reported as None
    rather than raising.
    """
    path = Path(path)
    plots: list[PlotRecord] = []
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError("%s: empty CSV" % path)
        missing = [column for column in REQUIRED_COLUMNS if column not in reader.fieldnames]
        if missing:
            raise ValueError("%s: missing columns: %s" % (path, ", ".join(missing)))
        for row_number, row in enumerate(reader, start=2):
            values = {column: _to_float(row[column], column, row_number) for column in FLOAT_COLUMNS}
            for column in NON_NEGATIVE_COLUMNS:
                if values[column] < 0:
                    raise ValueError(
                        "row %d: column %r cannot be negative: %r"
                        % (row_number, column, values[column])
                    )
            if values["area_ha"] <= 0:
                raise ValueError(
                    "row %d: column 'area_ha' must be greater than zero: %r"
                    % (row_number, values["area_ha"])
                )
            plots.append(
                PlotRecord(
                    plot_id=str(row["plot_id"]).strip(),
                    season=str(row["season"]).strip(),
                    practice=str(row["practice"]).strip(),
                    **values,
                )
            )
    return plots


def aggregate(
    plots: list[PlotRecord],
    price_usd_per_tonne: float | None = None,
) -> dict[str, float | int | None]:
    """Total a set of plots into a ledger of totals and ratios.

    ``area``, tonnes, water, fertiliser, energy, SOC change, cost and margin
    are totals; the ``*_per_ha`` and ``*_per_tonne`` keys are ratios. The
    margin uses the recorded plot price unless ``price_usd_per_tonne`` is
    given, in which case that explicit price is used for every plot. Either way
    the price is an assumption, not a measurement.
    """
    plots = list(plots)
    if not plots:
        raise ValueError("aggregate() needs at least one plot")

    area = sum(plot.area_ha for plot in plots)
    tonnes = sum(plot.cotton_tonnes for plot in plots)
    water = sum(plot.water_m3 for plot in plots)
    fertiliser = sum(plot.fertiliser_n_kg for plot in plots)
    energy = sum(plot.energy_kwh for plot in plots)
    soc_change = sum(plot.soc_change_t for plot in plots)
    cost = sum(plot.cost_usd for plot in plots)

    if price_usd_per_tonne is None:
        revenue = sum(plot.revenue_usd for plot in plots)
        price_used = _ratio(revenue, tonnes)
    else:
        price_used = float(price_usd_per_tonne)
        revenue = tonnes * price_used
    margin = revenue - cost

    return {
        "plots": len(plots),
        "area_ha": area,
        "cotton_tonnes": tonnes,
        "yield_t_per_ha": _ratio(tonnes, area),
        "water_m3": water,
        "water_m3_per_ha": _ratio(water, area),
        "water_m3_per_tonne": _ratio(water, tonnes),
        "fertiliser_n_kg": fertiliser,
        "fertiliser_n_kg_per_ha": _ratio(fertiliser, area),
        "fertiliser_n_kg_per_tonne": _ratio(fertiliser, tonnes),
        "energy_kwh": energy,
        "energy_kwh_per_ha": _ratio(energy, area),
        "energy_kwh_per_tonne": _ratio(energy, tonnes),
        "soc_change_t": soc_change,
        "soc_change_t_per_ha": _ratio(soc_change, area),
        "cost_usd": cost,
        "cost_usd_per_ha": _ratio(cost, area),
        "cost_usd_per_tonne": _ratio(cost, tonnes),
        "price_usd_per_tonne": price_used,
        "revenue_usd": revenue,
        "revenue_usd_per_ha": _ratio(revenue, area),
        "margin_usd": margin,
        "margin_usd_per_ha": _ratio(margin, area),
        "margin_usd_per_tonne": _ratio(margin, tonnes),
    }


def compare_ledgers(
    a: dict[str, float | int | None],
    b: dict[str, float | int | None],
) -> dict[str, dict[str, float | None]]:
    """Difference between ledger ``b`` and ledger ``a``.

    For every shared key the result carries the two values, their difference
    (``b - a``) and the percentage change against the magnitude of ``a``
    (``(b - a) / |a| * 100``), which is None when ``a`` is zero or undefined.
    """
    comparison: dict[str, dict[str, float | None]] = {}
    for key, value_a in a.items():
        if key not in b:
            continue
        value_b = b[key]
        if value_a is None or value_b is None:
            comparison[key] = {"a": value_a, "b": value_b, "delta": None, "pct_change": None}
            continue
        delta = value_b - value_a
        pct_change = None if value_a == 0 else delta / abs(value_a) * 100
        comparison[key] = {
            "a": float(value_a),
            "b": float(value_b),
            "delta": float(delta),
            "pct_change": pct_change,
        }
    return comparison


def _print_ledger_table(rows: list[tuple[str, dict]]) -> None:
    header = (
        "%-14s %5s %8s %8s %6s %10s %10s %7s %8s %8s %9s %10s %9s"
        % (
            "practice",
            "plots",
            "area_ha",
            "tonnes",
            "yld_t_ha",
            "water_m3_ha",
            "water_m3_t",
            "n_kg_ha",
            "kwh_ha",
            "soc_t_ha",
            "cost_usd_ha",
            "margin_usd_ha",
            "margin_usd_t",
        )
    )
    print(header)
    print("-" * len(header))
    for name, ledger in rows:
        print(
            "%-14s %5d %8.1f %8.1f %6.2f %10.1f %10.1f %7.1f %8.1f %8.3f %9.1f %10.1f %9.1f"
            % (
                name,
                ledger["plots"],
                ledger["area_ha"],
                ledger["cotton_tonnes"],
                ledger["yield_t_per_ha"],
                ledger["water_m3_per_ha"],
                ledger["water_m3_per_tonne"],
                ledger["fertiliser_n_kg_per_ha"],
                ledger["energy_kwh_per_ha"],
                ledger["soc_change_t_per_ha"],
                ledger["cost_usd_per_ha"],
                ledger["margin_usd_per_ha"],
                ledger["margin_usd_per_tonne"],
            )
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Aggregate the synthetic cotton plot records.")
    parser.add_argument(
        "--csv",
        default=str(DEFAULT_CSV),
        help="path to the plot CSV (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    plots = load_plots(args.csv)
    practices = sorted({plot.practice for plot in plots})
    rows = [(practice, aggregate([plot for plot in plots if plot.practice == practice])) for practice in practices]
    overall = aggregate(plots)
    rows.append(("all plots", overall))

    print("nxus resource account - synthetic cotton plots")
    print("source: %s" % args.csv)
    print("Illustrative data, not measurements. Arithmetic on recorded values only.")
    print()
    _print_ledger_table(rows)
    print()
    print(
        "Margin uses the recorded price of %.0f USD/t. The price is an assumption, not a"
        % overall["price_usd_per_tonne"]
    )
    print("measurement. No CO2e conversion and no ecological price is applied here.")
    print()

    if len(practices) == 2:
        first = aggregate([plot for plot in plots if plot.practice == practices[0]])
        second = aggregate([plot for plot in plots if plot.practice == practices[1]])
        comparison = compare_ledgers(first, second)
        print("difference: %s minus %s" % (practices[1], practices[0]))
        for key in ("cotton_tonnes", "water_m3", "soc_change_t", "margin_usd", "margin_usd_per_ha"):
            if key not in comparison:
                continue
            entry = comparison[key]
            pct = "" if entry["pct_change"] is None else " (%+.1f%%)" % entry["pct_change"]
            print("  %-22s %+12.2f%s" % (key, entry["delta"], pct))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
