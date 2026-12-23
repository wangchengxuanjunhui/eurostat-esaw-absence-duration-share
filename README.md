# eurostat-esaw-absence-duration-share

Analysis code and derived results for a descriptive ecological analysis of the duration of absence from work after non-fatal occupational injuries in 31 European countries, 2008–2024, using public Eurostat ESAW data.

## Study summary

- Data: Eurostat table "Accidents at work by days lost, sex and age" (`hsw_mi02`; DOI `10.2908/HSW_MI02`; last updated 25 September 2026; retrieved from the Eurostat dissemination API (JSON-stat 2.0) on 23 December 2026), `nace_r2 = A_C-N`, `unit = NR`, all seven duration bands (`D4-6`, `D7-13`, `D14-20`, `D21-M1`, `M1-3`, `M3-6`, `D_GE183_PI`), `D_GE4`, `FAT`, `NSP`, `UNK`, `age = TOTAL`, `sex = T`. The `PC` unit was not used: in 2024, PC values were 100 for positive-count severity cells and 0 for the 22 zero-count cells, so it carries no distributional information. For the incidence comparison, `hsw_mi01` (`unit = RT_SINC`, `severity = D_GE4`, `age = TOTAL`, `sex = T`, `nace_r2 = A_C-N`) was retrieved for 2008–2024.
- Period and sample: 31 two-letter country codes (AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK, UK), 2008–2024. Of 527 potential country-year cells, 516 had any count, 485 had a valid duration distribution (seven-band sum > 0 and `D_GE4` present), 317 met the coverage threshold (seven-band sum divided by `D_GE4` of at least 0.90), and the main sample excluded 2020 (`b` flag in 28 of 29 valid country-years), giving 297 country-years from 26 countries.
- Measures: country-year long-term absence share, defined as the proportion of accidents with at least 21 days of absence (`D21-M1 + M1-3 + M3-6 + D_GE183_PI`) among all accidents with a reported duration band (sum of the seven bands). The seven band shares in 2024 are also reported.
- Main results: the coverage ratio across 485 valid country-years had a median of 0.9901. In the main sample (n = 297), the pooled median long-term share was 0.4151 (95% CI 0.4084–0.4305); it was 0.3975 in 2008 (n = 17) and 0.4603 in 2024 (n = 19; IQR 0.3200–0.5034). Among 15 countries with coverage of at least 0.90 in both 2008 and 2024, the median within-country change was +0.0423 (95% CI −0.0348 to 0.0799) and 10 countries rose. In 2024, country shares ranged from 0.2417 (Ireland) to 0.7612 (Bulgaria). In most paired country-years (242 of 305) the share was higher among men, and the cross-country median rose monotonically with age in all 17 years. Across countries within country-years, the share was inversely correlated with the standardised total incidence rate (2024 Spearman −0.4105, n = 19). Coverage-threshold sensitivity (0.60–0.99) was consistent.
- Revision analyses (v0.2): percentile bootstrap intervals (2,000 resamples, seed 20261223), country-level summaries and country-cluster bootstrap, age and sex standardisation, explicit break-flag handling and sensitivity, a benchmark table (EU27, annual equal weights, annual range), coverage plus incidence benchmark exclusions (Portugal 2008 has no `RT_SINC`; paired set 316 country-years, 296 excluding 2020), and a full country-year supplementary table (Table S1, 516 rows).
- The analysis is descriptive and ecological; no causal claims and no significance testing. Shares were calculated from counts at the country-year level; reporting and sick-leave practices may affect cross-country comparability.

## Repository contents

- `code/stage1_absence_check.py` — stage-1 Eurostat API downloads and metadata/coverage checks for `hsw_mi02`; writes `data_cache/hsw_mi02_*` and `results/metadata_absence.json`.
- `code/stage1_absence_paired.py` — stage-1 paired incidence correlation with `hsw_mi01` `RT_SINC`; writes `data_cache/hsw_mi01_DGE4_TOTAL_RTSINC.json` and `results/supplemental_absence.json`.
- `code/fetch_strata.py` — downloads sex-stratified (`M`/`F`) and five-age-group `hsw_mi02` counts; writes `data_cache/hsw_mi02_NR_sex_MF.json` and `data_cache/hsw_mi02_NR_age5.json`.
- `code/build_absence_panel.py` — builds the country-year panel and runs the Stage 2 analyses; writes `results/absence_duration_panel.csv` and `results/results_stage2.json`.
- `code/revise_v02_analysis.py` — v0.2 revision analyses in response to the adversarial review: bootstrap intervals, country-level summaries, standardisation, flag sensitivity, benchmarks, Table S1; writes `results/results_v02_revision.json` and `results/Table_S1_country_year_full.csv`.
- `code/make_figures.py` — Figures 1–4 (600 dpi PNG/TIF) and `figures/figure_sources.json`.
- `code/check_numbers_v02.py` — assertions confirming manuscript v0.2 numbers against `results_stage2.json`, `results_v02_revision.json` and the panel CSV.
- `results/` — metadata and feasibility JSON, the country-year panel CSV, Stage 2 and v0.2 results JSON, and Table S1.
- `figures/` — Figures 1–4 (600 dpi PNG), figure captions and `figure_sources.json`.
- `docs/` — API query log (`api_queries.md`), stage-1 feasibility/search brief, data dictionary, analysis plan, results summary, adversarial self-review, v0.2 revision notes, numbers traceability, verified references and gate checks.
- `data_cache/` — raw Eurostat JSON-stat responses used by stages 1–2.
- `manuscript/Manuscript_draft_v0.2.md` — manuscript draft v0.2 (Industrial Health format).

## Reproducing

1. Run `python code/stage1_absence_check.py`, `python code/stage1_absence_paired.py` and `python code/fetch_strata.py` to retrieve the Eurostat tables from the dissemination API (or use the cached JSON-stat files in `data_cache/`).
2. Run `python code/build_absence_panel.py` to rebuild the country-year panel and `results_stage2.json`.
3. Run `python code/revise_v02_analysis.py`, `python code/make_figures.py` and `python code/check_numbers_v02.py`.

Stage 2 and later scripts read the stage-1 cache from the original project directory layout (`阶段1-Eurostat缺勤时长/_cache`, `阶段2-Eurostat缺勤时长/_cache`); adjust the path constants at the top of a script if you clone the repository elsewhere.

## Data availability

Eurostat tables `hsw_mi02` and `hsw_mi01` are publicly available from the Eurostat Data Browser (https://ec.europa.eu/eurostat/databrowser/) and the Eurostat dissemination API; exact request parameters, dataset identifiers and retrieved dates are recorded in `docs/api_queries.md`. This repository contains aggregate derived data, analysis code, results, figures and documentation only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968.
