# -*- coding: utf-8 -*-
"""round-007 候选 1 · ESAW 非致死事故缺勤时长（hsw_mi02）阶段 1 元数据与覆盖门槛核查。

只读 Eurostat dissemination API，原始响应缓存 _cache/，结果写 metadata_absence.json。
核查：
  1. 维度与 12 个 severity 类别标签（分段、D_GE4、FAT、NSP、UNK）；
  2. 2008–2024 国家年覆盖、分段合计与 D_GE4 的覆盖比、三档门槛 80%/90%/95%；
  3. 长期缺勤（>=21 天）与 >=1 个月份额的年度中位、IQR、国别两端；
  4. status 旗标（b/u/e/p 等）逐年统计；
  5. PC 单位是否可用（2024 抽查）；
  6. age/sex 分层维度可得性（2024 抽查）。
"""
import json, urllib.request, urllib.parse, collections, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "metadata_absence.json"
CACHE.mkdir(exist_ok=True)

SEG7 = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG21 = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG1M = ["M1-3", "M3-6", "D_GE183_PI"]
ALLSEV = SEG7 + ["D_GE4", "FAT", "TOTAL", "NSP", "UNK"]


def ea(ds, params, tag=None):
    q = {"format": "JSON", "lang": "EN"}
    q.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        ds, urllib.parse.urlencode(q, doseq=True))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
    if tag:
        (CACHE / (tag + ".json")).write_bytes(raw)
    return json.loads(raw.decode("utf-8"))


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


