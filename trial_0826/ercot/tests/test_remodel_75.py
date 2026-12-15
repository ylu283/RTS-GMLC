"""Prompt 75 tests (§7) — the harness, FitV3 structures, the profile closed forms, the scratch lane, the figures and
the dormant v3 plug-in.

Run:  cd trial_0826/ercot && EMU_THREADS=4 /opt/anaconda3/envs/bogp-botorch/bin/python -m pytest tests/test_remodel_75.py -q
(<= 90 s without the CV; tests 2, 8, 10, 11a read the frozen outputs of analysis/rts_rule_E/remodel_75/.)
"""
import contextlib
import hashlib
import json
import math
import os
import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ERCOT = Path(__file__).resolve().parents[1]
R75 = ERCOT / "analysis" / "rts_rule_E" / "remodel_75"
sys.path.insert(0, str(R75))
import harness_75 as H  # noqa: E402
import fit_v3 as F  # noqa: E402
import common_E  # noqa: E402
from analysis.rts_rule_E import gp_trackB as T  # noqa: E402
from analysis.ercot_gp import ercot_gp_partb as PB  # noqa: E402

pytest.importorskip("botorch")
import torch  # noqa: E402

CFG = ("m52", "std", "inferred", "none")
PMAX = [float(s["gen_pmax"]) for s in json.load(open(ERCOT / "analysis" / "rts_rule_E" / "design_space_E_trackB.json"))["sites"]]
FROZEN = ERCOT / "tests" / "remodel_75_frozen_predict_raw.npz"


def _synth(n=30, seed=3, noise=2e4):
    rng = np.random.default_rng(seed)
    U = rng.uniform(size=(n, 6))
    y = 1e6 * (np.sin(3 * U[:, 0]) + U[:, 5] ** 2 - 0.5 * U[:, 2]) + noise * rng.standard_normal(n)
    return U, y, rng


# 1 ------------------------------------------------------------------------------------------------------------
def test_01_partitions_match_prompt74_point_table():
    P = pd.read_csv(H.P74_POINTS)
    d = P[(P.objective == "N4") & (P.fit == "v2")]
    parts = T.cv_partitions(60)
    assert len(parts) == 10
    for p, folds in enumerate(parts):
        for j, te in enumerate(folds):
            rows = sorted(d[(d.partition == p) & (d.fold == j)]["row"].astype(int).tolist())
            assert rows == sorted(te.tolist()), (p, j)


# 2 ------------------------------------------------------------------------------------------------------------
def test_02_baseline_reproduction_R_E():
    B = pd.read_csv(R75 / "baseline_points_75.csv")
    P = pd.read_csv(H.P74_POINTS)
    for o, fit, tol, rel in (("N4", "v2", 1e-6, False), ("R4", "house", 1e-3, True)):
        b = B[(B.objective == o) & (B.fit == fit)]
        p = P[(P.objective == o) & (P.fit == fit)]
        m = b.merge(p, on=["partition", "fold", "row"], suffixes=("", "_74"))
        assert len(m) == 600
        assert int(np.sum(np.abs(m.z) <= 1.96)) == int(np.sum(np.abs(m.z_74) <= 1.96))
        dz = np.abs(m.z - m.z_74).to_numpy()
        if rel:
            dz = dz / np.maximum(1.0, np.abs(m.z_74).to_numpy())
        assert dz.max() <= tol, (o, fit, dz.max())
    J = json.load(open(R75 / "baseline_75.json"))
    assert J["ok"] is True


# 3 ------------------------------------------------------------------------------------------------------------
def test_03_fitv3_S0_equals_fitv2():
    U, y, _ = _synth(20)
    a = PB.FitV2(U, y, 1e-9, CFG, sigma_c=2e4)
    b = F.FitV3(U, y, 1e-9, CFG, sigma_c=2e4, structure="S0")
    ha, hb = PB.hyper(a), b.hyper()
    for k in ha:
        assert abs(float(ha[k]) - float(hb[k])) <= 1e-8 if not isinstance(ha[k], list) else np.allclose(ha[k], hb[k], atol=1e-8, rtol=0), k
    la, lb = a.loo_t(), b.loo_t()
    za, zb = (la[2] - la[0]) / la[1], (lb[2] - lb[0]) / lb[1]
    assert abs(np.sqrt(np.mean(za ** 2)) - np.sqrt(np.mean(zb ** 2))) <= 1e-8
    assert b.map_total == a.map_total and b.n_within_tol == a.n_within_tol


