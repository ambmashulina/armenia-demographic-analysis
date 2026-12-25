# Urban–Rural Differences in Old-Age Dependency in Armenia (2025)

## Research question
**How different are old-age dependency levels between urban and rural residents within Armenia's ten marzes in 2025, and does the settlement gap persist when differences in regional population composition are taken into account?**

**Status:** reproducible Python analysis and official source table prepared; independent source verification and the student-authored scientific paper remain necessary.

## Data and provenance
**Source:** Statistical Committee of the Republic of Armenia (Armstat), *Demographic Handbook of Armenia 2025*, Part 2: Population, **Table 2.15**, age distribution of permanent population of Yerevan and marzes by settlement type and sex, **both sexes**, reference date **1 January 2025**.

- https://www.armstat.am/file/article/demog_2025_2.pdf
- Cross-check: https://armstat.am/file/article/population_01_01_25.pdf
- Tidy data: `data/armstat_2025_age_region_settlement.csv` (378 rows; 18 age bands × 21 region/settlement combinations)
- Unit: persons; population definition: permanent population
- Urban: 1,971,262; rural: 1,104,990; total: 3,076,252 (published rounded totals may differ)

The data are extracted from a public official table. Verify the input values against the PDF before citing results. No other years are currently included; **this repository does not claim to measure 2023–2025 trends**.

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
python analysis.py
```

All analytical outputs are written to `outputs/tables/` and `outputs/figures/`.

## Files
- `analysis.py`: checks, calculations, graphics
- `data/armstat_2025_age_region_settlement.csv`: tidy source data
- `data/README.md`: source and variable descriptions
- `requirements.txt`: dependencies
- `paper.pdf`: **not submitted**; must be independently authored by the student according to the course rules

## Acknowledgement of coding assistance
ChatGPT assisted with Python code, data organization, README documentation, and validation planning. The student is responsible for independently checking the source data, reproducing the computation, interpreting findings, and writing the complete article. No AI-authored scientific article is presented here.
