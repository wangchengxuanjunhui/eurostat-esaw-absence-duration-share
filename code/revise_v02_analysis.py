# -*- coding: utf-8 -*-
"""round-007 候选 1 · 阶段 3 v0.2 定量修订包（回应 Gate B P0.1–P0.5、P1.1–P1.6、P2.1）。

只读：
- ../阶段2-Eurostat缺勤时长/absence_duration_panel.csv
- ../阶段2-Eurostat缺勤时长/_cache/hsw_mi02_NR_sex_MF.json、hsw_mi02_NR_age5.json
- ../阶段1-Eurostat缺勤时长/_cache/hsw_mi02_NR_T.json（含 EU27_2020）、hsw_mi02_PC_2024.json
无联网。Bootstrap seed=20261223，B=2000。

输出：
- results_v02_revision.json
- Table_S1_country_year_full.csv（516 国年全表）
"""
import csv
import json
import collections
import random
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
S2 = HERE.parent / "阶段2-Eurostat缺勤时长"
S1 = HERE.parent / "阶段1-Eurostat缺勤时长"
CACHE1 = S1 / "_cache"
CACHE2 = S2 / "_cache"

SEG7 = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG21 = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
AGES = ["Y18-24", "Y25-34", "Y35-44", "Y45-54", "Y55-64"]
SEED = 20261223
B = 2000


def unpack(d):
    ids = d["id"]
    sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cat = d["dimension"][dim]["category"]
        idx = cat.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((pos, rec, v))
    return rows


def is_country(g):
    return len(g) == 2 and g.isalpha() and g.isupper()


def q1q3(vals):
    sv = sorted(vals)
    n = len(sv)
    if n == 0:
        return None, None
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def med(vals):
    return round(st.median(vals), 4) if vals else None


