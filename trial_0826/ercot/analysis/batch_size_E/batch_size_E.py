#!/usr/bin/env python3
"""Prompt 70 — EMULATOR batch-size study: how many PCM runs per BO round? (no PCM, no CRC)

EMULATOR. Nothing here enters a ledger, the plan or a decision row. Every write
goes under analysis/batch_size_E/ (asserted: no file under analysis/emulator_E/
or analysis/methods_E/ is opened for writing; a mtime snapshot is re-checked).

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python
    $PY analysis/batch_size_E/batch_size_E.py --run --truth committed --q 8      # the control first (cap 6)
    $PY analysis/batch_size_E/batch_size_E.py --control-check                     # r1-r4 == 66's s0 lanes
    EMU_THREADS=2 $PY analysis/batch_size_E/batch_size_E.py --run --truth mmB --q 16   # one process per (truth, q)
    $PY analysis/batch_size_E/batch_size_E.py --baselines                         # 48-design matched-budget baselines
    $PY analysis/batch_size_E/batch_size_E.py --collect                           # lanes / summary / tau / calibration / queue csv
    $PY analysis/batch_size_E/batch_size_E.py --figs                              # assert-before-draw, then figs/
    $PY analysis/batch_size_E/batch_size_E.py --report                            # BATCH_SIZE_E.md

Design (prompt 70 §9): two truths (variant committed = 66's committed-GP
emulator, the machinery check; variant mmB = v2-both truth with the house/v2 BO
GP, the recommendation truth). q in {4, 8, 12, 16}; hard_cap = 48 / q (12 / 6 /
4 / 3 rounds); 5 seed lanes (acq seed 20261006 + 100 seed + k as 66); the
Observer noise key is (3, seed, 0, VARIANT) as 66 (the stream is NOT common
across q: each round consumes q draws). qNEHVI pinned (20 restarts x 512 raw,
MC 128); only q and hard_cap change in the arms copy arms_E_q{q}.json. 55's
`acquire_E.Lane` runs with root analysis/batch_size_E/emu_root/ and wave names
methods_E_BS_<variant>_q{q}_s{seed}_r{k} (wave_writer_E requires the methods_E_
prefix). A `propose_round` AssertionError (duplicate / re-proposed design) is
caught, recorded as `propose_refused` and the completed rounds are kept.
"""

from __future__ import annotations

import argparse
import builtins
import glob
import json
import os
import shutil
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ERCOT = os.path.abspath(os.path.join(HERE, "..", ".."))
EMU_DIR = os.path.join(ERCOT, "analysis", "emulator_E")
METHODS = os.path.join(ERCOT, "analysis", "methods_E")
for p in (EMU_DIR, METHODS, ERCOT):
    if p not in sys.path:
        sys.path.insert(0, p)

import emulator_E as em  # noqa: E402  (pins bo-gp-qparego, sets torch threads from EMU_THREADS)
import torch  # noqa: E402

ROOT = os.path.join(HERE, "emu_root")                       # acquire_E.Lane root: lanes/ + waves/ + .gitignore
RUNS = os.path.join(HERE, "runs_compact")
FIGS = os.path.join(HERE, "figs")
LANES_CSV = os.path.join(HERE, "batch_size_E_lanes.csv")
SUMMARY_CSV = os.path.join(HERE, "batch_size_E_summary.csv")
BASELINES_CSV = os.path.join(HERE, "batch_size_E_baselines.csv")
TAU_CSV = os.path.join(HERE, "batch_size_E_tau.csv")
CALIB_CSV = os.path.join(HERE, "batch_size_E_calibration.csv")
QUEUE_CSV = os.path.join(HERE, "batch_size_E_queue.csv")
CONTROL_JSON = os.path.join(RUNS, "BS_control_check.json")
REPORT_MD = os.path.join(HERE, "BATCH_SIZE_E.md")

LABEL = "EMULATOR"
TRUTHS = ("committed", "mmB")                               # variant names in emulator_E.VARIANTS
QS = (4, 8, 12, 16)
SEEDS = (0, 1, 2, 3, 4)
BUDGET = 48                                                 # new evaluations per lane
BUDGETS_REPORT = (16, 32, 48)
Q_REF = 8
TOL_NOT_WORSE = {"committed": -0.005, "mmB": -0.01}         # §9.3 verdict thresholds on the paired mean delta
UNIQUE_COLLAPSE, MIN_PAIR_COLLAPSE = 0.75, 1e-6             # §9.5 replicate-collapse thresholds
C2_FALSE_ALARM, C3_FALSE_ALARM = 4e-4, 1.1e-6               # §9.4 q = 8 false-alarm rates
GITIGNORE_LINE = "extracts/methods_E_*/**/*.csv.gz"
BASE_SEED, N_REP = 20261166, 1000                           # §9.6 baselines
BASE_GRID = tuple(range(0, BUDGET + 1, 4))                  # HV at 0, 4, ..., 48 new designs
# §9.9 queue facts (ERCOT_POOL_STANDINGS.md §8; wave D)
QUEUE = {"submit_hhmm": "02:00", "start_lag_h": 1.0, "fast_wall_h": 5.5, "slow_wall_h": 11.8,
         "fast_coreh_per_run": 21.0, "slow_coreh_per_run": 44.6, "p_slow": 6 / 21, "slots_per_task": 4,
         "tracks": 2, "acq_job_min": 2.0, "observed_slot_ceiling": 130}
OPTION_C_RUNS = 160                                         # arms_E.json budget_option C: 1 arm x 5 seeds x cap 4 x q 8


# --------------------------------------------------------------------------- #
# write guard: nothing under analysis/emulator_E or analysis/methods_E is written
# --------------------------------------------------------------------------- #

FORBIDDEN_WRITE_DIRS = (EMU_DIR, METHODS)
_REAL_OPEN = builtins.open
_REAL_RMTREE, _REAL_MAKEDIRS = shutil.rmtree, os.makedirs


def _forbidden(path) -> bool:
    try:
        p = os.path.abspath(os.fspath(path))
    except TypeError:
        return False
    return any(p == d or p.startswith(d + os.sep) for d in FORBIDDEN_WRITE_DIRS)


def _guarded_open(file, mode="r", *a, **k):
    if any(c in str(mode) for c in "wax+") and _forbidden(file):
        raise AssertionError(f"WRITE REFUSED (prompt 70 §9.1): {file!r} lies under a read-only tree {FORBIDDEN_WRITE_DIRS}")
    return _REAL_OPEN(file, mode, *a, **k)


def _guarded_rmtree(path, *a, **k):
    assert not _forbidden(path), f"rmtree REFUSED (prompt 70 §9.1): {path}"
    return _REAL_RMTREE(path, *a, **k)


def _guarded_makedirs(path, *a, **k):
    assert not _forbidden(path), f"makedirs REFUSED (prompt 70 §9.1): {path}"
    return _REAL_MAKEDIRS(path, *a, **k)


def install_write_guard():
    builtins.open = _guarded_open
    shutil.rmtree = _guarded_rmtree
    os.makedirs = _guarded_makedirs


def tree_snapshot(dirs=FORBIDDEN_WRITE_DIRS) -> dict:
    out = {}
    for d in dirs:
        for dp, dn, fn in os.walk(d):
            dn[:] = [x for x in dn if x != "__pycache__"]
            for f in fn:
                p = os.path.join(dp, f)
                st = os.stat(p)
                out[p] = (st.st_size, st.st_mtime_ns)
    return out


def assert_snapshot_unchanged(before: dict, after: dict):
    assert set(before) == set(after), ("files appeared or vanished under a read-only tree",
                                       sorted(set(before) ^ set(after))[:5])
    changed = [p for p in before if before[p] != after[p]]
    assert not changed, ("files changed under a read-only tree", changed[:5])


# --------------------------------------------------------------------------- #
# config: one arms copy per q; the lane root
# --------------------------------------------------------------------------- #

def arms_path(q: int) -> str:
    return os.path.join(HERE, f"arms_E_q{q}.json")


def write_arms_copy(q: int) -> str:
    """Copy of analysis/methods_E/arms_E.json with q and hard_cap changed (never edited in place)."""
    src = os.path.join(METHODS, "arms_E.json")
    cfg = json.load(open(src))
    # The study's baseline is the plan's q = 8 / cap 4 (66's settings). The live file moved to
    # q = 12 / seed_ids [0] / part B / hold_after_round 1 for the real round (prompt 72); pin the
    # study baseline here instead of asserting the live values (prompt 70 ran on the 11-24 file).
    cfg["q"] = 8
    cfg["hard_cap"] = 4
    cfg["part"] = "EMULATOR"
    cfg["hold_after_round"] = None
    for a in cfg.get("arms", {}).values():
        a["seed_ids"] = [0, 1, 2, 3, 4]
    cfg["q"] = int(q)
    cfg["hard_cap"] = BUDGET // int(q)
    assert cfg["hard_cap"] * q == BUDGET, q
    cfg["batch_size_study"] = (f"prompt 70 EMULATOR copy of analysis/methods_E/arms_E.json: q {q}, hard_cap {cfg['hard_cap']} "
                               f"(= 48 new designs per lane); nothing else changed; never read by the real machinery")
    with open(arms_path(q), "w") as fh:
        json.dump(cfg, fh, indent=2)
        fh.write("\n")
    return arms_path(q)


