# -*- coding: utf-8 -*-
"""Validate key numbers, wording fixes and citation order in Manuscript_draft_v0.2.md
against results_stage2.json and results_v02_revision.json."""
import csv
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
S2 = json.loads((BASE.parent / "阶段2-Eurostat缺勤时长" / "results_stage2.json").read_text(encoding="utf-8"))
R = S2["results"]
REV = json.loads((BASE / "results_v02_revision.json").read_text(encoding="utf-8"))
TXT = (BASE / "Manuscript_draft_v0.2.md").read_text(encoding="utf-8")
PANEL = list(csv.DictReader(open(BASE / "Table_S1_country_year_full.csv", encoding="utf-8")))

fails = []


def close(a, b, tol=0.0005):
    return abs(float(a) - float(b)) <= tol


# --- Abstract word count (<= 200) ---
m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Key words", TXT, re.S)
abstract = m.group(1)
n_words = len(abstract.split())
print("abstract words:", n_words)
if n_words > 200:
    fails.append(f"abstract too long: {n_words}")

# --- Panel construction ---
if S2["panel_rows"] != 516 or S2["valid_rows"] != 485 or S2["countries"] != 31:
    fails.append("stage2 panel/valid/countries mismatch")
if not S2["assertions"]["all_pass"]:
    fails.append("stage2 assertions not all_pass")
if not REV["assertions"]["all_pass"]:
    fails.append("v02 assertions not all_pass")

# --- main sample countries / coverage-below-90% ---
main_rows = [r for r in PANEL if r["in_main_sample"] == "1"]
main_geos = {r["geo"] for r in main_rows}
if len(main_rows) != 297 or len(main_geos) != 26:
    fails.append(f"main sample rows/geos = {len(main_rows)}/{len(main_geos)} != 297/26")
if "297 country-years from 26 countries" not in TXT:
    fails.append("draft missing '297 country-years from 26 countries'")
_below90 = round((1 - R["coverage"]["frac_ge_0.90"]) * 100, 1)
if abs(_below90 - 34.6) > 1e-9:
    fails.append(f"below-0.90 share = {_below90} != 34.6")
if "34.6% of valid country-years had coverage below 0.90" not in TXT:
    fails.append("draft missing '34.6% ... coverage below 0.90'")

# --- Table S1 status counts ---
status = {}
for r in PANEL:
    status[r["sample_status"]] = status.get(r["sample_status"], 0) + 1
for k, v in {"main_sample": 297, "excluded_coverage_lt_0.90": 159, "excluded_2020": 20,
             "excluded_2020_and_coverage_lt_0.90": 9, "excluded_all_bands_zero": 31}.items():
    if status.get(k) != v:
        fails.append(f"Table S1 status {k} = {status.get(k)} != {v}")
if REV["table_s1"]["rows"] != 516 or len(PANEL) != 516:
    fails.append(f"Table S1 rows = {len(PANEL)} != 516")
for phrase in ["297 contributed to the main sample", "159 were excluded for coverage below 0.90",
               "20 for 2020", "9 for both", "31 because all bands were zero"]:
    if phrase not in TXT:
        fails.append(f"draft missing Table S1 phrase: {phrase}")

# --- Coverage ---
cov = R["coverage"]
for name, stated in [
    ("n_valid", 485), ("median", 0.9901), ("q1", 0.8606), ("q3", 1.0000),
    ("min", 0.0217), ("max", 1.0004),
    ("frac_ge_0.80", 0.7959), ("frac_ge_0.90", 0.6536), ("frac_ge_0.95", 0.5649),
]:
    if not close(cov[name], stated, 0.00015):
        fails.append(f"coverage.{name}: src={cov[name]} vs draft={stated}")

