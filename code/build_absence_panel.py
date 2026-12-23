# -*- coding: utf-8 -*-
"""round-007 候选 1 · 阶段 2 数据准备与主分析：Eurostat ESAW 非致死事故缺勤时长 hsw_mi02。

离线构建：主查询读阶段 1 缓存 `../阶段1-Eurostat缺勤时长/_cache/hsw_mi02_NR_T.json` 与
`hsw_mi01_DGE4_TOTAL_RTSINC.json`；分层读本目录 `_cache/hsw_mi02_NR_sex_MF.json`、
`_cache/hsw_mi02_NR_age5.json`。无联网。
输出：absence_duration_panel.csv、strata_panel.csv、results_stage2.json。
"""
import csv, json, collections, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "阶段1-Eurostat缺勤时长"
CACHE1 = S1 / "_cache"
CACHE2 = HERE / "_cache"
SEG7 = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG21 = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG1M = ["M1-3", "M3-6", "D_GE183_PI"]
ALLSEV = SEG7 + ["D_GE4", "FAT", "TOTAL", "NSP", "UNK"]


def unpack(d):
    ids = d["id"]; sizes = d["size"]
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
    sv = sorted(vals); n = len(sv)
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
    rx, ry = rank(x), rank(y)
    n = len(x)
    if n < 3:
        return None
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return round(num / den, 4) if den else None


def load_main():
    d = json.loads((CACHE1 / "hsw_mi02_NR_T.json").read_text(encoding="utf-8"))
    rows = unpack(d)
    status = d.get("status") or {}
    pos2rec = {p: rec for p, rec, _ in rows}
    data = collections.defaultdict(dict)
    flag_cy = collections.defaultdict(set)   # (geo,time) -> set(flags)
    for p, rec, v in rows:
        if not is_country(rec["geo"]):
            continue
        data[(rec["geo"], rec["time"])][rec["severity"]] = float(v)
    for k, fl in status.items():
        rec = pos2rec[int(k)]
        if is_country(rec["geo"]):
            flag_cy[(rec["geo"], rec["time"])].add(fl)
    # hsw_mi01 RT_SINC D_GE4 TOTAL
    d1 = json.loads((CACHE1 / "hsw_mi01_DGE4_TOTAL_RTSINC.json").read_text(encoding="utf-8"))
    rate = {}
    for _p, rec, v in unpack(d1):
        if is_country(rec["geo"]):
            rate[(rec["geo"], rec["time"])] = float(v)
    return data, flag_cy, rate


def build_panel(data, flag_cy, rate):
    out = []
    for (g, t), dd in sorted(data.items()):
        seg = {k: dd.get(k) for k in SEG7}
        seg_sum = sum((seg[k] or 0.0) for k in SEG7)
        d4 = dd.get("D_GE4")
        row = {
            "geo": g, "year": int(t),
            "total_n": dd.get("TOTAL"), "d_ge4_n": d4, "fat_n": dd.get("FAT"),
            "nsp_n": dd.get("NSP"), "unk_n": dd.get("UNK"),
        }
        for k in SEG7:
            row["n_" + k.replace("-", "_")] = seg[k]
            row["share_" + k.replace("-", "_")] = round(seg[k] / seg_sum, 6) if (seg_sum > 0 and seg[k] is not None) else None
        row["seg_sum"] = round(seg_sum, 4) if seg_sum > 0 else 0.0
        row["coverage_ratio"] = round(seg_sum / d4, 6) if (d4 and seg_sum > 0) else None
        row["long21_share"] = round(sum((dd.get(k) or 0.0) for k in LONG21) / seg_sum, 6) if seg_sum > 0 else None
        row["long1m_share"] = round(sum((dd.get(k) or 0.0) for k in LONG1M) / seg_sum, 6) if seg_sum > 0 else None
        row["valid_share"] = 1 if (seg_sum > 0 and d4) else 0
        row["flag_b"] = 1 if "b" in flag_cy.get((g, t), set()) else 0
        row["flag_u"] = 1 if "u" in flag_cy.get((g, t), set()) else 0
        cr = row["coverage_ratio"]
        row["main_90_ex2020"] = 1 if (row["valid_share"] and cr is not None and cr >= 0.90 and t != "2020") else 0
        row["rate_rtsinc"] = rate.get((g, t))
        out.append(row)
    return out


def summarize(rows):
    v = [r["long21_share"] for r in rows if r["long21_share"] is not None]
    if not v:
        return None
    q1, q3 = q1q3(v)
    return {"n": len(v), "median": med(v), "q1": q1, "q3": q3}

