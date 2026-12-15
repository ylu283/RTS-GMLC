#!/usr/bin/env python3
"""Prompt 76 — commit N4 fit v3-S2 in committed_configs_trackB.json (r3 onward) and verify it. Zero simulation.

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python; cd trial_0826/ercot
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/verify_76.py --record-pre   # BEFORE the edit: freeze E1 / R4 / N4(v2) predictions
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/verify_76.py --apply        # the json edit (prompt 76 §1; refuses a second apply)
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/verify_76.py                # §2 items 1-5 -> verify_76.json

Live state: the ONLY file `--apply` writes is analysis/rts_rule_E/committed_configs_trackB.json. The verify mode writes only
under remodel_75/scratch/V76/ and remodel_75/verify_76.json; the live lane dir, the live r2 wave, arms_E.json and the
(edited) json are hashed before and after and asserted unchanged. random_E is never read; n0_E Y comes through the lane.
"""
from __future__ import annotations

import copy
import hashlib
import inspect
import json
import os
import re
import shutil
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ERCOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
for p in (ERCOT, os.path.join(ERCOT, "analysis", "methods_E"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)
import common_E as ce  # noqa: E402
import acquire_E as AE  # noqa: E402
import qnehvi_E  # noqa: E402
import fit_v3 as F  # noqa: E402

import torch  # noqa: E402

torch.set_num_threads(int(os.environ.get("EMU_THREADS", "4")))

ROOT = ce.ercot_root()
assert os.path.abspath(ROOT) == ERCOT, (ROOT, ERCOT)
ARM, SEED = "qnehvi_B", 0
LIVE_JSON = os.path.join(ROOT, "analysis", "rts_rule_E", "committed_configs_trackB.json")
LIVE_JSON_REL = os.path.relpath(LIVE_JSON, ROOT)
LIVE_LANE = os.path.join(ROOT, "analysis", "methods_E", ARM, f"s{SEED}")
LIVE_R2 = os.path.join(ROOT, "waves", "methods_E_qnehviB_s0_r2")
LIVE_ARMS = os.path.join(ROOT, "analysis", "methods_E", "arms_E.json")
PROTECTED = [LIVE_LANE, LIVE_R2, LIVE_ARMS, LIVE_JSON]
FROZEN = os.path.join(ERCOT, "tests", "prompt76_frozen_predict_raw.npz")
FIT_S2 = os.path.join(HERE, "fit_N4_S2.json")
SCRATCH = os.path.join(HERE, "scratch", "V76")
V1_WAVE = os.path.join(HERE, "scratch", "V1", "waves", "methods_E_qnehviB_s0_r2")
V1_JSON = os.path.join(HERE, "repropose_75.json")
OUT_JSON = os.path.join(HERE, "verify_76.json")
CFG = ("m52", "std", "inferred", "none")
SEED_FIT = 20261008                  # acq_seed(cfg, 0, 2): torch seed before fit_models, as qnehvi_E.propose does
N_QUERY, QUERY_SEED = 50, 76
SITES = ["110", "140", "146", "163", "270", "274"]
DESIGN_TOL = 1e-10

N4_FIT_DEFINITION = ("v3-S2 (prompt 76, 2026-12-15; prompt 75 §3.2 S2: CV cov95 554/600 PASS inside the null band 527–575, "
                     "paired NLPD vs S0 −0.171 ± 0.134; n48 → r1 deployment check FAIL 8/12 mean z +1.49 ± 0.60; first used for the r3 proposal)")
HONESTY = ("S2 passes criterion (iv) inside the line's own sampling band (null 527–575), does NOT pass the prospective n48 → r1 check "
           "(8/12, mean z +1.49 ± 0.60), and moves the r2 batch by 5 slots in the scratch re-proposal (prompt 75 §5 V1).")
AMEND_76 = " + prompt 76 (2026-12-15): N4 fit v3-S2 from the r3 proposal onward; r2 proposed and graded under v2"
FIT_V3_S2_SPEC = (
    "fit v3-S2 (prompt 75 §3.1 fit_v3.py FitV3(structure='S2'); the v2 fit with ONE structural change): float64 MAP on the 6-D u in [0,1]^d "
    "(no input standardization); kernel = ScaleKernel(Matérn 5/2 ARD on u, lengthscale prior LogNormal(sqrt(2) + 0.5 log d, sqrt(3)), "
    "outputscale prior LogNormal(0, 1)) + ScaleKernel(Matérn 5/2 on the total slate injection t = sum_s pmax_s u_s / sum_s pmax_s, computed "
    "INSIDE the kernel from the 6-D input (pmax from design_space_E_trackB.json), lengthscale prior LogNormal(sqrt(2) + 0.5 log 1 = sqrt(2), "
    "sqrt(3)) i.e. the v2 prior at d = 1, outputscale prior LogNormal(0, 1)); every lengthscale constrained > 2.5e-2; constant mean; noise prior "
    "LogNormal(log(sigma_c^2 / s_y^2), 1) on the standardized noise variance, standardized noise lower bound 1e-6; L-BFGS-B via botorch "
    "fit_gpytorch_mll_scipy (maxiter 1000, ftol = gtol = 1e-7); 16 restarts: restart 0 = gpytorch default init, restarts 1..15 draw "
    "(lengthscales, noise) from numpy default_rng(5454) exactly as fit v2 and l_t from a SEPARATE default_rng(5455); best MAP kept; converged "
    "iff >= 2 restarts within 1e-3 n nats of the best; 11 free hyperparameters (6 + 1 lengthscales, 2 outputscales, sigma_n^2, c). In the "
    "acquisition the fitted modules are WRAPPED into the SingleTaskGP (qnehvi_E.ObjGP v3 branch; AffineInputTransform tx -> u, negated mean).")


# --------------------------------------------------------------------------- #
# hashes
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
# shared pieces
# --------------------------------------------------------------------------- #
def pmax():
    with open(os.path.join(ROOT, "analysis", "rts_rule_E", "design_space_E_trackB.json")) as f:
        return [float(s["gen_pmax"]) for s in json.load(f)["sites"]]


def sobol_query(n=N_QUERY, seed=QUERY_SEED):
    return torch.quasirandom.SobolEngine(6, scramble=True, seed=seed).draw(n).double().numpy()


def live_lane():
    cfg = ce.load_config(ROOT)
    return AE.Lane(ROOT, cfg, ARM, SEED), cfg


def fit_on_lane(lane, upto_round=1):
    acc = lane.accumulated(upto_round)
    U = acc["U"].to_numpy(float)[acc["train"]]
    Y = acc["Y"].to_numpy(float)[acc["train"]]
    torch.manual_seed(SEED_FIT)
    fit = qnehvi_E.fit_models(U, Y, lane.gp_cfgs, lane.gp_floors, fitters=lane.gp_fitters)
    return fit, U, Y, acc


def utc():
    import datetime as _dt
    return _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")


# --------------------------------------------------------------------------- #
# --record-pre : freeze the pre-edit predictions (E1 v2, R4 house, N4 v2) at 50 Sobol query points
# --------------------------------------------------------------------------- #
def record_pre(log=print):
    J = json.load(open(LIVE_JSON))
    assert J["objectives"]["N4"]["fit_definition"].startswith("v2"), "record-pre must run BEFORE the prompt-76 edit"
    assert "prompt 76" not in J["fit_definition_amendment"]
    lane, cfg = live_lane()
    assert [f["def"] for f in lane.gp_fitters] == ["v2", "house", "v2"], lane.gp_fitters
    fit, U, Y, acc = fit_on_lane(lane)
    assert len(U) == 60
    Uq = sobol_query()
    pm, ps = qnehvi_E.predict_batch(fit, Uq)
    np.savez(FROZEN, U=U, Y=Y, Uq=Uq, mu=pm, sd=ps, objectives=np.asarray(lane.objectives),
             fitters=json.dumps(lane.gp_fitters), json_sha256=tree_hash(LIVE_JSON), recorded_utc=utc(), torch_seed=SEED_FIT)
    log(f"[record-pre] {os.path.relpath(FROZEN, ERCOT)}: n = {len(U)}, {N_QUERY} query points, fitters {[f['def'] for f in lane.gp_fitters]}, "
        f"json sha256 {tree_hash(LIVE_JSON)[:12]}")


# --------------------------------------------------------------------------- #
# --apply : the json edit (prompt 76 §1 items 1-5)
# --------------------------------------------------------------------------- #
def apply_edit(log=print):
    with open(LIVE_JSON) as f:
        J = json.load(f)
    assert "prompt 76" not in J["fit_definition_amendment"], "already applied (fit_definition_amendment mentions prompt 76)"
    e = J["objectives"]["N4"]
    assert e["fit_definition"].startswith("v2") and "previous_fit" not in e and "structure" not in e, e["fit_definition"]
    S2 = json.load(open(FIT_S2))
    assert S2["objective"] == "N4" and S2["candidate"] == "S2" and S2["sites"] == SITES and S2["n_restarts"] == 16
    assert abs(S2["sigma_c"] - e["sigma_c"]) <= 1e-12 * e["sigma_c"]
    ff, h, sm = S2["full_fit_n60"], S2["full_fit_n60"]["hyper"], S2["summary"]
    assert h["structure"] == "S2" and h["free_hyperparameters"] == 11 and sm["cov95_count"] == 554 and sm["n_points"] == 600
    # item 3: the old entry, verbatim
    e["previous_fit"] = {k: copy.deepcopy(e[k]) for k in ("fit_definition", "fit_spec", "hyperparameters", "provenance")}
    e["previous_fit"]["note"] = "the v2 fit committed 2026-11-30 (prompt 71) and used for the r1 and r2 proposals; superseded by prompt 76 from the r3 proposal onward"
    # items 1-2
    e["fit_definition"] = N4_FIT_DEFINITION
    e["structure"] = "S2"
    e["fit_spec"] = FIT_V3_S2_SPEC
    e["first_round_proposed_under_v3_S2"] = 3
    # item 4: the n = 60 S2 fit, copied (not refit)
    e["hyperparameters_v3_S2"] = {
        "lengthscales_u": {s: float(v) for s, v in zip(SITES, h["ls_u"])},
        "ls_t_u": float(h["ls_t_u"]),
        "outputscale_std": float(h["outputscale_std"]),
        "outputscale_sd_t": float(h["outputscale_sd_t"]),
        "outputscale2_std": float(h["outputscale2_std"]),
        "frac_t": float(h["frac_t"]),
        "frac_t_restarts_min": float(h["frac_t_restarts_min"]),
        "frac_t_restarts_max": float(h["frac_t_restarts_max"]),
        "noise_sd_raw": float(h["noise_sd_raw"]),
        "noise_over_sigma_c": float(h["noise_sd_raw"]) / float(e["sigma_c"]),
        "noise_at_floor": bool(h["noise_at_floor"]),
        "mean_const_std": float(h["mean_const_std"]),
        "converged": bool(ff["converged"]),
        "n_within_tol": int(ff["n_within_tol"]),
        "mode_gap_nats": float(ff["mode_gap_nats"]),
        "free_hyperparameters": 11,
        "n_restarts": 16,
        "n": 60,
        "loo_cov95": [int(ff["loo_cov95"]), 60],
        "loo_rms_z": float(ff["loo_rms_z"]),
        "loo_nlpd": float(ff["loo_nlpd"]),
        "cv6_n60": {"cov95_count": int(sm["cov95_count"]), "n_points": int(sm["n_points"]), "rms_z": float(sm["rms_z"]),
                    "nlpd": float(sm["nlpd"]), "pass_iv": bool(sm["pass_iv"]), "null_band_cov95_5_95": [527, 575],
                    "paired_nlpd_vs_S0": "-0.171 ± 0.134", "n48_to_r1": {"cov": int(S2["n48_to_r1"]["n48r1_cov"]), "n": 12,
                    "mean_z": float(S2["n48_to_r1"]["n48r1_mean_z"]), "deploy": bool(S2["n48_to_r1"]["n48r1_deploy"])}},
        "source": "analysis/rts_rule_E/remodel_75/fit_N4_S2.json full_fit_n60 (prompt 75 §3; copied by prompt 76, not refit)"}
    e["provenance"] = e["provenance"] + AMEND_76 + ". " + HONESTY
    # item 5: top level
    J["fit_definition_amendment"] = J["fit_definition_amendment"] + AMEND_76
    J["provenance"] = J["provenance"] + AMEND_76 + ". " + HONESTY
    J["fit_v3_S2_spec"] = FIT_V3_S2_SPEC
    # the loaders must accept the file before it is written
    fl = ce.gp_fitters(J, ["E1", "R4", "N4"])
    assert fl[2] == {"def": "v3", "sigma_c": float(e["sigma_c"]), "structure": "S2", "source": N4_FIT_DEFINITION}, fl[2]
    assert fl[0]["def"] == "v2" and fl[1]["def"] == "house"
    ce.gp_cfg_and_floor(J, ["E1", "R4", "N4"])
    assert ce.n0_tier(J) == 48
    with open(LIVE_JSON, "w") as f:
        json.dump(J, f, indent=1, default=float)
        f.write("\n")
    log(f"[apply] {LIVE_JSON_REL}: N4 fit_definition -> v3-S2; previous_fit, hyperparameters_v3_S2, fit_v3_S2_spec written")


# --------------------------------------------------------------------------- #
# scratch lane for item 4 (the prompt-75 §5.2 redirect; committed_configs stays the LIVE edited json)
# --------------------------------------------------------------------------- #
def make_scratch_lane():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(os.path.join(SCRATCH, "waves"))
    ldir = os.path.join(SCRATCH, f"lane_s{SEED}")
    os.makedirs(ldir)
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
    cfg = copy.deepcopy(ce.load_config(ROOT))
    a = cfg["arms"][ARM]
    rel = os.path.relpath(SCRATCH, ROOT)
    a["dir"] = rel
    a["lane_dir_pattern"] = rel + "/lane_s{seed}"
    assert a["committed_configs"] == LIVE_JSON_REL, a["committed_configs"]      # the EDITED live json, not a copy
    lane = AE.Lane(ROOT, cfg, ARM, SEED)
    lane.waves_root = SCRATCH
    assert os.path.abspath(lane.dir) == os.path.abspath(ldir) and lane.committed_configs_rel == LIVE_JSON_REL
    return lane, ldir


def v1_designs():
    dm = pd.read_csv(os.path.join(V1_WAVE, "design_matrix.csv")).sort_values("index")
    U_csv = dm[[f"u_{s}" for s in SITES]].to_numpy(float)
    U_json = np.asarray(json.load(open(V1_JSON))["variants"]["V1"]["designs_u"], float)
    assert np.abs(U_csv - U_json).max() <= 1e-12, "prompt-75 V1 csv and json designs disagree"
    pr = pd.read_csv(os.path.join(V1_WAVE, "predictions.csv")).sort_values("index")
    return U_csv, pr


# --------------------------------------------------------------------------- #
# item 5: static + runtime proof that _calibration reads predictions.csv and never fits
# --------------------------------------------------------------------------- #
FIT_TOKENS = ("fit_models", "fit_v2", "fit_v3", "ObjGP", "FitV2", "FitV3", "train_gp", "qnehvi_E.propose")


def calibration_static():
    src_lines, start = inspect.getsourcelines(AE._calibration)
    body = "".join(src_lines)
    read_line = next(i for i, l in enumerate(src_lines) if "predictions.csv" in l and "read_csv" in l)
    wdir_line = next(i for i, l in enumerate(src_lines) if 'os.path.join(lane.root, "waves", lane.wave(k))' in l)
    hits = [t for t in FIT_TOKENS if t in body]
    assert not hits, f"_calibration mentions a fitter: {hits}"
    g_lines, g_start = inspect.getsourcelines(AE.grade_round)
    call_line = next(i for i, l in enumerate(g_lines) if "_calibration(lane, k, Yk" in l)
    return {"def_line": start, "wdir_line": start + wdir_line, "read_predictions_line": start + read_line,
            "body_lines": [start, start + len(src_lines) - 1], "fit_tokens_in_body": hits,
            "grade_round_def_line": g_start, "grade_round_calls_calibration_line": g_start + call_line}


class _Trap:
    """Every fitter entry point raises while active."""

    def __init__(self):
        self.calls = 0

    def __enter__(self):
        self._saved = (qnehvi_E.fit_models, qnehvi_E.fit_v2, qnehvi_E.fit_v3, qnehvi_E.ObjGP.__init__, qnehvi_E.propose)

        def boom(*a, **k):
            self.calls += 1
            raise AssertionError("a fitter was called during grading")
        qnehvi_E.fit_models = qnehvi_E.fit_v2 = qnehvi_E.fit_v3 = qnehvi_E.propose = boom
        qnehvi_E.ObjGP.__init__ = boom
        return self

    def __exit__(self, *exc):
        qnehvi_E.fit_models, qnehvi_E.fit_v2, qnehvi_E.fit_v3, qnehvi_E.ObjGP.__init__, qnehvi_E.propose = self._saved
        return False


def calibration_runtime(lane):
    """_calibration(lane, 2, Yk) on the LIVE lane with every fitter trapped; Yk = the wave's own predicted means
    (so z = 0 and cov95 = q for every objective) — read-only on the live state."""
    pr = pd.read_csv(os.path.join(LIVE_R2, "predictions.csv")).sort_values("index")
    Yk = pd.DataFrame({o: pr[f"{o}_pred_mean"].to_numpy(float) for o in lane.objectives})
    q = int(lane.cfg["q"])
    assert len(Yk) == q
    with _Trap() as tr:
        calib, c2, c3 = AE._calibration(lane, 2, Yk)
    assert tr.calls == 0 and not c2 and not c3
    assert all(calib[o]["cov95"] == q and calib[o]["rms_z"] == 0.0 for o in lane.objectives), calib
    return {"fitter_calls": tr.calls, "C2": c2, "C3": c3, "cov95": {o: calib[o]["cov95"] for o in lane.objectives},
            "C2_at": calib[lane.objectives[0]]["C2_at"], "C3_at": calib[lane.objectives[0]]["C3_at"], "q": q}


# --------------------------------------------------------------------------- #
# verify (items 1-5)
# --------------------------------------------------------------------------- #
def verify(log=print):
    t0 = time.time()
    h0 = protected_hashes()
    out = {"base_json_sha256": h0[LIVE_JSON_REL], "protected_hashes_before": h0}
    J = json.load(open(LIVE_JSON))
    assert "prompt 76" in J["fit_definition_amendment"], "run --apply first"
    # ---- 1 ----
    cfg = ce.load_config(ROOT)
    a = ce.arm_cfg(cfg, ARM)
    configs, src = ce.committed_configs(ROOT, cfg, ARM)
    assert src == "real" and a["committed_configs"] == LIVE_JSON_REL
    fl = ce.gp_fitters(configs, a["objectives"])
    sig = float(configs["objectives"]["N4"]["sigma_c"])
    assert a["objectives"] == ["E1", "R4", "N4"]
    assert fl[2] == {"def": "v3", "sigma_c": sig, "structure": "S2", "source": N4_FIT_DEFINITION}, fl[2]
    assert fl[0]["def"] == "v2" and fl[1]["def"] == "house"
    Z = np.load(FROZEN)
    pre_fitters = json.loads(str(Z["fitters"]))
    assert fl[0] == pre_fitters[0] and fl[1] == pre_fitters[1] and pre_fitters[2]["def"] == "v2"
    out["item1"] = {"fitters": fl, "pre_edit_fitters": pre_fitters, "ok": True}
    log(f"[1] gp_fitters: E1 {fl[0]['def']}, R4 {fl[1]['def']}, N4 {fl[2]['def']}-{fl[2]['structure']} sigma_c {fl[2]['sigma_c']:.4f}; E1 / R4 unchanged vs pre-edit")
    # ---- 2 ----
    lane = AE.Lane(ROOT, cfg, ARM, SEED)
    assert lane.part == "B" and lane.preflight is not None and lane.n0_tier == 48 and lane.hold_after_round == 1
    out["item2"] = {"part": lane.part, "n0_tier": lane.n0_tier, "objectives": lane.objectives, "committed_configs": lane.committed_configs_rel,
                    "preflight_objectives": {o: m for o, m in lane.preflight.get("objectives", {}).items()} if isinstance(lane.preflight, dict) else str(lane.preflight)[:200],
                    "gates": lane.gates, "ok": True}
    log(f"[2] Lane({ARM}, s{SEED}) on the real root: Part-B asserts pass; C2/C3 at q={lane.gates['q']}: {lane.gates['C2']}/{lane.gates['C3']}")
    # ---- 3 ----
    from botorch.models import ModelListGP
    fit, U, Y, acc = fit_on_lane(lane)
    assert len(U) == 60 and np.array_equal(U, Z["U"]) and np.array_equal(Y, Z["Y"])
    assert isinstance(fit["models"], ModelListGP) and len(fit["objs"]) == 3
    og = fit["objs"][2]
    assert og.fit_def == "v3" and og.fit_info["structure"] == "S2" and isinstance(og._fv, F.FitV3) and og._fv.structure == "S2"
    assert og.model.covar_module is og._fv.model.covar_module and og.fit_info["free_hyperparameters"] == 11
    Uq = Z["Uq"]
    pm, ps = qnehvi_E.predict_batch(fit, Uq)
    fv = F.FitV3(U, Y[:, 2], 1e-9, CFG, sigma_c=sig, structure="S2", pmax=pmax())
    mu2, sd2 = fv.predict_t(Uq)
    sy = float(np.std(Y[:, 2]))
    d_mu, d_sd = float(np.abs(pm[:, 2] - mu2).max()), float(np.abs(ps[:, 2] / sd2 - 1).max())
    assert d_mu <= 1e-6 * sy and d_sd <= 1e-6, (d_mu, d_sd)
    e1_same = bool(np.array_equal(pm[:, 0], Z["mu"][:, 0]) and np.array_equal(ps[:, 0], Z["sd"][:, 0]))
    r4_same = bool(np.array_equal(pm[:, 1], Z["mu"][:, 1]) and np.array_equal(ps[:, 1], Z["sd"][:, 1]))
    assert e1_same and r4_same, (e1_same, r4_same)
    hj = J["objectives"]["N4"]["hyperparameters_v3_S2"]
    hv = fv.hyper()
    ls_rel = float(np.abs(np.asarray(hv["ls_u"]) / np.asarray([hj["lengthscales_u"][s] for s in SITES]) - 1).max())
    lt_rel = abs(hv["ls_t_u"] / hj["ls_t_u"] - 1)
    nz_rel = abs(hv["noise_sd_raw"] / hj["noise_sd_raw"] - 1)
    # the json block is COPIED from prompt 75's harness fit (not refit); a fresh fit in this process agrees to the L-BFGS-B stopping
    # precision (ftol = gtol = 1e-7 on the objective -> ~1e-4 relative on the hyperparameters), reported, bound 1e-3
    assert max(ls_rel, lt_rel, nz_rel) <= 1e-3, (ls_rel, lt_rel, nz_rel)
    n4_shift = (pm[:, 2] - Z["mu"][:, 2]) / Z["sd"][:, 2]
    out["item3"] = {"n_train": int(len(U)), "N4_wrapper": {"fit_def": og.fit_def, "fit_info": og.fit_info},
                    "N4_predict_raw_vs_FitV3_predict_t": {"max_abs_dmu": d_mu, "tol_mu": 1e-6 * sy, "max_rel_dsd": d_sd, "tol_sd": 1e-6},
                    "E1_bit_identical": e1_same, "R4_bit_identical": r4_same,
                    "json_hyperparameters_v3_S2_vs_live_fit_max_rel": {"lengthscales_u": ls_rel, "ls_t_u": lt_rel, "noise_sd_raw": nz_rel},
                    "N4_v2_to_S2_shift_in_v2_sd_units_at_query": {"mean_abs": float(np.abs(n4_shift).mean()), "max_abs": float(np.abs(n4_shift).max())},
                    "N4_sd_ratio_S2_over_v2_at_query": {"median": float(np.median(ps[:, 2] / Z["sd"][:, 2]))}, "ok": True}
    log(f"[3] fit_models n = 60: N4 wrapper v3-S2 (converged {og.fit_info['converged']}, n_within_tol {og.fit_info['n_within_tol']}); predict_raw vs "
        f"FitV3.predict_t max |dmu| {d_mu:.2e} (tol {1e-6 * sy:.2e}), max rel dsd {d_sd:.2e}; E1 bit-identical {e1_same}, R4 bit-identical {r4_same}; "
        f"json hyper vs live fit max rel {max(ls_rel, lt_rel, nz_rel):.1e}")
    # ---- 4 ----
    t4 = time.time()
    lane76, ldir = make_scratch_lane()
    assert [f["def"] for f in lane76.gp_fitters] == ["v2", "house", "v3"] and lane76.gp_fitters[2]["structure"] == "S2"
    seed = ce.acq_seed(lane76.cfg, SEED, 2)
    assert seed == SEED_FIT
    wdir = AE.propose_round(lane76, 2)
    assert os.path.abspath(wdir).startswith(os.path.abspath(SCRATCH))
    rec = AE.load_records(ldir)["2"]
    ub = np.asarray(rec["designs_u"], float)
    U1, pr1 = v1_designs()
    d_design = float(np.abs(ub - U1).max())
    assert d_design <= DESIGN_TOL, f"scratch V76 designs differ from prompt-75 V1 by {d_design:.3e} u"
    pr76 = pd.read_csv(os.path.join(wdir, "predictions.csv")).sort_values("index")
    d_band = {o: {"mean": float(np.abs(pr76[f"{o}_pred_mean"].to_numpy(float) - pr1[f"{o}_pred_mean"].to_numpy(float)).max()),
                  "sd": float(np.abs(pr76[f"{o}_pred_sd"].to_numpy(float) - pr1[f"{o}_pred_sd"].to_numpy(float)).max())} for o in lane76.objectives}
    man = json.load(open(os.path.join(wdir, "manifest.json")))
    assert man["committed_configs_arm"] == LIVE_JSON_REL and man["acq_seed"] == seed and man["n_train"] == 60
    face = int(np.sum((ub[:, 1] <= 1e-9) & (ub[:, 5] >= 1 - 1e-9)))
    h1 = protected_hashes()
    assert h0 == h1, f"a protected live path changed: {[k for k in h0 if h0[k] != h1[k]]}"
    out["item4"] = {"scratch": os.path.relpath(SCRATCH, ROOT), "wave_dir": os.path.relpath(wdir, ROOT), "acq_seed": seed, "n_train": 60,
                    "fits": [dict(f) for f in lane76.gp_fitters], "fit_info": rec.get("fit_info"), "loo_rms_z": rec.get("loo_rms_z"),
                    "noise_raw": rec.get("noise_raw"), "qnehvi_seconds": rec.get("qnehvi_seconds"), "designs_u": ub.tolist(),
                    "max_abs_du_vs_prompt75_V1": d_design, "tol": DESIGN_TOL, "max_abs_dband_vs_V1": d_band, "face_count": face,
                    "reopt_slots": sorted(rec.get("reopt_slots", {}).keys()), "replicate_slots": rec.get("replicate_slots"),
                    "hold_written": bool(rec.get("hold")), "manifest_committed_configs": man["committed_configs_arm"],
                    "protected_unchanged": True, "wall_s": time.time() - t4, "ok": True}
    log(f"[4] scratch V76 propose_round(2): seed {seed}, fits {[f['def'] + ('-' + f['structure'] if f['def'] == 'v3' else '') for f in lane76.gp_fitters]}; "
        f"max |du| vs prompt-75 V1 {d_design:.2e} (tol {DESIGN_TOL}); max |dband| N4 mean {d_band['N4']['mean']:.2e} sd {d_band['N4']['sd']:.2e}; "
        f"face {face}/12; protected unchanged; {time.time() - t4:.0f} s")
    # ---- 5 ----
    st = calibration_static()
    rt = calibration_runtime(lane)
    h2 = protected_hashes()
    assert h0 == h2
    out["item5"] = {"static": st, "runtime": rt, "ok": True}
    log(f"[5] _calibration: def line {st['def_line']}, wdir line {st['wdir_line']}, read_csv(predictions.csv) line {st['read_predictions_line']}; "
        f"grade_round calls it at line {st['grade_round_calls_calibration_line']}; no fitter token in the body; runtime fitter calls {rt['fitter_calls']}")
    out.update({"protected_hashes_after": h2, "protected_unchanged": True, "generated_utc": utc(), "wall_s": time.time() - t0,
                "python": sys.version.split()[0], "torch": torch.__version__})
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1, default=float)
    log(f"[done] {os.path.relpath(OUT_JSON, ROOT)}; {time.time() - t0:.0f} s")
    return out


if __name__ == "__main__":
    if "--record-pre" in sys.argv:
        record_pre()
    elif "--apply" in sys.argv:
        apply_edit()
    else:
        verify()