# --- Table 2 selected years ---
year_checks = [
    (2008, 17, 0.3975, 0.3405, 0.4684),
    (2012, 18, 0.4144, 0.2991, 0.4666),
    (2015, 19, 0.4130, 0.3299, 0.4605),
    (2018, 20, 0.4202, 0.3086, 0.4745),
    (2020, 20, 0.4615, 0.3065, 0.5195),
    (2023, 20, 0.4463, 0.3226, 0.5164),
    (2024, 19, 0.4603, 0.3200, 0.5034),
]
for yr, n, med, q1, q3 in year_checks:
    rec = next(x for x in R["by_year"] if x["year"] == yr)["cov90"]
    if not (rec["n"] == n and close(rec["median"], med) and close(rec["q1"], q1) and close(rec["q3"], q3)):
        fails.append(f"year {yr} cov90 mismatch: {rec} vs {n},{med},{q1},{q3}")

for yr, n, med, q1, q3 in [(2008, 27, 0.4045, 0.3405, 0.5003), (2024, 29, 0.4692, 0.3200, 0.5572)]:
    rec = next(x for x in R["by_year"] if x["year"] == yr)["all"]
    if not (rec["n"] == n and close(rec["median"], med) and close(rec["q1"], q1) and close(rec["q3"], q3)):
        fails.append(f"year {yr} all mismatch: {rec}")

# --- pooled ---
pm = R["pooled_main"]
if not (pm["ex2020_cov90"]["n"] == 297 and close(pm["ex2020_cov90"]["median"], 0.4151)):
    fails.append(f"pooled ex2020 mismatch: {pm['ex2020_cov90']}")
if not (pm["incl2020_cov90"]["n"] == 317 and close(pm["incl2020_cov90"]["median"], 0.4173)):
    fails.append(f"pooled incl2020 mismatch: {pm['incl2020_cov90']}")
if not close(round(pm["incl2020_cov90"]["median"] - pm["ex2020_cov90"]["median"], 4), 0.0022, 0.0001):
    fails.append("pooled difference != 0.0022")

# --- flag b ---
fb = R["flag_b_country_years"]
if sum(fb.values()) != 40 or fb.get("2020") != 28:
    fails.append(f"flag_b mismatch: {fb}")
fh = REV["flag_handling"]
if fh["main_297_b_count"] != 9 or fh["main_297_b_by_year"] != {"2011": 1, "2013": 1, "2014": 3, "2017": 2, "2019": 1, "2022": 1}:
    fails.append(f"main b flags mismatch: {fh['main_297_b_count']} / {fh['main_297_b_by_year']}")
if fh["main_ex_b"]["n"] != 288 or not close(fh["main_ex_b"]["median"], 0.4148):
    fails.append(f"main ex-b mismatch: {fh['main_ex_b']}")
if not (fh["pairs_316_b_count"] == 28 and fh["pairs_ex_b"]["n"] == 288
        and close(fh["pairs_ex_b"]["spearman_2024"], -0.4105) and close(fh["pairs_ex_b"]["per_country_ge8y_median"], -0.342)):
    fails.append(f"pairs ex-b mismatch: {fh['pairs_ex_b']}")
if not (fh["pairs_ex2020"]["n"] == 296 and fh["pairs_ex2020"]["per_country_ge8y_n"] == 16
        and close(fh["pairs_ex2020"]["per_country_ge8y_median"], -0.3784)):
    fails.append(f"pairs ex2020 mismatch: {fh['pairs_ex2020']}")
for phrase in ["n = 288", "0.4148", "−0.3420", "279 pairs", "0.0296"]:
    if phrase not in TXT:
        fails.append(f"draft missing flag-sensitivity phrase: {phrase}")

# --- threshold sensitivity ---
th = R["threshold_sensitivity"]
for key, (n24, m24, npool, mpool) in {
    "0.6": (27, 0.4692, 400, 0.4419),
    "0.7": (24, 0.4648, 381, 0.4381),
    "0.75": (23, 0.4692, 373, 0.4369),
    "0.8": (23, 0.4692, 362, 0.4313),
    "0.85": (20, 0.4676, 344, 0.4260),
    "0.9": (19, 0.4603, 297, 0.4151),
    "0.95": (16, 0.4782, 258, 0.4237),
    "0.98": (16, 0.4782, 236, 0.4326),
    "0.99": (16, 0.4782, 229, 0.4369),
}.items():
    rec = th[key]
    if not (rec["y2024"]["n"] == n24 and close(rec["y2024"]["median"], m24)
            and rec["pooled_ex2020"]["n"] == npool and close(rec["pooled_ex2020"]["median"], mpool)):
        fails.append(f"threshold {key} mismatch: {rec}")
