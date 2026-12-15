"""Prompt 77 §9 — tests for analysis/hourly_mech_77 (pytest, no network, ≤ 60 s).

    cd trial_0826/ercot && /opt/anaconda3/envs/bogp-botorch/bin/python -m pytest tests/test_hourly_mech_77.py -q

Uses synthetic frames + the committed compact tables; the cached noise tables
and the null csv are used when present, else the test is skipped with a reason.
"""
import json
import os
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ERCOT = Path(__file__).resolve().parents[1]
MECH = ERCOT / "analysis" / "hourly_mech_77"
for p in (str(ERCOT), str(MECH), str(ERCOT / "analysis" / "noise_v3")):
    if p not in sys.path:
        sys.path.insert(0, p)
import build_hourly_77 as bh  # noqa: E402
import decompose_77 as dc  # noqa: E402
import null_77 as nl  # noqa: E402
import pairs_77 as pr  # noqa: E402

RUN4 = "location_contrast_E:4"


# --------------------------------------------------------------------------
# synthetic 48-hour run
# --------------------------------------------------------------------------
def _dates48():
    d = ["2019-01-01"] * 24 + ["2019-01-02"] * 24
    h = list(range(24)) * 2
    return d, h


def synthetic_run(rng, mw, pool_nonslate=("275", "116"), outside=("9",), W=None):
    """Build the dict `build_table` expects for a 48-hour run with the given
    PEM capacities `mw` ({site: MW}); returns (full, wind, expected)."""
    d, h = _dates48()
    n = 48
    gen = pd.read_csv(bh.DATA / "gen.csv")
    wind_uids = [str(u) for u in gen.loc[gen["Unit Type"] == "WIND", "GEN UID"]]
    if W is None:
        W = pd.DataFrame(rng.uniform(0, 400, size=(n, len(wind_uids))), columns=wind_uids)
        W.loc[rng.choice(n, 5, replace=False), "270"] = 0.0      # zero-wind hours for the stream guard
    wind = W.copy()
    wind.insert(0, "hour", h)
    wind.insert(0, "date", d)
    rows = []
    for s in bh.SITES:
        Ws = W[s].to_numpy()
        slice_ = np.minimum(mw[s], Ws)
        rem = Ws - slice_
        curt_frac = rng.uniform(0, 1, n)
        for t in range(n):
            rows.append([d[t], h[t], 0, s, rem[t] * (1 - curt_frac[t]), 0.0, rem[t] * curt_frac[t], 0.0, 0.0, "WIND", False])
        if mw[s] > 0:
            stream_frac = np.where(rng.uniform(0, 1, n) < 0.9, 1.0, rng.uniform(0, 1, n))
            for t in range(n):
                st = slice_[t] * stream_frac[t]
                rows.append([d[t], h[t], 0, f"{s}_PEM", slice_[t] - st, 1.0, st, 0.0, 0.0, "WIND", True])
    for u in list(pool_nonslate) + list(outside):
        ut = "WIND" if u == "275" else "PV"
        for t in range(n):
            av = rng.uniform(0, 100)
            c = av * rng.uniform(0, 0.5)
            rows.append([d[t], h[t], 0, u, av - c, 0.0, c, 0.0, 0.0, ut, False])
    for t in range(n):                                            # a hydro unit (not in V1)
        rows.append([d[t], h[t], 0, "H1", 50.0, 0.0, 5.0, 0.0, 0.0, "HYDRO", False])
    ren = pd.DataFrame(rows, columns=["Date", "Hour", "Minute", "Generator", "Output", "Output DA", "Curtailment",
                                      "Unit Market Revenue", "Unit Uplift Payment", "unit_type", "is_pem"])
    # thermal: 3 units with random states; unit 1 OFF at h = 0
    th = []
    states = {"T1": rng.integers(0, 2, n), "T2": rng.integers(0, 2, n), "T3": np.ones(n, dtype=int)}
    states["T1"][0] = 0
    for u, ut in (("T1", "CT"), ("T2", "COAL"), ("T3", "NUC")):
        for t in range(n):
            disp = 100.0 * states[u][t]
            th.append([d[t], h[t], u, disp, bool(states[u][t]), 20.0 * disp, 0.0, ut])
    th = pd.DataFrame(th, columns=["Date", "Hour", "Generator", "Dispatch", "Unit State", "Unit Cost",
                                   "Unit Market Revenue", "unit_type"])
    th["Unit State"] = th["Unit State"].astype(int)
    flow = -rng.uniform(600, 720, n)
    l252 = pd.DataFrame({"Date": d, "Hour": h, "Minute": 0, "Line": "L252", "Flow": flow,
                         "Violation": np.maximum(0, -flow - 700)})
    bus = pd.read_csv(bh.DATA / "bus.csv")
    lm = pd.DataFrame([(d[t], h[t], str(bn), 20.0 + rng.uniform(-5, 5)) for t in range(n) for bn in bus["Bus Name"]],
                      columns=["Date", "Hour", "Bus", "LMP"])
    tc = th.groupby(["Date", "Hour"])["Unit Cost"].sum().to_numpy()
    hs = pd.DataFrame({"Date": d, "Hour": h, "TotalCosts": tc, "FixedCosts": 0.3 * tc, "VariableCosts": 0.7 * tc,
                       "LoadShedding": 0.0, "ReserveShortfall": 0.0, "RenewablesUsed": 100.0, "Demand": 1000.0})
    ch = pd.DataFrame({"Date": d, "Hour": h, "committed_mw": 100.0, "num_committed": 2})
    full = {"ren": ren, "th": th, "l252": l252, "lmp": lm, "hs": hs, "ch": ch}
    vre = (~ren["is_pem"]) & ren["unit_type"].isin(["WIND", "PV"])
    S = np.column_stack([states[u] for u in ("T1", "T2", "T3")])
    expected = {"V1": ren.loc[vre, "Curtailment"].sum(), "D1": ren.loc[ren["is_pem"], "Curtailment"].sum(),
                "N4": int((np.abs(flow) >= 0.99 * 700).sum()),
                "transitions": int((np.diff(S, axis=0) != 0).sum()), "off_at_h0": int((S[0] == 0).sum()),
                "E1": tc.sum()}
    expected["R4"] = expected["transitions"] + expected["off_at_h0"]
    return full, wind, expected