def spearman(x, y):
    def rank(v):
        sv = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(sv):
            j = i
            while j + 1 < len(sv) and v[sv[j + 1]] == v[sv[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                r[sv[k]] = avg
            i = j + 1
        return r
    n = len(x)
    if n < 3:
        return None
    rx, ry = rank(x), rank(y)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return round(num / den, 4) if den else None


def pct_ci(samples):
    ss = sorted(samples)
    lo = ss[int(0.025 * (len(ss) - 1))]
    hi = ss[int(0.975 * (len(ss) - 1))]
    return round(lo, 4), round(hi, 4)


def boot_median(vals, seed=SEED, B=B):
    vals = list(vals)
    rng = random.Random(seed)
    n = len(vals)
    draws = [st.median(rng.choices(vals, k=n)) for _ in range(B)]
    lo, hi = pct_ci(draws)
    return {"point": round(st.median(vals), 4), "n": n, "ci_low": lo, "ci_high": hi,
            "method": "percentile bootstrap resampling country-years", "B": B, "seed": seed}


def boot_cluster_median(clusters, seed=SEED, B=B):
    rng = random.Random(seed)
    k = len(clusters)
    draws = []
    for _ in range(B):
        pick = rng.choices(clusters, k=k)
        flat = [x for c in pick for x in c]
        draws.append(st.median(flat))
    lo, hi = pct_ci(draws)
    flat = [x for c in clusters for x in c]
    return {"point": round(st.median(flat), 4), "n_country_years": len(flat), "n_clusters": k,
            "ci_low": lo, "ci_high": hi,
            "method": "percentile cluster bootstrap resampling countries with all their country-years",
            "B": B, "seed": seed}


def boot_delta(deltas, seed=SEED, B=B):
    rng = random.Random(seed)
    n = len(deltas)
    draws = [st.median(rng.choices(deltas, k=n)) for _ in range(B)]
    lo, hi = pct_ci(draws)
    rng2 = random.Random(seed + 1)
    pos = [sum(1 for d in rng2.choices(deltas, k=n) if d > 0) / n for _ in range(B)]
    plo, phi = pct_ci(pos)
    return {"point": round(st.median(deltas), 4), "n": n, "ci_low": lo, "ci_high": hi,
            "n_positive": sum(1 for d in deltas if d > 0),
            "prop_positive": round(sum(1 for d in deltas if d > 0) / n, 4),
            "prop_positive_ci_low": plo, "prop_positive_ci_high": phi,
            "method": "paired bootstrap resampling countries", "B": B, "seed": seed}


def load_panel():
    rows = list(csv.DictReader(open(S2 / "absence_duration_panel.csv", encoding="utf-8")))
    out = []
    for r in rows:
        d = dict(r)
        d["year"] = int(r["year"])
        d["coverage_ratio"] = float(r["coverage_ratio"]) if r["coverage_ratio"] else None
        d["long21_share"] = float(r["long21_share"]) if r["long21_share"] else None
        d["rate_rtsinc"] = float(r["rate_rtsinc"]) if r["rate_rtsinc"] else None
        d["valid"] = r["valid_share"] == "1"
        d["main"] = r["main_90_ex2020"] == "1"
        d["b"] = r["flag_b"] == "1"
        d["u"] = r["flag_u"] == "1"
        out.append(d)
    return out


def strata_share(dd):
    ss = sum((dd.get(k) or 0.0) for k in SEG7)
    d4 = dd.get("D_GE4")
    if ss <= 0 or not d4:
        return None
    return (sum((dd.get(k) or 0.0) for k in LONG21) / ss, ss / d4, d4, ss)


def main():
    panel = load_panel()
    valid = [r for r in panel if r["valid"]]
    main_rows = [r for r in panel if r["main"]]
    c90 = [r for r in valid if r["coverage_ratio"] >= 0.90]
    pairs = [r for r in c90 if r["rate_rtsinc"] is not None]
    pairs_ex20 = [r for r in pairs if r["year"] != 2020]

    res = {"generated": "2026-12-23", "round": "round-007 candidate 1",
           "dataset": "Eurostat hsw_mi02 (NR, nace_r2=A_C-N); hsw_mi01 RT_SINC D_GE4 TOTAL",
           "seed": SEED, "B": B, "assertions": {}}
    A = res["assertions"]

    # ---------- A. 对账与样本定义（P0.1/P0.2） ----------
    A["valid_485"] = len(valid) == 485
    A["main_297"] = len(main_rows) == 297
    A["c90_317"] = len(c90) == 317
    A["pairs_316"] = len(pairs) == 316 and len(pairs_ex20) == 296
    missing_rate = [(r["geo"], r["year"]) for r in c90 if r["rate_rtsinc"] is None]

    annual_all = {}
    for y in sorted({r["year"] for r in pairs}):
        sub = [r for r in pairs if r["year"] == y]
        annual_all[str(y)] = {"n": len(sub),
                              "spearman": spearman([r["long21_share"] for r in sub],
                                                   [r["rate_rtsinc"] for r in sub])}
    annual_ex20 = {k: v for k, v in annual_all.items() if k != "2020"}
    A["annual_17_negative"] = len(annual_all) == 17 and all(v["spearman"] < 0 for v in annual_all.values())
    A["annual_ex20_16_negative"] = len(annual_ex20) == 16 and all(v["spearman"] < 0 for v in annual_ex20.values())
    A["spearman_2024_-0.4105"] = annual_all["2024"]["n"] == 19 and annual_all["2024"]["spearman"] == -0.4105

    def geo_corr(rows, min_years=8):
        by = collections.defaultdict(list)
        for r in rows:
            by[r["geo"]].append((r["long21_share"], r["rate_rtsinc"]))
        out = {}
        for g, v in by.items():
            if len(v) >= min_years:
                out[g] = spearman([x[0] for x in v], [x[1] for x in v])
        return out

    geo_all = geo_corr(pairs)
    geo_ex20 = geo_corr(pairs_ex20)
    geo_nob = geo_corr([r for r in pairs if not r["b"]])
    A["geo_all_18_-0.4246"] = len(geo_all) == 18 and round(st.median(geo_all.values()), 4) == -0.4246

    res["sample_definition"] = {
        "valid_country_years": len(valid),
        "cov90_incl2020": len(c90),
        "cov90_with_rt_sinc": len(pairs),
        "missing_rate_in_cov90": missing_rate,
        "pairs_2020": len(pairs) - len(pairs_ex20),
        "pairs_ex2020": len(pairs_ex20),
        "rule": "country-year with seven-band sum > 0, D_GE4 present, coverage ratio >= 0.90, and non-missing hsw_mi01 RT_SINC D_GE4 value; 2020 included in the primary paired set",
        "annual_all_17": annual_all,
        "annual_ex2020_16_range": [min(v["spearman"] for v in annual_ex20.values()),
                                    max(v["spearman"] for v in annual_ex20.values())],
        "per_country_ge8y_all": {"n": len(geo_all), "median": med(list(geo_all.values())),
                                  "q1": q1q3(list(geo_all.values()))[0],
                                  "q3": q1q3(list(geo_all.values()))[1],
                                  "positive": sorted(k for k, v in geo_all.items() if v > 0)},
        "per_country_ge8y_ex2020": {"n": len(geo_ex20), "median": med(list(geo_ex20.values())),
                                     "positive": sorted(k for k, v in geo_ex20.items() if v > 0),
                                     "values": geo_ex20},
        "per_country_ge8y_ex_b": {"n": len(geo_nob), "median": med(list(geo_nob.values()))},
    }

    # ---------- B. Bootstrap 区间（P1.1） ----------
    s_main = [r["long21_share"] for r in main_rows]
    y24 = [r for r in valid if r["year"] == 2024 and r["coverage_ratio"] >= 0.90]
    y08 = [r for r in valid if r["year"] == 2008 and r["coverage_ratio"] >= 0.90]
    y20 = [r for r in valid if r["year"] == 2020 and r["coverage_ratio"] >= 0.90]

    s08 = {r["geo"]: r["long21_share"] for r in y08}
    s24 = {r["geo"]: r["long21_share"] for r in y24}
    common = sorted(set(s08) & set(s24))
    deltas = [s24[g] - s08[g] for g in common]
    A["common_15_0.0423"] = len(common) == 15 and round(st.median(deltas), 4) == 0.0423

    boot = {
        "pooled_main_median": boot_median(s_main),
        "y2024_median": boot_median([r["long21_share"] for r in y24]),
        "y2008_median": boot_median([r["long21_share"] for r in y08]),
        "y2020_median_cov90": boot_median([r["long21_share"] for r in y20]),
        "paired_2008_2024_delta": boot_delta(deltas),
    }
    res["bootstrap"] = boot

    # ---------- C. 国家级汇总与加权（P1.2） ----------
    by_geo_main = collections.defaultdict(list)
    for r in main_rows:
        by_geo_main[r["geo"]].append(r["long21_share"])
    country_means = {g: st.mean(v) for g, v in by_geo_main.items()}
    country_medians = {g: st.median(v) for g, v in by_geo_main.items()}
    n_years = {g: len(v) for g, v in by_geo_main.items()}
    clusters = list(by_geo_main.values())
    res["country_level"] = {
        "n_countries": len(by_geo_main),
        "years_per_country_min_median_max": [min(n_years.values()), med(list(n_years.values())), max(n_years.values())],
        "top_contributors": sorted(n_years.items(), key=lambda kv: -kv[1])[:5],
        "pooled_country_year_median": round(st.median(s_main), 4),
        "median_of_country_means": med(list(country_means.values())),
        "median_of_country_means_q1q3": list(q1q3(list(country_means.values()))),
        "median_of_country_medians": med(list(country_medians.values())),
        "median_of_country_medians_q1q3": list(q1q3(list(country_medians.values()))),
        "mean_of_country_means": round(st.mean(country_means.values()), 4),
        "country_mean_min_max": [round(min(country_means.values()), 4), round(max(country_means.values()), 4)],
        "country_mean_min_geo": min(country_means, key=country_means.get),
        "country_mean_max_geo": max(country_means, key=country_means.get),
        "cluster_bootstrap_pooled_median": boot_cluster_median(clusters),
        "per_country": {g: {"n_years": len(v), "mean": round(country_means[g], 4),
                            "median": round(country_medians[g], 4)}
                        for g, v in sorted(by_geo_main.items())},
    }

    # ---------- D. 年龄/性别标准化（P1.3） ----------
    dsx = json.loads((CACHE2 / "hsw_mi02_NR_sex_MF.json").read_text(encoding="utf-8"))
    sex_data = collections.defaultdict(dict)
    for _p, rec, v in unpack(dsx):
        if is_country(rec["geo"]):
            sex_data[(rec["sex"], rec["geo"], rec["time"])][rec["severity"]] = float(v)
    da = json.loads((CACHE2 / "hsw_mi02_NR_age5.json").read_text(encoding="utf-8"))
    age_data = collections.defaultdict(dict)
    for _p, rec, v in unpack(da):
        if is_country(rec["geo"]):
            age_data[(rec["age"], rec["geo"], rec["time"])][rec["severity"]] = float(v)

    # 标准权重：全部 31 国 2008–2024（剔 2020）按年龄/性别汇总 D_GE4
    age_w_raw = {}
    for ag in AGES:
        tot = 0.0
        for (a, g, t), dd in age_data.items():
            if a == ag and t != "2020":
                d4 = dd.get("D_GE4")
                if d4:
                    tot += d4
        age_w_raw[ag] = tot
    age_w_sum = sum(age_w_raw.values())
    age_w = {ag: round(age_w_raw[ag] / age_w_sum, 4) for ag in AGES}
    sex_w_raw = {}
    for sx in ("M", "F"):
        tot = 0.0
        for (s, g, t), dd in sex_data.items():
            if s == sx and t != "2020":
                d4 = dd.get("D_GE4")
                if d4:
                    tot += d4
        sex_w_raw[sx] = tot
    sex_w_sum = sum(sex_w_raw.values())
    sex_w = {sx: round(sex_w_raw[sx] / sex_w_sum, 4) for sx in ("M", "F")}

    age_std = {}
    sex_std = {}
    for r in main_rows:
        g, y = r["geo"], str(r["year"])
        ok = True
        val = 0.0
        for ag in AGES:
            dd = age_data.get((ag, g, y))
            s = strata_share(dd) if dd else None
            if not s or s[1] < 0.90:
                ok = False
                break
            val += age_w[ag] * s[0]
        if ok:
            age_std[(g, r["year"])] = val
        ok2 = True
        val2 = 0.0
        for sx in ("M", "F"):
            dd = sex_data.get((sx, g, y))
            s = strata_share(dd) if dd else None
            if not s or s[1] < 0.90:
                ok2 = False
                break
            val2 += sex_w[sx] * s[0]
        if ok2:
            sex_std[(g, r["year"])] = val2

    def std_summary(std_map, label):
        rows_sel = [r for r in main_rows if (r["geo"], r["year"]) in std_map]
        crude = [r["long21_share"] for r in rows_sel]
        stdv = [std_map[(r["geo"], r["year"])] for r in rows_sel]
        rows24 = [r for r in rows_sel if r["year"] == 2024]
        out = {
            "n_country_years": len(rows_sel),
            "n_2024": len(rows24),
            "median_2024_standardised": med([std_map[(r["geo"], 2024)] for r in rows24]) if rows24 else None,
            "median_2024_crude_same_set": med([r["long21_share"] for r in rows24]) if rows24 else None,
            "median_pooled_standardised": med(stdv),
            "median_pooled_crude_same_set": med(crude),
            "mean_difference_standardised_minus_crude": round(st.mean(stdv) - st.mean([r["long21_share"] for r in rows_sel]), 4),
            "spearman_crude_vs_standardised": spearman(crude, stdv),
        }
        # 与发生率的 2024 相关（标准化后与同集粗份额）
        if rows24:
            r24rate = [r for r in rows24 if r["rate_rtsinc"] is not None]
            out["spearman_2024_standardised_vs_rate"] = spearman(
                [std_map[(r["geo"], 2024)] for r in r24rate],
                [r["rate_rtsinc"] for r in r24rate])
            out["spearman_2024_crude_same_set_vs_rate"] = spearman(
                [r["long21_share"] for r in r24rate],
                [r["rate_rtsinc"] for r in r24rate])
            out["n_2024_with_rate"] = len(r24rate)
        # 逐国相关（>=8 年，标准化后与同集粗份额）
        by = collections.defaultdict(list)
        for r in rows_sel:
            if r["rate_rtsinc"] is not None:
                by[r["geo"]].append((std_map[(r["geo"], r["year"])], r["long21_share"], r["rate_rtsinc"]))
        gcorr = {g: spearman([x[0] for x in v], [x[2] for x in v]) for g, v in by.items() if len(v) >= 8}
        gcrude = {g: spearman([x[1] for x in v], [x[2] for x in v]) for g, v in by.items() if len(v) >= 8}
        out["per_country_ge8y_n"] = len(gcorr)
        out["per_country_ge8y_median"] = med(list(gcorr.values()))
        out["per_country_ge8y_crude_same_set_median"] = med(list(gcrude.values()))
        out["label"] = label
        return out

    res["standardisation"] = {
        "age_weights_from_pooled_D_GE4": age_w,
        "sex_weights_from_pooled_D_GE4": sex_w,
        "age_standardised": std_summary(age_std, "direct standardisation to pooled 18-64 age distribution of D_GE4, all five age groups required at coverage >=0.90"),
        "sex_standardised": std_summary(sex_std, "direct standardisation to pooled M/F distribution of D_GE4, both sexes required at coverage >=0.90"),
        "n_age_standardised": len(age_std),
        "n_sex_standardised": len(sex_std),
    }

    # ---------- E. 基准对照（P2.1） ----------
    dmain = json.loads((CACHE1 / "hsw_mi02_NR_T.json").read_text(encoding="utf-8"))
    eu = collections.defaultdict(dict)
    for _p, rec, v in unpack(dmain):
        if rec["geo"] == "EU27_2020":
            eu[rec["time"]][rec["severity"]] = float(v)
    eu_years = {}
    for y in sorted(eu):
        dd = eu[y]
        ss = sum((dd.get(k) or 0.0) for k in SEG7)
        d4 = dd.get("D_GE4")
        if ss > 0 and d4:
            eu_years[y] = {"long21_share": round(sum((dd.get(k) or 0.0) for k in LONG21) / ss, 4),
                           "coverage_ratio": round(ss / d4, 4)}
    annual_med = {}
    yrs_main = []
    for y in range(2008, 2025):
        if y == 2020:
            continue
        sub = [r["long21_share"] for r in main_rows if r["year"] == y]
        if sub:
            annual_med[str(y)] = round(st.median(sub), 4)
            yrs_main.append(st.median(sub))
    res["benchmarks"] = {
        "eu27_2020": eu_years,
        "eu27_2020_2024": eu_years.get("2024"),
        "eu27_years_with_coverage_ge_0.90": sorted(y for y, v in eu_years.items() if v["coverage_ratio"] >= 0.90),
        "year_equal_weight": {
            "n_years": len(yrs_main),
            "mean_of_annual_medians": round(st.mean(yrs_main), 4),
            "median_of_annual_medians": med(yrs_main),
            "min_max": [round(min(yrs_main), 4), round(max(yrs_main), 4)],
            "annual_medians": annual_med,
        },
        "country_median_2024_vs_eu27": {"country_median_2024": 0.4603,
                                         "eu27_2024": eu_years.get("2024", {}).get("long21_share")},
    }

    # ---------- F. b 旗标处理（P1.6） ----------
    main_nb = [r for r in main_rows if not r["b"]]
    pairs_nb = [r for r in pairs if not r["b"]]
    sex_pairs = []
    for (sx, g, t), dd in sex_data.items():
        if sx != "M":
            continue
        sm = strata_share(dd)
        ddf = sex_data.get(("F", g, t))
        sf = strata_share(ddf) if ddf else None
        if sm is None or sf is None or sm[1] < 0.90 or sf[1] < 0.90:
            continue
        flag_b = next((r["b"] for r in panel if r["geo"] == g and r["year"] == int(t)), False)
        sex_pairs.append((int(t), g, sm[0] - sf[0], flag_b))
    sp_ex20 = [x for x in sex_pairs if x[0] != 2020]
    sp_nb = [x for x in sex_pairs if not x[3]]
    A["sex_pairs_305"] = len(sex_pairs) == 305 and round(st.median([x[2] for x in sex_pairs]), 4) == 0.0290 and sum(1 for x in sex_pairs if x[2] > 0) == 242
    res["flag_handling"] = {
        "main_297_b_count": sum(1 for r in main_rows if r["b"]),
        "main_297_b_by_year": dict(sorted(collections.Counter(str(r["year"]) for r in main_rows if r["b"]).items())),
        "main_ex_b": {"n": len(main_nb), "median": med([r["long21_share"] for r in main_nb]),
                      "y2024_n": sum(1 for r in main_nb if r["year"] == 2024),
                      "y2024_median": med([r["long21_share"] for r in main_nb if r["year"] == 2024])},
        "pairs_316_b_count": sum(1 for r in pairs if r["b"]),
        "pairs_ex_b": {"n": len(pairs_nb), "n_2020": sum(1 for r in pairs_nb if r["year"] == 2020),
                       "spearman_2024": spearman([r["long21_share"] for r in pairs_nb if r["year"] == 2024],
                                                 [r["rate_rtsinc"] for r in pairs_nb if r["year"] == 2024]),
                       "n_2024": sum(1 for r in pairs_nb if r["year"] == 2024),
                       "per_country_ge8y_n": len(geo_nob),
                       "per_country_ge8y_median": med(list(geo_nob.values()))},
        "pairs_ex2020": {"n": len(pairs_ex20),
                         "annual_min_max": [min(v["spearman"] for v in annual_ex20.values()),
                                            max(v["spearman"] for v in annual_ex20.values())],
                         "per_country_ge8y_n": len(geo_ex20),
                         "per_country_ge8y_median": med(list(geo_ex20.values())),
                         "per_country_ge8y_positive": sorted(k for k, v in geo_ex20.items() if v > 0)},
        "sex_pairs": {"n": len(sex_pairs), "b_count": sum(1 for x in sex_pairs if x[3]),
                      "n_2020": sum(1 for x in sex_pairs if x[0] == 2020),
                      "median_diff": med([x[2] for x in sex_pairs]),
                      "positive": sum(1 for x in sex_pairs if x[2] > 0),
                      "ex2020_n": len(sp_ex20), "ex2020_median_diff": med([x[2] for x in sp_ex20]),
                      "ex2020_positive": sum(1 for x in sp_ex20 if x[2] > 0),
                      "ex_b_n": len(sp_nb), "ex_b_median_diff": med([x[2] for x in sp_nb])},
    }

    # ---------- G. 性别与年龄表述（P1.4） ----------
    by_year_sex = collections.defaultdict(dict)
    for (sx, g, t), dd in sex_data.items():
        s = strata_share(dd)
        if s and s[1] >= 0.90:
            by_year_sex[t][sx] = s[0]
    sex_year_med = {}
    for t in sorted(by_year_sex):
        m = [v["M"] for v in [by_year_sex[t]] if "M" in v]
        f = [v["F"] for v in [by_year_sex[t]] if "F" in v]
        sex_year_med[t] = {"M_median": med(m), "F_median": med(f)}
    years_m_higher = [t for t in sex_year_med if sex_year_med[t]["M_median"] is not None
                      and sex_year_med[t]["F_median"] is not None
                      and sex_year_med[t]["M_median"] > sex_year_med[t]["F_median"]]
    years_f_higher = [t for t in sex_year_med if sex_year_med[t]["M_median"] is not None
                      and sex_year_med[t]["F_median"] is not None
                      and sex_year_med[t]["F_median"] > sex_year_med[t]["M_median"]]
    res["sex_wording"] = {
        "years_male_median_higher": years_m_higher,
        "years_female_median_higher": years_f_higher,
        "paired_n": len(sex_pairs),
        "paired_positive": sum(1 for x in sex_pairs if x[2] > 0),
        "paired_positive_share": round(sum(1 for x in sex_pairs if x[2] > 0) / len(sex_pairs), 4),
        "paired_positive_by_year": dict(sorted(collections.Counter(str(x[0]) for x in sex_pairs if x[2] > 0).items())),
        "paired_n_by_year": dict(sorted(collections.Counter(str(x[0]) for x in sex_pairs).items())),
    }
    # 年龄单调性
    by_year_age = collections.defaultdict(dict)
    for (ag, g, t), dd in age_data.items():
        s = strata_share(dd)
        if s and s[1] >= 0.90:
            by_year_age[t].setdefault(ag, []).append(s[0])
    monotonic_years = []
    for t in sorted(by_year_age):
        meds = [med(by_year_age[t][ag]) for ag in AGES if ag in by_year_age[t]]
        if len(meds) == 5 and all(meds[i] < meds[i + 1] for i in range(4)):
            monotonic_years.append(t)
    res["age_wording"] = {"monotonic_increasing_years": monotonic_years,
                          "n_years_checked": len(by_year_age)}

    # ---------- H. Table 4 Panel C 与 PC 单位（P0.4/P0.5） ----------
    seg_med = {}
    for k in SEG7:
        col = "share_" + k.replace("-", "_")
        vals = [float(r[col]) for r in y24 if r[col]]
        seg_med[k] = med(vals)
    sum_med = round(sum(seg_med.values()), 4)
    A["panelC_sum_0.9504"] = sum_med == 0.9504
    pc = json.loads((CACHE1 / "hsw_mi02_PC_2024.json").read_text(encoding="utf-8"))
    pc_vals = list(pc.get("value", {}).values())
    pc_zero = []
    for _p, rec, v in unpack(pc):
        if is_country(rec["geo"]) and float(v) == 0:
            pc_zero.append((rec["geo"], rec["time"], rec["severity"]))
    res["table4_panelC"] = {
        "band_medians": seg_med,
        "sum_of_band_medians": sum_med,
        "mean_country_long21_share_2024": round(st.mean([r["long21_share"] for r in y24]), 4),
        "note": "medians are taken separately for each band and are not additive to 1; the country-level band shares sum to 1 by construction",
    }
    res["pc_unit_2024"] = {
        "n_values": len(pc_vals),
        "unique_values": sorted(set(float(v) for v in pc_vals)),
        "n_zero": sum(1 for v in pc_vals if float(v) == 0),
        "zero_cells": pc_zero,
        "statement": "PC values are 100 for severity categories with any count and 0 for the one zero cell; because every populated category equals 100 the unit carries no information on the distribution across severity categories and was not used",
    }

    # ---------- I. Table S1 全量国年表（P0.3） ----------
    s1_cols = ["geo", "year", "total_n", "d_ge4_n", "fat_n", "nsp_n", "unk_n",
               "n_D4_6", "n_D7_13", "n_D14_20", "n_D21_M1", "n_M1_3", "n_M3_6", "n_D_GE183_PI",
               "seg_sum", "coverage_ratio", "long21_share", "flag_b", "flag_u", "rate_rtsinc",
               "sample_status", "in_main_sample"]
    s1_rows = []
    status_counter = collections.Counter()
    for r in panel:
        if not r["valid"]:
            status = "excluded_all_bands_zero"
        elif r["year"] == 2020 and r["coverage_ratio"] < 0.90:
            status = "excluded_2020_and_coverage_lt_0.90"
        elif r["year"] == 2020:
            status = "excluded_2020"
        elif r["coverage_ratio"] < 0.90:
            status = "excluded_coverage_lt_0.90"
        else:
            status = "main_sample"
        status_counter[status] += 1
        rec = {
            "geo": r["geo"], "year": r["year"],
            "total_n": r["total_n"], "d_ge4_n": r["d_ge4_n"], "fat_n": r["fat_n"],
            "nsp_n": r["nsp_n"], "unk_n": r["unk_n"],
            "n_D4_6": r["n_D4_6"], "n_D7_13": r["n_D7_13"], "n_D14_20": r["n_D14_20"],
            "n_D21_M1": r["n_D21_M1"], "n_M1_3": r["n_M1_3"], "n_M3_6": r["n_M3_6"],
            "n_D_GE183_PI": r["n_D_GE183_PI"], "seg_sum": r["seg_sum"],
            "coverage_ratio": r["coverage_ratio"], "long21_share": r["long21_share"],
            "flag_b": r["flag_b"], "flag_u": r["flag_u"], "rate_rtsinc": r["rate_rtsinc"],
            "sample_status": status, "in_main_sample": 1 if r["main"] else 0,
        }
        s1_rows.append(rec)
    with (HERE / "Table_S1_country_year_full.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=s1_cols)
        w.writeheader()
        w.writerows(s1_rows)
    A["table_s1_516"] = len(s1_rows) == 516
    A["table_s1_status_counts"] = dict(status_counter)
    res["table_s1"] = {"file": "Table_S1_country_year_full.csv", "rows": len(s1_rows),
                       "columns": s1_cols, "status_counts": dict(status_counter)}

    A["all_pass"] = all(v for k, v in A.items() if isinstance(v, bool))
    (HERE / "results_v02_revision.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(A, ensure_ascii=False))
    print("--- sample ---")
    print(json.dumps(res["sample_definition"]["per_country_ge8y_ex2020"], ensure_ascii=False))
    print("--- bootstrap ---")
    for k, v in boot.items():
        print(k, v["point"], (v["ci_low"], v["ci_high"]), "n=", v["n"])
    print("--- country level ---")
    print(json.dumps({k: v for k, v in res["country_level"].items() if k != "per_country"}, ensure_ascii=False))
    print("--- standardisation ---")
    print(json.dumps(res["standardisation"], ensure_ascii=False))
    print("--- benchmarks ---")
    print(json.dumps(res["benchmarks"], ensure_ascii=False))
    print("--- flags ---")
    print(json.dumps(res["flag_handling"], ensure_ascii=False))
    print("--- sex/age ---")
    print(json.dumps(res["sex_wording"], ensure_ascii=False))
    print(json.dumps(res["age_wording"], ensure_ascii=False))
    print("--- panelC / PC ---")
    print(json.dumps(res["table4_panelC"], ensure_ascii=False))
    print(json.dumps(res["pc_unit_2024"], ensure_ascii=False))
    print("--- S1 ---")
    print(json.dumps(res["table_s1"], ensure_ascii=False))


if __name__ == "__main__":
    main()