if not close(R["coverage_vs_long21_spearman"], -0.0407, 0.0001):
    fails.append(f"coverage spearman mismatch: {R['coverage_vs_long21_spearman']}")

# --- 2020 ---
y20 = R["year2020"]
if not (y20["n_all"] == 29 and y20["n_cov90"] == 20
        and close(y20["median_all"]["median"], 0.4706) and close(y20["median_all"]["q1"], 0.3266)
        and close(y20["median_all"]["q3"], 0.5721) and close(y20["median_cov90"]["median"], 0.4615)
        and close(y20["median_cov90"]["q1"], 0.3065) and close(y20["median_cov90"]["q3"], 0.5195)
        and y20["b_flagged_country_years_all"] == 28):
    fails.append(f"year2020 mismatch: {y20}")

# --- paired 2008/2024 ---
p = R["paired_2008_2024_cov90"]
if not (p["n"] == 15 and close(p["delta_median"], 0.0423) and p["n_positive"] == 10
        and close(p["median_2008"], 0.3975) and close(p["median_2024"], 0.4603)):
    fails.append(f"paired 2008/2024 mismatch: {p}")

# --- 2024 extremes ---
p2024 = {r["geo"]: float(r["long21_share"]) for r in PANEL
         if r["year"] == "2024" and r["sample_status"] == "main_sample"}
if len(p2024) != 19:
    fails.append(f"2024 main sample n={len(p2024)} != 19")
for geo, stated in [("IE", 0.2417), ("DE", 0.2723), ("MT", 0.2846), ("HR", 0.5710), ("RO", 0.6305), ("BG", 0.7612)]:
    if geo not in p2024 or not close(p2024[geo], stated, 0.00015):
        fails.append(f"2024 {geo} mismatch: {p2024.get(geo)} vs {stated}")
if sorted(p2024, key=p2024.get)[:3] != ["IE", "DE", "MT"] or sorted(p2024, key=p2024.get)[-3:] != ["HR", "RO", "BG"]:
    fails.append(f"2024 extremes order mismatch: {sorted(p2024, key=p2024.get)}")

# --- strata sex ---
sx = R["strata_sex"]
for yr, side, n, med in [(2008, "M", 16, 0.3722), (2008, "F", 16, 0.3856), (2024, "M", 20, 0.4692), (2024, "F", 19, 0.4472)]:
    rec = sx["by_year"][str(yr)][side]
    if not (rec["n"] == n and close(rec["median"], med)):
        fails.append(f"sex {yr} {side} mismatch: {rec}")
if not (sx["mf_paired_n"] == 305 and close(sx["mf_paired_median_diff"], 0.0290)
        and sx["mf_paired_positive"] == 242 and sx["mf_paired_2024_n"] == 19
        and close(sx["mf_paired_2024_median_diff"], 0.0254)):
    fails.append(f"sex paired mismatch: {sx}")
sw = REV["sex_wording"]
if not (len(sw["years_male_median_higher"]) == 13 and sw["years_female_median_higher"] == ["2011", "2015", "2017", "2018"]
        and sw["paired_n"] == 305 and sw["paired_positive"] == 242 and close(sw["paired_positive_share"], 0.7934)
        and sw["paired_positive_by_year"]["2024"] == 14 and sw["paired_n_by_year"]["2024"] == 19):
    fails.append(f"sex wording mismatch: {sw}")
if "242 of 305" not in TXT or "79.34%" not in TXT:
    fails.append("draft missing sex wording numbers")

# --- strata age ---
sa = R["strata_age"]
for grp, n24, m24 in [("Y18-24", 19, 0.3182), ("Y25-34", 19, 0.3838), ("Y35-44", 19, 0.4553),
                      ("Y45-54", 19, 0.5033), ("Y55-64", 18, 0.5505)]:
    rec = sa["by_age_2024"][grp]
    if not (rec["n"] == n24 and close(rec["median"], m24)):
        fails.append(f"age 2024 {grp} mismatch: {rec}")
