#!/usr/bin/env python3
"""Prompt 71 §2 (v1.1) — EMULATOR BO for track B = (E1, R4, N4) and the co-equal alternative B′ = (V1, E1, R4).

EMULATOR. MACHINERY CHECK on a GP-built truth, not a scientific result: nothing here enters a ledger, the plan or a
decision row. Every output is labelled EMULATOR and lives under analysis/rts_rule_E/ (emu_root/, runs_compact_B/,
figs/). PROVISIONAL: the track-B / B′ objective vectors are prompt 69's provisional vectors (Kay ratifies).

This file is a PARAMETRISED, M-GENERAL copy of analysis/emulator_E/emulator_E.py (prompt 66). It imports from
emulator_E only the pure helpers (GPMean, minimize_fn, sigma_c, calib, real_start_set, so_bo, pareto_mask, in_hull,
VERTICES) and re-implements fit_emulator, Observer, EmuLoader, write_emulated_wave, run_multi, the fronts, the
baselines, the knees and run_single for objectives = the track's vector. emulator_E.run_multi / fit_emulator are
never called (asserted). HV = common_E.hv_exact (bogp hypervolume_exact, any M).

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python
    $PY analysis/rts_rule_E/emulator_B.py all --track B        # fit-emulator, single (new objectives), multi (5 lanes), front, extras, collect, figs
    $PY analysis/rts_rule_E/emulator_B.py all --track Balt     # the same for B′ (files suffixed _Balt)
    (or the sub-commands one at a time: fit-emulator | single --obj --seed --method | multi --seeds | front | extras | collect | figs)

Emulator (66 §1, M-general). For each objective j of the track: f_j(u) = the posterior mean of the track's committed GP
(committed_configs_trackB{alt}.json: V1 / E1 = track A's commits copied verbatim, R4 / N4 by the prompt-71 §9.3 rule),
fitted by the SAME code path as prompts 54 / 66 on the 48 grading rows of n0_E (real loader), frozen into the float64
closed form of GPMean and checked against the fit's own predictive mean. y(u) = f(u) + eps, eps ~ N(0, Sigma_c,B)
(ercot_noise_seed_sigma_c.csv block of the track's objectives, LW-shrunk as stored; no further shrinkage), numpy
default_rng streams rooted at 6666. Guardrails / monitors: R1 = 0, R2 = 156.08 + chatter, N1_off = 30,750 + chatter;
N4 from track A's house N4 GP + chatter ONLY when N4 is not an objective. Start set = the same 48 designs with
emulated values f(u_i) + eps_i.
"""

from __future__ import annotations

import argparse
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
METHODS = os.path.join(ERCOT, "analysis", "methods_E")
EMU_DIR = os.path.join(ERCOT, "analysis", "emulator_E")
for p in (METHODS, EMU_DIR, ERCOT):
    if p not in sys.path:
        sys.path.insert(0, p)

import common_E as ce  # noqa: E402  (pins bo-gp-qparego first)
import emulator_E as em  # noqa: E402  (pure helpers only; see the guard below)
from emulator_E import GPMean, minimize_fn, sigma_c, calib, real_start_set, so_bo, pareto_mask, in_hull, VERTICES  # noqa: E402,F401

import torch  # noqa: E402

torch.set_num_threads(int(os.environ.get("EMU_THREADS", "2")))


def _forbidden(*a, **k):
    raise RuntimeError("prompt 71: emulator_E.run_multi / fit_emulator are never called from emulator_B")


em.run_multi = _forbidden
em.fit_emulator = _forbidden

LABEL = "EMULATOR"
PROV = "PROVISIONAL"
ROOT = os.path.join(HERE, "emu_root")              # lanes + waves of the 55 machinery (the emulator root)
RUNS = os.path.join(HERE, "runs_compact_B")
FIGS = os.path.join(HERE, "figs")
CONFIGS_A = os.path.join(ERCOT, "analysis", "ercot_gp", "committed_configs.json")
LANDING_R = os.path.join(ERCOT, "waves", "n0_E", "landing_R.json")
SIGMA_C_CSV = em.SIGMA_C_CSV
ARMS_E = os.path.join(METHODS, "arms_E.json")
POOL_B = os.path.join(ERCOT, "analysis", "pool", "pool_ed1b_v2.csv")
TRACKS = {
    "B": {"objectives": ["E1", "R4", "N4"], "ds": os.path.join(HERE, "design_space_E_trackB.json"),
          "configs": os.path.join(HERE, "committed_configs_trackB.json"), "sfx": "", "id": 1, "tag": "B",
          "new": ["R4", "N4"], "name": "track B = (E1, R4, N4) (prompt 69, PROVISIONAL)"},
    "Balt": {"objectives": ["V1", "E1", "R4"], "ds": os.path.join(HERE, "design_space_E_trackBalt.json"),
             "configs": os.path.join(HERE, "committed_configs_trackBalt.json"), "sfx": "_Balt", "id": 2, "tag": "Balt",
             "new": ["R4"], "name": "track B′ = (V1, E1, R4) (prompt 69 alternative 1, PROVISIONAL)"},
}
SITES = ["110", "140", "146", "163", "270", "274"]
UCOLS = [f"u_{s}" for s in SITES]
N_STAR = 48
EMU_SEED = 6666
R2_BASE, R2_FLAG = em.R2_BASE, em.R2_FLAG
N1OFF_BASE, N1OFF_FLAG_A = em.N1OFF_BASE, em.N1OFF_FLAG_A
SINGLE_SEED_BASE = em.SINGLE_SEED_BASE          # 20261007 + 100 * seed_id + k
SO = dict(em.SO)                                 # q 8, 4 rounds, 20 restarts, 512 raw, 128 MC, sequential
SEED_IDS_SINGLE = (0, 1, 2)
LANES = (0, 1, 2, 3, 4)
ROUNDS = (1, 2, 3, 4)
SCEN = "s0"                                      # clean lane only (prompt 71 §2)
FAMILY = {"single_R4": 11, "single_N4": 12, "single_V1": 15, "single_E1": 16, "multi": 13, "pool": 14}
B_A = dict(em.B)                                 # track A's rule-v2 bars for V1 / E1 (reported beside sigma_c)
N_REP, BASE_SEED = em.N_REP, em.BASE_SEED        # 1000 replicates, default_rng(20261166)
N_WEIGHTS = 49                                   # x {ws, cheb} = 98 scalarizations (66 §A.4 count, simplex weights)
GITIGNORE_LINE = "extracts/methods_E_*/**/*.csv.gz"
FORBIDDEN = [os.path.join(ERCOT, d) for d in ("analysis/emulator_E", "analysis/ercot_gp", "analysis/methods_E", "waves")]
_EMU = {}


def now():
    return ce.now()


def out(path):
    ap = os.path.abspath(path)
    assert ap.startswith(HERE + os.sep), ap
    assert not any(ap.startswith(f + os.sep) for f in FORBIDDEN), ap
    assert "random_E" not in ap
    os.makedirs(os.path.dirname(ap), exist_ok=True)
    return ap


def params_path(track):
    return os.path.join(HERE, f"emulator_B_params{TRACKS[track]['sfx']}.json")


def runs_dir(track, kind):
    return os.path.join(RUNS, track, kind)


# --------------------------------------------------------------------------- #
# M-general helpers (tested in test_trackB.py)
# --------------------------------------------------------------------------- #

def nd_mask(Y):
    """Non-dominated mask (minimization), any M; a duplicate row keeps the first copy only."""
    Y = np.atleast_2d(np.asarray(Y, float))
    n = len(Y)
    keep = np.ones(n, bool)
    for i0 in range(0, n, 512):
        blk = Y[i0:i0 + 512]
        le = np.all(Y[None, :, :] <= blk[:, None, :], axis=-1)          # (b, n): row j <= row i everywhere
        lt = np.any(Y[None, :, :] < blk[:, None, :], axis=-1)
        dom = np.any(le & lt, axis=1)
        dup = le & np.all(Y[None, :, :] == blk[:, None, :], axis=-1)     # exact duplicates: keep the first index
        first_dup = np.array([np.argmax(dup[r]) < i0 + r for r in range(len(blk))])
        keep[i0:i0 + len(blk)] = ~dom & ~first_dup
    return keep


def hv(Y, R):
    """Exact HV (minimization) of the rows strictly below R; 0 when none."""
    Y = np.atleast_2d(np.asarray(Y, float))
    R = np.asarray(R, float)
    Y = Y[np.all(Y < R, axis=1)]
    if len(Y) == 0:
        return 0.0
    return ce.hv_exact(Y, R)


def simplex_weights(M, n=N_WEIGHTS, seed=71, lo=0.02):
    """n weight vectors on the simplex: a scrambled Sobol in [0,1]^(M-1) mapped by the sorted-uniform (spacings)
    construction (uniform on the simplex), then the affine map w = lo + (1 - M lo) d so every coordinate is >= lo and
    the sum stays 1. M = 2 gives the deterministic linspace(0.02, 0.98, n) of prompt 66."""
    if M == 2:
        w = np.linspace(lo, 1 - lo, n)
        return np.column_stack([w, 1 - w])
    from scipy.stats import qmc
    S = qmc.Sobol(M - 1, scramble=True, seed=seed).random(n)
    S = np.sort(S, axis=1)
    D = np.diff(np.hstack([np.zeros((n, 1)), S, np.ones((n, 1))]), axis=1)      # uniform on the simplex
    W = lo + (1.0 - M * lo) * D
    assert W.shape == (n, M) and np.allclose(W.sum(1), 1) and np.all(W >= lo - 1e-12)
    return W


def scalarized_optima(fns, M, lo, span, seed_off=0, n_sobol=2 ** 12, n_starts=8):
    """98 L-BFGS-B scalarizations (weighted sum and augmented Chebyshev rho 0.01) of the range-normalised objectives
    (fns = list of differentiable torch functions). Returns the (98, 6) designs."""
    W = simplex_weights(M)
    lo_t = torch.tensor(np.asarray(lo, float), dtype=torch.float64)
    sp_t = torch.tensor(np.asarray(span, float), dtype=torch.float64)
    us = []
    for i, w in enumerate(W):
        wt = torch.tensor(w, dtype=torch.float64)
        for kind in ("ws", "cheb"):
            def g(u, wt=wt, kind=kind):
                a = torch.stack([(fn(u) - lo_t[j]) / sp_t[j] for j, fn in enumerate(fns)], dim=-1)   # (n, M)
                if kind == "ws":
                    return (a * wt).sum(-1)
                return (a * wt).max(-1).values + 0.01 * a.sum(-1)
            u_, _, _ = minimize_fn(g, 6, seed=int(w[0] * 1000) + 13 * i + seed_off, n_sobol=n_sobol, n_starts=n_starts)
            us.append(u_)
    return np.asarray(us)


def normalize_front(F):
    F = np.asarray(F, float)
    lo, hi = F.min(0), F.max(0)
    assert np.all(hi > lo), "degenerate front (zero range on an axis)"
    return (F - lo) / (hi - lo)


def knee_K2(F):
    """M-general K2: the point of the (clipped, non-dominated) front closest to the normalised utopia (0, ..., 0)."""
    X = normalize_front(F)
    d = np.sqrt((X ** 2).sum(1))
    return int(np.argmin(d)), d