def main():
    out = {"generated": "2026-12-23", "source": "Eurostat dissemination API (JSON-stat 2.0), hsw_mi02"}

    # ---------- 1. 主查询：NR, age=TOTAL, sex=T, 全部 severity, 2008–2024 ----------
    d = ea("hsw_mi02", {
        "unit": "NR", "age": "TOTAL", "sex": "T",
        "severity": ALLSEV, "time": [str(y) for y in range(2008, 2025)]}, "hsw_mi02_NR_T")
    sev_lbl = d["dimension"]["severity"]["category"].get("label", {})
    out["dataset"] = {
        "id": d.get("extension", {}).get("id"),
        "label": d.get("label"),
        "updated": d.get("updated"),
        "doi": "10.2908/HSW_MI02",
        "dimensions": d["id"],
        "sizes": d["size"],
        "severity_labels": {k: sev_lbl.get(k) for k in ALLSEV + ["NSP", "UNK"]},
        "nace_label": list(d["dimension"]["nace_r2"]["category"].get("label", {}).values()),
    }

    rows = unpack(d)
    data = collections.defaultdict(dict)   # (geo, time) -> severity -> value
    for _pos, rec, v in rows:
        g = rec["geo"]
        if is_country(g):
            data[(g, rec["time"])][rec["severity"]] = float(v)
    status = d.get("status") or {}

    # 旗标统计
    pos2rec = {p: rec for p, rec, _ in rows}
    flag_year = collections.Counter()
    flag_geo_year = collections.defaultdict(set)
    for k, fl in status.items():
        rec = pos2rec[int(k)]
        if is_country(rec["geo"]):
            flag_year[(rec["time"], fl)] += 1
            flag_geo_year[fl].add((rec["geo"], rec["time"]))
    out["status_flags"] = {
        "total_status_cells": len(status),
        "country_cells": sum(1 for k in status if is_country(pos2rec[int(k)]["geo"])),
        "by_flag_total": {fl: len(v) for fl, v in sorted(flag_geo_year.items())},
        "by_year_flag": {"%s|%s" % k: v for k, v in sorted(flag_year.items())},
    }

    # 覆盖与指标
    per_year = {}
    per_year_cov = {0.80: {}, 0.90: {}, 0.95: {}}
    cov_ratios = []
    for (g, t), dd in sorted(data.items()):
        seg_sum = sum(dd.get(k, 0.0) or 0.0 for k in SEG7)
        dge4 = dd.get("D_GE4")
        if seg_sum <= 0 or not dge4:
            continue
        ratio = seg_sum / dge4
        cov_ratios.append(ratio)
        l21 = sum(dd.get(k, 0.0) or 0.0 for k in LONG21) / seg_sum
        l1m = sum(dd.get(k, 0.0) or 0.0 for k in LONG1M) / seg_sum
        per_year.setdefault(t, []).append((g, l21, l1m, ratio))
        for th in per_year_cov:
            if ratio >= th:
                per_year_cov[th].setdefault(t, []).append((g, l21, l1m, ratio))

    out["coverage"] = {
        "country_years": len(per_year and [x for v in per_year.values() for x in v]),
        "countries": len({g for k in data for g in [k[0]]}),
        "years": sorted(per_year),
        "segment_over_dge4_ratio": {
            "n": len(cov_ratios),
            "median": round(st.median(cov_ratios), 4),
            "q1": q1q3(cov_ratios)[0], "q3": q1q3(cov_ratios)[1],
            "min": round(min(cov_ratios), 4), "max": round(max(cov_ratios), 4),
            "frac_ge_0.80": round(sum(1 for x in cov_ratios if x >= 0.80) / len(cov_ratios), 4),
            "frac_ge_0.90": round(sum(1 for x in cov_ratios if x >= 0.90) / len(cov_ratios), 4),
            "frac_ge_0.95": round(sum(1 for x in cov_ratios if x >= 0.95) / len(cov_ratios), 4),
            "frac_gt_1.0": round(sum(1 for x in cov_ratios if x > 1.0001) / len(cov_ratios), 4),
        },
    }
    # 年度：全样本 + 三档门槛
    def summarize(items):
        if not items:
            return None
        l21 = [x[1] for x in items]; l1m = [x[2] for x in items]
        return {
            "n": len(items),
            "long21_median": round(st.median(l21), 4),
            "long21_q1": q1q3(l21)[0], "long21_q3": q1q3(l21)[1],
            "long1m_median": round(st.median(l1m), 4),
        }
    out["by_year_all"] = {t: summarize(v) for t, v in sorted(per_year.items())}
    out["by_year_cov80"] = {t: summarize(v) for t, v in sorted(per_year_cov[0.80].items())}
    out["by_year_cov90"] = {t: summarize(v) for t, v in sorted(per_year_cov[0.90].items())}
    out["by_year_cov95"] = {t: summarize(v) for t, v in sorted(per_year_cov[0.95].items())}

    # 2024 国别明细
    y24 = sorted(per_year.get("2024", []), key=lambda x: x[1])
    out["y2024_countries"] = [
        {"geo": g, "long21": round(l21, 4), "long1m": round(l1m, 4), "coverage": round(r, 4),
         "meets_90": r >= 0.90}
        for g, l21, l1m, r in y24]
    out["y2024_cov90_top_bottom"] = {
        "bottom3": [(g, round(l, 4)) for g, l, _, _ in [x for x in y24 if x[3] >= 0.90][:3]],
        "top3": [(g, round(l, 4)) for g, l, _, _ in [x for x in y24 if x[3] >= 0.90][-3:]],
    }
    low = [(g, round(r, 4)) for g, _, _, r in y24 if r < 0.90]
    out["y2024_fail_cov90"] = low

    # 分段份额（2024，covers>=90）
    seg_shares = collections.defaultdict(list)
    for g, l21, l1m, r in y24:
        dd = data[(g, "2024")]
        ss = sum(dd.get(k, 0.0) or 0.0 for k in SEG7)
        if r >= 0.90 and ss > 0:
            for k in SEG7:
                seg_shares[k].append((dd.get(k, 0.0) or 0.0) / ss)
    out["y2024_cov90_segment_median_shares"] = {
        k: round(st.median(v), 4) for k, v in seg_shares.items() if v}

    # ---------- 2. PC 单位抽查（2024） ----------
    dp = ea("hsw_mi02", {
        "unit": "PC", "age": "TOTAL", "sex": "T", "severity": ALLSEV,
        "time": "2024"}, "hsw_mi02_PC_2024")
    pcs = [float(v) for _p, r, v in unpack(dp) if is_country(r["geo"])]
    out["pc_unit_2024"] = {
        "n_values": len(pcs),
        "all_equal_100": all(abs(x - 100.0) < 1e-6 for x in pcs) if pcs else None,
        "min": round(min(pcs), 3) if pcs else None,
        "max": round(max(pcs), 3) if pcs else None,
    }

    # ---------- 3. age / sex 分层维度可得性（2024 抽查） ----------
    dsx = ea("hsw_mi02", {
        "unit": "NR", "severity": ["D_GE4", "FAT"], "time": "2024"}, "hsw_mi02_strata_2024")
    out["strata_2024"] = {
        "age_labels": dsx["dimension"]["age"]["category"].get("label", {}),
        "sex_labels": dsx["dimension"]["sex"]["category"].get("label", {}),
        "sizes": dsx["size"],
    }
    # 2024 各 age 有 D_GE4 NR 的国家数
    stat_ = collections.defaultdict(set)
    for _p, r, v in unpack(dsx):
        if is_country(r["geo"]) and r["sex"] == "T" and r["severity"] == "D_GE4":
            stat_[r["age"]].add(r["geo"])
    out["strata_2024"]["n_countries_D_GE4_by_age"] = {k: len(v) for k, v in sorted(stat_.items())}

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("dataset", "coverage", "status_flags", "pc_unit_2024")}, ensure_ascii=False, indent=1)[:5000])
    print("by_year_all 2008/2015/2020/2023/2024:")
    for y in ("2008", "2015", "2020", "2023", "2024"):
        print("  all", y, out["by_year_all"].get(y))
        print("  c90", y, out["by_year_cov90"].get(y))
    print("2024 bottom3/top3:", out["y2024_cov90_top_bottom"])
    print("2024 fail90:", out["y2024_fail_cov90"])
    print("seg median shares:", out["y2024_cov90_segment_median_shares"])
    print("strata:", out["strata_2024"]["n_countries_D_GE4_by_age"], out["strata_2024"]["sex_labels"])


if __name__ == "__main__":
    main()
