# Eurostat API queries and retrieval log

Retrieved 23 December 2026 from the Eurostat dissemination API (JSON-stat 2.0):
`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>?<parameters>`

Common parameters in all requests: `format=JSON`, `lang=EN`.

## Datasets

- `hsw_mi02` — Accidents at work by days lost, sex and age; DOI 10.2908/HSW_MI02; data page reports last update 25 September 2026.
  - `nace_r2 = A_C-N` (the only activity aggregate in the table: agriculture, industry and construction excluding mining, and market services)
  - `severity` categories used: `D4-6`, `D7-13`, `D14-20`, `D21-M1`, `M1-3`, `M3-6`, `D_GE183_PI` (seven duration bands), `D_GE4` (non-fatal total, at least four completed calendar days of absence), `FAT`, `TOTAL`, `NSP`, `UNK`.
  - `time = 2008` through `2024`.
  - Geography: the 31 two-letter country codes AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK, UK; aggregate codes (e.g. EU27_2020) excluded in the analysis.
- `hsw_mi01` — Accidents at work by sex, age, severity and NACE Rev. 2 activity; used only for the standardised non-fatal incidence rate (`unit = RT_SINC`, `severity = D_GE4`, `age = TOTAL`, `sex = T`, `nace_r2 = A_C-N`, `time = 2008`–`2024`, DOI 10.2908/HSW_MI01).

## Request 1 — main duration counts (cache: `hsw_mi02_NR_T.json`)

- Dataset: `hsw_mi02`
- Parameters: `unit=NR`, `age=TOTAL`, `sex=T`, `severity=D4-6&severity=D7-13&severity=D14-20&severity=D21-M1&severity=M1-3&severity=M3-6&severity=D_GE183_PI&severity=D_GE4&severity=FAT&severity=TOTAL&severity=NSP&severity=UNK`, `time=2008...2024` (one parameter per year)
- Used by: `code/stage1_absence_check.py` (metadata, coverage ratio, long-term share, flags), and reused offline by `code/stage1_absence_paired.py` and `code/revise_v02_analysis.py`.

## Request 2 — percentage-unit check, 2024 (cache: `hsw_mi02_PC_2024.json`)

- Dataset: `hsw_mi02`
- Parameters: `unit=PC`, `age=TOTAL`, `sex=T`, `severity=<same 12 categories as Request 1>`, `time=2024`
- Purpose: verify that PC values are 100 for positive counts and 0 for zero-count cells (22 zero cells), i.e. unit PC not used for distribution shares.

## Request 3 — age/sex strata availability, 2024 (cache: `hsw_mi02_strata_2024.json`)

- Dataset: `hsw_mi02`
- Parameters: `unit=NR`, `severity=D_GE4&severity=FAT`, `time=2024`
- Purpose: confirm available age groups (12 categories including Y18-24, Y25-34, Y35-44, Y45-54, Y55-64) and sex categories, and country coverage of `D_GE4` by age.

## Request 4 — paired incidence rate (cache: `hsw_mi01_DGE4_TOTAL_RTSINC.json`)

- Dataset: `hsw_mi01`
- Parameters: `unit=RT_SINC`, `nace_r2=A_C-N`, `sex=T`, `severity=D_GE4`, `age=TOTAL`, `time=2008...2024`
- Used by: `code/stage1_absence_paired.py` and `code/build_absence_panel.py` for the descriptive Spearman correlation between the country-year long-term absence share and the standardised incidence rate.
- Note: `RT_SINC` is standardised by economic activity structure (EU weights), not by age. Portugal 2008 has no `RT_SINC` value (paired set 316 of 317 qualifying country-years).

## Request 5 — sex-stratified counts (cache: `hsw_mi02_NR_sex_MF.json`)

- Dataset: `hsw_mi02`
- Parameters: `unit=NR`, `sex=M&sex=F`, `age=TOTAL`, `severity=D4-6&severity=D7-13&severity=D14-20&severity=D21-M1&severity=M1-3&severity=M3-6&severity=D_GE183_PI&severity=D_GE4&severity=FAT`, `time=2008...2024`
- Used by: `code/build_absence_panel.py` (sex-stratified shares and paired sex differences).

## Request 6 — five-age-group counts (cache: `hsw_mi02_NR_age5.json`)

- Dataset: `hsw_mi02`
- Parameters: `unit=NR`, `sex=T`, `age=Y18-24&age=Y25-34&age=Y35-44&age=Y45-54&age=Y55-64`, `severity=<same 9 categories as Request 5>`, `time=2008...2024`
- Used by: `code/build_absence_panel.py` (age-stratified shares and age standardisation).

## Flag handling

- Break-in-series (`b`) flags in the main NR query: 441 country cells (all `b`), including 308 in 2020; 28 of 29 valid country-years in 2020 carry a `b` flag, so 2020 is excluded from the main sample and reported separately.
- Flagged country-years are retained in primary analyses and removed in a parallel sensitivity analysis (main sample 9 flagged country-years; paired incidence set 28, 19 in 2020; sex-paired set 26, 18 in 2020).
