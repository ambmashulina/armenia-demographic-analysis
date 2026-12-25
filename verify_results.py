"""Regression checks against the published paper's rounded main results.

Run after analysis.py. These checks do not replace an independent source check.
"""
from pathlib import Path
import pandas as pd

TABLES = Path(__file__).resolve().parent / "outputs" / "tables"
agg = pd.read_csv(TABLES / "national_by_settlement.csv").set_index("scope")
pairs = pd.read_csv(TABLES / "paired_marz_comparison.csv").set_index("region")
std = pd.read_csv(TABLES / "region_standardization.csv").iloc[0]
wide = pd.read_csv(TABLES / "region_settlement_indicators.csv")

# Paper Table 2
expected = {
    "Urban_all": (1971262, 19.23, 30.23),
    "Rural_all": (1104990, 14.29, 22.16),
    "Urban_10_marzes": (830119, 17.91, 28.54),
    "Rural_10_marzes": (1104990, 14.29, 22.16),
}
for scope, (n, share, ratio) in expected.items():
    row = agg.loc[scope]
    assert int(row.population) == n
    assert round(row.older_share_pct, 2) == share
    assert round(row.old_age_dependency_per_100, 2) == ratio

# Paper Table 3
expected = {
    "Tavush": (28.64, 26.91, -1.73), "Syunik": (29.77, 27.87, -1.90),
    "Ararat": (24.49, 22.14, -2.35), "Vayots Dzor": (32.12, 27.14, -4.98),
    "Kotayk": (26.54, 21.38, -5.16), "Lori": (31.03, 25.22, -5.80),
    "Gegharkunik": (27.38, 20.63, -6.75), "Armavir": (27.74, 20.29, -7.45),
    "Aragatsotn": (30.93, 21.36, -9.57), "Shirak": (30.38, 20.04, -10.35),
}
assert set(pairs.index) == set(expected)
for region, row in expected.items():
    assert tuple(round(float(x), 2) for x in pairs.loc[region, ["Urban", "Rural", "rural_minus_urban"]]) == row, region
assert (pairs.rural_minus_urban < 0).all()

# Paper Table 4 and selected prose claims
assert tuple(round(float(v), 2) for v in std) == (17.91, 14.29, -3.62, 17.78, 14.40, -3.38)
assert round(abs(std.gap_unadjusted_pp) - abs(std.gap_standardized_pp), 2) == 0.25
assert round(agg.loc["Urban_all", "old_age_dependency_per_100"] - agg.loc["Rural_all", "old_age_dependency_per_100"], 2) == 8.08
assert round(agg.loc["Urban_10_marzes", "old_age_dependency_per_100"] - agg.loc["Rural_10_marzes", "old_age_dependency_per_100"], 2) == 6.38
assert wide.groupby("settlement")["65+"].sum().to_dict() == {"Urban": 379139, "Rural": 157849}
example = wide[(wide.region == "Aragatsotn") & (wide.settlement == "Urban")].iloc[0]
assert (int(example["65+"]), int(example["15-64"])) == (5452, 17629)
print("PASS: Tables 2–4 and selected reported numerical claims match the paper.")