def ensure_root():
    os.makedirs(os.path.join(ROOT, "waves"), exist_ok=True)
    gi = os.path.join(ROOT, ".gitignore")
    lines = [ln.strip() for ln in open(gi)] if os.path.isfile(gi) else []
    if GITIGNORE_LINE not in lines:
        with open(gi, "a") as fh:
            fh.write("# wave_writer_E.assert_gitignore (55) checks this line on the lane root (prompt 70 EMULATOR root)\n"
                     + GITIGNORE_LINE + "\n__pycache__/\n")


def bs_cfg(variant: str, q: int) -> dict:
    """emulator_E.emu_cfg on the q-copy of arms_E.json, re-rooted: lanes/<variant>/q{q}/s{seed},
    waves methods_E_BS_<variant>_q{q}_s{seed}_r{k}."""
    em.ARMS_E = arms_path(q)
    cfg = em.emu_cfg(variant, "s0")
    assert cfg["q"] == q and cfg["hard_cap"] == BUDGET // q, (cfg["q"], cfg["hard_cap"])
    a = dict(cfg["arms"]["qnehvi"])
    a.update({"dir": f"lanes/{variant}/q{q}", "lane_dir_pattern": f"lanes/{variant}/q{q}/s{{seed}}",
              "round_wave_pattern": f"methods_E_BS_{variant}_q{q}_s{{seed}}_r{{k}}"})
    cfg["arms"] = {"qnehvi": a}
    return cfg


def lane_json_path(variant, q, seed) -> str:
    return os.path.join(RUNS, f"BS_{variant}_q{q}_s{seed}.json")


def extras(variant) -> dict:
    return json.load(open(os.path.join(em.RUNS, f"EMU_extras_{variant}.json")))


# --------------------------------------------------------------------------- #
# metrics (pure numpy; tested on toys)
# --------------------------------------------------------------------------- #

def rounds_for(q: int, budget: int = BUDGET) -> int:
    assert budget % q == 0, (q, budget)
    return budget // q


def round_at_budget(q: int, n_new: int):
    """The round index whose cumulative new-design count equals n_new, or None (no interpolation)."""
    return n_new // q if n_new % q == 0 and 1 <= n_new // q <= rounds_for(q) else None


def diversity(Uk: np.ndarray, U_eval: np.ndarray, tol_round: int = 10) -> dict:
    Uk = np.atleast_2d(np.asarray(Uk, float))
    q = len(Uk)
    keys = {tuple(r) for r in Uk.round(tol_round).tolist()}
    if q >= 2:
        d = np.sqrt(((Uk[:, None, :] - Uk[None, :, :]) ** 2).sum(-1))
        min_pair = float(d[np.triu_indices(q, 1)].min())
    else:
        min_pair = float("nan")
    de = np.sqrt(((Uk[:, None, :] - np.atleast_2d(U_eval)[None, :, :]) ** 2).sum(-1)).min(1)
    return {"q": int(q), "n_unique": len(keys), "unique_frac": len(keys) / q, "min_pairwise_u": min_pair,
            "min_dist_to_evaluated_u": float(de.min()), "n_within_1e-6_of_evaluated": int((de < 1e-6).sum()),
            "frac_exact_vertex": float(np.all((Uk == 0.0) | (Uk == 1.0), axis=1).mean()),
            "replicate_collapse": bool(len(keys) / q < UNIQUE_COLLAPSE or (q >= 2 and min_pair < MIN_PAIR_COLLAPSE))}


def c2_threshold(q: int, alpha: float = C2_FALSE_ALARM, p: float = 0.95):
    """Largest c with P(Bin(q, p) <= c) <= alpha; None when even c = 0 exceeds alpha."""
    from scipy.stats import binom
    cs = [c for c in range(q + 1) if binom.cdf(c, q, p) <= alpha]
    return max(cs) if cs else None


def c3_threshold(q: int, alpha: float = C3_FALSE_ALARM, p: float = 0.0027) -> int:
    """Smallest m with P(Bin(q, p) >= m) <= alpha."""
    from scipy.stats import binom
    for m in range(0, q + 2):
        if binom.sf(m - 1, q, p) <= alpha:
            return m
    raise AssertionError(q)


def cov_band(q: int, p: float = 0.95, lo: float = 0.05, hi: float = 0.95) -> tuple[int, int]:
    from scipy.stats import binom
    return int(binom.ppf(lo, q, p)), int(binom.ppf(hi, q, p))


def calib_from_files(wdir: str, objectives=em.SEATED) -> dict:
    """cov95 / |z| > 3 per objective recomputed from predictions.csv + objectives_EMULATOR.csv (as acquire_E._calibration)."""
    pr = pd.read_csv(os.path.join(wdir, "predictions.csv")).sort_values("index")
    ob = pd.read_csv(os.path.join(wdir, "objectives_EMULATOR.csv"), float_precision="round_trip").sort_values("index")
    assert list(pr["index"]) == list(ob["index"])
    out = {}
    for o in objectives:
        tr = str(pr[f"{o}_transform"].iloc[0])
        y = ob[o].to_numpy(float)
        t = np.log1p(y) if tr == "log1p" else y
        z = (t - pr[f"{o}_pred_mean"].to_numpy(float)) / pr[f"{o}_pred_sd"].to_numpy(float)
        out[o] = {"cov95": int((np.abs(z) <= 1.96).sum()), "n_abs_z_gt3": int((np.abs(z) > 3.0).sum()),
                  "rms_z": float(np.sqrt(np.mean(z ** 2))), "mean_z": float(z.mean()), "q": int(len(z))}
    return out


def two_strike_first_fire(gains, tau: float):
    """Round k (1-based) at which (gain_k < tau) and (gain_{k-1} < tau) first holds; None if never."""
    g = [float(x) for x in gains]
    for k in range(2, len(g) + 1):
        if g[k - 1] < tau and g[k - 2] < tau:
            return k
    return None


def spread_order(n: int) -> np.ndarray:
    """Permutation of 0..n-1 whose every prefix spans 0..n-1 (van der Corput base 2 on the index range;
    collisions resolved to the nearest unused index). Generalises 66's 'every 4th starting at k-1'."""
    def vdc(i):
        v, denom = 0.0, 1.0
        while i:
            denom *= 2
            i, r = divmod(i, 2)
            v += r / denom
        return v
    used = np.zeros(n, bool)
    order = []
    targets = ([0, n - 1] if n >= 2 else [0]) + [int(round(vdc(i) * (n - 1))) for i in range(1, n + 1)]
    for target in targets:
        if len(order) == n:
            break
        if used[target]:
            free = np.flatnonzero(~used)
            target = int(free[np.argmin(np.abs(free - target))])
        used[target] = True
        order.append(target)
    assert sorted(order) == list(range(n))
    return np.asarray(order, int)


def hv_frac_prefix(F0, Fd, R, hb, grid=BASE_GRID) -> np.ndarray:
    return np.asarray([em.hv2d(np.vstack([F0, Fd[:n]]) if n else F0, R) / hb for n in grid], float)


# --------------------------------------------------------------------------- #
# one lane (re-implementation of emulator_E.run_multi, re-rooted; §9.1 / §9.13)
# --------------------------------------------------------------------------- #

def _pm_opt_V1(lane, U, Y, seed, emu, f_star, B):
    """Posterior-mean-optimum V1 regret (B units) of the BO GP fitted on (U, Y) — §A.5 of EMULATOR_BO.md."""
    import qnehvi_E as qn
    t0 = time.time()
    torch.manual_seed(int(seed))
    fit = qn.fit_models(U, Y[:, [0]], [lane.gp_cfgs[0]], [lane.gp_floors[0]], fitters=[lane.gp_fitters[0]])
    u_pm, pm = em._pm_optimum(fit, U.shape[1], seed + 1000, em.SO)
    f = float(emu["f"]["V1"](u_pm[None, :])[0])
    return {"pm_opt_u": u_pm.tolist(), "pm_opt_pred": pm, "pm_opt_f": f, "regret_pm_opt_V1_B": (f - f_star) / B,
            "pm_s": time.time() - t0}


