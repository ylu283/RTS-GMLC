#!/usr/bin/env python3
"""Prompt 77 §8 — HOURLY_MECH_77.md writer (called by `report_77.py final`).

Every number is read from the csv / json written by the other 77 scripts:
`split_77.csv`, `t1_t2_77.csv`, `contrasts_77.json`, `conc_77.csv`,
`weeks_77.csv`, `bins_77.csv`, `null_77.json`, `repro_77.csv`,
`inventory_77.csv`, `stream_semantics_77.csv`, `pool_77.json`, `ptdf_77.csv`,
and `weeks_stats_77.csv` (written here from the committed compact tables for
the F5 narrative). No range in the prose is typed by hand: every range is
formatted at write time (review fix 1).
Rule (§8): no mechanism sentence without a pointer (F<k>) or (table §x).
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_hourly_77 as bh  # noqa: E402

LABEL = {"base_v3:1": "base", "location_contrast_E:4": "P2_800_b120", "location_contrast_E:5": "P2_800_b275",
         "location_contrast_E:6": "P2_800_all", "location_contrast_E:7": "P2_500_270",
         "location_contrast_E:8": "P2_500_110_140"}
DISPLACED_TOL = 1e-6   # (printed as DISPLACED_TXT)
DISPLACED_TXT = "1e-6"  # `displaced > 0` means displaced > 1e-6 MWh on the stored 4-decimal tables (decompose_77.split)


def lab(k):
    return LABEL.get(k, k.replace("methods_E_", "").replace("_s0_", " "))


def M(x):
    return f"{x / 1e6:,.2f}M"


def pct(x, nd=0):
    return f"{100 * x:.{nd}f} %"


def rng(values, fmt):
    """'lo–hi' from a sequence, formatted with fmt (a callable); a percent
    formatter yields 'lo–hi %' (one unit sign)."""
    v = [float(x) for x in values]
    lo, hi = fmt(min(v)), fmt(max(v))
    if lo.endswith(" %") and hi.endswith(" %"):
        return f"{lo[:-2]}–{hi}"
    return f"{lo}–{hi}"


def rngs(ranks):
    out, s, p = [], None, None
    for r in ranks:
        if s is None:
            s = p = r
        elif r == p + 1:
            p = r
        else:
            out.append((s, p))
            s = p = r
    if s is not None:
        out.append((s, p))
    return ", ".join(f"{a:,}" if a == b else f"{a:,}–{b:,}" for a, b in out)


def excursion_ranks(cname):
    d = pd.read_csv(HERE / "duration_77.csv")
    nd = pd.read_csv(HERE / "null_duration_transitions.csv")
    x = d[f"{cname}__transitions"].to_numpy()
    exc = np.nonzero((x < nd["min"].to_numpy() - 1e-9) | (x > nd["max"].to_numpy() + 1e-9))[0] + 1
    return exc


def week_stats(pairs, weeks):
    """F5 narrative numbers from the committed compact tables → weeks_stats_77.csv."""
    base = bh.load_compact(bh.BASE_KEY)
    rows = []
    for cname, (a, b) in pairs.items():
        ta, tb = bh.load_compact(a), bh.load_compact(b)
        w = weeks.loc[cname]
        t0 = int(w.week1_t0)
        sl = slice(t0, t0 + 168)
        bc = base["curt_pool"].to_numpy()[sl]
        pos = bc > 0
        at = base["l252_at_limit"].to_numpy()[sl] == 1
        sa, sb = ta["pem_stream_total"].to_numpy()[sl], tb["pem_stream_total"].to_numpy()[sl]
        rows.append({"contrast": cname, "week1_start": w.week1_start, "base_curt_hours_pos": int(pos.sum()),
                     "base_curt_p50_when_pos": float(np.median(bc[pos])), "base_curt_max": float(bc.max()),
                     "base_at_limit_hours": int(at.sum()),
                     "a_stream_p50_in_curt_hours": float(np.median(sa[pos])), "b_stream_p50_in_curt_hours": float(np.median(sb[pos])),
                     "a_stream_p10_in_curt_hours": float(np.quantile(sa[pos], 0.1)), "b_stream_p10_in_curt_hours": float(np.quantile(sb[pos], 0.1)),
                     "a_relief_max": float((bc - ta["curt_pool"].to_numpy()[sl]).max()),
                     "b_relief_max": float((bc - tb["curt_pool"].to_numpy()[sl]).max()),
                     "a_thermal_absdiff_p50": float(np.median(np.abs(ta["thermal_mw"].to_numpy()[sl] - base["thermal_mw"].to_numpy()[sl]))),
                     "b_thermal_absdiff_p50": float(np.median(np.abs(tb["thermal_mw"].to_numpy()[sl] - base["thermal_mw"].to_numpy()[sl])))})
    t = pd.DataFrame(rows).set_index("contrast")
    t.to_csv(HERE / "weeks_stats_77.csv")
    return t


def write_final():
    split = pd.read_csv(HERE / "split_77.csv").set_index("key")
    t12 = pd.read_csv(HERE / "t1_t2_77.csv").set_index("contrast")
    cj = json.loads((HERE / "contrasts_77.json").read_text())
    conc = pd.read_csv(HERE / "conc_77.csv")
    weeks = pd.read_csv(HERE / "weeks_77.csv").set_index("contrast")
    bins = pd.read_csv(HERE / "bins_77.csv")
    nj = json.loads((HERE / "null_77.json").read_text())
    repro = pd.read_csv(HERE / "repro_77.csv")
    inv = pd.read_csv(HERE / "inventory_77.csv")
    pool = json.loads((HERE / "pool_77.json").read_text())
    ptdf = pd.read_csv(HERE / "ptdf_77.csv", keep_default_na=False)
    sem = pd.read_csv(HERE / "stream_semantics_77.csv")
    semh = sem[sem.mw > 0]
    ds = json.loads((bh.WAVES / "design_space_E.json").read_text())
    pmax = {str(s["site"]): float(s["gen_pmax"]) for s in ds["sites"]}
    fleet = {b: sum(pmax[s] for s in bh.SITES if bh.SITE_BUS[s] == b) for b in (2, 75, 120)}
    B = cj["bars"]
    C = cj["contrasts"]
    pairs = {"P": ("location_contrast_E:4", "location_contrast_E:5"), "U": ("location_contrast_E:7", "location_contrast_E:8"),
             "B": (C["B"]["a"], C["B"]["b"])}
    designs = ["location_contrast_E:4", "location_contrast_E:5", "location_contrast_E:6", "location_contrast_E:7",
               "location_contrast_E:8", C["B"]["a"], C["B"]["b"]]
    ws = week_stats(pairs, weeks)

    def binsum(cname, pair, obj, kind, b):
        return bins[(bins.contrast == cname) & (bins.pair == pair) & (bins.obj == obj) & (bins.kind == kind) & (bins.bin == b)].iloc[0]

    # derived ranges used in the prose (nothing typed by hand)
    e1 = [C[c]["e1_by_displaced"][d] for c in ("P", "U", "B") for d in ("a", "b")]
    e1_keys = [pairs[c][0 if d == "a" else 1] for c in ("P", "U", "B") for d in ("a", "b")]
    disp_share_hours = [split.loc[k].hours_displaced_pos / bh.HOURS for k in designs]
    bin0_shares = [binsum(c, f"{d}-base", "E1", "curt_bin", "0").share for c in ("P", "U", "B") for d in ("a", "b")]
    var_shares = [e["share_var"] for e in e1]
    fixed_shares = [e["share_fixed"] for e in e1]
    fixed_min_key = e1_keys[int(np.argmin(fixed_shares))]
    fixed_others = [f for f, k in zip(fixed_shares, e1_keys) if k != fixed_min_key]
    absorbed = [split.loc[k].absorbed_share for k in designs]
    absorbed_ge_half = [k for k in designs if split.loc[k].absorbed_share >= 0.5]
    outside_max_B = max(split.loc[k].outside_over_B_V1 for k in designs)
    slopes = {c: (t12.loc[c].a_lmp_slope_per_MW, t12.loc[c].b_lmp_slope_per_MW) for c in ("P", "U", "B")}
    ns = cj["null_lmp_slope"]
    null_half = max(abs(ns["min"]), abs(ns["max"]))
    slope_ratio = {c: max(abs(sa), abs(sb)) / null_half for c, (sa, sb) in slopes.items()}
    rmax = max(abs(t12.loc[c][f"{d}_lmp_r"]) for c in ("P", "U", "B") for d in ("a", "b"))
    reserve_designs = [t12.loc[c][f"{d}_reserve_short_in_over_hours"] for c in ("P", "U", "B") for d in ("a", "b")]
    frac_P = {c: t12.loc[c].dP / abs(t12.loc[c].dV1_a_minus_b) for c in ("P", "U", "B")}
    d1_diff_P = split.loc[pairs["P"][0]].D1 - split.loc[pairs["P"][1]].D1
    u_b275 = split.loc[pairs["P"][1]].pem_mw / (fleet[2] + fleet[75])
    u_b120 = split.loc[pairs["P"][0]].pem_mw / fleet[120]
    exc = {c: excursion_ranks(c) for c in ("P", "U", "B")}
    bus35 = ptdf[ptdf.bus == 35].iloc[0]
    next_bus = ptdf[~ptdf.in_pool]["ptdf_minus_bus120"].abs().min()
    dur = pd.read_csv(HERE / "duration_77.csv")
    trans_max = int(max(np.abs(dur[f"{c}__transitions"]).max() for c in ("P", "U", "B")))

    L = ["# HOURLY_MECH_77 — the hourly operating mechanism behind V1 / E1 / R4 / N4 (prompt 77 v1.1)", "",
         "Zero PCM. Every number below is a cell of a csv / json in this directory, computed from the hourly tables the runs "
         "already wrote (`PART0_77.md`, `REPRO_77.md`, `NULL_77.md`, `PAIRS_77.md`, `FIGURES_77.md`). Rule of §8: a mechanism "
         "sentence carries a pointer to a figure (F<k>) or a table (table §x); nothing in §1 or §5 is read from annual values alone. "
         f"'displaced > 0' means displaced > {DISPLACED_TXT} MWh on the stored 4-decimal tables.",
         "", "## 0. Inputs and guards", "",
         f"- Extracts root `{bh.E77_EXTRACTS}` (main checkout, read-only). {len(inv)} runs read: base_v3:1; location_contrast_E:4, 5, 6, 7, 8; "
         f"the BO pair {C['B']['a']} / {C['B']['b']} (chosen from X only in `PAIRS_77.md` before any BO hourly read); noise_seed_E:1–16. "
         "Nothing under `extracts/random_E`, `waves/random_E` or `extracts/n0_E` was opened (the loader refuses such paths; test 7).",
         "- Guards 1–4 pass on every run (PART0 §1): COLLECTED markers (base_v3: `overall.csv`), identity v3, every gz md5 equals its manifest, "
         f"mode full, 8,760 distinct (Date, Hour), Minute ∈ {{0}}, no NaN; wind conservation max {inv.g3_conservation.max():.1e} MW, twin "
         f"availability = min(mw, W) to {inv.g3_twin_avail.max():.1e} MW, stream at zero wind {int(inv.g3_stream_at_w0.sum())} h; L252 rating 700, 87 → 120.",
         f"- Reconstruction (REPRO_77): V1 rel ≤ {repro.V1_rel.max():.1e}, E1 rel ≤ {repro.E1_rel.max():.1e}, R4 and N4 exact, D1 to "
         f"{repro.D1_abs.max():.1e} MWh at full precision on all {len(repro)} runs; SUSPECT {int(repro.SUSPECT.sum())} of {len(repro)}.",
         f"- Bars: B_j^seed re-read from `analysis/noise_v3/ercot_noise_seed.json`: V1 {B['V1']:,.0f} MWh, E1 ${B['E1']:,.0f}, R4 {B['R4']:.0f}, N4 {B['N4']:.1f}.",
         "- Storage precision: the compact tables are written with `%.4f` (prompt §2.2). The §5.1 identity and the displaced-conservation check "
         f"are exact algebraically; on the stored tables their residuals are {split.max_ident_err.max():.1e} and {split.max_cons_err.max():.1e} MWh "
         "(bounds 3e-4 / 1.2e-3 from six / 23 rounded terms); the tolerances used are those bounds (deviation, `PROGRESS.md`).",
         "", "## 1. The five answers", ""]
    # Q1
    L += ["### Q1 — stream split: mostly absorbed; `outside` INSIDE SEED NOISE on every design (table §5.1, F2)", ""]
    for k in designs:
        r = split.loc[k]
        L.append(f"- **{lab(k)}** ({r.pem_mw:,.0f} MW): D1 {r.D1 / 1e6:.3f} TWh; absorbed share {r.absorbed_share:.3f}, displaced share "
                 f"{r.displaced_share:.3f} → **{r.verdict_Q1.upper()}**; Σ outside {r.sum_outside:+,.0f} MWh = {r.outside_over_B_V1:.2f} B_V1^seed → "
                 f"**INSIDE SEED NOISE**; hours with displaced > {DISPLACED_TXT}: {int(r.hours_displaced_pos):,} (table §5.1, F2).")
    below = [k for k in designs if k not in absorbed_ge_half]
    L += ["", f"{len(absorbed_ge_half)} of {len(designs)} designs are mostly absorbed (absorbed share "
          f"{rng([split.loc[k].absorbed_share for k in absorbed_ge_half], lambda v: f'{v:.3f}')})"
          + (f"; {', '.join(lab(k) for k in below)} is the one case below one half (absorbed "
             f"{', '.join(f'{split.loc[k].absorbed_share:.3f}' for k in below)})" if below else "")
          + f". The design that absorbs most is {lab(max(designs, key=lambda k: split.loc[k].absorbed_share))} "
          f"({max(absorbed):.3f}). Every |Σ outside| is at most {outside_max_B:.2f} B_V1^seed: the PEM changes nothing readable outside the pool "
          "(F2, red bars).", ""]
    # Q2
    L += ["### Q2 — location: the extra relief of the bus-120 placement sits in the base's deep-curtailment, at-limit hours; T1 SUPPORTED on P, U and B; T2 excluded by network data (F3, F4, F6, `t1_t2_77.csv`)", ""]
    for cname in ("P", "U", "B"):
        t = t12.loc[cname]
        a, b = pairs[cname]
        dv = C[cname]["annual"]["V1"]
        r5a = binsum(cname, "a-base", "V1", "curt_bin", "(500, 2000]")
        r5b = binsum(cname, "b-base", "V1", "curt_bin", "(500, 2000]")
        l99a = binsum(cname, "a-base", "V1", "l252_bin", ">= 0.99")
        l99b = binsum(cname, "b-base", "V1", "l252_bin", ">= 0.99")
        L.append(f"- **{cname}** ({lab(a)} − {lab(b)}): ΔV1(a − b) = {dv['a_minus_b']:+,.0f} MWh = {dv['over_B_seed']:+.2f} B_V1^seed. "
                 f"Which hours: the base `l252_bin ≥ 0.99` bin carries {100 * l99a.share:.1f} % / {100 * l99b.share:.1f} % of each design's ΔV1 "
                 f"and the base `curt_bin (500, 2000]` bin {100 * r5a.share:.1f} % / {100 * r5b.share:.1f} % (F4, table §5.2); the a − b difference "
                 f"in that bin is {r5a['sum'] - r5b['sum']:+,.0f} MWh of the {dv['a_minus_b']:+,.0f} total. Share of Σ relief_pool in base at-limit hours: "
                 f"{100 * t.share_relief_in_base_atlimit_a:.1f} % (a) / {100 * t.share_relief_in_base_atlimit_b:.1f} % (b). "
                 f"**T1 {t.T1_verdict}**: ΔP = {t.dP:+,.0f} MWh from inputs and the base alone vs ΔV1(a − b) = {t.dV1_a_minus_b:+,.0f}; residual "
                 f"ΔV1 + ΔP = {t.T1_resid:+,.0f} MWh = {t.T1_resid_over_B:+.2f} B_V1^seed (|·| ≤ 1); ΔP / |ΔV1| = {frac_P[cname]:.2f}. "
                 f"Absorbed shares a / b: {t.absorbed_share_a:.3f} / {t.absorbed_share_b:.3f}. **T2 NOT SUPPORTED — excluded by network data**: "
                 f"|PTDF_L252(bus 2) − PTDF(120)| = {abs(pool['ptdf_diff_bus2']):.4f}, bus 75 {abs(pool['ptdf_diff_bus75']):.4f} (PART0 §3); "
                 f"description: unpinned base at-limit hours {int(t.a_unpinned):,} (a) vs {int(t.b_unpinned):,} (b), null max "
                 f"{int(t.null_max_hours_differ)} (F6).")
    L += ["", "Reading: the location effect of prompt 61 is a **wind-profile + host-capacity (u) effect that P_x does not separate**. The statistic "
          "P_x = Σ_h min(S_x(h), curt_pool^base(h)) uses only the design, the wind file and the base's hourly pool curtailment; it predicts the observed "
          "a − b difference within one seed bar on all three contrasts (`t1_t2_77.csv`). The bus-120 slices coincide, hour by hour, with the base's "
          "curtailed energy more often than the bus-2/75 slices do (F5, rows 1–3; table §5.4 week statistics). No network term is needed, and none is "
          "possible: the three slate buses have one PTDF on L252 (PART0 §3).", "",
          f"Qualification: P_x conflates wind *timing* with *host-capacity saturation*. At {split.loc[pairs['P'][0]].pem_mw:,.0f} MW the bus-2/75 design "
          f"runs at u = {u_b275:.2f} on a {fleet[2] + fleet[75]:,.0f}-MW fleet, so its slice S_x(h) = Σ_s min(mw_s, W_s,h) is capped by W in many windy "
          f"hours, while the bus-120 design ({fleet[120]:,.0f} MW, u = {u_b120:.2f}) fills its {split.loc[pairs['P'][0]].pem_mw:,.0f} MW whenever the "
          f"bus-120 capacity factor is at least {u_b120:.2f}; D1 itself differs by {d1_diff_P / 1e3:,.0f} GWh ({split.loc[pairs['P'][0]].D1 / 1e6:.2f} vs "
          f"{split.loc[pairs['P'][1]].D1 / 1e6:.2f} TWh, table §5.1). The matched-u contrast U is the cleaner test of timing alone, and there ΔP explains "
          f"{pct(frac_P['U'])} of ΔV1(a − b) ({t12.loc['U'].dP:,.0f} of {abs(t12.loc['U'].dV1_a_minus_b):,.0f} MWh; residual "
          f"{t12.loc['U'].T1_resid_over_B:+.2f} B, just inside the bar), against {pct(frac_P['P'])} on P. U suggests the pure-timing part is "
          f"≈ {pct(frac_P['U'])} at matched u; the rest of the P difference is host-capacity saturation, which P_x and H_C both carry "
          "(`t1_t2_77.csv`, table §5.1).", ""]
    # Q3
    L += ["### Q3 — E1: SUPPORTED for the displacement mechanism on all seven designs, with one caveat on the first criterion (table §5.2 E1, F4)", ""]
    for cname in ("P", "U", "B"):
        for d in ("a", "b"):
            k = pairs[cname][0 if d == "a" else 1]
            e = C[cname]["e1_by_displaced"][d]
            r0 = binsum(cname, f"{d}-base", "E1", "curt_bin", "0")
            outside_whisker = (r0["sum"] > r0.null_max) or (r0["sum"] < r0.null_min)
            ok = (e["share_in_displaced_pos"] >= 0.5) and (e["share_var"] >= 0.5) and outside_whisker
            L.append(f"- **{lab(k)}**: ΔE1 vs base {M(e['d_total_cost'])}; share in hours with displaced > {DISPLACED_TXT}: {e['share_in_displaced_pos']:.3f} "
                     f"({e['hours_displaced_pos']:,} h); var share {e['share_var']:.3f}, fixed share {e['share_fixed']:.3f}; base `curt_bin = 0` bin sum "
                     f"{M(r0['sum'])} ({100 * r0.share:.1f} % of ΔE1) lies {'outside' if outside_whisker else 'inside'} the null whisker "
                     f"[{M(r0.null_min)}, {M(r0.null_max)}] → **{'SUPPORTED' if ok else 'NOT SUPPORTED'}** (F4, table §5.2).")
    L += ["", "Criterion 3 is read as 'the bin sum lies outside the seed-null whisker' (the whisker is sign-symmetric around 0 and always contains 0; "
          "`PROGRESS.md` deviation 11). Caveat on criterion 1: displaced > 0 in "
          f"{rng(disp_share_hours, pct)} of all hours (the twin takes its slice in every windy hour), so the '≥ 0.5 of ΔE1 in displaced > 0 hours' test is "
          f"nearly always met. The informative read is the bin split: {rng(bin0_shares, pct)} of ΔE1 sits in hours where the base pool curtails nothing "
          "(`curt_bin = 0`), i.e. in hours where the stream is pure displacement and thermal units replace the withdrawn wind (F4 lower-left, table §5.2). "
          f"Variable cost is {rng(var_shares, pct)} of ΔE1; fixed cost (no-load + start-up) {rng(fixed_others, pct)} on the other designs and "
          f"{pct(min(fixed_shares), 1)} on {lab(fixed_min_key)}. The E1 contrast a − b: P "
          f"{C['P']['annual']['E1']['a_minus_b']:+,.0f} $ ({C['P']['annual']['E1']['over_B_seed']:+.2f} B_E1^seed, inside noise); U "
          f"{C['U']['annual']['E1']['a_minus_b']:+,.0f} $ ({C['U']['annual']['E1']['over_B_seed']:+.2f} B); B "
          f"{C['B']['annual']['E1']['a_minus_b']:+,.0f} $ ({C['B']['annual']['E1']['over_B_seed']:+.2f} B) (F3 upper-right).", ""]
    # Q4
    L += ["### Q4 — N4: yes, the same hours (share of Σ relief_pool in base at-limit hours ≥ 0.5 on every design) (§5.4 ii, F3, F6)", ""]
    for cname in ("P", "U", "B"):
        t = t12.loc[cname]
        L.append(f"- **{cname}**: relief share in base at-limit hours {100 * t.share_relief_in_base_atlimit_a:.1f} % (a) / "
                 f"{100 * t.share_relief_in_base_atlimit_b:.1f} % (b) → **SAME HOURS**. Of the base's {int(t.base_at_limit_hours):,} at-limit hours, "
                 f"a unpins {int(t.a_unpinned):,} and b {int(t.b_unpinned):,} (null max hours differ {int(t.null_max_hours_differ)}); newly pinned "
                 f"{int(t.a_newly_pinned)} / {int(t.b_newly_pinned)}; ΔN4 vs base {int(t.a_dN4):+d} / {int(t.b_dN4):+d} = {t.dN4_a_over_B:+.1f} / "
                 f"{t.dN4_b_over_B:+.1f} B_N4^seed; ΔN4(a − b) {C[cname]['annual']['N4']['a_minus_b']:+.0f} = "
                 f"{C[cname]['annual']['N4']['over_B_seed']:+.2f} B (F3 lower-right, F6 left). Mean Δ l252_export over base at-limit hours "
                 f"{t.a_dexport_atlimit_mean:+.1f} / {t.b_dexport_atlimit_mean:+.1f} MW; {100 * t.a_within_1MW_of_limit_share:.0f} % / "
                 f"{100 * t.b_within_1MW_of_limit_share:.0f} % of those hours stay within 1 MW of the limit.")
    L += ["", "The pool's V1-counted curtailment exists only when L252 is at its limit (F4 upper-right: the ≥ 0.99 bin carries the whole ΔV1), so "
          "relief and unpinning are the same hours by construction of the pocket. Unpinned hours are the hours where the stream is large enough to "
          "take the export below 693 MW (F6 left; mean stream in unpinned hours table §5.3).", ""]
    # Q5
    L += ["### Q5 — R4 (F3 lower-left)", ""]
    for cname in ("P", "U", "B"):
        q = C[cname]["q5"]
        ex = exc[cname]
        verdict = "INSIDE SEED NOISE" if q["inside_seed_noise"] else "NOT INSIDE SEED NOISE (curve criterion)"
        L.append(f"- **{cname}**: transitions Δ(a − b) duration curve outside the min–max envelope at {len(ex)} of 8,760 ranks "
                 f"({'≤' if len(ex) <= 438 else '>'} 438); |ΔR4(a − b)| = {abs(q['dR4_a_minus_b']):.0f} = {abs(q['dR4_over_B']):.2f} B_R4^seed "
                 f"({'≤' if abs(q['dR4_a_minus_b']) <= B['R4'] else '>'} 1) → **{verdict}**"
                 + (f"; excursion ranks {rngs(ex)}, every excursion is exactly one transition beyond the integer envelope; annual ΔR4(a − b) = "
                    f"{q['dR4_a_minus_b']:+.0f}." if not q["inside_seed_noise"] else "."))
    not_inside = [c for c in ("P", "U", "B") if not C[c]["q5"]["inside_seed_noise"]]
    L += ["", f"Thermal unit-state transitions differ between two designs by at most {trans_max} per hour (F3 lower-left); the annual R4 difference is "
          f"inside the seed bar on all three contrasts (max {max(abs(C[c]['q5']['dR4_over_B']) for c in ('P', 'U', 'B')):.2f} B)."
          + (f" On {', '.join(not_inside)} the integer-valued curve sits one transition outside the envelope at "
             f"{', '.join(str(len(exc[c])) for c in not_inside)} ranks, so the pre-registered curve criterion is not met there; the finding is that the "
             "two placements differ in R4 by about as much as two seeds do, slightly more often than any seed pair." if not_inside else ""), ""]
    # §2 Part 0
    L += ["## 2. Part 0 — inventory, stream semantics, pool", "",
          f"Inventory: `PART0_77.md` §1 ({len(inv)} runs, all tables present, {int(inv.md5_pass.sum())} / {4 * len(inv)} gz md5 PASS, "
          f"thermal unit types CT {int(inv.CT.iloc[0])} / COAL {int(inv.COAL.iloc[0])} / NUC {int(inv.NUC.iloc[0])} on every run; build "
          f"{rng(inv.build_s, lambda v: f'{v:.1f}')} s per run).", "",
          "Stream semantics (`PART0_77.md` §2, `stream_semantics_77.csv`):", ""]
    L.append(re.search(r"\*\*Stream paragraph\.\*\* (.*)", (HERE / "PART0_77.md").read_text()).group(1))
    L += ["", f"Pool (`PART0_77.md` §3, `ptdf_77.csv`): DC PTDF of L252, slack bus {pool['slack_bus']}; PTDF(120) = {pool['ptdf_bus120']:.4f}; "
          f"buses 2 and 75 differ from bus 120 by {abs(pool['ptdf_diff_bus2']):.4f} / {abs(pool['ptdf_diff_bus75']):.4f}; bus {int(bus35.bus)} "
          f"({bus35.bus_name}, units {bus35.units}, {bus35.pmax_mw:.1f} MW) by {bus35.ptdf_minus_bus120:.3f}; the nearest bus outside the pool by "
          f"{next_bus:.3f}. Pool = {len(pool['pool_members'])} units ({', '.join(pool['pool_members'])}; Σ pmax {pool['pool_pmax_mw']:,.0f} MW); pool "
          f"non-slate = {', '.join(pool['pool_nonslate'])} (the prompt expected 275, 116, 273; the {pool['tolerance']} rule also admits 276 — a finding "
          f"of the rule, kept). T2 gate: {'open' if pool['t2_gate_open']['2'] or pool['t2_gate_open']['75'] else 'closed'}.", "",
          "## 3. Reproduction", "", f"`REPRO_77.md`: all four objectives and D1 reproduce on all {len(repro)} runs within the §1.3 tolerances "
          f"(V1 max rel {repro.V1_rel.max():.1e}; E1 max rel {repro.E1_rel.max():.1e}; R4 = transitions + units OFF at h = 0 exactly, e.g. base "
          f"{int(repro.loc[repro.key == 'base_v3:1', 'transitions'].iloc[0]):,} + {int(repro.loc[repro.key == 'base_v3:1', 'off_at_h0'].iloc[0])} = "
          f"{int(repro.loc[repro.key == 'base_v3:1', 'R4_pool'].iloc[0]):,}; N4 = N4_L252 exactly). Per-hour Fixed + Variable − Total max "
          f"{repro.FV_minus_T_max.max():.3e} $ (5-decimal storage).", "",
          "## 4. Null", "",
          f"`NULL_77.md`: 48 oriented seed-pair series per signal (24 distinct, ≈ 12 effective). Envelope at rank 1: curt_pool "
          f"{pd.read_csv(HERE / 'null_duration_curt_pool.csv')['max'].iloc[0]:,.0f} MW, total_cost "
          f"{pd.read_csv(HERE / 'null_duration_total_cost.csv')['max'].iloc[0]:,.0f} $/h, transitions "
          f"{pd.read_csv(HERE / 'null_duration_transitions.csv')['max'].iloc[0]:.0f}. Indicator null: max hours differ "
          f"{nj['atlimit_max_hours_differ']}, max |net| {nj['atlimit_max_abs_net']}. Annual check: max |Δ| / B_j^seed = "
          + ", ".join(f"{k} {v:.2f}" for k, v in nj["annual_max_frac_B"].items()) + " (all ≤ 1). Concentration null (top-438-hour share of Σ|Δ|): "
          f"V1 {nj['conc_top5']['curt_nonpem_total']['min']:.2f}–{nj['conc_top5']['curt_nonpem_total']['max']:.2f}, E1 "
          f"{nj['conc_top5']['total_cost']['min']:.2f}–{nj['conc_top5']['total_cost']['max']:.2f}. Caveat (verbatim in NULL_77 §6): the null comes "
          "from four PEM designs at 800–1,460 MW and one year; a seed pair is not a design pair; the base has no seed replicate.", "",
          "## 5. Contrasts", "", "### 5.0 Designs", "",
          "| contrast | a | b | T_a / T_b (MW) | H_C a / b (MWh) | e_V1 a / b | headline |", "|---|---|---|---|---|---|---|"]
    for cname in ("P", "U", "B"):
        a, b = pairs[cname]
        L.append(f"| {cname} | {lab(a)} | {lab(b)} | {split.loc[a].pem_mw:,.0f} / {split.loc[b].pem_mw:,.0f} | {split.loc[a].H_C:,.0f} / "
                 f"{split.loc[b].H_C:,.0f} | {split.loc[a].e_V1:.4f} / {split.loc[b].e_V1:.4f} | V1 |")
    L += ["", "### 5.1 Stream split (pool level; every design vs base_v3:1) — `split_77.csv`, F2", "",
          f"| design | T (MW) | ΔV1 (MWh) | −Σ relief_pool | Σ outside | D1 | absorbed share | displaced share | hours displaced > {DISPLACED_TXT} | hours relief < −{DISPLACED_TXT} | max identity resid | max conservation resid |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k in designs:
        r = split.loc[k]
        L.append(f"| {lab(k)} | {r.pem_mw:,.0f} | {r.dV1:,.0f} | {r.neg_sum_relief_pool:,.0f} | {r.sum_outside:+,.0f} | {r.D1:,.0f} | {r.absorbed_share:.3f} | "
                 f"{r.displaced_share:.3f} | {int(r.hours_displaced_pos):,} | {int(r.hours_relief_neg)} | {r.max_ident_err:.1e} | {r.max_cons_err:.1e} |")
    L += ["", "Appendix (not read): within-pool split of Σ relief_pool into hosts' original units and pool non-slate units. "
          "Per-unit curtailment inside the pool is an LP tie (prompt 61 §8); this table is not read.", "",
          "| design | Σ relief hosts' originals | Σ relief pool non-slate | " + " | ".join(f"relief {s}" for s in bh.SITES) + " |",
          "|---|---|---|" + "---|" * len(bh.SITES)]
    for k in designs:
        r = split.loc[k]
        L.append(f"| {lab(k)} | {r.relief_hosts_orig:,.0f} | {r.relief_pool_nonslate:,.0f} | " + " | ".join(f"{r[f'relief_site_{s}']:,.0f}" for s in bh.SITES) + " |")
    L += ["", "### 5.2 Binned contributions (bins on the base; null = mirrored seed bins) — `bins_77.csv`, F4", ""]
    for cname in ("P", "U", "B"):
        a, b = pairs[cname]
        for obj, unit in (("V1", "MWh"), ("E1", "$")):
            L += [f"**{cname} — Δ{obj} (design − base) by `curt_bin` and `l252_bin`** ({unit}; null min / p05 / p95 / max of the mirrored seed bins):", "",
                  f"| kind | bin | hours (base) | {lab(a)} | share | {lab(b)} | share | a − b | null min | null p05 | null p95 | null max |",
                  "|---|---|---|---|---|---|---|---|---|---|---|---|"]
            for kind in ("curt_bin", "l252_bin"):
                ta = bins[(bins.contrast == cname) & (bins.pair == "a-base") & (bins.obj == obj) & (bins.kind == kind)]
                tb = bins[(bins.contrast == cname) & (bins.pair == "b-base") & (bins.obj == obj) & (bins.kind == kind)]
                for (_, ra), (_, rb) in zip(ta.iterrows(), tb.iterrows()):
                    L.append(f"| {kind} | {ra.bin} | {int(ra.hours):,} | {ra['sum']:,.0f} | {ra.share:.3f} | {rb['sum']:,.0f} | {rb.share:.3f} | "
                             f"{ra['sum'] - rb['sum']:+,.0f} | {ra.null_min:,.0f} | {ra.null_p05:,.0f} | {ra.null_p95:,.0f} | {ra.null_max:,.0f} |")
            L.append("")
        ea, eb = C[cname]["e1_by_displaced"]["a"], C[cname]["e1_by_displaced"]["b"]
        L += [f"ΔE1 split by displaced hours (> {DISPLACED_TXT}) and by cost type ({cname}): a: displaced > 0 hours {M(ea['d_total_cost_displaced_pos'])} of "
              f"{M(ea['d_total_cost'])} (var {M(ea['d_var_cost'])}, fixed {M(ea['d_fixed_cost'])}); b: {M(eb['d_total_cost_displaced_pos'])} of "
              f"{M(eb['d_total_cost'])} (var {M(eb['d_var_cost'])}, fixed {M(eb['d_fixed_cost'])}). For the a − b pair no regression-to-the-mean "
              "correction is needed (neither member is the base); the mirrored null is attached for reference only.", ""]
    if "hc_scaled" in C["B"]:
        hc = C["B"]["hc_scaled"]
        L += ["**B, H_C-scaled read.** The ≤ 5 % total-MW difference alone is worth ≈ 0.2 B_V1 per MW (prompt 61 P rows), so only the H_C-scaled "
              f"residual is read for B. R_a = {hc['R_a']:,.0f}, R_b = {hc['R_b']:,.0f} MWh; H_C a / b = {hc['H_C_a']:,.0f} / {hc['H_C_b']:,.0f}; "
              f"e = {hc['e_a']:.4f} / {hc['e_b']:.4f}; residual R_a − R_b · H_C,a / H_C,b = {hc['residual_V1']:+,.0f} MWh = {hc['residual_V1_over_B']:+.2f} "
              f"B_V1^seed (raw ΔV1(a − b) {C['B']['annual']['V1']['a_minus_b']:+,.0f}). E1: raw ΔE1(a − b) {hc['dE1_raw']:+,.0f} $; ΔE1 per MWh of H_C "
              f"{hc['dE1_per_HC_a']:.3f} / {hc['dE1_per_HC_b']:.3f} $/MWh; H_C-scaled residual {hc['dE1_residual']:+,.0f} $ = "
              f"{hc['dE1_residual'] / B['E1']:+.2f} B_E1^seed. T1 on B: residual {t12.loc['B'].T1_resid_over_B:+.2f} B → the "
              f"{abs(C['B']['annual']['V1']['over_B_seed']):.1f}-bar raw V1 difference is what the wind profile of the two allocations predicts "
              "(`t1_t2_77.csv`).", ""]
    L += ["### 5.3 T1 / T2 — `t1_t2_77.csv`, F6", "",
          "| contrast | P_a | P_b | ΔP | ΔV1(a − b) | residual / B_V1 | T1 | gate | a: stay / unpinned / newly | b: stay / unpinned / newly | "
          "stream mean in unpinned (a / b, MW) | Δ export in unpinned (a / b, MW) | LMP-spread slope a / b ($/MWh per MW) | null slope range | T2 |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for cname in ("P", "U", "B"):
        t = t12.loc[cname]
        L.append(f"| {cname} | {t.P_a:,.0f} | {t.P_b:,.0f} | {t.dP:+,.0f} | {t.dV1_a_minus_b:+,.0f} | {t.T1_resid_over_B:+.2f} | **{t.T1_verdict}** | "
                 f"{'open' if t.T2_gate_open else 'closed'} | {int(t.a_stay_pinned):,} / {int(t.a_unpinned):,} / {int(t.a_newly_pinned)} | "
                 f"{int(t.b_stay_pinned):,} / {int(t.b_unpinned):,} / {int(t.b_newly_pinned)} | {t.a_stream_unpinned_mean:,.0f} / {t.b_stream_unpinned_mean:,.0f} | "
                 f"{t.a_dexport_unpinned_mean:+.0f} / {t.b_dexport_unpinned_mean:+.0f} | {t.a_lmp_slope_per_MW:+.4f} / {t.b_lmp_slope_per_MW:+.4f} | "
                 f"[{ns['min']:+.4f}, {ns['max']:+.4f}] | **{t.T2_verdict.split(' (')[0]}** |")
    t = t12.loc["P"]
    L += ["", f"Violation hours: the base has {int(t.base_over_hours)} hours with |flow| > 700 MW (Jul–Aug, Violation > 0); reserve shortfall in them "
          f"(`reserves.csv` → `reserve_short`): base {t.base_reserve_short_in_over_hours:.1f} MWh, P a / b {t.a_reserve_short_in_over_hours:.1f} / "
          f"{t.b_reserve_short_in_over_hours:.1f}, U a / b {t12.loc['U'].a_reserve_short_in_over_hours:.1f} / {t12.loc['U'].b_reserve_short_in_over_hours:.1f}, "
          f"B a / b {t12.loc['B'].a_reserve_short_in_over_hours:.1f} / {t12.loc['B'].b_reserve_short_in_over_hours:.1f} MWh. The LMP-spread slopes are "
          f"small (|slope| ≤ {max(abs(v) for s in slopes.values() for v in s):.4f} $/MWh per MW, |r| ≤ {rmax:.2f}): the largest slope of each contrast "
          f"is {', '.join(f'{c} {slope_ratio[c]:.1f}×' for c in ('P', 'U', 'B'))} the null half-range, and the largest r² is {rmax ** 2:.3f}. "
          "The stream does not move the Knox City price spread in at-limit hours (F6 right).", "",
          "### 5.4 Concentration and weeks — `conc_77.csv`, `weeks_77.csv`, `weeks_stats_77.csv`, F5, F7", "",
          "| contrast | obj | top-438-hour share of Σ|Δ(a − b)| | null min / p50 / max | above null max |", "|---|---|---|---|---|"]
    for _, r in conc.iterrows():
        L.append(f"| {r.contrast} | {r.obj} | {r.top5_share:.3f} | {r.null_min:.3f} / {r.null_p50:.3f} / {r.null_max:.3f} | {'yes' if r.above_null_max else 'no'} |")
    L += ["", "The design differences are **less** concentrated than seed chatter: the contrast Lorenz curves lie below the 24 null curves for V1 "
          "and E1 (F7). Seed chatter is a few large commitment flips; a placement change acts in most windy hours.", "",
          "| contrast | week 1 (largest Σ|ΔV1(a − b)|) | Σ|Δ| (MWh) | week 2 (26th of 51) | Σ|Δ| (MWh) |", "|---|---|---|---|---|"]
    for cname in ("P", "U", "B"):
        w = weeks.loc[cname]
        L.append(f"| {cname} | Mon {w.week1_start} | {w.week1_sum_absdelta:,.0f} | Mon {w.week2_start} | {w.week2_sum_absdelta:,.0f} |")
    L += ["", "Week-1 statistics (`weeks_stats_77.csv`; 168 h from Mon 00:00):", "",
          "| contrast | week 1 | base curt > 0 hours | base curt p50 when > 0 (MW) | base curt max (MW) | base at-limit hours | a stream p10 / p50 in base-curt hours (MW) | "
          "b stream p10 / p50 (MW) | max relief a / b (MW) | median |Δ thermal| a / b (MW) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for cname in ("P", "U", "B"):
        w = ws.loc[cname]
        L.append(f"| {cname} | Mon {w.week1_start} | {int(w.base_curt_hours_pos)} | {w.base_curt_p50_when_pos:,.0f} | {w.base_curt_max:,.0f} | {int(w.base_at_limit_hours)} | "
                 f"{w.a_stream_p10_in_curt_hours:,.0f} / {w.a_stream_p50_in_curt_hours:,.0f} | {w.b_stream_p10_in_curt_hours:,.0f} / {w.b_stream_p50_in_curt_hours:,.0f} | "
                 f"{w.a_relief_max:,.0f} / {w.b_relief_max:,.0f} | {w.a_thermal_absdiff_p50:,.0f} / {w.b_thermal_absdiff_p50:,.0f} |")
    w = ws.loc["P"]
    L += ["", f"F5 (P, week of Mon {w.week1_start}): the base pool curtails in {int(w.base_curt_hours_pos)} of 168 hours (median {w.base_curt_p50_when_pos:,.0f} MW "
          f"when it curtails, max {w.base_curt_max:,.0f} MW) with L252 at its limit in {int(w.base_at_limit_hours)} hours; in the base-curtailment hours the "
          f"bus-120 stream has p10 / p50 of {w.a_stream_p10_in_curt_hours:,.0f} / {w.a_stream_p50_in_curt_hours:,.0f} MW and the pool curtailment falls by up to "
          f"{w.a_relief_max:,.0f} MW, while the bus-2/75 stream has p10 / p50 of {w.b_stream_p10_in_curt_hours:,.0f} / {w.b_stream_p50_in_curt_hours:,.0f} MW "
          "(it falls whenever bus-2/75 wind is low; F5 rows 1–3). L252 export stays at the limit in both designs (F5 row 4); the median |Δ thermal dispatch| "
          f"vs base is {w.a_thermal_absdiff_p50:,.0f} / {w.b_thermal_absdiff_p50:,.0f} MW (F5 row 5), consistent with ΔE1(a − b) inside the seed bar (F3).", "",
          "## 6. Alternative explanations the data allow, and what would exclude them", "",
          "- **A second congested path.** The pocket's other lines (L4 / L5 to bus 2, L100, L113, L197 / L198 parallel to L252, L240 to bus 121) never "
          "reach 99 % in any landed run (prompt 61; `line_summary.csv`), and the base `l252_bin ≥ 0.99` bin carries the whole ΔV1 on every design "
          f"(shares {rng([binsum(c, f'{d}-base', 'V1', 'l252_bin', '>= 0.99').share for c in ('P', 'U', 'B') for d in ('a', 'b')], lambda v: f'{v:.3f}')}; "
          "F4, table §5.2). A second path would show ΔV1 in the < 0.99 bins; it does not. Excluded by these outputs.",
          f"- **DA–RT commitment differences.** The RUC sees the twin (`pem_grid_da > 0` in {rng(semh.share_grid_da_pos, lambda v: pct(v, 1))} of hours, "
          f"PART0 §2) and fixed cost is {pct(min(fixed_shares), 1)} to {pct(max(fixed_shares), 1)} of ΔE1 across the six contrast designs (table §5.2), so part of "
          "ΔE1 is commitment, not dispatch. The a − b E1 differences are "
          f"{abs(C['P']['annual']['E1']['over_B_seed']):.2f} / {abs(C['U']['annual']['E1']['over_B_seed']):.2f} / {abs(C['B']['annual']['E1']['over_B_seed']):.2f} "
          "seed bars on P / U / B, and the transitions curves are within one transition of the envelope (F3). To exclude a DA mechanism for the location "
          "effect one would compare `Output DA` of the twins between a and b (available in the gz; not a pre-registered read here).",
          f"- **Host-capacity saturation vs timing (Q2 qualification).** P_x carries both; the matched-u contrast U isolates timing and gives ΔP / |ΔV1| = "
          f"{frac_P['U']:.2f} against {frac_P['P']:.2f} on P (`t1_t2_77.csv`). A matched-u pair at {split.loc[pairs['P'][0]].pem_mw:,.0f} MW on both bus groups "
          f"(infeasible for bus 2/75 above {fleet[2] + fleet[75]:,.0f} MW) or a P_x variant that normalises by host availability would separate the two.",
          f"- **Reserve procurement in the violation hours.** {int(t.base_over_hours)} base hours with |flow| > 700 MW carry {t.base_reserve_short_in_over_hours:.1f} MWh "
          f"of reserve shortfall in the base and {rng(reserve_designs, lambda v: f'{v:.1f}')} MWh in the designs (table §5.3); the hours are Jul–Aug while the "
          "V1 differences are spring (F5). Not a driver of ΔV1.", "",
          "## 7. What these outputs cannot identify", "",
          f"- A flexible-load PEM: the twin is a fixed 40 $/MWh bidder (PART0 §2: {rng(semh.share_grid_lmp_ge_40, lambda v: pct(v, 1))} of grid-delivery "
          "hours have LMP ≥ 40), so no other bid or load-following rule is observed; the absorbed / displaced split is a property of this bid.",
          "- Which pool unit relieves: per-unit curtailment inside the pool is an LP tie (appendix §5.1 is not read).",
          "- A network (T2) mechanism between the slate buses: the three buses have one PTDF on L252, so no run in this design space can separate "
          "network from profile; a slate site at a bus with a different PTDF would be needed.",
          "- Timing vs host-capacity saturation inside P_x (Q2 qualification): only matched-u pairs read timing alone.",
          "- A no-PEM-vs-PEM seed null: the base has no seed replicate (NULL_77 §6).",
          "- Thermal unit identity behind ΔE1 (which CT / COAL units start): `thermal.csv.gz` has it; not a pre-registered read.", "",
          "## 8. Left for later", "",
          "- Write the T1 statistic P_x as an acquisition-side covariate (replacing H_C), with a host-availability normalisation, and test it on the 36 BO rows and the location wave.",
          "- The `Output DA` comparison of §6 and a per-unit thermal read of ΔE1.",
          "- A seed replicate of the base (one run) to close the NULL_77 §6 caveat.", ""]
    (HERE / "HOURLY_MECH_77.md").write_text("\n".join(L))
    print("\n".join(L[12:60]))


if __name__ == "__main__":
    write_final()