for yr, grp, med in [("2008", "Y18-24", 0.2684), ("2008", "Y55-64", 0.4868),
                     ("2015", "Y18-24", 0.2923), ("2015", "Y55-64", 0.5277)]:
    rec = sa["by_year_sel"][yr][grp]
    if not close(rec["median"], med):
        fails.append(f"age {yr} {grp} mismatch: {rec}")
if len(REV["age_wording"]["monotonic_increasing_years"]) != 17:
    fails.append("age monotonic years != 17")

# --- segment shares 2024 & Panel C note ---
seg = R["y2024_cov90_segment_medians"]
for k, stated in [("D4-6", 0.1287), ("D7-13", 0.2632), ("D14-20", 0.1449), ("D21-M1", 0.0979),
                  ("M1-3", 0.2101), ("M3-6", 0.0712), ("D_GE183_PI", 0.0344)]:
    if not close(seg[k], stated, 0.0001):
        fails.append(f"segment {k} mismatch: {seg[k]} vs {stated}")
pc = REV["table4_panelC"]
if not (close(pc["sum_of_band_medians"], 0.9504) and close(pc["mean_country_long21_share_2024"], 0.4493)):
    fails.append(f"panelC sums mismatch: {pc}")
if "sum 0.9504" not in TXT or "not additive to 1" not in TXT:
    fails.append("draft missing Panel C note")

# --- paired total rate ---
pt = R["paired_total_rate"]
if pt["n_pairs"] != 316:
    fails.append(f"paired_total_rate n_pairs: {pt['n_pairs']}")
if len(pt["annual"]) != 17 or not all(v["spearman"] < 0 for v in pt["annual"].values()):
    fails.append("annual Spearman not all negative / not 17")
if not close(min(v["spearman"] for v in pt["annual"].values()), -0.4677):
    fails.append("min annual spearman != -0.4677")
if not close(max(v["spearman"] for v in pt["annual"].values()), -0.0158):
    fails.append("max annual spearman != -0.0158")
if not (pt["annual"]["2024"]["n"] == 19 and close(pt["annual"]["2024"]["spearman"], -0.4105)):
    fails.append(f"2024 spearman mismatch: {pt['annual']['2024']}")
if not (close(pt["per_country_ge8y_median"], -0.4246) and len(pt["per_country_ge8y"]) == 18):
    fails.append(f"per-country median/n mismatch: {pt['per_country_ge8y_median']}, n={len(pt['per_country_ge8y'])}")
if pt["per_country_ge8y_q1q3"] != [-0.6559, 0.0182]:
    fails.append(f"q1q3 mismatch: {pt['per_country_ge8y_q1q3']}")
pos = sorted(k for k, v in pt["per_country_ge8y"].items() if v > 0)
if pos != ["CH", "DK", "EE", "IE", "MT", "PL"]:
    fails.append(f"positive countries mismatch: {pos}")

# --- v0.2 paired sample definition ---
sd = REV["sample_definition"]
if not (sd["valid_country_years"] == 485 and sd["cov90_incl2020"] == 317 and sd["cov90_with_rt_sinc"] == 316
        and sd["pairs_2020"] == 20 and sd["pairs_ex2020"] == 296
        and sd["missing_rate_in_cov90"] == [["PT", 2008]]):
    fails.append(f"sample_definition mismatch: {sd}")
if not (close(sd["annual_ex2020_16_range"][0], -0.4509) and close(sd["annual_ex2020_16_range"][1], -0.0158)):
    fails.append(f"annual ex2020 range mismatch: {sd['annual_ex2020_16_range']}")

