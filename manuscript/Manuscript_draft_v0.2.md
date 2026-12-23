> **DRAFT v0.2 — Industrial Health submission format (internal review draft; author block and declarations to be finalised).** Prepared 2026-12-23 for round-007 candidate 1, revising v0.1 in response to Gate B adversarial review. Unstructured abstract, numeric citations in order of first citation, 5 tables, 4 figure legends, 3 Industrial Health self-citations. Descriptive ecological analysis; no causal claims. Full country-year table in Table S1.

# Duration of absence from work after non-fatal occupational injuries in 31 European countries, 2008–2024: a descriptive ecological analysis

**Running title:** ABSENCE DURATION AFTER NON-FATAL WORK INJURIES

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

Evidence on absence duration after non-fatal injury is limited. We analysed Eurostat ESAW data for 31 countries, 2008–2024 (hsw_mi02; NACE A–C–N). The long-term share was the proportion of non-fatal accidents with at least 21 days of absence among those with a reported duration, restricted to country-years with coverage of at least 0.90 and excluding 2020. Among 485 valid country-years, median coverage was 0.9901. In the main sample (n = 297), the pooled median was 0.4151 (95% CI 0.4084–0.4305); it was 0.3975 in 2008 (n = 17) and 0.4603 in 2024 (n = 19; IQR 0.3200–0.5034). Among 15 countries with data in both years, the median within-country change was +0.0423 (95% CI −0.0348 to 0.0799) and 10 countries rose. In 2024, country shares ranged from 0.2417 (Ireland) to 0.7612 (Bulgaria). In most paired country-years (242 of 305) the share was higher among men, and rose monotonically with age in all 17 years. Across countries within country-years, the share was inversely correlated with injury incidence (2024 Spearman −0.4105, n = 19). Coverage sensitivity was consistent. Long-term shares varied widely across Europe and were higher where reported injury rates were lower, a pattern that cannot be separated from national reporting and sick-leave practices.

**Key words:** Occupational injuries, Accidents at work, Sickness absence, Days lost, Cross-country comparison, Eurostat

---

## 1. INTRODUCTION

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. For non-fatal injuries, the duration of absence from work is a central consequence for workers, employers and social insurance systems, yet European comparisons typically report the number and incidence of accidents rather than how long those affected remain absent [2,3].

National occupational injury statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents causing at least four completed calendar days of absence [2,3]. Comparative analyses of these data have shown that reported levels and trends differ across countries and are influenced by reporting systems, case definitions and national recording practices [4,5]. Studies of cross-country European heterogeneity have related accident rates to production systems, economic conditions and social and working conditions [6,7]. Analyses of lost working days have also examined how absence duration relates to worker characteristics: in Chile, age was associated with fatal accidents and lost days [8]. Reviews of return to work after work-related injury and illness have identified a large set of determinants of disability duration and return-to-work outcomes [9], and the economic burden of work injuries has been estimated across several European Union countries [10]. Occupational health research in Japan has described the duration of sickness absence episodes [11], ten-year trends in long-term sickness absence [12] and socioeconomic determinants of long sickness absence [13]. These studies describe duration within national or single-outcome settings; cross-country distributions of absence duration after non-fatal occupational injuries in Europe have not been described.

Two measurement features of ESAW complicate such a description. First, the coding of accident variables has been shown to vary in reliability and validity across countries [14]. Second, the recorded duration bands do not cover all non-fatal accidents in every country-year, because some accident counts are reported without a duration band or as unspecified. The proportion of records with a usable duration band therefore has to be examined before duration shares are compared across countries.

The present study describes the distribution of absence duration after non-fatal occupational injuries in 31 European countries during 2008–2024. It asked: (i) what share of non-fatal accidents involved long-term absence of at least 21 days; (ii) how this share changed between 2008 and 2024 and how it varied across countries; (iii) how the share related to coverage of duration bands and to the national total incidence rate, and whether age and sex composition explained the cross-country pattern; and (iv) how the share differed by sex and age group. The analysis is descriptive and ecological.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union: the dataset `hsw_mi02` (Accidents at work by days lost, sex and age; NACE Rev. 2 activity A, C–N; DOI 10.2908/HSW_MI02), last updated on September 25, 2026 [2]. The definitions and recording rules follow the ESAW summary methodology [3]. Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 23, 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes were excluded.

The main query used all accidents combined (`age = TOTAL`, `sex = T`), counts in `unit = NR`, and the only available activity aggregate (`nace_r2 = A_C-N`), which covers agriculture, industry and construction (excluding mining) and market services. Severity categories included seven duration bands (D4–6, D7–13, D14–20, D21–M1, M1–3, M3–6 and D_GE183_PI), the official non-fatal total with at least four days of absence (`D_GE4`), fatal accidents (`FAT`), and the unspecified (`NSP`) and unknown (`UNK`) categories. The seven duration bands comprise absences of 4–6 days, 7–13 days, 14–20 days, 21 days to 1 month, 1–3 months, 3–6 months, and 6 months or more (183 days or more) or permanent incapacity. The percentage unit `PC` was not used: in 2024, PC values were either 100 for severity categories with a positive count or 0 for the 22 zero-count cells, so the unit carries no information on the distribution across severity categories, and shares were calculated from the counts.

### 2.2 Sample construction and definitions

