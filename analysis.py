"""Regional urban-rural differences in old-age dependency in Armenia, 2025.

Data: Armstat, Demographic Handbook of Armenia 2025, Part 2, Table 2.15.
Age distribution of permanent population by region and settlement type.
Reference date: 1 January 2025. All population counts are persons.
Run: python analysis.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "armstat_2025_age_region_settlement.csv"
TABLES = ROOT / "outputs" / "tables"
FIGURES = ROOT / "outputs" / "figures"
AGE_GROUPS = ["0-4", "5-9", "10-14", "15-19", "20-24", "25-29", "30-34",
              "35-39", "40-44", "45-49", "50-54", "55-59", "60-64",
              "65-69", "70-74", "75-79", "80-84", "85+"]
REGIONS = ["Yerevan", "Aragatsotn", "Ararat", "Armavir", "Gegharkunik",
           "Lori", "Kotayk", "Shirak", "Syunik", "Vayots Dzor", "Tavush"]

def load_and_validate():
    df = pd.read_csv(DATA)
    required = {"year", "settlement", "region", "age_group", "population"}
    assert required == set(df.columns), "Unexpected dataset columns"
    assert df.notna().all().all(), "Missing records"
    assert set(df.year.unique()) == {2025}, "Only 1 January 2025 data"
    assert set(df.settlement.unique()) == {"Urban", "Rural"}
    assert set(df.age_group.unique()) == set(AGE_GROUPS)
    assert (df.population >= 0).all() and (df.population % 1 == 0).all()
    assert not df.duplicated(["year", "settlement", "region", "age_group"]).any()
    assert set(df.region.unique()) == set(REGIONS)
    expected_n = 18 * (11 + 10)
    assert len(df) == expected_n, f"Expected {expected_n} age-region cells"
    assert df.query("settlement == 'Rural' and region == 'Yerevan'").empty
    urban = df.loc[df.settlement == "Urban", "population"].sum()
    rural = df.loc[df.settlement == "Rural", "population"].sum()
    assert urban == 1971262, f"Urban total mismatch: {urban}"
    assert rural == 1104990, f"Rural total mismatch: {rural}"
    assert urban + rural == 3076252
    return df

def summarize(df):
    work = df.copy()
    work["age_start"] = work.age_group.str.extract(r"^(\d+)")[0].astype(int)
    work["age_band"] = np.select(
        [work.age_start < 15, work.age_start < 65],
        ["0-14", "15-64"], default="65+"
    )
    by_band = (work.groupby(["region", "settlement", "age_band"], as_index=False)
               .population.sum())
    wide = (by_band.pivot(index=["region", "settlement"],
                          columns="age_band", values="population")
                 .reset_index().rename_axis(None, axis=1))
    wide["total"] = wide[["0-14", "15-64", "65+"]].sum(axis=1)
    wide["older_share_pct"] = wide["65+"] / wide["total"] * 100
    wide["old_age_dependency_per_100"] = wide["65+"] / wide["15-64"] * 100
    wide["youth_dependency_per_100"] = wide["0-14"] / wide["15-64"] * 100
    wide["total_dependency_per_100"] = (
        (wide["0-14"] + wide["65+"]) / wide["15-64"] * 100
    )
    return wide, by_band

def paired_comparison(wide):
    # Yerevan has no rural category; compare only the ten marzes.
    pairs = wide.pivot(index="region", columns="settlement",
                       values="old_age_dependency_per_100")
    pairs = pairs.dropna().copy()
    pairs["rural_minus_urban"] = pairs["Rural"] - pairs["Urban"]
    return pairs.sort_values("rural_minus_urban", ascending=False)

def aggregate_indicators(wide):
    result = []
    for label, subset in [("Urban_all", wide[wide.settlement == "Urban"]),
                          ("Rural_all", wide[wide.settlement == "Rural"]),
                          ("Urban_10_marzes", wide[(wide.settlement == "Urban") &
                                                  (wide.region != "Yerevan")]),
                          ("Rural_10_marzes", wide[wide.settlement == "Rural"])]:
        counts = subset[["0-14", "15-64", "65+"]].sum()
        result.append({"scope": label, "population": int(counts.sum()),
                       "older_share_pct": counts["65+"] / counts.sum() * 100,
                       "old_age_dependency_per_100":
                           counts["65+"] / counts["15-64"] * 100})
    return pd.DataFrame(result)

def standardized_rural_urban_gap(wide):
    """Standardize marz-specific 65+ shares to common (pooled) region weights.

    Describes within-region settlement differences while holding the regional
    distribution of residents constant; this is NOT a causal decomposition.
    Excludes Yerevan because it has no rural counterpart.
    """
    marzes = wide[wide.region != "Yerevan"].copy()
    p = marzes.pivot(index="region", columns="settlement",
                    values=["older_share_pct", "total"])
    weights = (p["total"]["Urban"] + p["total"]["Rural"])
    weights = weights / weights.sum()
    urban_std = (p["older_share_pct"]["Urban"] * weights).sum()
    rural_std = (p["older_share_pct"]["Rural"] * weights).sum()
    urban_raw = (
        marzes[marzes.settlement == "Urban"]["65+"].sum() /
        marzes[marzes.settlement == "Urban"]["total"].sum() * 100
    )
    rural_raw = (
        marzes[marzes.settlement == "Rural"]["65+"].sum() /
        marzes[marzes.settlement == "Rural"]["total"].sum() * 100
    )
    return pd.DataFrame([{
        "urban_unadjusted_pct": urban_raw,
        "rural_unadjusted_pct": rural_raw,
        "gap_unadjusted_pp": rural_raw - urban_raw,
        "urban_region_standardized_pct": urban_std,
        "rural_region_standardized_pct": rural_std,
        "gap_standardized_pp": rural_std - urban_std
    }])

def plot_outputs(pairs, wide):
    plt.rcParams.update({"figure.dpi": 130, "axes.spines.top": False,
                         "axes.spines.right": False})
    FIGURES.mkdir(parents=True, exist_ok=True)
    # Reproduce Figure 2 of the paper: paired horizontal bars in Table 3 order.
    by_region = pairs.sort_values("rural_minus_urban", ascending=False)
    fig, ax = plt.subplots(figsize=(9, 6))
    pos = np.arange(len(by_region))
    ax.barh(pos - 0.18, by_region["Urban"], height=0.36, label="Urban", color="#4472C4")
    ax.barh(pos + 0.18, by_region["Rural"], height=0.36, label="Rural", color="#ED7D31")
    ax.set_yticks(pos, labels=by_region.index)
    ax.invert_yaxis()
    ax.set_xlim(0, 35)
    ax.set_xlabel("People aged 65+ per 100 people aged 15–64")
    ax.set_title("Old-age dependency by settlement type and marz, 2025")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(FIGURES / "01_urban_rural_old_age_dependency.png")
    plt.close(fig)

    both = wide.groupby("settlement")[["0-14", "15-64", "65+"]].sum().loc[["Urban", "Rural"]]
    shares = both.div(both.sum(axis=1), axis=0).mul(100)
    fig, ax = plt.subplots(figsize=(7, 4))
    shares.plot.bar(stacked=True, ax=ax, rot=0, color=["#4472C4", "#A5A5A5", "#ED7D31"])
    ax.set_ylim(0, 100)
    ax.set_title("Population age composition by settlement, 2025")
    ax.set_ylabel("Percent of permanent population")
    ax.legend(title="Age", frameon=False)
    fig.tight_layout()
    fig.savefig(FIGURES / "02_age_composition.png")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    order = pairs["rural_minus_urban"].sort_values()
    ax.barh(order.index, order.values)
    ax.axvline(0, color="0.2", linewidth=0.8)
    ax.set_xlabel("Rural − urban difference (per 100 aged 15–64)")
    ax.set_title("Within-marz dependency gap, 2025")
    fig.tight_layout()
    fig.savefig(FIGURES / "03_within_marz_gap.png")
    plt.close(fig)

def main():
    df = load_and_validate()
    wide, bands = summarize(df)
    pairs = paired_comparison(wide)
    aggregate = aggregate_indicators(wide)
    standardized = standardized_rural_urban_gap(wide)
    TABLES.mkdir(parents=True, exist_ok=True)
    wide.to_csv(TABLES / "region_settlement_indicators.csv", index=False,
                float_format="%.4f")
    bands.to_csv(TABLES / "age_bands.csv", index=False)
    pairs.to_csv(TABLES / "paired_marz_comparison.csv", float_format="%.4f")
    aggregate.to_csv(TABLES / "national_by_settlement.csv", index=False,
                     float_format="%.4f")
    standardized.to_csv(TABLES / "region_standardization.csv", index=False,
                        float_format="%.4f")
    plot_outputs(pairs, wide)
    print("All checks passed. Data reference: 1 January 2025.")
    print("National count:", int(df.population.sum()))
    print("\nAggregates:\n", aggregate.to_string(index=False))
    print("\nRegional standardization:\n", standardized.to_string(index=False))
    print("\nFiles saved to outputs/tables and outputs/figures")

if __name__ == "__main__":
    main()

