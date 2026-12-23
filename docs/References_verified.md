# 参考文献核验 · 阶段3-Eurostat缺勤时长 Manuscript_draft_v0.1

> 核验日期：2026-12-23 ｜ 工具：`reference_verify`（14 条带 DOI 文献全部 VERIFIED，0 CHECK，0 NOT FOUND）＋ `paper_get`（题名、作者）＋ Crossref API（卷期页）＋ Eurostat 官方数据库（1 条，JSON-stat API 缓存）
> 结果：15 条参考文献中 14 条经 `reference_verify` 核验 VERIFIED（含 3 条 Industrial Health 本刊自引），1 条 Eurostat 官方数据库为数据源页面。

| # | 文献 | DOI / 链接 | 核验 |
|---|---|---|---|
| 1 | Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health 50, 73–82. | 10.5271/sjweh.4132 | VERIFIED |
| 2 | Eurostat. Accidents at work by days lost, sex and age (NACE Rev. 2 activity A, C-N) (hsw_mi02), DOI 10.2908/HSW_MI02, and Accidents at work by sex, age and severity (NACE Rev. 2 activity A, C-N), standardised incidence rate (hsw_mi01) [online database]. Accessed December 23, 2026. | https://ec.europa.eu/eurostat/databrowser/ | 官方数据源（JSON-stat API 缓存，hsw_mi02 参考元数据 updated 2026-09-25） |
| 3 | European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. | 10.2785/40882 | VERIFIED（record 首作者 European Commission. Eurostat.） |
| 4 | Merisalu E, Leppälä J, Jakob M, Rautiainen RH (2019) Variation in Eurostat and national statistics of accidents in agriculture. Agronomy Research. | 10.15159/ar.19.190 | VERIFIED（DataCite 记录无卷页，按无卷页格式引用） |
| 5 | Lim SS, Yoon JH, Rhie J, Bae SW, Kim J, Won JU (2018) The relationship between free press and under-reporting of non-fatal occupational injuries with data from representative national indicators, 2015: focusing on the lethality rate of occupational injuries among 39 countries. Int J Environ Res Public Health 15, 2856. | 10.3390/ijerph15122856 | VERIFIED |
| 6 | Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics 56, 2931–2946. | 10.1080/00036846.2023.2203458 | VERIFIED（Crossref 年份 2023，第 56 卷） |
| 7 | Coelho DA (2020) Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost 62(3). | 10.31306/s.62.3.5 | VERIFIED |
| 8 | Bravo G, Castellucci HI, Lavallière M, Arezes PMFM, Martínez M, Duarte G (2022) The influence of age on fatal work accidents and lost days in Chile between 2015 and 2019. Safety Science 147, 105599. | 10.1016/j.ssci.2021.105599 | VERIFIED（Crossref 卷 147、文章号 105599、2022-03） |
| 9 | Krause N, Frank JW, Dasinger LK, Sullivan TJ, Sinclair SJ (2001) Determinants of duration of disability and return-to-work after work-related injury and illness: challenges for future research. Am J Ind Med 40, 464–484. | 10.1002/ajim.1116 | VERIFIED |
| 10 | Tompa E, Mofidi A, van den Heuvel S, van Bree T, Michaelsen F, Jung Y, Porsch L, van Emmerik M (2021) Economic burden of work injuries and diseases: a framework and application in five European Union countries. BMC Public Health 21, 49. | 10.1186/s12889-020-10050-7 | VERIFIED（Crossref 卷 21、文章号 49） |
| 11 | Endo M, Haruyama Y, Mitsui K, Muto G, Nishiura C, Kuwahara K, Wada H, Tanigawa T (2019) Durations of first and second periods of depression-induced sick leave among Japanese employees: the Japan sickness absence and return to work (J-SAR) study. Ind Health 57, 22–28. | 10.2486/indhealth.2018-0023 | VERIFIED · **Industrial Health 自引 1**（Crossref 卷 57、页 22–28、2019） |
| 12 | Iwasaki S, Deguchi Y, Hirota T, Shirahama Y, Nakamichi Y, Okawa Y, Uesaka Y, Inoue K (2022) Ten-year trends in long-term sickness absence among Japanese public servants: 2009–2018. Ind Health 61, 68–77. | 10.2486/indhealth.2021-0169 | VERIFIED · **Industrial Health 自引 2**（Crossref 卷 61、页 68–77、issued 2022-04-04） |
| 13 | Nose S, Sekine M, Tatsuse T, Yamada M (2021) Work and family characteristics as socioeconomic determinants in long sickness absence: the Japanese civil servants study. Ind Health 60, 164–175. | 10.2486/indhealth.2020-0234 | VERIFIED · **Industrial Health 自引 3**（Crossref 卷 60 期 2、页 164–175、issued 2021-10-15） |
| 14 | Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science 79, 72–79. | 10.1016/j.ssci.2015.05.005 | VERIFIED |
| 15 | von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet 370, 1453–1457. | 10.1016/S0140-6736(07)61602-X | VERIFIED |

## 本刊自引检查（全局第 20 条）

- 拟投 Industrial Health，自引 3 条（编号 11、12、13），均为 Industrial Health 2019–2022 年真实文章，经 `reference_verify`、`paper_get` 与 Crossref 核实：≥2 且 ≤3，满足。
- 三条均与缺勤时长主题直接相关：抑郁所致病假首末次时长（#11）、日本公务员长期病假十年趋势与时长（#12）、长时间病假的 SES 决定因素（#13），对应本研究的核心结局（缺勤时长与长期缺勤）。
- 正文引用与文献编号一一对应：首次出现顺序 1–15 与编号一致（`check_numbers_v01.py` 断言通过，15 条引文首现连续）。

## 核验说明

- `reference_verify` 14 条全部 VERIFIED，0 CHECK，0 NOT FOUND；卷期页按 Crossref API 记录补全与更正（Endo 2019 57:22–28；Iwasaki 2022 61:68–77；Nose 2021 60:164–175；Bravo 2022 Safety Science 147:105599；Tompa 2021 BMC Public Health 21:49）。
- 「阶段 1 查新」曾记录 Sampere 2011 JOEM，本轮检索未命中唯一记录（检索到 Sampere 2012 Occup Med 条目），未纳入参考文献表，改用已核实 DOI 的 Krause 2001 综述、Endo/Iwasaki/Nose 三条 Industrial Health 文章与 Bravo 2022。
- 正式查新阶段的 Coelho 2020、Castaldo 2023、Bravo 2022、Krause 2001、Tompa 2021 五条 DOI 本轮随整表重新核验，全部 VERIFIED。
