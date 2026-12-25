"""Check every input cell and age-row total against the extracted official table rows.
Source: Armstat, Demographic Handbook of Armenia 2025, Part 2, Table 2.15, pp.60–61.
The reference rows are preserved as text in source_rows.txt; no network needed.
"""
from pathlib import Path
import re
import pandas as pd
ROOT = Path(__file__).resolve().parent
raw = pd.read_csv(ROOT / 'data/armstat_2025_age_region_settlement.csv')
lines = (ROOT / 'source_rows.txt').read_text().splitlines()
assert len(lines) == 36
assert len(raw) == 378
for i, line in enumerate(lines):
    settlement = 'Urban' if i < 18 else 'Rural'
    age = raw.loc[raw.settlement == settlement, 'age_group'].unique()[i % 18]
    counts = raw.loc[(raw.settlement == settlement) & (raw.age_group == age), 'population'].tolist()
    count_text = ' '.join(f'{v:,}'.replace(',', ' ') for v in [*counts, sum(counts)])
    official = re.sub(r'^L\d+@P\d+:\s*\d+\s*(?:-\s*\d+|\+)\s*', '', line)
    assert official == count_text, (settlement, age, official, count_text)
print('PASS: all 378 age-region-settlement cells and 36 age-row totals match the official extracted rows.')