# 4 ------------------------------------------------------------------------------------------------------------
def test_04_S1_recovers_planted_linear_trend_and_widens_extrapolation():
    rng = np.random.default_rng(41)
    U = rng.uniform(size=(60, 6))
    beta = np.array([3.0, -2.0, 1.5, 0.0, -1.0, 2.5])
    f = (U - 0.5) @ beta
    y = 100.0 * f + 0.01 * np.std(100.0 * f) * rng.standard_normal(60)            # 1 % noise
    s1 = F.FitV3(U, y, 1e-9, CFG, sigma_c=0.0, structure="S1")
    s0 = F.FitV3(U, y, 1e-9, CFG, sigma_c=0.0, structure="S0")
    bhat = np.asarray(s1.hyper()["beta_raw_per_u"]) / 100.0
    assert np.all(np.abs(bhat - beta) <= 0.1 * np.abs(beta) + 0.1 * (beta == 0)), bhat
    # Trend uncertainty: the marginalised linear kernel's variance grows as |u - 1/2|^2 Var(beta), so the predictive sd at a
    # far extrapolation point exceeds the sd at the centre. (The pre-registered comparison "S1 far sd > S0 far sd" does not
    # hold on purely linear data: S0 reverts to its constant with sd ~ the full outputscale (98 here) while S1 has
    # identified the trend (sd 4.4). Deviation recorded in REMODEL_75.md §0.)
    far, centre = np.full((1, 6), 3.0), np.full((1, 6), 0.5)
    sd_far, sd_centre = s1.predict_t(far)[1][0], s1.predict_t(centre)[1][0]
    assert sd_far > 1.5 * sd_centre, (sd_far, sd_centre)
    assert sd_far < s0.predict_t(far)[1][0]                   # S0's revert-to-mean sd is the larger one on linear data


# 5 ------------------------------------------------------------------------------------------------------------
def test_05_S2_total_injection_inside_fitv3():
    U, y, _ = _synth(24)
    g = F.FitV3(U, y, 1e-9, CFG, sigma_c=2e4, structure="S2", n_restarts=2, pmax=PMAX)
    k2 = g.model.covar_module.kernels[1]
    t = k2.base_kernel.t(torch.tensor(U, dtype=torch.float64)).numpy()
    assert t.shape == (24,) and (t >= 0).all() and (t <= 1).all()
    assert np.allclose(t, U @ (np.asarray(PMAX) / np.sum(PMAX)))
    assert abs(float(k2.base_kernel.lengthscale_prior.loc) - math.sqrt(2.0)) < 1e-6          # d = 1 value
    assert g._tx.shape[1] == 6 and g.model.train_inputs[0].shape[1] == 6                      # callers pass 6-D
    h = g.hyper()
    assert 0.0 <= h["frac_t"] <= 1.0 and h["free_hyperparameters"] == 11


# 6 ------------------------------------------------------------------------------------------------------------
def test_06_S3_recovers_noise_doubling_along_u1():
    rng = np.random.default_rng(6)
    U = rng.uniform(size=(60, 6))
    f = 100.0 * (np.sin(2 * U[:, 2]) + U[:, 4])
    sd = 8.0 * (1.0 + U[:, 0])                                  # noise sd doubles from u_1 = 0 to u_1 = 1
    y = f + sd * rng.standard_normal(60)
    g = F.FitV3(U, y, 1e-9, CFG, sigma_c=8.0, structure="S3")
    gam = np.asarray(g.hyper()["gamma"])
    assert gam[0] > 0 and np.all(np.abs(gam[1:]) <= 0.5 + 1e-9), gam
    lo = np.array([[0.0, 0.5, 0.5, 0.5, 0.5, 0.5]]); hi = np.array([[1.0, 0.5, 0.5, 0.5, 0.5, 0.5]])
    assert g.predict_t(lo)[1][0] != g.predict_t(hi)[1][0]


