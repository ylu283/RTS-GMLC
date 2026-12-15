#!/usr/bin/env python3
"""Prompt 75 — the criterion-(iv) harness at n = 60 (a copy of `cv6_n60_B.cv6_n` with a context-manager fit
dispatch and a structure-aware prior assert), the pre-registered bootstrap CI, the r1 / n48 -> r1 blocks, the
paired row-aggregated NLPD, and the R-E baseline reproduction.

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/harness_75.py --baseline     # R-E: N4 v2 + R4 house vs prompt 74

Data enter ONLY through `cv6_n60_B.accumulated()` (R-A). Constants come from `gp_trackB.CV_*` (never retyped).
Nothing here edits the live lane, the r2 wave, committed_configs_trackB.json or arms_E.json (R-H).
"""
from __future__ import annotations

import contextlib
import datetime as _dt
import json
import math
import os
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RTS = os.path.abspath(os.path.join(HERE, ".."))
ERCOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
for p in (ERCOT, os.path.join(ERCOT, "analysis", "methods_E"), RTS, HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import cv6_n60_B as C  # noqa: E402  (the prompt-74 module: accumulated(), committed_arms(), constants)
from analysis.rts_rule_E import gp_trackB as T  # noqa: E402
from analysis.ercot_gp import ercot_gp_status as S  # noqa: E402
from analysis.ercot_gp import ercot_gp_partb as PB  # noqa: E402

N0, Q, N = C.N0, C.Q, C.N
K, NPART, CV_SEED = T.CV_FOLDS, T.CV_PARTITIONS, T.CV_SEED
COV_MIN, RMSZ = T.CV_COV_MIN, T.CV_RMSZ
OBJS = C.OBJS
BOOT_DRAWS, BOOT_SEED = 2000, 75
DEPLOY_MEANZ, DEPLOY_COV = 0.5, 9                    # R-C deployment check: |mean z| <= 0.5 AND cov >= 9 of 12
Z95 = 1.96
FIGS = os.path.join(HERE, "figs")
P74_POINTS = os.path.join(RTS, "cv6_n60_B_points.csv")
P74_SUMMARY = os.path.join(RTS, "cv6_n60_B.csv")
BASE_POINTS = os.path.join(HERE, "baseline_points_75.csv")
BASE_JSON = os.path.join(HERE, "baseline_75.json")
Z_TOL = {"v2": 1e-6, "house": 1e-3}                  # R-E: abs for v2 (float64, seeded); relative for house (float32 Adam)


def utc():
    return _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")


def progress(msg):
    with open(os.path.join(HERE, "PROGRESS.md"), "a") as f:
        f.write(f"- {utc()} — {msg}\n")
    print(f"[75] {msg}", flush=True)


def out(path):
    ap = os.path.abspath(path)
    assert ap.startswith(HERE + os.sep), ap
    assert "random_E" not in ap
    os.makedirs(os.path.dirname(ap), exist_ok=True)
    return ap


# --------------------------------------------------------------------------- #
# data and arms (R-A)
# --------------------------------------------------------------------------- #
def accumulated():
    U, Y, keys, sites, lane = C.accumulated()
    assert U.shape == (N, 6) and len(keys) == N
    return U, Y, keys, sites, lane


def committed_arms():
    return C.committed_arms()


def log1p_arm():
    return S.Arm("m52+log1p", ("m52", "log1p", "inferred", "none"), "inferred")


# --------------------------------------------------------------------------- #
# structure-aware prior assert
# --------------------------------------------------------------------------- #
def _matern(cov):
    """The Matérn component: ScaleKernel(Matérn) or, for a sum, the FIRST summand's base kernel."""
    import gpytorch
    if isinstance(cov, gpytorch.kernels.AdditiveKernel):
        cov = cov.kernels[0]
    if isinstance(cov, gpytorch.kernels.ScaleKernel):
        cov = cov.base_kernel
    return cov


def assert_prior(gp, d):
    """v2-family fits carry LogNormal(loc, scale) on the Matérn lengthscales; `gp.ls_prior` (FitV3 / P1) overrides
    the v2 default (sqrt(2) + 0.5 ln d, sqrt(3)); the house fit (no prior) is skipped."""
    base = _matern(gp.model.covar_module)
    pr = getattr(base, "lengthscale_prior", None)
    if pr is None:
        assert not isinstance(gp, PB.FitV2), "a v2-family fit without a lengthscale prior"
        return
    loc_w, scale_w = getattr(gp, "ls_prior", (math.sqrt(2.0) + 0.5 * math.log(d), math.sqrt(3.0)))
    loc_got = pr.loc.detach().double().numpy().reshape(-1)
    scale_got = pr.scale.detach().double().numpy().reshape(-1)                 # broadcast to the loc shape for a per-site loc
    assert np.allclose(loc_got, np.asarray(loc_w, float), rtol=0, atol=1e-6) and np.allclose(scale_got, scale_w, rtol=0, atol=1e-6), (loc_got, scale_got, loc_w, scale_w)


# --------------------------------------------------------------------------- #
# predictions at held-out points (Gaussian in t units; log1p back-transformed; S6 mixture via gp.predict_full)
# --------------------------------------------------------------------------- #
def predict_points(gp, Xq, yq):
    """dict of arrays: mu_t, sd_t (noise-inclusive), z (t units), inside (95 % band), median_raw, lo95_raw, hi95_raw,
    nlpd (raw units; log1p adds the Jacobian)."""
    if hasattr(gp, "predict_full"):
        return gp.predict_full(np.asarray(Xq, float), np.asarray(yq, float))
    yq = np.asarray(yq, float)
    mu, sd = gp.predict_t(Xq)
    tr = gp.transform
    t = np.log1p(yq) if tr == "log1p" else yq
    z = (t - mu) / sd
    lo, hi = mu - Z95 * sd, mu + Z95 * sd
    f = np.expm1 if tr == "log1p" else (lambda v: v)
    return {"mu_t": mu, "sd_t": sd, "z": z, "inside": np.abs(z) <= Z95, "median_raw": f(mu), "lo95_raw": f(lo),
            "hi95_raw": f(hi), "nlpd": S.nlpd_points(yq, mu, sd, tr)}


# --------------------------------------------------------------------------- #
# criterion (iv) at n = 60 — the copy of cv6_n60_B.cv6_n (R-B)
# --------------------------------------------------------------------------- #
def cv6_n(U, y, arm, sig, ctx, keys, log=print, label=""):
    """ctx = a context manager that installs the fit (PB.fit_v2(), fit_v3.fit_v3(...), contextlib.nullcontext()).
    Partitions: gp_trackB.cv_partitions(60) unchanged. Returns the per-point frame (600 rows)."""
    U, y = np.asarray(U, float), np.asarray(y, float)
    n = len(y)
    assert n == N and n % K == 0 and len(keys) == n
    parts = T.cv_partitions(n, K, NPART, CV_SEED)
    assert len(parts) == NPART and all(len(f) == n // K for p in parts for f in p)
    pts, t0 = [], time.time()
    with ctx:
        for p, folds in enumerate(parts):
            assert sorted(np.concatenate(folds).tolist()) == list(range(n))
            for j in range(K):
                te = folds[j]
                tr = np.setdiff1d(np.arange(n), te)
                assert len(te) == n // K == 10 and len(tr) == n - n // K == 50
                t1 = time.time()
                gp = S.fit(U[tr], y[tr], arm, sig)
                wall = time.time() - t1
                assert_prior(gp, U.shape[1])
                pr = predict_points(gp, U[te], y[te])
                h = fit_scalars(gp)
                for q, i_ in enumerate(te):
                    pts.append({"partition": p, "fold": j, "row": int(i_), "key": keys[i_], "is_r1": bool(i_ >= N0),
                                "y": float(y[i_]), "pred_median": float(pr["median_raw"][q]), "pred_sd_t": float(pr["sd_t"][q]),
                                "z": float(pr["z"][q]), "converged": h["converged"], "n_within_tol": h["n_within_tol"],
                                "mu_t": float(pr["mu_t"][q]), "lo95_raw": float(pr["lo95_raw"][q]), "hi95_raw": float(pr["hi95_raw"][q]),
                                "inside": bool(pr["inside"][q]), "nlpd": float(pr["nlpd"][q]),
                                "mode_gap_nats": h["mode_gap_nats"], "noise_at_floor": h["noise_at_floor"],
                                "noise_sd_raw": h["noise_sd_raw"], "fit_wall_s": wall, "transform": gp.transform})
            log(f"    {label} partition {p}: {time.time() - t0:.0f} s")
    pdf = pd.DataFrame(pts)
    assert len(pdf) == NPART * n and pdf.groupby("row").size().eq(NPART).all()
    assert np.isfinite(pdf["z"]).all() and (pdf["pred_sd_t"] > 0).all()
    return pdf


def fit_scalars(gp):
    """The convergence / noise scalars every candidate exposes (NaN / None where the fit has none)."""
    h = {"converged": getattr(gp, "converged", None), "n_within_tol": getattr(gp, "n_within_tol", None),
         "mode_gap_nats": getattr(gp, "mode_gap_nats", np.nan), "noise_at_floor": None, "noise_sd_raw": np.nan}
    try:
        if hasattr(gp, "hyper"):
            hh = gp.hyper()
            h["noise_sd_raw"], h["noise_at_floor"] = hh.get("noise_sd_raw", np.nan), hh.get("noise_at_floor")
        else:
            hh = PB.hyper(gp)
            h["noise_sd_raw"], h["noise_at_floor"] = hh["noise_sd_raw"], hh["noise_at_floor"]
    except Exception:  # noqa: BLE001 — a fit without the v2 surface (house FlexGP has floor_var; fine) is recorded as NaN
        pass
    return h


# --------------------------------------------------------------------------- #
# scoring blocks (R-C), bootstrap CI (§1.4), drop-one (§1.2), paired NLPD (§3.3)
# --------------------------------------------------------------------------- #
def pooled(z):
    z = np.asarray(z, float)
    return float(np.mean(np.abs(z) <= Z95)), float(np.sqrt(np.mean(z ** 2)))


def passes(cov, rz):
    return bool(cov >= COV_MIN and RMSZ[0] <= rz <= RMSZ[1])


def summarise(pdf):
    """Pooled cov95 (fraction and count), rms z, mean z, NLPD, PASS/FAIL, the r1 block, the convergence counts."""
    z = pdf["z"].to_numpy(float)
    cov, rz = pooled(z)
    r1 = pdf[pdf.is_r1]
    assert len(r1) == Q * NPART
    fits = pdf.drop_duplicates(["partition", "fold"])
    conv = fits["converged"]
    s = {"n_points": int(len(pdf)), "cov95": cov, "cov95_count": int(np.sum(np.abs(z) <= Z95)), "rms_z": rz,
         "mean_z": float(z.mean()), "nlpd": float(pdf["nlpd"].mean()),
         "pass_cov": bool(cov >= COV_MIN), "pass_rmsz": bool(RMSZ[0] <= rz <= RMSZ[1]), "pass_iv": passes(cov, rz),
         "n_fits": int(len(fits)), "n_converged": int(conv.fillna(True).astype(bool).sum()) if conv.notna().any() else None,
         "n_within_tol_min": float(fits["n_within_tol"].min()) if fits["n_within_tol"].notna().any() else None,
         "mode_gap_nats_min": float(pd.to_numeric(fits["mode_gap_nats"], errors="coerce").min()),
         "frac_fits_at_floor": (float(fits["noise_at_floor"].astype(float).mean()) if fits["noise_at_floor"].notna().any() else None),
         "fit_wall_s_total": float(fits["fit_wall_s"].sum()), "fit_wall_s_mean": float(fits["fit_wall_s"].mean())}
    s.update(r1_block(pdf))
    s.update(boot_ci(pdf))
    s.update(drop_one(pdf))
    return s


def r1_block(pdf):
    r1 = pdf[pdf.is_r1]
    cov, rz = pooled(r1["z"])
    return {"r1_n_points": int(len(r1)), "r1_cov95": cov, "r1_rms_z": rz, "r1_mean_z": float(r1["z"].mean()),
            "r1_max_abs_z": float(np.abs(r1["z"]).max()), "r1_mean_sd_t": float(r1["pred_sd_t"].mean())}


def boot_ci(pdf, n_draws=BOOT_DRAWS, seed=BOOT_SEED):
    """Row-level bootstrap: resample the 60 rows with replacement, each row carrying its 10 z's; 5–95 % interval of
    pooled cov95 and rms z and P(cov95 < 0.90). default_rng(75)."""
    g = pdf.sort_values(["row", "partition"])
    rows = sorted(g["row"].unique())
    assert len(rows) == N
    Z = np.stack([g.loc[g.row == r, "z"].to_numpy(float) for r in rows])          # (60, 10)
    assert Z.shape == (N, NPART)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, N, size=(n_draws, N))
    Zb = Z[idx].reshape(n_draws, -1)
    cov = np.mean(np.abs(Zb) <= Z95, axis=1)
    rz = np.sqrt(np.mean(Zb ** 2, axis=1))
    return {"boot_draws": int(n_draws), "boot_seed": int(seed),
            "cov95_ci05": float(np.quantile(cov, 0.05)), "cov95_ci95": float(np.quantile(cov, 0.95)),
            "rms_z_ci05": float(np.quantile(rz, 0.05)), "rms_z_ci95": float(np.quantile(rz, 0.95)),
            "p_cov_below": float(np.mean(cov < COV_MIN)), "p_pass_boot": float(np.mean((cov >= COV_MIN) & (rz >= RMSZ[0]) & (rz <= RMSZ[1])))}


def drop_one(pdf):
    """Pooled cov95 / rms z with each of the 60 rows removed (no refit); the rows whose removal flips PASS/FAIL."""
    z_all = pdf["z"].to_numpy(float)
    base = passes(*pooled(z_all))
    rows = pdf["row"].to_numpy(int)
    flips, table = [], []
    for r in range(N):
        zz = z_all[rows != r]
        cov, rz = pooled(zz)
        ok = passes(cov, rz)
        table.append({"row": r, "cov95": cov, "rms_z": rz, "pass": ok})
        if ok != base:
            flips.append(int(r))
    return {"drop_one_flips": flips, "drop_one_n_flips": len(flips), "drop_one_table": table}


def paired_nlpd(pdf_a, pdf_b):
    """Paired NLPD a - b on the 60 ROW means (each row's NLPD averaged over its 10 partitions); se = sd / sqrt(60)."""
    a = pdf_a.groupby("row")["nlpd"].mean().sort_index()
    b = pdf_b.groupby("row")["nlpd"].mean().sort_index()
    assert len(a) == len(b) == N and (a.index == b.index).all()
    return S.paired(a.to_numpy(float), b.to_numpy(float))


def sd_ratio(pdf_a, pdf_b, r1_only=False):
    """Mean of sd_a / sd_b over matched (partition, fold, row) points."""
    key = ["partition", "fold", "row"]
    m = pdf_a[key + ["pred_sd_t", "is_r1"]].merge(pdf_b[key + ["pred_sd_t"]], on=key, suffixes=("_a", "_b"))
    assert len(m) == len(pdf_a) == len(pdf_b)
    if r1_only:
        m = m[m.is_r1]
    return float(np.mean(m["pred_sd_t_a"] / m["pred_sd_t_b"]))


def n48_to_r1(U, y, arm, sig, ctx):
    """Fit on the 48 starts, predict the 12 r1 rows: cov of 12, rms z, mean z, the deployment check (R-C)."""
    U, y = np.asarray(U, float), np.asarray(y, float)
    with ctx:
        gp = S.fit(U[:N0], y[:N0], arm, sig)
        assert_prior(gp, U.shape[1])
        pr = predict_points(gp, U[N0:], y[N0:])
    z = pr["z"]
    cov = int(np.sum(pr["inside"]))
    mz = float(z.mean())
    return {"n48r1_cov": cov, "n48r1_rms_z": float(np.sqrt(np.mean(z ** 2))), "n48r1_mean_z": mz,
            "n48r1_nlpd": float(pr["nlpd"].mean()),
            "n48r1_deploy": bool(abs(mz) <= DEPLOY_MEANZ and cov >= DEPLOY_COV),
            "n48r1_pred_median": [float(v) for v in pr["median_raw"]], "n48r1_lo95": [float(v) for v in pr["lo95_raw"]],
            "n48r1_hi95": [float(v) for v in pr["hi95_raw"]], "n48r1_z": [float(v) for v in z],
            "n48r1_sd_t": [float(v) for v in pr["sd_t"]], "gp": gp}


def row_z_table(pdf):
    """Per row: mean and sd of z over the 10 partitions, y, is_r1."""
    g = pdf.groupby("row")
    t = pd.DataFrame({"row": g.size().index, "key": g["key"].first().to_numpy(), "is_r1": g["is_r1"].first().to_numpy(),
                      "y": g["y"].first().to_numpy(), "z_mean": g["z"].mean().to_numpy(), "z_sd": g["z"].std(ddof=0).to_numpy(),
                      "sd_t_mean": g["pred_sd_t"].mean().to_numpy(), "pred_median_mean": g["pred_median"].mean().to_numpy()})
    assert len(t) == N
    return t


# --------------------------------------------------------------------------- #
# figure helpers (R-G): bold labels AND ticks; draw functions return fig
# --------------------------------------------------------------------------- #
def plt_():
    return T._plt()


def bold(ax):
    T._bold(ax)
    ax.xaxis.label.set_fontweight("bold")
    ax.yaxis.label.set_fontweight("bold")


def check_fig_bold(fig):
    """Every axis label and every tick label of every axes has weight bold (test 10)."""
    fig.canvas.draw()
    for ax in fig.get_axes():
        for lab in (ax.xaxis.label, ax.yaxis.label):
            if lab.get_text():
                assert lab.get_fontweight() in ("bold", 700), (lab.get_text(), lab.get_fontweight())
        for t in ax.get_xticklabels() + ax.get_yticklabels():
            assert t.get_fontweight() in ("bold", 700), t.get_text()
    return True


# --------------------------------------------------------------------------- #
# R-E baseline reproduction
# --------------------------------------------------------------------------- #
def baseline(log=print):
    t0 = time.time()
    U, Y, keys, sites, lane = accumulated()
    arms, sig, ref = committed_arms()
    p74 = pd.read_csv(P74_POINTS)
    res, frames, ok_all = {}, [], True
    for o, fit, ctx in (("N4", "v2", PB.fit_v2()), ("R4", "house", contextlib.nullcontext())):
        log(f"[R-E] {o} {fit}")
        pdf = cv6_n(U, Y[o].to_numpy(float), arms[o], sig[o], ctx, keys, log, label=f"{o} {fit}")
        pdf.insert(0, "arm", arms[o].name); pdf.insert(0, "fit", fit); pdf.insert(0, "objective", o)
        frames.append(pdf)
        ref_ = p74[(p74.objective == o) & (p74.fit == fit)]
        m = pdf.merge(ref_, on=["partition", "fold", "row"], suffixes=("", "_74"))
        assert len(m) == NPART * N, len(m)
        assert (m["key"] == m["key_74"]).all() and (m["is_r1"] == m["is_r1_74"]).all()
        assert np.allclose(m["y"], m["y_74"], rtol=0, atol=1e-9)
        dz = np.abs(m["z"] - m["z_74"]).to_numpy()
        rel = dz / np.maximum(1.0, np.abs(m["z_74"]).to_numpy())
        cov_new, cov_old = int(np.sum(np.abs(m["z"]) <= Z95)), int(np.sum(np.abs(m["z_74"]) <= Z95))
        same_side = bool(np.all((np.abs(m["z"]) <= Z95) == (np.abs(m["z_74"]) <= Z95)))
        ok = (cov_new == cov_old and same_side and ((dz.max() <= Z_TOL["v2"]) if fit == "v2" else (rel.max() <= Z_TOL["house"])))
        res[f"{o}_{fit}"] = {"cov_count_new": cov_new, "cov_count_74": cov_old, "same_points_covered": same_side,
                             "max_abs_dz": float(dz.max()), "max_rel_dz": float(rel.max()),
                             "max_abs_dmu": float(np.abs(m["pred_median"] - m["pred_median_74"]).max()),
                             "max_rel_dsd": float((np.abs(m["pred_sd_t"] - m["pred_sd_t_74"]) / m["pred_sd_t_74"]).max()),
                             "tolerance": ("abs 1e-6" if fit == "v2" else "rel 1e-3 (REPLAY_RTOL)"), "ok": bool(ok),
                             "wall_s": float(pdf.drop_duplicates(["partition", "fold"])["fit_wall_s"].sum())}
        log(f"    cov {cov_new} vs {cov_old}; max |dz| {dz.max():.2e}; max rel dz {rel.max():.2e} -> {'OK' if ok else 'FAIL'}")
        ok_all &= ok
    P = pd.concat(frames, ignore_index=True)
    P.to_csv(out(BASE_POINTS), index=False, float_format="%.12g")
    res["ok"] = bool(ok_all)
    res["wall_s"] = time.time() - t0
    res["generated_utc"] = utc()
    res["p74_points"] = os.path.relpath(P74_POINTS, ERCOT)
    with open(out(BASE_JSON), "w") as f:
        json.dump(res, f, indent=1)
    if not ok_all:
        with open(out(os.path.join(HERE, "BLOCKED.md")), "w") as f:
            f.write(f"# BLOCKED — R-E baseline reproduction failed ({utc()})\n\n```\n{json.dumps(res, indent=1)}\n```\n")
        progress(f"R-E FAILED: {json.dumps({k: v for k, v in res.items() if k != 'wall_s'})}; BLOCKED.md written")
        raise SystemExit(1)
    progress(f"R-E baseline reproduction OK: N4 v2 cov {res['N4_v2']['cov_count_new']}/600 max|dz| {res['N4_v2']['max_abs_dz']:.1e}; "
             f"R4 house cov {res['R4_house']['cov_count_new']}/600 max rel dz {res['R4_house']['max_rel_dz']:.1e}; {res['wall_s']:.0f} s")
    return res


if __name__ == "__main__":
    if "--baseline" in sys.argv:
        baseline()
    else:
        print(__doc__)
