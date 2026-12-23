# -*- coding: utf-8 -*-
"""round-007 候选 1 · 阶段 2 分层取数（只读 Eurostat dissemination API）。

取 hsw_mi02 的 sex=M/F（age=TOTAL）与 age 五岁组（sex=T）七段时长计数，
2008–2024 全部年份，缓存到 _cache/；供 build_absence_panel.py 离线计算分层初算。
不覆盖主查询缓存 hsw_mi02_NR_T.json（age=TOTAL、sex=T）。
"""
import json, urllib.request, urllib.parse, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
CACHE.mkdir(parents=True, exist_ok=True)
SEG7 = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
SEV9 = SEG7 + ["D_GE4", "FAT"]
YEARS = [str(y) for y in range(2008, 2025)]
BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_mi02?"


def fetch(params, tag):
    q = {"format": "JSON", "lang": "EN", "unit": "NR", "severity": SEV9, "time": YEARS}
    q.update(params)
    url = BASE + urllib.parse.urlencode(q, doseq=True)
    t0 = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
    (CACHE / (tag + ".json")).write_bytes(raw)
    d = json.loads(raw.decode("utf-8"))
    print(tag, "ok", round(time.time() - t0, 1), "s", len(raw), "bytes", len(d.get("value", {})), "values", d.get("size"))
    return d


def main():
    fetch({"sex": ["M", "F"], "age": "TOTAL"}, "hsw_mi02_NR_sex_MF")
    fetch({"sex": "T", "age": ["Y18-24", "Y25-34", "Y35-44", "Y45-54", "Y55-64"]}, "hsw_mi02_NR_age5")
    print("done")


if __name__ == "__main__":
    main()

