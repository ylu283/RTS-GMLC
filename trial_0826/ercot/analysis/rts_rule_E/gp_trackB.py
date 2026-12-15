#!/usr/bin/env python3
"""Prompt 71 §1 (v1.1) — GPs for track B = (E1, R4, N4) and the co-equal alternative B′ = (V1, E1, R4).
PROVISIONAL. LOO + repeated 6-fold CV only: the holdout (random_E) is RETIRED (exposure 10/24) and is
never read here.

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python
    $PY analysis/rts_rule_E/gp_trackB.py            # study + CV + commit rule + json + csvs + figures (~25 min)

What runs (prompt 71 §1 as amended by §8.3 / §9.1 / §9.3 / §9.5):
- Data: the 48 grading rows of n0_E (sobol_index 0..47) through `ercot_gp_loader.load(["n0_E"], ids,
  design_space_E_trackB.json)` — never random_E, never pool_standings.
- Objectives studied: V1, E1 (track A's seated ids; their committed entries are COPIED VERBATIM from
  analysis/ercot_gp/committed_configs.json — the study is re-run for them only to draw the curves and to assert
  the copy reproduces), R4 and N4 (NEW: refit per the 54 Part B procedure at every n in {12, 16, ..., 48}).
- Arm table = `ercot_gp_status.arm_set(y, meas_use)` (m52+std, m52+std+meas iff sigma_c > 0 and df >= 3, rbf+std,
  log1p arms iff eligible); selection by LOO NLPD (> 2 paired se, tie order) = `ercot_gp_status.select` inside
  `ercot_gp_partb.study`; house fit (Adam 700) AND fit v2 (`with fit_v2():` MAP, L-BFGS-B, 16 restarts, 24b priors).
- sigma_c for the v2 noise prior and the measured-floor arm = `seed_floor(ercot_noise_seed.json, id)` (df 16).
  The emulator's noise is a second number: sqrt(diag) of `emulator_E.sigma_c(ids)` on ercot_noise_seed_sigma_c.csv
  (LW-shrunk; applied as is). Both are recorded.
- Commit rule for a NEW objective (prompt 71 §9.3, pre-registered; NOT "24b minus the holdout"): v2 iff
  (i) converged (>= 2 restarts within 1e-3 n nats); (ii) LOO NLPD below the house fit's by > 2 paired se
  (`ercot_gp_status.paired` on the per-point LOO NLPD of the two SELECTED arms at n = 48); (iii) LOO cov95 in
  [43, 48]; (iv) repeated 6-fold CV (8 held out per fold, 10 random partitions, numpy default_rng(71),
  hyperparameters refit on every fold's 40 rows) pooled coverage >= 0.90 and pooled rms z in [0.7, 1.3].
  Else house. (ii)-(iv) are reported for the house fit too.
- n*: `n_star_checks` / `n_star` with all of the track's objectives SEATED (house and v2), reported; the json pins
  n_star = 48 as the prompt states (the emulator start set is the 48 either way).
- Writes ONLY under analysis/rts_rule_E/ (asserted): committed_configs_trackB.json, committed_configs_trackBalt.json,
  design_space_E_trackBalt.json, gp_trackB_*.csv, figs/fig_trackB_*.png.
"""
from __future__ import annotations

import contextlib
import datetime as _dt
import json
import os
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ERCOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (ERCOT, os.path.join(ERCOT, "analysis", "emulator_E"), os.path.join(ERCOT, "analysis", "ercot_gp"),
          os.path.join(ERCOT, "analysis", "methods_E")):
    if p not in sys.path:
        sys.path.insert(0, p)

from analysis.ercot_gp import ercot_gp_status as S  # noqa: E402
from analysis.ercot_gp import ercot_gp_partb as PB  # noqa: E402

import torch  # noqa: E402

torch.set_num_threads(int(os.environ.get("EMU_THREADS", "2")))

LABEL = "PROVISIONAL"
DS_B = os.path.join(HERE, "design_space_E_trackB.json")
DS_BALT = os.path.join(HERE, "design_space_E_trackBalt.json")
CONFIGS_A = os.path.join(ERCOT, "analysis", "ercot_gp", "committed_configs.json")
SEED_JSON = os.path.join(ERCOT, "analysis", "noise_v3", "ercot_noise_seed.json")
SIGMA_C_CSV = os.path.join(ERCOT, "analysis", "noise_v3", "ercot_noise_seed_sigma_c.csv")
POOL_B = os.path.join(ERCOT, "analysis", "pool", "pool_ed1b_v2.csv")
FIGS = os.path.join(HERE, "figs")
OUT_JSON = {"B": os.path.join(HERE, "committed_configs_trackB.json"), "Balt": os.path.join(HERE, "committed_configs_trackBalt.json")}
TRACKS = {"B": ["E1", "R4", "N4"], "Balt": ["V1", "E1", "R4"]}
TRACK_NAME = {"B": "B (RTS criteria, prompt 69) — PROVISIONAL", "Balt": "B′ = (V1, E1, R4) (prompt 69 alternative 1; reviewers split 2–1 on N4 vs V1) — PROVISIONAL"}
ALL = ["V1", "E1", "R4", "N4"]
COPIED = ["V1", "E1"]           # track A's seated ids: committed entries copied verbatim; never refit for the commit
NEW = ["R4", "N4"]              # refit per §1 with the §9.3 commit rule
MONITOR = ["N1"]                # A's co-reported entry carried for the monitor stream
N_STAR_PINNED = 48
CV_PARTITIONS, CV_FOLDS, CV_SEED = 10, 6, 71
CV_COV_MIN, CV_RMSZ = 0.90, (0.7, 1.3)
LOO_BAR = (43, 48)
UNITS = {"V1": ("GWh", 1e-3), "E1": ("$M", 1e-6), "R4": ("on/offs", 1.0), "N4": ("line-h", 1.0)}
COMMIT_RULE = ("prompt 71 §9.3 (pre-registered in v1.1; NOT '24b minus the holdout'): fit v2 is committed iff (i) converged "
               "(>= 2 restarts within 1e-3 n nats of the best MAP); (ii) LOO NLPD below the house fit's by > 2 paired se "
               "(ercot_gp_status.paired on the per-point LOO NLPD of the two SELECTED arms at n = 48); (iii) LOO cov95 in "
               "[43, 48]; (iv) repeated 6-fold CV (8 held out per fold, 10 random partitions, numpy default_rng(71), "
               "hyperparameters refit per fold) pooled coverage >= 0.90 and pooled rms z in [0.7, 1.3]. Else house. "
               "The holdout (random_E) is RETIRED (exposure 10/24) and was not read.")
HOLDOUT_NOTE = "RETIRED (exposure 10/24, plan AMENDMENT 2026-11-24b §4); not scored; track B is graded by LOO + repeated 6-fold CV only"
FORBIDDEN = [os.path.join(ERCOT, d) for d in ("analysis/emulator_E", "analysis/ercot_gp", "analysis/methods_E", "waves")]