A country-year was considered valid for calculating duration shares when the sum of the seven duration bands was greater than zero and `D_GE4` had a value. The coverage ratio was defined as the sum of the seven duration bands divided by `D_GE4`. The primary analysis restricted the sample to country-years with a coverage ratio of at least 0.90 and excluded 2020, because 28 of 29 valid country-years in 2020 carried a break-in-series flag (`b`). Coverage thresholds from 0.60 to 0.99 were examined as sensitivity analyses.

The main indicator was the long-term absence share, defined as the proportion of accidents with at least 21 days of absence among all accidents with a reported duration band:

$$\text{long-term share} = \frac{D21\text{-}M1 + M1\text{-}3 + M3\text{-}6 + D\_GE183\_PI}{D4\text{-}6 + D7\text{-}13 + D14\text{-}20 + D21\text{-}M1 + M1\text{-}3 + M3\text{-}6 + D\_GE183\_PI}$$

As a standardised measure of the full duration structure, the shares of the seven individual bands were also calculated in 2024.

Stratified analyses used `sex = M` and `sex = F` with all ages combined, and five age groups (18–24, 25–34, 35–44, 45–54 and 55–64 years) with both sexes combined. Within each stratum, the same coverage requirement (stratum-specific band sum divided by stratum-specific `D_GE4` of at least 0.90) was applied.

For comparison with injury incidence, the standardised incidence rate of non-fatal accidents (`hsw_mi01`, `D_GE4`, `RT_SINC`, `age = TOTAL`, `sex = T`) was matched to the same country-year. The `RT_SINC` rate is standardised by economic activity structure (with EU weights), not by age, and was used only for descriptive correlation. The paired incidence set comprised country-years with a valid duration distribution, coverage of at least 0.90 and a non-missing `RT_SINC` value; 316 of the 317 qualifying country-years met these conditions, because Portugal in 2008 had no `RT_SINC` value. The paired set includes 2020 (20 country-years) and leaves 296 pairs when 2020 is excluded.

### 2.3 Statistical analysis

The long-term absence share and the seven band shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), with the number of country-years contributing (n). A single country-year contributes one share, referred to as the country-year share or, for 2024, the 2024 country share; the median across countries within a year is referred to as the cross-country median. Annual medians were tabulated for selected years and pooled across 2008–2024. Countries with coverage of at least 0.90 in both 2008 and 2024 were compared as a paired set, and the median within-country difference and the number of countries with an increase were reported. National extremes in 2024 were listed.

Uncertainty was quantified with percentile bootstrap intervals (2,000 resamples, seed 20261223). Pooled and annual medians and the paired change were resampled over country-years for the pooled and annual estimates and over the 15 paired countries for the 2008-to-2024 change and the proportion of countries rising. The pooled median was additionally resampled over the 26 countries as clusters, drawing all country-years of each sampled country. Because countries contributed between 2 and 16 country-years, country-level summaries were calculated as the median of country means, the median of country medians and the mean of country means, alongside the mean and range of country means.

Long-term shares were additionally standardised directly to the pooled 2008–2024 distribution of `D_GE4` across the 31 countries, excluding 2020. Age standardisation used five age groups with weights 0.1316 (18–24 years), 0.2374 (25–34 years), 0.2501 (35–44 years), 0.2428 (45–54 years) and 0.1380 (55–64 years); sex standardisation used weights of 0.7848 for men and 0.2152 for women. A country-year entered the standardised analysis when all five age groups (or both sexes) met the coverage threshold of 0.90.

Coverage threshold sensitivity was assessed by recalculating the 2024 and pooled (excluding 2020) medians at thresholds of 0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 0.98 and 0.99, and by calculating the Spearman rank correlation between the coverage ratio and the long-term absence share across the 485 valid country-years. Year 2020 was reported separately for all valid and qualifying country-years, with the distribution of break flags by year.

Break-in-series flags were handled explicitly in each analysis. Flagged country-years were retained in the primary analyses and removed in a parallel sensitivity analysis. The main sample contained 9 flagged country-years (2011: 1, 2013: 1, 2014: 3, 2017: 2, 2019: 1, 2022: 1), the paired incidence set 28 (19 in 2020), and the sex-paired set 26 (18 in 2020).

Sex and age strata were summarised by year, and the within-country paired difference between men and women was computed for country-years in which both strata met the coverage threshold. The association between the long-term absence share and the standardised total incidence rate was assessed by Spearman rank correlation within each year and within each country with at least eight paired years, with the median of the country-specific correlations reported; the same correlations were repeated after excluding 2020, after excluding all flagged pairs, and using the standardised shares. Because the data are annual aggregates, these correlations describe ecological associations only. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Study size, bias and missing data

All country-years with a valid duration distribution were included; no a priori sample size or power calculation was performed. The main analysis included 297 country-years from 26 countries; the age-standardised and sex-standardised analyses included 271 and 287 country-years. Potential sources of bias include differences between national reporting systems in the recording and classification of duration bands, the proportion of accidents coded as unspecified or unknown, break-in-series flags, changes in reporting practice over time, and ecological confounding by economic structure and employment composition. The analysis did not include country-level variables on reporting quality, sick-leave regulation or compensation arrangements. Missing values were not imputed. The study is reported in line with the STROBE statement [15].

---