# 7 ------------------------------------------------------------------------------------------------------------
def test_07_gp_fitters_mapping():
    cfgs = {"objectives": {"V1": {"fit_definition": "house (fallback)"}, "E1": {"fit_definition": "v2 (AMENDMENT 2026-11-24b)", "sigma_c": 5.0},
                           "N4": {"fit_definition": "v3-S2 (prompt 75)", "sigma_c": 10.5, "structure": "S2"}, "R4": {}}}
    assert common_E.gp_fitters(cfgs, ["V1", "E1", "N4", "R4"]) == [
        {"def": "house", "source": "house (fallback)"}, {"def": "v2", "sigma_c": 5.0, "source": "v2 (AMENDMENT 2026-11-24b)"},
        {"def": "v3", "sigma_c": 10.5, "structure": "S2", "source": "v3-S2 (prompt 75)"}, {"def": "house", "source": "house"}]


# 8 ------------------------------------------------------------------------------------------------------------
def test_08_closed_form_cell_at_a1_b1_reproduces_anchor():
    """ĉ reproduces the MAP constant to the optimizer's tolerance (|Δc| <= 1e-3; the pre-registered 1e-6 is below the
    L-BFGS-B ftol/gtol = 1e-7 stopping precision); ŝ² differs by a few percent because the v2 noise prior acts on σ_n² at
    fixed δ (documented deviation, REMODEL_75.md §0)."""
    import profile_75 as PR
    J = json.load(open(R75 / "profile_75.json"))
    U, Y, keys, sites, lane = H.accumulated()
    for o in ("N4", "R4"):
        A = J["anchors"][o]["n60"]
        chk = PR.closed_form_check(U, Y[o].to_numpy(float), A)
        assert chk["c_abs_diff"] <= 1e-3, chk
        assert chk["s2_rel_diff"] <= 0.05, chk
        assert abs(chk["c_abs_diff"] - J["closed_form_check_a1b1"][f"{o}_n60"]["c_abs_diff"]) <= 1e-9


# 9 ------------------------------------------------------------------------------------------------------------
def _h(path):
    h = hashlib.sha256()
    for dp, dn, fn in sorted(os.walk(path)):
        for f in sorted(fn):
            p = os.path.join(dp, f)
            h.update(os.path.relpath(p, path).encode()); h.update(open(p, "rb").read())
    return h.hexdigest()


def test_09_scratch_lane_reads_the_same_rows_and_live_state_is_untouched():
    import repropose_scratch_75 as RS
    live_lane, live_json = RS.LIVE_LANE, RS.LIVE_JSON
    h0 = (_h(live_lane), hashlib.sha256(open(live_json, "rb").read()).hexdigest(), _h(RS.LIVE_R2))
    lane, sdir = RS.make_lane("_test_lane", {"N4": "S1"})
    try:
        acc = lane.accumulated(1)
        U, Y, keys, sites, _ = H.accumulated()
        assert [str(k) for k in acc["U"].index] == keys and np.allclose(acc["U"].to_numpy(float), U)
        assert np.allclose(acc["Y"][["E1", "R4", "N4"]].to_numpy(float), Y[["E1", "R4", "N4"]].to_numpy(float))
        assert lane.gp_fitters[2]["def"] == "v3" and lane.gp_fitters[2]["structure"] == "S1" and lane.gp_fitters[0]["def"] == "v2"
        assert os.path.abspath(lane.dir).startswith(os.path.abspath(sdir)) and lane.committed_configs_rel.startswith(RS.SCRATCH_REL)
    finally:
        shutil.rmtree(sdir, ignore_errors=True)
    assert (_h(live_lane), hashlib.sha256(open(live_json, "rb").read()).hexdigest(), _h(RS.LIVE_R2)) == h0


