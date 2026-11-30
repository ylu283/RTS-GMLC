"""Prompt 68 — tests for knee_E.py on a TOY 2-D front (no n0_E, no waves, no PCM).

    /opt/anaconda3/envs/bogp-botorch/bin/python -m pytest analysis/emulator_E/test_knee_E.py -q -p no:cacheprovider
"""

import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import knee_E as kn  # noqa: E402


def arc(n=41, scale=(1.0, 1.0), offset=(0.0, 0.0)):
    """Convex minimization front: the lower-left quarter of the circle centred at (1, 1), radius 1,
    f = (1 - sin t, 1 - cos t), t in [0, pi/2]. Both extremes are (1, 0) and (0, 1); the symmetric
    knee (K1 and K2) is at t = pi/4, f = (1 - sqrt(2)/2, 1 - sqrt(2)/2). Then scaled and shifted."""
    t = np.linspace(0, np.pi / 2, n)
    F = np.column_stack([1 - np.sin(t), 1 - np.cos(t)])
    return F * np.asarray(scale) + np.asarray(offset), t


def test_k1_k2_on_a_known_convex_arc():
    F, t = arc(41)
    kp = kn.knee_points(F)
    i = 20                                  # t = pi/4 exactly (41 points, index 20)
    assert kp["K1"] == i and kp["K2"] == i
    # the sorted front is sorted by f1 ascending: t = pi/2 first (f1 = 0) ... t = 0 last (f1 = 1)
    assert np.isclose(kp["d_chord"][i], (np.sqrt(2) - 1) / np.sqrt(2))
    assert np.isclose(kp["d_utopia"][i], np.sqrt(2) * (1 - np.sqrt(2) / 2))
    assert np.allclose(kp["X"][0], [0, 1]) and np.allclose(kp["X"][-1], [1, 0])


def test_normalization_makes_knee_scale_and_shift_invariant():
    F, _ = arc(41, scale=(1e6, 3e9), offset=(1.4e6, 8.1e9))
    kp = kn.knee_points(F)
    assert kp["K1"] == 20 and kp["K2"] == 20
    assert np.isclose(kp["d_chord"][20], (np.sqrt(2) - 1) / np.sqrt(2))


def test_asymmetric_front_k1_differs_from_k2():
    """A front with one sharp corner near the f1-extreme: K1 (chord) goes to the corner; K2 (utopia)
    is closer to the middle when the corner sits far from (0, 0)."""
    F = np.array([[0.0, 1.0], [0.05, 0.3], [0.3, 0.2], [0.6, 0.1], [1.0, 0.0]])
    kp = kn.knee_points(F)
    assert kp["K1"] == 1                                   # (0.05, 0.3): 1 - 0.35 = 0.65 is the largest
    assert kp["K2"] == 1 or kp["K2"] == 2
    d = kp["d_utopia"]
    assert np.isclose(d[1], np.hypot(0.05, 0.3)) and np.isclose(d[2], np.hypot(0.3, 0.2))
    assert kp["K2"] == int(np.argmin(d))


def test_clip_box_counts_and_removes_outside_points():
    F, _ = arc(21)
    R = np.array([0.9, 0.9])
    m = kn.clip_box(F, R)
    assert (~m).sum() == 2 * int(np.sum(1 - np.sin(np.linspace(0, np.pi / 2, 21)) >= 0.9))  # symmetric ends
    assert np.all(F[m] < R) and not np.any(np.all(F[~m] < R, axis=1))
    kp = kn.knee_points(F[m])
    assert np.allclose(kp["X"][0], [0, 1]) and np.allclose(kp["X"][-1], [1, 0])


def test_sorted_order_and_dominated_input_rejected():
    F, _ = arc(11)
    rng = np.random.default_rng(0)
    perm = rng.permutation(len(F))
    kp = kn.knee_points(F[perm])
    assert np.allclose(kp["F_sorted"], F[::-1])             # f1 ascending = t descending
    assert kp["K1"] == 5
    with pytest.raises(AssertionError):
        kn.knee_points(np.vstack([F, [[0.5, 0.9]]]))        # dominated row breaks strict monotonicity


def test_slope_between_neighbours_and_one_sided_at_ends():
    Fs = np.array([[0.0, 3.0], [1.0, 2.0], [2.0, 0.0]])
    assert np.isclose(kn.slope_at(Fs, 1), (0.0 - 3.0) / 2.0)
    assert np.isclose(kn.slope_at(Fs, 0), -1.0) and np.isclose(kn.slope_at(Fs, 2), -2.0)


def test_chain_position_labels():
    at1, at0, frac = kn.chain_position(np.array([0.0, 1.0, 0.0, 1.0, 1.0, 1.0]))
    assert at1 == "140+163+270+274" and at0 == "110+146" and frac == "-"
    at1, at0, frac = kn.chain_position(np.array([0.0, 0.244, 0.0, 1.0, 1.0, 1.0 - 1e-12]))
    assert at1 == "163+270+274" and frac == "140=0.244"