## 3. RESULTS

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 17 years = 527 potential cells. Any count was reported for 516 country-years; in 485 country-years the seven duration bands summed to more than zero and `D_GE4` had a value, yielding a valid duration distribution. Thirty-one country-years were excluded because all seven bands were zero, most often when the entire non-fatal total was coded as unspecified or unknown (Norway 11, Germany 9, United Kingdom 5, Croatia 3 and Iceland 3). Table S1 lists all 516 country-years with the `D_GE4` count, the seven band counts, the coverage ratio, the long-term share, break flags and exclusion status: 297 contributed to the main sample, 159 were excluded for coverage below 0.90, 20 for 2020, 9 for both, and 31 because all bands were zero.

Table 1 summarises coverage and data quality. The coverage ratio ranged from 0.0217 to 1.0004, with a median of 0.9901 (Q1 0.8606; Q3 1.0000); it was at least 0.80 in 79.59% of valid country-years, at least 0.90 in 65.36% and at least 0.95 in 56.49%. Values above 1.0 occurred in 1.44% of country-years and never exceeded 1.0004, consistent with rounding. In 2024, ten countries had a coverage ratio below 0.90: Latvia, Czechia, Iceland, Sweden, Slovakia, Cyprus, Hungary, Lithuania, Slovenia and Greece. A break-in-series flag was present in 40 valid country-years; 28 of these were in 2020, with the remainder in 2011 (2), 2013 (1), 2014 (4), 2017 (2), 2019 (1), 2022 (1) and 2023 (1). The main sample with coverage of at least 0.90 and excluding 2020 contained 297 country-years from 26 countries, of which 9 carried a break flag.

### 3.2 Long-term absence share over time and across countries

Table 2 shows the long-term absence share in selected years and pooled, with bootstrap intervals. In the main sample, the pooled median long-term absence share was 0.4151 (95% CI 0.4084–0.4305; n = 297), and including 2020 it was 0.4173 (n = 317). The cross-country median was 0.3975 in 2008 (n = 17; Q1–Q3 0.3405–0.4684; 95% CI 0.3405–0.4684) and 0.4603 in 2024 (n = 19; Q1–Q3 0.3200–0.5034; 95% CI 0.3642–0.5034). Intermediate values were 0.4144 in 2012 (n = 18), 0.4130 in 2015 (n = 19), 0.4202 in 2018 (n = 20), 0.4615 in 2020 (n = 20; 95% CI 0.3965–0.5154) and 0.4463 in 2023 (n = 20). Without the coverage restriction, the 2008 median was 0.4045 (n = 27) and the 2024 median was 0.4692 (n = 29).

Among the 15 countries with coverage of at least 0.90 in both 2008 and 2024 (Austria, Belgium, Bulgaria, Switzerland, Estonia, Spain, Finland, France, Ireland, Italy, Luxembourg, Malta, Netherlands, Poland and Portugal), the cross-country median was 0.3975 in 2008 and 0.4603 in 2024, the median within-country change was +0.0423 (95% CI −0.0348 to 0.0799), and 10 of 15 countries recorded an increase (proportion 0.6667; 95% CI 0.4667–0.8667). The paired interval includes zero, so the 2008-to-2024 difference is not established by this comparison.

In 2024, the lowest country shares were observed in Ireland (0.2417), Germany (0.2723) and Malta (0.2846), and the highest in Croatia (0.5710), Romania (0.6305) and Bulgaria (0.7612). The 2024 distribution was therefore spread over roughly a threefold range between the lowest and highest country shares.

Because countries contributed unequal numbers of years, the main sample was also summarised at country level (Table 5). The 297 country-years came from 26 countries, each contributing between 2 and 16 country-years (median 15.5 years); Belgium, Bulgaria, Switzerland, Estonia and Spain each contributed 16 years. The median of country means was 0.4318 (Q1–Q3 0.3319–0.5274) and the median of country medians was 0.4262 (Q1–Q3 0.3322–0.5195), both slightly above the pooled country-year median of 0.4151; the mean of country means was 0.4575, and country means ranged from 0.1030 (Latvia) to 0.9998 (Czechia, three country-years). The cluster bootstrap 95% CI for the pooled median, resampling the 26 countries, was 0.3418–0.4652.

Two external and distributional benchmarks are shown in Table 5. The EU27_2020 aggregate long-term share in 2024 was 0.4148 (coverage 0.9659), 0.0455 below the median of the 19 country shares; the EU27 aggregate had coverage of 0.9377–0.9735 during 2017–2024 and 0.6533–0.7000 during 2010–2016, below the 0.90 threshold in the earlier period. The year-equal-weight mean of the 16 non-2020 annual medians was 0.4226 (median 0.4137), with annual medians ranging from 0.3975 in 2008 to 0.4661 in 2021.

### 3.3 Coverage threshold sensitivity and the 2020 observation

Table 3 Panel A shows the coverage threshold sensitivity. Across thresholds from 0.60 to 0.99, the 2024 median long-term absence share ranged from 0.4603 to 0.4782, and the pooled median excluding 2020 ranged from 0.4151 to 0.4419; the direction of both the cross-country distribution and the pooled level was unchanged. The Spearman correlation between the coverage ratio and the long-term absence share across all 485 valid country-years was −0.0407, indicating no monotonic relation between coverage and the share. Removing all 9 break-flagged country-years from the main sample gave n = 288 and a pooled median of 0.4148, while the 2024 value was unchanged (19 countries, 0.4603).

