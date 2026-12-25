# Urban–Rural Differences in Old-Age Dependency in Armenia (2025)

**[Read the research paper (PDF, 12 pages)](paper.pdf)**

## Research question
**How different are old-age dependency levels between urban and rural residents within Armenia's ten marzes in 2025, and does the settlement gap persist when differences in regional population composition are taken into account?**

**Status:** analysis successfully reproduced; all 378 population cells and the 36 published age-row totals checked against Armstat. The research paper is available in PDF format. AI assistance is disclosed in the paper and below.

## Data and provenance
**Source:** Statistical Committee of the Republic of Armenia (Armstat), *Demographic Handbook of Armenia 2025*, Part 2: Population, **Table 2.15**, age distribution of permanent population of Yerevan and marzes by settlement type and sex, **both sexes**, reference date **1 January 2025**.

- https://www.armstat.am/file/article/demog_2025_2.pdf
- Cross-check: https://armstat.am/file/article/population_01_01_25.pdf
- Tidy data: `data/armstat_2025_age_region_settlement.csv` (378 rows; 18 age bands × 21 region/settlement combinations)
- Unit: persons; population definition: permanent population
- Urban: 1,971,262; rural: 1,104,990; total: 3,076,252 (published rounded totals may differ)

The data are extracted from a public official table (printed pp. 60–61). `verify_source.py` checks labeled CSV keys against the extracted official rows in `source_rows.txt`. All 378 cells and 36 row totals matched. No other years are currently included; **this repository does not claim to measure 2023–2025 trends**.

## Key results
- Outside Yerevan, the old-age dependency ratio is 28.54 in urban areas and 22.16 in rural areas (per 100 residents aged 15–64).
- Urban old-age dependency is higher in all ten comparable marzes.
- Common regional weighting reduces the urban–rural 65+ share gap from 3.62 to 3.38 percentage points.

## Method
1. Validate units, expected age groups, coverage, duplicate keys, missing data and official grand totals.
2. Aggregate ages into children (0–14), working-age reference population (15–64), and older people (65+).
3. Compute older population share, old-age dependency ratio (65+ / 15–64 × 100), and total dependency ratio.
4. Compare urban and rural populations *within* each of ten marzes; exclude Yerevan from matched comparisons, as no corresponding rural Yerevan record exists.
5. Calculate marz-standardized 65+ shares using a common regional population distribution. This distinguishes geographic-composition differences from within-marz settlement differences, without implying causality.
6. Reproduce tables and three PNG plots.

**Important:** an age-based dependency ratio is not a direct measure of employment, pension receipt, poverty or need for public services. A single-year cross-section cannot establish trends or causes.

## Run locally
Python 3.10+:

```bash
python -m pip install -r requirements.txt
python verify_source.py
python analysis.py
python verify_results.py
```

All analytical outputs are written to `outputs/tables/` and `outputs/figures/`.

## Files
- `analysis.py`: checks, calculations, graphics
- `data/armstat_2025_age_region_settlement.csv`: tidy source data
- `data/README.md`: source and variable descriptions
- `requirements.txt`: dependencies
- [`paper.pdf`](paper.pdf): complete English-language article, 12 pages including references.
- `verify_source.py` and `source_rows.txt`: source comparison.
- `outputs/`: five reproducible CSV tables and three PNG figures.

## AI assistance and author review
ChatGPT assisted with Python code, data organization, source verification, literature search, drafting the manuscript and formatting. Coding assistance concerned `analysis.py`, `verify_source.py`, and `verify_results.py`; checks were run locally against the extracted source rows and the published numerical tables. The student should review the data, literature, analysis, and article before submission. No personal experiences or independent student checks are claimed.

Tested with Python 3.12.16, pandas 2.2.3, NumPy 2.3.5 and Matplotlib 3.10.8. The analysis, source comparison and published-value checks all passed on 25 December 2026.


## Reproducing the paper
- Table 1: the source CSV and `verify_source.py`.
- Table 2: `outputs/tables/national_by_settlement.csv`.
- Table 3: `outputs/tables/paired_marz_comparison.csv`.
- Table 4: `outputs/tables/region_standardization.csv`.
- Figure 1: `outputs/figures/02_age_composition.png`.
- Figure 2: `outputs/figures/01_urban_rural_old_age_dependency.png`.
- `verify_results.py` checks the rounded published values of Tables 2–4 and key numerical claims against regenerated outputs. The paper's Word-formatted charts preserve the same data and chart types.