# --- bootstrap ---
bs = REV["bootstrap"]
for key, point, lo, hi in [
    ("pooled_main_median", 0.4151, 0.4084, 0.4305),
    ("y2024_median", 0.4603, 0.3642, 0.5034),
    ("y2008_median", 0.3975, 0.3405, 0.4684),
    ("y2020_median_cov90", 0.4615, 0.3965, 0.5154),
    ("paired_2008_2024_delta", 0.0423, -0.0348, 0.0799),
]:
    rec = bs[key]
    if not (close(rec["point"], point) and close(rec["ci_low"], lo) and close(rec["ci_high"], hi)):
        fails.append(f"bootstrap {key} mismatch: {rec}")
if not (bs["paired_2008_2024_delta"]["n_positive"] == 10
        and close(bs["paired_2008_2024_delta"]["prop_positive"], 0.6667)
        and close(bs["paired_2008_2024_delta"]["prop_positive_ci_low"], 0.4667)
        and close(bs["paired_2008_2024_delta"]["prop_positive_ci_high"], 0.8667)):
    fails.append("paired positive proportion/CI mismatch")
for phrase in ["0.4084–0.4305", "0.3642–0.5034", "0.3965–0.5154", "−0.0348 to 0.0799", "0.4667–0.8667"]:
    if phrase not in TXT:
        fails.append(f"draft missing bootstrap phrase: {phrase}")

# --- country level ---
cl = REV["country_level"]
if not (cl["n_countries"] == 26 and cl["years_per_country_min_median_max"] == [2, 15.5, 16]
        and close(cl["median_of_country_means"], 0.4318) and close(cl["median_of_country_medians"], 0.4262)
        and close(cl["mean_of_country_means"], 0.4575)
        and close(cl["country_mean_min_max"][0], 0.103) and close(cl["country_mean_min_max"][1], 0.9998)
        and cl["country_mean_min_geo"] == "LV" and cl["country_mean_max_geo"] == "CZ"
        and close(cl["cluster_bootstrap_pooled_median"]["ci_low"], 0.3418)
        and close(cl["cluster_bootstrap_pooled_median"]["ci_high"], 0.4652)):
    fails.append(f"country_level mismatch: {cl['median_of_country_means']}...")
if cl["per_country"]["CZ"]["n_years"] != 3:
    fails.append(f"CZ n_years = {cl['per_country']['CZ']['n_years']} != 3")
for phrase in ["0.4318", "0.4262", "0.4575", "0.3418–0.4652", "0.1030", "0.9998"]:
    if phrase not in TXT:
        fails.append(f"draft missing country-level phrase: {phrase}")

# --- standardisation ---
st = REV["standardisation"]
age = st["age_standardised"]
sex = st["sex_standardised"]
if not (age["n_country_years"] == 271 and age["n_2024"] == 18
        and close(age["median_2024_standardised"], 0.4518) and close(age["median_2024_crude_same_set"], 0.4676)
        and close(age["median_pooled_standardised"], 0.4259) and close(age["median_pooled_crude_same_set"], 0.42)
        and close(age["spearman_crude_vs_standardised"], 0.9916)
        and close(age["spearman_2024_standardised_vs_rate"], -0.4407)
        and close(age["spearman_2024_crude_same_set_vs_rate"], -0.451)
        and age["n_2024_with_rate"] == 18 and age["per_country_ge8y_n"] == 15
        and close(age["per_country_ge8y_median"], -0.1588) and close(age["per_country_ge8y_crude_same_set_median"], -0.3214)):
    fails.append(f"age standardisation mismatch: {age}")
if not (sex["n_country_years"] == 287 and sex["n_2024"] == 19
        and close(sex["median_2024_standardised"], 0.4603) and close(sex["median_2024_crude_same_set"], 0.4603)
        and close(sex["median_pooled_standardised"], 0.416) and close(sex["median_pooled_crude_same_set"], 0.4173)
        and close(sex["spearman_crude_vs_standardised"], 0.9995)
        and close(sex["spearman_2024_standardised_vs_rate"], -0.4018)
        and close(sex["spearman_2024_crude_same_set_vs_rate"], -0.4105)
        and sex["n_2024_with_rate"] == 19 and sex["per_country_ge8y_n"] == 15
        and close(sex["per_country_ge8y_median"], -0.4324) and close(sex["per_country_ge8y_crude_same_set_median"], -0.4353)):
    fails.append(f"sex standardisation mismatch: {sex}")
