"""Prompt 70 — toy tests for batch_size_E.py (budget bookkeeping, diversity metrics, q-scaled gates, queue
arithmetic, the write guard). No n0_E, no emulator run, no PCM.

    /opt/anaconda3/envs/bogp-botorch/bin/python -m pytest analysis/batch_size_E/test_batch_size_E.py -q -p no:cacheprovider
"""

import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import batch_size_E as bs  # noqa: E402


# ----------------------------------------------------------------------------- budget bookkeeping

def test_rounds_and_budget_landings():
    assert [bs.rounds_for(q) for q in bs.QS] == [12, 6, 4, 3]
    for q in bs.QS:
        assert bs.rounds_for(q) * q == bs.BUDGET
        assert bs.round_at_budget(q, bs.BUDGET) == bs.rounds_for(q)
        assert bs.round_at_budget(q, q) == 1
        assert bs.round_at_budget(q, 0) is None and bs.round_at_budget(q, bs.BUDGET + q) is None
    assert bs.round_at_budget(12, 16) is None and bs.round_at_budget(12, 32) is None       # q = 12 lands on 12/24/36/48
    assert bs.round_at_budget(12, 24) == 2 and bs.round_at_budget(12, 12) == 1
    assert [bs.round_at_budget(q, 16) for q in (4, 8, 16)] == [4, 2, 1]
    assert [bs.round_at_budget(q, 32) for q in (4, 8, 16)] == [8, 4, 2]


def test_arms_copy_has_only_q_and_cap_changed(tmp_path, monkeypatch):
    import json
    src = json.load(open(os.path.join(bs.METHODS, "arms_E.json")))
    monkeypatch.setattr(bs, "HERE", str(tmp_path))
    for q in bs.QS:
        p = bs.write_arms_copy(q)
        c = json.load(open(p))
        assert c["q"] == q and c["hard_cap"] == 48 // q
        # pinned study baseline (prompt 72 moved the live file to q 12 / part B / hold 1 / seed_ids [0])
        assert c["part"] == "EMULATOR" and c["hold_after_round"] is None
        for a in c["arms"].values():
            assert a["seed_ids"] == [0, 1, 2, 3, 4]
        for k in src:
            if k not in ("q", "hard_cap", "part", "hold_after_round", "arms"):
                assert c[k] == src[k], k
        for name, a in src["arms"].items():
            for ak in a:
                if ak != "seed_ids":
                    assert c["arms"][name][ak] == a[ak], (name, ak)
        assert "batch_size_study" in c
    # the source is untouched
    assert json.load(open(os.path.join(bs.METHODS, "arms_E.json"))) == src


# ----------------------------------------------------------------------------- diversity

def test_diversity_metrics_on_toys():
    U0 = np.array([[0.5, 0.5, 0.5]])
    Uk = np.array([[0.0, 0.0, 0.0], [1.0, 1.0, 1.0], [0.0, 0.0, 0.0], [0.5, 0.5, 0.5 + 1e-7]])
    d = bs.diversity(Uk, U0)
    assert d["q"] == 4 and d["n_unique"] == 3 and abs(d["unique_frac"] - 0.75) < 1e-12
    assert d["min_pairwise_u"] == 0.0                                  # exact replicate inside the batch
    assert abs(d["min_dist_to_evaluated_u"] - 1e-7) < 1e-12 and d["n_within_1e-6_of_evaluated"] == 1
    assert abs(d["frac_exact_vertex"] - 0.75) < 1e-12
    assert d["replicate_collapse"] is True                             # min pairwise < 1e-6
    Uk2 = np.array([[0.0, 0.0, 0.0], [1.0, 1.0, 1.0], [0.0, 1.0, 0.0], [0.3, 0.2, 0.9]])
    d2 = bs.diversity(Uk2, U0)
    assert d2["n_unique"] == 4 and d2["replicate_collapse"] is False
    assert abs(d2["min_pairwise_u"] - np.sqrt(0.09 + 0.04 + 0.81)) < 1e-12   # (0,0,0) vs (0.3,0.2,0.9) = 0.9695
    assert abs(d2["min_dist_to_evaluated_u"] - np.sqrt(0.04 + 0.09 + 0.16)) < 1e-12
    d3 = bs.diversity(np.array([[0.0, 0.0], [0.0, 0.0], [0.0, 0.0], [1.0, 1.0], [0.2, 0.2]]), np.array([[0.9, 0.9]]))
    assert d3["n_unique"] == 3 and d3["unique_frac"] == 0.6 and d3["replicate_collapse"] is True


