# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat ESAW absence-duration manuscript v0.1.

All plotted values are read from the stage-2 outputs (results_stage2.json,
absence_duration_panel.csv) and asserted against the manuscript values.
Outputs: figures/Figure1-4.{png,tif} (600 dpi, TIFF RGB LZW),
figures/figure_sources.json, figures/figure_captions.md.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from scipy.stats import spearmanr

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(__file__).resolve().parent.parent
ST2 = BASE / "阶段2-Eurostat缺勤时长"
HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))["results"]
panel = pd.read_csv(ST2 / "absence_duration_panel.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
GREY = "#8C8C8C"
PURPLE = "#6A3D9A"

sources = {"manuscript": "Manuscript_draft_v0.1.md", "generated_by": "make_figures.py"}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


# ---------- shared data checks against the manuscript ----------
valid = panel[panel["valid_share"] == 1].copy()
assert len(panel) == 516 and panel["geo"].nunique() == 31
assert len(valid) == 485
cov90 = valid[valid["coverage_ratio"] >= 0.90]
assert len(cov90) == 317 and len(cov90[cov90["year"] != 2020]) == 297
assert len(cov90[cov90["year"] == 2020]) == 20
main = valid["main_90_ex2020"] == 1
assert int(main.sum()) == 297
n_main_countries = int(valid.loc[main, "geo"].nunique())
assert n_main_countries == 26
below90_frac = 1 - len(cov90) / len(valid)
assert abs(below90_frac - 0.3464) < 1e-4

cov = res["coverage"]
assert cov["n_valid"] == 485 and abs(cov["median"] - 0.9901) < 1e-9
assert abs(cov["q1"] - 0.8606) < 1e-9 and abs(cov["q3"] - 1.0) < 1e-9
assert abs(cov["min"] - 0.0217) < 1e-9 and abs(cov["max"] - 1.0004) < 1e-9
assert abs(cov["frac_ge_0.90"] - 0.6536) < 1e-9

by_year = {int(r["year"]): r for r in res["by_year"]}
assert by_year[2008]["cov90"]["n"] == 17 and abs(by_year[2008]["cov90"]["median"] - 0.3975) < 1e-9
assert abs(by_year[2008]["cov90"]["q1"] - 0.3405) < 1e-9 and abs(by_year[2008]["cov90"]["q3"] - 0.4684) < 1e-9
assert by_year[2024]["cov90"]["n"] == 19 and abs(by_year[2024]["cov90"]["median"] - 0.4603) < 1e-9
assert abs(by_year[2024]["cov90"]["q1"] - 0.3200) < 1e-9 and abs(by_year[2024]["cov90"]["q3"] - 0.5034) < 1e-9
assert abs(by_year[2020]["cov90"]["median"] - 0.4615) < 1e-9
assert abs(by_year[2012]["cov90"]["median"] - 0.4144) < 1e-9
assert abs(by_year[2015]["cov90"]["median"] - 0.4130) < 1e-9
assert abs(by_year[2018]["cov90"]["median"] - 0.4202) < 1e-9
assert abs(by_year[2023]["cov90"]["median"] - 0.4463) < 1e-9
assert abs(res["pooled_main"]["ex2020_cov90"]["median"] - 0.4151) < 1e-9
assert abs(res["pooled_main"]["incl2020_cov90"]["median"] - 0.4173) < 1e-9

y24 = valid[(valid["year"] == 2024) & (valid["coverage_ratio"] >= 0.90)].copy()
assert len(y24) == 19 and abs(y24["long21_share"].median() - 0.4603) < 0.0001
lo = y24.sort_values("long21_share").iloc[0]
hi = y24.sort_values("long21_share").iloc[-1]
assert lo["geo"] == "IE" and abs(lo["long21_share"] - 0.2417) < 1e-3
assert hi["geo"] == "BG" and abs(hi["long21_share"] - 0.7612) < 1e-3
seg24 = res["y2024_cov90_segment_medians"]
assert abs(seg24["D4-6"] - 0.1287) < 1e-9 and abs(seg24["D7-13"] - 0.2632) < 1e-9
assert abs(seg24["D14-20"] - 0.1449) < 1e-9 and abs(seg24["D21-M1"] - 0.0979) < 1e-9
assert abs(seg24["M1-3"] - 0.2101) < 1e-9 and abs(seg24["M3-6"] - 0.0712) < 1e-9
assert abs(seg24["D_GE183_PI"] - 0.0344) < 1e-9


# ---------- Figure 1. Sample construction flow diagram ----------
def box(ax, x, y, w, h, text, fc="#FFFFFF", ec="#333333", fs=9.0, weight="normal"):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.18",
                       linewidth=1.1, edgecolor=ec, facecolor=fc)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, linespacing=1.5,
            fontweight=weight)


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="-|>", mutation_scale=11,
                                 linewidth=1.1, color="#333333"))