def farthest_point_subset(X, m, start=None):
    """Greedy maximin (farthest-point) selection of m rows of X (normalised objective space); deterministic."""
    X = np.asarray(X, float)
    n = len(X)
    m = min(m, n)
    sel = [int(start) if start is not None else int(np.argmin(np.sqrt((X ** 2).sum(1))))]
    d = np.sqrt(((X - X[sel[0]]) ** 2).sum(1))
    while len(sel) < m:
        i = int(np.argmax(d))
        sel.append(i)
        d = np.minimum(d, np.sqrt(((X - X[i]) ** 2).sum(1)))
    return np.asarray(sel)


# --------------------------------------------------------------------------- #
# the emulator: fit by 54's code path and freeze (M-general)
# --------------------------------------------------------------------------- #

def track_rows(track):
    """The 48 start designs (the same rows, keys and U as prompt 66's real_start_set) with the TRACK's Y columns."""
    from analysis.ercot_gp.ercot_gp_loader import load
    T = TRACKS[track]
    X, U, Ya, meta = real_start_set()                                       # 66's rows (A ids), sobol order
    keys = list(map(str, U.index))
    ids = list(dict.fromkeys(T["objectives"] + ["V1", "E1", "N4", "N1"]))
    _, U2, Y2, m2 = load(["n0_E"], ids, T["ds"])
    assert "random_E" not in " ".join(map(str, m2["wave"].unique()))
    Y2, U2 = Y2.loc[keys], U2.loc[keys]
    assert np.allclose(U2.to_numpy(float), U.to_numpy(float), atol=1e-12)
    for o in ("V1", "E1", "N4", "N1"):
        assert np.allclose(Y2[o].to_numpy(float), Ya[o].to_numpy(float), rtol=1e-12), o
    return U.to_numpy(float), Y2, keys


def _fit_committed(Un, y, c):
    """Refit one committed entry by its fit definition (54's code paths)."""
    from analysis.ercot_gp import ercot_gp_status as S
    from analysis.ercot_gp.ercot_gp_partb import FitV2
    cfg = tuple(c["cfg"])
    meas = bool(c.get("measured_floor_used", False))
    sig = float(c.get("sigma_c", 0.0))
    if str(c.get("fit_definition") or "house").startswith("v2"):
        gp = FitV2(Un, y, float(c["floor"]) if meas else 1e-9, cfg, sigma_c=sig, measured=meas)
        meta = {"fit_definition": "v2", "sigma_c": sig, "converged": bool(gp.converged), "mode_gap_nats": float(gp.mode_gap_nats),
                "gap_second_nats": float(gp.gap_second_nats), "n_within_tol": int(gp.n_within_tol), "measured_floor": meas}
    else:
        gp = S.fit(Un, y, S.Arm(c["arm"], cfg, "measured" if meas else "inferred"), sig)
        meta = {"fit_definition": "house", "sigma_c": sig, "measured_floor": meas}
    return gp, meta


def fit_emulator(track, write=True, log=print):
    from analysis.ercot_gp.ercot_gp_partb import hyper
    T = TRACKS[track]
    objs = T["objectives"]
    cc = json.load(open(T["configs"]))
    A = json.load(open(CONFIGS_A))
    assert cc["n_star"] == N_STAR and cc["objectives_seated"] == objs and cc["E-D7_decided"] is None
    Un, Y, keys = track_rows(track)
    mon_gp = [] if "N4" in objs else ["N4"]
    out_ = {"label": f"{LABEL} truth (prompt 71 §2, {T['name']}) — NOT data", "track": track, "objectives": {}, "seated": objs,
            "monitor_gp": mon_gp, "generated_utc": now(),
            "fit_code_path": "per committed fit_definition: house = ercot_gp_status.fit (D-1025 FlexGP, Adam 700, float32, "
                             "torch.manual_seed(0)); v2 = ercot_gp_partb.FitV2 (MAP, L-BFGS-B, 16 restarts, 24b priors)",
            "training": {"wave": "n0_E", "n": 48, "keys": keys, "loader": "analysis.ercot_gp.ercot_gp_loader.load (real, prompt 54)",
                         "design_space": os.path.relpath(T["ds"], ERCOT)},
            "configs_file": os.path.relpath(T["configs"], ERCOT), "configs_generated_utc": cc["generated_utc"], "n_star": N_STAR, "sites": SITES}
    from scipy.stats import qmc
    Uchk = qmc.Sobol(6, scramble=True, seed=66).random(1024)
    for o in objs + mon_gp:
        c = cc["objectives"][o] if o in objs else A["objectives"][o]
        y = Y[o].to_numpy(float)
        gp, fmeta = _fit_committed(Un, y, c)
        h = hyper(gp)
        cov = gp.model.covar_module
        p = GPMean.build(Un, y, cov.base_kernel.lengthscale.detach().double().numpy().reshape(-1),
                         float(cov.outputscale.detach().double()), float(gp.lik.noise.detach().double()),
                         float(gp.model.mean_module.constant.detach().double()), gp.mx, gp.sx, gp.my, gp.sy, tuple(c["cfg"]))
        f = GPMean(p)
        mu_fit, _ = gp.predict_t(Uchk)
        dev = np.abs(f(Uchk) - mu_fit)
        com = c["hyperparameters"]
        ls_c = np.asarray([com["lengthscales_u"][s] for s in SITES], float)
        rep = {"ls_u_max_rel_diff": float(np.max(np.abs(np.asarray(h["ls_u"]) / ls_c - 1))),
               "outputscale_rel_diff": float(abs(h["outputscale_sd_t"] / com["outputscale_sd_t"] - 1)),
               "noise_rel_diff": float(abs(h["noise_sd_raw"] / com["noise_sd_raw"] - 1))}
        tol = 1e-3
        assert max(rep.values()) <= tol, (o, rep)
        ustar, fstar, fsob = minimize_fn(f.torch, 6, seed=0)
        umax, fmax_neg, _ = minimize_fn(lambda u: -f.torch(u), 6, seed=1)
        unit = float(c["sigma_c"]) if o in T["new"] else float(B_A.get(o, c.get("B_j") or c["sigma_c"]))
        p.update({"objective": o, "role": "seated" if o in objs else "monitor", "arm": c["arm"], "fit": fmeta,
                  "hyperparameters": {"ls_u": dict(zip(SITES, h["ls_u"])), "outputscale_sd_t": h["outputscale_sd_t"],
                                      "noise_sd_raw": h["noise_sd_raw"], "mean_const_std": h["mean_const_std"], "noise_at_floor": h["noise_at_floor"]},
                  "committed_hyperparameters": com, "reproduces_committed": rep,
                  "closed_form_vs_fit_mean": {"n_check": 1024, "max_abs": float(dev.max()), "max_abs_over_sy": float(dev.max() / gp.sy)},
                  "f_star": fstar, "u_star": ustar.tolist(), "f_star_sobol_2^14": fsob, "f_max": -fmax_neg, "u_max": umax.tolist(),
                  "y_train_min": float(y.min()), "y_train_max": float(y.max()), "f_train_resid_rms": float(np.sqrt(np.mean((f(Un) - y) ** 2))),
                  "regret_unit": unit, "regret_unit_is": "sigma_c (committed, df 16)" if o in T["new"] else "B_j (track A rule-v2 bar)",
                  "B_j": c.get("B_j"), "sigma_c": float(c["sigma_c"]),
                  "nearest_start_to_u_star": float(np.sqrt(((Un - ustar) ** 2).sum(1)).min())})
        out_["objectives"][o] = p
        log(f"[emulator {track}] {o} {c['arm']} {fmeta['fit_definition']}: ls_u {np.round(h['ls_u'], 3).tolist()} os_sd {h['outputscale_sd_t']:.5g} "
            f"noise_sd {h['noise_sd_raw']:.5g}; reproduces committed {max(rep.values()):.1e}; closed form vs fit {dev.max():.3g}; "
            f"f* {fstar:.8g} at {np.round(ustar, 3).tolist()} (f_max {-fmax_neg:.8g})")
    S2 = sigma_c(objs)
    for o in objs:
        assert o in pd.read_csv(SIGMA_C_CSV, index_col=0).index, f"{o} has no Sigma_c entry"
    out_["sigma_c"] = {"ids": objs, "matrix": S2.tolist(), "sd": np.sqrt(np.diag(S2)).tolist(),
                       "corr": (S2 / np.sqrt(np.outer(np.diag(S2), np.diag(S2)))).tolist(), "source": os.path.relpath(SIGMA_C_CSV, ERCOT),
                       "note": "prompt-63 Seed chatter covariance (LW-shrunk as stored; none applied here), per run; emulator_E.sigma_c"}
    Sm = sigma_c(["N4", "R2", "N1"])
    out_["monitor_chatter"] = {"N4_sd": float(np.sqrt(Sm[0, 0])), "R2_sd": float(np.sqrt(Sm[1, 1])),
                               "N1_off_sd": float(np.sqrt(Sm[2, 2] + Sm[0, 0] - 2 * Sm[0, 2])),
                               "note": "independent monitor stream default_rng([6666, 99, family, seed_id, scenario, track]); N4 from A's house N4 GP + "
                                       "chatter only when N4 is not an objective; N1_off chatter sd = sd(eps_N1 - eps_N4)"}
    eps0 = np.random.default_rng(EMU_SEED).multivariate_normal(np.zeros(len(objs)), S2, size=N_STAR, method="svd")
    F0 = np.column_stack([GPMean(out_["objectives"][o])(Un) for o in objs])
    st = {"keys": keys, "U": Un.tolist(), "f": F0.tolist(), "eps": eps0.tolist(), "y_obs": (F0 + eps0).tolist(),
          "real_Y": Y[objs].to_numpy(float).tolist(), "note": "start-set observations = f(u_i) + eps_i, eps from default_rng(6666) (first draw, 48 x M)"}
    if mon_gp:
        st["f_N4"] = GPMean(out_["objectives"]["N4"])(Un).tolist()
    out_["start_set"] = st
    land = json.load(open(LANDING_R))
    assert land["identity"] == "v3"
    out_["R"] = {o: float(land["R"][o]) for o in objs}
    out_["pareto_fraction_starts"] = {"true_f": float(nd_mask(F0).mean()), "emulated_y": float(nd_mask(F0 + eps0).mean()),
                                      "real_Y": float(nd_mask(Y[objs].to_numpy(float)).mean())}
    if write:
        with open(out(params_path(track)), "w") as fh:
            json.dump(out_, fh, indent=1, default=float)
            fh.write("\n")
    return out_


def load_emulator(track):
    if track not in _EMU:
        P = json.load(open(params_path(track)))
        objs = P["seated"]
        _EMU[track] = {"P": P, "objs": objs, "f": {o: GPMean(P["objectives"][o]) for o in P["objectives"]},
                       "S2": np.asarray(P["sigma_c"]["matrix"], float), "mon": P["monitor_chatter"],
                       "R": np.asarray([P["R"][o] for o in objs], float), "mon_gp": P["monitor_gp"]}
    return _EMU[track]


def true_f(track, U):
    e = load_emulator(track)
    U = np.atleast_2d(np.asarray(U, float))
    return np.column_stack([e["f"][o](U) for o in e["objs"]])