def test_spread_order_prefixes_span_the_range():
    for n in (8, 32, 48, 61):
        o = bs.spread_order(n)
        assert sorted(o.tolist()) == list(range(n))
        # every prefix of length m >= 2 contains both ends of the range and has no gap wider than ~2n/m
        assert o[0] == 0 and o[1] == n - 1
        for m in (2, 4, 8, 16, n):
            pre = np.sort(o[:m])
            assert pre[0] == 0 and pre[-1] == n - 1
            assert np.diff(pre).max() <= 2 * n / m + 1


def test_hv_frac_prefix_is_monotone_and_starts_at_r0():
    R = np.array([1.0, 1.0])
    F0 = np.array([[0.9, 0.9], [0.8, 0.95]])
    rng = np.random.default_rng(0)
    Fd = rng.uniform(0.0, 1.0, size=(48, 2))
    hb = bs.em.hv2d(np.vstack([F0, Fd]), R) * 1.1
    h = bs.hv_frac_prefix(F0, Fd, R, hb)
    assert len(h) == len(bs.BASE_GRID) and abs(h[0] - bs.em.hv2d(F0, R) / hb) < 1e-15
    assert np.all(np.diff(h) >= -1e-15) and h[-1] < 1.0


# ----------------------------------------------------------------------------- calibration at q != 8

def test_q_scaled_gate_thresholds():
    from scipy.stats import binom
    assert bs.c2_threshold(8) == 4 and bs.c3_threshold(8) == 3            # the q = 8 constants of acquire_E
    assert bs.c2_threshold(4) == 0 and bs.c3_threshold(4) == 3
    assert bs.c3_threshold(12) == 4 and bs.c3_threshold(16) == 4
    for q in bs.QS:
        c2, c3 = bs.c2_threshold(q), bs.c3_threshold(q)
        assert binom.cdf(c2, q, 0.95) <= bs.C2_FALSE_ALARM < binom.cdf(c2 + 1, q, 0.95)
        assert binom.sf(c3 - 1, q, 0.0027) <= bs.C3_FALSE_ALARM < binom.sf(c3 - 2, q, 0.0027)
        lo, hi = bs.cov_band(q)
        assert 0 <= lo <= hi <= q and hi == q
    assert bs.cov_band(8) == (6, 8)


def test_calib_from_files_matches_acquire_rule(tmp_path):
    import pandas as pd
    q = 6
    rng = np.random.default_rng(1)
    pm = rng.normal(size=(q, 2)); ps = np.full((q, 2), 0.5)
    y = pm + ps * np.array([[0.1, 4.0], [0.2, -3.5], [1.0, 0.1], [-2.5, 3.2], [0.0, 0.0], [2.0, 0.3]])
    pd.DataFrame({"index": range(1, q + 1), "V1_pred_mean": pm[:, 0], "V1_pred_sd": ps[:, 0], "V1_transform": "std",
                  "E1_pred_mean": pm[:, 1], "E1_pred_sd": ps[:, 1], "E1_transform": "std"}).to_csv(tmp_path / "predictions.csv", index=False)
    pd.DataFrame({"index": range(1, q + 1), "V1": y[:, 0], "E1": y[:, 1]}).to_csv(tmp_path / "objectives_EMULATOR.csv", index=False)
    c = bs.calib_from_files(str(tmp_path))
    assert c["V1"]["cov95"] == 4 and c["V1"]["n_abs_z_gt3"] == 0
    assert c["E1"]["cov95"] == 3 and c["E1"]["n_abs_z_gt3"] == 3 and c["E1"]["q"] == q


# ----------------------------------------------------------------------------- stop rule bookkeeping

def test_two_strike_first_fire():
    assert bs.two_strike_first_fire([10, 5, 0.5, 0.4, 3, 0.1], 1.0) == 4
    assert bs.two_strike_first_fire([0.5, 0.4], 1.0) == 2
    assert bs.two_strike_first_fire([0.5], 1.0) is None
    assert bs.two_strike_first_fire([5, 0.5, 5, 0.5], 1.0) is None
    assert bs.two_strike_first_fire([], 1.0) is None