fig, ax = plt.subplots(figsize=(6.8, 7.6))
ax.set_xlim(0, 10)
ax.set_ylim(0, 12)
ax.axis("off")

box(ax, 5.0, 11.15, 8.9, 1.35,
    "Eurostat ESAW hsw_mi02 · non-fatal accidents by days lost\n"
    "NACE A–C–N · 31 European countries, 2008–2024\n"
    "527 potential country-years (31 countries × 17 years)",
    fc="#EAF2FA", fs=8.6, weight="bold")
arrow(ax, 5.0, 10.4, 5.0, 9.75)
box(ax, 5.0, 9.15, 8.9, 1.05,
    "Any count reported\n516 country-years", fc="#FFFFFF", fs=8.7)
arrow(ax, 5.0, 8.6, 5.0, 7.95)
box(ax, 5.0, 7.3, 8.9, 1.15,
    "Excluded: all seven duration bands zero\n31 country-years (NO 11, DE 9, UK 5, HR 3, IS 3)",
    fc="#FBEEE6", fs=8.5)
arrow(ax, 5.0, 6.65, 5.0, 6.0)
box(ax, 5.0, 5.35, 8.9, 1.15,
    "Valid duration distribution\nseven bands sum > 0 and D_GE4 present\n485 country-years",
    fc="#FFFFFF", fs=8.7)
arrow(ax, 4.2, 4.7, 2.7, 4.05)
arrow(ax, 5.9, 4.7, 7.3, 4.05)
box(ax, 2.55, 3.15, 4.4, 1.55,
    "Coverage ≥ 0.90\n317 country-years\n(includes 20 in 2020)",
    fc="#E8F5EF", ec=GREEN, fs=8.4)
box(ax, 7.45, 3.15, 4.4, 1.55,
    "Coverage < 0.90\n168 country-years\n(excluded from main sample)",
    fc="#F7F7F7", ec=GREY, fs=8.4)
arrow(ax, 2.55, 2.3, 2.55, 1.6)
box(ax, 2.55, 0.85, 4.4, 1.35,
    "Exclude 2020\nbreak-flagged year\n(28 of 29 valid country-years)",
    fc="#FBEEE6", fs=8.3)
arrow(ax, 4.85, 0.85, 6.4, 0.85)
box(ax, 8.05, 0.85, 3.1, 1.35,
    "Main sample\n297 country-years\n26 countries",
    fc="#E8F5EF", ec=GREEN, fs=8.5, weight="bold")
save(fig, "Figure1", {
    "kind": "flow_diagram",
    "data": "absence_duration_panel.csv (valid_share, coverage_ratio, year) and results_stage2.json",
    "nodes": {
        "potential_country_years": 527,
        "any_count_reported": int(panel["total_n"].notna().sum()),
        "excluded_all_bands_zero": 31,
        "valid_country_years": int(len(valid)),
        "coverage_ge_0.90": int(len(cov90)),
        "coverage_lt_0.90": int(len(valid) - len(cov90)),
        "coverage_ge_0.90_2020": int(len(cov90[cov90["year"] == 2020])),
        "main_sample": int(main.sum()),
        "countries": int(valid.loc[main, "geo"].nunique()),
    },
})


# ---------- Figure 2. Annual median long-term absence share ----------
years = list(range(2008, 2025))
med = np.array([by_year[y]["cov90"]["median"] * 100 for y in years])
q1 = np.array([by_year[y]["cov90"]["q1"] * 100 for y in years])
q3 = np.array([by_year[y]["cov90"]["q3"] * 100 for y in years])
ncty = np.array([by_year[y]["cov90"]["n"] for y in years])
is2020 = np.array([y == 2020 for y in years])

fig, ax = plt.subplots(figsize=(6.9, 4.6))
ax.axvspan(2019.5, 2020.5, color="#EDEDED", zorder=0)
ax.errorbar(
    np.array(years)[~is2020], med[~is2020],
    yerr=[med[~is2020] - q1[~is2020], q3[~is2020] - med[~is2020]],
    fmt="o-", color=BLUE, ecolor=BLUE, elinewidth=1.1, capsize=2.6,
    markersize=4.2, linewidth=1.4, zorder=3, label="Median (Q1–Q3), coverage ≥ 0.90")
