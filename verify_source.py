"""Verify every input cell and age-row total against the extracted Armstat rows.

Source: Demographic Handbook of Armenia 2025, Part 2, Table 2.15, pp. 60–61.
The official column order and labeled age rows define the keys, not CSV row order.
"""
from pathlib import Path
import re
import pandas as pd

ROOT = Path(__file__).resolve().parent
REGIONS = ["Yerevan", "Aragatsotn", "Ararat", "Armavir", "Gegharkunik",
           "Lori", "Kotayk", "Shirak", "Syunik", "Vayots Dzor", "Tavush"]
AGES = [f"{i}-{i+4}" for i in range(0, 85, 5)] + ["85+"]
raw = pd.read_csv(ROOT / "data/armstat_2025_age_region_settlement.csv")
keys = ["settlement", "region", "age_group"]
assert not raw.duplicated(keys).any(), "Duplicate keys"
assert set(raw.year) == {2025}
assert raw.population.notna().all()
assert (raw.population >= 0).all() and (raw.population % 1 == 0).all()
expected_keys = {(s, r, a) for s in ("Urban", "Rural")
                 for r in (REGIONS if s == "Urban" else REGIONS[1:])
                 for a in AGES}
assert len(raw) == 378 and set(map(tuple, raw[keys].to_numpy())) == expected_keys
counts_by_key = raw.set_index(keys)["population"]
lines = (ROOT / "source_rows.txt").read_text().splitlines()
seen = set()
assert len(lines) == 36
for line in lines:
    match = re.fullmatch(r"L\d+@P(26|27):\s*(\d+\s*(?:-\s*\d+|\+))\s+(.*)", line)
    assert match, f"Unexpected source row: {line}"
    page, age, official = match.groups()
    settlement = "Urban" if page == "26" else "Rural"
    age = re.sub(r"\s+", "", age)
    assert (settlement, age) not in seen and age in AGES
    seen.add((settlement, age))
    regions = REGIONS if settlement == "Urban" else REGIONS[1:]
    counts = [int(counts_by_key.loc[(settlement, region, age)]) for region in regions]
    formatted = " ".join(f"{n:,}".replace(",", " ") for n in [*counts, sum(counts)])
    assert " ".join(official.split()) == formatted, (settlement, age, official, formatted)
assert seen == {(s, a) for s in ("Urban", "Rural") for a in AGES}
print("PASS: all 378 age-region-settlement cells and 36 age-row totals match the official extracted rows.")