def out(path):
    """Every write goes through here: under analysis/rts_rule_E/ and never under a forbidden tree."""
    ap = os.path.abspath(path)
    assert ap.startswith(HERE + os.sep), ap
    assert not any(ap.startswith(f + os.sep) for f in FORBIDDEN), ap
    assert "random_E" not in ap
    os.makedirs(os.path.dirname(ap), exist_ok=True)
    return ap


def _forbidden(*a, **k):
    raise RuntimeError("prompt 71: ercot_gp_partb.run / run_v2 are never called (holdout retired)")


PB.run = _forbidden
PB.run_v2 = _forbidden


# --------------------------------------------------------------------------- #
# inputs
# --------------------------------------------------------------------------- #

def grading(ds_path=DS_B, ids=ALL):
    """The 48 grading rows (sobol 0..47) of n0_E; U (48, 6), Y frame, sobol index, sites."""
    from analysis.ercot_gp.ercot_gp_loader import load, read_design_space
    ds = read_design_space(ds_path)
    _, U, Y, meta = load(["n0_E"], ids, ds_path)
    assert "random_E" not in " ".join(map(str, meta["wave"].unique()))
    sob = pd.to_numeric(meta["sobol_index"], errors="coerce")
    k = sob.notna() & (sob < 48)
    assert int(k.sum()) == 48 and not meta["suspect"][k].any(), "n0_E grading tier: 48 non-SUSPECT rows"
    order = np.argsort(sob[k].to_numpy())
    idx = U.index[k][order]
    U, Y = U.loc[idx], Y.loc[idx]
    sobv = sob.loc[idx].to_numpy(int)
    assert sorted(sobv) == list(range(48))
    for o in ids:
        assert np.ptp(Y[o].to_numpy(float)) > 0, f"{o} has zero range on the 48 (DEAD)"
    sites = [s["site"] for s in ds["sites"]]
    return ds, U.to_numpy(float), Y, sobv, sites, [str(x) for x in idx]


def sigma_c_emulator(ids):
    import emulator_E as em
    Sm = em.sigma_c(ids)
    return {o: float(np.sqrt(Sm[i, i])) for i, o in enumerate(ids)}, Sm


def bars():
    t = pd.read_csv(POOL_B).set_index("id")
    out_ = {}
    for o in ALL + MONITOR:
        assert o in t.index, f"pool_ed1b_v2.csv has no row {o}"
        out_[o] = float(t.loc[o, "B_j"])
    return out_


def write_balt_design_space(src=DS_B, dst=DS_BALT):
    """design_space_E_trackBalt.json = the track-B json with V1 seated instead of N4 (B′ = (V1, E1, R4))."""
    with open(src) as f:
        ds = json.load(f)
    st = "PROVISIONAL (prompt 71 B′ = prompt-69 alternative 1 (V1, E1, R4); the three acceptance reviewers split 2–1 on N4 vs V1)"
    ds["objectives"] = {"V1": {"seat": "V", "status": st}, "E1": {"seat": "E", "status": st}, "R4": {"seat": "R", "status": st}}
    ds["M"] = 3
    ds["co_reported"] = {"N4": {"status": f"track-B seat displaced under B′; co-reported ({st})"},
                         "N1": {"status": f"co-reported under B′ ({st}); track A: PRE-REGISTERED (v1), co-reported"}}
    ds["objective_rule"] = "prompt 71 B′ (prompt 69 alternative 1, RTS criteria); PROVISIONAL; track A = AMENDMENT 2026-11-24; track B = prompt 69"
    p = out(dst)
    with open(p, "w") as f:
        json.dump(ds, f, indent=2)
        f.write("\n")
    from analysis.ercot_gp.ercot_gp_loader import read_design_space
    import common_E as ce
    assert list(read_design_space(p)["objectives"]) == TRACKS["Balt"]
    assert ce.DesignSpace(p).objectives_json == TRACKS["Balt"]
    return p


# --------------------------------------------------------------------------- #
# study (house + v2), CV, commit rule
# --------------------------------------------------------------------------- #

def _fit_ctx(fit):
    return PB.fit_v2() if fit == "v2" else contextlib.nullcontext()


def run_study(U, Y, sob, sites, seed, log=print):
    """Both fit definitions, every objective in ALL: rows (training-size study) and winners {obj: {n: ...}}."""
    rows, winners, arms_by, sig, dfs, uses = [], {}, {}, {}, {}, {}
    t0 = time.time()
    for o in ALL:
        y = Y[o].to_numpy(float)
        sig[o], dfs[o], uses[o] = PB.seed_floor(seed, o)
        arms_by[o] = S.arm_set(y, uses[o])
        winners[o] = {}
        for fit in ("house", "v2"):
            with _fit_ctx(fit):
                r, _, w = PB.study(U, y, sob, arms_by[o], sig[o], o, "seated", sites, explore=False)
            for x in r:
                x["fit"] = fit
            rows += r
            winners[o][fit] = w
            log(f"[study {fit}] {o}: arms {[a.name for a in arms_by[o]]}; selected { {n: w[n]['arm'].name for n in PB.N_GRID} } "
                f"({time.time() - t0:.0f} s)")
    df = pd.DataFrame(rows)
    return df, winners, arms_by, sig, dfs, uses