# ----------------------------------------------------------------------------- queue arithmetic

def test_queue_table_arithmetic(tmp_path, monkeypatch):
    monkeypatch.setattr(bs, "QUEUE_CSV", str(tmp_path / "q.csv"))
    t = bs.queue_table(None, log=lambda *a, **k: None).set_index("q")
    assert np.allclose(t["p_all_fast"], [(15 / 21) ** q for q in bs.QS])              # exact wave-D share 6/21 slow
    assert np.allclose(t["p_all_fast"], [0.25, 0.06, 0.02, 0.004], atol=0.011)        # prompt 70 §9.9 rounded 0.71^q
    assert list(t["slots_two_tracks"]) == [32, 64, 96, 128] and list(t["tasks_two_tracks"]) == [8, 16, 24, 32]
    assert (t["landing_all_fast"] == "08:30").all() and (t["landing_any_slow"] == "14:48").all()
    assert np.allclose(t["coreh_per_round_fast"], [84, 168, 252, 336]) and np.allclose(t["coreh_per_round_slow"], [178.4, 356.8, 535.2, 713.6])
    assert (t["rounds_per_24h_all_fast"] == 3).all() and (t["rounds_per_24h_any_slow"] == 1).all()
    assert (t["rounds_per_5d_all_fast"] == 18).all() and (t["rounds_per_5d_any_slow"] == 9).all()
    assert bool(t.loc[16, "at_observed_slot_ceiling"]) and not bool(t.loc[12, "at_observed_slot_ceiling"])
    assert np.allclose(t["coreh_two_tracks_fast"], [168, 336, 504, 672]) and np.allclose(t["coreh_two_tracks_slow"], [356.8, 713.6, 1070.4, 1427.2])
    assert np.allclose(t["option_C_coreh_fast"], 3360) and np.allclose(t["option_C_coreh_slow"], 7136)
    assert np.allclose(t["share_option_C_lo_pct"], [100 * 168 / 7136, 100 * 336 / 7136, 100 * 504 / 7136, 100 * 672 / 7136])
    assert np.allclose(t["share_option_C_hi_pct"], [100 * 356.8 / 3360, 100 * 713.6 / 3360, 100 * 1070.4 / 3360, 100 * 1427.2 / 3360])
    assert np.allclose(t["p_all_fast_two_tracks"], [(15 / 21) ** (2 * q) for q in bs.QS])
    assert (t["late_task_lands_earliest"] == "13:48").all() and (t["late_task_lands_latest"] == "02:36").all()
    assert bs._hhmm(26.5) == "02:30" and bs._hhmm(8.5) == "08:30"


# ----------------------------------------------------------------------------- the write guard (§9.1)

def test_write_guard_refuses_emulator_and_methods_trees(tmp_path):
    bs.install_write_guard()
    try:
        for d in bs.FORBIDDEN_WRITE_DIRS:
            with pytest.raises(AssertionError):
                open(os.path.join(d, "SHOULD_NEVER_EXIST.txt"), "w")
            with pytest.raises(AssertionError):
                os.makedirs(os.path.join(d, "never"), exist_ok=True)
            assert not os.path.exists(os.path.join(d, "SHOULD_NEVER_EXIST.txt"))
        # reading is allowed; writing elsewhere is allowed
        open(os.path.join(bs.METHODS, "arms_E.json")).close()
        p = tmp_path / "ok.txt"
        with open(p, "w") as fh:
            fh.write("ok")
        assert p.read_text() == "ok"
    finally:
        import builtins, shutil
        builtins.open, shutil.rmtree, os.makedirs = bs._REAL_OPEN, bs._REAL_RMTREE, bs._REAL_MAKEDIRS


def test_snapshot_assert_detects_change(tmp_path):
    d = tmp_path / "tree"
    d.mkdir()
    (d / "a.txt").write_text("1")
    before = bs.tree_snapshot((str(d),))
    bs.assert_snapshot_unchanged(before, bs.tree_snapshot((str(d),)))
    (d / "a.txt").write_text("22")
    with pytest.raises(AssertionError):
        bs.assert_snapshot_unchanged(before, bs.tree_snapshot((str(d),)))
    (d / "b.txt").write_text("x")
    with pytest.raises(AssertionError):
        bs.assert_snapshot_unchanged(before, bs.tree_snapshot((str(d),)))
