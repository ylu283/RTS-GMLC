"""Toy tests for prompt 69's RTS-criteria helpers (no data, no GP).

Run:  /opt/anaconda3/bin/python analysis/rts_rule_E/test_rts_criteria_E.py
  or  /opt/anaconda3/bin/python -m pytest analysis/rts_rule_E/test_rts_criteria_E.py -q
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import rts_criteria_E as m  # noqa: E402


def test_cluster_rule_complete_linkage():
    ids = ["A", "B", "C", "D"]
    # A-B and B-C redundant, A-C not: complete linkage must NOT chain A, B, C
    red = {("A", "B"): True, ("B", "C"): True, ("A", "C"): False}
    cl = m.complete_linkage_clusters(ids, red)
    sizes = sorted(len(c) for c in cl)
    assert sizes == [1, 1, 2], cl
    assert all(len(c) == 1 for c in cl if "D" in c)
    # a full triangle merges into one cluster
    red3 = {("A", "B"): True, ("B", "C"): True, ("A", "C"): True}
    cl3 = m.complete_linkage_clusters(ids, red3)
    assert sorted(len(c) for c in cl3) == [1, 3]
    big = next(c for c in cl3 if len(c) == 3)
    assert m.survivor([c for c in big if c in m.MEANING_RANK] or ["V1"]) == "V1"


def test_survivor_is_clearest_meaning():
    assert m.survivor(["N4", "V1"]) == "V1"
    assert m.survivor(["N1", "N4"]) == "N4"
    assert m.survivor(["R4", "E1"]) == "E1"


def test_fisher_interval_contains_r_and_narrows_with_n():
    lo, hi = m.fisher_interval(0.966, 48)
    assert lo < 0.966 < hi and lo <= 0.96 <= hi
    lo2, hi2 = m.fisher_interval(0.966, 480)
    assert hi2 - lo2 < hi - lo
    assert abs(m.fisher_interval(0.0, 48)[1] + m.fisher_interval(0.0, 48)[0]) < 1e-12


def test_kendall_matches_scipy_tau_b_with_ties():
    rng = np.random.default_rng(1)
    x = rng.integers(0, 5, 60).astype(float)
    y = x + rng.integers(0, 3, 60)
    df = pd.DataFrame({"x": x, "y": y})
    _, _, rk = m.corr_matrices(df)
    assert abs(rk.loc["x", "y"] - stats.kendalltau(x, y).statistic) < 1e-12
    assert abs(m.kendall_null_se(48) - 0.0997) < 1e-3


def test_nondominated_mask_and_pareto_fraction():
    F = np.array([[1.0, 5.0], [2.0, 4.0], [3.0, 3.0], [4.0, 2.0], [5.0, 1.0],   # front
                  [3.0, 4.0], [5.0, 5.0], [2.0, 4.0]])                         # dominated / duplicate
    nd = m.nondominated_mask(F)
    assert nd[:5].all() and not nd[5] and not nd[6]
    assert nd[7] and nd[1]            # exact duplicates do not dominate each other
    assert abs(m.pareto_fraction(F) - 6 / 8) < 1e-12
    assert m.nondominated_mask(np.array([[1.0], [2.0], [1.0]])).tolist() == [True, False, True]


def test_drop_one_overlap_and_margins():
    # y3 is a copy of y1: dropping y3 flips nothing; dropping y2 changes the front
    rng = np.random.default_rng(2)
    y1 = rng.random(40)
    y2 = -y1 + 0.1 * rng.random(40)
    O = pd.DataFrame({"E1": y2, "V1": y1, "N4": y1 * 2.0 + 1.0})
    rows = {r["dropped"]: r for r in m.drop_one(O, ["E1", "V1", "N4"], rmse={"V1": 1e-9, "N4": 1e-9, "E1": 1e-9})}
    assert rows["N4"]["flipped"] == 0 and rows["N4"]["overlap"] == 1.0 and rows["N4"]["adds_nothing"]
    assert rows["V1"]["flipped"] == 0 and rows["V1"]["adds_nothing"]
    assert rows["E1"]["flipped"] > 1 and not rows["E1"]["adds_nothing"]
    assert rows["E1"]["front_full"] == rows["E1"]["lost_from_front"] + rows["E1"]["front_drop"]
    assert rows["E1"]["margin_min"] > 0 and rows["E1"]["n_lost_resolved_ge_rmse"] == rows["E1"]["lost_from_front"]
    assert rows["E1"]["vector"] == "E1+V1+N4"
    # a member that adds exactly one front point flips one point -> adds nothing by the <= 1 rule
    O2 = pd.DataFrame({"E1": [0.0, 1.0, 2.0], "V1": [2.0, 1.0, 0.0], "R4": [5.0, 5.0, 5.0]})
    r2 = {r["dropped"]: r for r in m.drop_one(O2, ["E1", "V1", "R4"])}
    assert r2["R4"]["flipped"] == 0 and r2["R4"]["adds_nothing"]


def test_vkey_canonical_order():
    assert m.vkey(["N4", "E1", "V1"]) == "E1+V1+N4"
    assert m.vkey(["R4", "E1"]) == "E1+R4"


def test_hypervolume_exact_2d_3d_and_monte_carlo():
    # 2-D: staircase closed form
    F = np.array([[1.0, 4.0], [2.0, 2.0], [4.0, 1.0], [3.0, 3.0]])   # (3,3) dominated
    ref = np.array([5.0, 5.0])
    exact = (5 - 1) * (5 - 4) + (5 - 2) * (4 - 2) + (5 - 4) * (2 - 1)
    assert abs(m.hypervolume(F, ref) - exact) < 1e-12
    # 3-D: one point -> box volume; two non-overlapping-ish points -> inclusion-exclusion
    assert abs(m.hypervolume(np.array([[1.0, 1.0, 1.0]]), np.array([2.0, 3.0, 4.0])) - 6.0) < 1e-12
    P = np.array([[0.0, 1.0, 1.0], [1.0, 0.0, 1.0]])
    r = np.array([2.0, 2.0, 2.0])
    ie = 2 * 1 * 1 + 1 * 2 * 1 - 1 * 1 * 1
    assert abs(m.hypervolume(P, r) - ie) < 1e-12
    # 4-D Monte Carlo cross-check
    rng = np.random.default_rng(3)
    Q = rng.random((15, 4))
    r4 = np.ones(4) * 1.1
    S = rng.random((200000, 4)) * 1.1
    dom = np.zeros(len(S), bool)
    for q in Q:
        dom |= (S >= q).all(axis=1)
    mc = dom.mean() * 1.1 ** 4
    ex = m.hypervolume(Q, r4)
    assert abs(ex - mc) < 0.01 * 1.1 ** 4, (ex, mc)


def test_readable_grade_bars():
    assert m.readable_grade(np.nan, True) == "DEAD"
    assert m.readable_grade(0.49, False) == "UNREADABLE"
    assert m.readable_grade(0.50, False) == "READABLE"
    assert m.readable_grade(0.80, False) == "WELL-MODELLED"


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    for f in fns:
        f()
        print("ok", f.__name__)
    print(f"{len(fns)}/{len(fns)} passed")
