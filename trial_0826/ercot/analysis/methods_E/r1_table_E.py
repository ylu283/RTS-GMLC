#!/usr/bin/env python3
"""Prompt 72 §2 — print the round-k proposal table of a lane for review (nothing written):

    /opt/anaconda3/envs/bogp-botorch/bin/python analysis/methods_E/r1_table_E.py --arm qnehvi --seed 0 --round 1

Per design: u and MW per site, the pre-round GP mean / sd per objective (predictions.csv), vertex flag (every
u in {0, 1}), min distance to the other designs of the batch and to the evaluated starts (u, Euclidean), the
convex-hull flag (inside the hull of the start set, scipy Delaunay), replicate_of / reopt; batch summary:
exact-vertex count, min pairwise distance, min distance to the starts, hull count, reopt / replicate slots,
cross-arm duplicates, and the PREDICTED HV gain = HV(Y_start ∪ posterior means at R) − HV(Y_start).
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import common_E as ce  # noqa: E402
import acquire_E as ae  # noqa: E402


def hull_mask(U0: np.ndarray, U: np.ndarray) -> np.ndarray:
    from scipy.spatial import Delaunay
    try:
        return Delaunay(U0).find_simplex(U) >= 0
    except Exception as exc:  # noqa: BLE001
        print(f"hull: Delaunay failed ({exc}); reporting False")
        return np.zeros(len(U), bool)


def table(lane: ae.Lane, k: int) -> dict:
    rec = ae.load_records(lane.dir)[str(k)]
    led = ae.load_ledger(lane.dir)
    wdir = os.path.join(lane.root, "waves", lane.wave(k))
    preds = pd.read_csv(os.path.join(wdir, "predictions.csv")).sort_values("index")
    dm = pd.read_csv(os.path.join(wdir, "design_matrix.csv"), dtype={"replicate_of": str}).sort_values("index")
    U = np.asarray(rec["designs_u"], float)
    X = np.asarray(rec["designs_mw"], float)
    q, d = U.shape
    acc = lane.accumulated(k - 1)
    U0 = acc["U"].to_numpy(float)
    Y0 = acc["Y"].to_numpy(float)[acc["hv"]]
    R = np.asarray(led["ref_point"], float)
    pm = np.column_stack([preds[f"{o}_pred_mean"].to_numpy(float) for o in lane.objectives])
    ps = np.column_stack([preds[f"{o}_pred_sd"].to_numpy(float) for o in lane.objectives])
    for j, o in enumerate(lane.objectives):                      # back to raw units for log1p objectives
        if str(preds[f"{o}_transform"].iloc[0]) == "log1p":
            pm[:, j] = np.expm1(pm[:, j])
    vertex = np.all((U <= 1e-12) | (U >= 1 - 1e-12), axis=1)
    D = np.linalg.norm(U[:, None, :] - U[None, :, :], axis=-1)
    np.fill_diagonal(D, np.inf)
    d_batch = D.min(1)
    d_start = np.linalg.norm(U[:, None, :] - U0[None, :, :], axis=-1).min(1)
    inhull = hull_mask(U0, U)
    hv0 = ce.hv_exact(Y0, R)
    hv_pred = ce.hv_exact(np.vstack([Y0, pm]), R)
    rep = [("" if pd.isna(v) else str(v)) for v in dm["replicate_of"]]
    reopt = sorted(int(i) for i in (rec.get("reopt_slots") or {}))
    rows = []
    for i in range(q):
        rows.append({"row": i + 1, "u": [round(float(v), 4) for v in U[i]], "MW": [round(float(v), 1) for v in X[i]],
                     "sum_MW": round(float(X[i].sum()), 1),
                     **{f"{o}_mean": float(pm[i, j]) for j, o in enumerate(lane.objectives)},
                     **{f"{o}_sd": float(ps[i, j]) for j, o in enumerate(lane.objectives)},
                     "vertex": bool(vertex[i]), "d_batch": float(d_batch[i]), "d_start": float(d_start[i]),
                     "in_hull": bool(inhull[i]), "replicate_of": rep[i], "reopt": (i + 1) in reopt})
    summary = {"arm": lane.arm, "seed": lane.seed, "round": k, "wave": lane.wave(k), "q": q,
               "objectives": lane.objectives, "R": R.tolist(), "n_start": int(len(U0)), "n_hv_start": int(len(Y0)),
               "exact_vertex_count": int(vertex.sum()), "min_pairwise_distance_u": float(D.min()),
               "min_distance_to_starts_u": float(d_start.min()), "max_distance_to_starts_u": float(d_start.max()),
               "in_hull_count": int(inhull.sum()),
               "reopt_slots": reopt, "replicate_slots": [r["slot"] for r in rec.get("replicate_slots", [])],
               "replicate_review": rec.get("replicate_review"), "cross_arm_duplicates": rec.get("cross_arm_duplicates", {}).get("total"),
               "hv0": hv0, "hv_predicted": hv_pred, "predicted_hv_gain": hv_pred - hv0,
               "predicted_hv_gain_over_tau_res": ((hv_pred - hv0) / led["tau_res"]["tau_res"]) if led.get("tau_res") else None,
               "acq_values": rec.get("settings", {}).get("acq_values"), "qnehvi_seconds": rec.get("qnehvi_seconds"),
               "loo_rms_z": rec.get("loo_rms_z"), "noise_raw": rec.get("noise_raw"), "fit_info": rec.get("fit_info"),
               "tau": led["tau"], "tau_res": (led.get("tau_res") or {}).get("tau_res")}
    return {"rows": rows, "summary": summary}


def print_table(t: dict, sites: list[str]) -> str:
    s = t["summary"]
    objs = s["objectives"]
    lines = [f"## {s['arm']} s{s['seed']} r{s['round']} — {s['wave']} (q = {s['q']}; objectives {objs}; R = {[f'{v:.6g}' for v in s['R']]})", ""]
    hdr = "| row | " + " | ".join(f"u {x}" for x in sites) + " | " + " | ".join(f"MW {x}" for x in sites) + " | sum MW | " \
          + " | ".join(f"{o} mean | {o} sd" for o in objs) + " | vertex | d batch | d starts | hull | replicate_of | reopt |"
    lines += [hdr, "|" + "---|" * (hdr.count("|") - 1)]
    for r in t["rows"]:
        lines.append(f"| {r['row']} | " + " | ".join(f"{v:.4f}" for v in r["u"]) + " | " + " | ".join(f"{v:.1f}" for v in r["MW"])
                     + f" | {r['sum_MW']:.1f} | " + " | ".join(f"{r[f'{o}_mean']:.6g} | {r[f'{o}_sd']:.4g}" for o in objs)
                     + f" | {'Y' if r['vertex'] else ''} | {r['d_batch']:.4f} | {r['d_start']:.4f} | {'IN' if r['in_hull'] else 'out'} | {r['replicate_of']} | {'Y' if r['reopt'] else ''} |")
    lines += ["", f"- exact vertices: {s['exact_vertex_count']} of {s['q']}; min pairwise distance {s['min_pairwise_distance_u']:.4f} u; "
                  f"min / max distance to the {s['n_start']} starts {s['min_distance_to_starts_u']:.4f} / {s['max_distance_to_starts_u']:.4f} u; "
                  f"inside the start hull: {s['in_hull_count']} of {s['q']}",
              f"- reopt slots {s['reopt_slots']}; replicate slots {s['replicate_slots']} (REVIEW {s['replicate_review']}); "
                  f"cross-arm duplicates {s['cross_arm_duplicates']}",
              f"- HV at R: start {s['hv0']:.6g} -> predicted (posterior means added) {s['hv_predicted']:.6g}; predicted gain "
                  f"{s['predicted_hv_gain']:.6g}" + (f" = {s['predicted_hv_gain_over_tau_res']:.3g} tau_res" if s['predicted_hv_gain_over_tau_res'] is not None else ""),
              f"- tau_joint {s['tau']['tau_joint']:.6g}, tau_marginal {s['tau']['tau_marginal']:.6g} (cap-only {s['tau']['budget_cap_only']}); "
                  f"tau_res {s['tau_res']}; loo_rms_z {s['loo_rms_z']}; noise_raw {s['noise_raw']}; qNEHVI {s['qnehvi_seconds']} s", ""]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--arm", default="qnehvi")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--json", default=None, help="also write the table as JSON here")
    args = ap.parse_args(argv)
    root = ce.ercot_root()
    cfg = ce.load_config(root)
    lane = ae.Lane(root, cfg, args.arm, args.seed)
    t = table(lane, args.round)
    print(print_table(t, lane.ds.sites))
    if args.json:
        with open(args.json, "w") as f:
            json.dump(t, f, indent=1, default=float)
    return 0


if __name__ == "__main__":
    sys.exit(main())