class Observer:
    """Emulated observations along one experiment stream (common random numbers across methods sharing the key)."""

    def __init__(self, track, key):
        self.emu = load_emulator(track)
        self.track = track
        self.key = tuple(int(k) for k in key)
        self.rng = np.random.default_rng([EMU_SEED, *self.key])
        self.rng_mon = np.random.default_rng([EMU_SEED, 99, *self.key])

    def __call__(self, U):
        U = np.atleast_2d(np.asarray(U, float))
        e = self.emu
        F = np.column_stack([e["f"][o](U) for o in e["objs"]])
        eps = self.rng.multivariate_normal(np.zeros(F.shape[1]), e["S2"], size=len(U), method="svd")
        m = self.rng_mon.standard_normal((len(U), 3))
        o_ = {"f": F, "eps": eps, "y": F + eps, "R1": np.zeros(len(U)), "R2": R2_BASE + e["mon"]["R2_sd"] * m[:, 1],
              "N1_off": N1OFF_BASE + e["mon"]["N1_off_sd"] * m[:, 2]}
        if e["mon_gp"]:
            fN4 = e["f"]["N4"](U)
            o_["f_N4"], o_["N4"] = fN4, fN4 + e["mon"]["N4_sd"] * m[:, 0]
        return o_


# --------------------------------------------------------------------------- #
# single-objective BO (66 §2) per NEW objective — emulator_E.so_bo, regret unit = sigma_c
# --------------------------------------------------------------------------- #

def run_single(track, obj, seed_id, method, log=print):
    import qnehvi_E  # noqa: F401
    T = TRACKS[track]
    emu = load_emulator(track)
    P = emu["P"]
    cc = json.load(open(T["configs"]))
    j = emu["objs"].index(obj)
    U0 = np.asarray(P["start_set"]["U"], float)
    Y0 = np.asarray(P["start_set"]["y_obs"], float)
    F0 = np.asarray(P["start_set"]["f"], float)
    c = P["objectives"][obj]
    cfgs, floors = ce.gp_cfg_and_floor(cc, [obj])
    fitter = ce.gp_fitters(cc, [obj])[0]
    obs = Observer(track, (FAMILY[f"single_{obj}"], seed_id, 0, T["id"]))

    def observe(U):
        o = obs(U)
        return o["y"][:, j], o["f"][:, j]

    fj = emu["f"][obj]
    t0 = time.time()
    log(f"[single {LABEL} {track}] {obj} seed_id {seed_id} {method} fit {fitter['def']}")
    recs = so_bo(U0, Y0[:, j], F0[:, j], observe, lambda U: fj(U), float(c["f_star"]), cfgs[0], float(floors[0]),
                 SINGLE_SEED_BASE + 100 * seed_id, method=method, B_unit=float(c["regret_unit"]), log=log, fitter=fitter)
    o_ = {"label": LABEL, "kind": "single", "track": track, "objective": obj, "seed_id": seed_id, "method": method,
          "bo_fitter": fitter, "cfg": list(cfgs[0]), "floor": float(floors[0]), "f_star": c["f_star"], "regret_unit": c["regret_unit"],
          "regret_unit_is": c["regret_unit_is"], "B_j": c.get("B_j"), "sigma_c": c["sigma_c"], "settings": SO,
          "acq": "qLogNoisyExpectedImprovement (botorch), SobolQMCNormalSampler(128, seed s), prune_baseline, cache_root"
                 if method == "bo" else "uniform random u ~ default_rng(s), 8 per round",
          "seed_rule": "s = 20261007 + 100 * seed_id + k", "noise_stream": [EMU_SEED, FAMILY[f"single_{obj}"], seed_id, 0, T["id"]],
          "records": recs, "wall_s": time.time() - t0, "finished_utc": now()}
    p = out(os.path.join(runs_dir(track, "single"), f"EMU_single_{track}_{obj}_{method}_s{seed_id}.json"))
    with open(p, "w") as fh:
        json.dump(o_, fh, indent=1, default=float)
    return o_


# --------------------------------------------------------------------------- #
# multi-objective: 55's machinery (acquire_E) on the emulator
# --------------------------------------------------------------------------- #

EMU_LOADER_LABEL = "real(n0_E: analysis.ercot_gp.ercot_gp_loader.load; Y replaced by the EMULATED start values)+EMULATOR wave tables (prompt 71)"


class EmuLoader:
    """Contract 6.1 signature. n0_E rows: the REAL 54 loader (keys, U, meta, identity gate); Y replaced by the emulated
    start-set observations. Emulated waves: design_matrix + objectives_EMULATOR.csv under <root>/waves/<wave>/."""

    def __init__(self, track):
        self.track = track
        self.objs = TRACKS[track]["objectives"]
        P = load_emulator(track)["P"]
        self.start = dict(zip(P["start_set"]["keys"], np.asarray(P["start_set"]["y_obs"], float)))
        self.calls = 0

    def __call__(self, waves, objectives=None, design_space=None, extr=None, floors=None, waves_dir=None):
        from analysis.ercot_gp.ercot_gp_loader import load as real_load
        self.calls += 1
        assert all(w != "random_E" and not str(w).startswith("random_E") for w in waves), waves
        objectives = list(objectives or self.objs)
        assert objectives == self.objs, objectives
        design_space = design_space or TRACKS[self.track]["ds"]
        ds = json.load(open(design_space))
        cols = list(ds["x_columns"])
        pmax = np.asarray([float(s["gen_pmax"]) for s in ds["sites"]], float)
        parts = []
        for w in waves:
            if w == "n0_E":
                X, U, Y, meta = real_load(["n0_E"], objectives, design_space)
                for k in Y.index:
                    if k in self.start:
                        Y.loc[k, objectives] = self.start[k]
                meta = meta.copy()
                meta["identity"] = "v3 (real) / Y EMULATED"
                assert set(self.start) <= set(Y.index), "start-set keys missing from the real n0_E load"
                parts.append((X, U, Y, meta))
                continue
            wdir = os.path.join(waves_dir, w)
            dm = pd.read_csv(os.path.join(wdir, "design_matrix.csv"), dtype={"oat_site": str}, float_precision="round_trip")
            ob = pd.read_csv(os.path.join(wdir, "objectives_EMULATOR.csv"), float_precision="round_trip")
            m = dm.merge(ob, on="index", how="inner", validate="one_to_one")
            keys = [f"{w}:{int(i)}" for i in m["index"]]
            X = pd.DataFrame(m[cols].to_numpy(float), columns=cols, index=pd.Index(keys, name="key"))
            U = X / pmax
            Y = pd.DataFrame(m[objectives].to_numpy(float), columns=objectives, index=X.index)
            meta = pd.DataFrame({"key": keys, "wave": w, "index": m["index"].astype(int).to_numpy(), "tier": "bo", "sobol_index": "",
                                 "identity": LABEL, "G_run_usd": np.nan, "R1": m["R1"].to_numpy(float), "R2": m["R2"].to_numpy(float),
                                 "suspect": m["suspect"].astype(bool).to_numpy()}, index=X.index)
            parts.append((X, U, Y, meta))
        X = pd.concat([p[0] for p in parts]); U = pd.concat([p[1] for p in parts])
        Y = pd.concat([p[2] for p in parts]); meta = pd.concat([p[3] for p in parts])
        meta.attrs["refused"] = {}
        meta.attrs["n_refused"] = 0
        meta.attrs["floors"] = floors
        meta.attrs["loader"] = EMU_LOADER_LABEL
        return X, U, Y, meta


def arms_copy_path(track):
    return os.path.join(HERE, f"arms_E_track{TRACKS[track]['tag']}_emulator.json")


def write_arms_copy(track):
    """arms_E_track{B,Balt}_emulator.json = analysis/methods_E/arms_E.json pointing at the track's design space and
    committed configs (ERCOT-relative paths; made absolute at run time), part EMULATOR, n0_tier_provisional 48."""
    T = TRACKS[track]
    cfg = json.load(open(ARMS_E))
    cfg["design_space"] = os.path.relpath(T["ds"], ERCOT)
    cfg["committed_configs"] = os.path.relpath(T["configs"], ERCOT)
    cfg["objectives"] = list(T["objectives"])
    cfg["objectives_note"] = f"prompt 71 EMULATOR copy for {T['name']}; M = {len(T['objectives'])}; the list is read from this file"
    cfg["part"] = LABEL
    cfg["part_note"] = "EMULATOR (prompt 71): emulated wave tables; never submitted; never a real lane"
    cfg["n0_tier_provisional"] = N_STAR
    cfg["repo_branch"] = "NONE (emulator: never committed or pushed by the machinery)"
    a = dict(cfg["arms"]["qnehvi"])
    a.update({"dir": f"lanes/{track}/{SCEN}", "lane_dir_pattern": f"lanes/{track}/{SCEN}/s{{seed}}",
              "round_wave_pattern": f"methods_E_EMU_{T['tag']}_s{{seed}}_r{{k}}"})
    cfg["arms"] = {"qnehvi": a}
    p = out(arms_copy_path(track))
    with open(p, "w") as f:
        json.dump(cfg, f, indent=2)
        f.write("\n")
    return p


def emu_cfg(track):
    if not os.path.isfile(arms_copy_path(track)):
        write_arms_copy(track)
    cfg = json.load(open(arms_copy_path(track)))
    for k in ("design_space", "committed_configs", "landing_R", "noise_json", "noise_exact_cov", "noise_perturbed_cov"):
        cfg[k] = os.path.join(ERCOT, cfg[k])
    assert os.path.abspath(cfg["design_space"]) == os.path.abspath(TRACKS[track]["ds"])
    assert os.path.abspath(cfg["committed_configs"]) == os.path.abspath(TRACKS[track]["configs"])
    assert cfg["objectives"] == TRACKS[track]["objectives"] and cfg["part"] == LABEL and cfg["n0_tier_provisional"] == N_STAR
    assert cfg["q"] == 8 and cfg["hard_cap"] == 4
    return cfg


def ensure_root():
    gi = out(os.path.join(ROOT, ".gitignore"))
    if not os.path.isfile(gi) or GITIGNORE_LINE not in [ln.strip() for ln in open(gi)]:
        with open(gi, "a") as fh:
            fh.write("# wave_writer_E.assert_gitignore (55) checks this line on the emulator root (prompt 71)\n" + GITIGNORE_LINE + "\n")
    os.makedirs(os.path.join(ROOT, "waves"), exist_ok=True)


def write_emulated_wave(lane, k, obs, track):
    objs = TRACKS[track]["objectives"]
    wdir = os.path.join(lane.root, "waves", lane.wave(k))
    assert wdir.startswith(ROOT + os.sep)
    dm = pd.read_csv(os.path.join(wdir, "design_matrix.csv"), float_precision="round_trip").sort_values("index")
    U = dm[lane.ds.u_columns].to_numpy(float)
    o = obs(U)
    tab = {"index": dm["index"].astype(int).to_numpy()}
    for j, ob in enumerate(objs):
        tab[ob] = o["y"][:, j]
    if "N4" not in objs:
        tab["N4"] = o["N4"]
    tab.update({"R1": o["R1"], "R2": o["R2"], "N1_off": o["N1_off"], "suspect": False})
    for j, ob in enumerate(objs):
        tab[f"f_{ob}"] = o["f"][:, j]
        tab[f"eps_{ob}"] = o["eps"][:, j]
    if "N4" not in objs:
        tab["f_N4"] = o["f_N4"]
    tab["injected_shed"] = False
    tab = pd.DataFrame(tab)
    tab.to_csv(os.path.join(wdir, "objectives_EMULATOR.csv"), index=False, float_format="%.17g")
    with open(os.path.join(wdir, "EMULATOR.txt"), "w") as fh:
        fh.write(f"EMULATOR wave (prompt 71, {TRACKS[track]['name']}): objectives_EMULATOR.csv = f_j(u) + Sigma_c chatter from the "
                 "committed track GPs; no PCM ran; never submit, never ingest into a real ledger.\n")
    return tab