def cv_partitions(n=48, k=CV_FOLDS, n_part=CV_PARTITIONS, seed=CV_SEED):
    """The repeated k-fold partitions: `n_part` random permutations of range(n) from one numpy default_rng(seed)
    stream, each reshaped into k folds of n/k held-out rows. Returns a list of (n_part) lists of k sorted index arrays."""
    assert n % k == 0
    rng = np.random.default_rng(seed)
    out_ = []
    for _ in range(n_part):
        perm = rng.permutation(n)
        out_.append([np.sort(f) for f in perm.reshape(k, n // k)])
    return out_


def cv6(U, y, arm, sig, fit, n_part=CV_PARTITIONS, k=CV_FOLDS, seed=CV_SEED):
    """Repeated k-fold CV: `n_part` random partitions of the 48 rows into k folds of 48/k (default_rng(seed), one
    stream per call so every objective / definition sees the same partitions); hyperparameters refit on every
    training fold; held-out z = (t - mu) / sd with the noise-inclusive predictive sd (gp.predict_t). Returns the
    pooled summary and the per-point rows."""
    U, y = np.asarray(U, float), np.asarray(y, float)
    n = len(y)
    assert n % k == 0 and n == 48
    pts, per_part = [], []
    with _fit_ctx(fit):
        for p, folds in enumerate(cv_partitions(n, k, n_part, seed)):
            zp = []
            for j in range(k):
                te = folds[j]
                tr = np.setdiff1d(np.arange(n), te)
                assert len(te) == n // k and len(tr) == n - n // k
                gp = S.fit(U[tr], y[tr], arm, sig)
                mu, sd = gp.predict_t(U[te])
                t = np.log1p(y[te]) if arm.transform == "log1p" else y[te]
                z = (t - mu) / sd
                med = np.expm1(mu) if arm.transform == "log1p" else mu
                conv = getattr(gp, "converged", None)
                for i_, zz, m_, s_, yy in zip(te, z, med, sd, y[te]):
                    pts.append({"partition": p, "fold": j, "row": int(i_), "y": float(yy), "pred_median": float(m_),
                                "pred_sd_t": float(s_), "z": float(zz), "converged": conv})
                zp.append(z)
            zp = np.concatenate(zp)
            per_part.append({"partition": p, "cov95": float(np.mean(np.abs(zp) <= 1.96)), "rms_z": float(np.sqrt(np.mean(zp ** 2)))})
    pdf = pd.DataFrame(pts)
    z = pdf["z"].to_numpy(float)
    err = pdf["pred_median"].to_numpy(float) - pdf["y"].to_numpy(float)
    summ = {"n_points": int(len(pdf)), "pooled_cov95": float(np.mean(np.abs(z) <= 1.96)), "pooled_rms_z": float(np.sqrt(np.mean(z ** 2))),
            "pooled_mean_z": float(z.mean()), "pooled_rmse": float(np.sqrt(np.mean(err ** 2))),
            "cov95_by_partition": [r["cov95"] for r in per_part], "rms_z_by_partition": [r["rms_z"] for r in per_part],
            "n_fits": int(n_part * k), "n_unconverged_fits": int((~pdf.drop_duplicates(["partition", "fold"])["converged"].fillna(True).astype(bool)).sum()),
            "partitions": n_part, "folds": k, "held_out_per_fold": n // k, "rng": f"numpy default_rng({seed})",
            "pass_cov": bool(np.mean(np.abs(z) <= 1.96) >= CV_COV_MIN),
            "pass_rmsz": bool(CV_RMSZ[0] <= np.sqrt(np.mean(z ** 2)) <= CV_RMSZ[1])}
    summ["pass"] = bool(summ["pass_cov"] and summ["pass_rmsz"])
    return summ, pdf


def commit_rule(w_house, w_v2, cv_house, cv_v2):
    """The §9.3 rule on the two SELECTED arms at n = 48. Returns (verdict, detail)."""
    lh, lv = w_house["loo"], w_v2["loo"]
    dm, se = S.paired(lv["nlpd_pts"], lh["nlpd_pts"])
    gp = w_v2["gp"]
    c = {"i_converged": bool(gp.converged), "n_within_tol": int(gp.n_within_tol), "mode_gap_nats": float(gp.mode_gap_nats),
         "ii_nlpd_v2": float(lv["metrics"]["nlpd"]), "ii_nlpd_house": float(lh["metrics"]["nlpd"]),
         "ii_paired_diff": float(dm), "ii_paired_se": float(se), "ii_pass": bool(dm < -S.SE_MULT * se),
         "iii_cov95_v2": int(lv["metrics"]["cov95"]), "iii_cov95_house": int(lh["metrics"]["cov95"]),
         "iii_pass": bool(LOO_BAR[0] <= lv["metrics"]["cov95"] <= LOO_BAR[1]),
         "iii_pass_house": bool(LOO_BAR[0] <= lh["metrics"]["cov95"] <= LOO_BAR[1]),
         "iv_cv_v2": {k: v for k, v in cv_v2.items() if not k.endswith("by_partition")},
         "iv_cv_house": {k: v for k, v in cv_house.items() if not k.endswith("by_partition")},
         "iv_pass": bool(cv_v2["pass"]), "iv_pass_house": bool(cv_house["pass"]),
         "house_vs_v2_paired_diff": float(-dm), "house_arm": w_house["arm"].name, "v2_arm": w_v2["arm"].name}
    c["v2_pass_all"] = bool(c["i_converged"] and c["ii_pass"] and c["iii_pass"] and c["iv_pass"])
    verdict = "v2" if c["v2_pass_all"] else "house"
    c["verdict"] = verdict
    c["rule"] = COMMIT_RULE
    return verdict, c


def _entry_from_fit(o, w, fit, sig, df_, use, sites, extra):
    a, gp, lo = w["arm"], w["gp"], w["loo"]
    h = PB.hyper(gp)
    m = lo["metrics"]
    e = {"cfg": list(a.cfg), "arm": a.name, "seated": True, "role": "seated",
         "floor": float(sig) if a.floor_mode == "measured" else 0.0, "floor_rule": PB.FLOOR_RULE,
         "measured_floor_used": a.floor_mode == "measured", "measured_arm_included": bool(use),
         "sigma_c": float(sig), "sigma_c_df": int(df_),
         "loo_nlpd_mean": float(m["nlpd"]), "loo_rmse": float(m["rmse"]), "loo_cov95": [int(m["cov95"]), 48],
         "loo_rms_z": float(m["rms_z"]), "loo_r2": float(m["r2"]), "loo_rmse_pct_range": float(m["rmse_pct_range"]),
         "holdout": HOLDOUT_NOTE, "n_star": N_STAR_PINNED,
         "hyperparameters": {"lengthscales_u": dict(zip(sites, h["ls_u"])), "outputscale_sd_t": h["outputscale_sd_t"],
                             "noise_sd_raw": h["noise_sd_raw"], "noise_over_sigma_c": h["noise_sd_raw"] / sig if sig > 0 else None,
                             "noise_at_floor": h["noise_at_floor"], "mean_const_std": h["mean_const_std"]}}
    if fit == "v2":
        e.update({"fit_definition": "v2 (AMENDMENT 2026-11-24b fit; prompt 71 §9.3 commit rule, LOO + repeated 6-fold CV)",
                  "fit_spec": PB.V2_SPEC, "converged": bool(gp.converged), "n_within_tol": int(gp.n_within_tol),
                  "mode_gap_nats": float(gp.mode_gap_nats), "gap_second_nats": float(gp.gap_second_nats)})
    else:
        e.update({"fit_definition": "house (prompt 71 §9.3 fallback; D-1025 FlexGP, bogp.train_gp Adam 700 lr 0.01, float32, torch.manual_seed(0))",
                  "fit_spec": "house: FlexGP (D-1025 common.py), Adam 700 steps lr 0.01, float32, torch.manual_seed(0), inferred noise, floor per arm",
                  "converged": None, "mode_gap_nats": None})
    e.update(extra)
    return e


def build_configs(track, winners, sig, dfs, uses, sites, cvs, rules, sce, Bj, nstar, ds_path, A):
    objs_seated = TRACKS[track]
    co = [o for o in ALL + MONITOR if o not in objs_seated]
    objd, copied = {}, []
    for o in objs_seated + co:
        if o in NEW:
            verdict, c = rules[o]
            w = winners[o][verdict][48]
            alt = "house" if verdict == "v2" else "v2"
            wa = winners[o][alt][48]
            ha = PB.hyper(wa["gp"])
            alt_info = {"arm": wa["arm"].name, "cfg": list(wa["arm"].cfg), "loo_nlpd_mean": float(wa["loo"]["metrics"]["nlpd"]),
                        "loo_rmse": float(wa["loo"]["metrics"]["rmse"]), "loo_cov95": [int(wa["loo"]["metrics"]["cov95"]), 48],
                        "loo_rms_z": float(wa["loo"]["metrics"]["rms_z"]),
                        "hyperparameters": {"lengthscales_u": dict(zip(sites, ha["ls_u"])), "outputscale_sd_t": ha["outputscale_sd_t"],
                                            "noise_sd_raw": ha["noise_sd_raw"], "noise_over_sigma_c": ha["noise_sd_raw"] / sig[o] if sig[o] > 0 else None},
                        "cv6": {k: v for k, v in cvs[o][alt].items()}}
            if alt == "v2":
                alt_info.update({"converged": bool(wa["gp"].converged), "mode_gap_nats": float(wa["gp"].mode_gap_nats),
                                 "n_within_tol": int(wa["gp"].n_within_tol), "fit_spec": PB.V2_SPEC})
            e = _entry_from_fit(o, w, verdict, sig[o], dfs[o], uses[o], sites,
                                {"commit_rule": c, "cv6": cvs[o][verdict], f"{alt}_result": alt_info,
                                 "sigma_c_emulator_sd": sce[o], "B_j": Bj[o], "n_star_computed": nstar,
                                 "provenance": "prompt 71, PROVISIONAL, LOO only (plus repeated 6-fold CV; holdout retired)"})
            e["seated"], e["role"] = (o in objs_seated), ("seated" if o in objs_seated else "co-reported")
        else:
            e = json.loads(json.dumps(A["objectives"][o]))            # verbatim copy (config, fit_definition, hyperparameters)
            e["seated"], e["role"] = (o in objs_seated), ("seated" if o in objs_seated else "co-reported")
            e["track_role_note"] = (f"entry copied verbatim from analysis/ercot_gp/committed_configs.json (track A, {A['generated_utc']}); "
                                    f"only `seated` / `role` reflect track {track} (not refit; holdout numbers are A's)")
            e["sigma_c_emulator_sd"] = sce.get(o)
            e["B_j"] = Bj.get(o)
            copied.append(o)
        objd[o] = e
    with open(ds_path) as f:
        ds = json.load(f)
    doc = {"identity": "v3", "design_space_version": ds["contract_version"], "design_space": os.path.relpath(ds_path, ERCOT),
           "track": TRACK_NAME[track], "label": LABEL, "M": len(objs_seated),
           "objectives_seated": objs_seated, "co_reported": co, "copied_from_A": copied, "new_objectives": [o for o in objs_seated if o in NEW],
           "n0_tier_recommended": N_STAR_PINNED, "n_star": N_STAR_PINNED,
           "n_star_rule": PB.N_STAR_RULE, "n_star_computed": nstar,
           "n_star_note": f"n_star pinned at {N_STAR_PINNED} by prompt 71 §1.5 (the emulator start set is the 48 grading rows); the rule's own value per fit definition is in n_star_computed",
           "E-D7_decided": None, "holdout_tiers": [], "holdout_bar": list(LOO_BAR), "holdout": HOLDOUT_NOTE,
           "committed_cfg_is": "copied ids: track A's committed entry verbatim; new ids: the arm selected (plan §5 rule) at n = 48 under the fit definition chosen by the prompt-71 §9.3 rule",
           "fit_definition_amendment": "plan AMENDMENT 2026-11-24b (fit v2 definition) + prompt 71 §9.3 commit rule (LOO + repeated 6-fold CV; the holdout step is retired)",
           "fit_v2_spec": PB.V2_SPEC, "commit_rule": COMMIT_RULE,
           "sigma_c_sources": {"sigma_c": "ercot_gp_partb.seed_floor(analysis/noise_v3/ercot_noise_seed.json, id) — v2 noise prior and the measured-floor arm (df 16)",
                               "sigma_c_emulator_sd": "sqrt(diag) of emulator_E.sigma_c(ids) on analysis/noise_v3/ercot_noise_seed_sigma_c.csv (LW-shrunk, symmetrised, PSD-asserted) — the emulator chatter"},
           "provenance": "prompt 71, PROVISIONAL, LOO only",
           "generated_utc": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"), "objectives": objd}
    return doc


# --------------------------------------------------------------------------- #
# reproduction asserts for the copied ids
# --------------------------------------------------------------------------- #

def assert_reproduces_A(winners, sites, A, log=print):
    """The study's n = 48 fits of V1 / E1 / N4 must reproduce track A's committed record (the copy is the same model)."""
    chk = {}
    for o, fit, src in (("V1", "house", A["objectives"]["V1"]), ("E1", "v2", A["objectives"]["E1"]),
                        ("V1", "v2", A["objectives"]["V1"]["v2_result"]), ("E1", "house", A["objectives"]["E1"]["house_fit_commit"]),
                        ("N4", "house", A["objectives"]["N4"]), ("N4", "v2", A["objectives"]["N4"]["v2_result"])):
        w = winners[o][fit][48]
        h = PB.hyper(w["gp"])
        assert w["arm"].name == src["arm"], (o, fit, w["arm"].name, src["arm"])
        ls = np.asarray([src["hyperparameters"]["lengthscales_u"][s] for s in sites], float)
        rel_ls = float(np.max(np.abs(np.asarray(h["ls_u"]) / ls - 1)))
        rel_rmse = abs(w["loo"]["metrics"]["rmse"] / float(src["loo_rmse"]) - 1)
        tol = 1e-3
        assert rel_ls <= tol and rel_rmse <= tol, (o, fit, rel_ls, rel_rmse)
        assert int(w["loo"]["metrics"]["cov95"]) == int(src["loo_cov95"][0]), (o, fit)
        assert abs(w["loo"]["metrics"]["nlpd"] - float(src["loo_nlpd_mean"])) <= 1e-3, (o, fit)
        chk[f"{o}_{fit}"] = {"ls_u_max_rel_diff": rel_ls, "loo_rmse_rel_diff": rel_rmse, "loo_cov95": int(w["loo"]["metrics"]["cov95"])}
        log(f"[reproduce A] {o} {fit} {w['arm'].name}: ls rel {rel_ls:.1e}, rmse rel {rel_rmse:.1e}, cov95 {w['loo']['metrics']['cov95']} == A")
    return chk


# --------------------------------------------------------------------------- #
# figures (bold labels AND ticks; assert-before-draw)
# --------------------------------------------------------------------------- #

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


def fig_parity(loo_df, summ, committed_def, path):
    """Rows: committed definition (top), the other definition (bottom); columns: V1, E1, R4, N4. LOO parity with the
    95 % (noise-inclusive) band; cov95, rms z and NLPD printed from the summary csv (asserted == the rows)."""
    from matplotlib.ticker import MaxNLocator, ScalarFormatter
    plt = _plt()
    fig, axes = plt.subplots(2, len(ALL), figsize=(5.4 * len(ALL), 10.2), squeeze=False)
    for j, o in enumerate(ALL):
        for i, which in enumerate(("committed", "other")):
            fit = committed_def[o] if which == "committed" else ("house" if committed_def[o] == "v2" else "v2")
            d = loo_df[(loo_df.objective == o) & (loo_df.fit == fit)].sort_values("row")
            s = summ[(summ.objective == o) & (summ.fit == fit)].iloc[0]
            y, mu, sd = d["y"].to_numpy(float), d["loo_mean"].to_numpy(float), d["loo_sd"].to_numpy(float)
            assert len(d) == 48 and np.isfinite(y).all() and np.isfinite(mu).all() and (sd > 0).all(), (o, fit)
            z = (y - mu) / sd
            assert int((np.abs(z) <= 1.96).sum()) == int(s["loo_cov95"]), (o, fit)
            assert abs(np.sqrt(np.mean(z ** 2)) - float(s["loo_rms_z"])) <= 1e-6
            unit, k = UNITS[o]
            ax = axes[i, j]
            lo, hi = mu - 1.96 * sd, mu + 1.96 * sd
            inside = (lo <= y) & (y <= hi)
            ax.vlines(y * k, lo * k, hi * k, color="C0", alpha=0.3, lw=5, label="95 % LOO band (noise incl.)")
            ax.plot(y[inside] * k, mu[inside] * k, "o", color="k", ms=4, label="inside")
            ax.plot(y[~inside] * k, mu[~inside] * k, "o", color="C3", ms=6, label=f"outside ({int((~inside).sum())})")
            lim = np.array([min(y.min(), lo.min()), max(y.max(), hi.max())]) * k
            ax.plot(lim, lim, "--", color="0.3", lw=1.2, label="1:1")
            tag = "COMMITTED" if which == "committed" else "not committed"
            ax.set_title(f"{o} {s['arm']} {fit} ({tag})\nLOO cov95 {int(s['loo_cov95'])}/48 [43, 48]; rms z {s['loo_rms_z']:.2f}; NLPD {s['loo_nlpd']:.3f}",
                         fontsize=10.5)
            ax.set_xlabel(f"observed {o} ({unit})")
            ax.set_ylabel(f"LOO predicted {o} ({unit})")
            for axis in (ax.xaxis, ax.yaxis):
                fm = ScalarFormatter(useOffset=False)
                fm.set_scientific(False)
                axis.set_major_formatter(fm)
            ax.xaxis.set_major_locator(MaxNLocator(5))
            if i == 0 and j == 0:
                ax.legend(fontsize=8, loc="upper left")
            _bold(ax)
    fig.suptitle(f"{LABEL} — track B / B′ GPs: LOO parity on the 48 grading rows\n(top: the committed definition per objective; "
                 "bottom: the other definition; V1 / E1 = track A's commits, R4 / N4 by the prompt-71 §9.3 rule)", fontweight="bold", fontsize=13)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(out(path), dpi=110)
    plt.close(fig)
    return path


def fig_cv(cv_df, summ, path):
    """Repeated 6-fold CV: pooled coverage and rms z per objective x definition (from the per-point csv)."""
    plt = _plt()
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.2))
    xs, labs = [], []
    for j, o in enumerate(ALL):
        for i, fit in enumerate(("house", "v2")):
            d = cv_df[(cv_df.objective == o) & (cv_df.fit == fit)]
            s = summ[(summ.objective == o) & (summ.fit == fit)].iloc[0]
            z = d["z"].to_numpy(float)
            assert len(z) == CV_PARTITIONS * 48 and np.isfinite(z).all(), (o, fit)
            cov, rz = float(np.mean(np.abs(z) <= 1.96)), float(np.sqrt(np.mean(z ** 2)))
            assert abs(cov - float(s["cv6_cov95"])) <= 1e-9 and abs(rz - float(s["cv6_rms_z"])) <= 1e-9
            x = j * 3 + i
            xs.append(x); labs.append(f"{o}\n{fit}")
            per = d.groupby("partition")["z"].apply(lambda v: float(np.mean(np.abs(v) <= 1.96))).to_numpy()
            perz = d.groupby("partition")["z"].apply(lambda v: float(np.sqrt(np.mean(v ** 2)))).to_numpy()
            axes[0].plot([x] * len(per), per, "o", color="0.6", ms=4)
            axes[0].plot([x], [cov], "s", color="C0" if fit == "house" else "C3", ms=10, mec="k")
            axes[1].plot([x] * len(perz), perz, "o", color="0.6", ms=4)
            axes[1].plot([x], [rz], "s", color="C0" if fit == "house" else "C3", ms=10, mec="k")
    axes[0].axhline(CV_COV_MIN, color="firebrick", ls="--", lw=1.2, label="rule (iv): pooled cov95 >= 0.90")
    axes[0].axhline(0.95, color="0.3", ls=":", lw=1)
    axes[1].axhspan(CV_RMSZ[0], CV_RMSZ[1], color="C2", alpha=0.15, label="rule (iv): rms z in [0.7, 1.3]")
    axes[1].axhline(1.0, color="0.3", ls=":", lw=1)
    for ax, yl in zip(axes, ("held-out coverage (|z| <= 1.96)", "held-out rms z")):
        ax.set_xticks(xs); ax.set_xticklabels(labs, fontsize=9)
        ax.set_ylabel(yl)
        ax.set_title("grey = per partition (10), square = pooled (480 held-out points)", fontsize=10)
        ax.legend(fontsize=9)
        _bold(ax)
    fig.suptitle(f"{LABEL} — track B / B′ GPs: the §9.3 criterion (iv), repeated 6-fold CV (10 partitions x 6 folds x 8 held out; "
                 f"hyperparameters refit per fold; default_rng({CV_SEED})), per objective and fit definition", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(out(path), dpi=110)
    plt.close(fig)
    return path


def fig_uncertainty(gps, U0, Y, Bj, sce, sig, loo_df, committed_def, path, log=print):
    """Panels (a)/(b): latent sd / B_j vs distance to the nearest training design for the NEW objectives (R4, N4) —
    the committed GP of each (gp_uncertainty_E panel-a logic: Sobol 2^12, 64 vertices, 48 training designs, u = 0, u = 1;
    `sds` / `nearest_train` imported); panel (f): LOO calibration (|resid| vs LOO sd, both / B_j). Writes the csv first
    and draws from it."""
    from scipy.stats import qmc
    import gp_uncertainty_E as GU
    import emulator_E as em
    objs = NEW
    Us = qmc.Sobol(6, scramble=True, seed=GU.SOBOL_SEED).random(GU.N_SOBOL)
    Uv = em.VERTICES
    blocks = [("sobol", Us), ("vertex", Uv), ("train", U0), ("u_all_zeros", np.zeros((1, 6))), ("u_all_ones", np.ones((1, 6)))]
    hull = em.in_hull(U0, Us)
    rows = []
    for kind, Uq in blocks:
        d = GU.nearest_train(Uq, U0)
        inh = hull if kind == "sobol" else (np.ones(len(Uq), bool) if kind == "train" else em.in_hull(U0, Uq))
        res = {o: GU.sds(gps[o], Uq) for o in objs}
        for i in range(len(Uq)):
            r = {"label": LABEL, "kind": kind, "dist_train": float(d[i]), "in_hull": bool(inh[i])}
            r.update({f"u_{s}": float(Uq[i, j]) for j, s in enumerate(["110", "140", "146", "163", "270", "274"])})
            for o in objs:
                mu, sl, so = res[o]
                r[f"mean_{o}"] = float(mu[i]); r[f"latent_sd_{o}"] = float(sl[i]); r[f"obs_sd_{o}"] = float(so[i])
                r[f"latent_sd_{o}_over_B"] = float(sl[i] / Bj[o]); r[f"obs_sd_{o}_over_B"] = float(so[i] / Bj[o])
            rows.append(r)
    sdf = pd.DataFrame(rows)
    csv = out(os.path.join(HERE, "gp_trackB_uncertainty.csv"))
    sdf.to_csv(csv, index=False, float_format="%.10g")
    sdf = pd.read_csv(csv, float_precision="round_trip")
    summ = {}
    for o in objs:
        col = f"latent_sd_{o}_over_B"
        sob, ver, tr = sdf[sdf.kind == "sobol"], sdf[sdf.kind == "vertex"], sdf[sdf.kind == "train"]
        noise = S.noise_sd(gps[o])[1]
        summ[o] = {"B": Bj[o], "sigma_c_over_B": sig[o] / Bj[o], "emulator_sd_over_B": sce[o] / Bj[o], "noise_sd_over_B": noise / Bj[o],
                   "median_sobol": float(sob[col].median()), "median_in_hull": float(sob[sob.in_hull][col].median()),
                   "median_out_hull": float(sob[~sob.in_hull][col].median()), "n_in_hull": int(sob.in_hull.sum()),
                   "median_vertices": float(ver[col].median()), "max_vertices": float(ver[col].max()),
                   "median_train": float(tr[col].median()), "frac_sobol_gt_1": float((sob[col] > 1).mean()),
                   "frac_sobol_obs_gt_1": float((sob[f"obs_sd_{o}_over_B"] > 1).mean()),
                   "u0": float(sdf[sdf.kind == "u_all_zeros"][col].iloc[0]), "u1": float(sdf[sdf.kind == "u_all_ones"][col].iloc[0])}
        for v in summ[o].values():
            assert np.isfinite(v)
    with open(out(os.path.join(HERE, "gp_trackB_uncertainty_summary.json")), "w") as f:
        json.dump({"label": LABEL, "objectives": summ, "committed_definition": committed_def}, f, indent=1, default=float)
    draw_uncertainty(path, log)
    return summ


def draw_uncertainty(path, log=print):
    """Draw from gp_trackB_uncertainty.csv, gp_trackB_uncertainty_summary.json and gp_trackB_loo.csv (assert-before-draw)."""
    objs = NEW
    sdf = pd.read_csv(os.path.join(HERE, "gp_trackB_uncertainty.csv"), float_precision="round_trip")
    J = json.load(open(os.path.join(HERE, "gp_trackB_uncertainty_summary.json")))
    summ, committed_def = J["objectives"], J["committed_definition"]
    loo_df = pd.read_csv(os.path.join(HERE, "gp_trackB_loo.csv"))
    Bj = {o: summ[o]["B"] for o in objs}
    for o in objs:
        sob = sdf[sdf.kind == "sobol"]
        assert abs(float(sob[f"latent_sd_{o}_over_B"].median()) - summ[o]["median_sobol"]) <= 1e-9
        assert abs(float(sdf[sdf.kind == "vertex"][f"latent_sd_{o}_over_B"].median()) - summ[o]["median_vertices"]) <= 1e-9
    plt = _plt()
    fig, axes = plt.subplots(1, 3, figsize=(21, 6.6))
    for j, o in enumerate(objs):
        ax = axes[j]
        col = f"latent_sd_{o}_over_B"
        m = summ[o]
        sob, ver, tr = sdf[sdf.kind == "sobol"], sdf[sdf.kind == "vertex"], sdf[sdf.kind == "train"]
        u0, u1 = sdf[sdf.kind == "u_all_zeros"].iloc[0], sdf[sdf.kind == "u_all_ones"].iloc[0]
        ax.scatter(sob["dist_train"], sob[col], s=6, color="0.6", alpha=0.5, label=f"Sobol 2^12 (median {m['median_sobol']:.2f})")
        ax.scatter(tr["dist_train"], tr[col], s=18, marker="^", color="tab:green", label=f"48 training designs (median {m['median_train']:.2f})", zorder=3)
        ax.scatter(ver["dist_train"], ver[col], s=40, marker="x", color="black", lw=1.2, label=f"64 vertices (median {m['median_vertices']:.2f})", zorder=5)
        ax.scatter([u0["dist_train"]], [u0[col]], s=90, marker="s", color="tab:red", edgecolor="black", lw=0.8, zorder=7, label=f"u = 0 ({u0[col]:.2f})")
        ax.scatter([u1["dist_train"]], [u1[col]], s=90, marker="D", color="tab:red", edgecolor="black", lw=0.8, zorder=7, label=f"u = 1 ({u1[col]:.2f})")
        ax.axhline(1.0, color="firebrick", ls="--", lw=1)
        ax.axhline(m["noise_sd_over_B"], color="tab:purple", ls=":", lw=1.2)
        ax.text(0.02, 0.97, f"B_j = {m['B']:,.1f}; fitted noise sd / B {m['noise_sd_over_B']:.2f} (dotted)\nsigma_c / B {m['sigma_c_over_B']:.2f}; "
                            f"emulator sd / B {m['emulator_sd_over_B']:.2f}\nmedian sd/B: in hull {m['median_in_hull']:.2f} ({m['n_in_hull']} pts), "
                            f"out of hull {m['median_out_hull']:.2f}\nvertices {m['median_vertices']:.2f}; Sobol with sd/B > 1: {100 * m['frac_sobol_gt_1']:.1f} %",
                transform=ax.transAxes, va="top", fontsize=8.5, fontweight="bold", bbox=dict(facecolor="white", alpha=0.85, lw=0))
        ax.set_xlabel("Euclidean distance (u) to the nearest training design")
        ax.set_ylabel(f"latent sd of {o} / B_{o}")
        ax.set_title(f"({'ab'[j]}) {o} ({committed_def[o]} fit, committed): latent sd / B_j\nvs distance to the nearest training design", fontsize=10.5)
        ax.legend(fontsize=7.5, loc="lower right")
        _bold(ax)
    ax = axes[2]
    cols = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    lim = 0.0
    for j, o in enumerate(objs):
        d = loo_df[(loo_df.objective == o) & (loo_df.fit == committed_def[o])]
        sd_b = d["loo_sd"].to_numpy(float) / Bj[o]
        res_b = np.abs(d["y"].to_numpy(float) - d["loo_mean"].to_numpy(float)) / Bj[o]
        assert len(d) == 48 and np.isfinite(sd_b).all() and np.isfinite(res_b).all()
        z = (d["y"].to_numpy(float) - d["loo_mean"].to_numpy(float)) / d["loo_sd"].to_numpy(float)
        ax.scatter(sd_b, res_b, s=30, color=cols[j], edgecolor="black", lw=0.4,
                   label=f"{o} {committed_def[o]} (LOO cov95 {int((np.abs(z) <= 1.96).sum())}/48, rms z {np.sqrt(np.mean(z ** 2)):.2f})")
        lim = max(lim, sd_b.max(), res_b.max())
    xx = np.linspace(0, lim * 1.05, 2)
    ax.plot(xx, xx, "-", color="0.4", lw=1, label="|resid| = sd")
    ax.plot(xx, 1.96 * xx, "--", color="0.4", lw=1, label="|resid| = 1.96 sd")
    ax.set_xlim(0, lim * 1.05); ax.set_ylim(0, lim * 1.05)
    ax.set_xlabel("LOO predictive sd (noise-inclusive) / B_j")
    ax.set_ylabel("|LOO residual| / B_j")
    ax.set_title("(f) LOO calibration of the committed R4 / N4 GPs\n48 training designs", fontsize=10.5)
    ax.legend(fontsize=8)
    _bold(ax)
    fig.suptitle(f"{LABEL} — posterior sd of the NEW track-B GPs (R4, N4) in B_j units (gp_uncertainty_E panels a / b / f logic)", fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(out(path), dpi=130)
    plt.close(fig)
    log(f"[fig] {os.path.relpath(path, ERCOT)}")


# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #

def refuse_if_amended_by_prompt_76(force=False):
    """prompt 76 (2026-12-15): committed_configs_trackB.json carries the N4 v3-S2 commit (r3 onward). main() rebuilds the
    json from the n = 48 study and would overwrite it with the v2 state. Refuse unless --force is passed."""
    p = OUT_JSON["B"]
    if force or not os.path.isfile(p):
        return
    with open(p) as f:
        cur = json.load(f)
    if "prompt 76" in str(cur.get("fit_definition_amendment", "")):
        raise SystemExit(f"REFUSED: {os.path.relpath(p, ERCOT)} was amended by prompt 76 (N4 fit v3-S2 from the r3 proposal onward); "
                         "gp_trackB.main() would overwrite it with the prompt-71 v2 state. Pass --force to rewrite it anyway.")


def main(log=print, force=False):
    t0 = time.time()
    refuse_if_amended_by_prompt_76(force)
    assert FIGS.startswith(HERE + os.sep)
    os.makedirs(FIGS, exist_ok=True)
    write_balt_design_space()
    with open(SEED_JSON) as f:
        seed = json.load(f)
    with open(CONFIGS_A) as f:
        A = json.load(f)
    assert A["n_star"] == N_STAR_PINNED and A["E-D7_decided"] is None
    ds, U, Y, sob, sites, keys = grading()
    sce, Sm = sigma_c_emulator(ALL + MONITOR)
    Bj = bars()
    log(f"[inputs] 48 grading rows; sites {sites}; sigma_c emulator sd {sce}; B_j {Bj}")
    df, winners, arms_by, sig, dfs, uses = run_study(U, Y, sob, sites, seed, log)
    rep = assert_reproduces_A(winners, sites, A, log)
    # ---- repeated 6-fold CV for every objective x definition (the SELECTED arm at n = 48) ----
    cvs, cv_rows, summ_rows, loo_rows = {}, [], [], []
    for o in ALL:
        cvs[o] = {}
        for fit in ("house", "v2"):
            w = winners[o][fit][48]
            t1 = time.time()
            s_, pdf = cv6(U, Y[o].to_numpy(float), w["arm"], sig[o], fit)
            cvs[o][fit] = s_
            pdf.insert(0, "fit", fit); pdf.insert(0, "objective", o); pdf.insert(2, "arm", w["arm"].name)
            cv_rows.append(pdf)
            log(f"[cv6 {fit}] {o} {w['arm'].name}: pooled cov95 {s_['pooled_cov95']:.3f}, rms z {s_['pooled_rms_z']:.3f}, "
                f"rmse {s_['pooled_rmse']:.6g} (LOO rmse {w['loo']['metrics']['rmse']:.6g}); unconverged fits {s_['n_unconverged_fits']} ({time.time() - t1:.0f} s)")
            mu, sd = w["loo"]["mu_t"], w["loo"]["sd_t"]
            y = Y[o].to_numpy(float)
            for i in range(48):
                loo_rows.append({"objective": o, "fit": fit, "arm": w["arm"].name, "row": i, "key": keys[i], "y": float(y[i]),
                                 "loo_mean": float(mu[i]), "loo_sd": float(sd[i]), "z": float((y[i] - mu[i]) / sd[i])})
    # ---- commit rule for the new objectives; the same criteria printed for the copied ids ----
    rules = {}
    for o in ALL:
        verdict, c = commit_rule(winners[o]["house"][48], winners[o]["v2"][48], cvs[o]["house"], cvs[o]["v2"])
        rules[o] = (verdict, c)
        log(f"[commit rule] {o}: (i) {c['i_converged']} (ii) {c['ii_paired_diff']:+.4f} ± {c['ii_paired_se']:.4f} -> {c['ii_pass']} "
            f"(iii) {c['iii_cov95_v2']}/48 -> {c['iii_pass']} (iv) cov {c['iv_cv_v2']['pooled_cov95']:.3f} rms z {c['iv_cv_v2']['pooled_rms_z']:.3f} -> {c['iv_pass']} "
            f"=> {verdict}" + ("" if o in NEW else " (copied id: A's commit stands; rule shown for information)"))
    committed_def = {o: (rules[o][0] if o in NEW else ("v2" if str(A["objectives"][o]["fit_definition"]).startswith("v2") else "house")) for o in ALL}
    # ---- summary rows (one per objective x definition) ----
    for o in ALL:
        for fit in ("house", "v2"):
            w = winners[o][fit][48]
            m = w["loo"]["metrics"]
            h = PB.hyper(w["gp"])
            c = rules[o][1]
            yr = float(np.ptp(Y[o].to_numpy(float)))
            summ_rows.append({"label": LABEL, "objective": o, "fit": fit, "committed": bool(committed_def[o] == fit),
                              "in_track_A": o in COPIED, "new_objective": o in NEW, "arm": w["arm"].name, "cfg": "/".join(w["arm"].cfg),
                              "measured_floor_used": w["arm"].floor_mode == "measured", "sigma_c": sig[o], "sigma_c_df": dfs[o],
                              "sigma_c_emulator_sd": sce[o], "B_j": Bj[o], "y_range": yr,
                              "loo_nlpd": m["nlpd"], "loo_rmse": m["rmse"], "loo_rmse_over_range": m["rmse"] / yr, "loo_rmse_over_sigma_c": m["rmse"] / sig[o],
                              "loo_rmse_over_B": m["rmse"] / Bj[o], "loo_cov95": int(m["cov95"]), "loo_rms_z": m["rms_z"], "loo_r2": m["r2"],
                              "converged": getattr(w["gp"], "converged", None), "n_within_tol": getattr(w["gp"], "n_within_tol", None),
                              "mode_gap_nats": getattr(w["gp"], "mode_gap_nats", None),
                              "paired_diff_vs_other": c["ii_paired_diff"] if fit == "v2" else c["house_vs_v2_paired_diff"], "paired_se": c["ii_paired_se"],
                              "rule_ii_pass": c["ii_pass"] if fit == "v2" else bool(c["house_vs_v2_paired_diff"] < -S.SE_MULT * c["ii_paired_se"]),
                              "rule_iii_pass": c["iii_pass"] if fit == "v2" else c["iii_pass_house"],
                              "cv6_cov95": cvs[o][fit]["pooled_cov95"], "cv6_rms_z": cvs[o][fit]["pooled_rms_z"], "cv6_rmse": cvs[o][fit]["pooled_rmse"],
                              "cv6_cov95_min_partition": min(cvs[o][fit]["cov95_by_partition"]), "cv6_cov95_max_partition": max(cvs[o][fit]["cov95_by_partition"]),
                              "rule_iv_pass": cvs[o][fit]["pass"], "cv6_unconverged_fits": cvs[o][fit]["n_unconverged_fits"],
                              "rule_verdict": rules[o][0], "noise_sd_raw": h["noise_sd_raw"], "noise_over_sigma_c": h["noise_sd_raw"] / sig[o],
                              "outputscale_sd_t": h["outputscale_sd_t"],
                              **{f"ls_u_{s}": v for s, v in zip(sites, h["ls_u"])}})
    summ = pd.DataFrame(summ_rows)
    loo_df = pd.DataFrame(loo_rows)
    cv_df = pd.concat(cv_rows, ignore_index=True)
    # ---- n* under both definitions per track (all of the track's objectives seated) ----
    nstar = {}
    checks_all = []
    for fit in ("house", "v2"):
        d = df[df.fit == fit]
        checks = PB.n_star_checks(d, sites)
        checks.insert(0, "fit", fit)
        checks_all.append(checks)
        for track, objs in TRACKS.items():
            co = [o for o in ALL if o not in objs]
            ns, reason, alt = PB.n_star(checks, objs, co)
            nstar[f"{track}_{fit}"] = {"n_star": int(ns), "reason": reason, "alternatives": alt}
            log(f"[n* {track} {fit}] {ns}")
    checks = pd.concat(checks_all, ignore_index=True)
    # ---- csvs ----
    df.to_csv(out(os.path.join(HERE, "gp_trackB_study.csv")), index=False)
    checks.to_csv(out(os.path.join(HERE, "gp_trackB_nstar_checks.csv")), index=False)
    cv_df.to_csv(out(os.path.join(HERE, "gp_trackB_cv6_points.csv")), index=False, float_format="%.10g")
    loo_df.to_csv(out(os.path.join(HERE, "gp_trackB_loo.csv")), index=False, float_format="%.12g")
    summ.to_csv(out(os.path.join(HERE, "gp_trackB_summary.csv")), index=False, float_format="%.10g")
    # ---- committed configs per track ----
    docs = {}
    for track, ds_path in (("B", DS_B), ("Balt", DS_BALT)):
        ns_rec = {k: v for k, v in nstar.items() if k.startswith(track + "_")}
        doc = build_configs(track, winners, sig, dfs, uses, sites, cvs, rules, sce, Bj, ns_rec, ds_path, A)
        doc["reproduces_A"] = rep
        doc["sigma_c_emulator"] = {"ids": ALL + MONITOR, "sd": sce, "matrix": Sm.tolist(), "source": os.path.relpath(SIGMA_C_CSV, ERCOT)}
        doc["wall_s"] = time.time() - t0
        with open(out(OUT_JSON[track]), "w") as f:
            json.dump(doc, f, indent=1, default=float)
            f.write("\n")
        docs[track] = doc
        # the fields 55 / 66 / 68 read must be present and the loaders must accept the file
        import common_E as ce
        cfgs, floors = ce.gp_cfg_and_floor(doc, TRACKS[track])
        fl = ce.gp_fitters(doc, TRACKS[track])
        assert ce.n0_tier(doc, 48) == 48 and len(cfgs) == len(fl) == len(TRACKS[track])
        log(f"[configs {track}] {os.path.relpath(OUT_JSON[track], ERCOT)}: " + "; ".join(
            f"{o} {doc['objectives'][o]['arm']} {doc['objectives'][o]['fit_definition'].split(' (')[0]} floor {floors[j]:.3g}" for j, o in enumerate(TRACKS[track])))
    # ---- figures ----
    roles = {o: ("seated" if o in TRACKS["B"] else "co-reported") for o in ALL}
    fig_parity(loo_df, summ, committed_def, os.path.join(FIGS, "fig_trackB_parity_loo.png"))
    PB.fig_curves(df[df.fit == "house"], ALL, roles, nstar["B_house"]["n_star"], out(os.path.join(FIGS, "fig_trackB_training_curves.png")))
    PB.fig_curves(df[df.fit == "v2"], ALL, roles, nstar["B_v2"]["n_star"], out(os.path.join(FIGS, "fig_trackB_training_curves_v2.png")))
    PB.fig_lengthscales(df[df.fit == "house"], ALL, roles, sites, nstar["B_house"]["n_star"], out(os.path.join(FIGS, "fig_trackB_lengthscales.png")))
    PB.fig_lengthscales(df[df.fit == "v2"], ALL, roles, sites, nstar["B_v2"]["n_star"], out(os.path.join(FIGS, "fig_trackB_lengthscales_v2.png")))
    fig_cv(cv_df, summ, os.path.join(FIGS, "fig_trackB_cv6.png"))
    gps = {o: winners[o][committed_def[o]][48]["gp"] for o in NEW}
    fig_uncertainty(gps, U, Y, Bj, sce, sig, loo_df, committed_def, os.path.join(FIGS, "fig_trackB_uncertainty.png"), log)
    log(f"[done] {time.time() - t0:.0f} s; committed: " + ", ".join(f"{o}={committed_def[o]}" for o in ALL))
    return docs


def figs_only():
    """Redraw the csv-based figures (parity, CV) without rerunning the study."""
    summ = pd.read_csv(os.path.join(HERE, "gp_trackB_summary.csv"))
    loo_df = pd.read_csv(os.path.join(HERE, "gp_trackB_loo.csv"))
    cv_df = pd.read_csv(os.path.join(HERE, "gp_trackB_cv6_points.csv"))
    committed_def = {r["objective"]: r["fit"] for _, r in summ[summ.committed.astype(bool)].iterrows()}
    fig_parity(loo_df, summ, committed_def, os.path.join(FIGS, "fig_trackB_parity_loo.png"))
    fig_cv(cv_df, summ, os.path.join(FIGS, "fig_trackB_cv6.png"))
    draw_uncertainty(os.path.join(FIGS, "fig_trackB_uncertainty.png"))


if __name__ == "__main__":
    if "--figs-only" in sys.argv:
        figs_only()
    else:
        main(force="--force" in sys.argv)