ax.errorbar(
    np.array(years)[is2020], med[is2020],
    yerr=[med[is2020] - q1[is2020], q3[is2020] - med[is2020]],
    fmt="s", color=ORANGE, ecolor=ORANGE, elinewidth=1.1, capsize=2.6,
    markersize=5.0, zorder=4, label="2020, break-flagged year (shown separately)")
ax.set_xlabel("Year (number of countries with coverage ≥ 0.90 below each tick)")
ax.set_ylabel("Long-term absence share (≥ 21 days, %)")
ax.set_xticks(years)
ax.set_xticklabels([f"{y}\n{n}" for y, n in zip(years, ncty)], fontsize=6.6)
ax.set_ylim(20, 68)
ax.set_yticks(np.arange(20, 66, 10))
ax.grid(axis="y", color="#E0E0E0", linewidth=0.6)
ax.axhline(res["pooled_main"]["ex2020_cov90"]["median"] * 100, color=GREY,
           linestyle="--", linewidth=0.9, zorder=2)
ax.plot([], [], color=GREY, linestyle="--", linewidth=0.9,
        label="Pooled median 2008–2024, excluding 2020 (0.4151)")
ax.set_title("Median long-term absence share across countries, 2008–2024", fontsize=10)
ax.legend(loc="upper left", frameon=False, fontsize=7.4)
save(fig, "Figure2", {
    "kind": "annual_distribution",
    "data": "results_stage2.json (by_year[].cov90) and absence_duration_panel.csv",
    "years": years,
    "median_pct": [round(float(x), 2) for x in med],
    "q1_pct": [round(float(x), 2) for x in q1],
    "q3_pct": [round(float(x), 2) for x in q3],
    "n_countries": ncty.tolist(),
    "flag_2020": True,
    "pooled_median_pct": 41.51,
    "all_valid_median_pct": [round(float(by_year[y]["all"]["median"] * 100), 2) for y in years],
})

# ---------- Figure 3. Country composition of duration bands, 2024 ----------
bands = [
    ("share_D4_6", "4–6 days", "#C6DBEF"),
    ("share_D7_13", "7–13 days", "#6BAED6"),
    ("share_D14_20", "14–20 days", "#2171B5"),
    ("share_D21_M1", "21 days–1 month", "#FDD0A2"),
    ("share_M1_3", "1–3 months", "#FD8D3C"),
    ("share_M3_6", "3–6 months", "#D94801"),
    ("share_D_GE183_PI", "≥6 months or permanent incapacity", "#7F2704"),
]
short_lab = {
    "share_D4_6": "4–6 d", "share_D7_13": "7–13 d", "share_D14_20": "14–20 d",
    "share_D21_M1": "21 d–1 mo", "share_M1_3": "1–3 mo", "share_M3_6": "3–6 mo",
    "share_D_GE183_PI": "≥6 mo / PI",
}
d3 = y24.sort_values("long21_share", ascending=True).reset_index(drop=True)
assert abs(d3["long21_share"].iloc[0] - 0.2417) < 1e-3
assert abs(d3["long21_share"].iloc[-1] - 0.7612) < 1e-3
band_sum = d3[[b[0] for b in bands]].sum(axis=1)
assert np.allclose(band_sum, 1.0, atol=1e-6)

fig, ax = plt.subplots(figsize=(6.9, 6.1))
left = np.zeros(len(d3))
ypos = np.arange(len(d3))
for col, lab, colr in bands:
    vals = d3[col].to_numpy() * 100
    ax.barh(ypos, vals, left=left, color=colr, edgecolor="white", linewidth=0.4,
            height=0.74, label=lab)
    left += vals
ax.axvline(res["pooled_main"]["ex2020_cov90"]["median"] * 100, color=GREY,
           linestyle="--", linewidth=0.9, zorder=5,
           label="Pooled median long-term share (0.4151)")
ax.set_yticks(ypos)
ax.set_yticklabels(d3["geo"].tolist(), fontsize=8.0)
ax.set_xlim(0, 100)
ax.set_xlabel("Share of accidents with a reported duration band (%)")
ax.set_ylabel("Country (ordered by long-term absence share, 2024)")
ax.set_title("Duration-band composition by country, 2024 (coverage ≥ 0.90, n = 19)")
ax.grid(axis="x", color="#E0E0E0", linewidth=0.6)
for i, r in d3.iterrows():
    ax.text(101.2, i, f"{r['long21_share'] * 100:.1f}", va="center", ha="left",
            fontsize=6.8, color="#333333")
ax.text(101.2, len(d3) - 0.35, "Long-term\nshare (%)", va="bottom", ha="left",
        fontsize=6.8, color="#333333")
ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.12), ncol=3,
          frameon=False, fontsize=6.8, handlelength=1.4, columnspacing=0.9)
