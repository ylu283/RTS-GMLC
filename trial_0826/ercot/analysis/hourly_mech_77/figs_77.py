#!/usr/bin/env python3
"""Prompt 77 §7 — figures F1–F7 (pdf vector + png 200 dpi) and FIGURES_77.md.

    cd trial_0826/ercot && /opt/anaconda3/envs/bogp-botorch/bin/python analysis/hourly_mech_77/figs_77.py

Inputs: committed compact tables, cached noise tables (F7 null curves),
`null_duration_*.csv`, `null_77.json`, `split_77.csv`, `bins_77.csv`,
`t1_t2_77.csv`, `weeks_77.csv`, `duration_77.csv`, `contrasts_77.json`.
Conventions: bold axis labels and bold tick labels; every drawn array is
asserted finite and of the expected length (`A`); colours fixed by role
(base black, bus-120 design blue, bus-2/75 design orange, six pro rata
grey); export positive; no dual y-axes.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_hourly_77 as bh  # noqa: E402
import null_77 as nl  # noqa: E402
import decompose_77 as dc  # noqa: E402

FIGS = HERE / "figs"
COL = {"base": "black", "a": "#0072B2", "b": "#E69F00", "extra": "#7f7f7f",
       "env": "#d9d9d9", "band": "#a6a6a6", "null": "#bdbdbd"}
plt.rcParams.update({"axes.labelweight": "bold", "axes.titleweight": "bold", "font.size": 9,
                     "legend.fontsize": 8, "axes.titlesize": 9.5, "pdf.fonttype": 42})
CAPTIONS = []


def A(x, n=None):
    x = np.asarray(x, dtype=float)
    assert np.isfinite(x).all(), "non-finite values in a drawn array"
    if n is not None:
        assert len(x) == n, f"array length {len(x)} != {n}"
    return x


def finish(ax):
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontweight("bold")


def save(fig, name, caption):
    if name != "F2" and not name.startswith("F5"):
        fig.tight_layout()
    fig.savefig(FIGS / f"{name}.pdf")
    fig.savefig(FIGS / f"{name}.png", dpi=200)
    plt.close(fig)
    CAPTIONS.append((name, caption))
    print("wrote", name)


def dur(x):
    return np.sort(np.asarray(x, dtype=float))[::-1]


def short(label):
    """Short design name for tick labels / legends."""
    return label.split(" (")[0].replace("methods_E_", "").replace("_s0_", " ")


# --------------------------------------------------------------------------
def f1(cname, c, tabs, base):
    n = bh.HOURS
    ranks = np.arange(1, n + 1)
    fig, axs = plt.subplots(2, 2, figsize=(9, 6.5))
    specs = [("curt_pool", "Pool curtailment, V1-counted (MW)"), ("pem_stream_total", "PEM stream (MW)"),
             ("l252_abs_frac", "L252 |flow| / 700 MW"), ("thermal_mw", "Thermal dispatch (MW)")]
    for ax, (sig, lab) in zip(axs.ravel(), specs):
        ax.plot(ranks, A(dur(base[sig]), n), color=COL["base"], lw=1.2, label="base_v3")
        ax.plot(ranks, A(dur(tabs[c["a"]][sig]), n), color=COL["a"], lw=1.2, label=c["a_label"])
        ax.plot(ranks, A(dur(tabs[c["b"]][sig]), n), color=COL["b"], lw=1.2, label=c["b_label"])
        for k, kl in zip(c["extra"], c["extra_label"]):
            ax.plot(ranks, A(dur(tabs[k][sig]), n), color=COL["extra"], lw=1.0, ls="--", label=kl)
        if sig == "l252_abs_frac":
            ax.axhline(0.99, color="red", lw=0.8, ls=":", label="0.99 (at limit)")
            ax.set_ylim(0, 1.3)
        ax.set_xlabel("Hour rank (sorted descending)")
        ax.set_ylabel(lab)
        ax.grid(alpha=0.3)
        finish(ax)
    axs[0, 0].legend(loc="upper right")
    fig.suptitle(f"F1 — contrast {c['title']}: duration curves, base vs designs", fontweight="bold")
    save(fig, f"F1_{cname}",
         f"F1 ({cname}). Duration curves (value sorted descending vs hour rank 1–8,760) of pool curtailment (`curt_pool`, "
         f"the V1-counted curtailment of the {len(json.loads((HERE / 'pool_77.json').read_text())['pool_members'])} pool units), "
         f"the PEM stream (`pem_stream_total`, the D1 stream of the twins), L252 loading (|flow| / 700 MW; dotted red line "
         f"= 0.99, the N4 threshold) and thermal dispatch. Runs: base_v3:1 (black), {c['a_label']} (blue), {c['b_label']} (orange)"
         + (f", {c['extra_label'][0]} (grey dashed)" if c["extra"] else "") + ". Units MW (hourly MW ≡ MWh).")


def f2(C, split):
    bars = nl.seed_bars()
    fig, axs = plt.subplots(1, 3, figsize=(12, 4.2), sharey=False)
    for ax, (cname, c) in zip(axs, C.items()):
        keys = [c["a"], c["b"]] + c["extra"]
        labels = [c["a_label"], c["b_label"]] + c["extra_label"]
        cols = [COL["a"], COL["b"]] + [COL["extra"]] * len(c["extra"])
        x = np.arange(len(keys))
        w = 0.2
        for i, k in enumerate(keys):
            r = split[split.key == k].iloc[0]
            vals = A([r.D1, r.sum_relief_pool, r.sum_displaced, r.dV1, r.sum_outside], 5)
            ax.bar(x[i] - 2 * w, vals[0] / 1e6, w, color=cols[i], alpha=0.35, edgecolor=cols[i], label="D1 stream" if i == 0 else None)
            ax.bar(x[i] - w, vals[1] / 1e6, w, color=cols[i], label="Σ relief_pool (absorbed)" if i == 0 else None)
            ax.bar(x[i], vals[2] / 1e6, w, color=cols[i], hatch="//", alpha=0.7, label="Σ displaced" if i == 0 else None)
            ax.bar(x[i] + w, vals[3] / 1e6, w, color="black", alpha=0.6, label="ΔV1 (design − base)" if i == 0 else None)
            ax.bar(x[i] + 2 * w, vals[4] / 1e6, w, color="white", edgecolor="black", hatch="..", label="Σ outside" if i == 0 else None)
            ax.errorbar(x[i] + 2 * w, vals[4] / 1e6, yerr=bars["V1"] / 1e6, color="red", capsize=3, lw=1,
                        label="± B_V1^seed" if i == 0 else None)
        ax.axhline(0, color="black", lw=0.6)
        ax.set_xticks(x)
        ax.set_xticklabels([short(l) for l in labels], rotation=12, fontsize=8)
        ax.set_ylabel("Annual energy (TWh)")
        ax.set_title(f"contrast {c['title']}")
        ax.grid(alpha=0.3, axis="y")
        finish(ax)
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=6, fontsize=7.5, frameon=False, bbox_to_anchor=(0.5, 0.0))
    fig.suptitle("F2 — stream split: D1 = Σ relief_pool + Σ displaced;  ΔV1 = −Σ relief_pool + Σ outside", fontweight="bold")
    fig.subplots_adjust(bottom=0.22, wspace=0.32, left=0.06, right=0.99, top=0.86)
    save(fig, "F2",
         "F2. Stream-split waterfall per design (each vs base_v3:1), one panel per contrast. For every design: the D1 stream "
         "(light), the part that relieved V1-counted pool curtailment (Σ relief_pool, solid = 'absorbed'), the part drawn from "
         "wind the base delivered (Σ displaced, hatched), the annual ΔV1 (design − base, dark) and Σ outside (dotted, with the "
         f"± B_V1^seed bar of {bars['V1']:,.0f} MWh in red). Exact identities: D1 = Σ relief_pool + Σ displaced and "
         "ΔV1 = −Σ relief_pool + Σ outside hold hour by hour (asserted). Units TWh.")


def f3(cname, c, nj):
    n = bh.HOURS
    ranks = np.arange(1, n + 1)
    dur_t = pd.read_csv(HERE / "duration_77.csv")
    fig, axs = plt.subplots(2, 2, figsize=(9, 6.5))
    specs = [("curt_pool", "Δ pool curtailment (MW)"), ("total_cost", "Δ total cost ($/h)"),
             ("transitions", "Δ unit state transitions (per h)")]
    for ax, (sig, lab) in zip(axs.ravel()[:3], specs):
        nd = pd.read_csv(HERE / f"null_duration_{sig}.csv")
        ax.fill_between(ranks, A(nd["min"], n), A(nd["max"], n), color=COL["env"], label="seed null min–max (48 series)")
        ax.fill_between(ranks, A(nd["p05"], n), A(nd["p95"], n), color=COL["band"], label="seed null p05–p95")
        ax.plot(ranks, A(dur_t[f"{cname}__{sig}"], n), color=COL["a"], lw=1.2, label=f"Δ(a − b): {short(c['a_label'])} − {short(c['b_label'])}")
        ax.axhline(0, color="black", lw=0.6)
        ax.set_xlabel("Hour rank (Δ sorted descending)")
        ax.set_ylabel(lab)
        ax.grid(alpha=0.3)
        finish(ax)
    ax = axs[1, 1]
    cum = A(dur_t[f"{cname}__cum_l252_at_limit"], n)
    ax.plot(np.arange(n), cum, color=COL["a"], lw=1.2, label="cumulative Σ (at_limit_a − at_limit_b)")
    m = nj["atlimit_max_abs_net"]
    ax.axhline(m, color="grey", lw=0.9, ls="--", label=f"± seed null max |net| = {m}")
    ax.axhline(-m, color="grey", lw=0.9, ls="--")
    ax.axhline(0, color="black", lw=0.6)
    ax.set_xlabel("Hour index t (0 … 8,759)")
    ax.set_ylabel("Cumulative Δ at-limit hours (count)")
    ax.grid(alpha=0.3)
    finish(ax)
    axs[0, 0].legend(loc="lower left", fontsize=7)
    ax.legend(loc="best", fontsize=7)
    fig.suptitle(f"F3 — contrast {c['title']}: Δ(a − b) duration curves against the seed-noise null", fontweight="bold")
    save(fig, f"F3_{cname}",
         f"F3 ({cname}). Δ-series a − b with a = {c['a_label']} and b = {c['b_label']}, both identity v3. Three panels: the "
         "Δ-series sorted descending (duration curve) for pool curtailment, total cost and thermal unit state transitions, "
         "each with the §4 seed-noise band (light grey = min–max envelope over the 48 oriented seed-pair series, the noise "
         "criterion; grey = p05–p95 inner band). Fourth panel: the cumulative difference of the L252 at-limit indicator "
         f"(|flow| ≥ 693 MW) vs hour index, with the §4.3 null max |net count| = {nj['atlimit_max_abs_net']} as dashed lines "
         f"(max hours that differ in a seed pair: {nj['atlimit_max_hours_differ']}). Units MW, $/h, transitions/h, hours.")


def f4(cname, c, bins):
    fig, axs = plt.subplots(2, 2, figsize=(9.5, 6.5))
    for i, obj in enumerate(("V1", "E1")):
        for j, kind in enumerate(("curt_bin", "l252_bin")):
            ax = axs[i, j]
            scale, unit = (1e3, "GWh") if obj == "V1" else (1e6, "M$")
            ta = bins[(bins.contrast == cname) & (bins.pair == "a-base") & (bins.obj == obj) & (bins.kind == kind)]
            tb = bins[(bins.contrast == cname) & (bins.pair == "b-base") & (bins.obj == obj) & (bins.kind == kind)]
            labels = list(ta["bin"])
            x = np.arange(len(labels))
            w = 0.35
            for off, t, col, lab in ((-w / 2, ta, COL["a"], c["a_label"]), (w / 2, tb, COL["b"], c["b_label"])):
                v = A(t["sum"], len(labels)) / scale
                ax.bar(x + off, v, w, color=col, label=lab.split(" (")[0])
                lo, hi = A(t["null_min"], len(labels)) / scale, A(t["null_max"], len(labels)) / scale
                p5, p95 = A(t["null_p05"], len(labels)) / scale, A(t["null_p95"], len(labels)) / scale
                ax.vlines(x + off, lo, hi, color="black", lw=0.8)
                ax.vlines(x + off, p5, p95, color="black", lw=2.5)
            ax.axhline(0, color="black", lw=0.6)
            ax.set_xticks(x)
            ax.set_xticklabels(labels)
            ax.set_xlabel({"curt_bin": "Base pool curtailment bin (MW)", "l252_bin": "Base L252 loading bin (|flow| / 700)"}[kind])
            ax.set_ylabel(f"Σ Δ{obj} (design − base), {unit}")
            ax.grid(alpha=0.3, axis="y")
            finish(ax)
    axs[0, 0].legend(fontsize=7)
    fig.suptitle(f"F4 — contrast {c['title']}: binned ΔV1 and ΔE1 (whiskers = seed null)", fontweight="bold")
    save(fig, f"F4_{cname}",
         f"F4 ({cname}). Σ of the hourly Δ (design − base_v3:1) of V1 (`curt_nonpem_total`, GWh) and E1 (`total_cost`, M$) "
         f"by bins defined on the base: `curt_bin` (base pool curtailment 0 / (0, 500] / (500, 2000] / > 2000 MW) and `l252_bin` "
         f"(base |flow| / 700 < 0.8 / [0.8, 0.99) / ≥ 0.99). Blue = {c['a_label']}, orange = {c['b_label']}. Whiskers: the §4.6 "
         "mirrored seed null (bins on the subtrahend), thin = min–max of the 48 oriented bin sums, thick = p05–p95.")


def f5(cname, c, tabs, base, weeks):
    w1, w2 = weeks["week1"], weeks["week2"]
    fig, axs = plt.subplots(5, 2, figsize=(11, 11), sharex="col")
    hrs = np.arange(168)
    for j, (ws, t0, t1) in enumerate((w1, w2)):
        sl = slice(t0, t1)
        a, b = tabs[c["a"]], tabs[c["b"]]
        ax = axs[0, j]
        ax.plot(hrs, A(base["wind_avail_b120"].to_numpy()[sl], 168), color="black", lw=1, label="wind avail bus 120 (3 slate sites)")
        ax.plot(hrs, A((base["wind_avail_b2"] + base["wind_avail_b75"]).to_numpy()[sl], 168), color="black", lw=1, ls="--",
                label="wind avail bus 2 + 75 (3 slate sites)")
        ax.set_ylabel("Wind avail (MW)")
        ax.set_title(f"week {j + 1}: Mon {ws} (Σ|Δ{c['headline']}| rank {1 if j == 0 else 26} of 51)")
        ax = axs[1, j]
        ax.plot(hrs, A(base["curt_pool"].to_numpy()[sl], 168), color=COL["base"], lw=1, label="base")
        ax.plot(hrs, A(a["curt_pool"].to_numpy()[sl], 168), color=COL["a"], lw=1, label=c["a_label"].split(" (")[0])
        ax.plot(hrs, A(b["curt_pool"].to_numpy()[sl], 168), color=COL["b"], lw=1, label=c["b_label"].split(" (")[0])
        ax.set_ylabel("Pool curtailment (MW)")
        ax = axs[2, j]
        ax.plot(hrs, A(a["pem_stream_total"].to_numpy()[sl], 168), color=COL["a"], lw=1)
        ax.plot(hrs, A(b["pem_stream_total"].to_numpy()[sl], 168), color=COL["b"], lw=1)
        ax.set_ylabel("PEM stream (MW)")
        ax = axs[3, j]
        ax.plot(hrs, A(base["l252_export"].to_numpy()[sl] / 700, 168), color=COL["base"], lw=1)
        ax.plot(hrs, A(a["l252_export"].to_numpy()[sl] / 700, 168), color=COL["a"], lw=1)
        ax.plot(hrs, A(b["l252_export"].to_numpy()[sl] / 700, 168), color=COL["b"], lw=1)
        ax.axhline(0.99, color="red", lw=0.8, ls=":")
        ax.set_ylabel("L252 export / 700 (export +)")
        ax = axs[4, j]
        ax.plot(hrs, A(base["thermal_mw"].to_numpy()[sl], 168), color=COL["base"], lw=1)
        ax.plot(hrs, A(a["thermal_mw"].to_numpy()[sl], 168), color=COL["a"], lw=1)
        ax.plot(hrs, A(b["thermal_mw"].to_numpy()[sl], 168), color=COL["b"], lw=1)
        ax.set_ylabel("Thermal dispatch (MW)")
        ax.set_xlabel("Hour of week (0 = Mon 00:00)")
        for r in range(5):
            axs[r, j].grid(alpha=0.3)
            finish(axs[r, j])
    # same y-limits across the two weeks
    for r in range(5):
        lo = min(axs[r, 0].get_ylim()[0], axs[r, 1].get_ylim()[0])
        hi = max(axs[r, 0].get_ylim()[1], axs[r, 1].get_ylim()[1])
        axs[r, 0].set_ylim(lo, hi)
        axs[r, 1].set_ylim(lo, hi)
    h1, l1 = axs[0, 0].get_legend_handles_labels()
    h2, l2 = axs[1, 0].get_legend_handles_labels()
    fig.suptitle(f"F5 — contrast {c['title']}: representative weeks", fontweight="bold")
    fig.tight_layout(rect=[0, 0.035, 1, 0.98])
    fig.legend(h1 + h2, l1 + l2, loc="lower center", ncol=5, fontsize=7.5, frameon=False, bbox_to_anchor=(0.5, 0.0))
    save(fig, f"F5_{cname}",
         f"F5 ({cname}). Two full Mon 00:00 – Sun 23:00 weeks of 2019 (51 candidates from 2019-01-07 to 2019-12-29): week 1 "
         f"(left, Mon {w1[0]}) has the largest Σ|Δ{c['headline']}(a − b)| of the 51, week 2 (right, Mon {w2[0]}) is the 26th. "
         "Rows: wind availability of the three bus-120 slate sites (solid) and of the three bus-2/75 slate sites (dashed), "
         "input data; pool curtailment (base black, a blue, b orange); PEM stream (a, b); L252 export / 700 (export positive, "
         "dotted red = 0.99); thermal dispatch. Same y-axes for the two weeks; units MW.")


def f6(cname, c, tabs, base, t12, null_slope):
    r = t12[t12.contrast == cname].iloc[0]
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
    ax = axs[0]
    cats = ["stay pinned", "unpinned", "newly pinned"]
    x = np.arange(3)
    va = A([r.a_stay_pinned, r.a_unpinned, r.a_newly_pinned], 3)
    vb = A([r.b_stay_pinned, r.b_unpinned, r.b_newly_pinned], 3)
    ax.bar(x - 0.18, va, 0.36, color=COL["a"], label=c["a_label"].split(" (")[0])
    ax.bar(x + 0.18, vb, 0.36, color=COL["b"], label=c["b_label"].split(" (")[0])
    ax.axhline(r.null_max_hours_differ, color="grey", ls="--", lw=0.9, label=f"seed null max hours differ = {int(r.null_max_hours_differ)}")
    ax.set_xticks(x)
    ax.set_xticklabels(cats)
    ax.set_ylabel(f"Hours (base at-limit hours = {int(r.base_at_limit_hours):,})")
    ax.set_yscale("log")
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3, axis="y")
    finish(ax)
    ax = axs[1]
    at = base["l252_at_limit"].to_numpy() == 1
    n = int(at.sum())
    for k, col, lab, sl, ic in ((c["a"], COL["a"], c["a_label"], r.a_lmp_slope_per_MW, r.a_lmp_intercept),
                                (c["b"], COL["b"], c["b_label"], r.b_lmp_slope_per_MW, r.b_lmp_intercept)):
        xx = A(tabs[k]["pem_stream_total"].to_numpy()[at], n)
        yy = A((tabs[k]["lmp_spread"] - base["lmp_spread"]).to_numpy()[at], n)
        ax.scatter(xx, yy, s=3, alpha=0.25, color=col)
        xs = np.linspace(0, xx.max(), 50)
        ax.plot(xs, A(ic + sl * xs, 50), color=col, lw=1.5, label=f"{lab.split(' (')[0]}: slope {sl:.4f} $/MWh per MW")
    ax.set_xlabel("PEM stream (MW), base at-limit hours")
    ax.set_ylabel("Δ LMP spread (load-weighted − Knox City), $/MWh")
    ax.set_title(f"null slope spread (48 seed series): [{null_slope['min']:.4f}, {null_slope['max']:.4f}]", fontsize=8.5)
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    finish(ax)
    fig.suptitle(f"F6 — contrast {c['title']}: T2 description (gate closed: all slate buses share the L252 PTDF)", fontweight="bold")
    save(fig, f"F6_{cname}",
         f"F6 ({cname}). Left: the base's {int(r.base_at_limit_hours):,} L252 at-limit hours (|flow| ≥ 693 MW) classified per "
         f"design as stay-pinned or unpinned, plus hours newly pinned outside that set (log scale); dashed = §4.3 seed-null max "
         f"hours that differ ({int(r.null_max_hours_differ)}). Right: Δ LMP spread (design − base; spread = load-weighted mean LMP "
         f"− Knox City LMP) vs the design's PEM stream over the base at-limit hours, with the least-squares slope per design; "
         f"the seed-null slope spread is [{null_slope['min']:.4f}, {null_slope['max']:.4f}] $/MWh per MW. Blue = {c['a_label']}, "
         f"orange = {c['b_label']}. The T2 gate is closed (PTDF difference 0.0), so this panel is description.")


def f7(C, tabs, noise_tabs):
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4.2))
    x = np.arange(1, bh.HOURS + 1) / bh.HOURS
    for ax, obj in zip(axs, ("V1", "E1")):
        sig = dc.OBJ_SIG[obj]
        first = True
        for d, i, j in nl.oriented_pairs():
            if i < j:
                v = np.abs(noise_tabs[i][sig].to_numpy() - noise_tabs[j][sig].to_numpy())
                lor = A(np.cumsum(np.sort(v)[::-1]) / v.sum(), bh.HOURS)
                ax.plot(x, lor, color=COL["null"], lw=0.6, label="seed null (24 pairs)" if first else None)
                first = False
        for (cname, c), ls in zip(C.items(), ("-", "--", ":")):
            v = np.abs(tabs[c["a"]][sig].to_numpy() - tabs[c["b"]][sig].to_numpy())
            lor = A(np.cumsum(np.sort(v)[::-1]) / v.sum(), bh.HOURS)
            ax.plot(x, lor, color=COL["a"], ls=ls, lw=1.4, label=f"contrast {cname}: Δ{obj}(a − b)")
        ax.axvline(0.05, color="red", lw=0.8, ls=":", label="top 5 % of hours (438)")
        ax.set_xlabel("Share of hours (sorted by |Δ| descending)")
        ax.set_ylabel(f"Cumulative share of Σ_h |Δ{obj}(h)|")
        ax.set_xscale("log")
        ax.set_xlim(1 / bh.HOURS, 1)
        ax.set_ylim(0, 1.02)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=7, loc="lower right")
        finish(ax)
    fig.suptitle("F7 — concentration (Lorenz) curves of |Δ| for V1 and E1, contrasts vs the seed null", fontweight="bold")
    save(fig, "F7",
         "F7. Lorenz (concentration) curves: cumulative share of Σ_h |Δ(h)| vs the share of hours, hours sorted by |Δ| "
         "descending (log x). Left V1 (`curt_nonpem_total`), right E1 (`total_cost`). Blue lines: the three contrasts' Δ(a − b) "
         "(P solid, U dashed, B dotted); grey: the 24 distinct seed-pair null curves; dotted red: the top 5 % of hours (438). "
         "A contrast curve above the null band means the annual difference is carried by fewer hours than seed chatter is.")


def main(argv=None):
    FIGS.mkdir(exist_ok=True)
    C = dc.contrasts()
    base = bh.load_compact(bh.BASE_KEY)
    keys = sorted({k for c in C.values() for k in [c["a"], c["b"]] + c["extra"]})
    tabs = {k: bh.load_compact(k) for k in keys}
    split = pd.read_csv(HERE / "split_77.csv")
    bins = pd.read_csv(HERE / "bins_77.csv")
    t12 = pd.read_csv(HERE / "t1_t2_77.csv")
    nj = json.loads((HERE / "null_77.json").read_text())
    cj = json.loads((HERE / "contrasts_77.json").read_text())
    for cname, c in C.items():
        f1(cname, c, tabs, base)
        f3(cname, c, nj)
        f4(cname, c, bins)
        f5(cname, c, tabs, base, cj["contrasts"][cname]["weeks"])
        if cname in ("P", "U"):
            f6(cname, c, tabs, base, t12, cj["null_lmp_slope"])
    f2(C, split)
    noise_tabs = nl.load_noise()
    f7(C, tabs, noise_tabs)
    L = ["# FIGURES_77 — captions (prompt 77 §7)", "",
         "All figures: matplotlib, vector pdf + 200-dpi png in `figs/`; bold axis labels and bold tick labels; every drawn array "
         "asserted finite and of the expected length before the plot call. Colours fixed by role: base_v3:1 black; the bus-120 "
         "design (a) blue; the bus-2/75 design (b) orange; six pro rata grey dashed; seed-null min–max envelope light grey, "
         "p05–p95 inner band grey. Sign convention: L252 export positive (export = −Flow, Flow positive 87 → 120). Baseline for "
         "every design-vs-base quantity: base_v3:1 (identity v3, no PEM). No dual y-axes.", ""]
    for name, cap in CAPTIONS:
        L += [f"## {name}", "", cap, ""]
    (HERE / "FIGURES_77.md").write_text("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