def _diagnose_refusal(lane, k):
    """Re-run the same qNEHVI proposal (same seed) to name the duplicate / re-proposed designs."""
    import qnehvi_E as qn
    led = ae_mod().load_ledger(lane.dir)
    acc = lane.accumulated(k - 1)
    U = acc["U"].to_numpy(float)[acc["train"]]
    Y = acc["Y"].to_numpy(float)[acc["train"]]
    shed = acc["meta"]["R1"].astype(float).to_numpy()[acc["train"]]
    seed = ce_mod().acq_seed(lane.cfg, lane.seed, k)
    res = qn.propose(U, Y, np.asarray(led["ref_point"], float), lane.gp_cfgs, lane.gp_floors, seed=seed, q=lane.cfg["q"],
                     qcfg=lane.cfg["qnehvi"], shed=shed, shed_limit=lane.violation_mwh, guardrail_mode=led["guardrail_mode"],
                     fitters=lane.gp_fitters, log=lambda *a, **kw: None)
    ub = res["u_batch"]
    keys = [tuple(r) for r in ub.round(10).tolist()]
    ev = {tuple(r) for r in acc["U"].to_numpy(float).round(10).tolist()}
    dup = [i + 1 for i, kk in enumerate(keys) if keys.count(kk) > 1]
    rep = [i + 1 for i, kk in enumerate(keys) if kk in ev]
    return {"acq_seed": seed, "designs_u": ub.tolist(), "duplicate_slots": dup, "re_proposed_slots": rep,
            "re_proposed_designs_u": [ub[i - 1].tolist() for i in rep]}


def ae_mod():
    import acquire_E as ae
    return ae


def ce_mod():
    import common_E as ce
    return ce