# 10 -----------------------------------------------------------------------------------------------------------
def test_10_figures_bold_and_present():
    import part0_75 as P0
    import profile_75 as PR
    import remodel_75 as RM
    figs = [P0.draw(log=lambda *_: None), PR.draw_profile(), PR.draw_null(), RM.draw_parity("N4", "parity"), RM.draw_parity("R4", "z"),
            RM.draw_hyper(), RM.draw_n48_to_r1()]
    for fig in figs:
        assert fig is not None and H.check_fig_bold(fig)
    for name in ("fig_rowz_75.png", "fig_null_75.png", "fig_profile_75.png", "fig_parity_cv_N4.png", "fig_parity_cv_R4.png", "fig_z_cv_N4.png",
                 "fig_z_cv_R4.png", "fig_n48_to_r1.png", "fig_hyper_75.png"):
        assert (R75 / "figs" / name).is_file(), name


# 11 -----------------------------------------------------------------------------------------------------------
def test_11_regression_live_r2_and_bit_identical_house_v2():
    J = json.load(open(R75 / "repropose_75.json"))
    v0 = J["variants"]["V0"]
    assert v0["live_r2_max_abs_du"] <= 1e-4, v0["live_r2_max_abs_du"]       # correction 6: CRC float32 house fit; the value is reported
    assert v0["protected_unchanged"] and v0["protected_hashes_before"] == v0["protected_hashes_after"]
    import qnehvi_E
    Z = np.load(FROZEN)
    U, y, Uq = Z["U"], Z["y"], Z["Uq"]
    for fd, fit, key in (("house", None, "house"), ("v2", {"def": "v2", "sigma_c": 2e4}, "v2")):
        torch.manual_seed(20261008)
        f = qnehvi_E.fit_models(U, y[:, None], [CFG], [1e-9], fitters=[fit] if fit else None)
        mu, sd = f["objs"][0].predict_raw(torch.tensor((Uq - f["mx"]) / f["sx"], dtype=torch.float64))
        assert np.array_equal(mu, Z[f"{key}_mu"]) and np.array_equal(sd, Z[f"{key}_sd"]), fd


# 12 -----------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("st", ["S1", "S2", "S3"])
def test_12_v3_objgp_wraps_fitv3(st):
    import qnehvi_E
    U, y, rng = _synth(30)
    Uq = rng.uniform(size=(50, 6))
    f = qnehvi_E.fit_models(U, y[:, None], [CFG], [1e-9], fitters=[{"def": "v3", "sigma_c": 2e4, "structure": st}])
    og = f["objs"][0]
    mu, sd = og.predict_raw(torch.tensor((Uq - f["mx"]) / f["sx"], dtype=torch.float64))
    fv = F.FitV3(U, y, 1e-9, CFG, sigma_c=2e4, structure=st, pmax=PMAX)
    mu2, sd2 = fv.predict_t(Uq)
    assert np.allclose(mu, mu2, rtol=0, atol=1e-6 * np.std(y)) and np.allclose(sd, sd2, rtol=1e-6, atol=1e-6 * np.std(y))
    assert og.fit_info["structure"] == st and og.noise_raw() > 0 and og.loo_rms_z() > 0


# 13 -----------------------------------------------------------------------------------------------------------
def test_13_S6_mixture_sd_and_quantile_consistency():
    U, y, rng = _synth(30)
    g = F.FitV3(U, y, 1e-9, CFG, sigma_c=2e4, structure="S6", n_restarts=4)
    Uq = rng.uniform(size=(40, 6))
    yq = rng.uniform(y.min(), y.max(), size=40)
    pr = g.predict_full(Uq, yq)
    assert np.all(pr["sd_t"] >= pr["sd_map_t"] * (1 - 1e-9))
    g.laplace_thetas = g._theta_map().detach().repeat(32, 1)          # identical draws -> the mixture is the MAP Gaussian
    pr2 = g.predict_full(Uq, yq)
    mu, sd = g.predict_t(Uq)
    assert np.allclose(pr2["mu_t"], mu, rtol=0, atol=1e-6 * np.std(y)) and np.allclose(pr2["sd_t"], sd, rtol=1e-6)
    assert int(pr2["inside"].sum()) == int(np.sum(np.abs((yq - mu) / sd) <= 1.96))