In 2020, 29 country-years were valid, 28 of which carried a break flag. The median long-term absence share for all valid country-years in 2020 was 0.4706 (Q1–Q3 0.3266–0.5721), and for the 20 country-years with coverage of at least 0.90 it was 0.4615 (Q1–Q3 0.3065–0.5195). Excluding or including 2020 changed the pooled median by 0.0022 (0.4151 vs 0.4173); 2020 was excluded from the main series and is reported separately.

### 3.4 Sex and age differences

Table 4 Panel A shows the sex-stratified results. In 2008, the cross-country median share was 0.3722 among men (n = 16) and 0.3856 among women (n = 16); in 2024, it was 0.4692 among men (n = 20) and 0.4472 among women (n = 19). In 13 of the 17 years the cross-country median was higher among men, and in 4 years (2011, 2015, 2017 and 2018) it was higher among women. Across 305 country-year pairs in which both strata satisfied the coverage threshold, the median within-country male-minus-female difference was +0.0290, and men had the higher share in 242 pairs (79.34%); in 2024 the median paired difference among 19 pairs was +0.0254, with men higher in 14 pairs. Excluding 2020 left 287 pairs with a median difference of +0.0290 (230 positive), and removing all 26 break-flagged pairs left 279 pairs with a median difference of +0.0296.

Table 4 Panel B shows the age-stratified results. In 2024, median long-term absence shares rose monotonically with age, from 0.3182 in the 18–24-year group (n = 19) to 0.3838 (25–34 years, n = 19), 0.4553 (35–44 years, n = 19), 0.5033 (45–54 years, n = 19) and 0.5505 (55–64 years, n = 18). The same monotonic ordering was present in 2008 (0.2684 to 0.4868), in 2015 (0.2923 to 0.5277) and in each of the 17 years.

### 3.5 Duration composition in 2024

Among the 19 countries with coverage of at least 0.90 in 2024, the median shares of the seven duration bands were: 0.1287 for 4–6 days, 0.2632 for 7–13 days, 0.1449 for 14–20 days, 0.0979 for 21 days to 1 month, 0.2101 for 1–3 months, 0.0712 for 3–6 months and 0.0344 for 6 months or more or permanent incapacity (Table 4 Panel C). Because each band median is computed separately, the seven medians sum to 0.9504 and are not additive to 1, whereas each country-year's band shares sum to 1 by construction; the mean country long-term share in 2024 was 0.4493. The 7–13-day band accounted for the largest single share, and the four bands of at least 21 days combined accounted for the remaining long-term share.

### 3.6 Association with total injury incidence

Table 4 Panel D summarises the association between the long-term absence share and the standardised incidence rate of non-fatal accidents. The paired analysis included 316 country-years (country-years with coverage ≥0.90 and a non-missing `RT_SINC` value, including 20 in 2020). In each of the 17 years, the Spearman correlation was negative, ranging from −0.0158 in 2019 to −0.4677 in 2020; in 2024 it was −0.4105 (n = 19). Among 18 countries with at least eight paired years, the median country-specific Spearman correlation was −0.4246 (Q1–Q3 −0.6559 to 0.0182), and six countries had positive correlations (Switzerland, Denmark, Estonia, Ireland, Malta and Poland). Excluding 2020 (296 pairs), all 16 years remained negative (range −0.4509 to −0.0158), and the median of 16 country-specific correlations was −0.3784 with the same six countries positive. Removing all break-flagged pairs (n = 288) left the 2024 correlation at −0.4105 and the country-specific median at −0.3420.

Direct standardisation for age or sex did not materially change the cross-country ranking or the 2024 correlation. Age-standardised shares were available for 271 country-years (18 in 2024); their Spearman correlation with the crude shares was 0.9916, the 2024 median was 0.4518 compared with 0.4676 in the same country-years, and the 2024 correlation with the incidence rate was −0.4407 compared with −0.4510 on the same set. For sex, 287 country-years were standardisable (19 in 2024; Spearman with crude 0.9995; 2024 median 0.4603 in both). The country-specific correlation with incidence weakened after age standardisation, from −0.3214 to −0.1588 among the 15 countries with at least eight standardised years; the sex-standardised country-specific median was −0.4324 compared with −0.4353. These are descriptive ecological associations among published aggregates.

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the median long-term absence share after non-fatal occupational injuries was 0.4151 across 2008–2024 (coverage ≥0.90, excluding 2020) and 0.4603 in 2024, when country shares ranged from 0.2417 in Ireland to 0.7612 in Bulgaria. The 2024 cross-country median was higher than that in 2008, and among 15 countries with qualifying data in both years the median within-country change was +0.0423, with 10 countries rising; the paired bootstrap interval included zero. In most paired country-years the long-term share was higher among men, and the cross-country median rose monotonically with age in all 17 years. Within country-years across countries, the share was inversely correlated with the reported total incidence rate of non-fatal accidents, with a 2024 Spearman correlation of −0.4105.

