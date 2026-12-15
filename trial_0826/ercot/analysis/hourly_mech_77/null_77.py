#!/usr/bin/env python3
"""Prompt 77 §4 — seed-noise null for hourly differences from noise_seed_E:1…16.

    cd trial_0826/ercot && /opt/anaconda3/envs/bogp-botorch/bin/python analysis/hourly_mech_77/null_77.py

Reads only the cached compact tables (`hourly_77/cache/noise_seed_E__<i>.csv.gz`),
`build_info_77.json` (hour-0 OFF counts) and `NOISE_SEED_E.md` is NOT parsed:
B_j^seed come from `analysis/noise_v3/ercot_noise_seed.json` (re-read, not copied).
Writes `null_duration_<signal>.csv`, `null_bins_<kind>.csv`, `null_atlimit_77.csv`,
`null_annual_77.csv`, `null_conc_77.csv`, `null_77.json`, `NULL_77.md`.
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_hourly_77 as bh  # noqa: E402

SIGNALS = ["curt_nonpem_total", "curt_pool", "pem_stream_total", "total_cost", "var_cost",
           "fixed_cost", "thermal_mw", "transitions", "l252_export", "lmp_spread"]
DESIGNS = {"q10": [1, 2, 3, 4], "q37": [5, 6, 7, 8], "q63": [9, 10, 11, 12], "q90": [13, 14, 15, 16]}
REPLICATE_OF = {"q10": "n0_E:25", "q37": "n0_E:29", "q63": "n0_E:46", "q90": "n0_E:4"}
TOP_SHARE = 0.05
OBJ_SIGNAL = {"V1": "curt_nonpem_total", "E1": "total_cost", "R4": "transitions", "N4": "l252_at_limit"}
SEED_JSON = bh.ERCOT / "analysis" / "noise_v3" / "ercot_noise_seed.json"

CURT_EDGES = [-np.inf, 0.0, 500.0, 2000.0, np.inf]
CURT_LABELS = ["0", "(0, 500]", "(500, 2000]", "> 2000"]
L252_EDGES = [-np.inf, 0.8, 0.99, np.inf]
L252_LABELS = ["< 0.8", "[0.8, 0.99)", ">= 0.99"]
B120_PMAX = 185.3999876467921 + 578.9999877407346 + 746.3999877635443


def seed_bars(path=SEED_JSON):
    """B_j^seed for V1, E1, R4, N4 from ercot_noise_seed.json (`bars.<id>.B_seed`; re-read, not copied)."""
    j = json.loads(Path(path).read_text())
    out = {k: float(j["bars"][k]["B_seed"]) for k in ("V1", "E1", "R4", "N4")}
    assert all(v > 0 for v in out.values()), out
    return out


# --------------------------------------------------------------------------
# bins (shared with decompose_77 through import)
# --------------------------------------------------------------------------
def wind_edges(base):
    """Quartile edges of base wind_avail_b120 / Σ pmax(163, 270, 274)."""
    x = base["wind_avail_b120"].to_numpy() / B120_PMAX
    return np.quantile(x, [0.25, 0.5, 0.75])


def bin_labels(ref, wedges):
    """The four bin labellings of §5.2 on the reference frame `ref`."""
    curt = pd.cut(ref["curt_pool"], CURT_EDGES, labels=CURT_LABELS, right=True)
    l252 = pd.cut(ref["l252_abs_frac"], L252_EDGES, labels=L252_LABELS, right=False)
    w = ref["wind_avail_b120"].to_numpy() / B120_PMAX
    wq = np.digitize(w, wedges)            # 0..3
    wind = pd.Categorical([f"Q{i + 1}" for i in wq], categories=[f"Q{i}" for i in range(1, 5)])
    month = pd.Categorical(pd.to_datetime(ref["date"]).dt.month.astype(int).to_numpy(),
                           categories=list(range(1, 13)))
    return {"curt_bin": curt, "l252_bin": l252, "wind_bin": wind, "month": month}


def bin_sums(delta, labels):
    out = {}
    for kind, lab in labels.items():
        s = pd.Series(delta).groupby(pd.Categorical(lab), observed=False).sum()
        out[kind] = s
    return out


# --------------------------------------------------------------------------
def load_noise():
    tabs = {}
    for d, idxs in DESIGNS.items():
        for i in idxs:
            tabs[i] = bh.load_compact(f"noise_seed_E:{i}")
    return tabs


def oriented_pairs():
    """48 (design, i, j) ordered seed pairs; 24 distinct differences."""
    out = []
    for d, idxs in DESIGNS.items():
        for i, j in itertools.permutations(idxs, 2):
            out.append((d, i, j))
    return out


def main(argv=None):
    tabs = load_noise()
    info = {r["key"]: r for r in json.loads((HERE / "build_info_77.json").read_text())}
    base = bh.load_compact(bh.BASE_KEY)
    wedges = wind_edges(base)
    pairs = oriented_pairs()
    assert len(pairs) == 48
    bars = seed_bars()
    summary = {"n_series": 48, "n_distinct": 24, "n_eff_approx": 12, "B_seed": bars,
               "wind_edges_base": [float(x) for x in wedges]}

    # 1–2: duration-curve bands
    ranks = np.arange(1, bh.HOURS + 1)
    for sig in SIGNALS:
        S = np.empty((48, bh.HOURS))
        for r, (d, i, j) in enumerate(pairs):
            S[r] = np.sort(tabs[i][sig].to_numpy() - tabs[j][sig].to_numpy())[::-1]
        assert np.isfinite(S).all()
        out = pd.DataFrame({"rank": ranks, "min": S.min(0), "p05": np.quantile(S, 0.05, axis=0),
                            "p50": np.quantile(S, 0.50, axis=0), "p95": np.quantile(S, 0.95, axis=0),
                            "max": S.max(0)})
        for d in DESIGNS:
            rows = [r for r, p in enumerate(pairs) if p[0] == d]
            out[f"min_{d}"] = S[rows].min(0)
            out[f"max_{d}"] = S[rows].max(0)
        out.to_csv(HERE / f"null_duration_{sig}.csv", index=False)
        # sign symmetry: sorted(-x) reversed == -sorted(x)
        chk = [r for r, p in enumerate(pairs) if p[0] == "q10" and (p[1], p[2]) == (1, 2)][0]
        chk2 = [r for r, p in enumerate(pairs) if p[0] == "q10" and (p[1], p[2]) == (2, 1)][0]
        assert np.allclose(S[chk], -S[chk2][::-1], atol=1e-6)

    # 3: indicator null (24 distinct pairs)
    at = []
    for d, i, j in pairs:
        if i < j:
            a, b = tabs[i]["l252_at_limit"].to_numpy(), tabs[j]["l252_at_limit"].to_numpy()
            at.append({"design": d, "replicate_of": REPLICATE_OF[d], "i": i, "j": j,
                       "hours_differ": int((a != b).sum()), "net_count": int((a - b).sum()),
                       "N4_i": int(a.sum()), "N4_j": int(b.sum())})
    at = pd.DataFrame(at)
    at.to_csv(HERE / "null_atlimit_77.csv", index=False)
    summary["atlimit_max_hours_differ"] = int(at.hours_differ.max())
    summary["atlimit_max_abs_net"] = int(at.net_count.abs().max())

    # 4: annual check against B_j^seed  (24 distinct pairs)
    ann = []
    for d, i, j in pairs:
        if i < j:
            ti, tj = tabs[i], tabs[j]
            rec = {"design": d, "i": i, "j": j}
            for sig in SIGNALS:
                rec[f"abs_dA_{sig}"] = abs(ti[sig].sum() - tj[sig].sum())
            rec["abs_dA_V1"] = rec["abs_dA_curt_nonpem_total"]
            rec["abs_dA_E1"] = rec["abs_dA_total_cost"]
            rec["abs_dA_R4"] = abs((ti["transitions"].sum() + info[f"noise_seed_E:{i}"]["guard3"]["off_at_h0"])
                                   - (tj["transitions"].sum() + info[f"noise_seed_E:{j}"]["guard3"]["off_at_h0"]))
            rec["abs_dA_N4"] = abs(ti["l252_at_limit"].sum() - tj["l252_at_limit"].sum())
            for k in bars:
                rec[f"frac_B_{k}"] = rec[f"abs_dA_{k}"] / bars[k]
            ann.append(rec)
    ann = pd.DataFrame(ann)
    ann.to_csv(HERE / "null_annual_77.csv", index=False)
    summary["annual_max_frac_B"] = {k: float(ann[f"frac_B_{k}"].max()) for k in bars}
    summary["annual_max_abs"] = {k: float(ann[f"abs_dA_{k}"].max()) for k in bars}

    # 5: concentration null (sign-free → 24 values)
    ntop = int(round(TOP_SHARE * bh.HOURS))
    assert ntop == 438
    conc = []
    for d, i, j in pairs:
        if i < j:
            rec = {"design": d, "i": i, "j": j}
            for sig in SIGNALS:
                x = np.abs(tabs[i][sig].to_numpy() - tabs[j][sig].to_numpy())
                tot = x.sum()
                rec[f"top5_share_{sig}"] = float(np.sort(x)[::-1][:ntop].sum() / tot) if tot > 0 else np.nan
            conc.append(rec)
    conc = pd.DataFrame(conc)
    conc.to_csv(HERE / "null_conc_77.csv", index=False)
    summary["conc_top5"] = {sig: {"min": float(conc[f"top5_share_{sig}"].min()),
                                  "p50": float(conc[f"top5_share_{sig}"].median()),
                                  "max": float(conc[f"top5_share_{sig}"].max())} for sig in SIGNALS}

    # 6: binned null, bins on the subtrahend x_j (48 oriented series → sign-symmetric band)
    sigs_b = SIGNALS + ["l252_at_limit"]
    per_kind = {k: [] for k in ("curt_bin", "l252_bin", "wind_bin", "month")}
    for d, i, j in pairs:
        labels = bin_labels(tabs[j], wedges)
        for sig in sigs_b:
            delta = tabs[i][sig].to_numpy() - tabs[j][sig].to_numpy()
            sums = bin_sums(delta, labels)
            hours = {k: pd.Series(np.ones(bh.HOURS)).groupby(pd.Categorical(lab), observed=False).sum()
                     for k, lab in labels.items()}
            for kind, s in sums.items():
                for b, v in s.items():
                    per_kind[kind].append({"signal": sig, "bin": str(b), "design": d, "i": i, "j": j,
                                           "sum": float(v), "hours_subtrahend": float(hours[kind][b])})
    for kind, recs in per_kind.items():
        t = pd.DataFrame(recs)
        agg = (t.groupby(["signal", "bin"], sort=False)
               .agg(min=("sum", "min"), p05=("sum", lambda s: s.quantile(0.05)),
                    p50=("sum", "median"), p95=("sum", lambda s: s.quantile(0.95)),
                    max=("sum", "max"), hours_mean=("hours_subtrahend", "mean"),
                    hours_min=("hours_subtrahend", "min"), hours_max=("hours_subtrahend", "max"))
               .reset_index())
        agg.to_csv(HERE / f"null_bins_{kind}.csv", index=False)

    (HERE / "null_77.json").write_text(json.dumps(summary, indent=1))
    write_md(summary, at, ann, conc, bars)
    return 0


def write_md(summary, at, ann, conc, bars):
    L = ["# NULL_77 — seed-noise null for hourly differences (prompt 77 §4)", "",
         "Source: `noise_seed_E:1…16` (4 n0_E designs × Gurobi seeds 1–4; replicate_of n0_E:25 / 29 / 46 / 4; totals "
         "797 / 1,083 / 1,324 / 1,463 MW); compact tables from `hourly_77/cache/`. For each design and each of the 12 "
         "ordered seed pairs (i ≠ j) the Δ-series x_i(h) − x_j(h) of ten signals: 48 oriented series per signal, "
         "sign-symmetric by construction. They are 24 distinct differences, dependent (the 6 pairs of one design span "
         "3 dimensions), ≈ 12 effective.", "",
         "## 1. Duration-curve bands", "",
         "Each series sorted descending; at each rank min / p05 / p50 / p95 / max over the 48 series. The **min–max envelope "
         "is the noise criterion**; p05–p95 is the inner band drawn in grey. Files `null_duration_<signal>.csv` (plus the four "
         "per-design envelopes `min_q10 … max_q90`; chatter grows with T in `NOISE_SEED_E.md` fig_seed_chatter_sd).", "",
         "| signal | envelope at rank 1 (max) | rank 438 (p95 / max) | rank 4,380 (p05 / p95) | rank 8,760 (min) |",
         "|---|---|---|---|---|"]
    for sig in SIGNALS:
        t = pd.read_csv(HERE / f"null_duration_{sig}.csv")
        r1, r438, rmid, rend = t.iloc[0], t.iloc[437], t.iloc[4379], t.iloc[-1]
        L.append(f"| {sig} | {r1['max']:,.1f} | {r438['p95']:,.1f} / {r438['max']:,.1f} | {rmid['p05']:,.2f} / {rmid['p95']:,.2f} | {rend['min']:,.1f} |")
    L += ["", "## 2. `l252_at_limit` null (indicator; 24 distinct pairs)", "",
          f"Hours where the indicator differs: max {summary['atlimit_max_hours_differ']} (median {at.hours_differ.median():.0f}); "
          f"net count Σ Δ: max |net| {summary['atlimit_max_abs_net']} (file `null_atlimit_77.csv`). These are the §4.3 null maxima used "
          "in §5.4 (ii) and Q4.", "",
          "| design | pairs | hours differ (min–max) | net count (min–max) |", "|---|---|---|---|"]
    for d, g in at.groupby("design", sort=False):
        L.append(f"| {d} ({REPLICATE_OF[d]}) | {len(g)} | {g.hours_differ.min()}–{g.hours_differ.max()} | {g.net_count.min()}–{g.net_count.max()} |")
    L += ["", "## 3. Annual check against B_j^seed (24 distinct pairs)", "",
          "B_j^seed re-read from `analysis/noise_v3/ercot_noise_seed.json`: "
          + ", ".join(f"{k} {v:,.1f}" for k, v in bars.items()) + ".", "",
          "| objective | signal | max annual |Δ| | max / B_j^seed |", "|---|---|---|---|"]
    for k in bars:
        L.append(f"| {k} | {OBJ_SIGNAL[k]}{' + OFF@h0' if k == 'R4' else ''} | {summary['annual_max_abs'][k]:,.1f} | {summary['annual_max_frac_B'][k]:.3f} |")
    L += ["", "The max is ≤ 1 by construction of B_j^seed (max |Δ_seed| vs Seed 0 enters the bar); the seed-pair values here "
          "are seed-vs-seed, not seed-vs-Seed-0, and are reported as they come.", "",
          "## 4. Concentration null (share of Σ_h |Δ(h)| in the 438 hours with the largest |Δ|; 24 values)", "",
          "| signal | min | median | max |", "|---|---|---|---|"]
    for sig in SIGNALS:
        c = summary["conc_top5"][sig]
        L.append(f"| {sig} | {c['min']:.3f} | {c['p50']:.3f} | {c['max']:.3f} |")
    L += ["", "## 5. Binned null (mirrors §5.2; bins on the subtrahend x_j)", "",
          f"Bins: `curt_bin` on x_j `curt_pool` {CURT_LABELS}; `l252_bin` on x_j `l252_abs_frac` {L252_LABELS}; `wind_bin` on "
          f"`wind_avail_b120` / Σ pmax(163, 270, 274) with base quartile edges {[round(x, 4) for x in summary['wind_edges_base']]} "
          "(wind availability is input data, identical across runs); `month`. Per bin the 48 oriented bin sums → min / p05 / p50 / "
          "p95 / max. Both orientations of each of the 24 distinct differences are used; because the bins follow the subtrahend, "
          "the two orientations fall in different bins and the band is not exactly symmetric. Files `null_bins_<kind>.csv`.", "",
          "`curt_bin` band for V1 (`curt_nonpem_total`) and E1 (`total_cost`):", "",
          "| bin | V1 min | V1 p05 | V1 p95 | V1 max | E1 min ($) | E1 p05 | E1 p95 | E1 max | hours (x_j mean) |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    cb = pd.read_csv(HERE / "null_bins_curt_bin.csv")
    for b in CURT_LABELS:
        v = cb[(cb.signal == "curt_nonpem_total") & (cb.bin == b)].iloc[0]
        e = cb[(cb.signal == "total_cost") & (cb.bin == b)].iloc[0]
        L.append(f"| {b} | {v['min']:,.0f} | {v.p05:,.0f} | {v.p95:,.0f} | {v['max']:,.0f} | {e['min']:,.0f} | {e.p05:,.0f} | "
                 f"{e.p95:,.0f} | {e['max']:,.0f} | {v.hours_mean:,.0f} |")
    L += ["", "## 6. Caveats", "",
          "The null comes from four PEM designs at 800–1,460 MW and one year, applied to contrasts at 500–2,100 MW. A seed pair "
          "is not a design pair. The base has no seed replicate (the noise_v3 exact copies are bit-identical), so the band "
          "measures two PEM runs of one design, not a no-PEM run against a PEM run.", ""]
    (HERE / "NULL_77.md").write_text("\n".join(L))
    print("\n".join(L[:40]))


if __name__ == "__main__":
    sys.exit(main())