def run_multi(track, seed_id, fresh=True, log=print):
    import acquire_E as ae
    import tau_E
    T = TRACKS[track]
    objs = T["objectives"]
    emu = load_emulator(track)
    ensure_root()
    cfg = emu_cfg(track)
    loader = EmuLoader(track)
    lane = ae.Lane(ROOT, cfg, "qnehvi", seed_id, loader=(loader, EMU_LOADER_LABEL))
    assert lane.dir.startswith(ROOT + os.sep) and lane.objectives == objs
    if fresh:
        shutil.rmtree(lane.dir, ignore_errors=True)
        for k in range(1, cfg["hard_cap"] + 1):
            shutil.rmtree(os.path.join(ROOT, "waves", lane.wave(k)), ignore_errors=True)
    obs = Observer(track, (FAMILY["multi"], seed_id, 0, T["id"]))
    R, P = emu["R"], emu["P"]
    Y0 = np.asarray(P["start_set"]["y_obs"], float)
    F0 = np.asarray(P["start_set"]["f"], float)
    U0 = np.asarray(P["start_set"]["U"], float)
    tres = tau_E.tau_res(Y0, R, emu["S2"])
    log(f"[multi {LABEL} {track}] {SCEN} seed_id {seed_id}: tau_res {tres['tau_res']:.6g}")
    t0 = time.time()
    led = ae.cmd_init(lane, bo_gp_sha=ce.bogp_sha())
    init_s = time.time() - t0
    rounds = []
    Facc, Yacc, Vacc, Uacc = [F0], [Y0], [np.zeros(len(F0), bool)], [U0]
    for k in range(1, cfg["hard_cap"] + 1):
        r = {"round": k}
        t0 = time.time()
        try:
            with em.WarnCount() as wc:
                ae.propose_round(lane, k)
        except (SystemExit, AssertionError) as ex:                 # HALT refusal path / re-proposal assert (66 F6)
            r["propose_refused"] = f"{type(ex).__name__}: {ex}"
            rounds.append(r)
            log(f"  r{k}: propose refused: {r['propose_refused']}")
            break
        r["propose_warnings"] = wc.counts
        r["propose_s"] = time.time() - t0
        rec = ae.load_records(lane.dir)[str(k)]
        r["qnehvi_s"] = rec.get("qnehvi_seconds")
        tab = write_emulated_wave(lane, k, obs, track)
        ok, why, info = ae.ingest_gate(lane, k)
        r["C1_ok"], r["C1_reason"], r["C1_info"] = bool(ok), why, info
        if not ok:
            rounds.append(r)
            log(f"  r{k}: C1 FAILED: {why}")
            break
        t1 = time.time()
        led, halted = ae.grade_round(lane, k)
        r["grade_s"] = time.time() - t1
        r["wall_s"] = time.time() - t0
        e = led["entries"][-1]
        rec = ae.load_records(lane.dir)[str(k)]
        Uk = np.asarray(rec["designs_u"], float)
        viol = tab["R1"].to_numpy(float) > lane.violation_mwh
        dmin = np.sqrt(((Uk[:, None, :] - np.vstack(Uacc)[None, :, :]) ** 2).sum(-1)).min(1)
        Facc.append(tab[[f"f_{o}" for o in objs]].to_numpy(float)); Yacc.append(tab[objs].to_numpy(float)); Vacc.append(viol); Uacc.append(Uk)
        Fa, Ya, Va = np.vstack(Facc), np.vstack(Yacc), np.concatenate(Vacc)
        hv_true = hv(Fa[~Va], R)
        hv_obs = hv(Ya[~Va], R)
        assert abs(hv_obs - e["hv"]) <= 1e-9 * max(1.0, abs(e["hv"])), ("ledger HV != recomputed", hv_obs, e["hv"])
        r.update({"hv": e["hv"], "gain": e["gain"], "gain_tau_joint": e["gain_tau_joint"], "would_stop_joint": e["would_stop_joint"],
                  "would_stop_marginal": e["would_stop_marginal"], "gain_over_tau_res": (e["gain"] / tres["tau_res"]) if tres["tau_res"] > 0 else None,
                  "hv_true_f": hv_true, "n": e["n"], "n_hv": e["n_hv"], "violations": e["violations"], "suspects": e["suspects"],
                  "r2_flag": e["r2_flag"], "r2_max": rec.get("r2_max_mwh"), "C2": e["C2_review"], "C3": e["C3_review"],
                  "calibration": rec.get("calibration"), "guardrail_mode_after": led["guardrail_mode"],
                  "constraint_used": rec.get("settings", {}).get("constraint"), "n1_off_max": float(tab["N1_off"].max()),
                  "n1_off_flag_a": bool((tab["N1_off"] - N1OFF_BASE).max() >= N1OFF_FLAG_A),
                  "N4_mean": float(tab["N4"].mean()), "halt": bool(halted), "decision": e["decision"],
                  "loo_rms_z": rec.get("loo_rms_z"), "noise_raw": rec.get("noise_raw"), "fit_info": rec.get("fit_info"),
                  "bound_snaps": (rec.get("settings") or {}).get("bound_snaps"),
                  "n_unique_designs": len({tuple(x) for x in np.round(Uk, 10).tolist()}),
                  "n_exact_vertex": int(np.all((Uk == 0) | (Uk == 1), 1).sum()),
                  "min_dist_to_evaluated": float(dmin.min()), "pareto_fraction_batch_true_f": float(nd_mask(Fa)[-8:].mean())})
        rounds.append(r)
        log(f"  r{k}: hv {e['hv']:.6g} (true {hv_true:.6g}) C1 ok C2 {e['C2_review']} C3 {e['C3_review']} viol {e['violations']} "
            f"unique {r['n_unique_designs']}/8 vertices {r['n_exact_vertex']} dmin {dmin.min():.3g} ({r['wall_s']:.1f} s)")
        if halted:
            break
    recs = ae.load_records(lane.dir)
    led = ae.load_ledger(lane.dir)
    o_ = {"label": LABEL, "kind": "multi", "track": track, "scenario": SCEN, "seed_id": seed_id, "objectives": objs, "M": len(objs),
          "gp_fitters": dict(zip(objs, lane.gp_fitters)), "lane_dir": os.path.relpath(lane.dir, HERE), "init_s": init_s,
          "tau_exact": led["tau"], "tau_res": tres, "R": R.tolist(), "hv0": led["entries"][0]["hv"], "hv0_true_f": hv(F0, R),
          "n0_tier": led["n0_tier"], "n0_source": led["n0_source"], "loader": led["loader"], "configs_source": led["configs_source"],
          "acq_seeds": {k: v.get("acq_seed") for k, v in recs.items()}, "settings": {k: v.get("settings") for k, v in recs.items()},
          "designs_u": {k: v.get("designs_u") for k, v in recs.items()}, "guardrail_mode": led["guardrail_mode"],
          "guardrail_flipped_at_round": led["guardrail_flipped_at_round"], "halt": led["halt"],
          "halt_file": os.path.isfile(ae.halt_path(lane.dir)), "first_fire_round": led["first_fire_round"], "rounds": rounds,
          "noise_stream": [EMU_SEED, FAMILY["multi"], seed_id, 0, T["id"]], "loader_calls": loader.calls, "finished_utc": now()}
    p = out(os.path.join(runs_dir(track, "multi"), f"EMU_multi_{track}_{SCEN}_s{seed_id}.json"))
    with open(p, "w") as fh:
        json.dump(o_, fh, indent=1, default=float)
    return o_


# --------------------------------------------------------------------------- #
# fronts (M-general): Sobol 2^14 + vertices + 98 scalarizations; r0 plug-in; baselines; best-known; knees
# --------------------------------------------------------------------------- #

def front_path(track):
    return os.path.join(RUNS, track, "EMU_front.json")


def extras_path(track):
    return os.path.join(RUNS, track, "EMU_extras.json")


def emulator_front(track, log=print):
    from scipy.stats import qmc
    emu = load_emulator(track)
    objs, R = emu["objs"], emu["R"]
    M = len(objs)
    S = qmc.Sobol(6, scramble=True, seed=6614).random(2 ** 14)
    F = true_f(track, S)
    m = nd_mask(F)
    o_ = {"label": LABEL, "track": track, "objectives": objs, "n_sobol": 2 ** 14, "sobol_seed": 6614, "hv_front": hv(F[m], R),
          "front": F[m].tolist(), "front_u": S[m].tolist(), "n_front": int(m.sum()),
          "f_ranges": {o: [float(F[:, j].min()), float(F[:, j].max())] for j, o in enumerate(objs)}}
    lo, span = F.min(0), F.max(0) - F.min(0)
    Ux = scalarized_optima([emu["f"][o].torch for o in objs], M, lo, span)
    Uall = np.vstack([S, VERTICES, Ux])
    Fx = true_f(track, Uall)
    mx = nd_mask(Fx)
    o_.update({"hv_front_polished": hv(Fx[mx], R), "n_front_polished": int(mx.sum()), "front_polished": Fx[mx].tolist(),
               "front_polished_u": Uall[mx].tolist(),
               "polish_rule": f"Sobol 2^14 + 64 box vertices + {2 * N_WEIGHTS} L-BFGS-B scalarizations (weighted sum and augmented Chebyshev "
                              f"rho 0.01; {N_WEIGHTS} simplex weights = scrambled-Sobol spacings on the simplex, seed 71, floor 0.02) on "
                              "range-normalised f", "f_star": {o: emu["P"]["objectives"][o]["f_star"] for o in objs}})
    log(f"[front {track}] HV(Sobol front, R) = {o_['hv_front']:.6g}; {o_['n_front']} non-dominated of 2^14; polished {o_['hv_front_polished']:.6g} "
        f"({o_['hv_front'] / o_['hv_front_polished']:.4f} of polished), {o_['n_front_polished']} points")
    with open(out(front_path(track)), "w") as fh:
        json.dump(o_, fh, indent=1, default=float)
    return o_