The coverage analysis is central to the interpretation of these figures. Duration bands were available for a median of 99.0% of the `D_GE4` count across valid country-years, but coverage varied widely: 34.6% of valid country-years had coverage below 0.90 and ten countries fell below that level in 2024. A long-term absence share calculated from complete band reporting could differ from one calculated when short absences are disproportionately missing. Across thresholds from 0.60 to 0.99, however, the 2024 median varied only between 0.4603 and 0.4782 and the pooled median between 0.4151 and 0.4419, and the correlation between coverage and the long-term share was −0.0407. The main results therefore do not appear to be driven by the coverage threshold, although the exclusion of country-years with poor band coverage reduces the country set available in recent years. Country-level summaries gave medians of 0.4318 (country means) and 0.4262 (country medians), close to the pooled country-year median, and the cluster bootstrap interval was wider (0.3418–0.4652) than the country-year interval, reflecting the uneven country contributions.

The 2020 cross-section was separated from the main series because 28 of 29 valid country-years carried break-in-series flags, and almost all published values in 2020 were flagged. The 2020 median (0.4615 with coverage ≥0.90) was close to the 2021–2024 range and to the 2024 value, and including 2020 changed the pooled median by only 0.0022. Removing the 9 flagged country-years from the main sample changed the pooled median only from 0.4151 to 0.4148. The break flagged in 2020 should therefore be read as a change in the published series rather than as evidence of a substantive change in absence duration.

The national difference in long-term absence share was large, with 2024 country shares spanning roughly a threefold range. Part of this variation may reflect differences in injury severity and case mix, and national recording of absence duration may also contribute. Comparisons of ESAW and national statistics have documented differences in coverage and case definition [4], and studies of under-reporting have shown that reported non-fatal injury rates relate to reporting conditions as well as to underlying risk [5]. The inverse within-country correlation with total incidence rates, and the fact that standardisation for age or sex did not change the cross-country ranking, are consistent with differences in what national series include, such as a larger proportion of less severe, short-absence cases in some country-years, but the present data cannot test that explanation. The correlation varied across years (from −0.0158 to −0.4677) and countries (six of 18 had positive correlations), and after age standardisation the country-specific correlation weakened from −0.3214 to −0.1588, so the pattern should not be read as a stable within-country relationship.

Sex and age differences were consistent in direction across most years. Men had a median within-country long-term share 0.0290 higher than women across 305 paired country-years, although in four of the 17 years the cross-country median was slightly higher for women, and the 2024 median rose from 0.3182 in the youngest age group to 0.5505 in the oldest. Age differences in lost working days have also been reported in national data outside Europe [8], and reviews of return to work after occupational injury emphasise the multiplicity of worker, injury, workplace and compensation factors that shape disability duration [9]. The present aggregates cannot distinguish whether the older-worker and male excess reflects greater injury severity, different reporting of less severe cases, or differences in sick-leave and rehabilitation practices.

The findings extend a literature that has largely described injury counts, rates and their correlates rather than absence duration. European cross-country studies have focused on the level and determinants of accident rates [6,7], while reviews and economic analyses have addressed return to work and the cost of work injuries [9,10]. National occupational health studies have described sickness absence episodes and trends in long-term absence [11–13]. The present analysis provides a cross-country description of the duration structure recorded under a common European framework and shows how sensitive such descriptions are to band coverage and to the exclusion of a break year. It also shows that the level depends on how country-years are summarised and on the benchmark chosen: the pooled country-year median (0.4151) was lower than the median of country means (0.4318), the EU27_2020 aggregate in 2024 (0.4148) was below the 19-country median (0.4603), and the paired 2008-to-2024 interval included zero.

Several aspects of measurement limit what can be concluded. First, the ESAW duration categories refer to completed calendar days of absence after the accident and reflect national recording of absence, including the operation of sick-leave and compensation systems. They are not clinical measures of injury severity. Second, the activity coverage of `hsw_mi02` is restricted to NACE A–C–N and excludes mining and part of services, so the results cannot be generalised to the whole economy. Third, the coding reliability and validity of ESAW variables have been questioned [14], and unspecified or unknown counts were not imputed. Fourth, the data are published annual aggregates with 19–20 qualifying countries in recent years; bootstrap intervals were calculated, but no hypothesis tests of annual differences were performed and the annual samples are small. Fifth, the stratified sex and age results were calculated with stratum-specific coverage thresholds and are descriptive estimates. Sixth, country-level information on reporting-system quality, sick-leave regulation and compensation arrangements was not included, so differences attributed to recording practices remain an interpretation. Seventh, the analysis does not include injury type, industry or occupation, so the observed patterns cannot be attributed to a specific category of injury.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, injury severity or causal effects of national policies. The activity scope is restricted to NACE A–C–N, and only the seven band definitions published in `hsw_mi02` were available. Coverage of duration bands was incomplete in a substantial minority of country-years, and the main analysis excluded 2020 and country-years below the coverage threshold. The sex and age analyses used descriptive summaries without modelling, and standardisation for age or sex did not remove the possibility that reporting practices differ across countries. No information on reporting-system quality, compensation arrangements or injury characteristics was included. The analysis was not pre-registered, and STROBE reporting was followed where applicable [15].

### Conclusions

