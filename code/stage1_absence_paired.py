# -*- coding: utf-8 -*-
"""round-007 候选 1 · 阶段 1 补充核查：账目对齐、旗标归属、与总发生率同国同年配对初算。

离线读 _cache/hsw_mi02_NR_T.json；另只读取 hsw_mi01 RT_SINC（age=TOTAL，D_GE4）缓存到 _cache。
输出 supplemental_absence.json。
"""
import json, urllib.request, urllib.parse, collections, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "supplemental_absence.json"
SEG7 = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG21 = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]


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
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return round(num / den, 4) if den else None


def main():
    d = json.loads((CACHE / "hsw_mi02_NR_T.json").read_text(encoding="utf-8"))
    rows = unpack(d)
    status = d.get("status") or {}
    pos2rec = {p: rec for p, rec, _ in rows}
    all_cy = set()
    data = collections.defaultdict(dict)
    geo0 = collections.Counter()
    for p, rec, v in rows:
        g = rec["geo"]
        if not is_country(g):
            grid = "aggregate"
        else:
            grid = "country"
        geo0[grid] += 1
        if is_country(g):
            all_cy.add((g, rec["time"]))
            data[(g, rec["time"])][rec["severity"]] = float(v)
    valid = set()
    for k, dd in data.items():
        if sum(dd.get(s, 0.0) or 0.0 for s in SEG7) > 0 and dd.get("D_GE4"):
            valid.add(k)
    dropped = sorted(all_cy - valid)
    flag_geo = collections.Counter()
    flag_gran = collections.Counter()
    for k, fl in status.items():
        rec = pos2rec[int(k)]
        flag_gran["aggregate" if not is_country(rec["geo"]) else "country"] += 1
        if is_country(rec["geo"]):
            flag_geo[fl] += 1

    # 覆盖≥90 的共同国家趋势（2008 与 2024 同时满足门槛）
    def cov_ok(g, t):
        dd = data.get((g, t), {})
        ss = sum(dd.get(s, 0.0) or 0.0 for s in SEG7)
        dd4 = dd.get("D_GE4")
        return bool(dd4 and ss > 0 and ss / dd4 >= 0.90)
    def l21(g, t):
        dd = data[(g, t)]
        ss = sum(dd.get(s, 0.0) or 0.0 for s in SEG7)
        return sum(dd.get(s, 0.0) or 0.0 for s in LONG21) / ss

    both_08_24 = sorted(g for g in {k[0] for k in data}
                        if cov_ok(g, "2008") and cov_ok(g, "2024"))
    paired = []
    for g in both_08_24:
        paired.append({"geo": g, "long21_2008": round(l21(g, "2008"), 4),
                       "long21_2024": round(l21(g, "2024"), 4),
                       "delta": round(l21(g, "2024") - l21(g, "2008"), 4)})
    deltas = [x["delta"] for x in paired]

    # 同国同年配对：long21 份额（覆盖≥90）与 hsw_mi01 D_GE4 RT_SINC 总发生率
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_mi01?" + urllib.parse.urlencode({
        "format": "JSON", "lang": "EN", "unit": "RT_SINC", "nace_r2": "A_C-N", "sex": "T",
        "severity": "D_GE4", "age": "TOTAL", "time": [str(y) for y in range(2008, 2025)]}, doseq=True)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
    (CACHE / "hsw_mi01_DGE4_TOTAL_RTSINC.json").write_bytes(raw)
    d1 = json.loads(raw.decode("utf-8"))

    def unpack_simple(d):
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
        out = {}
        for k, v in d.get("value", {}).items():
            pos = int(k)
            rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
            if is_country(rec["geo"]):
                out[(rec["geo"], rec["time"])] = float(v)
        return out

    rates = unpack_simple(d1)
    pairs = []
    for (g, t), dd in data.items():
        if not cov_ok(g, t):
            continue
        r0 = rates.get((g, t))
        if r0 is None:
            continue
        pairs.append((t, g, l21(g, t), r0))
    by_year = {}
    for t in sorted({x[0] for x in pairs}):
        sub = [x for x in pairs if x[0] == t]
        by_year[t] = {"n": len(sub), "spearman": spearman([x[2] for x in sub], [x[3] for x in sub])}
    per_geo = collections.defaultdict(list)
    for t, g, sh, r0 in pairs:
        per_geo[g].append((sh, r0))
    geo_rho = {g: spearman([x[0] for x in v], [x[1] for x in v])
               for g, v in per_geo.items() if len(v) >= 8}

    out = {
        "generated": "2026-12-23",
        "accounting": {
            "country_rows_any_severity": len(all_cy),
            "country_years_with_segments_and_D_GE4": len(valid),
            "dropped_country_years": [list(x) + [sorted(data[x].keys())] for x in dropped],
            "n_aggregate_rows": geo0["aggregate"],
        },
        "flags": {
            "country_cells_by_flag": dict(flag_geo),
            "cells_by_granularity": dict(flag_gran),
        },
        "paired_2008_2024_cov90": {
            "countries": both_08_24,
            "n": len(paired),
            "median_delta": round(st.median(deltas), 4) if deltas else None,
            "n_positive": sum(1 for d_ in deltas if d_ > 0),
            "median_2008": round(st.median([x["long21_2008"] for x in paired]), 4) if paired else None,
            "median_2024": round(st.median([x["long21_2024"] for x in paired]), 4) if paired else None,
        },
        "paired_long21_vs_total_rate": {
            "n_pairs": len(pairs),
            "spearman_annual": by_year,
            "spearman_per_country_ge8y": geo_rho,
        },
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1)[:5000])


if __name__ == "__main__":
    main()