def r0_plugin(track, log=print):
    """GPs fitted on the start set only (the 55 model, committed cfg + fit definition): per-objective posterior-mean
    optimum regret and the plug-in (posterior-mean) Pareto front."""
    from scipy.stats import qmc
    import qnehvi_E as qn
    T = TRACKS[track]
    emu = load_emulator(track)
    objs, P = emu["objs"], emu["P"]
    M = len(objs)
    cc = json.load(open(T["configs"]))
    U0 = np.asarray(P["start_set"]["U"], float)
    Y0 = np.asarray(P["start_set"]["y_obs"], float)
    cfgs, floors = ce.gp_cfg_and_floor(cc, objs)
    fitters = ce.gp_fitters(cc, objs)
    torch.manual_seed(20261006)
    fit = qn.fit_models(U0, Y0, cfgs, floors, fitters=fitters)
    o_ = {"track": track, "objectives": {}, "fitters": dict(zip(objs, fitters))}
    fns = []
    for j, o in enumerate(objs):
        og = fit["objs"][j]
        og.model.eval()
        fn = em._pm_torch(og, fit["mx"], fit["sx"])
        fns.append(fn)
        u, v, _ = minimize_fn(fn, 6, seed=j, n_sobol=2 ** 12, n_starts=16)
        reg = (float(emu["f"][o](u[None, :])[0]) - P["objectives"][o]["f_star"]) / P["objectives"][o]["regret_unit"]
        o_["objectives"][o] = {"pm_opt_u": u.tolist(), "pm_opt_pred": v, "regret_unit": reg, "regret_unit_is": P["objectives"][o]["regret_unit_is"],
                               "noise_sd_raw": og.noise_raw(),
                               "ls_u": (og.model.covar_module.base_kernel.lengthscale.detach().numpy().reshape(-1) * fit["sx"]).tolist(),
                               "fit_info": og.fit_info}
    S = qmc.Sobol(6, scramble=True, seed=6615).random(2 ** 14)
    cand = np.vstack([S, VERTICES])
    with torch.no_grad():
        Ms = np.column_stack([fn(torch.tensor(cand, dtype=torch.float64)).numpy() for fn in fns])
    lo, span = Ms.min(0), Ms.max(0) - Ms.min(0)
    Ux = scalarized_optima(fns, M, lo, span, seed_off=7, n_sobol=2 ** 10, n_starts=4)
    Uc = np.vstack([cand, Ux])
    with torch.no_grad():
        Mc = np.column_stack([fn(torch.tensor(Uc, dtype=torch.float64)).numpy() for fn in fns])
    m = nd_mask(Mc)
    o_["plugin_front_u"] = Uc[m].tolist()
    o_["plugin_front_pred"] = Mc[m].tolist()
    o_["n_plugin_front"] = int(m.sum())
    log(f"[r0 plug-in {track}] regret (own unit) " + ", ".join(f"{o} {o_['objectives'][o]['regret_unit']:.4f}" for o in objs)
        + f"; plug-in front {int(m.sum())} designs")
    return o_


def _hv_traj(track, F0, Fd, R, q=8, rounds=4):
    return [hv(np.vstack([F0, Fd[:q * k]]), R) for k in range(rounds + 1)]


def baselines(track, plug, log=print):
    """Matched budget (8 per round x 4, same 48 starts), true-f HV per round; N_REP replicates each; plus the
    deterministic plug-in spread: 32 designs of the plug-in front by greedy farthest-point selection in the
    range-normalised predicted-objective space (M-general analogue of 66's V1 quantiles), round k = every 4th from k-1."""
    emu = load_emulator(track)
    R = emu["R"]
    F0 = np.asarray(emu["P"]["start_set"]["f"], float)
    rng = np.random.default_rng(BASE_SEED)
    U_pf = np.asarray(plug["plugin_front_u"], float)
    M_pf = np.asarray(plug["plugin_front_pred"], float)
    o_, designs = {}, {}
    for name in ("uniform", "vertices", "plugin_random"):
        H = np.empty((N_REP, 5))
        allU = []
        for r in range(N_REP):
            if name == "uniform":
                U = rng.uniform(size=(32, 6))
            elif name == "vertices":
                U = VERTICES[rng.choice(64, size=32, replace=False)]
            else:
                U = U_pf[rng.choice(len(U_pf), size=min(32, len(U_pf)), replace=False)]
            H[r] = _hv_traj(track, F0, true_f(track, U), R)
            allU.append(U)
        o_[name] = H.tolist()
        designs[name] = np.vstack(allU)
        log(f"[baseline {track}] {name}: HV r4 p5/p50/p95 {np.percentile(H[:, 4], [5, 50, 95]).tolist()}")
    X = (M_pf - M_pf.min(0)) / np.where(np.ptp(M_pf, 0) > 0, np.ptp(M_pf, 0), 1.0)
    idx = farthest_point_subset(X, 32)
    Ud = U_pf[idx]
    Ud = np.vstack([Ud[k::4] for k in range(4)])
    o_["plugin_spread"] = [_hv_traj(track, F0, true_f(track, Ud), R)]
    designs["plugin_spread"] = Ud
    return o_, designs


def lane_designs(track, k):
    """(U (32, 6), F (32, M)) of s0 lane k: design_matrix u_* and objectives_EMULATOR f_* (true f), r1..r4."""
    objs = TRACKS[track]["objectives"]
    U, F = [], []
    for r in ROUNDS:
        w = os.path.join(ROOT, "waves", f"methods_E_EMU_{TRACKS[track]['tag']}_s{k}_r{r}")
        dm = pd.read_csv(os.path.join(w, "design_matrix.csv"), float_precision="round_trip").sort_values("index")
        ob = pd.read_csv(os.path.join(w, "objectives_EMULATOR.csv"), float_precision="round_trip").sort_values("index")
        assert (dm["index"].to_numpy() == ob["index"].to_numpy()).all() and len(dm) == 8, w
        assert not ob["suspect"].astype(bool).any() and (ob["R1"].to_numpy(float) <= 1.0).all(), w
        U.append(dm[UCOLS].to_numpy(float))
        F.append(ob[[f"f_{o}" for o in objs]].to_numpy(float))
    U, F = np.vstack(U), np.vstack(F)
    assert U.shape == (32, 6) and np.all((U >= 0) & (U <= 1)) and not np.any((U > 0) & (U < 1e-9))
    dev = np.abs(true_f(track, U) - F).max(0)
    assert np.all(dev <= 1e-3 * np.maximum(1.0, np.abs(F).max(0))), ("objectives_EMULATOR f != true_f(u)", k, dev)
    return U, F


def best_known_front(track, extra_U, log=print):
    """Non-dominated set (true f) of the polished front + EVERY design evaluated by any lane, single run or baseline
    + the start set; a LOWER bound on the true front."""
    emu = load_emulator(track)
    R = emu["R"]
    fr = json.load(open(front_path(track)))
    parts = [np.asarray(fr["front_polished"], float)]
    Us = [np.asarray(fr["front_polished_u"], float)]
    srcs = {"polished_front": len(parts[0])}
    wl = sorted(glob.glob(os.path.join(ROOT, "waves", f"methods_E_EMU_{TRACKS[track]['tag']}_s*_r*", "design_matrix.csv")))
    for d in wl:
        dm = pd.read_csv(d, float_precision="round_trip")
        U = dm[UCOLS].to_numpy(float)
        parts.append(true_f(track, U)); Us.append(U)
    srcs["lane_waves"] = len(wl)
    sl = sorted(glob.glob(os.path.join(runs_dir(track, "single"), "*.json")))
    for p in sl:
        d = json.load(open(p))
        U = np.asarray([u for r in d["records"][1:] for u in r["u_new"]], float)
        parts.append(true_f(track, U)); Us.append(U)
    srcs["single_runs"] = len(sl)
    parts.append(np.asarray(emu["P"]["start_set"]["f"], float)); Us.append(np.asarray(emu["P"]["start_set"]["U"], float))
    for k, U in extra_U.items():
        parts.append(true_f(track, U)); Us.append(np.asarray(U, float))
        srcs[f"baseline_{k}"] = int(len(U))
    F, Uall = np.vstack(parts), np.vstack(Us)
    m = nd_mask(F)
    hvb = hv(F[m], R)
    hv_pol = fr["hv_front_polished"]
    hv_pol_bo = hv(np.vstack([parts[0]] + parts[1:1 + srcs["lane_waves"]]), R)
    log(f"[best-known {track}] HV {hvb:.6g} = {hvb / hv_pol:.4f} x polished; polished U lane designs {hv_pol_bo / hv_pol:.4f} x; "
        f"Sobol {fr['hv_front'] / hvb:.4f} of best-known; {int(m.sum())} points of {len(F)}")
    return {"hv_best_known": hvb, "hv_polished": hv_pol, "hv_sobol": fr["hv_front"], "best_over_polished": hvb / hv_pol,
            "polished_plus_lane_designs_over_polished": hv_pol_bo / hv_pol, "sobol_over_best": fr["hv_front"] / hvb,
            "front": F[m].tolist(), "front_u": Uall[m].tolist(), "n_front": int(m.sum()), "n_points": int(len(F)), "sources": srcs,
            "rule": f"non-dominated set (true f) of Sobol 2^14 + 64 vertices + {2 * N_WEIGHTS} scalarizations + every design evaluated by "
                    "any lane, single run or matched-budget baseline + the 48 starts; a LOWER bound on the true front"}


def seed_overlap(track, log=print):
    emu = load_emulator(track)
    U0 = np.asarray(emu["P"]["start_set"]["U"], float)
    lanes = {s: [] for s in LANES}
    for s in LANES:
        for k in ROUNDS:
            dm = pd.read_csv(os.path.join(ROOT, "waves", f"methods_E_EMU_{TRACKS[track]['tag']}_s{s}_r{k}", "design_matrix.csv"),
                             float_precision="round_trip").sort_values("index")
            lanes[s].append(dm[UCOLS].to_numpy(float))
    key = lambda U: {tuple(r) for r in np.round(U, 10).tolist()}  # noqa: E731
    per_round = []
    for k in range(4):
        allU = np.vstack([lanes[s][k] for s in LANES])
        per_round.append({"round": k + 1, "n_designs": int(len(allU)), "n_unique": len(key(allU)),
                          "frac_exact_vertex": float(np.all((allU == 0) | (allU == 1), 1).mean())})
    sets = {s: key(np.vstack(lanes[s])) for s in LANES}
    jac = {f"{a}-{b}": len(sets[a] & sets[b]) / len(sets[a] | sets[b]) for i, a in enumerate(LANES) for b in LANES[i + 1:]}
    mind = []
    for s in LANES:
        ev = U0.copy()
        for k in range(4):
            Uk = lanes[s][k]
            d = np.sqrt(((Uk[:, None, :] - ev[None, :, :]) ** 2).sum(-1)).min(1)
            mind.append({"seed_id": s, "round": k + 1, "min_dist_to_evaluated": float(d.min()), "n_below_1e-6": int((d < 1e-6).sum()),
                         "n_below_0.05": int((d < 0.05).sum())})
            ev = np.vstack([ev, Uk])
    r1 = per_round[0]
    o_ = {"track": track, "scenario": SCEN, "per_round": per_round, "jaccard_32": jac, "jaccard_range": [min(jac.values()), max(jac.values())],
          "min_dist": mind, "r1_duplicate_runs_of_40": int(r1["n_designs"] - r1["n_unique"])}
    log(f"[overlap {track}] r1 unique {r1['n_unique']}/{r1['n_designs']}, vertices {r1['frac_exact_vertex']:.2f}; Jaccard {o_['jaccard_range']}; "
        f"min dist to evaluated {min(m['min_dist_to_evaluated'] for m in mind):.3g}")
    return o_


def chain_position(u, tol=1e-9):
    at1 = [s for s, v in zip(SITES, u) if v >= 1 - tol]
    at0 = [s for s, v in zip(SITES, u) if v <= tol]
    frac = [f"{s}={v:.3f}" for s, v in zip(SITES, u) if tol < v < 1 - tol]
    return "+".join(at1) or "-", "+".join(at0) or "-", "+".join(frac) or "-"


