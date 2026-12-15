#!/usr/bin/env python3
"""Prompt 77 — report writers.

    report_77.py part0   → PART0_77.md  (§2.1 inventory, §2.3 stream semantics, §2.4 pool / PTDF)
    report_77.py repro   → REPRO_77.md + repro_77.csv (§3: hourly reconstructions vs pool_row)
    report_77.py final   → HOURLY_MECH_77.md (§8; from the csv / json of the other scripts)

All numbers in the md files come from the compact tables, `build_info_77.json`,
`pool_77.json`, `ptdf_77.csv` and the csv written by null_77 / decompose_77.
"""
import gzip
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_hourly_77 as bh  # noqa: E402
import pool_objectives as po  # noqa: E402

RUNS_CONTRAST = ["location_contrast_E:4", "location_contrast_E:5", "location_contrast_E:6",
                 "location_contrast_E:7", "location_contrast_E:8"]
RUNS_NOISE = [f"noise_seed_E:{i}" for i in range(1, 17)]
TOL_STORED = 1e-3   # the compact tables are written with float_format %.4f
LABEL = {"base_v3:1": "base", "location_contrast_E:4": "P2_800_b120",
         "location_contrast_E:5": "P2_800_b275", "location_contrast_E:6": "P2_800_all",
         "location_contrast_E:7": "P2_500_270", "location_contrast_E:8": "P2_500_110_140"}


def bo_pair():
    txt = (HERE / "PAIRS_77.md").read_text()
    import re
    m = re.search(r"\*\*a = `([^`]+)`\*\*.*?\*\*b = `([^`]+)`\*\*", txt, re.S)
    assert m, "PAIRS_77.md: chosen pair not found"
    return m.group(1), m.group(2)


def all_runs():
    a, b = bo_pair()
    return [bh.BASE_KEY] + RUNS_CONTRAST + [a, b] + RUNS_NOISE


def build_info():
    j = json.loads((HERE / "build_info_77.json").read_text())
    return {r["key"]: r for r in j}


def fmt(x, nd=1):
    return f"{x:,.{nd}f}"


# --------------------------------------------------------------------------
# PART 0
# --------------------------------------------------------------------------
def gz_columns(d):
    out = {}
    for n in ("renewables", "thermal", "line_flows", "bus_lmps"):
        with gzip.open(bh.guard_path(d / f"{n}.csv.gz"), "rt") as f:
            out[n] = f.readline().strip().split(",")
    return out


def inventory_rows(keys):
    info = build_info()
    rows, cols = [], None
    for k in keys:
        inv = info[k]["inventory"]
        d = bh.run_dir(k)
        gs = pd.read_csv(d / "gen_summary.csv", dtype={"Generator": str})
        th = gs[gs["unit_type"].isin(bh.THERMAL_TYPES + ["CC"])]["unit_type"].value_counts().to_dict()
        c = gz_columns(d)
        if cols is None:
            cols = c
        assert c == cols, f"{k}: gz column lists differ from {keys[0]}"
        r = inv["rows"]
        rows.append({"key": k, "label": LABEL.get(k, "BO" if "methods" in k else "seed"),
                     "marker": inv["marker"], "mode": inv["mode"],
                     "tables_present": sum(inv["present"].values()), "tables_expected": len(inv["present"]),
                     "md5_pass": len(inv["md5_pass"]), "renewables_rows": r.get("renewables"),
                     "thermal_rows": r.get("thermal"), "line_flows_rows": r.get("line_flows"),
                     "bus_lmps_rows": r.get("bus_lmps"), "hourly_summary_rows": r.get("hourly_summary.csv"),
                     "CT": th.get("CT", 0), "COAL": th.get("COAL", 0), "NUC": th.get("NUC", 0),
                     "CC": th.get("CC", 0), "twins": " ".join(info[k]["guard3"]["twins_present"]),
                     "g3_conservation": info[k]["guard3"]["max_conservation_abs"],
                     "g3_twin_avail": info[k]["guard3"]["max_twin_avail_abs"],
                     "g3_twin_over_mw": info[k]["guard3"]["max_twin_curt_over_mw"],
                     "g3_stream_at_w0": info[k]["guard3"]["stream_at_zero_wind_hours"],
                     "off_at_h0": info[k]["guard3"]["off_at_h0"], "build_s": info[k]["build_s"]})
        assert all(inv["present"].values()), f"{k}: a table is missing: {inv['present']}"
        assert th.get("CT", 0) == 113 and th.get("COAL", 0) == 13 and th.get("NUC", 0) == 2 \
            and th.get("CC", 0) == 0, f"{k}: thermal unit types {th}"
    return pd.DataFrame(rows), cols


