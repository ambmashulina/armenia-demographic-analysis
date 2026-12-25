# Student writing and submission checklist (B2 English)

> Historical planning guide based on the general course rules. The project now includes `paper.pdf`; see the README and the article’s AI disclosure for AI assistance and the current verification status.

**Important:** The course rules prohibit LLM-generated, LLM-rewritten or LLM-polished article prose (including abstract, captions and interpretations). This guide contains **questions and checks**, not text to submit as your own article. Write the article independently and verify every reference.

## Proposed research title (check that it matches your registered topic)
Urban–Rural Differences in Old-Age Dependency across Armenia's Marzes, 2025

## Research design at a glance
- Question: How does the ratio of residents aged 65+ to residents aged 15–64 differ between urban and rural areas within Armenia's ten marzes on 1 January 2025?
- Secondary comparison: Do urban–rural differences in the 65+ population share remain after standardizing for the distribution across marzes?
- Unit: region × settlement type, with age-band counts as source records.
- Date: 1 January 2025 (one cross-section, **not** a multi-year trend).
- Source to verify independently: Armstat, Demographic Handbook of Armenia 2025, Part 2, **Table 2.15**. Confirm its caption, units, row/column totals and the CSV transcription against the original PDF.
- Ten paired marzes only; Yerevan has no rural observation. Include Yerevan only in national urban totals, not paired or standardized comparisons.
- Definitions: older share = 65+ / all ages × 100; old-age dependency = 65+ / 15–64 × 100. These are demographic measures, not direct measures of employment or service need.
- Comparison is descriptive, not causal.

## Article plan (suggested pages; total must stay ≤15 including references)

### 1. Abstract (~0.5 page, write yourself)
Answer in your own words: What was the question? What source, year and regions did you use? What calculation did you use? What is the most important *verified* numeric result? What is one limitation?

### 2. Introduction (~1–1.5 pages)
- Why is old-age dependency relevant to demography and public administration?
- Why compare *urban and rural areas within the same marz* rather than only national averages?
- State the question and explain what the analysis can and cannot tell us.
- **YOUR OWN VOICE:** Explain your personal academic reason for selecting Armenia, but do not invent experience, travel or personal motivations.

### 3. Literature review (~2–2.5 pages)
- Read and cite 5–10 genuine academic sources, not just webpages.
- Organize them by ideas: population ageing; regional/urban–rural demographic differences; demographic indicators and public policy.
- Explain disagreements or different methods and the gap your comparison addresses.
- For every reference, verify authors, year, exact title, journal/book, pages and DOI/URL.
- **YOUR OWN VOICE:** Explain which research finding changed how you understood your question.

### 4. Data (~1–1.5 pages)
- Identify the Armstat volume, specific table, date, population definition, age bands and units.
- Explain why the source was restructured to CSV and how every region/settlement/age key was checked.
- Report the number of source records (378), expected paired marzes (10), and the reason Yerevan is handled separately.
- Show a small variable-description table if useful.
- **YOUR OWN VOICE:** Describe one real source-checking decision you made, with evidence of doing it.

### 5. Method (~1–1.5 pages)
- Define 0–14, 15–64 and 65+.
- Write your own explanation of the two ratios and their denominators.
- Explain the within-marz comparison and the direct-standardization weights (pooled urban+rural marz population).
- Clarify that no causal effect, statistical significance or long-term trend is identified.
- **YOUR OWN VOICE:** Explain why a transparent descriptive comparison is preferable here to an unjustified regression.

### 6. Results (~2–3 pages)
- Use outputs/tables/national_by_settlement.csv to check overall figures.
- Use outputs/tables/paired_marz_comparison.csv to identify where rural − urban is positive and negative.
- Use outputs/tables/region_standardization.csv to assess change after common marz weighting.
- Include no more than 2–3 well-labelled figures, with verified units and source attribution.
- **YOUR OWN VOICE:** Discuss one marz that contradicts your first expectation and why its result is interesting *without guessing a cause*.
- Check that every number in the article equals the exported Python result to appropriate rounding.

### 7. Discussion, limits and conclusion (~1.5–2 pages)
- Answer the research question using your verified calculations.
- Distinguish an age-structure indicator from real pensions, workforce participation, poverty or healthcare need.
- State limitations: 2025 snapshot, age groups rather than single-year ages, available settlement categories, migration/measurement considerations, and no causal inference.
- Explain what local public administrators might *investigate next* instead of treating demographic ratios as service demand.
- **YOUR OWN VOICE:** State one conclusion you can defend with a number, and one question the data cannot answer.

### 8. References (~1–2 pages)
- Include verified academic literature and official demographic data documentation.
- Use one citation style consistently, with matching in-text citations and reference list.

## B2 English self-editing checks
- Prefer clear sentences, each addressing one idea.
- Define technical terms when first used and keep one name per indicator.
- Use accurate cautious language: 'the data show', 'the observed difference', 'may be consistent with' rather than unsubstantiated causal claims.
- Avoid overly complex vocabulary when simpler words are more precise.
- Keep results and interpretation separate.
- Do **not** ask an LLM to write, translate, paraphrase or polish the article: that conflicts with the written course rules.

## Running and reviewing the code
```bash
python -m pip install -r requirements.txt
python analysis.py
```
The script creates five CSV tables and three PNG figures. Read the resulting tables and figures and check the values against Armstat. The GitHub Actions workflow runs the Python script and uploads the generated outputs as an artifact; a green check proves a successful run, not independent source correctness.

## Final publishing check
- [ ] Verify the official PDF against the CSV and fix any disagreement.
- [ ] Run code from a clean environment and check CI success.
- [ ] Read 5–10 real academic papers and write the review yourself.
- [ ] Write the paper independently in your B2 English, including figure captions and interpretations.
- [ ] Check that the total PDF is at most 15 pages including references.
- [ ] Upload `paper.pdf` to this public repository.
- [ ] Confirm the research title and public URL appear in **your own** row of the course registration sheet.
- [ ] Confirm the work is accessible from a signed-out browser.
- [ ] Confirm the README disclosure accurately describes LLM assistance with code.

**Due date in course materials:** 25 December 2026. **Status:** Python/data repository exists; a student-authored paper and source/literature checks remain outstanding.
