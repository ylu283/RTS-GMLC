#!/usr/bin/env python3
"""Prompt 75 §5 — Part 3: scratch re-proposal of round 2 (and the round-1 counterfactual) under the candidate fits.
UNCONDITIONAL; nothing here touches the live lane, the live r2 wave, committed_configs_trackB.json or arms_E.json
(hashed before and after every scratch run; R-H).

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python; cd trial_0826/ercot
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/repropose_scratch_75.py            # V0–V6 + the r1 counterfactual
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/repropose_scratch_75.py --only V0  # one variant

Scratch lane (engineering pass corrections 3–5, 8): a deep copy of arms_E.json with arms.qnehvi_B.{dir, lane_dir_pattern,
committed_configs} redirected under remodel_75/scratch/<variant>/, the live lane files copied in (round-2 record removed),
`lane.waves_root` set so the wave lands in scratch/<variant>/waves/<wave>; V5/V6 (M = 2) re-initialise the ledger with
`acquire_E.cmd_init` (R, Sigma, tau_res restricted to (E1, N4)). `acquire_E.py run` is never called.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import shutil
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness_75 as H  # noqa: E402
import common_E as ce  # noqa: E402
import acquire_E as AE  # noqa: E402
import qnehvi_E  # noqa: E402

import torch  # noqa: E402

ROOT = ce.ercot_root()
assert os.path.abspath(ROOT) == H.ERCOT, (ROOT, H.ERCOT)
ARM, SEED = "qnehvi_B", 0
SCRATCH = os.path.join(HERE, "scratch")
SCRATCH_REL = os.path.relpath(SCRATCH, ROOT)
LIVE_LANE = os.path.join(ROOT, "analysis", "methods_E", ARM, f"s{SEED}")
LIVE_R2 = os.path.join(ROOT, "waves", "methods_E_qnehviB_s0_r2")
LIVE_JSON = os.path.join(ROOT, "analysis", "rts_rule_E", "committed_configs_trackB.json")
LIVE_ARMS = os.path.join(ROOT, "analysis", "methods_E", "arms_E.json")
PROTECTED = [LIVE_LANE, LIVE_R2, LIVE_JSON, LIVE_ARMS]
OUT_JSON = os.path.join(HERE, "repropose_75.json")
OUT_CSV = os.path.join(HERE, "repropose_75.csv")
OUT_R1 = os.path.join(HERE, "r1_counterfactual_75.csv")
SELECT_JSON = os.path.join(HERE, "selection_75.json")
FACE_TOL = 1e-9
U_TOL_LIVE = 1e-4                                   # correction 6: the live r2 was proposed on CRC (float32 house fit for R4)


# --------------------------------------------------------------------------- #
# hashes of the protected live state
# --------------------------------------------------------------------------- #
def tree_hash(path):
    h = hashlib.sha256()
    if os.path.isfile(path):
        h.update(open(path, "rb").read())
        return h.hexdigest()
    for dp, dn, fn in sorted(os.walk(path)):
        for f in sorted(fn):
            p = os.path.join(dp, f)
            h.update(os.path.relpath(p, path).encode()); h.update(open(p, "rb").read())
    return h.hexdigest()


def protected_hashes():
    return {os.path.relpath(p, ROOT): tree_hash(p) for p in PROTECTED}


# --------------------------------------------------------------------------- #
# scratch configs and lanes
# --------------------------------------------------------------------------- #
def variant_json(overrides):
    """The committed json with the per-objective candidate written in (dormant v3 strings; never the live file)."""
    J = json.load(open(LIVE_JSON))
    for o, cand in overrides.items():
        e = J["objectives"][o]
        if cand is None or cand == "committed":
            continue
        if cand == "house":
            e["fit_definition"] = "house (prompt 75 §5 scratch)"
        elif cand == "S0":
            e["fit_definition"] = "v2 (prompt 75 §5 scratch: S0 = fit v2)"
        elif cand == "S5":
            e["fit_definition"] = "v3-S0 (prompt 75 §5 scratch: S5 = fit v2 under log1p)"
            e["structure"] = "S0"
            e["cfg"] = ["m52", "log1p", "inferred", "none"]
            e["arm"] = "m52+log1p"
        else:
            e["fit_definition"] = f"v3-{cand} (prompt 75 §5 scratch; never live)"
            e["structure"] = cand
            if cand == "P1":
                e["p1"] = json.load(open(os.path.join(HERE, "profile_75.json")))["P1"][o]
        e["prompt75_scratch_candidate"] = cand
    J["label"] = "PROMPT 75 SCRATCH — never the live committed configs"
    return J


def scratch_cfg(variant, objectives=None):
    cfg = copy.deepcopy(ce.load_config(ROOT))
    a = cfg["arms"][ARM]
    rel = f"{SCRATCH_REL}/{variant}"
    a["dir"] = rel
    a["lane_dir_pattern"] = rel + "/lane_s{seed}"
    a["committed_configs"] = rel + "/committed_configs_trackB.json"
    if objectives is not None:
        a["objectives"] = list(objectives)
    return cfg


def make_lane(variant, overrides, objectives=None, fresh_ledger=False):
    sdir = os.path.join(SCRATCH, variant)
    if os.path.isdir(sdir):
        shutil.rmtree(sdir)
    os.makedirs(os.path.join(sdir, "waves"))
    with open(os.path.join(sdir, "committed_configs_trackB.json"), "w") as f:
        json.dump(variant_json(overrides), f, indent=1)
    ldir = os.path.join(sdir, f"lane_s{SEED}")
    os.makedirs(ldir)
    if not fresh_ledger:
        for fn in ("ledger.json", "tau_init.json"):
            shutil.copy(os.path.join(LIVE_LANE, fn), os.path.join(ldir, fn))
        rec = json.load(open(os.path.join(LIVE_LANE, "round_records.json")))
        rec.pop("2", None)                                            # the scratch proposal writes its own record 2
        with open(os.path.join(ldir, "round_records.json"), "w") as f:
            json.dump(rec, f, indent=2)
        txt = open(os.path.join(LIVE_LANE, "ROUND_LOG.md")).read()
        txt = re.sub(r"<!-- BEGIN r2 -->.*?<!-- END r2 -->\n", "", txt, flags=re.DOTALL)
        with open(os.path.join(ldir, "ROUND_LOG.md"), "w") as f:
            f.write(txt)
    cfg = scratch_cfg(variant, objectives)
    lane = AE.Lane(ROOT, cfg, ARM, SEED)
    lane.waves_root = sdir
    assert os.path.abspath(lane.dir) == os.path.abspath(ldir) and lane.committed_configs_rel.startswith(SCRATCH_REL)
    if fresh_ledger:
        AE.cmd_init(lane, bo_gp_sha=json.load(open(os.path.join(LIVE_LANE, "ledger.json")))["bo_gp_sha"])
    return lane, sdir


# --------------------------------------------------------------------------- #
# one scratch proposal + its §5.4 metrics
# --------------------------------------------------------------------------- #
def face_count(U):
    U = np.asarray(U, float)
    return int(np.sum((U[:, 1] <= FACE_TOL) & (U[:, 5] >= 1 - FACE_TOL)))


def nearest(A, B):
    """Per row of A: (index, Euclidean u distance) of the nearest row of B."""
    D = np.linalg.norm(A[:, None, :] - B[None, :, :], axis=-1)
    return D.argmin(1), D.min(1)


def live_r2():
    dm = pd.read_csv(os.path.join(LIVE_R2, "design_matrix.csv")).sort_values("index")
    pr = pd.read_csv(os.path.join(LIVE_R2, "predictions.csv")).sort_values("index")
    cols = [c for c in dm.columns if c.startswith("u_")]
    return dm[cols].to_numpy(float), pr, cols


def propose(variant, overrides, objectives=None, k=2, fresh_ledger=False, log=print):
    t0 = time.time()
    h0 = protected_hashes()
    lane, sdir = make_lane(variant, overrides, objectives, fresh_ledger=fresh_ledger)
    objs = list(lane.objectives)
    seed = ce.acq_seed(lane.cfg, SEED, k)
    log(f"[{variant}] objectives {objs}; fits {[f['def'] + ('-' + f['structure'] if f['def'] == 'v3' else '') for f in lane.gp_fitters]}; seed {seed}; k {k}")
    wdir = AE.propose_round(lane, k)
    rec = AE.load_records(lane.dir)[str(k)]
    ub = np.asarray(rec["designs_u"], float)
    pm = pd.read_csv(os.path.join(wdir, "predictions.csv")).sort_values("index")
    pred_mean = np.column_stack([pm[f"{o}_pred_mean"].to_numpy(float) for o in objs])
    pred_sd = np.column_stack([pm[f"{o}_pred_sd"].to_numpy(float) for o in objs])
    # ---- refit the variant's models (the same seed, the same call order as qnehvi_E.propose) for the live-r2 predictions ----
    acc = lane.accumulated(k - 1)
    U = acc["U"].to_numpy(float)[acc["train"]]
    Y = acc["Y"].to_numpy(float)[acc["train"]]
    torch.manual_seed(seed)
    fit = qnehvi_E.fit_models(U, Y, lane.gp_cfgs, lane.gp_floors, fitters=lane.gp_fitters)
    chk_m, chk_s = qnehvi_E.predict_batch(fit, ub)
    rep_tol = float(np.max(np.abs(chk_m - pred_mean) / np.maximum(1.0, np.abs(pred_mean))))
    assert rep_tol <= 1e-6, f"{variant}: the refit does not reproduce the proposal's predictions (max rel {rep_tol:.2e})"
    Ul, prl, ucols = live_r2()
    lm, ls = qnehvi_E.predict_batch(fit, Ul)
    comm_mean = np.column_stack([prl[f"{o}_pred_mean"].to_numpy(float) for o in objs])
    comm_sd = np.column_stack([prl[f"{o}_pred_sd"].to_numpy(float) for o in objs])
    z_live = (comm_mean - lm) / ls
    # ---- HV of (current HV-eligible front ∪ predicted means) minus the current HV; R from the lane ledger ----
    led = AE.load_ledger(lane.dir)
    R = np.asarray(led["ref_point"], float)
    assert len(R) == len(objs)
    Yhv = acc["Y"].to_numpy(float)[acc["hv"]]
    hv_now = ce.hv_exact(Yhv, R)
    hv_new = ce.hv_exact(np.vstack([Yhv, pred_mean]), R)
    # ---- nearest designs ----
    j_live, d_live = nearest(ub, Ul)
    U_eval = acc["U"].to_numpy(float)
    keys_eval = [str(x) for x in acc["U"].index]
    j_ev, d_ev = nearest(ub, U_eval)
    h1 = protected_hashes()
    assert h0 == h1, f"{variant}: a protected live path changed: {[k_ for k_ in h0 if h0[k_] != h1[k_]]}"
    out = {"variant": variant, "overrides": overrides, "objectives": objs, "round": k, "acq_seed": seed, "wave_dir": os.path.relpath(wdir, ROOT),
           "fits": [dict(f) for f in lane.gp_fitters], "fit_info": rec.get("fit_info"), "loo_rms_z": rec.get("loo_rms_z"), "noise_raw": rec.get("noise_raw"),
           "n_train": int(len(U)), "designs_u": ub.tolist(), "designs_mw": lane.ds.u_to_mw(ub).tolist(),
           "pred_mean": pred_mean.tolist(), "pred_sd": pred_sd.tolist(), "face_count": face_count(ub),
           "nearest_live_r2_slot": (j_live + 1).tolist(), "nearest_live_r2_dist_u": d_live.tolist(), "nearest_live_r2_dist_median": float(np.median(d_live)),
           "n_slots_live_dist_gt_0p25": int(np.sum(d_live > 0.25)), "max_abs_du_to_live_same_slot": float(np.abs(ub - Ul).max()) if k == 2 else None,
           "nearest_evaluated_key": [keys_eval[j] for j in j_ev], "nearest_evaluated_dist_u": d_ev.tolist(),
           "ref_point": R.tolist(), "hv_now": hv_now, "hv_with_pred_means": hv_new, "hv_gain_pred": hv_new - hv_now,
           "live_r2_pred_mean_variant": lm.tolist(), "live_r2_pred_sd_variant": ls.tolist(), "live_r2_pred_mean_committed": comm_mean.tolist(),
           "live_r2_pred_sd_committed": comm_sd.tolist(), "live_r2_z": z_live.tolist(),
           "live_r2_n_within_1sd": int(np.sum(np.all(np.abs(z_live) <= 1.0, axis=1))), "live_r2_max_abs_z": float(np.abs(z_live).max()),
           "reopt_slots": rec.get("reopt_slots"), "replicate_slots": rec.get("replicate_slots"), "settings": rec.get("settings"),
           "qnehvi_seconds": rec.get("qnehvi_seconds"), "refit_reproduces_predictions_max_rel": rep_tol,
           "protected_hashes_before": h0, "protected_hashes_after": h1, "protected_unchanged": True, "wall_s": time.time() - t0}
    H.progress(f"part 3 {variant}: fits {[f['def'] + ('-' + f['structure'] if f['def'] == 'v3' else '') for f in lane.gp_fitters]}; face {out['face_count']}/12; "
               f"nearest-live-r2 median {out['nearest_live_r2_dist_median']:.3f} u (> 0.25 u: {out['n_slots_live_dist_gt_0p25']}); "
               f"HV gain (pred) {out['hv_gain_pred']:.4g}; live r2 within 1 sd {out['live_r2_n_within_1sd']}/12; protected unchanged; {out['wall_s']:.0f} s")
    return out


def variants():
    sel = json.load(open(SELECT_JSON))["selection"]
    bn, br = sel["N4"]["best_by_paired_nlpd"], sel["R4"]["best_by_paired_nlpd"]
    V = {"V0": {"overrides": {}, "objectives": None, "fresh": False, "label": "committed (reproduces the live r2)"},
         "V1": {"overrides": {"N4": bn}, "objectives": None, "fresh": False, "label": f"best-N4 ({bn} by paired NLPD), R4 and E1 committed"},
         "V2": {"overrides": {"R4": br}, "objectives": None, "fresh": False, "label": f"best-R4 ({br} by paired NLPD), N4 and E1 committed"},
         "V3": {"overrides": {"N4": bn, "R4": br}, "objectives": None, "fresh": False, "label": f"best-both (N4 {bn}, R4 {br})"}}
    s4 = {o: sel[o]["selected"] for o in ("N4", "R4") if sel[o]["selected"]}
    dup = [k for k, v in V.items() if v["overrides"] == s4]
    V["V4"] = {"overrides": s4, "objectives": None, "fresh": False, "label": f"selected only ({s4 or 'none selectable'})", "skip": dup[0] if dup else None}
    V["V5"] = {"overrides": {}, "objectives": ["E1", "N4"], "fresh": True, "label": "collapse (E1, N4), N4 committed; ledger re-initialised (R, Sigma, tau_res for M = 2)"}
    V["V6"] = {"overrides": {"N4": bn}, "objectives": ["E1", "N4"], "fresh": True, "label": f"collapse (E1, N4) + best-N4 ({bn}); ledger re-initialised"}
    return V


def r1_counterfactual(variant, overrides, log=print):
    """§5.5: fit on the 48 starts only, propose round 1 in scratch with the live r1 seed; distance to the actual r1 designs."""
    out = propose(f"{variant}_r1", overrides, objectives=None, k=1, fresh_ledger=True, log=log)
    lane_cfg = ce.load_config(ROOT)
    assert out["acq_seed"] == ce.acq_seed(lane_cfg, SEED, 1)
    U, Y, keys, sites, lane = H.accumulated()
    Ur1 = U[H.N0:]
    ub = np.asarray(out["designs_u"], float)
    j, d = nearest(ub, Ur1)
    out.update({"nearest_actual_r1_run_index": (j + 1).tolist(), "nearest_actual_r1_dist_u": d.tolist(),
                "nearest_actual_r1_dist_median": float(np.median(d)), "n_slots_r1_dist_gt_0p25": int(np.sum(d > 0.25))})
    return out


def main(only=None, log=print):
    t0 = time.time()
    V = variants()
    res, rows = {}, []
    for name, v in V.items():
        if only and name != only:
            continue
        if v.get("skip"):
            res[name] = {"variant": name, "label": v["label"], "skipped": f"equal to {v['skip']}", "overrides": v["overrides"]}
            H.progress(f"part 3 {name}: skipped (equal to {v['skip']})")
            continue
        out = propose(name, v["overrides"], objectives=v["objectives"], k=2, fresh_ledger=v["fresh"], log=log)
        out["label"] = v["label"]
        if name == "V0":
            Ul, _, _ = live_r2()
            out["live_r2_max_abs_du"] = float(np.abs(np.asarray(out["designs_u"]) - Ul).max())
            out["live_r2_reproduced_1e-4"] = bool(out["live_r2_max_abs_du"] <= U_TOL_LIVE)
            H.progress(f"part 3 V0 vs live r2: max |du| {out['live_r2_max_abs_du']:.2e} (tolerance {U_TOL_LIVE}; the live r2 was proposed on CRC)")
        res[name] = out
        for i in range(len(out["designs_u"])):
            rows.append({"variant": name, "slot": i + 1, **{f"u_{s}": out["designs_u"][i][j] for j, s in enumerate(["110", "140", "146", "163", "270", "274"])},
                         **{f"mw_{s}": out["designs_mw"][i][j] for j, s in enumerate(["110", "140", "146", "163", "270", "274"])},
                         **{f"{o}_pred_mean": out["pred_mean"][i][j] for j, o in enumerate(out["objectives"])},
                         **{f"{o}_pred_sd": out["pred_sd"][i][j] for j, o in enumerate(out["objectives"])},
                         "nearest_live_r2_slot": out["nearest_live_r2_slot"][i], "nearest_live_r2_dist_u": out["nearest_live_r2_dist_u"][i],
                         "nearest_evaluated_key": out["nearest_evaluated_key"][i], "nearest_evaluated_dist_u": out["nearest_evaluated_dist_u"][i],
                         "on_face_u140_0_u274_1": bool(out["designs_u"][i][1] <= FACE_TOL and out["designs_u"][i][5] >= 1 - FACE_TOL)})
    r1 = {}
    if only is None or only in ("V0", "V3", "r1"):
        for name in ("V0", "V3"):
            if only and only not in (name, "r1"):
                continue
            r1[name] = r1_counterfactual(name, V[name]["overrides"], log)
    if only is None:
        pd.DataFrame(rows).to_csv(H.out(OUT_CSV), index=False, float_format="%.12g")
        r1rows = [{"variant": k, "slot": i + 1, "nearest_actual_r1_run_index": v["nearest_actual_r1_run_index"][i],
                   "dist_u": v["nearest_actual_r1_dist_u"][i], "on_face": bool(v["designs_u"][i][1] <= FACE_TOL and v["designs_u"][i][5] >= 1 - FACE_TOL),
                   **{f"u_{s}": v["designs_u"][i][j] for j, s in enumerate(["110", "140", "146", "163", "270", "274"])}}
                  for k, v in r1.items() for i in range(len(v["designs_u"]))]
        pd.DataFrame(r1rows).to_csv(H.out(OUT_R1), index=False, float_format="%.12g")
        with open(H.out(OUT_JSON), "w") as f:
            json.dump({"variants": res, "r1_counterfactual": r1, "generated_utc": H.utc(), "wall_s": time.time() - t0,
                       "live_r2_wave": os.path.relpath(LIVE_R2, ROOT), "protected": [os.path.relpath(p, ROOT) for p in PROTECTED]}, f, indent=1, default=float)
        H.progress(f"part 3 done: {len(res)} variants + r1 counterfactual for {list(r1)}; {time.time() - t0:.0f} s")
    return res, r1


if __name__ == "__main__":
    a = sys.argv[1:]
    main(only=a[1] if a[:1] == ["--only"] else None)