def test_1_synthetic_build_reproduces_objectives_and_identity():
    rng = np.random.default_rng(77)
    mw0 = {s: 0.0 for s in bh.SITES}
    mw1 = {**mw0, "270": 120.0, "110": 60.0}
    full_b, wind, exp_b = synthetic_run(rng, mw0)
    rng = np.random.default_rng(78)
    full_a, wind_a, exp_a = synthetic_run(rng, mw1, W=wind.drop(columns=["date", "hour"]))
    # the design must share the base's wind and pool-non-slate availability for the conservation identity
    full_a["ren"] = _align_availability(full_a["ren"], full_b["ren"], wind, mw1)
    df_b, g_b = bh.build_table(full_b, wind, mw0, ["275", "116"])
    df_a, g_a = bh.build_table(full_a, wind, mw1, ["275", "116"])
    for df, g, exp in ((df_b, g_b, exp_b), (df_a, g_a, None)):
        assert list(df.columns) == bh.COLUMNS and len(df) == 48
        if exp is not None:
            assert abs(df["curt_nonpem_total"].sum() - exp["V1"]) <= 1e-9
            assert abs(df["pem_stream_total"].sum() - exp["D1"]) <= 1e-9
            assert int(df["l252_at_limit"].sum()) == exp["N4"]
            assert int(df["transitions"].sum()) == exp["transitions"] and g["off_at_h0"] == exp["off_at_h0"]
            assert int(df["transitions"].sum()) + g["off_at_h0"] == exp["R4"]
            assert abs(df["total_cost"].sum() - exp["E1"]) <= 1e-6
    assert g_a["twins_present"] == ["110", "270"] and g_a["stream_at_zero_wind_hours"] == 0
    hourly, annual = dc.split(df_a, df_b, ident_tol=1e-6, cons_tol=1e-3)     # full precision: the prompt's tolerances
    assert annual["max_ident_err"] <= 1e-6 and annual["max_cons_err"] <= 1e-3
    assert abs(annual["D1"] - (annual["sum_relief_pool"] + annual["sum_displaced"])) <= 1e-6
    assert abs(annual["dV1"] - (annual["neg_sum_relief_pool"] + annual["sum_outside"])) <= 1e-6
    # a broken conservation must raise
    bad = df_a.copy()
    bad["output_nonpem_275"] = 0.0
    bad["output_nonpem_pool_nonslate"] = bad["output_nonpem_pool_nonslate"] + 5.0
    with pytest.raises(AssertionError):
        dc.split(bad, df_b)


