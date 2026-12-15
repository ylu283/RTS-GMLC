#!/usr/bin/env python3
"""Prompt 77 §5.3 — the BO pair for contrast B, chosen from X only (plus the
SUSPECT flags of `pool_objectives.pool_row`) BEFORE any BO hourly table is read.

    cd trial_0826/ercot && E77_EXTRACTS=... /opt/anaconda3/envs/bogp-botorch/bin/python analysis/hourly_mech_77/pairs_77.py

Writes `bo_rows_77.csv` (key, pem_mw, mw_*, suspect, bus-120 share) and
`PAIRS_77.md` (rule text, top-5 eligible pairs, the chosen pair, the v1
reviewer's disclosure).

Rule (verbatim from the prompt): pair (a, b) with T̄ = (T_a + T_b) / 2 ≥ 1,800 MW,
|T_a − T_b| / T̄ ≤ 0.05, bus-120 share difference |Σ_{120 sites} mw^a / T_a −
Σ_{120 sites} mw^b / T_b| ≥ 0.08, both non-SUSPECT, maximising the allocation
distance Σ_s |mw_s^a − mw_s^b| / T̄; tie → lower key order (wave name, then index).
"""
import itertools
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_hourly_77 as bh  # noqa: E402
import pool_objectives as po  # noqa: E402
from analysis.ercot_gp.ercot_gp_loader import suspect_flag  # noqa: E402

BO_WAVES = ["methods_E_qnehvi_s0_r1", "methods_E_qnehvi_s0_r2", "methods_E_qnehviB_s0_r1"]
SITES = bh.SITES
B120 = [s for s in SITES if bh.SITE_BUS[s] == 120]
T_MIN, T_REL, SHARE_MIN = 1800.0, 0.05, 0.08
REVIEWER_PAIR = ("methods_E_qnehvi_s0_r1:3", "methods_E_qnehviB_s0_r1:2")


def bo_rows(extr=None):
    extr = Path(extr) if extr is not None else bh.E77_EXTRACTS
    rows = []
    for wave in BO_WAVES:
        assert (extr / wave / "COLLECTED").is_file(), f"{wave}: no COLLECTED"
        dm = pd.read_csv(bh.guard_path(extr / wave / "design_matrix_used.csv"),
                         float_precision="round_trip",
                         dtype={"oat_site": str, "replicate_of": str, "unit_type": str})
        for _, r in dm.iterrows():
            key = f"{wave}:{int(r['index'])}"
            pr = po.pool_row(key, extr=str(extr))
            rec = {"key": key, "wave": wave, "index": int(r["index"]),
                   "pem_mw": float(r["pem_mw"])}
            for s in SITES:
                rec[f"mw_{s}"] = float(r[f"mw_{s}"])
            rec["share_b120"] = sum(rec[f"mw_{s}"] for s in B120) / rec["pem_mw"]
            rec["suspect"] = bool(suspect_flag(pr))
            rec["S1_ok"], rec["S2_ok"] = bool(pr["S1_ok"]), bool(pr["S2_ok"])
            rec["pem_mw_pool_row"] = float(pr["pem_mw"])
            assert abs(rec["pem_mw_pool_row"] - rec["pem_mw"]) <= 1e-6, key
            rows.append(rec)
    df = pd.DataFrame(rows)
    assert len(df) == 36, f"{len(df)} BO rows (expected 36)"
    return df


def key_order(k):
    w, i = k.split(":")
    return (w, int(i))


def eligible_pairs(df):
    """All eligible pairs with their distance, sorted by the rule."""
    recs = df.set_index("key").to_dict("index")
    out = []
    for a, b in itertools.combinations(sorted(recs, key=key_order), 2):
        ra, rb = recs[a], recs[b]
        if ra["suspect"] or rb["suspect"]:
            continue
        Ta, Tb = ra["pem_mw"], rb["pem_mw"]
        Tbar = 0.5 * (Ta + Tb)
        if Tbar < T_MIN or abs(Ta - Tb) / Tbar > T_REL:
            continue
        dshare = abs(ra["share_b120"] - rb["share_b120"])
        if dshare < SHARE_MIN:
            continue
        dist = sum(abs(ra[f"mw_{s}"] - rb[f"mw_{s}"]) for s in SITES) / Tbar
        out.append({"a": a, "b": b, "T_a": Ta, "T_b": Tb, "T_bar": Tbar,
                    "rel_T_diff": abs(Ta - Tb) / Tbar, "share_b120_a": ra["share_b120"],
                    "share_b120_b": rb["share_b120"], "share_diff": dshare, "distance": dist})
    pairs = pd.DataFrame(out)
    if len(pairs):
        pairs["_ka"] = pairs["a"].map(key_order)
        pairs["_kb"] = pairs["b"].map(key_order)
        pairs = pairs.sort_values(["distance", "_ka", "_kb"], ascending=[False, True, True])
        pairs = pairs.drop(columns=["_ka", "_kb"]).reset_index(drop=True)
    return pairs