def knees(track, bk, plug, log=print):
    """Knees of the clipped (inside R) non-dominated fronts: K2 (utopia, M-general) on every front; K1 (chord) and K2
    on each 2-D projection that contains V1 or E1 (knee_E.knee_points, 2-D definitions of prompt 68). Fronts:
    best_known (f and u), lane k (true f of its 32 designs), plugin (true f of the plug-in front designs)."""
    import knee_E as kn
    emu = load_emulator(track)
    objs, R = emu["objs"], emu["R"]
    pm = np.asarray([float(s["gen_pmax"]) for s in json.load(open(TRACKS[track]["ds"]))["sites"]], float)
    fronts = {"best_known": (np.asarray(bk["front_u"], float), np.asarray(bk["front"], float))}
    for k in LANES:
        U, F = lane_designs(track, k)
        m = nd_mask(F)
        fronts[f"lane{k}"] = (U[m], F[m])
    Up = np.asarray(plug["plugin_front_u"], float)
    Fp = true_f(track, Up)
    m = nd_mask(Fp)
    fronts["plugin"] = (Up[m], Fp[m])
    rows = []
    pairs = [(i, j) for i in range(len(objs)) for j in range(i + 1, len(objs)) if {objs[i], objs[j]} & {"V1", "E1"}]
    for name, (U, F) in fronts.items():
        inbox = np.all(F < R, axis=1)
        Uc, Fc = U[inbox], F[inbox]
        n_clip = int((~inbox).sum())
        base = {"label": LABEL, "track": track, "front": name, "n_raw": int(len(F)), "n_clipped": n_clip, "n_front": int(len(Fc))}
        if len(Fc) >= 3 and np.all(np.ptp(Fc, 0) > 0):
            i2, d2 = knee_K2(Fc)
            u = Uc[i2]
            at1, at0, frac = chain_position(u)
            r = {**base, "projection": "M-general (all objectives)", "knee": "K2", "d": float(d2[i2]), "n_proj_front": int(len(Fc)),
                 "sites_at_1": at1, "sites_at_0": at0, "sites_frac": frac, "mw_total": float(np.sum(u * pm))}
            r.update({f"f_{o}": float(Fc[i2, j]) for j, o in enumerate(objs)})
            r.update({f"u_{s}": float(u[j]) for j, s in enumerate(SITES)})
            r.update({f"mw_{s}": float(u[j] * pm[j]) for j, s in enumerate(SITES)})
            rows.append(r)
        for (i, j) in pairs:
            F2 = Fc[:, [i, j]]
            m2 = pareto_mask(F2)
            F2m, U2m = F2[m2], Uc[m2]
            tag = f"{objs[i]}x{objs[j]}"
            if len(F2m) < 3 or not np.all(np.ptp(F2m, 0) > 0):
                continue
            try:
                kp = kn.knee_points(F2m)
            except AssertionError:
                continue
            for kd in ("K1", "K2"):
                ii = kp[kd]
                u = U2m[kp["order"]][ii]
                fi = Fc[m2][kp["order"]][ii]
                at1, at0, frac = chain_position(u)
                r = {**base, "projection": tag, "knee": kd, "d": float(kp["d_chord"][ii] if kd == "K1" else kp["d_utopia"][ii]),
                     "n_proj_front": int(len(F2m)), "slope": float(kn.slope_at(kp["F_sorted"], ii)),
                     "sites_at_1": at1, "sites_at_0": at0, "sites_frac": frac, "mw_total": float(np.sum(u * pm))}
                r.update({f"f_{o}": float(fi[jj]) for jj, o in enumerate(objs)})
                r.update({f"u_{s}": float(u[jj]) for jj, s in enumerate(SITES)})
                r.update({f"mw_{s}": float(u[jj] * pm[jj]) for jj, s in enumerate(SITES)})
                rows.append(r)
    kdf = pd.DataFrame(rows)
    for name in fronts:
        d = kdf[(kdf.front == name) & (kdf.knee == "K2") & kdf.projection.str.startswith("M-general")]
        if len(d):
            r = d.iloc[0]
            log(f"[knee {track} {name}] K2 (M-general): " + ", ".join(f"{o} {r[f'f_{o}']:.6g}" for o in objs) + f"; u {[round(r[f'u_{s}'], 3) for s in SITES]}")
    return kdf


def extras(track, log=print):
    plug = r0_plugin(track, log)
    base, bdes = baselines(track, plug, log)
    bk = best_known_front(track, bdes, log)
    ov = seed_overlap(track, log)
    hb = bk["hv_best_known"]
    bsum = {name: {"n_rep": int(len(H)), "p5": np.percentile(np.asarray(H) / hb, 5, axis=0).tolist(),
                   "p50": np.percentile(np.asarray(H) / hb, 50, axis=0).tolist(), "p95": np.percentile(np.asarray(H) / hb, 95, axis=0).tolist(),
                   "max": (np.asarray(H) / hb).max(0).tolist()} for name, H in base.items()}
    kdf = knees(track, bk, plug, log)
    kdf.to_csv(out(os.path.join(HERE, f"emulator_B_knees{TRACKS[track]['sfx']}.csv")), index=False, float_format="%.10g")
    o_ = {"label": LABEL, "track": track, "objectives": TRACKS[track]["objectives"], "r0_plugin": plug, "best_known": bk, "baselines": bsum,
          "baseline_designs_plugin_spread_u": bdes["plugin_spread"].tolist(), "seed_overlap": ov,
          "baseline_rule": (f"matched budget: same 48 starts (true f), 8 designs per round x 4, true-f HV / best-known HV per round; uniform = "
                            f"i.i.d. u; vertices = 32 of the 64 box vertices without replacement; plugin_random = 32 random designs of the r0 "
                            f"plug-in front; plugin_spread = 32 designs of the plug-in front by greedy farthest-point selection in the "
                            f"range-normalised predicted-objective space (1 replicate, no exploration); {N_REP} replicates, default_rng({BASE_SEED})")}
    with open(out(extras_path(track)), "w") as fh:
        json.dump(o_, fh, indent=1, default=float)
    return o_


# --------------------------------------------------------------------------- #
# collect (csvs + summary) and figures (assert-before-draw)
# --------------------------------------------------------------------------- #

def _runs(track):
    single = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(runs_dir(track, "single"), "*.json")))]
    multi = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(runs_dir(track, "multi"), "*.json")))]
    return single, multi