def _align_availability(ren_a, ren_b, wind, mw):
    """Give design a the base's availability per unit (slate: W split into twin
    slice + remainder; others: same Output + Curtailment, new split)."""
    ren_a = ren_a.copy()
    avail_b = (ren_b["Output"] + ren_b["Curtailment"]).groupby([ren_b["Generator"], ren_b["Date"], ren_b["Hour"]]).sum()
    for u in ren_a["Generator"].unique():
        if u.endswith("_PEM") or u in bh.SITES:
            continue
        m = ren_a["Generator"] == u
        av = avail_b.loc[u].reindex(pd.MultiIndex.from_frame(ren_a.loc[m, ["Date", "Hour"]])).to_numpy()
        frac = ren_a.loc[m, "Curtailment"].to_numpy() / np.maximum(1e-12, (ren_a.loc[m, "Output"] + ren_a.loc[m, "Curtailment"]).to_numpy())
        ren_a.loc[m, "Curtailment"] = av * frac
        ren_a.loc[m, "Output"] = av * (1 - frac)
    return ren_a


def test_2_column_set_matches_prompt():
    df = bh.load_compact(RUN4)
    assert list(df.columns) == bh.COLUMNS
    assert len(bh.COLUMNS) == 72
    cached = bh.compact_path("noise_seed_E:1")
    if not cached.is_file():
        pytest.skip("cached noise table absent (gitignored cache not built here)")
    assert list(bh.load_compact("noise_seed_E:1").columns) == bh.COLUMNS


def test_3_identity_and_conservation_on_committed_tables():
    a, b = bh.load_compact(RUN4), bh.load_compact(bh.BASE_KEY)
    hourly, annual = dc.split(a, b)                 # stored tables: 4-decimal rounding bounds (decompose_77 header)
    assert annual["max_ident_err"] <= dc.IDENT_TOL_STORED
    assert annual["max_cons_err"] <= dc.CONS_TOL
    assert abs(annual["D1"] - annual["sum_relief_pool"] - annual["sum_displaced"]) <= 1e-6
    assert 0 < annual["absorbed_share"] < 1