def run_lane(variant: str, q: int, seed: int, log=print) -> dict:
    ae, ce = ae_mod(), ce_mod()
    import tau_E
    assert variant in TRUTHS and q in QS, (variant, q)
    snap0 = tree_snapshot()
    install_write_guard()
    write_arms_copy(q)
    em.bo_setup(variant)
    emu = em.load_emulator()
    ensure_root()
    cfg = bs_cfg(variant, q)
    loader = em.EmuLoader()
    lane = ae.Lane(ROOT, cfg, "qnehvi", seed, loader=(loader, em.EMU_LOADER_LABEL))
    assert lane.root == ROOT and lane.dir.startswith(ROOT + os.sep), lane.dir
    shutil.rmtree(lane.dir, ignore_errors=True)
    for k in range(1, cfg["hard_cap"] + 1):
        shutil.rmtree(os.path.join(ROOT, "waves", lane.wave(k)), ignore_errors=True)
    noise_key = (em.FAMILY["multi"], seed, em.SCEN["s0"], em.VARIANT[variant])
    obs = em.Observer(noise_key)
    X = extras(variant)
    hb = float(X["best_known"]["hv_best_known"])
    R, P = emu["R"], emu["P"]
    Y0 = np.asarray(P["start_set"]["y_obs"], float)
    F0 = np.asarray(P["start_set"]["f"], float)
    U0 = np.asarray(P["start_set"]["U"], float)
    f_star_V1, B_V1 = float(P["objectives"]["V1"]["f_star"]), float(P["B"]["V1"])
    tres = tau_E.tau_res(Y0, R, emu["S2"])
    c2_q, c3_q, band = c2_threshold(q), c3_threshold(q), cov_band(q)
    log(f"[{LABEL} batch-size] {variant} q {q} seed {seed}: cap {cfg['hard_cap']}, tau_res {tres['tau_res']:.6g}, "
        f"C2_q <= {c2_q}, C3_q >= {c3_q}, cov band {band}, noise key {noise_key}")
    t0 = time.time()
    led = ae.cmd_init(lane, bo_gp_sha=ce.bogp_sha())
    init_s = time.time() - t0
    hv0_true = em.hv2d(F0, R)
    r0 = {"round": 0, "n": int(len(F0)), "n_new": 0, "hv": led["entries"][0]["hv"], "hv_true_f": hv0_true,
          "hv_true_frac": hv0_true / hb, "wall_s": init_s}
    r0.update(_pm_opt_V1(lane, U0, Y0, ce.acq_seed(cfg, seed, 0), emu, f_star_V1, B_V1))
    rounds = [r0]
    Facc, Yacc, Uacc = [F0], [Y0], [U0]
    gains_obs = []
    hv_true_prev = hv0_true
    refusal = None
    for k in range(1, cfg["hard_cap"] + 1):
        r = {"round": k, "n_new": q * k}
        t0 = time.time()
        try:
            with em.WarnCount() as wc:
                ae.propose_round(lane, k)
        except AssertionError as ex:                               # §9.5: duplicate / re-proposed design -> finding
            r["propose_refused"] = str(ex)
            r["propose_s"] = time.time() - t0
            try:
                r["refusal_detail"] = _diagnose_refusal(lane, k)
            except Exception as exc:  # noqa: BLE001
                r["refusal_detail"] = {"diagnose_failed": str(exc)}
            refusal = {"variant": variant, "q": q, "seed": seed, "round": k, "message": str(ex),
                       "detail": r.get("refusal_detail")}
            rounds.append(r)
            log(f"  r{k}: propose REFUSED by assert: {ex}")
            break
        except SystemExit as ex:                                   # HALT refusal path (not expected in s0)
            r["propose_refused"] = str(ex)
            rounds.append(r)
            break
        r["propose_warnings"] = wc.counts
        r["propose_s"] = time.time() - t0
        rec = ae.load_records(lane.dir)[str(k)]
        r["qnehvi_s"] = rec.get("qnehvi_seconds")
        r["acq_seed"] = rec.get("acq_seed")
        Uk = np.asarray(rec["designs_u"], float)
        r["diversity"] = diversity(Uk, np.vstack(Uacc))
        tab = em.write_emulated_wave(lane, k, obs, "s0")
        ok, why, info = ae.ingest_gate(lane, k)
        r["C1_ok"], r["C1_reason"], r["C1_info"] = bool(ok), why, info
        if not ok:
            rounds.append(r)
            log(f"  r{k}: C1 FAILED: {why}")
            break
        t1 = time.time()
        led, halted = ae.grade_round(lane, k)
        r["grade_s"] = time.time() - t1
        e = led["entries"][-1]
        rec = ae.load_records(lane.dir)[str(k)]
        Facc.append(tab[["f_V1", "f_E1"]].to_numpy(float)); Yacc.append(tab[["V1", "E1"]].to_numpy(float)); Uacc.append(Uk)
        assert not (tab["R1"].to_numpy(float) > lane.violation_mwh).any(), "s0: no injected shed"
        hv_true = em.hv2d(np.vstack(Facc), R)
        hv_obs = em.hv2d(np.vstack(Yacc), R)
        assert abs(hv_obs - e["hv"]) <= 1e-9 * max(1.0, abs(e["hv"])), ("ledger HV != recomputed", hv_obs, e["hv"])
        gains_obs.append(e["gain"])
        wdir = os.path.join(ROOT, "waves", lane.wave(k))
        cal = calib_from_files(wdir)
        for o in em.SEATED:
            cal[o].update({"C2_q8_const": bool(cal[o]["cov95"] <= 4), "C3_q8_const": bool(cal[o]["n_abs_z_gt3"] >= 3),
                           "C2_qscaled": bool(c2_q is not None and cal[o]["cov95"] <= c2_q),
                           "C3_qscaled": bool(cal[o]["n_abs_z_gt3"] >= c3_q), "cov95_over_q": cal[o]["cov95"] / q,
                           "cov_band_5_95": list(band), "in_band": bool(band[0] <= cal[o]["cov95"] <= band[1])})
            assert cal[o]["cov95"] == rec["calibration"][o]["cov95"], (o, cal[o], rec["calibration"][o])
        r.update({"hv": e["hv"], "gain_obs": e["gain"], "gain_obs_over_tau_res": e["gain"] / tres["tau_res"],
                  "two_strike_fires_here": bool(two_strike_first_fire(gains_obs, tres["tau_res"]) == k),
                  "hv_true_f": hv_true, "hv_true_frac": hv_true / hb, "gain_true": hv_true - hv_true_prev,
                  "gain_true_frac": (hv_true - hv_true_prev) / hb, "gain_true_frac_per_design": (hv_true - hv_true_prev) / hb / q,
                  "n": e["n"], "n_hv": e["n_hv"], "C2_ledger": e["C2_review"], "C3_ledger": e["C3_review"],
                  "calibration": cal, "guardrail_mode_after": led["guardrail_mode"], "halt": bool(halted),
                  "noise_raw": rec.get("noise_raw"), "fit_info": rec.get("fit_info"), "loo_rms_z": rec.get("loo_rms_z"),
                  "bound_snaps": (rec.get("settings") or {}).get("bound_snaps"), "decision": e["decision"]})
        hv_true_prev = hv_true
        acc = lane.accumulated(k)
        r.update(_pm_opt_V1(lane, acc["U"].to_numpy(float)[acc["train"]], acc["Y"].to_numpy(float)[acc["train"]],
                            ce.acq_seed(cfg, seed, k), emu, f_star_V1, B_V1))
        r["wall_s"] = time.time() - t0
        rounds.append(r)
        d = r["diversity"]
        log(f"  r{k}: n {e['n']} hv_true/best {r['hv_true_frac']:.4f} (+{r['gain_true_frac']:.4f}, /q {r['gain_true_frac_per_design']:.5f}) "
            f"unique {d['n_unique']}/{q} minpair {d['min_pairwise_u']:.3g} dist-eval {d['min_dist_to_evaluated_u']:.3g} "
            f"vert {d['frac_exact_vertex']:.2f} cov95 V1 {cal['V1']['cov95']} E1 {cal['E1']['cov95']} "
            f"C2/C3 q-scaled {[cal[o]['C2_qscaled'] for o in em.SEATED]}/{[cal[o]['C3_qscaled'] for o in em.SEATED]} "
            f"pm-opt V1 {r['regret_pm_opt_V1_B']:.3f} B ({r['wall_s']:.1f} s; propose {r['propose_s']:.1f})")
        if halted:
            break
    recs = ae.load_records(lane.dir)
    led = ae.load_ledger(lane.dir)
    assert_snapshot_unchanged(snap0, tree_snapshot())
    out = {"label": LABEL, "kind": "batch_size", "variant": variant, "truth": em.VARIANTS[variant]["truth"],
           "bo_fit": em.VARIANTS[variant]["bo"], "q": q, "hard_cap": cfg["hard_cap"], "seed_id": seed, "scenario": "s0",
           "arms_copy": os.path.relpath(arms_path(q), ERCOT), "lane_dir": os.path.relpath(lane.dir, ERCOT),
           "gp_fitters": dict(zip(em.SEATED, lane.gp_fitters)), "init_s": init_s, "tau_exact": led["tau"], "tau_res": tres,
           "R": R.tolist(), "hv_best_known": hb, "hv_best_known_source": f"EMU_extras_{variant}.json (frozen, 66)",
           "f_star_V1": f_star_V1, "B_V1": B_V1, "r0_plugin_regret_V1_B_66": X["r0_plugin"][variant]["objectives"]["V1"]["regret_B"],
           "c2_threshold_q": c2_q, "c3_threshold_q": c3_q, "cov_band_5_95": list(band),
           "acq_seeds": {k: v.get("acq_seed") for k, v in recs.items()}, "settings": {k: v.get("settings") for k, v in recs.items()},
           "designs_u": {k: v.get("designs_u") for k, v in recs.items()}, "noise_key": list(noise_key),
           "noise_stream": [em.EMU_SEED, *noise_key], "rounds": rounds, "propose_refused": refusal,
           "completed_rounds": sum(1 for r in rounds if "hv" in r and r["round"] > 0),
           "ended_at_budget": bool(sum(1 for r in rounds if "hv" in r and r["round"] > 0) == cfg["hard_cap"]),
           "read_only_trees_unchanged": True, "loader_calls": loader.calls, "finished_utc": em.now()}
    os.makedirs(RUNS, exist_ok=True)
    with open(lane_json_path(variant, q, seed), "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    return out


# --------------------------------------------------------------------------- #
# control: q = 8 committed must reproduce 66's s0 lanes (r1-r4); mmB q = 8 s0 vs 66 (recorded)
# --------------------------------------------------------------------------- #

def control_check(rtol: float = 1e-9, strict: bool = True) -> dict:
    csv66 = pd.read_csv(os.path.join(em.HERE, "emulator_E_multi_committed.csv"))
    out = {"rtol": rtol, "lanes": [], "pass": True}
    for variant in TRUTHS:
        for seed in SEEDS:
            p = lane_json_path(variant, 8, seed)
            if not os.path.isfile(p):
                continue
            d = json.load(open(p))
            ref_p = os.path.join(em.RUNS, "multi", f"EMU_multi_{variant}_s0_s{seed}.json")
            if not os.path.isfile(ref_p):
                continue
            ref = json.load(open(ref_p))
            row = {"variant": variant, "seed": seed, "rounds_compared": 0, "max_rel_hv_true": 0.0, "max_rel_hv_obs": 0.0,
                   "max_abs_u": 0.0, "max_rel_frac_csv": 0.0, "ok": True}
            for r in d["rounds"]:
                k = r["round"]
                if k < 1 or k > 4 or "hv" not in r:
                    continue
                rr = [x for x in ref["rounds"] if x["round"] == k and "hv" in x][0]
                row["rounds_compared"] += 1
                row["max_rel_hv_true"] = max(row["max_rel_hv_true"], abs(r["hv_true_f"] - rr["hv_true_f"]) / rr["hv_true_f"])
                row["max_rel_hv_obs"] = max(row["max_rel_hv_obs"], abs(r["hv"] - rr["hv"]) / rr["hv"])
                du = np.abs(np.asarray(d["designs_u"][str(k)]) - np.asarray(ref["designs_u"][str(k)])).max()
                row["max_abs_u"] = max(row["max_abs_u"], float(du))
                if variant == "committed":
                    c = csv66[(csv66.variant == "committed") & (csv66.scenario == "s0") & (csv66.seed_id == seed) & (csv66["round"] == k)]
                    assert len(c) == 1
                    fr = float(c["hv_true_frac_best"].iloc[0])
                    row["max_rel_frac_csv"] = max(row["max_rel_frac_csv"], abs(r["hv_true_frac"] - fr) / fr)
            row["ok"] = bool(row["rounds_compared"] == 4 and row["max_rel_hv_true"] <= rtol and row["max_rel_hv_obs"] <= rtol
                             and row["max_abs_u"] <= 1e-9 and row["max_rel_frac_csv"] <= 1e-9)
            out["lanes"].append(row)
            if variant == "committed":
                out["pass"] &= row["ok"]
    n_c = sum(1 for r in out["lanes"] if r["variant"] == "committed")
    out["n_committed_lanes"] = n_c
    out["pass"] = bool(out["pass"] and n_c == len(SEEDS))
    os.makedirs(RUNS, exist_ok=True)
    with open(CONTROL_JSON, "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    for r in out["lanes"]:
        print(f"control {r['variant']} q8 s{r['seed']}: rounds {r['rounds_compared']} max rel HV true {r['max_rel_hv_true']:.2e} "
              f"obs {r['max_rel_hv_obs']:.2e} |du| {r['max_abs_u']:.1e} csv frac {r['max_rel_frac_csv']:.2e} -> {'OK' if r['ok'] else 'MISMATCH'}")
    print(f"control PASS = {out['pass']} ({n_c}/5 committed lanes)")
    if strict:
        assert out["pass"], "q = 8 cap 6 committed control does not reproduce 66's s0 lanes"
    return out


# --------------------------------------------------------------------------- #
# §9.6 matched-budget baselines at 48 designs (true-f HV fraction at n = 0, 4, ..., 48)
# --------------------------------------------------------------------------- #

def baselines(variant: str, log=print) -> dict:
    em.bo_setup(variant)
    emu = em.load_emulator()
    X = extras(variant)
    hb = float(X["best_known"]["hv_best_known"])
    R = emu["R"]
    F0 = np.asarray(emu["P"]["start_set"]["f"], float)
    U_pf = np.asarray(X["r0_plugin"][variant]["plugin_front_u"], float)
    rng = np.random.default_rng(BASE_SEED)
    out = {"label": LABEL, "variant": variant, "truth": em.VARIANTS[variant]["truth"], "hv_best_known": hb, "grid": list(BASE_GRID),
           "seed": BASE_SEED, "n_rep": N_REP, "n_plugin_front": int(len(U_pf)), "baselines": {}}
    for name in ("uniform", "vertices", "plugin_random"):
        H = np.empty((N_REP, len(BASE_GRID)))
        for r in range(N_REP):
            if name == "uniform":
                U = rng.uniform(size=(BUDGET, 6))
            elif name == "vertices":
                U = em.VERTICES[rng.choice(64, size=BUDGET, replace=False)]
            else:
                U = U_pf[rng.choice(len(U_pf), size=min(BUDGET, len(U_pf)), replace=False)]
            H[r] = hv_frac_prefix(F0, em.true_f(U), R, hb)
        out["baselines"][name] = {"n_rep": N_REP, "p5": np.percentile(H, 5, 0).tolist(), "p50": np.percentile(H, 50, 0).tolist(),
                                  "p95": np.percentile(H, 95, 0).tolist(), "mean": H.mean(0).tolist(), "max": H.max(0).tolist()}
        log(f"[baseline {variant}] {name}: HV frac at 16/32/48 p50 "
            f"{[round(out['baselines'][name]['p50'][BASE_GRID.index(n)], 3) for n in BUDGETS_REPORT]}")
    idx = np.unique(np.round(np.linspace(0, len(U_pf) - 1, BUDGET)).astype(int))
    assert len(idx) == BUDGET, (len(idx), len(U_pf))
    Ud = U_pf[idx][spread_order(BUDGET)]
    h = hv_frac_prefix(F0, em.true_f(Ud), R, hb)
    out["baselines"]["plugin_spread"] = {"n_rep": 1, "p5": h.tolist(), "p50": h.tolist(), "p95": h.tolist(), "mean": h.tolist(),
                                         "max": h.tolist(), "designs_u": Ud.tolist()}
    out["rule"] = (f"matched budget on the {out['truth']} truth: same 48 starts (true f); uniform = i.i.d. u; vertices = 48 of the 64 "
                   f"box vertices without replacement; plugin_random = 48 random designs of the r0 plug-in front ({len(U_pf)} designs, "
                   f"EMU_extras_{variant}.json); plugin_spread = 48 designs at quantiles of the plug-in front in an order whose every "
                   f"prefix spans the front (van der Corput; 1 replicate, no exploration); HV fraction of the frozen best-known front "
                   f"at n = 0, 4, ..., 48 new designs; {N_REP} replicates, default_rng({BASE_SEED})")
    log(f"[baseline {variant}] plugin_spread at 16/32/48: {[round(h[BASE_GRID.index(n)], 3) for n in BUDGETS_REPORT]}")
    os.makedirs(RUNS, exist_ok=True)
    with open(os.path.join(RUNS, f"BS_baselines_{variant}.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    return out


# --------------------------------------------------------------------------- #
# collect: lanes csv, summary csv, tau csv, calibration csv, baselines csv, queue csv
# --------------------------------------------------------------------------- #

def _lanes() -> list[dict]:
    ds = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(RUNS, "BS_*_q*_s*.json")))]
    assert ds, "no lane json under runs_compact/"
    return ds


def collect(log=print) -> pd.DataFrame:
    rows = []
    for d in _lanes():
        base = {"label": LABEL, "variant": d["variant"], "truth": d["truth"], "bo_fit": d["bo_fit"], "q": d["q"],
                "hard_cap": d["hard_cap"], "seed_id": d["seed_id"], "tau_res": d["tau_res"]["tau_res"],
                "budget_cap_only": d["tau_exact"]["budget_cap_only"], "hv_best_known": d["hv_best_known"],
                "c2_threshold_q": d["c2_threshold_q"], "c3_threshold_q": d["c3_threshold_q"],
                "cov_band_lo": d["cov_band_5_95"][0], "cov_band_hi": d["cov_band_5_95"][1],
                "ended_at_budget": d["ended_at_budget"], "completed_rounds": d["completed_rounds"]}
        for r in d["rounds"]:
            row = {**base, "round": r["round"], "n_new": r.get("n_new", 0)}
            if "hv" not in r:
                row.update({"propose_refused": r.get("propose_refused"), "propose_s": r.get("propose_s"),
                            "refused_re_proposed_slots": json.dumps((r.get("refusal_detail") or {}).get("re_proposed_slots")),
                            "refused_duplicate_slots": json.dumps((r.get("refusal_detail") or {}).get("duplicate_slots"))})
                rows.append(row)
                continue
            row.update({"n": r["n"], "hv": r["hv"], "hv_true_f": r["hv_true_f"], "hv_true_frac": r["hv_true_frac"],
                        "regret_pm_opt_V1_B": r.get("regret_pm_opt_V1_B"), "pm_s": r.get("pm_s"), "wall_s": r.get("wall_s")})
            if r["round"] == 0:
                rows.append(row)
                continue
            dv = r["diversity"]
            row.update({"gain_true": r["gain_true"], "gain_true_frac": r["gain_true_frac"],
                        "gain_true_frac_per_design": r["gain_true_frac_per_design"], "gain_obs": r["gain_obs"],
                        "gain_obs_over_tau_res": r["gain_obs_over_tau_res"], "two_strike_fires_here": r["two_strike_fires_here"],
                        "n_hv": r["n_hv"], "n_unique": dv["n_unique"], "unique_frac": dv["unique_frac"],
                        "min_pairwise_u": dv["min_pairwise_u"], "min_dist_to_evaluated_u": dv["min_dist_to_evaluated_u"],
                        "frac_exact_vertex": dv["frac_exact_vertex"], "replicate_collapse": dv["replicate_collapse"],
                        "C1_ok": r["C1_ok"], "C2_ledger_q8_const": r["C2_ledger"], "C3_ledger_q8_const": r["C3_ledger"],
                        "C2_qscaled_any": any(r["calibration"][o]["C2_qscaled"] for o in em.SEATED),
                        "C3_qscaled_any": any(r["calibration"][o]["C3_qscaled"] for o in em.SEATED),
                        "propose_s": r["propose_s"], "qnehvi_s": r["qnehvi_s"], "grade_s": r["grade_s"],
                        "propose_warnings": sum((r.get("propose_warnings") or {}).values()),
                        "bound_snaps_to_0": (r.get("bound_snaps") or {}).get("to_0"),
                        "bound_snaps_to_1": (r.get("bound_snaps") or {}).get("to_1"), "halt": r["halt"]})
            for o in em.SEATED:
                c = r["calibration"][o]
                row.update({f"{o}_cov95": c["cov95"], f"{o}_cov95_over_q": c["cov95_over_q"], f"{o}_in_band": c["in_band"],
                            f"{o}_rms_z": c["rms_z"], f"{o}_n_abs_z_gt3": c["n_abs_z_gt3"], f"{o}_C2_qscaled": c["C2_qscaled"],
                            f"{o}_C3_qscaled": c["C3_qscaled"], f"{o}_noise_raw_pre": (r.get("noise_raw") or {}).get(o),
                            f"{o}_v2_converged": ((r.get("fit_info") or {}).get(o) or {}).get("converged")})
            rows.append(row)
    df = pd.DataFrame(rows).sort_values(["variant", "q", "seed_id", "round"]).reset_index(drop=True)
    df.to_csv(LANES_CSV, index=False, float_format="%.12g")
    log(f"[collect] {len(df)} lane rows -> {os.path.relpath(LANES_CSV, ERCOT)}")
    summary(df, log)
    tau_table(df, log)
    calib_table(log)
    baselines_table(log)
    queue_table(df, log)
    return df


def _frac_at(df, variant, q, n_new):
    """HV fraction per seed at n_new new designs (exact round only); NaN when the q grid does not land there."""
    k = round_at_budget(q, n_new)
    g = df[(df.variant == variant) & (df.q == q) & (df["round"] == k) & df["hv"].notna()] if k else df.iloc[0:0]
    s = pd.Series(np.nan, index=list(SEEDS), dtype=float)
    for _, r in g.iterrows():
        s[int(r["seed_id"])] = float(r["hv_true_frac"])
    return s


def _paired(df, variant, q, n_new, col="hv_true_frac"):
    a, b = _frac_at(df, variant, q, n_new), _frac_at(df, variant, Q_REF, n_new)
    d = (a - b).dropna()
    if len(d) == 0:
        return {"mean": np.nan, "min": np.nan, "max": np.nan, "n_pos": np.nan, "n": 0}
    return {"mean": float(d.mean()), "min": float(d.min()), "max": float(d.max()), "n_pos": int((d > 0).sum()), "n": int(len(d))}


def summary(df: pd.DataFrame, log=print) -> pd.DataFrame:
    rows = []
    for variant in TRUTHS:
        for q in QS:
            g = df[(df.variant == variant) & (df.q == q)]
            if len(g) == 0:
                continue
            g1 = g[(g["round"] == 1) & g["hv"].notna()]
            gr = g[(g["round"] >= 1) & g["hv"].notna()]
            lanes = g.drop_duplicates(["seed_id"])
            r1_gain = g1.set_index("seed_id")["gain_true_frac"].reindex(list(SEEDS))
            r1_ref = df[(df.variant == variant) & (df.q == Q_REF) & (df["round"] == 1) & df["hv"].notna()].set_index("seed_id")["gain_true_frac"].reindex(list(SEEDS))
            d1 = (r1_gain - r1_ref).dropna()
            d48 = _paired(df, variant, q, BUDGET)
            d16 = _paired(df, variant, q, 16)
            f48 = _frac_at(df, variant, q, BUDGET)
            f16 = _frac_at(df, variant, q, 16)
            f12 = _frac_at(df, variant, q, 12) if q == 12 else pd.Series(np.nan, index=list(SEEDS))
            f24 = _frac_at(df, variant, q, 24)
            f32 = _frac_at(df, variant, q, 32)
            tol = TOL_NOT_WORSE[variant]
            row = {"label": LABEL, "variant": variant, "truth": em.VARIANTS[variant]["truth"], "q": q, "rounds": BUDGET // q,
                   "n_lanes": int(lanes["seed_id"].nunique()), "lanes_at_budget": int(lanes["ended_at_budget"].sum()),
                   "lanes_refused": int((~lanes["ended_at_budget"]).sum()),
                   "r1_hv_frac_mean": float(g1["hv_true_frac"].mean()), "r1_hv_frac_min": float(g1["hv_true_frac"].min()),
                   "r1_hv_frac_max": float(g1["hv_true_frac"].max()),
                   "r1_gain_frac_mean": float(r1_gain.mean()), "r1_gain_frac_per_design_mean": float(r1_gain.mean() / q),
                   "r1_gain_frac_per_design_min": float(r1_gain.min() / q), "r1_gain_frac_per_design_max": float(r1_gain.max() / q),
                   "r1_delta_vs_q8_mean": float(d1.mean()) if len(d1) else np.nan, "r1_delta_vs_q8_min": float(d1.min()) if len(d1) else np.nan,
                   "r1_delta_vs_q8_max": float(d1.max()) if len(d1) else np.nan, "r1_delta_vs_q8_n_pos": int((d1 > 0).sum()) if len(d1) else np.nan,
                   "r1_delta_vs_q8_n": int(len(d1)),
                   "b12_hv_frac_mean": float(f12.mean()), "b16_hv_frac_mean": float(f16.mean()), "b16_hv_frac_min": float(f16.min()),
                   "b16_hv_frac_max": float(f16.max()), "b16_delta_vs_q8_mean": d16["mean"], "b16_delta_vs_q8_n_pos": d16["n_pos"],
                   "b24_hv_frac_mean": float(f24.mean()), "b32_hv_frac_mean": float(f32.mean()),
                   "b48_hv_frac_mean": float(f48.mean()), "b48_hv_frac_min": float(f48.min()), "b48_hv_frac_max": float(f48.max()),
                   "b48_delta_vs_q8_mean": d48["mean"], "b48_delta_vs_q8_min": d48["min"], "b48_delta_vs_q8_max": d48["max"],
                   "b48_delta_vs_q8_n_pos": d48["n_pos"], "b48_delta_vs_q8_n": d48["n"],
                   "verdict_b48_not_worse": ("n/a" if q == Q_REF else ("yes" if d48["mean"] >= tol else "no")),
                   "verdict_b48_better": ("n/a" if q == Q_REF else ("yes" if (d48["mean"] > 0 and d48["n_pos"] >= 4) else "no")),
                   "verdict_r1_not_worse": ("n/a" if q == Q_REF else ("yes" if (len(d1) and d1.mean() >= tol) else "no")),
                   "within_0.01_of_q8_at_48": ("n/a" if q == Q_REF else ("yes" if abs(d48["mean"]) <= 0.01 else "no")),
                   "unique_frac_mean": float(gr["unique_frac"].mean()), "unique_frac_min": float(gr["unique_frac"].min()),
                   "min_pairwise_u_median": float(gr["min_pairwise_u"].median()), "min_pairwise_u_min": float(gr["min_pairwise_u"].min()),
                   "min_dist_to_evaluated_u_min": float(gr["min_dist_to_evaluated_u"].min()),
                   "frac_exact_vertex_mean": float(gr["frac_exact_vertex"].mean()), "replicate_collapse_rounds": int(gr["replicate_collapse"].sum()),
                   "C2_ledger_q8_const_rounds": int(gr["C2_ledger_q8_const"].sum()), "C3_ledger_q8_const_rounds": int(gr["C3_ledger_q8_const"].sum()),
                   "C2_qscaled_rounds": int(gr["C2_qscaled_any"].sum()), "C3_qscaled_rounds": int(gr["C3_qscaled_any"].sum()),
                   "c2_threshold_q": int(g["c2_threshold_q"].iloc[0]) if pd.notna(g["c2_threshold_q"].iloc[0]) else -1,
                   "c3_threshold_q": int(g["c3_threshold_q"].iloc[0]),
                   "rounds_graded": int(len(gr)),
                   "V1_cov95_over_q_mean": float(gr["V1_cov95_over_q"].mean()), "E1_cov95_over_q_mean": float(gr["E1_cov95_over_q"].mean()),
                   "V1_cov95_min": int(gr["V1_cov95"].min()), "E1_cov95_min": int(gr["E1_cov95"].min()),
                   "E1_in_band_rounds": int(gr["E1_in_band"].sum()), "V1_in_band_rounds": int(gr["V1_in_band"].sum()),
                   "propose_s_mean": float(gr["propose_s"].mean()), "propose_s_max": float(gr["propose_s"].max()),
                   "qnehvi_s_mean": float(gr["qnehvi_s"].mean()),
                   "pm_opt_V1_regret_B_r0": float(g[g["round"] == 0]["regret_pm_opt_V1_B"].mean()),
                   "pm_opt_V1_regret_B_r1_mean": float(g1["regret_pm_opt_V1_B"].mean()),
                   "pm_opt_V1_regret_B_b48_mean": float(g[(g["round"] == BUDGET // q) & g["hv"].notna()]["regret_pm_opt_V1_B"].mean())}
            rows.append(row)
    s = pd.DataFrame(rows)
    s.to_csv(SUMMARY_CSV, index=False, float_format="%.8g")
    log(f"[summary] -> {os.path.relpath(SUMMARY_CSV, ERCOT)}")
    return s


def tau_table(df: pd.DataFrame, log=print) -> pd.DataFrame:
    rows = []
    for variant in TRUTHS:
        for q in QS:
            for seed in SEEDS:
                g = df[(df.variant == variant) & (df.q == q) & (df.seed_id == seed) & (df["round"] >= 1) & df["hv"].notna()].sort_values("round")
                if len(g) == 0:
                    continue
                tau = float(g["tau_res"].iloc[0])
                ff = two_strike_first_fire(g["gain_obs"].tolist(), tau)
                rows.append({"label": LABEL, "variant": variant, "q": q, "seed_id": seed, "tau_res": tau, "patience_evals": 2 * q,
                             "gain_over_tau_res_by_round": "/".join(f"{x:.1f}" for x in g["gain_obs_over_tau_res"]),
                             "min_gain_over_tau_res": float(g["gain_obs_over_tau_res"].min()),
                             "first_fire_round": ff, "first_fire_n_new": (q * ff) if ff else None,
                             "first_fire_n_total": (48 + q * ff) if ff else None, "report_only": True, "tau_exact": 0.0})
    t = pd.DataFrame(rows)
    t.to_csv(TAU_CSV, index=False, float_format="%.8g")
    log(f"[tau] -> {os.path.relpath(TAU_CSV, ERCOT)}")
    return t


def calib_table(log=print) -> pd.DataFrame:
    from scipy.stats import binom
    rows = []
    for q in QS:
        c2, c3 = c2_threshold(q), c3_threshold(q)
        lo, hi = cov_band(q)
        rows.append({"q": q, "C2_threshold_cov95_le": c2, "C2_false_alarm_at_threshold": float(binom.cdf(c2, q, 0.95)) if c2 is not None else np.nan,
                     "C2_false_alarm_q8_rule_cov_le_4": float(binom.cdf(4, q, 0.95)),
                     "C3_threshold_n3_ge": c3, "C3_false_alarm_at_threshold": float(binom.sf(c3 - 1, q, 0.0027)),
                     "C3_false_alarm_q8_rule_n3_ge_3": float(binom.sf(2, q, 0.0027)),
                     "cov95_band_5pct": lo, "cov95_band_95pct": hi, "cov95_expected": 0.95 * q})
    t = pd.DataFrame(rows)
    t.to_csv(CALIB_CSV, index=False, float_format="%.6g")
    log(f"[calibration thresholds] {t[['q', 'C2_threshold_cov95_le', 'C3_threshold_n3_ge']].to_dict('records')}")
    return t


def baselines_table(log=print) -> pd.DataFrame:
    rows = []
    for variant in TRUTHS:
        p = os.path.join(RUNS, f"BS_baselines_{variant}.json")
        if not os.path.isfile(p):
            continue
        b = json.load(open(p))
        for name, v in b["baselines"].items():
            for i, n in enumerate(b["grid"]):
                rows.append({"label": LABEL, "variant": variant, "baseline": name, "n_new": n, "n_rep": v["n_rep"], "p5": v["p5"][i],
                             "p50": v["p50"][i], "p95": v["p95"][i], "mean": v["mean"][i], "max": v["max"][i]})
    t = pd.DataFrame(rows)
    t.to_csv(BASELINES_CSV, index=False, float_format="%.8g")
    log(f"[baselines] {len(t)} rows -> {os.path.relpath(BASELINES_CSV, ERCOT)}")
    return t


def _hhmm(h: float) -> str:
    h = h % 24
    return f"{int(h):02d}:{int(round((h - int(h)) * 60)):02d}"


def queue_table(df: pd.DataFrame | None = None, log=print) -> pd.DataFrame:
    """§9.9 arithmetic from measured facts; no simulation. Tasks run in parallel; the round ends with its slowest task."""
    Q = QUEUE
    sub_h = int(Q["submit_hhmm"][:2]) + int(Q["submit_hhmm"][3:]) / 60
    rows = []
    for q in QS:
        p_fast = (1 - Q["p_slow"]) ** q
        land_fast = sub_h + Q["start_lag_h"] + Q["fast_wall_h"]
        land_slow = sub_h + Q["start_lag_h"] + Q["slow_wall_h"]
        row = {"q": q, "tasks_per_track": q, "slots_per_track": Q["slots_per_task"] * q, "tasks_two_tracks": Q["tracks"] * q,
               "slots_two_tracks": Q["tracks"] * Q["slots_per_task"] * q, "p_all_fast": p_fast,
               "round_wall_h_all_fast": Q["start_lag_h"] + Q["fast_wall_h"], "round_wall_h_any_slow": Q["start_lag_h"] + Q["slow_wall_h"],
               "landing_all_fast": _hhmm(land_fast), "landing_any_slow": _hhmm(land_slow),
               "landing_all_fast_next_day": land_fast >= 24, "landing_any_slow_next_day": land_slow >= 24,
               "coreh_per_round_fast": Q["fast_coreh_per_run"] * q, "coreh_per_round_slow": Q["slow_coreh_per_run"] * q,
               "coreh_per_round_expected": q * ((1 - Q["p_slow"]) * Q["fast_coreh_per_run"] + Q["p_slow"] * Q["slow_coreh_per_run"]),
               "rounds_per_24h_all_fast": int(24 // (Q["start_lag_h"] + Q["fast_wall_h"])),
               "rounds_per_24h_any_slow": int(24 // (Q["start_lag_h"] + Q["slow_wall_h"])),
               "rounds_per_5d_all_fast": int(120 // (Q["start_lag_h"] + Q["fast_wall_h"])),
               "rounds_per_5d_any_slow": int(120 // (Q["start_lag_h"] + Q["slow_wall_h"])),
               "at_observed_slot_ceiling": Q["tracks"] * Q["slots_per_task"] * q >= Q["observed_slot_ceiling"] - 2,
               # two-track totals before the first refit and their share of option C (160 runs: 3.4k core-h all fast, 7.2k all slow)
               "coreh_two_tracks_fast": Q["tracks"] * Q["fast_coreh_per_run"] * q,
               "coreh_two_tracks_slow": Q["tracks"] * Q["slow_coreh_per_run"] * q,
               "coreh_two_tracks_expected": Q["tracks"] * q * ((1 - Q["p_slow"]) * Q["fast_coreh_per_run"] + Q["p_slow"] * Q["slow_coreh_per_run"]),
               "option_C_coreh_fast": OPTION_C_RUNS * Q["fast_coreh_per_run"], "option_C_coreh_slow": OPTION_C_RUNS * Q["slow_coreh_per_run"],
               "share_option_C_lo_pct": 100 * Q["tracks"] * Q["fast_coreh_per_run"] * q / (OPTION_C_RUNS * Q["slow_coreh_per_run"]),
               "share_option_C_hi_pct": 100 * Q["tracks"] * Q["slow_coreh_per_run"] * q / (OPTION_C_RUNS * Q["fast_coreh_per_run"]),
               "p_all_fast_two_tracks": (1 - Q["p_slow"]) ** (Q["tracks"] * q),
               "late_task_lands_h_after_slot_frees_lo": Q["fast_wall_h"] - 0.2, "late_task_lands_h_after_slot_frees_hi": Q["slow_wall_h"],
               "late_task_lands_earliest": _hhmm(sub_h + Q["start_lag_h"] + Q["fast_wall_h"] + Q["fast_wall_h"] - 0.2),
               "late_task_lands_latest": _hhmm(sub_h + Q["start_lag_h"] + Q["slow_wall_h"] + Q["slow_wall_h"]),
               "rounds_per_night_in_practice": 1}
        if df is not None:
            for variant in TRUTHS:
                g1 = df[(df.variant == variant) & (df.q == q) & (df["round"] == 1) & df["hv"].notna()]
                gain = float(g1["gain_true_frac"].mean()) if len(g1) else np.nan
                row[f"r1_gain_frac_{variant}"] = gain
                row[f"coreh_per_0.01_hv_frac_r1_fast_{variant}"] = Q["fast_coreh_per_run"] * q / (gain / 0.01) if gain else np.nan
                row[f"coreh_per_0.01_hv_frac_r1_slow_{variant}"] = Q["slow_coreh_per_run"] * q / (gain / 0.01) if gain else np.nan
                gr = df[(df.variant == variant) & (df.q == q) & (df["round"] >= 1) & df["hv"].notna()]
                row[f"propose_s_mean_{variant}"] = float(gr["propose_s"].mean()) if len(gr) else np.nan
        rows.append(row)
    t = pd.DataFrame(rows)
    t.to_csv(QUEUE_CSV, index=False, float_format="%.6g")
    log(f"[queue] -> {os.path.relpath(QUEUE_CSV, ERCOT)}")
    return t


# --------------------------------------------------------------------------- #
# figures (assert-before-draw: every plotted value is recomputed from the wave files / baselines)
# --------------------------------------------------------------------------- #

def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 11, "font.weight": "bold", "axes.labelweight": "bold", "axes.titleweight": "bold",
                         "legend.title_fontsize": 9})
    return plt


def _bold(ax):
    ax.figure.canvas.draw()
    for t in ax.get_xticklabels() + ax.get_yticklabels():
        t.set_fontweight("bold")
    ax.grid(alpha=0.3)


def assert_before_draw(df: pd.DataFrame, log=print) -> int:
    """Recompute every plotted lane number from the wave files and the frozen truth; recompute the baselines."""
    n = 0
    for variant in TRUTHS:
        em.bo_setup(variant)
        emu = em.load_emulator()
        R = emu["R"]
        hb = float(extras(variant)["best_known"]["hv_best_known"])
        F0 = np.asarray(emu["P"]["start_set"]["f"], float)
        U0 = np.asarray(emu["P"]["start_set"]["U"], float)
        for q in QS:
            for seed in SEEDS:
                g = df[(df.variant == variant) & (df.q == q) & (df.seed_id == seed) & (df["round"] >= 1) & df["hv"].notna()].sort_values("round")
                Fa, Ua = [F0], [U0]
                for _, row in g.iterrows():
                    k = int(row["round"])
                    w = os.path.join(ROOT, "waves", f"methods_E_BS_{variant}_q{q}_s{seed}_r{k}")
                    dm = pd.read_csv(os.path.join(w, "design_matrix.csv"), float_precision="round_trip").sort_values("index")
                    U = dm[[c for c in dm.columns if c.startswith("u_")]].to_numpy(float)
                    assert len(U) == q and not np.any((U > 0) & (U < 1e-9)), (w, "shape / near-zero site")
                    dv = diversity(U, np.vstack(Ua))
                    assert dv["n_unique"] == int(row["n_unique"]), (w, dv["n_unique"], row["n_unique"])
                    assert abs(dv["min_pairwise_u"] - float(row["min_pairwise_u"])) <= 1e-9, (w, dv["min_pairwise_u"])      # csv %.12g
                    assert abs(dv["min_dist_to_evaluated_u"] - float(row["min_dist_to_evaluated_u"])) <= 1e-9, (w,)
                    assert abs(dv["frac_exact_vertex"] - float(row["frac_exact_vertex"])) <= 1e-9, (w,)
                    Fa.append(em.true_f(U)); Ua.append(U)
                    hvt = em.hv2d(np.vstack(Fa), R)
                    assert abs(hvt / hb - float(row["hv_true_frac"])) <= 1e-8, (w, hvt / hb, row["hv_true_frac"])
                    cal = calib_from_files(w)
                    for o in em.SEATED:
                        assert cal[o]["cov95"] == int(row[f"{o}_cov95"]) and cal[o]["n_abs_z_gt3"] == int(row[f"{o}_n_abs_z_gt3"]), (w, o)
                    n += 1
        b = json.load(open(os.path.join(RUNS, f"BS_baselines_{variant}.json")))
        assert abs(b["hv_best_known"] - hb) <= 1e-9 * hb
        b2 = baselines(variant, log=lambda *a, **k: None)      # same seed -> same quantiles
        for name in b["baselines"]:
            for key in ("p5", "p50", "p95"):
                assert np.allclose(b["baselines"][name][key], b2["baselines"][name][key], rtol=0, atol=1e-12), (variant, name, key)
            n += 1
    log(f"assert-before-draw: {n} lane rounds / baseline sets recomputed from the wave files == CSV")
    return n


def figs(log=print) -> list[str]:
    plt = _plt()
    df = pd.read_csv(LANES_CSV)
    s = pd.read_csv(SUMMARY_CSV)
    assert_before_draw(df, log)
    os.makedirs(FIGS, exist_ok=True)
    out = []
    cols = {4: "C0", 8: "C1", 12: "C2", 16: "C3"}
    for variant in TRUTHS:
        b = json.load(open(os.path.join(RUNS, f"BS_baselines_{variant}.json")))
        grid = b["grid"]
        fig, axes = plt.subplots(2, 2, figsize=(15, 10.5))
        # (a) HV fraction vs evaluations
        ax = axes[0, 0]
        for name, col, lab in (("uniform", "0.6", "i.i.d. uniform 5–95 %"), ("vertices", "C4", "random box vertices 5–95 %"),
                               ("plugin_random", "C5", "r0 plug-in front, random 5–95 %")):
            ax.fill_between(grid, b["baselines"][name]["p5"], b["baselines"][name]["p95"], color=col, alpha=0.25, label=f"{lab} (1000 reps)")
        ax.plot(grid, b["baselines"]["plugin_spread"]["p50"], color="k", lw=1.6, ls="-.", marker="D", ms=3, label="r0 plug-in front, spread (no exploration)")
        for q in QS:
            g = df[(df.variant == variant) & (df.q == q) & df["hv"].notna()]
            piv = g.pivot_table(index="n_new", columns="seed_id", values="hv_true_frac")
            assert len(piv) >= 1 and piv.notna().sum(1).min() >= 1
            ax.fill_between(piv.index, piv.min(1), piv.max(1), color=cols[q], alpha=0.18)
            ax.plot(piv.index, piv.mean(1), color=cols[q], lw=2, marker="o", ms=4, label=f"qNEHVI q = {q} (mean, 5-lane band; {BUDGET // q} rounds)")
        ax.set_xlabel("New evaluations (after 48 starts)")
        ax.set_ylabel("True-f HV / HV(best-known front)")
        ax.set_title(f"(a) HV fraction vs evaluations — {variant} truth")
        ax.set_xticks(list(range(0, BUDGET + 1, 8)))
        ax.legend(fontsize=7.5, loc="lower right")
        _bold(ax)
        # (b) HV reached vs q at one round and at 16 new runs
        ax = axes[0, 1]
        r0 = float(df[(df.variant == variant) & (df["round"] == 0)]["hv_true_frac"].iloc[0])
        for q in QS:
            g1 = df[(df.variant == variant) & (df.q == q) & (df["round"] == 1) & df["hv"].notna()]
            ax.scatter([q - 0.25] * len(g1), g1["hv_true_frac"], color=cols[q], s=28, zorder=4)
            ax.plot([q - 0.25], [g1["hv_true_frac"].mean()], marker="_", ms=22, mew=3, color=cols[q], zorder=5)
            k16 = round_at_budget(q, 16)
            if k16:
                g16 = df[(df.variant == variant) & (df.q == q) & (df["round"] == k16) & df["hv"].notna()]
                ax.scatter([q + 0.25] * len(g16), g16["hv_true_frac"], color=cols[q], s=36, marker="s", facecolors="none", zorder=4)
                ax.plot([q + 0.25], [g16["hv_true_frac"].mean()], marker="_", ms=22, mew=3, color=cols[q], zorder=5)
            else:
                for nn, mk in ((12, "^"), (24, "v")):
                    gg = df[(df.variant == variant) & (df.q == q) & (df["round"] == round_at_budget(q, nn)) & df["hv"].notna()]
                    ax.scatter([q + 0.25] * len(gg), gg["hv_true_frac"], color=cols[q], s=36, marker=mk, facecolors="none", zorder=4)
        ax.scatter([], [], color="k", s=28, label="one round (n = q): lane dots, bar = mean")
        ax.scatter([], [], color="k", s=36, marker="s", facecolors="none", label="16 new runs (q = 4 x 4, 8 x 2, 16 x 1)")
        ax.scatter([], [], color="k", s=36, marker="^", facecolors="none", label="q = 12 at 12 new runs")
        ax.scatter([], [], color="k", s=36, marker="v", facecolors="none", label="q = 12 at 24 new runs")
        ax.axhline(r0, color="0.4", ls=":", lw=1.4, label=f"r0 (48 starts): {r0:.3f}")
        ps = b["baselines"]["plugin_spread"]["p50"]
        ax.plot(list(QS), [ps[grid.index(q)] for q in QS], color="k", ls="-.", lw=1.4, marker="D", ms=3, label="plug-in spread at n = q")
        ax.axhline(ps[grid.index(16)], color="k", ls="--", lw=1.2, label=f"plug-in spread at n = 16: {ps[grid.index(16)]:.3f}")
        ax.set_xticks(list(QS))
        ax.set_xlabel("Batch size q")
        ax.set_ylabel("True-f HV / HV(best-known front)")
        ax.set_title("(b) HV reached vs q: one round and 16 new runs")
        ax.legend(fontsize=7.5, loc="lower right")
        _bold(ax)
        # (c) diversity
        ax = axes[1, 0]
        gr = df[(df.variant == variant) & (df["round"] >= 1) & df["hv"].notna()]
        data = [gr[gr.q == q]["min_pairwise_u"].to_numpy(float) for q in QS]
        assert all(len(x) > 0 and np.all(x > 0) for x in data)
        bp = ax.boxplot(data, positions=list(QS), widths=1.6, patch_artist=True, showfliers=True)
        for patch, q in zip(bp["boxes"], QS):
            patch.set_facecolor(cols[q]); patch.set_alpha(0.45)
        ax.axhline(MIN_PAIR_COLLAPSE, color="C3", ls="--", lw=1.2, label="collapse threshold 1e-6")
        ax.set_yscale("log")
        ax.set_xticks(list(QS))
        ax.set_xlabel("Batch size q")
        ax.set_ylabel("Min pairwise distance in the batch (u)")
        ax2 = ax.twinx()
        uf = [float(gr[gr.q == q]["unique_frac"].mean()) for q in QS]
        ufm = [float(gr[gr.q == q]["unique_frac"].min()) for q in QS]
        ax2.plot(list(QS), uf, color="k", marker="o", ms=6, lw=1.4, label="unique / q, mean over rounds x lanes")
        ax2.plot(list(QS), ufm, color="k", marker="v", ms=6, lw=0, label="unique / q, min")
        ax2.axhline(UNIQUE_COLLAPSE, color="C3", ls=":", lw=1.2, label="collapse threshold 0.75")
        ax2.set_ylim(0.5, 1.05)
        ax2.set_ylabel("Unique designs / q")
        ax.set_xticks(list(QS))
        ax.set_xticklabels([str(q) for q in QS])
        for t in ax2.get_yticklabels():
            t.set_fontweight("bold")
        h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
        ax.legend(h1 + h2, l1 + l2, fontsize=7.5, loc="lower left")
        ax.set_title("(c) Batch diversity vs q (all rounds, 5 lanes)")
        _bold(ax)
        # (d) cov95 / q per objective
        ax = axes[1, 1]
        for j, (o, off, col) in enumerate((("V1", -0.6, "C0"), ("E1", 0.6, "C1"))):
            data = [gr[gr.q == q][f"{o}_cov95_over_q"].to_numpy(float) for q in QS]
            assert all(len(x) > 0 for x in data)
            bp = ax.boxplot(data, positions=[q + off for q in QS], widths=1.0, patch_artist=True, showfliers=True)
            for patch in bp["boxes"]:
                patch.set_facecolor(col); patch.set_alpha(0.45)
            ax.scatter([], [], color=col, s=40, marker="s", label=f"{o} cov95 / q (box over rounds x lanes)")
        for q in QS:
            lo, hi = cov_band(q)
            ax.plot([q - 1.3, q + 1.3], [lo / q, lo / q], color="C3", lw=1.4)
            ax.plot([q - 1.3, q + 1.3], [hi / q, hi / q], color="C3", lw=1.4)
            c2 = c2_threshold(q)
            if c2 is not None:
                ax.plot([q - 1.3, q + 1.3], [c2 / q, c2 / q], color="k", lw=1.2, ls="--")
        ax.plot([], [], color="C3", lw=1.4, label="Binomial(q, 0.95) 5–95 % band")
        ax.plot([], [], color="k", lw=1.2, ls="--", label="q-scaled C2 threshold (cov95 <= c_q)")
        ax.axhline(0.95, color="0.4", ls=":", lw=1.2, label="nominal 0.95")
        ax.set_xticks(list(QS))
        ax.set_xticklabels([str(q) for q in QS])
        ax.set_xlim(1.5, 18.5)
        ax.set_ylim(-0.05, 1.08)
        ax.set_xlabel("Batch size q")
        ax.set_ylabel("Covered at 95 % / q")
        ax.set_title("(d) Calibration per objective vs q")
        ax.legend(fontsize=7.5, loc="lower left")
        _bold(ax)
        fig.suptitle(f"EMULATOR — batch-size study, {variant} truth (truth = {em.VARIANTS[variant]['truth']}, BO GP = house V1 / v2 E1); "
                     f"48 new designs per lane, 5 lanes per q", fontweight="bold", fontsize=12)
        fig.tight_layout()
        p = os.path.join(FIGS, f"fig_batch_size_{variant}.png")
        fig.savefig(p, dpi=150, bbox_inches="tight")
        plt.close(fig)
        out.append(p)
        log(f"[figs] {os.path.relpath(p, ERCOT)}")
    return out


# --------------------------------------------------------------------------- #
# report (every number is read from the csv / json files)
# --------------------------------------------------------------------------- #

def report(recommend_q: int = 16, log=print) -> str:
    from report_batch_size_E import write_report
    p = write_report(recommend_q)
    log(f"[report] {os.path.relpath(p, ERCOT)}")
    return p


# --------------------------------------------------------------------------- #

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--truth", choices=list(TRUTHS))
    ap.add_argument("--q", type=int, choices=list(QS))
    ap.add_argument("--seeds", default=",".join(map(str, SEEDS)))
    ap.add_argument("--control-check", action="store_true")
    ap.add_argument("--baselines", action="store_true")
    ap.add_argument("--collect", action="store_true")
    ap.add_argument("--figs", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--recommend-q", type=int, default=12)      # strategy decision after two acceptance reviews (executor's first pick: 16)
    a = ap.parse_args(argv)
    if a.run:
        assert a.truth and a.q, "--run needs --truth and --q"
        for sd in [int(x) for x in a.seeds.split(",")]:
            run_lane(a.truth, a.q, sd)
    if a.control_check:
        control_check()
    if a.baselines:
        for v in TRUTHS:
            baselines(v)
    if a.collect:
        collect()
    if a.figs:
        figs()
    if a.report:
        report(a.recommend_q)
    return 0


if __name__ == "__main__":
    sys.exit(main())