def collect(track, log=print):
    T = TRACKS[track]
    objs, sfx = T["objectives"], T["sfx"]
    single, multi = _runs(track)
    X = json.load(open(extras_path(track)))
    P = load_emulator(track)["P"]
    hb = X["best_known"]["hv_best_known"]
    Bb = X["baselines"]
    rows = []
    for d in single:
        o = d["objective"]
        r0 = d["records"][0]
        for r in d["records"]:
            row = {"label": LABEL, "track": track, "objective": o, "method": d["method"], "seed_id": d["seed_id"], "round": r["round"], "n": r["n"],
                   "bo_fit_definition": d["bo_fitter"]["def"], "f_star": d["f_star"], "regret_unit": d["regret_unit"], "regret_unit_is": d["regret_unit_is"],
                   "B_j": d.get("B_j"), "regret_best_obs_unit": r["regret_best_obs_B"], "gap_obs_unit": r["gap_obs_B"],
                   "regret_pm_opt_unit": r.get("regret_pm_opt_B"), "r0_plugin_regret_unit": r0.get("regret_pm_opt_B"),
                   "regret_best_obs_Bj": (r["regret_best_obs_B"] * d["regret_unit"] / d["B_j"]) if d.get("B_j") else None,
                   "best_obs_u": json.dumps(r["best_obs_u"])}
            c = r.get("calibration")
            if c:
                row.update({"cov95": c["cov95"], "rms_z": c["rms_z"], "mean_z": c["mean_z"], "n_abs_z_gt3": c["n_abs_z_gt3"], "C2": c["C2"], "C3": c["C3"]})
            g = r.get("gp")
            if g:
                fi = g.get("fit_info") or {}
                U_ = np.asarray(r.get("u_new") or [[np.nan] * 6], float)
                row.update({"n_at_origin": int(np.all(U_ == 0, 1).sum()) if r["round"] else None,
                            "n_unique_designs": len({tuple(x) for x in np.round(U_, 10).tolist()}) if r["round"] else None,
                            "noise_sd_raw": g["noise_sd_raw"], "noise_over_sigma_c": g["noise_sd_raw"] / d["sigma_c"],
                            "noise_over_emulator": g["noise_sd_raw"] / P["sigma_c"]["sd"][objs.index(o)],
                            "v2_converged": fi.get("converged"), "mode_gap_v2": fi.get("mode_gap_nats"), "loo_rms_z": g.get("loo_rms_z")})
            row.update({"acq_s": r.get("acq_s"), "fit_s": r.get("fit_s"), "wall_s": r.get("wall_s")})
            rows.append(row)
    sdf = pd.DataFrame(rows).sort_values(["objective", "method", "seed_id", "round"]) if rows else pd.DataFrame()
    sdf.to_csv(out(os.path.join(HERE, f"emulator_B_single{sfx}.csv")), index=False, float_format="%.10g")
    mrows = []
    for d in multi:
        base = {"label": LABEL, "track": track, "M": d["M"], "scenario": d["scenario"], "seed_id": d["seed_id"], "tau_res": d["tau_res"]["tau_res"],
                "budget_cap_only": d["tau_exact"]["budget_cap_only"], **{f"fit_def_{o}": d["gp_fitters"][o]["def"] for o in objs}}
        mrows.append({**base, "round": 0, "n": 48, "hv": d["hv0"], "hv_true_f": d["hv0_true_f"], "hv_true_frac_best": d["hv0_true_f"] / hb, "wall_s": d["init_s"]})
        for r in d["rounds"]:
            if "hv" not in r:
                mrows.append({**base, "round": r["round"], "propose_refused": r.get("propose_refused")})
                continue
            k = r["round"]
            fb = r["hv_true_f"] / hb
            row = {**base, "round": k, "n": r["n"], "n_hv": r["n_hv"], "hv": r["hv"], "hv_true_f": r["hv_true_f"], "hv_true_frac_best": fb,
                   "gain_over_tau_res": r["gain_over_tau_res"], "would_stop_joint": r["would_stop_joint"], "gain_tau_joint": r["gain_tau_joint"],
                   "C1_ok": r["C1_ok"], "C2": r["C2"], "C3": r["C3"], "n_violations": len(r["violations"]), "guardrail_mode_after": r["guardrail_mode_after"],
                   "constraint_used": r["constraint_used"], "halt": r["halt"], "r2_flag": r["r2_flag"], "r2_max": r["r2_max"],
                   "n1_off_flag_a": r["n1_off_flag_a"], "n_unique_designs": r["n_unique_designs"], "n_exact_vertex": r["n_exact_vertex"],
                   "min_dist_to_evaluated": r["min_dist_to_evaluated"], "pareto_fraction_batch_true_f": r["pareto_fraction_batch_true_f"],
                   "propose_s": r["propose_s"], "qnehvi_s": r["qnehvi_s"], "grade_s": r["grade_s"], "wall_s": r["wall_s"],
                   "effect_vs_vertices_p95": fb - Bb["vertices"]["p95"][k], "effect_vs_plugin_random_p95": fb - Bb["plugin_random"]["p95"][k],
                   "effect_vs_plugin_spread": fb - Bb["plugin_spread"]["p50"][k], "effect_vs_uniform_p95": fb - Bb["uniform"]["p95"][k]}
            for j, o in enumerate(objs):
                c = (r.get("calibration") or {}).get(o, {})
                fi = (r.get("fit_info") or {}).get(o, {})
                nr = (r.get("noise_raw") or {}).get(o)
                row.update({f"{o}_cov95": c.get("cov95"), f"{o}_rms_z": c.get("rms_z"), f"{o}_n_abs_z_gt3": c.get("n_abs_z_gt3"),
                            f"{o}_noise_raw_pre": nr, f"{o}_noise_over_emulator": (nr / P["sigma_c"]["sd"][j]) if nr is not None else None,
                            f"{o}_v2_converged": fi.get("converged"), f"{o}_mode_gap_v2": fi.get("mode_gap_nats")})
            mrows.append(row)
    mdf = pd.DataFrame(mrows).sort_values(["seed_id", "round"])
    mdf.to_csv(out(os.path.join(HERE, f"emulator_B_multi{sfx}.csv")), index=False, float_format="%.10g")
    # ---- summary / pass-fail ----
    cm = mdf[(mdf["round"] >= 1) & mdf["hv"].notna()]
    ends = {d["seed_id"]: [r["round"] for r in d["rounds"] if "hv" in r] for d in multi}
    pf = [{"n": 1, "check": "multi: 5 lanes x 4 rounds graded (s0 clean)", "result": f"{sum(v == [1, 2, 3, 4] for v in ends.values())}/5 lanes to the cap; lanes {sorted(ends)}",
           "pass": bool(len(ends) == 5 and all(v == [1, 2, 3, 4] for v in ends.values()))},
          {"n": 2, "check": "C1 ingest ok on every emulated round", "result": f"{int(cm['C1_ok'].astype(bool).sum())}/{len(cm)}", "pass": bool(cm["C1_ok"].astype(bool).all() and len(cm) == 20)}]
    per = {}
    for o in objs:
        cov = cm[f"{o}_cov95"].dropna().astype(int)
        n3 = cm[f"{o}_n_abs_z_gt3"].dropna().astype(int)
        rz = cm[f"{o}_rms_z"].dropna().astype(float)
        sb = sdf[(sdf.objective == o) & (sdf.method == "bo") & (sdf["round"] >= 1)] if len(sdf) else pd.DataFrame()
        per[o] = {"multi_cells": int(len(cov)), "multi_C2": int((cov <= 4).sum()), "multi_C3": int((n3 >= 3).sum()),
                  "multi_rms_z_median": float(rz.median()), "multi_cov95_min": int(cov.min()), "multi_cov95_batches": cov.tolist(),
                  "single_cells": int(len(sb)), "single_C2": int(sb["C2"].astype(bool).sum()) if len(sb) else 0,
                  "single_C3": int(sb["C3"].astype(bool).sum()) if len(sb) else 0,
                  "C2_rule": "covered <= 4 of q = 8 (95 % total band of the pre-round GP); per-objective false alarm 3.7e-4",
                  "C3_rule": ">= 3 of q = 8 with |z| > 3; per-objective false alarm 1.1e-6"}
    pf.append({"n": 3, "check": "C2 / C3 per objective (q = 8 constants: C2 = cov95 <= 4 of 8, C3 = >= 3 of 8 with |z| > 3); record + REVIEW only",
               "result": "; ".join(f"{o}: multi C2 {per[o]['multi_C2']} C3 {per[o]['multi_C3']} in {per[o]['multi_cells']} cells (rms z median "
                                   f"{per[o]['multi_rms_z_median']:.2f}); single C2 {per[o]['single_C2']} C3 {per[o]['single_C3']} in {per[o]['single_cells']}" for o in objs),
               "pass": None})
    within, beats = {}, {}
    for o in T["new"]:
        b4 = sdf[(sdf.objective == o) & (sdf.method == "bo") & (sdf["round"] == 4)].set_index("seed_id")["regret_best_obs_unit"]
        r4 = sdf[(sdf.objective == o) & (sdf.method == "random") & (sdf["round"] == 4)].set_index("seed_id")["regret_best_obs_unit"]
        within[o] = int((b4 <= 2).sum())
        beats[o] = {"bo_mean": float(b4.mean()), "random_mean": float(r4.mean()), "per_seed": {int(s): bool(b4[s] < r4[s]) for s in b4.index}}
    pf.append({"n": 4, "check": "single-objective (new ids): best observed within 2 sigma_c of f* by r4 on >= 2 of 3 seeds",
               "result": "; ".join(f"{o} {within[o]}/3" for o in T["new"]), "pass": all(v >= 2 for v in within.values())})
    pf.append({"n": 5, "check": "single-objective BO beats random-8 at r4 (mean regret, every seed)",
               "result": "; ".join(f"{o} BO {beats[o]['bo_mean']:.3f} vs random {beats[o]['random_mean']:.2f} (sigma_c units)" for o in T["new"]),
               "pass": all(b["bo_mean"] < b["random_mean"] and all(b["per_seed"].values()) for b in beats.values())})
    tz = bool(cm["budget_cap_only"].astype(bool).all() and cm["gain_tau_joint"].isna().all() and (~cm["would_stop_joint"].astype(bool)).all())
    mon = bool((~cm["r2_flag"].astype(bool)).all() and (~cm["n1_off_flag_a"].astype(bool)).all() and (cm["n_violations"] == 0).all())
    pf.append({"n": 6, "check": "tau_exact = 0 -> cap-only; R1 / R2 / N1_off quiet; monitor to the cap", "result": f"cap-only {tz}; monitors quiet {mon}", "pass": bool(tz and mon)})
    v2cols = [f"{o}_v2_converged" for o in objs if d["gp_fitters"][o]["def"] == "v2"]
    conv = pd.concat([cm[c].dropna().astype(bool) for c in v2cols]) if v2cols else pd.Series([], dtype=bool)
    pf.append({"n": 7, "check": "fit v2 converged at every round fit (objectives committed v2)",
               "result": f"{int(conv.sum())}/{len(conv)} ({', '.join(c.replace('_v2_converged', '') for c in v2cols) or 'none v2'})", "pass": bool(conv.all()) if len(conv) else None})
    f4 = cm[cm["round"] == 4]["hv_true_frac_best"]
    pf.append({"n": 8, "check": "HV fraction of the best-known front at r4 (true f; 5 lanes)", "result": f"{f4.min():.3f}–{f4.max():.3f} (mean {f4.mean():.3f})", "pass": None})
    summ = {"label": LABEL, "track": track, "objectives": objs, "pass_fail": pf, "per_objective_gates": per, "within_2sigma": within, "beats_random": beats,
            "hv_frac_r4": {int(s): float(v) for s, v in zip(cm[cm["round"] == 4]["seed_id"], f4)},
            "hv_frac_by_round": {int(k): [float(v) for v in cm[cm["round"] == k].sort_values("seed_id")["hv_true_frac_best"]] for k in ROUNDS},
            "hv0_frac": float(mdf[mdf["round"] == 0]["hv_true_frac_best"].iloc[0]),
            "baselines_r4": {k: {"p5": v["p5"][4], "p50": v["p50"][4], "p95": v["p95"][4], "max": v["max"][4]} for k, v in Bb.items()},
            "wall_s_per_round_mean": float(cm["wall_s"].mean()), "qnehvi_s_per_round_mean": float(cm["qnehvi_s"].astype(float).mean()),
            "seed_overlap": X["seed_overlap"]["per_round"], "r1_duplicate_runs_of_40": X["seed_overlap"]["r1_duplicate_runs_of_40"],
            "min_dist_to_evaluated": float(min(m["min_dist_to_evaluated"] for m in X["seed_overlap"]["min_dist"]))}
    with open(out(os.path.join(HERE, f"emulator_B_summary{sfx}.json")), "w") as f:
        json.dump(summ, f, indent=1, default=float)
        f.write("\n")
    log(json.dumps(pf, indent=1, default=str))
    return sdf, mdf, summ


def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 12, "font.weight": "bold", "axes.labelweight": "bold", "axes.titleweight": "bold"})
    return plt


def _bold(ax):
    ax.figure.canvas.draw()
    for t in ax.get_xticklabels() + ax.get_yticklabels():
        t.set_fontweight("bold")
    ax.grid(alpha=0.3)


UNITS = {"V1": ("TWh", 1e-6), "E1": ("$M", 1e-6), "R4": ("on/offs", 1.0), "N4": ("line-h", 1.0)}


def _assert_frozen(track, mdf, sdf):
    """Recompute every HV fraction from the wave tables and the frozen truth, every single-run regret from the truth; assert == csv."""
    emu = load_emulator(track)
    objs, R = emu["objs"], emu["R"]
    hb = json.load(open(extras_path(track)))["best_known"]["hv_best_known"]
    n = 0
    for s in LANES:
        Fa = [np.asarray(emu["P"]["start_set"]["f"], float)]
        for k in ROUNDS:
            w = f"methods_E_EMU_{TRACKS[track]['tag']}_s{s}_r{k}"
            tab = pd.read_csv(os.path.join(ROOT, "waves", w, "objectives_EMULATOR.csv"))
            dm = pd.read_csv(os.path.join(ROOT, "waves", w, "design_matrix.csv"), float_precision="round_trip").sort_values("index")
            U = dm[UCOLS].to_numpy(float)
            Fa.append(true_f(track, U)[tab["R1"].to_numpy(float) <= 1.0])
            row = mdf[(mdf.seed_id == s) & (mdf["round"] == k)]
            assert len(row) == 1 and abs(hv(np.vstack(Fa), R) / hb - float(row["hv_true_frac_best"].iloc[0])) <= 1e-8, (s, k)
            n += 1
    for _, r in sdf[sdf["round"] >= 0].iterrows():
        f = emu["f"][r["objective"]]
        reg = (f(np.asarray([json.loads(r["best_obs_u"])]))[0] - r["f_star"]) / r["regret_unit"]
        assert abs(reg - float(r["regret_best_obs_unit"])) <= 1e-6 * max(1, abs(reg))
        n += 1
    return n