save(fig, "Figure3", {
    "kind": "stacked_composition",
    "data": "absence_duration_panel.csv 2024 rows with coverage_ratio >= 0.90",
    "n_countries": int(len(d3)),
    "bands": [b[0] for b in bands],
    "band_labels": [b[1] for b in bands],
    "countries_ordered": d3["geo"].tolist(),
    "long21_share": [round(float(x), 4) for x in d3["long21_share"]],
    "band_shares_pct": {
        b[0]: [round(float(v), 2) for v in d3[b[0]]] for b in bands
    },
    "pooled_median_line": 41.51,
})

# ---------- Figure 4. Sex, age and incidence-rate scatter ----------
sex_by = res["strata_sex"]["by_year"]
age_by = res["strata_age"]["by_year_sel"]
assert abs(sex_by["2008"]["M"]["median"] - 0.3722) < 1e-9
assert abs(sex_by["2008"]["F"]["median"] - 0.3856) < 1e-9
assert abs(sex_by["2024"]["M"]["median"] - 0.4692) < 1e-9
assert abs(sex_by["2024"]["F"]["median"] - 0.4472) < 1e-9
age_keys = ["Y18-24", "Y25-34", "Y35-44", "Y45-54", "Y55-64"]
age_lab = ["18–24", "25–34", "35–44", "45–54", "55–64"]
assert abs(age_by["2008"]["Y18-24"]["median"] - 0.2684) < 1e-9
assert abs(age_by["2008"]["Y55-64"]["median"] - 0.4868) < 1e-9
assert abs(age_by["2015"]["Y18-24"]["median"] - 0.2923) < 1e-9
assert abs(age_by["2015"]["Y55-64"]["median"] - 0.5277) < 1e-9
assert abs(age_by["2024"]["Y18-24"]["median"] - 0.3182) < 1e-9
assert abs(age_by["2024"]["Y55-64"]["median"] - 0.5505) < 1e-9

d4 = y24.dropna(subset=["rate_rtsinc", "long21_share"]).copy()
assert len(d4) == 19
rho, pval = spearmanr(d4["long21_share"], d4["rate_rtsinc"])
assert abs(rho - (-0.4105)) < 5e-4, rho

fig = plt.figure(figsize=(7.0, 6.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.15], hspace=0.42, wspace=0.32)
ax1 = fig.add_subplot(gs[0, 0])
ax2 = fig.add_subplot(gs[0, 1])
ax3 = fig.add_subplot(gs[1, :])

w = 0.36
xs = np.arange(2)
men = [sex_by["2008"]["M"]["median"] * 100, sex_by["2024"]["M"]["median"] * 100]
wom = [sex_by["2008"]["F"]["median"] * 100, sex_by["2024"]["F"]["median"] * 100]
ax1.bar(xs - w / 2, men, width=w, color=BLUE, label="Men")
ax1.bar(xs + w / 2, wom, width=w, color=ORANGE, label="Women")
for x, a, b in zip(xs, men, wom):
    ax1.text(x - w / 2, a + 0.8, f"{a:.1f}", ha="center", va="bottom", fontsize=6.8)
    ax1.text(x + w / 2, b + 0.8, f"{b:.1f}", ha="center", va="bottom", fontsize=6.8)
ax1.set_xticks(xs)
ax1.set_xticklabels(["2008", "2024"])
ax1.set_ylim(0, 62)
ax1.set_ylabel("Long-term absence share (%)")
ax1.set_title("Sex", fontsize=9.5)
ax1.grid(axis="y", color="#E0E0E0", linewidth=0.6)
ax1.legend(frameon=False, fontsize=7.2, loc="upper left")

for yr, sty, colr in (("2008", "--", GREY), ("2015", "-.", GREEN), ("2024", "-", BLUE)):
    vals = [age_by[yr][k]["median"] * 100 for k in age_keys]
    ax2.plot(range(5), vals, marker="o", linestyle=sty, color=colr,
             markersize=3.6, linewidth=1.3, label=yr)
ax2.set_xticks(range(5))
ax2.set_xticklabels(age_lab, fontsize=7.4)
ax2.set_xlabel("Age group (years)")
ax2.set_ylabel("Long-term absence share (%)")
ax2.set_ylim(20, 62)
ax2.set_title("Age group", fontsize=9.5)
ax2.grid(axis="y", color="#E0E0E0", linewidth=0.6)
ax2.legend(frameon=False, fontsize=7.2, loc="upper left")