for phrase in ["271 country-years", "287 country-years", "0.4518", "0.9916", "−0.4407", "−0.1588", "−0.4324"]:
    if phrase not in TXT:
        fails.append(f"draft missing standardisation phrase: {phrase}")

# --- benchmarks ---
bm = REV["benchmarks"]
if not (close(bm["eu27_2020_2024"]["long21_share"], 0.4148) and close(bm["eu27_2020_2024"]["coverage_ratio"], 0.9659)
        and bm["eu27_years_with_coverage_ge_0.90"] == ["2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024"]
        and close(bm["year_equal_weight"]["mean_of_annual_medians"], 0.4226)
        and close(bm["year_equal_weight"]["median_of_annual_medians"], 0.4137)
        and bm["year_equal_weight"]["n_years"] == 16
        and close(bm["year_equal_weight"]["min_max"][0], 0.3975)
        and close(bm["year_equal_weight"]["min_max"][1], 0.4661)
        and close(bm["country_median_2024_vs_eu27"]["country_median_2024"], 0.4603)
        and close(bm["country_median_2024_vs_eu27"]["eu27_2024"], 0.4148)):
    fails.append(f"benchmarks mismatch: {bm}")
eu = bm["eu27_2020"]
if not (close(eu["2016"]["coverage_ratio"], 0.6533) and close(eu["2010"]["coverage_ratio"], 0.7)
        and close(eu["2017"]["coverage_ratio"], 0.9377) and close(eu["2023"]["coverage_ratio"], 0.9735)):
    fails.append("EU27 coverage range mismatch")
for phrase in ["0.4148", "0.9659", "0.4226", "0.4137", "0.4661", "0.0455"]:
    if phrase not in TXT:
        fails.append(f"draft missing benchmark phrase: {phrase}")

# --- PC unit ---
pcu = REV["pc_unit_2024"]
if not (pcu["n_values"] == 341 and pcu["unique_values"] == [0.0, 100.0] and pcu["n_zero"] == 22):
    fails.append(f"PC unit mismatch: {pcu['n_values']}/{pcu['unique_values']}/{pcu['n_zero']}")
if "22 zero-count cells" not in TXT:
    fails.append("draft missing corrected PC sentence")

# --- Gate B wording fixes ---
for bad in ["national median", "national medians", "within countries"]:
    if bad in TXT:
        fails.append(f"draft still contains forbidden wording: {bad}")
for good in ["country-year share", "2024 country share", "within country-years across countries",
              "Table S1", "Table 5", "paired bootstrap interval included zero"]:
    if good not in TXT:
        fails.append(f"draft missing required v0.2 wording: {good}")

# --- citation order ---
cites = []
refs_start = TXT.index("## References")
for mm in re.finditer(r"\[(\d+(?:[,–-]\s*\d+)*)\]", TXT[:refs_start]):
    for part in re.split(r"[, ]+", mm.group(1)):
        part = part.strip()
        if not part:
            continue
        if "–" in part or "-" in part:
            a, b = re.split(r"[–-]", part)
            cites.extend(range(int(a), int(b) + 1))
        else:
            cites.append(int(part))
seen = []
for c in cites:
    if c not in seen:
        seen.append(c)
print("first-appearance order:", seen)
if seen != list(range(1, 16)):
    fails.append(f"citation first-appearance order not 1..15: {seen}")
for n in range(1, 16):
    if f"\n{n}. " not in TXT[refs_start:]:
        fails.append(f"reference {n} missing")

ih = re.findall(r"Ind Health\s+\*\*\d+\*\*", TXT[refs_start:])
print("Industrial Health self-citations:", len(ih))
if not (2 <= len(ih) <= 3):
    fails.append(f"Industrial Health self-citation count {len(ih)} not in 2..3")

print("FAILS:", len(fails))
for f in fails:
    print(" -", f)
raise SystemExit(1 if fails else 0)