Across 31 European countries in 2008–2024, the recorded long-term absence share after non-fatal occupational injuries was around 0.42 on average and 0.46 in 2024, ranged more than threefold across countries, was higher among men and older workers in most years, and was inversely correlated with reported total injury incidence within country-years across countries. The distribution of absence duration depends on band coverage and on national recording practices, and cross-country comparisons of injury burden should report the coverage, standardisation and benchmark definitions on which duration-based indicators rest.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** [To be completed in submission version: publicly available aggregate Eurostat statistics; no individual-level data.]
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicators hsw_mi02 and hsw_mi01). Derived datasets (including the full country-year table, Table S1), analysis scripts and results will be deposited in a public repository.
- **Competing interests:** [To be completed.]
- **Funding:** [To be completed.]
- **Authors' contributions:** [To be completed.]
- **Acknowledgements:** [To be completed.]
- **Use of artificial intelligence or AI-assisted technologies:** [To be completed.]
- **Reporting guideline:** STROBE [15]; a STROBE checklist will accompany the submission.

---

## Tables

### Table 1. Sample construction, coverage of duration bands and data quality, Eurostat ESAW hsw_mi02, 31 countries, 2008–2024

| Item | Value |
|---|---|
| Potential country-years (31 countries × 17 years) | 527 |
| Country-years with any count reported | 516 |
| Valid country-years (seven duration bands sum > 0 and D_GE4 present) | 485 |
| Excluded country-years (all seven bands zero) | 31 (NO 11, DE 9, UK 5, HR 3, IS 3) |
| Coverage ratio, median (Q1–Q3) | 0.9901 (0.8606–1.0000) |
| Coverage ratio, range | 0.0217–1.0004 |
| Coverage ratio ≥0.80 / ≥0.90 / ≥0.95 | 79.59% / 65.36% / 56.49% |
| Coverage ratio >1.0 (rounding) | 1.44% (maximum 1.0004) |
| Countries below 0.90 coverage in 2024 | 10 (LV, CZ, IS, SE, SK, CY, HU, LT, SI, EL) |
| Country-years with break-in-series flag (b) | 40 (2020: 28; other years: 12) |
| Main sample (coverage ≥0.90, excluding 2020) | 297 country-years (26 countries) |
| Main-sample country-years with break flag (b) | 9 (2011: 1, 2013: 1, 2014: 3, 2017: 2, 2019: 1, 2022: 1) |

Coverage ratio = sum of the seven duration bands divided by `D_GE4`. Break flags by year: 2011 (2), 2013 (1), 2014 (4), 2017 (2), 2019 (1), 2020 (28), 2022 (1) and 2023 (1). Table S1 lists all 516 country-years with band counts, coverage ratio, long-term share, flags and exclusion status (main sample 297; coverage <0.90 159; 2020 20; 2020 and coverage <0.90 9; all bands zero 31).

### Table 2. Long-term absence share (≥21 days) after non-fatal occupational injuries, selected years and pooled, 2008–2024

| Sample / year | Countries, n | Median | Q1–Q3 | Bootstrap 95% CI |
|---|---|---|---|---|
| 2008 | 17 | 0.3975 | 0.3405–0.4684 | 0.3405–0.4684 |
| 2012 | 18 | 0.4144 | 0.2991–0.4666 | — |
| 2015 | 19 | 0.4130 | 0.3299–0.4605 | — |
| 2018 | 20 | 0.4202 | 0.3086–0.4745 | — |
| 2020 | 20 | 0.4615 | 0.3065–0.5195 | 0.3965–0.5154 |
| 2023 | 20 | 0.4463 | 0.3226–0.5164 | — |
| 2024 | 19 | 0.4603 | 0.3200–0.5034 | 0.3642–0.5034 |
| Pooled 2008–2024, excluding 2020 | 297 | 0.4151 | — | 0.4084–0.4305 |
| Pooled 2008–2024, including 2020 | 317 | 0.4173 | — | — |
| 2008, without coverage restriction | 27 | 0.4045 | 0.3405–0.5003 | — |
| 2024, without coverage restriction | 29 | 0.4692 | 0.3200–0.5572 | — |

Main rows use country-years with coverage ≥0.90; 2020 is reported separately and excluded from the pooled main value. Each country-year contributes one share, and the median is taken across country-years within a year (cross-country median). Bootstrap intervals are percentile intervals from 2,000 resamples of country-years (seed 20261223). Among 15 countries with coverage ≥0.90 in both 2008 and 2024, the median within-country change was +0.0423 (95% CI −0.0348 to 0.0799; paired bootstrap over countries) and 10 countries rose (proportion 0.6667, 95% CI 0.4667–0.8667). In 2024, the lowest country shares were Ireland 0.2417, Germany 0.2723 and Malta 0.2846; the highest were Croatia 0.5710, Romania 0.6305 and Bulgaria 0.7612.

### Table 3. Coverage threshold sensitivity and the 2020 observation

**Panel A. Median long-term absence share by coverage threshold**

| Coverage threshold | 2024, n | 2024 median | Pooled excluding 2020, n | Pooled excluding 2020, median |
|---|---|---|---|---|
| 0.60 | 27 | 0.4692 | 400 | 0.4419 |
| 0.70 | 24 | 0.4648 | 381 | 0.4381 |
| 0.75 | 23 | 0.4692 | 373 | 0.4369 |
| 0.80 | 23 | 0.4692 | 362 | 0.4313 |
| 0.85 | 20 | 0.4676 | 344 | 0.4260 |
| 0.90 | 19 | 0.4603 | 297 | 0.4151 |
| 0.95 | 16 | 0.4782 | 258 | 0.4237 |
| 0.98 | 16 | 0.4782 | 236 | 0.4326 |
| 0.99 | 16 | 0.4782 | 229 | 0.4369 |