ax3.scatter(d4["rate_rtsinc"], d4["long21_share"] * 100, s=26, color=BLUE,
            edgecolor="white", linewidth=0.5, zorder=3)
xr = np.linspace(d4["rate_rtsinc"].min() * 0.95, d4["rate_rtsinc"].max() * 1.03, 50)
z = np.polyfit(d4["rate_rtsinc"], d4["long21_share"] * 100, 1)
ax3.plot(xr, np.polyval(z, xr), color=GREY, linestyle="--", linewidth=1.0, zorder=2)
for _, r in d4.iterrows():
    off = {
        "PL": (-20, -9), "HR": (4, 3), "IT": (5, -8), "FI": (-17, 2),
        "AT": (4, -10), "BG": (4, 2), "NL": (4, 2),
    }.get(r["geo"], (3, 2))
    ax3.annotate(r["geo"], (r["rate_rtsinc"], r["long21_share"] * 100),
                 textcoords="offset points", xytext=off, fontsize=6.2, color="#444444")
ax3.set_xlabel("Standardised incidence rate of non-fatal accidents (hsw_mi01, D_GE4, RT_SINC; per 100 000)")
ax3.set_ylabel("Long-term absence share (%)")
ax3.set_title("Association with total injury incidence, 2024 (n = 19)", fontsize=9.5)
ax3.grid(color="#E8E8E8", linewidth=0.6)
ax3.set_ylim(18, 84)
ax3.text(0.98, 0.04, f"Spearman ρ = {rho:.4f} (n = {len(d4)})",
         transform=ax3.transAxes, ha="right", va="bottom", fontsize=7.8, color="#333333")
save(fig, "Figure4", {
    "kind": "sex_age_scatter",
    "data": "results_stage2.json (strata_sex.by_year, strata_age.by_year_sel) and absence_duration_panel.csv 2024",
    "sex": {
        "years": [2008, 2024],
        "men_median_pct": men,
        "women_median_pct": wom,
    },
    "age": {
        "groups": age_keys,
        "medians_pct": {
            yr: [round(float(age_by[yr][k]["median"] * 100), 2) for k in age_keys]
            for yr in ("2008", "2015", "2024")
        },
    },
    "scatter": {
        "n": int(len(d4)),
        "spearman_rho": round(float(rho), 4),
        "points": [
            {"country": r["geo"], "rate_rtsinc": round(float(r["rate_rtsinc"]), 2),
             "long21_share_pct": round(float(r["long21_share"] * 100), 2)}
            for _, r in d4.iterrows()
        ],
    },
})

# ---------- captions & sources ----------
caps = """# Figure captions (Manuscript_draft_v0.1.md)

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_mi02 country-years for 31 countries, 2008–2024 (516 country-years with any count), 485 valid country-years with a duration distribution, coverage ≥0.90 selection, exclusion of 2020, and the 297 country-years in the main sample.
- **Figure 2.** Annual median long-term absence share (≥21 days) with interquartile range and number of countries, 2008–2024, for country-years with coverage ≥0.90; 2020 is shown separately.
- **Figure 3.** Long-term absence share by country in 2024 (coverage ≥0.90, n = 19), ordered by the national median, with the seven duration-band composition.
- **Figure 4.** Long-term absence share by sex and age group in 2008, 2015 and 2024, and scatter plot of the long-term absence share against the standardised non-fatal injury incidence rate in 2024 (Spearman −0.4105, n = 19).
"""
(OUT / "figure_captions.md").write_text(caps, encoding="utf-8")
sources["captions_file"] = "figure_captions.md"
sources["asserts"] = {
    "panel_rows": int(len(panel)),
    "valid_country_years": int(len(valid)),
    "coverage_ge_0.90": int(len(cov90)),
    "main_sample": int(main.sum()),
    "median_2008_pct": 39.75,
    "median_2024_pct": 46.03,
    "median_2024_IQR_pct": [32.00, 50.34],
    "pooled_median_ex2020_pct": 41.51,
    "y2024_segment_medians_pct": {k: round(v * 100, 2) for k, v in seg24.items()},
    "spearman_2024": round(float(rho), 4),
    "figure3_countries": int(len(d3)),
}
(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")

# ---------- console check ----------
print("Figure1 nodes:", sources["Figure1"]["nodes"])
print("Figure2 medians (%):", sources["Figure2"]["median_pct"])
print("Figure3 countries:", sources["Figure3"]["countries_ordered"][:3], "...",
      sources["Figure3"]["countries_ordered"][-3:])
print("Figure4 rho:", round(float(rho), 4), "p:", round(float(pval), 5),
      "n:", int(len(d4)))
print("ALL ASSERTIONS PASSED")