def test_4_bins_use_base_edges_and_mirror_on_subtrahend():
    base = bh.load_compact(bh.BASE_KEY)
    a = bh.load_compact(RUN4)
    wedges = nl.wind_edges(base)
    lab_base = nl.bin_labels(base, wedges)
    lab_a = nl.bin_labels(a, wedges)
    # same edges, labels defined on the base → identical for both designs of a pair
    for kind in lab_base:
        assert len(lab_base[kind]) == bh.HOURS
    assert not (np.asarray(lab_base["curt_bin"]) == np.asarray(lab_a["curt_bin"])).all(), \
        "bins on the design differ from bins on the base (sanity)"
    delta = a["curt_nonpem_total"].to_numpy() - base["curt_nonpem_total"].to_numpy()
    for kind, lab in lab_base.items():
        s = pd.Series(delta).groupby(pd.Categorical(lab), observed=False).sum()
        assert abs(s.sum() / delta.sum() - 1.0) <= 1e-9
    p = MECH / "bins_77.csv"
    if p.is_file():
        t = pd.read_csv(p)
        g = t.groupby(["contrast", "pair", "obj", "kind"])["share"].sum()
        assert (np.abs(g - 1.0) <= 1e-9).all()
        assert (t.loc[t.pair != "a-b", "null_mirrored_on_subtrahend"]).all()
        assert (~t.loc[t.pair == "a-b", "null_mirrored_on_subtrahend"]).all()
    pb = MECH / "null_bins_curt_bin.csv"
    if not (pb.is_file() and bh.compact_path("noise_seed_E:1").is_file()):
        pytest.skip("null bins or cache absent")
    nb = pd.read_csv(pb)
    tabs = nl.load_noise()
    hours = {b: [] for b in nl.CURT_LABELS}
    for d, i, j in nl.oriented_pairs():
        lab = nl.bin_labels(tabs[j], wedges)["curt_bin"]          # the subtrahend
        cnt = pd.Series(np.ones(bh.HOURS)).groupby(pd.Categorical(lab), observed=False).sum()
        for b in nl.CURT_LABELS:
            hours[b].append(cnt[b])
    for b in nl.CURT_LABELS:
        r = nb[(nb.signal == "curt_nonpem_total") & (nb.bin == b)].iloc[0]
        assert abs(r.hours_mean - np.mean(hours[b])) <= 1e-9


def test_5_null_band_monotone_and_sign_symmetric():
    p = MECH / "null_duration_curt_pool.csv"
    if not p.is_file():
        pytest.skip("null_duration csv absent")
    t = pd.read_csv(p)
    assert len(t) == bh.HOURS
    assert (t["min"] <= t["p05"] + 1e-9).all() and (t["p05"] <= t["p50"] + 1e-9).all()
    assert (t["p50"] <= t["p95"] + 1e-9).all() and (t["p95"] <= t["max"] + 1e-9).all()
    assert np.allclose(t["min"].to_numpy(), -t["max"].to_numpy()[::-1], atol=1e-6)   # sign symmetry of the 48 series
    if not bh.compact_path("noise_seed_E:1").is_file():
        pytest.skip("cache absent")
    x1, x2 = bh.load_compact("noise_seed_E:1")["curt_pool"].to_numpy(), bh.load_compact("noise_seed_E:2")["curt_pool"].to_numpy()
    assert np.allclose(np.sort(x1 - x2)[::-1], -np.sort(x2 - x1), atol=1e-9)


def test_6_pair_rule_matches_PAIRS_md():
    df = pd.read_csv(MECH / "bo_rows_77.csv")
    assert len(df) == 36
    best, pairs = pr.choose(df)
    txt = (MECH / "PAIRS_77.md").read_text()
    m = re.search(r"\*\*a = `([^`]+)`\*\*.*?\*\*b = `([^`]+)`\*\*", txt, re.S)
    assert m and (best["a"], best["b"]) == (m.group(1), m.group(2))
    assert best["T_bar"] >= 1800 and best["rel_T_diff"] <= 0.05 and best["share_diff"] >= 0.08
    assert best["share_b120_a"] > best["share_b120_b"]


def test_7_loader_refuses_random_E_and_n0_E():
    for bad in ("random_E:1", "n0_E:25"):
        with pytest.raises(PermissionError):
            bh.run_dir(bad, extr="/nonexistent/extracts")
    with pytest.raises(PermissionError):
        bh.guard_path("/x/extracts/random_E/run_index_1/renewables.csv.gz")
    with pytest.raises(PermissionError):
        bh.guard_path(Path("/x/waves/n0_E/design_matrix.csv"))
    bh.guard_path("/x/extracts/noise_seed_E/run_index_1")        # allowed


def test_8_l252_export_sign_on_base():
    base = bh.load_compact(bh.BASE_KEY)
    assert (base["l252_export"] >= 0).mean() >= 0.99
    assert base["l252_export"].max() > 1000
