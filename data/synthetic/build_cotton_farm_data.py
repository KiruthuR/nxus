"""Build the synthetic cotton plot dataset used by the resource account.

Deterministic and standard library only: the ten plot records are written out
below, so re-running this script reproduces the committed CSV exactly. There is
no randomness, no field data and no external source.

Run from the repository root (``nxus/``):

    python data/synthetic/build_cotton_farm_data.py

The file it writes is ``data/synthetic/cotton_farm_data.csv``.
"""

from __future__ import annotations

import csv
import io
from pathlib import Path

OUT = Path(__file__).resolve().parent / "cotton_farm_data.csv"

COLUMNS = [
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

# Ten plots of 100 ha each, one season. Five conventional and five
# regenerative. Every number is invented but chosen to stay internally
# consistent: yield x price - cost is a sensible positive margin per hectare;
# conventional plots lose soil carbon, use more water and more fertiliser than
# regenerative plots; regenerative plots build soil carbon.
#
# The columns are: plot_id, area_ha, season, practice, cotton_tonnes,
# water_m3, fertiliser_n_kg, energy_kwh, soc_start_t_per_ha,
# soc_end_t_per_ha, cost_usd, price_usd_per_tonne.
ROWS: list[tuple] = [
    ("C01", 100, "2026", "conventional", 230, 710_000, 18_500, 245_000, 41.20, 40.10, 20_500, 500),
    ("C02", 100, "2026", "conventional", 210, 680_000, 17_000, 230_000, 40.60, 39.55, 19_500, 500),
    ("C03", 100, "2026", "conventional", 240, 730_000, 20_000, 260_000, 42.00, 40.85, 21_500, 500),
    ("C04", 100, "2026", "conventional", 200, 670_000, 16_000, 220_000, 39.80, 38.90, 18_000, 500),
    ("C05", 100, "2026", "conventional", 220, 700_000, 18_000, 240_000, 41.50, 40.30, 20_000, 500),
    ("R01", 100, "2026", "regenerative", 190, 520_000, 9_000, 140_000, 38.90, 39.55, 17_000, 500),
    ("R02", 100, "2026", "regenerative", 180, 510_000, 8_500, 135_000, 39.30, 39.90, 16_500, 500),
    ("R03", 100, "2026", "regenerative", 200, 530_000, 9_500, 145_000, 38.50, 39.20, 17_500, 500),
    ("R04", 100, "2026", "regenerative", 175, 500_000, 7_500, 130_000, 40.10, 40.65, 15_500, 500),
    ("R05", 100, "2026", "regenerative", 205, 540_000, 10_500, 150_000, 39.60, 40.05, 18_500, 500),
]


def _format(value: object) -> str:
    if isinstance(value, float):
        return f"{value:.2f}"
    return str(value)


def csv_text() -> str:
    """The exact contents of the CSV file, as a string."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(COLUMNS)
    for row in ROWS:
        writer.writerow([_format(value) for value in row])
    return buffer.getvalue()


def main() -> int:
    OUT.write_text(csv_text(), encoding="utf-8", newline="")
    print(f"wrote {OUT}")
    print(f"{len(ROWS)} plots, {sum(row[1] for row in ROWS)} ha, one season")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