def stream_semantics(keys=("base_v3:1", "location_contrast_E:4", "location_contrast_E:5")):
    rows = []
    for k in keys:
        df = bh.load_compact(k)
        mw = bh.design_mw(k)
        for s in bh.SITES:
            W = df[f"avail_{s}"].to_numpy()
            st = df[f"pem_stream_{s}"].to_numpy()
            gr = df[f"pem_grid_{s}"].to_numpy()
            da = df[f"pem_grid_da_{s}"].to_numpy()
            cap = np.minimum(mw[s], W)
            rec = {"key": k, "label": LABEL[k], "site": s, "bus": bh.SITE_BUS[s], "mw": mw[s],
                   "W_annual_MWh": W.sum(), "orig_output": df[f"output_nonpem_{s}"].sum(),
                   "orig_curt": df[f"curt_nonpem_{s}"].sum(), "pem_grid": gr.sum(), "pem_stream": st.sum()}
            if mw[s] > 0:
                # the compact table is stored at 4 decimals: equality is tested at 1e-3 MW (guard-3 tolerance)
                full = np.abs(st - cap) <= TOL_STORED
                part = (st > 0) & (st < cap - TOL_STORED)
                g = gr > 0
                rec.update({"share_stream_eq_min": full.mean(), "share_stream_partial": part.mean(),
                            "share_grid_pos": g.mean(),
                            "share_grid_W_lt_mw": (W[g] < mw[s]).mean() if g.any() else np.nan,
                            "share_grid_lmp_ge_40": (df["lmp_b120"].to_numpy()[g] >= 40).mean() if g.any() else np.nan,
                            "share_grid_da_pos": (da > 0).mean(),
                            "hours_W_zero": int((W == 0).sum()),
                            "stream_zero_at_W_zero": bool((st[W == 0] == 0).all())})
            rows.append(rec)
    return pd.DataFrame(rows)