def figs(track, log=print):
    T = TRACKS[track]
    objs, sfx, M = T["objectives"], T["sfx"], len(T["objectives"])
    plt = _plt()
    mdf = pd.read_csv(os.path.join(HERE, f"emulator_B_multi{sfx}.csv"))
    sdf = pd.read_csv(os.path.join(HERE, f"emulator_B_single{sfx}.csv"))
    kdf = pd.read_csv(os.path.join(HERE, f"emulator_B_knees{sfx}.csv"))
    X = json.load(open(extras_path(track)))
    emu = load_emulator(track)
    R = emu["R"]
    n = _assert_frozen(track, mdf, sdf)
    log(f"[assert {track}] {n} csv numbers recomputed from the waves and the frozen truth")
    cols = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    os.makedirs(FIGS, exist_ok=True)
    # ---- fig_B_front: pairwise projection grid ----
    pairs = [(i, j) for i in range(M) for j in range(i + 1, M)]
    fig, axes = plt.subplots(1, len(pairs), figsize=(6.4 * len(pairs), 6.0), squeeze=False)
    Fb = np.asarray(X["best_known"]["front"], float)
    F0 = np.asarray(emu["P"]["start_set"]["f"], float)
    assert nd_mask(Fb).all() and np.isfinite(Fb).all()
    for a, (i, j) in enumerate(pairs):
        ax = axes[0, a]
        ui, uj = UNITS[objs[i]], UNITS[objs[j]]
        ax.scatter(Fb[:, i] * ui[1], Fb[:, j] * uj[1], s=5, color="0.55", alpha=0.6, label=f"best-known front ({len(Fb)}; projection)", zorder=1)
        ax.scatter(F0[:, i] * ui[1], F0[:, j] * uj[1], s=28, marker="^", color="tab:green", edgecolor="k", lw=0.4, label="48 starts (true f)", zorder=3)
        for s in LANES:
            U, F = lane_designs(track, s)
            ax.scatter(F[:, i] * ui[1], F[:, j] * uj[1], s=16, color=cols[s], alpha=0.85, label=f"lane {s} r1–r4 (32)", zorder=4)
        k2 = kdf[(kdf.front == "best_known") & (kdf.knee == "K2") & kdf.projection.str.startswith("M-general")]
        if len(k2):
            ax.plot(k2[f"f_{objs[i]}"] * ui[1], k2[f"f_{objs[j]}"] * uj[1], "D", color="0.2", ms=13, mfc="none", mew=1.8, zorder=6, label="best-known K2 (M-general)")
        for s in LANES:
            k2 = kdf[(kdf.front == f"lane{s}") & (kdf.knee == "K2") & kdf.projection.str.startswith("M-general")]
            if len(k2):
                ax.plot(k2[f"f_{objs[i]}"] * ui[1], k2[f"f_{objs[j]}"] * uj[1], "s", color=cols[s], ms=11, mfc="none", mew=1.8, zorder=6,
                        label="lane K2 knees (hollow squares)" if s == 0 else None)
        tag = f"{objs[i]}x{objs[j]}"
        k1 = kdf[(kdf.front == "best_known") & (kdf.knee == "K1") & (kdf.projection == tag)]
        if len(k1):
            ax.plot(k1[f"f_{objs[i]}"] * ui[1], k1[f"f_{objs[j]}"] * uj[1], "*", color="gold", ms=18, mec="k", zorder=7, label=f"best-known K1 on {tag}")
        ax.axvline(R[i] * ui[1], color="firebrick", ls="--", lw=1.1); ax.axhline(R[j] * uj[1], color="firebrick", ls="--", lw=1.1)
        ax.set_xlabel(f"f_{objs[i]} ({ui[0]}; EMULATOR truth)"); ax.set_ylabel(f"f_{objs[j]} ({uj[0]}; EMULATOR truth)")
        ax.set_title(f"{LABEL} {track}: {objs[i]} x {objs[j]} projection (dashed = R)", fontsize=11)
        if a == 0:
            ax.legend(fontsize=7, loc="best")
        _bold(ax)
    fig.suptitle(f"{LABEL} — {T['name']}: best-known front, starts, lane designs and knees (pairwise projections of the M = {M} front)\n"
                 "grey best-known points beyond the dashed R lines are shown unclipped (they count for the front, not for the HV)", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(out(os.path.join(FIGS, f"fig_B_front{sfx}.png")), dpi=130)
    plt.close(fig)
    # ---- fig_B_hv ----
    fig, ax = plt.subplots(figsize=(9.5, 6))
    rk = np.arange(5)
    for name, c_, lab in (("uniform", "0.6", "i.i.d. uniform"), ("vertices", "tab:orange", "random vertices"), ("plugin_random", "tab:purple", "plug-in front, random 32")):
        b = X["baselines"][name]
        ax.fill_between(rk, b["p5"], b["p95"], color=c_, alpha=0.18, label=f"{lab} p5–p95 (n = {b['n_rep']})")
        ax.plot(rk, b["p50"], "--", color=c_, lw=1.3)
    ps = X["baselines"]["plugin_spread"]["p50"]
    ax.plot(rk, ps, "k:", lw=2, label="plug-in spread (deterministic, no exploration)")
    for s in LANES:
        d = mdf[(mdf.seed_id == s)].sort_values("round")
        v = d["hv_true_frac_best"].to_numpy(float)
        assert len(v) == 5 and np.isfinite(v).all() and np.all(np.diff(v) >= -1e-12)
        ax.plot(d["round"], v, "o-", color=cols[s], lw=2, ms=6, label=f"qNEHVI lane {s} (r4 {v[-1]:.3f})")
    ax.axhline(1.0, color="firebrick", ls="--", lw=1)
    ax.set_xlabel("round (8 designs each; 48 starts at r0)"); ax.set_ylabel("true-f HV / best-known HV")
    ax.set_xticks(rk)
    ax.set_title(f"{LABEL} {track}: HV fraction per round, 5 lanes vs matched-budget baselines (M = {M})", fontsize=11)
    ax.legend(fontsize=8, loc="lower right")
    _bold(ax)
    fig.tight_layout()
    fig.savefig(out(os.path.join(FIGS, f"fig_B_hv{sfx}.png")), dpi=130)
    plt.close(fig)
    # ---- fig_B_knee: K2 station MW per lane + plug-in; and the projection K1s ----
    pm = np.asarray([float(s["gen_pmax"]) for s in json.load(open(T["ds"]))["sites"]], float)
    projs = [p for p in kdf.projection.unique() if not p.startswith("M-general")]
    fig, axes = plt.subplots(1, 1 + len(projs), figsize=(7.2 * (1 + len(projs)), 5.6), squeeze=False)
    x = np.arange(6)
    names = [f"lane{s}" for s in LANES] + ["plugin"]
    labels = [f"lane {s}" for s in LANES] + ["plug-in"]
    for a, proj in enumerate(["M-general (all objectives)"] + projs):
        ax = axes[0, a]
        kd = "K2" if a == 0 else "K1"
        w = 0.8 / len(names)
        ax.bar(x, pm, width=0.86, color="none", edgecolor="black", lw=1.6, label="pmax (hollow)", zorder=1)
        for i, (nm, lab) in enumerate(zip(names, labels)):
            r = kdf[(kdf.front == nm) & (kdf.knee == kd) & (kdf.projection == proj)]
            if not len(r):
                continue
            r = r.iloc[0]
            mw = np.asarray([r[f"mw_{s}"] for s in SITES], float)
            assert np.allclose(mw, np.asarray([r[f"u_{s}"] for s in SITES], float) * pm, rtol=1e-8)
            ax.bar(x - 0.4 + w * (i + 0.5), mw, width=w, color=cols[i] if nm != "plugin" else "black", zorder=2,
                   label=f"{lab} {kd} (" + ", ".join(f"{o} {r[f'f_{o}'] * UNITS[o][1]:.4g}" for o in objs) + ")")
        ax.set_xticks(x); ax.set_xticklabels([f"site {s}" for s in SITES], fontsize=9)
        ax.set_ylabel(f"PEM MW at the {kd} knee (u x pmax)")
        ax.set_title(f"{LABEL} {track}: {kd} knee station MW — {proj}", fontsize=10.5)
        ax.legend(fontsize=6.5, ncol=1)
        _bold(ax)
    fig.suptitle(f"{LABEL} — {T['name']}\nknees of the lane and plug-in fronts (K2 = closest to utopia, M-general; K1 = chord, on 2-D projections with V1 or E1)", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(out(os.path.join(FIGS, f"fig_B_knee{sfx}.png")), dpi=130)
    plt.close(fig)
    # ---- fig_B_calibration ----
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.4))
    cm = mdf[mdf["round"] >= 1]
    for j, o in enumerate(objs):
        cov = cm[f"{o}_cov95"].to_numpy(float)
        rz = cm[f"{o}_rms_z"].to_numpy(float)
        assert np.isfinite(cov).all() and np.isfinite(rz).all() and len(cov) == 20
        xs = np.arange(len(cov)) + j * 0.25 - 0.25
        axes[0].plot(xs, cov, "o", color=cols[j], ms=6, label=f"{o} multi (min {int(cov.min())}; C2 fires {int((cov <= 4).sum())})")
        axes[1].plot(xs, rz, "o", color=cols[j], ms=6, label=f"{o} multi (median {np.median(rz):.2f})")
        sb = sdf[(sdf.objective == o) & (sdf.method == "bo") & (sdf["round"] >= 1)]
        if len(sb):
            xs2 = 20 + np.arange(len(sb)) + j * 0.25 - 0.25
            axes[0].plot(xs2, sb["cov95"], "s", color=cols[j], ms=6, mfc="none", label=f"{o} single-objective BO")
            axes[1].plot(xs2, sb["rms_z"], "s", color=cols[j], ms=6, mfc="none")
    axes[0].axhline(4.5, color="firebrick", ls="--", lw=1.2, label="C2: cov95 <= 4 of 8")
    axes[0].set_ylabel("covered of 8 (95 % total band of the pre-round GP)"); axes[0].set_ylim(-0.3, 8.5)
    axes[1].axhline(1.0, color="0.3", ls=":", lw=1)
    axes[1].set_ylabel("rms z of the batch")
    for ax in axes:
        ax.set_xlabel("batch (0–19: multi lanes 0–4 x r1–r4;\n20+: single-objective BO seeds x rounds)", fontsize=10)
        ax.legend(fontsize=7.5)
        _bold(ax)
    fig.suptitle(f"{LABEL} — {T['name']}\nper-batch calibration of the BO GPs (q = 8 constants: C2 = cov95 <= 4 of 8, C3 = >= 3 of 8 with |z| > 3)", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(out(os.path.join(FIGS, f"fig_B_calibration{sfx}.png")), dpi=130)
    plt.close(fig)
    log(f"[figs {track}] fig_B_front{sfx}.png fig_B_hv{sfx}.png fig_B_knee{sfx}.png fig_B_calibration{sfx}.png")


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def run_all(track, log=print):
    t0 = time.time()
    fit_emulator(track, log=log)
    for o in TRACKS[track]["new"]:
        for s in SEED_IDS_SINGLE:
            for m in ("bo", "random"):
                run_single(track, o, s, m, log=log)
    log(f"[all {track}] single done ({time.time() - t0:.0f} s)")
    for s in LANES:
        run_multi(track, s, log=log)
    log(f"[all {track}] multi done ({time.time() - t0:.0f} s)")
    emulator_front(track, log=log)
    extras(track, log=log)
    collect(track, log=log)
    figs(track, log=log)
    log(f"[all {track}] done ({time.time() - t0:.0f} s)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["fit-emulator", "single", "multi", "front", "extras", "collect", "figs", "all"])
    ap.add_argument("--track", choices=list(TRACKS), required=True)
    ap.add_argument("--obj")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seeds", default="0,1,2,3,4")
    ap.add_argument("--method", choices=["bo", "random"], default="bo")
    a = ap.parse_args(argv)
    assert not any(os.path.abspath(HERE).startswith(f + os.sep) for f in FORBIDDEN)
    if a.cmd == "fit-emulator":
        fit_emulator(a.track)
    elif a.cmd == "single":
        run_single(a.track, a.obj, a.seed, a.method)
    elif a.cmd == "multi":
        for s in [int(x) for x in a.seeds.split(",")]:
            run_multi(a.track, s)
    elif a.cmd == "front":
        emulator_front(a.track)
    elif a.cmd == "extras":
        extras(a.track)
    elif a.cmd == "collect":
        collect(a.track)
    elif a.cmd == "figs":
        figs(a.track)
    elif a.cmd == "all":
        run_all(a.track)
    return 0


if __name__ == "__main__":
    sys.exit(main())