def choose(df):
    """Top pair under the rule; a = the member with the larger bus-120 share
    (as in contrasts P and U, where a is the bus-120 design)."""
    pairs = eligible_pairs(df)
    assert len(pairs) > 0, "no eligible BO pair under the §5.3 rule"
    best = pairs.iloc[0].copy()
    if best["share_b120_b"] > best["share_b120_a"]:
        for x, y in (("a", "b"), ("T_a", "T_b"), ("share_b120_a", "share_b120_b")):
            best[x], best[y] = best[y], best[x]
    return best, pairs


def main(argv=None):
    df = bo_rows()
    df.to_csv(HERE / "bo_rows_77.csv", index=False)
    best, pairs = choose(df)
    lines = ["# PAIRS_77 — the BO pair for contrast B (prompt 77 §5.3; X only, before any BO hourly read)",
             "",
             f"Rows: 36 (`design_matrix_used.csv` of {', '.join(BO_WAVES)}); SUSPECT from "
             "`pool_objectives.pool_row` through `ercot_gp_loader.suspect_flag` (S1 ∧ S2 ∧ S3a). "
             f"SUSPECT rows: {int(df['suspect'].sum())}. No hourly table of any BO run was read by this script.",
             "",
             "## Rule (verbatim)",
             "",
             "Pair (a, b) with T̄ = (T_a + T_b)/2 ≥ 1,800 MW, |T_a − T_b| / T̄ ≤ 0.05, bus-120 share difference "
             "|Σ_{120 sites} mw^a / T_a − Σ_{120 sites} mw^b / T_b| ≥ 0.08, both non-SUSPECT, maximising the "
             "allocation distance Σ_s |mw_s^a − mw_s^b| / T̄; tie → lower key order (wave name, then index).",
             "",
             f"Eligible pairs: {len(pairs)}.",
             "",
             "## Top 5 eligible pairs",
             "",
             "| rank | a | b | T_a | T_b | T̄ | rel ΔT | share_120 a | share_120 b | Δshare | distance |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in pairs.head(5).iterrows():
        lines.append(f"| {i + 1} | {r['a']} | {r['b']} | {r['T_a']:.1f} | {r['T_b']:.1f} | {r['T_bar']:.1f} | "
                     f"{r['rel_T_diff']:.4f} | {r['share_b120_a']:.3f} | {r['share_b120_b']:.3f} | "
                     f"{r['share_diff']:.3f} | {r['distance']:.4f} |")
    lines += ["", "## Chosen pair", "",
              f"**a = `{best['a']}`** (T {best['T_a']:.1f} MW, bus-120 share {best['share_b120_a']:.3f}); "
              f"**b = `{best['b']}`** (T {best['T_b']:.1f} MW, bus-120 share {best['share_b120_b']:.3f}); "
              f"distance {best['distance']:.4f}; share difference {best['share_diff']:.3f}.",
              "",
              "Per-site MW:", "",
              "| key | " + " | ".join(f"mw_{s}" for s in SITES) + " | pem_mw | suspect |",
              "|---|" + "---|" * (len(SITES) + 2)]
    for k in (best["a"], best["b"]):
        r = df[df["key"] == k].iloc[0]
        lines.append(f"| {k} | " + " | ".join(f"{r[f'mw_{s}']:.1f}" for s in SITES)
                     + f" | {r['pem_mw']:.1f} | {r['suspect']} |")
    same = {best["a"], best["b"]} == set(REVIEWER_PAIR)
    lines += ["", "## Disclosure", "",
              "A v1 reviewer ran this rule on X only and obtained `methods_E_qnehvi_s0_r1:3` (1,905 MW) vs "
              "`methods_E_qnehviB_s0_r1:2` (1,932 MW), distance 0.469, share difference 0.107; the executor's "
              f"run is the one that counts. Executor's result {'equals' if same else 'DIFFERS FROM'} the reviewer's pair "
              "(compared as an unordered pair). Orientation fixed here: a = the member with the larger bus-120 share, "
              "as in P and U where a is the bus-120 design.",
              "",
              "## Read for B (fixed here)", "",
              "Headline V1 and E1, each raw and H_C-scaled (e = relief / H_C, H_C per "
              "`waves/location_contrast_E/README.md`). The ≤ 5 % total-MW difference alone is worth ≈ 0.2 B_V1 per MW "
              "(prompt 61 P rows), so only the H_C-scaled residual is read for B."]
    (HERE / "PAIRS_77.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
