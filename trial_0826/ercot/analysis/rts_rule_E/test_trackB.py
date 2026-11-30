"""Toy tests for prompt 71 (track B GPs, M-general emulator, A-vs-B cross-evaluation). No n0_E data, no GP fit.

Run:  /opt/anaconda3/envs/bogp-botorch/bin/python analysis/rts_rule_E/test_trackB.py
  or  /opt/anaconda3/envs/bogp-botorch/bin/python -m pytest analysis/rts_rule_E/test_trackB.py -q
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ERCOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (HERE, ERCOT):
    if p not in sys.path:
        sys.path.insert(0, p)
import emulator_B as eb  # noqa: E402
import gp_trackB as gb  # noqa: E402
import compare_AB as cab  # noqa: E402


def _brute_nd(Y):
    Y = np.asarray(Y, float)
    keep = []
    for i in range(len(Y)):
        dom = False
        for j in range(len(Y)):
            if j != i and np.all(Y[j] <= Y[i]) and np.any(Y[j] < Y[i]):
                dom = True
        keep.append(not dom)
    return np.asarray(keep)


def test_nd_mask_matches_brute_force_and_keeps_one_duplicate():
    rng = np.random.default_rng(1)
    for M in (2, 3, 4):
        Y = rng.uniform(size=(300, M))
        assert np.array_equal(eb.nd_mask(Y), _brute_nd(Y))
    Y = np.array([[1, 2, 3], [1, 2, 3], [0.5, 2.5, 3.5], [2, 2, 2]])
    m = eb.nd_mask(Y)
    assert m.tolist() == [True, False, True, True]


def test_hv_exact_3d_closed_form_and_2d_vs_hv2d():
    R = np.array([1.0, 1.0, 1.0])
    Y = np.array([[0.5, 0.5, 0.5]])
    assert abs(eb.hv(Y, R) - 0.125) < 1e-12
    Y = np.array([[0.2, 0.8, 0.5], [0.8, 0.2, 0.5]])          # two boxes overlapping in [0.2,0.8]^2 x [0.5,1]
    exact = 2 * (0.8 * 0.2 * 0.5) - (0.2 * 0.2 * 0.5)
    assert abs(eb.hv(Y, R) - exact) < 1e-12
    assert eb.hv(np.array([[1.5, 0.1, 0.1]]), R) == 0.0        # outside R contributes nothing
    import emulator_E as em
    rng = np.random.default_rng(2)
    Y2 = rng.uniform(size=(40, 2))
    assert abs(eb.hv(Y2, np.array([1.0, 1.0])) - em.hv2d(Y2, np.array([1.0, 1.0]))) < 1e-12


def test_simplex_weights():
    for M in (2, 3, 4):
        W = eb.simplex_weights(M)
        assert W.shape == (49, M) and np.allclose(W.sum(1), 1) and (W >= 0.02 - 1e-12).all()
    assert np.allclose(eb.simplex_weights(2)[:, 0], np.linspace(0.02, 0.98, 49))
    assert np.allclose(eb.simplex_weights(3), eb.simplex_weights(3))          # deterministic


def test_knee_K2_closest_to_utopia_after_normalisation():
    t = np.linspace(0, 1, 11)
    F = np.column_stack([t, 1 - t, 0.5 + 0.0 * t + np.linspace(0, 0.2, 11)])     # third axis has range 0.2
    F[5, 2] = 0.5                                                                # a point with all three small-ish
    i, d = eb.knee_K2(F)
    X = eb.normalize_front(F)
    assert i == int(np.argmin(np.sqrt((X ** 2).sum(1)))) and abs(d[i] - np.sqrt((X[i] ** 2).sum())) < 1e-12
    F2 = F.copy(); F2[:, 0] *= 1000.0                                            # scale invariance
    assert eb.knee_K2(F2)[0] == i


def test_farthest_point_subset():
    rng = np.random.default_rng(3)
    X = rng.uniform(size=(100, 3))
    s = eb.farthest_point_subset(X, 32)
    assert len(s) == 32 and len(set(s.tolist())) == 32
    assert np.array_equal(s, eb.farthest_point_subset(X, 32))
    assert s[0] == int(np.argmin(np.sqrt((X ** 2).sum(1))))                       # starts nearest the utopia
    assert len(eb.farthest_point_subset(X[:5], 32)) == 5


def test_cv_partitions_cover_each_row_once_per_partition():
    parts = gb.cv_partitions(48, 6, 10, 71)
    assert len(parts) == 10
    for folds in parts:
        assert len(folds) == 6 and all(len(f) == 8 for f in folds)
        assert sorted(np.concatenate(folds).tolist()) == list(range(48))
    assert not np.array_equal(parts[0][0], parts[1][0])
    assert np.array_equal(gb.cv_partitions(48, 6, 10, 71)[3][2], parts[3][2])        # same stream, same folds


class _FakeGP:
    def __init__(self, converged, n_within=3, gap=10.0):
        self.converged, self.n_within_tol, self.mode_gap_nats = converged, n_within, gap


def _winner(nlpd_pts, cov, converged=True, name="m52+std"):
    from analysis.ercot_gp import ercot_gp_status as S
    pts = np.asarray(nlpd_pts, float)
    return {"arm": S.Arm(name, ("m52", "std", "inferred", "none"), "inferred"), "gp": _FakeGP(converged),
            "loo": {"nlpd_pts": pts, "metrics": {"nlpd": float(pts.mean()), "cov95": cov}}}


def _cv(cov, rmsz):
    return {"pooled_cov95": cov, "pooled_rms_z": rmsz, "pass_cov": cov >= 0.9, "pass_rmsz": 0.7 <= rmsz <= 1.3,
            "pass": bool(cov >= 0.9 and 0.7 <= rmsz <= 1.3), "cov95_by_partition": [cov], "rms_z_by_partition": [rmsz]}


def test_commit_rule_each_criterion_can_veto():
    house = _winner(np.full(48, 5.0), 46)
    good = _winner(np.full(48, 4.0) + np.linspace(-0.1, 0.1, 48), 47)
    v, c = gb.commit_rule(house, good, _cv(0.95, 1.0), _cv(0.92, 1.1))
    assert v == "v2" and c["ii_pass"] and c["iii_pass"] and c["iv_pass"] and c["i_converged"]
    assert gb.commit_rule(house, _winner(good["loo"]["nlpd_pts"], 47, converged=False), _cv(0.95, 1.0), _cv(0.92, 1.1))[0] == "house"
    noisy = np.full(48, 5.0) + 0.3 * np.where(np.arange(48) % 2 == 0, 1.0, -1.0) - 0.01     # mean diff -0.01, se 0.043: not > 2 se
    assert gb.commit_rule(house, _winner(noisy, 47), _cv(0.95, 1.0), _cv(0.92, 1.1))[0] == "house"
    assert gb.commit_rule(house, _winner(good["loo"]["nlpd_pts"], 42), _cv(0.95, 1.0), _cv(0.92, 1.1))[0] == "house"                    # cov95 below 43
    assert gb.commit_rule(house, good, _cv(0.95, 1.0), _cv(0.85, 1.1))[0] == "house"                                                   # CV coverage
    assert gb.commit_rule(house, good, _cv(0.95, 1.0), _cv(0.92, 1.4))[0] == "house"                                                   # CV rms z


def test_sigma_c_block_and_n1_off_chatter():
    import emulator_E as em
    S = em.sigma_c(["E1", "R4", "N4"])
    assert S.shape == (3, 3) and np.allclose(S, S.T) and np.all(np.linalg.eigvalsh(S) >= -1e-9 * np.abs(S).max())
    Sm = em.sigma_c(["N4", "R2", "N1"])
    sd_off = np.sqrt(Sm[2, 2] + Sm[0, 0] - 2 * Sm[0, 2])
    eps = np.random.default_rng(0).multivariate_normal(np.zeros(3), Sm, size=200_000, method="svd")
    assert abs(np.std(eps[:, 2] - eps[:, 0]) / sd_off - 1) < 0.02


def test_cross_evaluation_share_on_toy_truths():
    """Two 2-objective truths on [0,1]^2; designs sets D_X; the share formula and the diagonal identity."""
    rng = np.random.default_rng(5)
    fA = lambda U: np.column_stack([U[:, 0], 1 - U[:, 0] + 0.2 * U[:, 1]])              # noqa: E731
    fB = lambda U: np.column_stack([U[:, 1], 1 - U[:, 1] + 0.2 * U[:, 0]])              # noqa: E731
    R = np.array([1.5, 1.5])
    U0 = rng.uniform(size=(20, 2))
    DA = [rng.uniform(size=(8, 2)) * [1, 0.1] for _ in range(3)]                          # A-like designs explore u1
    DB = [rng.uniform(size=(8, 2)) * [0.1, 1] for _ in range(3)]
    ref = {"A": 1.0, "B": 1.0}
    cells = cab.cross_cells({"A": fA, "B": fB}, {"A": R, "B": R}, ref, U0, {"A": DA, "B": DB})
    for X in ("A", "B"):
        for Y in ("A", "B"):
            c = cells[(X, Y)]
            assert c["min"] <= c["mean"] <= c["max"]
            assert abs(c["mean"] - np.mean([eb.hv(np.vstack([{"A": fA, "B": fB}[Y](U0), {"A": fA, "B": fB}[Y](D)]), R) for D in {"A": DA, "B": DB}[X]])) < 1e-12
    r0 = {Y: eb.hv({"A": fA, "B": fB}[Y](U0), R) for Y in ("A", "B")}
    sh = cab.share(cells, r0)
    assert abs(sh[("A", "A")] - 1.0) < 1e-12 and abs(sh[("B", "B")] - 1.0) < 1e-12
    assert sh[("B", "A")] < 1.0 and sh[("A", "B")] < 1.0                                  # the other track's designs deliver less
    # the same designs under the same truth give the same cell (identity)
    cells2 = cab.cross_cells({"A": fA}, {"A": R}, ref, U0, {"A": DA, "A2": DA})
    assert abs(cells2[("A", "A")]["mean"] - cells2[("A2", "A")]["mean"]) < 1e-12


def test_dominance_and_normalised_gap():
    front = np.array([[0.0, 1.0], [0.5, 0.5], [1.0, 0.0]])
    assert cab.dominated_by_front(np.array([0.6, 0.6]), front) and not cab.dominated_by_front(np.array([0.5, 0.5]), front)
    assert not cab.dominated_by_front(np.array([0.2, 0.7]), front)
    assert cab.normalised_gap(np.array([0.5, 0.5]), front) == 0.0
    assert abs(cab.normalised_gap(np.array([0.5, 0.6]), front) - 0.1) < 1e-12


def test_balt_design_space_loads():
    p = os.path.join(HERE, "design_space_E_trackBalt.json")
    if not os.path.isfile(p):
        gb.write_balt_design_space()
    from analysis.ercot_gp.ercot_gp_loader import read_design_space
    import common_E as ce
    assert list(read_design_space(p)["objectives"]) == ["V1", "E1", "R4"]
    ds = ce.DesignSpace(p)
    assert ds.objectives_json == ["V1", "E1", "R4"] and ds.d == 6
    b = json.load(open(os.path.join(HERE, "design_space_E_trackB.json")))
    a = json.load(open(p))
    assert set(a) == set(b) and a["sites"] == b["sites"] and list(b["objectives"]) == ["E1", "R4", "N4"]


def test_arms_copies_point_at_the_track_files():
    for track in ("B", "Balt"):
        cfg = eb.emu_cfg(track)
        assert cfg["objectives"] == eb.TRACKS[track]["objectives"] and cfg["part"] == "EMULATOR"
        assert cfg["arms"]["qnehvi"]["round_wave_pattern"] == f"methods_E_EMU_{eb.TRACKS[track]['tag']}_s{{seed}}_r{{k}}"
        assert cfg["committed_configs"].endswith(f"committed_configs_track{track}.json")
    assert eb.em.run_multi is eb._forbidden and eb.em.fit_emulator is eb._forbidden


def test_no_random_E_in_the_prompt_71_scripts():
    for f in ("gp_trackB.py", "emulator_B.py", "compare_AB.py"):
        src = open(os.path.join(HERE, f)).read()
        hits = [ln for ln in src.splitlines() if "random_E" in ln and "assert" not in ln and '"""' not in ln and "#" not in ln and "never" not in ln and "RETIRED" not in ln]
        assert not hits, (f, hits)


if __name__ == "__main__":
    import inspect
    fns = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and inspect.isfunction(f)]
    for n, f in fns:
        f()
        print("ok", n)
    print(f"{len(fns)}/{len(fns)} passed")
