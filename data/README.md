# Data dictionary and provenance

File: `armstat_2025_age_region_settlement.csv`

Source: Armstat, *Demographic Handbook of Armenia 2025*, Part 2, table 2.15:
https://www.armstat.am/file/article/demog_2025_2.pdf

- Reference date: **1 January 2025**.
- Population concept: permanent population.
- Unit: persons (not thousands).
- Coverage: all 10 marzes (urban and rural separately), plus Yerevan (urban only).
- Age groups: 0–4, 5–9, …, 80–84, 85+.
- Sex: total population (both sexes).
- File layout: one row per (year, settlement, region, age group).
- Derived from the original multi-column printed table; original layout is not a tidy CSV.

**Source check:** Overall urban count 1,971,262; rural 1,104,990; total 3,076,252. Printed summary tables commonly round this total to 3,076.2 thousand. The script asserts these exact unrounded totals.

Columns:
- `year`: observation reference year (integer).
- `settlement`: Urban or Rural.
- `region`: Yerevan or one of ten marzes.
- `age_group`: five-year ages, upper open-ended 85+.
- `population`: nonnegative integer count.

The extracted official age rows (printed pp. 60–61) are retained in `source_rows.txt` at the repository root. `python verify_source.py` checks all 378 cells and 36 age-row totals. The check passed; the original PDF remains the authoritative source.