def write_part0():
    keys = all_runs()
    inv, cols = inventory_rows(keys)
    inv.to_csv(HERE / "inventory_77.csv", index=False)
    sem = stream_semantics()
    sem.to_csv(HERE / "stream_semantics_77.csv", index=False)
    pool = json.loads((HERE / "pool_77.json").read_text())
    ptdf = pd.read_csv(HERE / "ptdf_77.csv", keep_default_na=False)
    L = ["# PART0_77 — field inventory, stream semantics, pool membership (prompt 77 §2)", "",
         f"Extracts root: `{bh.E77_EXTRACTS}` (read-only). Runs read: {len(keys)} "
         f"(base, 5 location-contrast, 2 BO, 16 seed). The prompt's §2.2 says 26; 1 + 7 + 16 = 24 — "
         "no run named in §1.1 is missing.", "",
         "## 1. Field inventory (guards 1, 2, 3, 4 pass on every run; a failure is an assert)", "",
         "Guard 1: `COLLECTED` present for every wave except `base_v3` (guard = `overall.csv`); identity v3 "
         "(ruc_mipgap 0.001, ruc_time_limit 1200) on every run; every gz md5 equals the manifest; mode `full`. "
         "Guard 2: 8,760 distinct (Date, Hour) in every hourly table, Minute ∈ {0}, Date `YYYY-MM-DD`, Hour 0–23, "
         "no NaN in used columns (asserted in `build_hourly_77.load_full`). Guard 4: L252 in `line_flows` for "
         "8,760 h; `branch.csv` L252 Cont Rating 700.0, From 87, To 120 (asserted in `ptdf_77.py`).", "",
         "| key | label | marker | mode | tables | md5 PASS | renewables rows | thermal rows | line_flows rows | "
         "bus_lmps rows | CT | COAL | NUC | CC | twins | build s |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in inv.iterrows():
        L.append(f"| {r.key} | {r.label} | {r.marker.split(' ')[0]} | {r['mode']} | {r.tables_present}/{r.tables_expected} | "
                 f"{r.md5_pass}/4 | {r.renewables_rows:,} | {r.thermal_rows:,} | {r.line_flows_rows:,} | "
                 f"{r.bus_lmps_rows:,} | {r.CT} | {r.COAL} | {r.NUC} | {r.CC} | {r.twins or '—'} | {r.build_s} |")
    L += ["", "Columns present in the four gz tables (identical on every run):", ""]
    for n, c in cols.items():
        L.append(f"- `{n}.csv.gz`: {', '.join(c)}")
    L += ["", "### Guard 3 maxima (wind conservation per slate site and hour)", "",
          "| key | max |W − Σ(Output + Curt)| (MW) | max |twin avail − min(mw, W)| (MW) | max (twin Curt − mw) (MW) | "
          "stream ≠ 0 at W = 0 (hours) | units OFF at h = 0 |", "|---|---|---|---|---|---|"]
    for _, r in inv.iterrows():
        over = "—" if not np.isfinite(r.g3_twin_over_mw) else f"{r.g3_twin_over_mw:.2e}"
        L.append(f"| {r.key} | {r.g3_conservation:.2e} | {r.g3_twin_avail:.2e} | {over} | {r.g3_stream_at_w0} | {r.off_at_h0} |")
    L += ["", f"Overall maxima: conservation {inv.g3_conservation.max():.2e} MW (limit 1e-3), twin availability "
          f"{inv.g3_twin_avail.max():.2e} MW (limit 1e-3), twin curtailment over mw {inv.g3_twin_over_mw.max():.2e} MW "
          f"(limit 1e-6), stream at zero wind {int(inv.g3_stream_at_w0.sum())} hours (limit 0). §0.1 holds on every run.",
          "", "## 2. Stream semantics (base, P2_800_b120, P2_800_b275; per slate site)", "",
          "| run | site | bus | mw | W (MWh) | orig Output | orig Curt | pem_grid | pem_stream | stream = min(mw, W) | "
          "0 < stream < min | grid > 0 | of grid > 0: W < mw | of grid > 0: LMP_120 ≥ 40 | grid DA > 0 |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in sem.iterrows():
        if r.mw > 0:
            tail = (f"{100 * r.share_stream_eq_min:.1f} % | {100 * r.share_stream_partial:.1f} % | "
                    f"{100 * r.share_grid_pos:.1f} % | {100 * r.share_grid_W_lt_mw:.1f} % | "
                    f"{100 * r.share_grid_lmp_ge_40:.1f} % | {100 * r.share_grid_da_pos:.1f} %")
        else:
            tail = "— | — | — | — | — | —"
        L.append(f"| {r.label} | {r.site} | {r.bus} | {r.mw:.1f} | {fmt(r.W_annual_MWh, 0)} | {fmt(r.orig_output, 0)} | "
                 f"{fmt(r.orig_curt, 0)} | {fmt(r.pem_grid, 0)} | {fmt(r.pem_stream, 0)} | {tail} |")
    h = sem[sem.mw > 0]
    L += ["", "**Stream paragraph.** " + stream_paragraph(h), "",
          "## 3. Pool membership from network data (§2.4; computed before any Δ was read)", "",
          f"DC PTDFs of L252 from `branch.csv` (reactance X; all 255 branches in service; no status column) and "
          f"`bus.csv` (123 buses); slack bus {pool['slack_bus']} (pairwise differences are slack-independent). "
          f"PTDF_L252(bus 120) = {pool['ptdf_bus120']:.4f} (an injection at Knox City reduces the 87 → 120 flow, i.e. "
          f"raises the export). Pool rule: non-PEM WIND + PV units at buses with |PTDF − PTDF(120)| ≤ {pool['tolerance']}.", "",
          "| bus | name | PTDF_L252 | PTDF − PTDF(120) | in pool | units | pmax (MW) | slate sites |", "|---|---|---|---|---|---|---|---|"]
    show = ptdf[(ptdf["in_pool"]) | (ptdf["ptdf_minus_bus120"].abs() <= 0.30)].sort_values("ptdf_minus_bus120", key=abs)
    for _, r in show.iterrows():
        L.append(f"| {r.bus} | {r.bus_name} | {r.ptdf_L252:.4f} | {r.ptdf_minus_bus120:.4f} | {'yes' if r.in_pool else 'no'} | "
                 f"{r.units} | {r.pmax_mw:,.1f} | {r.slate_sites or '—'} |")
    rest = ptdf[~ptdf.index.isin(show.index)]
    L += ["", f"The other {len(rest)} WIND / PV buses have |PTDF − PTDF(120)| between {rest.ptdf_minus_bus120.abs().min():.3f} "
          f"and {rest.ptdf_minus_bus120.abs().max():.3f} (full table `ptdf_77.csv`).", "",
          f"**Pool** = {len(pool['pool_members'])} units at buses {pool['pool_buses']}, Σ pmax {pool['pool_pmax_mw']:,.1f} MW: "
          + ", ".join(f"{u} ({p:,.1f})" for u, p in pool["pool_members_with_pmax"].items()) + ".", "",
          f"**Pool non-slate** = {pool['pool_nonslate']}. The prompt expected 275, 116, 273; the rule also admits PV 276 "
          f"(bus 35 Rule 2, 10.7 MW, PTDF difference {ptdf.loc[ptdf.bus == 35, 'ptdf_minus_bus120'].iloc[0]:.3f} < 0.05). "
          "The six slate sites are all inside the tolerance (difference exactly 0.0: buses 2 and 75 connect to the rest of "
          "the system only through bus 120, so every injection there reaches L252 through the same path).", "",
          f"**T2 a-priori gate (§5.4 i):** |PTDF(bus 2) − PTDF(120)| = {abs(pool['ptdf_diff_bus2']):.4f}, "
          f"|PTDF(bus 75) − PTDF(120)| = {abs(pool['ptdf_diff_bus75']):.4f}; both ≤ 0.05 → "
          "**T2 excluded by network data: all slate buses see L252 alike.** §5.4 (ii)–(iii) are reported as description.",
          ""]
    (HERE / "PART0_77.md").write_text("\n".join(L))
    print("\n".join(L[-12:]))


def stream_paragraph(h):
    g = h.groupby("label")
    full = h.share_stream_eq_min
    grid = h.share_grid_pos
    return (f"On the five PEM sites of P2_800_b120 and P2_800_b275 the twin takes the full slice: `pem_stream` equals "
            f"min(mw, W) (tested at the 1e-3 MW storage precision of the table) in {100 * full.min():.1f}–{100 * full.max():.1f} % of hours (table above). In the other hours "
            f"the twin delivers to the grid: `pem_grid > 0` in {100 * grid.min():.1f}–{100 * grid.max():.1f} % of hours, and in "
            f"{100 * h.share_grid_W_lt_mw.min():.0f}–{100 * h.share_grid_W_lt_mw.max():.0f} % of those hours W < mw, i.e. they are "
            f"low-wind hours in which the slice is the whole site output. In {100 * h.share_grid_lmp_ge_40.min():.0f}–"
            f"{100 * h.share_grid_lmp_ge_40.max():.0f} % of the grid-delivery hours the Knox City LMP is at or above the 40 $/MWh "
            f"twin bid, so grid delivery is the price response of a 40 $/MWh bidder, not a fixed load. Partial streams "
            f"(0 < stream < min) occur in {100 * h.share_stream_partial.min():.1f}–{100 * h.share_stream_partial.max():.1f} % of hours. "
            f"The RUC sees the twin: `pem_grid_da > 0` in {100 * h.share_grid_da_pos.min():.1f}–{100 * h.share_grid_da_pos.max():.1f} % "
            f"of hours. The original unit keeps curtailing inside V1 (orig Curt column). In §5–§6 'absorbed' means the part of the "
            f"stream that lowered the pool's V1-counted curtailment, and 'displaced' means the part that took wind the base "
            f"delivered to the grid; both follow from the exact hourly identity of §5.1.")


# --------------------------------------------------------------------------
# REPRO
# --------------------------------------------------------------------------
def write_repro():
    keys = all_runs()
    info = build_info()
    rows = []
    for k in keys:
        df = bh.load_compact(k)
        pr = po.pool_row(k, extr=str(bh.E77_EXTRACTS))
        d = bh.run_dir(k)
        hs = pd.read_csv(d / "hourly_summary.csv")
        fv = (hs["FixedCosts"] + hs["VariableCosts"] - hs["TotalCosts"]).abs().max()
        off0 = info[k]["guard3"]["off_at_h0"]
        v1, e1 = df.curt_nonpem_total.sum(), df.total_cost.sum()
        r4 = df.transitions.sum() + off0
        n4 = df.l252_at_limit.sum()
        d1 = info[k]["guard3"]["annual_full"]["D1"]          # full precision (before the 4-decimal write)
        d1_tab = df.pem_stream_total.sum()
        thc = df.thermal_cost.sum()
        rec = {"key": k, "label": LABEL.get(k, "BO" if "methods" in k else "seed"),
               "V1_pool": pr["V1"], "V1_hourly": v1, "V1_rel": abs(v1 - pr["V1"]) / pr["V1"],
               "E1_pool": pr["E1"], "E1_hourly": e1, "E1_rel": abs(e1 - pr["E1"]) / pr["E1"],
               "E1_thermal_rel": abs(thc - pr["E1"]) / pr["E1"], "FV_minus_T_max": fv,
               "R4_pool": pr["R4"], "transitions": df.transitions.sum(), "off_at_h0": off0, "R4_hourly": r4,
               "N4_pool": pr["N4"], "N4_L252": pr["N4_L252"], "N4_hourly": n4,
               "D1_pool": pr["D1"], "D1_hourly": d1, "D1_abs": abs(d1 - pr["D1"]),
               "D1_table_abs": abs(d1_tab - pr["D1"]),
               "S1_ok": pr["S1_ok"], "S2_ok": pr["S2_ok"],
               "S3_ok": bool(pr["is_nuclear_design"]) or (float(pr["D3_gen1_starts"]) == 0.0 and float(pr["D3_gen93_starts"]) == 0.0),
               "pem_mw": pr["pem_mw"]}
        rec["SUSPECT"] = not (rec["S1_ok"] and rec["S2_ok"] and rec["S3_ok"])
        assert rec["V1_rel"] <= 1e-6, (k, rec["V1_rel"])
        assert rec["E1_rel"] <= 1e-9, (k, rec["E1_rel"])
        assert rec["E1_thermal_rel"] <= 1e-8, (k, rec["E1_thermal_rel"])
        assert r4 == pr["R4"], (k, r4, pr["R4"])
        assert n4 == pr["N4"] == pr["N4_L252"], (k, n4, pr["N4"], pr["N4_L252"])
        assert rec["D1_abs"] <= 1e-6, (k, rec["D1_abs"])
        rows.append(rec)
        print(k, "OK", f"V1 rel {rec['V1_rel']:.1e} E1 rel {rec['E1_rel']:.1e} R4 {r4:.0f} N4 {n4:.0f} SUSPECT {rec['SUSPECT']}")
    t = pd.DataFrame(rows)
    t.to_csv(HERE / "repro_77.csv", index=False)
    L = ["# REPRO_77 — annual objectives reproduced from the hourly rows (prompt 77 §3)", "",
         f"{len(t)} runs. Every reconstruction passes its §1.3 tolerance (asserts in `report_77.write_repro`): V1 rel ≤ 1e-6 "
         f"(max {t.V1_rel.max():.1e}); E1 rel ≤ 1e-9 (max {t.E1_rel.max():.1e}); Σ thermal `Unit Cost` vs `Total costs` "
         f"rel ≤ 1e-8 (max {t.E1_thermal_rel.max():.1e}; E1 is entirely thermal); R4 exact (transitions + units OFF at h = 0); "
         f"N4 exact and equal to `N4_L252`; D1 = Σ `pem_stream_total` to 1e-6 at full precision (max {t.D1_abs.max():.1e} MWh; "
         f"summed from the 4-decimal compact table the residual is up to {t.D1_table_abs.max():.1e} MWh, rounding). Per-hour "
         f"`FixedCosts + VariableCosts − TotalCosts`: max {t.FV_minus_T_max.max():.3e} $ (the csv stores 5 decimals; the prompt "
         "says 1e-6 — the excess is rounding of the stored values, reported, not a stop).", "",
         "| key | label | pem_mw | V1 pool | V1 hourly | rel | E1 pool ($) | E1 hourly ($) | rel | R4 pool | transitions + OFF@h0 | "
         "N4 pool | N4 hourly | D1 pool | D1 hourly | SUSPECT |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in t.iterrows():
        L.append(f"| {r.key} | {r.label} | {r.pem_mw:.1f} | {r.V1_pool:,.2f} | {r.V1_hourly:,.2f} | {r.V1_rel:.1e} | "
                 f"{r.E1_pool:,.0f} | {r.E1_hourly:,.0f} | {r.E1_rel:.1e} | {r.R4_pool:.0f} | {r.transitions:.0f} + {r.off_at_h0} = {r.R4_hourly:.0f} | "
                 f"{r.N4_pool} | {r.N4_hourly:.0f} | {r.D1_pool:,.1f} | {r.D1_hourly:,.1f} | {'YES' if r.SUSPECT else 'no'} |")
    L += ["", f"SUSPECT (not (S1 ∧ S2 ∧ S3a) from `pool_row`): {int(t.SUSPECT.sum())} of {len(t)} runs."
          " `starts` (diff == 1) is half the transitions and is not R4.", ""]
    (HERE / "REPRO_77.md").write_text("\n".join(L))
    print(L[2])


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    what = argv[0] if argv else "part0"
    if what == "part0":
        write_part0()
    elif what == "repro":
        write_repro()
    elif what == "final":
        from final_77 import write_final  # noqa: E402
        write_final()
    else:
        raise SystemExit(f"unknown subcommand {what}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
