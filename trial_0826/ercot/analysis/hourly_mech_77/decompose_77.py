#!/usr/bin/env python3
"""Prompt 77 §5 — the three contrasts through one set of functions.

    cd trial_0826/ercot && /opt/anaconda3/envs/bogp-botorch/bin/python analysis/hourly_mech_77/decompose_77.py

Inputs: the committed compact tables (base + 7 contrast designs), `pool_77.json`,
`null_*.csv` from null_77.py, `H_C.csv` of the location wave (checked) and
`REAL_TIME_wind.csv` (H_C for the BO designs). Outputs: `split_77.csv`
(§5.1 per design, pool level, + appendix within-pool split), `bins_77.csv`
(§5.2), `t1_t2_77.csv` (§5.4), `weeks_77.csv` (representative weeks),
`conc_77.csv` (§5 concentration), `duration_77.csv` (Δ(a − b) curves),
`contrasts_77.json` (everything the report and figures need).
No contrast-specific code path beyond run keys and headline objective.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_hourly_77 as bh  # noqa: E402
import null_77 as nl  # noqa: E402

SITES = bh.SITES
B120_SITES = [s for s in SITES if bh.SITE_BUS[s] == 120]
HC_CSV = bh.WAVES / "location_contrast_E" / "H_C.csv"
BASE_RH = None  # set in main from E77_EXTRACTS (base renewables_hourly.csv)
PCT_RULE = {"absorbed": 0.5, "outside_bar": "B_V1"}


def contrasts():
    a, b = __import__("report_77").bo_pair()
    return {
        "P": {"a": "location_contrast_E:4", "b": "location_contrast_E:5", "extra": ["location_contrast_E:6"],
              "headline": "V1", "also": ["E1", "N4", "R4"], "title": "P (800 MW, location)",
              "a_label": "P2_800_b120 (bus 120)", "b_label": "P2_800_b275 (bus 2/75)", "extra_label": ["P2_800_all (six pro rata)"]},
        "U": {"a": "location_contrast_E:7", "b": "location_contrast_E:8", "extra": [],
              "headline": "V1", "also": ["E1", "N4"], "title": "U (500 MW, matched u)",
              "a_label": "P2_500_270 (bus 120)", "b_label": "P2_500_110_140 (bus 2)", "extra_label": []},
        "B": {"a": a, "b": b, "extra": [], "headline": "V1", "also": ["E1"], "title": "B (BO pair, ≈ 1,900 MW)",
              "a_label": f"{a} (bus-120 share 0.79)", "b_label": f"{b} (bus-120 share 0.69)", "extra_label": []},
    }


OBJ_SIG = {"V1": "curt_nonpem_total", "E1": "total_cost", "N4": "l252_at_limit", "R4": "transitions"}


# --------------------------------------------------------------------------
# §5.1 stream split and the V1 identity (pool level)
# --------------------------------------------------------------------------
# The compact tables are stored with float_format %.4f. The §5.1 identity combines six independently
# rounded values (|err| ≤ 0.5e-4 each) and the displaced-conservation check up to 23, so the residuals
# on the stored tables are bounded by 3e-4 and 1.15e-3 MWh. Both identities are exact algebraically in the
# per-run definitions (outside = total − six − non-slate); the test on full-precision frames uses 1e-6.
IDENT_TOL_STORED = 3e-4
CONS_TOL = 1.2e-3


def split(a, b, pool_nonslate=None, ident_tol=IDENT_TOL_STORED, cons_tol=CONS_TOL):
    """Per-hour frame + annual dict for design a vs base b (both compact tables)."""
    relief = b["curt_pool"].to_numpy() - a["curt_pool"].to_numpy()
    stream = a["pem_stream_total"].to_numpy()
    displaced = stream - relief
    out_b = b["curt_nonpem_outside"].to_numpy()
    outside = a["curt_nonpem_outside"].to_numpy() - out_b
    dV1 = a["curt_nonpem_total"].to_numpy() - b["curt_nonpem_total"].to_numpy()
    # conservation behind the cut: grid lost exactly what the stream took beyond the relief
    pool_out_b = sum(b[f"output_nonpem_{s}"].to_numpy() for s in SITES) + b["output_nonpem_pool_nonslate"].to_numpy()
    pool_out_a = (sum(a[f"output_nonpem_{s}"].to_numpy() for s in SITES) + a["output_nonpem_pool_nonslate"].to_numpy()
                  + sum(a[f"pem_grid_{s}"].to_numpy() for s in SITES))
    cons = pool_out_b - pool_out_a
    cons_err = np.abs(displaced - cons).max()
    assert cons_err <= cons_tol, f"displaced conservation fails: max |Δ| = {cons_err}"
    ident_err = np.abs(dV1 - (-relief + outside)).max()
    assert ident_err <= ident_tol, f"V1 identity fails: max |Δ| = {ident_err}"
    D1 = stream.sum()
    assert abs(D1 - (relief.sum() + displaced.sum())) <= 1e-6      # exact by construction
    hourly = pd.DataFrame({"t": a["t"], "date": a["date"], "hour": a["hour"], "relief_pool": relief,
                           "stream": stream, "displaced": displaced, "outside": outside, "dV1": dV1})
    # appendix: within-pool split (LP tie; not read)
    hosts = sum(b[f"curt_nonpem_{s}"].to_numpy() - a[f"curt_nonpem_{s}"].to_numpy() for s in SITES)
    nonslate = b["curt_nonpem_pool_nonslate"].to_numpy() - a["curt_nonpem_pool_nonslate"].to_numpy()
    per_site = {s: float((b[f"curt_nonpem_{s}"] - a[f"curt_nonpem_{s}"]).sum()) for s in SITES}
    annual = {"dV1": float(dV1.sum()), "neg_sum_relief_pool": float(-relief.sum()), "sum_outside": float(outside.sum()),
              "D1": float(D1), "sum_relief_pool": float(relief.sum()), "sum_displaced": float(displaced.sum()),
              "absorbed_share": float(relief.sum() / D1) if D1 > 0 else np.nan,
              "displaced_share": float(displaced.sum() / D1) if D1 > 0 else np.nan,
              "hours_displaced_pos": int((displaced > 1e-6).sum()),
              "hours_relief_neg": int((relief < -1e-6).sum()),
              "max_cons_err": float(cons_err), "max_ident_err": float(ident_err),
              "relief_hosts_orig": float(hosts.sum()), "relief_pool_nonslate": float(nonslate.sum()),
              **{f"relief_site_{s}": v for s, v in per_site.items()}}
    return hourly, annual


# --------------------------------------------------------------------------
# §5.2 binned contribution
# --------------------------------------------------------------------------
def binned(a, b, base, obj, wedges, null_kind_tables, mirrored):
    """Σ Δ_j(a − b) per bin (bins on the base), with the §4.6 null quantiles.
    `mirrored`: True for design-vs-base pairs (null bins on the subtrahend);
    for design-vs-design pairs the same null is attached and the flag says so."""
    sig = OBJ_SIG[obj]
    delta = a[sig].to_numpy() - b[sig].to_numpy()
    labels = nl.bin_labels(base, wedges)
    total = delta.sum()
    rows = []
    for kind, lab in labels.items():
        sums = pd.Series(delta).groupby(pd.Categorical(lab), observed=False).sum()
        hours = pd.Series(np.ones(len(delta))).groupby(pd.Categorical(lab), observed=False).sum()
        nt = null_kind_tables[kind]
        for bname, v in sums.items():
            q = nt[(nt.signal == sig) & (nt.bin == str(bname))]
            q = q.iloc[0] if len(q) else None
            rows.append({"obj": obj, "signal": sig, "kind": kind, "bin": str(bname), "sum": float(v),
                         "share": float(v / total) if total != 0 else np.nan, "hours": int(hours[bname]),
                         "null_min": float(q["min"]) if q is not None else np.nan,
                         "null_p05": float(q["p05"]) if q is not None else np.nan,
                         "null_p95": float(q["p95"]) if q is not None else np.nan,
                         "null_max": float(q["max"]) if q is not None else np.nan,
                         "null_mirrored_on_subtrahend": bool(mirrored)})
    t = pd.DataFrame(rows)
    for kind in labels:
        s = t[t.kind == kind]["share"].sum()
        assert abs(s - 1.0) <= 1e-9 or total == 0, (obj, kind, s)
    return t


def e1_by_displaced(a, b, hourly_split):
    """ΔE1 split by hours with displaced > 0 vs ≤ 0, and by var / fixed."""
    d = hourly_split["displaced"].to_numpy() > 1e-6
    out = {}
    for c in ("total_cost", "var_cost", "fixed_cost"):
        delta = a[c].to_numpy() - b[c].to_numpy()
        out[f"d_{c}"] = float(delta.sum())
        out[f"d_{c}_displaced_pos"] = float(delta[d].sum())
        out[f"d_{c}_displaced_nonpos"] = float(delta[~d].sum())
    tot = out["d_total_cost"]
    out["share_in_displaced_pos"] = out["d_total_cost_displaced_pos"] / tot if tot else np.nan
    out["share_var"] = out["d_var_cost"] / tot if tot else np.nan
    out["share_fixed"] = out["d_fixed_cost"] / tot if tot else np.nan
    out["hours_displaced_pos"] = int(d.sum())
    return out


# --------------------------------------------------------------------------
# §5.4 T1 / T2
# --------------------------------------------------------------------------
def t1_statistic(mw_x, base, wind):
    S = sum(np.minimum(mw_x[s], wind[s].to_numpy()) for s in SITES)
    return float(np.minimum(S, base["curt_pool"].to_numpy()).sum()), S


def t2_description(a, b, base, null_max_hours, null_max_net):
    """Pinned / unpinned classification on base at-limit hours, per design."""
    at_b = base["l252_at_limit"].to_numpy() == 1
    over_b = base["l252_over"].to_numpy() == 1
    out = {"base_at_limit_hours": int(at_b.sum()), "base_over_hours": int(over_b.sum())}
    for name, x in (("a", a), ("b", b)):
        at_x = x["l252_at_limit"].to_numpy() == 1
        stay = at_b & at_x
        unp = at_b & ~at_x
        new = ~at_b & at_x
        st = x["pem_stream_total"].to_numpy()
        dexp = x["l252_export"].to_numpy() - base["l252_export"].to_numpy()
        out[f"{name}_stay_pinned"] = int(stay.sum())
        out[f"{name}_unpinned"] = int(unp.sum())
        out[f"{name}_newly_pinned"] = int(new.sum())
        out[f"{name}_dN4"] = int(at_x.sum() - at_b.sum())
        out[f"{name}_unpinned_beyond_null"] = int(max(0, unp.sum() - null_max_hours))
        for cls, m in (("stay", stay), ("unpinned", unp), ("newly", new)):
            out[f"{name}_stream_{cls}_mean"] = float(st[m].mean()) if m.any() else np.nan
            out[f"{name}_stream_{cls}_p50"] = float(np.median(st[m])) if m.any() else np.nan
            out[f"{name}_dexport_{cls}_mean"] = float(dexp[m].mean()) if m.any() else np.nan
        out[f"{name}_dexport_atlimit_mean"] = float(dexp[at_b].mean())
        out[f"{name}_dexport_atlimit_share_le0"] = float((dexp[at_b] <= 1e-6).mean())
        out[f"{name}_within_1MW_of_limit_share"] = float(
            (np.abs(np.abs(x["l252_export"].to_numpy()[at_b]) - bh.L252_RATING) <= 1.0).mean())
        # (iii) regression Δ lmp_spread on pem_stream_total over base at-limit hours
        y = (x["lmp_spread"].to_numpy() - base["lmp_spread"].to_numpy())[at_b]
        xx = st[at_b]
        slope, intercept = np.polyfit(xx, y, 1) if xx.std() > 0 else (np.nan, np.nan)
        out[f"{name}_lmp_slope_per_MW"] = float(slope)
        out[f"{name}_lmp_intercept"] = float(intercept)
        out[f"{name}_lmp_r"] = float(np.corrcoef(xx, y)[0, 1]) if xx.std() > 0 and y.std() > 0 else np.nan
        # reserve shortfall in the base violation hours
        out[f"{name}_reserve_short_in_over_hours"] = float(x["reserve_short"].to_numpy()[over_b].sum())
    out["base_reserve_short_in_over_hours"] = float(base["reserve_short"].to_numpy()[over_b].sum())
    out["null_max_hours_differ"] = int(null_max_hours)
    out["null_max_abs_net"] = int(null_max_net)
    return out


def null_lmp_slopes(tabs_noise, base_at):
    """Seed spread of the Δ lmp_spread-on-stream slope over the 48 null series,
    evaluated on the base at-limit hours (the stream of the minuend)."""
    slopes = []
    for d, i, j in nl.oriented_pairs():
        y = (tabs_noise[i]["lmp_spread"].to_numpy() - tabs_noise[j]["lmp_spread"].to_numpy())[base_at]
        xx = tabs_noise[i]["pem_stream_total"].to_numpy()[base_at]
        slopes.append(np.polyfit(xx, y, 1)[0] if xx.std() > 0 else np.nan)
    s = np.array(slopes)
    return {"min": float(np.nanmin(s)), "p05": float(np.nanquantile(s, 0.05)), "p95": float(np.nanquantile(s, 0.95)),
            "max": float(np.nanmax(s)), "values": [float(v) for v in s]}


# --------------------------------------------------------------------------
# weeks, concentration, duration curves, H_C
# --------------------------------------------------------------------------
def week_table(base):
    dates = pd.to_datetime(base["date"])
    first = pd.Timestamp("2019-01-07")
    last_end = pd.Timestamp("2019-12-29")
    weeks = []
    start = first
    while start <= last_end:
        t0 = int(((dates == start) & (base["hour"] == 0)).to_numpy().nonzero()[0][0])
        weeks.append((start.strftime("%Y-%m-%d"), t0, t0 + 168))
        start += pd.Timedelta(days=7)
    assert len(weeks) == 51 and weeks[-1][0] == "2019-12-23", weeks[-1]
    assert dates.iloc[weeks[0][1]].day_name() == "Monday"
    return weeks


def pick_weeks(a, b, obj, weeks):
    sig = OBJ_SIG[obj]
    d = np.abs(a[sig].to_numpy() - b[sig].to_numpy())
    sums = np.array([d[t0:t1].sum() for _, t0, t1 in weeks])
    order = np.argsort(-sums)
    return {"week1": weeks[order[0]], "week2": weeks[order[25]], "sum1": float(sums[order[0]]),
            "sum2": float(sums[order[25]]), "rank_week2": 26}


def concentration(a, b, sig):
    x = np.abs(a[sig].to_numpy() - b[sig].to_numpy())
    tot = x.sum()
    srt = np.sort(x)[::-1]
    lorenz = np.cumsum(srt) / tot if tot > 0 else np.full_like(srt, np.nan)
    return float(srt[:438].sum() / tot) if tot > 0 else np.nan, lorenz


def hc_of(mw, wind, base_rh):
    """H_C(x) = Σ_{h∈C} Σ_s min(mw_s, W_s,h); C = base hours with non-PEM WIND curtailment > 1 MWh."""
    C = base_rh.to_numpy() > 1.0
    assert C.sum() == 4410, C.sum()
    S = sum(np.minimum(mw[s], wind[s].to_numpy()) for s in SITES)
    return float(S[C].sum())


def base_wind_curt_hourly(extr):
    rh = pd.read_csv(bh.run_dir(bh.BASE_KEY, extr) / "renewables_hourly.csv")
    rh = rh[(rh["unit_type"] == "WIND") & (rh["is_pem"].astype(str).str.lower() == "false")]
    rh = rh.sort_values(["Date", "Hour"]).reset_index(drop=True)
    assert len(rh) == bh.HOURS
    return rh["Curtailment"]


# --------------------------------------------------------------------------
def main(argv=None):
    C = contrasts()
    pool = json.loads((HERE / "pool_77.json").read_text())
    bars = nl.seed_bars()
    base = bh.load_compact(bh.BASE_KEY)
    wind = bh.load_wind()
    wedges = nl.wind_edges(base)
    null_kind = {k: pd.read_csv(HERE / f"null_bins_{k}.csv") for k in ("curt_bin", "l252_bin", "wind_bin", "month")}
    nj = json.loads((HERE / "null_77.json").read_text())
    base_rh = base_wind_curt_hourly(bh.E77_EXTRACTS)
    hc_ref = pd.read_csv(HC_CSV)
    weeks = week_table(base)

    keys = sorted({k for c in C.values() for k in [c["a"], c["b"]] + c["extra"]})
    tabs = {k: bh.load_compact(k) for k in keys}
    mws = {k: bh.design_mw(k) for k in keys}

    # §5.1 per design
    split_rows, hourly_splits = [], {}
    for k in keys:
        h, ann = split(tabs[k], base)
        hourly_splits[k] = h
        hc = hc_of(mws[k], wind, base_rh)
        if k.startswith("location_contrast_E:"):
            ref = float(hc_ref.loc[hc_ref["index"] == int(k.split(":")[1]), "H_C_MWh"].iloc[0])
            assert abs(hc - ref) <= 1e-3 * ref, (k, hc, ref)
        ann.update({"key": k, "pem_mw": sum(mws[k].values()), "H_C": hc,
                    "e_V1": -ann["dV1"] / hc, "outside_over_B_V1": abs(ann["sum_outside"]) / bars["V1"],
                    "outside_inside_seed_noise": abs(ann["sum_outside"]) <= bars["V1"],
                    "verdict_Q1": ("mostly absorbed" if ann["absorbed_share"] >= 0.5 else
                                   "mostly displaced" if ann["displaced_share"] >= 0.5 else "split")})
        split_rows.append(ann)
    split_df = pd.DataFrame(split_rows)
    split_df.to_csv(HERE / "split_77.csv", index=False)
    print(split_df[["key", "pem_mw", "dV1", "D1", "absorbed_share", "displaced_share", "sum_outside",
                    "outside_over_B_V1", "hours_displaced_pos", "H_C", "e_V1"]].to_string())

    # per contrast
    bins_rows, t12_rows, week_rows, conc_rows, dur = [], [], [], [], {}
    noise_tabs = nl.load_noise()
    base_at = base["l252_at_limit"].to_numpy() == 1
    null_slopes = null_lmp_slopes(noise_tabs, base_at)
    del noise_tabs
    results = {"bars": bars, "null_lmp_slope": {k: v for k, v in null_slopes.items() if k != "values"},
               "weeks_all": weeks, "contrasts": {}}
    for cname, c in C.items():
        a, b = tabs[c["a"]], tabs[c["b"]]
        R = {"a": c["a"], "b": c["b"], "headline": c["headline"]}
        # §5.2 headline and E1, design vs base (mirrored null) and a vs b (no RTM correction)
        for obj in sorted(set([c["headline"], "E1"] + c["also"])):
            for lab, x, y, mirrored in (("a-base", a, base, True), ("b-base", b, base, True), ("a-b", a, b, False)):
                t = binned(x, y, base, obj, wedges, null_kind, mirrored)
                t.insert(0, "pair", lab)
                t.insert(0, "contrast", cname)
                bins_rows.append(t)
        R["e1_by_displaced"] = {"a": e1_by_displaced(a, base, hourly_splits[c["a"]]),
                                "b": e1_by_displaced(b, base, hourly_splits[c["b"]])}
        # annual Δ(a − b) for every objective
        R["annual"] = {}
        for obj, sig in OBJ_SIG.items():
            da = float(a[sig].sum() - b[sig].sum())
            if obj == "R4":
                info = {r["key"]: r for r in json.loads((HERE / "build_info_77.json").read_text())}
                da += info[c["a"]]["guard3"]["off_at_h0"] - info[c["b"]]["guard3"]["off_at_h0"]
            R["annual"][obj] = {"a_minus_b": da, "a_minus_base": float(a[sig].sum() - base[sig].sum()),
                                "b_minus_base": float(b[sig].sum() - base[sig].sum()),
                                "over_B_seed": da / bars[obj] if obj in bars else np.nan}
        if cname == "B":
            # H_C-scaled read for B: residual R_a − R_b · H_C,a / H_C,b (prompt 61 rule)
            sa = split_df[split_df.key == c["a"]].iloc[0]
            sb = split_df[split_df.key == c["b"]].iloc[0]
            Ra, Rb = -sa.dV1, -sb.dV1
            R["hc_scaled"] = {"R_a": float(Ra), "R_b": float(Rb), "H_C_a": float(sa.H_C), "H_C_b": float(sb.H_C),
                              "e_a": float(Ra / sa.H_C), "e_b": float(Rb / sb.H_C),
                              "residual_V1": float(Ra - Rb * sa.H_C / sb.H_C),
                              "residual_V1_over_B": float((Ra - Rb * sa.H_C / sb.H_C) / bars["V1"]),
                              "dE1_raw": R["annual"]["E1"]["a_minus_b"],
                              "dE1_per_HC_a": float(R["annual"]["E1"]["a_minus_base"] / sa.H_C),
                              "dE1_per_HC_b": float(R["annual"]["E1"]["b_minus_base"] / sb.H_C),
                              "dE1_residual": float(R["annual"]["E1"]["a_minus_base"]
                                                    - R["annual"]["E1"]["b_minus_base"] * sa.H_C / sb.H_C),
                              "dT_MW": float(sa.pem_mw - sb.pem_mw)}
        # §5.4 T1 / T2
        Pa, Sa = t1_statistic(mws[c["a"]], base, wind)
        Pb, Sb = t1_statistic(mws[c["b"]], base, wind)
        dP = Pa - Pb
        dV1ab = R["annual"]["V1"]["a_minus_b"]
        if abs(dV1ab + dP) <= bars["V1"]:
            t1v = "SUPPORTED"
        elif (dP > 0) == (dV1ab < 0) and abs(dP) >= 0.5 * abs(dV1ab):
            t1v = "PARTIAL"
        else:
            t1v = "NOT SUPPORTED"
        gate_open = bool(pool["t2_gate_open"]["2"] or pool["t2_gate_open"]["75"])
        t2 = t2_description(a, b, base, nj["atlimit_max_hours_differ"], nj["atlimit_max_abs_net"])
        unp_a, unp_b = t2["a_unpinned_beyond_null"], t2["b_unpinned_beyond_null"]
        t2v = "SUPPORTED" if (gate_open and unp_a >= 2 * unp_b and unp_a > 0) else "NOT SUPPORTED"
        if not gate_open:
            t2v += " (gate closed: T2 excluded by network data)"
        relief_a = hourly_splits[c["a"]]["relief_pool"].to_numpy()
        relief_b = hourly_splits[c["b"]]["relief_pool"].to_numpy()
        q4 = {"share_relief_in_base_atlimit_a": float(relief_a[base_at].sum() / relief_a.sum()),
              "share_relief_in_base_atlimit_b": float(relief_b[base_at].sum() / relief_b.sum())}
        t12 = {"contrast": cname, "a": c["a"], "b": c["b"], "P_a": Pa, "P_b": Pb, "dP": dP, "dV1_a_minus_b": dV1ab,
               "T1_resid": dV1ab + dP, "T1_resid_over_B": (dV1ab + dP) / bars["V1"], "T1_verdict": t1v,
               "absorbed_share_a": float(split_df[split_df.key == c["a"]].absorbed_share.iloc[0]),
               "absorbed_share_b": float(split_df[split_df.key == c["b"]].absorbed_share.iloc[0]),
               "T2_gate_open": gate_open, "T2_verdict": t2v, **t2, **q4,
               "Q4_same_hours_a": q4["share_relief_in_base_atlimit_a"] >= 0.5,
               "dN4_a_over_B": t2["a_dN4"] / bars["N4"], "dN4_b_over_B": t2["b_dN4"] / bars["N4"]}
        t12_rows.append(t12)
        R["t1_t2"] = t12
        # Q5 R4: transitions duration curve inside the envelope?
        nd = pd.read_csv(HERE / "null_duration_transitions.csv")
        dcurve = np.sort(a["transitions"].to_numpy() - b["transitions"].to_numpy())[::-1]
        exc = int(((dcurve < nd["min"].to_numpy() - 1e-9) | (dcurve > nd["max"].to_numpy() + 1e-9)).sum())
        R["q5"] = {"excursions": exc, "excursion_ranks": [int(r) for r in
                                                           (np.nonzero((dcurve < nd["min"].to_numpy()) | (dcurve > nd["max"].to_numpy()))[0] + 1)[:50]],
                   "dR4_a_minus_b": R["annual"]["R4"]["a_minus_b"], "dR4_over_B": R["annual"]["R4"]["over_B_seed"],
                   "inside_seed_noise": bool(exc <= 438 and abs(R["annual"]["R4"]["a_minus_b"]) <= bars["R4"])}
        # duration curves Δ(a − b) for F3
        for sig in ("curt_pool", "total_cost", "transitions"):
            dur[f"{cname}__{sig}"] = np.sort(a[sig].to_numpy() - b[sig].to_numpy())[::-1]
        dur[f"{cname}__cum_l252_at_limit"] = np.cumsum(a["l252_at_limit"].to_numpy() - b["l252_at_limit"].to_numpy())
        # concentration
        for obj in ("V1", "E1"):
            top, lor = concentration(a, b, OBJ_SIG[obj])
            nc = nj["conc_top5"][OBJ_SIG[obj]]
            conc_rows.append({"contrast": cname, "obj": obj, "top5_share": top, "null_min": nc["min"],
                              "null_p50": nc["p50"], "null_max": nc["max"],
                              "above_null_max": bool(top > nc["max"])})
            dur[f"{cname}__lorenz_{obj}"] = lor
        # weeks
        w = pick_weeks(a, b, c["headline"], weeks)
        week_rows.append({"contrast": cname, "headline": c["headline"], "week1_start": w["week1"][0], "week1_t0": w["week1"][1],
                          "week1_sum_absdelta": w["sum1"], "week2_start": w["week2"][0], "week2_t0": w["week2"][1],
                          "week2_sum_absdelta": w["sum2"], "week2_rank": 26})
        R["weeks"] = w
        results["contrasts"][cname] = R

    pd.concat(bins_rows, ignore_index=True).to_csv(HERE / "bins_77.csv", index=False)
    pd.DataFrame(t12_rows).to_csv(HERE / "t1_t2_77.csv", index=False)
    pd.DataFrame(week_rows).to_csv(HERE / "weeks_77.csv", index=False)
    pd.DataFrame(conc_rows).to_csv(HERE / "conc_77.csv", index=False)
    pd.DataFrame(dur).to_csv(HERE / "duration_77.csv", index=False)
    (HERE / "contrasts_77.json").write_text(json.dumps(results, indent=1, default=_js))
    print(pd.DataFrame(t12_rows)[["contrast", "dP", "dV1_a_minus_b", "T1_resid_over_B", "T1_verdict", "T2_verdict",
                                  "a_unpinned", "b_unpinned", "a_newly_pinned", "b_newly_pinned", "a_dN4", "b_dN4",
                                  "share_relief_in_base_atlimit_a"]].to_string())
    print(pd.DataFrame(conc_rows).to_string())
    print(pd.DataFrame(week_rows).to_string())
    return 0


def _js(v):
    if isinstance(v, (np.integer,)):
        return int(v)
    if isinstance(v, (np.floating,)):
        return float(v)
    if isinstance(v, (np.bool_,)):
        return bool(v)
    if isinstance(v, np.ndarray):
        return v.tolist()
    raise TypeError(type(v))


if __name__ == "__main__":
    sys.exit(main())