**Panel B. 2020 observations**

| Sample in 2020 | Countries, n | Median | Q1–Q3 |
|---|---|---|---|
| All valid country-years | 29 | 0.4706 | 0.3266–0.5721 |
| Coverage ≥0.90 | 20 | 0.4615 | 0.3065–0.5195 |

All rows in Panel A exclude 2020 from the pooled column and retain break-flagged country-years. Across all 485 valid country-years, the Spearman correlation between the coverage ratio and the long-term absence share was −0.0407. Break-in-series flags were present in 28 of the 29 valid 2020 country-years. Removing all 9 flagged country-years from the main sample gave n = 288 and a pooled median of 0.4148, with the 2024 value unchanged (19 countries, 0.4603).

### Table 4. Sex and age differences, duration composition and association with total incidence rate

**Panel A. Long-term absence share by sex, 2008 and 2024**

| Year | Men, n | Men median | Women, n | Women median |
|---|---|---|---|---|
| 2008 | 16 | 0.3722 | 16 | 0.3856 |
| 2024 | 20 | 0.4692 | 19 | 0.4472 |

In 13 of 17 years the cross-country median was higher among men; in 2011, 2015, 2017 and 2018 it was higher among women. Paired within-country male-minus-female difference (both strata coverage ≥0.90): 305 country-year pairs (26 break-flagged, 18 in 2020), median +0.0290, 242 pairs with men higher (79.34%); excluding 2020: 287 pairs, median +0.0290, 230 positive; excluding all break-flagged pairs: 279 pairs, median +0.0296; 2024: 19 pairs, median +0.0254, men higher in 14.

**Panel B. Long-term absence share by age group**

| Age group | 2008 median (n) | 2015 median (n) | 2024 median (n) |
|---|---|---|---|
| 18–24 years | 0.2684 (16) | 0.2923 (19) | 0.3182 (19) |
| 25–34 years | 0.3506 (17) | 0.3666 (20) | 0.3838 (19) |
| 35–44 years | 0.3962 (17) | 0.4358 (19) | 0.4553 (19) |
| 45–54 years | 0.4316 (15) | 0.4722 (19) | 0.5033 (19) |
| 55–64 years | 0.4868 (15) | 0.5277 (19) | 0.5505 (18) |

The cross-country median increased monotonically with age in each of the 17 years.

**Panel C. Seven duration-band shares, 2024 (coverage ≥0.90, n = 19)**

| Duration band | Median share |
|---|---|
| 4–6 days | 0.1287 |
| 7–13 days | 0.2632 |
| 14–20 days | 0.1449 |
| 21 days to 1 month | 0.0979 |
| 1–3 months | 0.2101 |
| 3–6 months | 0.0712 |
| 6 months or more or permanent incapacity | 0.0344 |

Medians are computed separately for each band and are not additive to 1 (sum 0.9504); country-level band shares sum to 1 by construction. The mean country long-term share in 2024 was 0.4493.

**Panel D. Association with the standardised non-fatal injury incidence rate (hsw_mi01, D_GE4, RT_SINC)**

| Analysis | Value |
|---|---|
| Paired country-years (coverage ≥0.90, RT_SINC available) | 316 (includes 2020: 20; excludes PT 2008; 28 break-flagged) |
| Annual Spearman correlations | 17 of 17 negative, range −0.0158 (2019) to −0.4677 (2020) |
| 2024 Spearman correlation | −0.4105 (n = 19) |
| Country-specific correlations (≥8 paired years), median (Q1–Q3) | −0.4246 (−0.6559 to 0.0182), 18 countries |
| Countries with positive correlation | 6 (CH, DK, EE, IE, MT, PL) |
| Excluding 2020 | 296 pairs; 16 of 16 years negative, range −0.4509 to −0.0158; 16 countries, median −0.3784; same 6 positive |
| Excluding all break-flagged pairs | 288 pairs; 2024 −0.4105 (n = 19); 16 countries, median −0.3420 |
| Age-standardised shares | 271 country-years (18 in 2024); Spearman with crude 0.9916; 2024 correlation −0.4407 vs crude same-set −0.4510 (n = 18); country-specific median −0.1588 vs crude same-set −0.3214 (15 countries) |
| Sex-standardised shares | 287 country-years (19 in 2024); Spearman with crude 0.9995; 2024 correlation −0.4018 vs crude same-set −0.4105 (n = 19); country-specific median −0.4324 vs crude same-set −0.4353 (15 countries) |

In Panel D, correlations are ecological associations between the long-term absence share and the standardised incidence rate of non-fatal accidents, calculated across countries within each year or across years within each country; they are descriptive and do not indicate individual-level relationships.

### Table 5. Alternative country-level summarisation and benchmark comparisons

**Panel A. Country-level summarisation of the main sample (297 country-years, 26 countries)**