def main():
    data, flag_cy, rate = load_main()
    panel = build_panel(data, flag_cy, rate)
    valid = [r for r in panel if r["valid_share"]]

    # ---- 写主面板 CSV ----
    cols = list(panel[0].keys())
    with (HERE / "absence_duration_panel.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(panel)

    res = {"generated": "2026-12-23", "dataset": "Eurostat hsw_mi02 (NR, nace_r2=A_C-N); hsw_mi01 RT_SINC D_GE4 TOTAL",
           "panel_rows": len(panel), "valid_rows": len(valid),
           "countries": len({r["geo"] for r in panel}),
           "years": sorted({r["year"] for r in panel}),
           "assertions": {}, "results": {}}
    A = res["assertions"]

    # ---- 断言：对齐阶段 1 ----
    cov = [r["coverage_ratio"] for r in valid]
    A["valid_485"] = (len(valid) == 485)
    A["countries_31"] = (len({r["geo"] for r in panel}) == 31)
    A["cov_med_0.9901"] = (med(cov) == 0.9901)
    A["cov_q1_0.8606"] = (q1q3(cov)[0] == 0.8606)
    A["cov_ge90_0.6536"] = (round(sum(1 for x in cov if x >= 0.90) / len(cov), 4) == 0.6536)

    def sel(y, th=0.90, incl2020=True):
        return [r for r in valid if r["year"] == int(y) and r["coverage_ratio"] >= th and (incl2020 or r["year"] != 2020)]

    s2024 = summarize(sel(2024))
    s2008 = summarize(sel(2008))
    A["y2024_n19_med0.4603"] = (s2024["n"] == 19 and s2024["median"] == 0.4603 and s2024["q1"] == 0.32 and s2024["q3"] == 0.5034)
    A["y2008_n17_med0.3975"] = (s2008["n"] == 17 and s2008["median"] == 0.3975)
    y24 = sorted([r for r in valid if r["year"] == 2024 and r["coverage_ratio"] >= 0.90], key=lambda r: r["long21_share"])
    A["y2024_bottom_top"] = ([r["geo"] for r in y24[:3]] == ["IE", "DE", "MT"] and
                             [r["geo"] for r in y24[-3:]] == ["HR", "RO", "BG"])

    # 2008/2024 共同国家
    s08 = {r["geo"]: r["long21_share"] for r in valid if r["year"] == 2008 and r["coverage_ratio"] >= 0.90}
    s24 = {r["geo"]: r["long21_share"] for r in valid if r["year"] == 2024 and r["coverage_ratio"] >= 0.90}
    common = sorted(set(s08) & set(s24))
    deltas = [s24[g] - s08[g] for g in common]
    A["common_15_delta_0.0423"] = (len(common) == 15 and round(st.median(deltas), 4) == 0.0423
                                   and sum(1 for d in deltas if d > 0) == 10 and len(deltas) == 15)

    # 配对：long21 与总发生率 RT_SINC
    pairs = [(r["year"], r["geo"], r["long21_share"], r["rate_rtsinc"])
             for r in valid if r["coverage_ratio"] >= 0.90 and r["rate_rtsinc"] is not None]
    annual = {}
    for y in sorted({p[0] for p in pairs}):
        sub = [p for p in pairs if p[0] == y]
        annual[str(y)] = {"n": len(sub), "spearman": spearman([p[2] for p in sub], [p[3] for p in sub])}
    per_geo = collections.defaultdict(list)
    for y, g, sh, rt in pairs:
        per_geo[g].append((sh, rt))
    geo_rho = {g: spearman([x[0] for x in v], [x[1] for x in v]) for g, v in per_geo.items() if len(v) >= 8}
    A["spearman_2024_-0.4105"] = (annual["2024"]["n"] == 19 and annual["2024"]["spearman"] == -0.4105)
    med_rho = round(st.median(geo_rho.values()), 4)
    # 注：阶段 1 简报与 PROGRESS 把逐国中位写成 -0.4206，那是 PT 单国值；
    # 按阶段 1 自己的 supplemental_absence.json 重算中位为 -0.4246（18 国第 9/10 位 -0.4286 与 -0.4206 的均值）。
    A["geo_rho_med_-0.4246_n18"] = (len(geo_rho) == 18 and med_rho == -0.4246)

    res["results"]["coverage"] = {
        "n_valid": len(valid),
        "median": med(cov), "q1": q1q3(cov)[0], "q3": q1q3(cov)[1],
        "min": round(min(cov), 4), "max": round(max(cov), 4),
        "frac_ge_0.80": round(sum(1 for x in cov if x >= 0.80) / len(cov), 4),
        "frac_ge_0.90": round(sum(1 for x in cov if x >= 0.90) / len(cov), 4),
        "frac_ge_0.95": round(sum(1 for x in cov if x >= 0.95) / len(cov), 4),
    }
    # 年度：全样本 / 三档门槛 / 主口径 0.90 且剔 2020
    yrs = []
    for y in range(2008, 2025):
        rec = {"year": y, "all": summarize(sel(y, th=-1)),
               "cov80": summarize(sel(y, 0.80)), "cov90": summarize(sel(y, 0.90)), "cov95": summarize(sel(y, 0.95)),
               "cov90_ex2020": None}
        yrs.append(rec)
    res["results"]["by_year"] = yrs

    # ---- 覆盖门槛敏感性（2024 与全期合并） ----
    thr = [0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 0.98, 0.99]
    sens_thr = {}
    for th in thr:
        allv = [r["long21_share"] for r in valid if r["coverage_ratio"] >= th and r["year"] != 2020]
        y24v = [r["long21_share"] for r in valid if r["year"] == 2024 and r["coverage_ratio"] >= th]
        sens_thr[str(th)] = {"pooled_ex2020": {"n": len(allv), "median": med(allv)},
                             "y2024": {"n": len(y24v), "median": med(y24v)}}
    res["results"]["threshold_sensitivity"] = sens_thr

    # 连续覆盖比与长期缺勤份额相关
    cr_pairs = [(r["coverage_ratio"], r["long21_share"]) for r in valid]
    res["results"]["coverage_vs_long21_spearman"] = spearman([x[0] for x in cr_pairs], [x[1] for x in cr_pairs])

    # ---- 2020 单列 ----
    r2020 = [r for r in valid if r["year"] == 2020]
    r2020_90 = [r for r in r2020 if r["coverage_ratio"] >= 0.90]
    main_ex = [r for r in valid if r["year"] != 2020 and r["coverage_ratio"] >= 0.90]
    main_in = [r for r in valid if r["coverage_ratio"] >= 0.90]
    b_years = collections.Counter(r["year"] for r in valid if r["flag_b"])
    res["results"]["year2020"] = {
        "n_all": len(r2020), "n_cov90": len(r2020_90),
        "median_all": summarize(r2020), "median_cov90": summarize(r2020_90),
        "b_flagged_country_years_all": sum(1 for r in r2020 if r["flag_b"]),
    }
    res["results"]["pooled_main"] = {
        "ex2020_cov90": {"n": len(main_ex), "median": med([r["long21_share"] for r in main_ex])},
        "incl2020_cov90": {"n": len(main_in), "median": med([r["long21_share"] for r in main_in])},
    }
    res["results"]["flag_b_country_years"] = {str(k): v for k, v in sorted(b_years.items())}

    # ---- 配对：年度与逐国 ----
    res["results"]["paired_total_rate"] = {
        "n_pairs": len(pairs),
        "annual": annual,
        "per_country_ge8y": geo_rho,
        "per_country_ge8y_median": med_rho,
        "per_country_ge8y_q1q3": q1q3(list(geo_rho.values())),
        "stage1_brief_correction": "阶段1简报与PROGRESS写逐国中位-0.4206，系误取PT单国值；按阶段1 supplemental_absence.json 重算中位-0.4246",
    }

    # ---- 2008 vs 2024 共同国家明细 ----
    res["results"]["paired_2008_2024_cov90"] = {
        "countries": common, "n": len(common),
        "median_2008": med([s08[g] for g in common]),
        "median_2024": med([s24[g] for g in common]),
        "delta_median": med(deltas),
        "n_positive": sum(1 for d in deltas if d > 0),
        "per_country": {g: {"y2008": round(s08[g], 4), "y2024": round(s24[g], 4), "delta": round(s24[g] - s08[g], 4)} for g in common},
    }

    # ---- 2024 分段份额（主口径） ----
    seg_med = {}
    for k in SEG7:
        vals = [r["share_" + k.replace("-", "_")] for r in y24 if r["share_" + k.replace("-", "_")] is not None]
        seg_med[k] = med(vals)
    res["results"]["y2024_cov90_segment_medians"] = seg_med

    # ---- 分层初算：sex M/F（age=TOTAL） ----
    dsx = json.loads((CACHE2 / "hsw_mi02_NR_sex_MF.json").read_text(encoding="utf-8"))
    sex_data = collections.defaultdict(dict)
    for _p, rec, v in unpack(dsx):
        if is_country(rec["geo"]):
            sex_data[(rec["sex"], rec["geo"], rec["time"])][rec["severity"]] = float(v)

    def strata_shares(dd):
        ss = sum((dd.get(k) or 0.0) for k in SEG7)
        d4 = dd.get("D_GE4")
        if ss <= 0 or not d4:
            return None
        return (sum((dd.get(k) or 0.0) for k in LONG21) / ss, ss / d4)

    sex_by_year = {}
    for y in range(2008, 2025):
        row = {"year": y}
        for sx in ("M", "F"):
            vals = []
            for g in sorted({k[1] for k in sex_data if k[0] == sx and k[2] == str(y)}):
                sh = strata_shares(sex_data[(sx, g, str(y))])
                if sh and sh[1] >= 0.90:
                    vals.append(sh[0])
            row[sx] = {"n": len(vals), "median": med(vals)}
        sex_by_year[str(y)] = row
    # 同国同年 M/F 配对（双方覆盖>=90）
    mf_pairs = []
    for (sx, g, t), dd in sex_data.items():
        if sx != "M":
            continue
        sm = strata_shares(dd)
        fk = ("F", g, t)
        if fk not in sex_data or sm is None:
            continue
        sf = strata_shares(sex_data[fk])
        if sf is None or sm[1] < 0.90 or sf[1] < 0.90:
            continue
        mf_pairs.append((t, g, sm[0] - sf[0]))
    res["results"]["strata_sex"] = {
        "by_year": sex_by_year,
        "mf_paired_n": len(mf_pairs),
        "mf_paired_median_diff": med([x[2] for x in mf_pairs]),
        "mf_paired_positive": sum(1 for x in mf_pairs if x[2] > 0),
        "mf_paired_2024_n": sum(1 for x in mf_pairs if x[0] == "2024"),
        "mf_paired_2024_median_diff": med([x[2] for x in mf_pairs if x[0] == "2024"]),
    }

    # ---- 分层初算：age 五组（sex=T） ----
    dsx2 = json.loads((CACHE2 / "hsw_mi02_NR_age5.json").read_text(encoding="utf-8"))
    age_data = collections.defaultdict(dict)
    for _p, rec, v in unpack(dsx2):
        if is_country(rec["geo"]):
            age_data[(rec["age"], rec["geo"], rec["time"])][rec["severity"]] = float(v)
    AGES = ["Y18-24", "Y25-34", "Y35-44", "Y45-54", "Y55-64"]
    age_2024 = {}
    for ag in AGES:
        vals = []; covs = []
        for g in sorted({k[1] for k in age_data if k[0] == ag and k[2] == "2024"}):
            sh = strata_shares(age_data[(ag, g, "2024")])
            if sh and sh[1] >= 0.90:
                vals.append(sh[0]); covs.append(sh[1])
        age_2024[ag] = {"n": len(vals), "median": med(vals)}
    # 2008 vs 2024 同年龄同国配对（每年龄各自覆盖>=90）
    age_years = {}
    for y in ("2008", "2015", "2024"):
        age_years[y] = {}
        for ag in AGES:
            vals = []
            for g in sorted({k[1] for k in age_data if k[0] == ag and k[2] == y}):
                sh = strata_shares(age_data[(ag, g, y)])
                if sh and sh[1] >= 0.90:
                    vals.append(sh[0])
            age_years[y][ag] = {"n": len(vals), "median": med(vals)}
    res["results"]["strata_age"] = {
        "by_age_2024": age_2024,
        "by_year_sel": age_years,
    }

    # ---- 累积断言 ----
    res["assertions"]["all_pass"] = all(A.values())
    (HERE / "results_stage2.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")

    print("assertions:", json.dumps(A, ensure_ascii=False))
    print("panel rows", len(panel), "valid", len(valid), "countries", res["countries"])
    print("y2024", s2024, "y2008", s2008)
    print("threshold sens (2024):")
    for th in (0.80, 0.90, 0.95):
        print("  ", th, sens_thr[str(th)]["y2024"], "pooled_ex2020", sens_thr[str(th)]["pooled_ex2020"])
    print("2020:", res["results"]["year2020"])
    print("pooled main:", res["results"]["pooled_main"])
    print("sex 2024:", sex_by_year["2024"], "| M/F paired n", len(mf_pairs), "med diff 2024", res["results"]["strata_sex"]["mf_paired_2024_median_diff"])
    print("age 2024:", age_2024)
    print("spearman 2024:", annual["2024"], "geo median", med_rho, "n", len(geo_rho))


if __name__ == "__main__":
    main()