| Summary | Value |
|---|---|
| Pooled country-year median | 0.4151 |
| Median of country means (Q1–Q3) | 0.4318 (0.3319–0.5274) |
| Median of country medians (Q1–Q3) | 0.4262 (0.3322–0.5195) |
| Mean of country means | 0.4575 |
| Country years contributed, range (median) | 2–16 (15.5) |
| Country mean, minimum–maximum | 0.1030 (LV) – 0.9998 (CZ, 3 country-years) |
| Cluster bootstrap 95% CI for pooled median (26 countries) | 0.3418–0.4652 |

**Panel B. Benchmarks**

| Benchmark | Value |
|---|---|
| 19-country (coverage ≥0.90) median, 2024 | 0.4603 |
| EU27_2020 aggregate, 2024 (coverage 0.9659) | 0.4148 |
| EU27_2020 aggregate coverage, 2017–2024 | 0.9377–0.9735 |
| EU27_2020 aggregate coverage, 2010–2016 | 0.6533–0.7000 |
| Year-equal-weight mean of 16 non-2020 annual medians | 0.4226 |
| Year-equal-weight median of 16 non-2020 annual medians | 0.4137 |
| Range of the 16 annual medians | 0.3975 (2008) – 0.4661 (2021) |

The EU27_2020 aggregate was available only from 2010 and is shown for comparison; its coverage was below 0.90 before 2017. The difference between the 19-country 2024 median (0.4603) and the EU27_2020 2024 aggregate (0.4148) was 0.0455.

### Figure legends

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_mi02 country-years for 31 countries, 2008–2024 (516 country-years with any count), 485 valid country-years with a duration distribution, coverage ≥0.90 selection, exclusion of 2020, and the 297 country-years in the main sample.
- **Figure 2.** Annual median long-term absence share (≥21 days) with interquartile range and number of countries, 2008–2024, for country-years with coverage ≥0.90; 2020 is shown separately.
- **Figure 3.** Long-term absence share by country in 2024 (coverage ≥0.90, n = 19), ordered by the 2024 country share, with the seven duration-band composition.
- **Figure 4.** Long-term absence share by sex and age group in 2008, 2015 and 2024, and scatter plot of the long-term absence share against the standardised non-fatal injury incidence rate in 2024 (Spearman −0.4105, n = 19).

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82. DOI: 10.5271/sjweh.4132.
2. Eurostat. Accidents at work by days lost, sex and age (NACE Rev. 2 activity A, C-N) (hsw_mi02), DOI 10.2908/HSW_MI02, and Accidents at work by sex, age and severity (NACE Rev. 2 activity A, C-N), standardised incidence rate (hsw_mi01) [online database]. https://ec.europa.eu/eurostat/databrowser/ (accessed December 23, 2026).
3. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
4. Merisalu E, Leppälä J, Jakob M, Rautiainen RH (2019) Variation in Eurostat and national statistics of accidents in agriculture. Agronomy Research. DOI: 10.15159/ar.19.190.
5. Lim SS, Yoon JH, Rhie J, Bae SW, Kim J, Won JU (2018) The relationship between free press and under-reporting of non-fatal occupational injuries with data from representative national indicators, 2015: focusing on the lethality rate of occupational injuries among 39 countries. Int J Environ Res Public Health **15**, 2856. DOI: 10.3390/ijerph15122856.
6. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946. DOI: 10.1080/00036846.2023.2203458.
7. Coelho DA (2020) Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost **62**(3). DOI: 10.31306/s.62.3.5.
8. Bravo G, Castellucci HI, Lavallière M, Arezes PMFM, Martínez M, Duarte G (2022) The influence of age on fatal work accidents and lost days in Chile between 2015 and 2019. Safety Science **147**, 105599. DOI: 10.1016/j.ssci.2021.105599.
9. Krause N, Frank JW, Dasinger LK, Sullivan TJ, Sinclair SJ (2001) Determinants of duration of disability and return-to-work after work-related injury and illness: challenges for future research. Am J Ind Med **40**, 464–484. DOI: 10.1002/ajim.1116.
10. Tompa E, Mofidi A, van den Heuvel S, van Bree T, Michaelsen F, Jung Y, Porsch L, van Emmerik M (2021) Economic burden of work injuries and diseases: a framework and application in five European Union countries. BMC Public Health **21**, 49. DOI: 10.1186/s12889-020-10050-7.
11. Endo M, Haruyama Y, Mitsui K, Muto G, Nishiura C, Kuwahara K, Wada H, Tanigawa T (2019) Durations of first and second periods of depression-induced sick leave among Japanese employees: the Japan sickness absence and return to work (J-SAR) study. Ind Health **57**, 22–28. DOI: 10.2486/indhealth.2018-0023.
12. Iwasaki S, Deguchi Y, Hirota T, Shirahama Y, Nakamichi Y, Okawa Y, Uesaka Y, Inoue K (2022) Ten-year trends in long-term sickness absence among Japanese public servants: 2009–2018. Ind Health **61**, 68–77. DOI: 10.2486/indhealth.2021-0169.
13. Nose S, Sekine M, Tatsuse T, Yamada M (2021) Work and family characteristics as socioeconomic determinants in long sickness absence: the Japanese civil servants study. Ind Health **60**, 164–175. DOI: 10.2486/indhealth.2020-0234.
14. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science **79**, 72–79. DOI: 10.1016/j.ssci.2015.05.005.
15. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457. DOI: 10.1016/S0140-6736(07)61602-X.
