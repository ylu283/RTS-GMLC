#!/usr/bin/env python3
"""Prompt 77 §2.4 — DC PTDFs of L252 from branch.csv / bus.csv and the pool
membership (fixed from network data before any Δ is read).

    cd trial_0826/ercot && /opt/anaconda3/envs/bogp-botorch/bin/python analysis/hourly_mech_77/ptdf_77.py

Writes `ptdf_77.csv` (one row per WIND / PV bus: PTDF_L252, difference to
bus 120, units, pmax, in_pool) and `pool_77.json` (members, non-slate
members, the T2 gate of §5.4). Reads no extract.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_hourly_77 import DATA, SITES, SITE_BUS, L252, L252_RATING, L252_FROM, L252_TO  # noqa: E402

POOL_TOL = 0.05
EXPECTED_NONSLATE = ["275", "116", "273"]


def dc_ptdf_line(branch, bus, line_uid, slack=None):
    """PTDF of `line_uid` for an injection at every bus (withdrawal at the
    slack). Reactance X per unit; all branches in service (branch.csv has no
    status column). Returns (Series indexed by Bus ID, slack id)."""
    ids = bus["Bus ID"].astype(int).to_numpy()
    pos = {b: i for i, b in enumerate(ids)}
    n = len(ids)
    x = branch["X"].astype(float).to_numpy()
    assert (x > 0).all(), "branch.csv: non-positive reactance"
    fb = branch["From Bus"].astype(int).map(pos).to_numpy()
    tb = branch["To Bus"].astype(int).map(pos).to_numpy()
    assert not (np.isnan(fb.astype(float)).any() or np.isnan(tb.astype(float)).any())
    b = 1.0 / x
    B = np.zeros((n, n))
    for i in range(len(x)):
        f, t = fb[i], tb[i]
        B[f, f] += b[i]
        B[t, t] += b[i]
        B[f, t] -= b[i]
        B[t, f] -= b[i]
    slack = int(ids[0]) if slack is None else int(slack)
    s = pos[slack]
    keep = [i for i in range(n) if i != s]
    Bred = B[np.ix_(keep, keep)]
    li = branch.index[branch["UID"].astype(str) == line_uid]
    assert len(li) == 1, f"{line_uid}: {len(li)} branches"
    li = li[0]
    f, t = fb[li], tb[li]
    # theta for a unit injection at each kept bus
    theta = np.zeros((n, n))
    theta[np.ix_(keep, keep)] = np.linalg.solve(Bred, np.eye(n - 1))
    ptdf = b[li] * (theta[f, :] - theta[t, :])   # row: injection bus
    return pd.Series(ptdf, index=ids, name=f"PTDF_{line_uid}"), slack


def main(argv=None):
    br = pd.read_csv(DATA / "branch.csv")
    bus = pd.read_csv(DATA / "bus.csv")
    gen = pd.read_csv(DATA / "gen.csv")
    r = br[br["UID"].astype(str) == L252].iloc[0]
    assert float(r["Cont Rating"]) == L252_RATING and int(r["From Bus"]) == L252_FROM \
        and int(r["To Bus"]) == L252_TO, "L252 rating / terminals differ from the prompt"
    fallback = False
    try:
        ptdf, slack = dc_ptdf_line(br, bus, L252)
        assert np.isfinite(ptdf.to_numpy()).all()
    except (np.linalg.LinAlgError, AssertionError) as e:  # fallback of §2.4
        print(f"PTDF solve failed ({e}); fallback pool = slate sites + bus-120 units")
        fallback = True
        ptdf, slack = None, None

    vre = gen[gen["Unit Type"].isin(["WIND", "PV"])].copy()
    vre["GEN UID"] = vre["GEN UID"].astype(str)
    vre["Bus ID"] = vre["Bus ID"].astype(int)
    rows = []
    for b, g in vre.groupby("Bus ID"):
        p = float(ptdf[b]) if not fallback else np.nan
        d = p - float(ptdf[120]) if not fallback else np.nan
        in_pool = (abs(d) <= POOL_TOL) if not fallback else (b == 120)
        rows.append({"bus": int(b), "bus_name": str(bus.loc[bus["Bus ID"] == b, "Bus Name"].iloc[0]),
                     "ptdf_L252": p, "ptdf_minus_bus120": d, "in_pool": bool(in_pool),
                     "n_units": int(len(g)), "pmax_mw": float(g["PMax MW"].sum()),
                     "units": " ".join(sorted(g["GEN UID"])),
                     "slate_sites": " ".join(s for s in SITES if SITE_BUS[s] == b)})
    t = pd.DataFrame(rows).sort_values("ptdf_minus_bus120", key=lambda s: s.abs())
    t.to_csv(HERE / "ptdf_77.csv", index=False)

    pool_buses = set(t.loc[t["in_pool"], "bus"])
    flagged = [s for s in SITES if SITE_BUS[s] not in pool_buses]
    pool_buses |= {SITE_BUS[s] for s in SITES}     # slate sites stay in by definition
    members = vre[vre["Bus ID"].isin(pool_buses)]
    member_ids = sorted(members["GEN UID"], key=int)
    nonslate = [u for u in member_ids if u not in SITES]
    for u in SITES + EXPECTED_NONSLATE:
        assert u in member_ids, f"unit {u} not in the pool: {member_ids}"
    gate = {}
    for b in (2, 75):
        gate[str(b)] = (abs(float(t.loc[t["bus"] == b, "ptdf_minus_bus120"].iloc[0])) > POOL_TOL
                        if not fallback else None)
    out = {"line": L252, "rating_mw": L252_RATING, "slack_bus": slack, "tolerance": POOL_TOL,
           "fallback": fallback, "pool_buses": sorted(int(b) for b in pool_buses),
           "pool_members": member_ids, "pool_nonslate": nonslate, "slate_sites": SITES,
           "slate_sites_outside_tolerance": flagged,
           "pool_pmax_mw": float(members["PMax MW"].sum()),
           "ptdf_bus120": (float(ptdf[120]) if not fallback else None),
           "ptdf_diff_bus2": (float(t.loc[t["bus"] == 2, "ptdf_minus_bus120"].iloc[0]) if not fallback else None),
           "ptdf_diff_bus75": (float(t.loc[t["bus"] == 75, "ptdf_minus_bus120"].iloc[0]) if not fallback else None),
           "t2_gate_open": {k: v for k, v in gate.items()},
           "pool_members_with_pmax": {u: float(p) for u, p in
                                      zip(members["GEN UID"], members["PMax MW"])}}
    (HERE / "pool_77.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k != "pool_members_with_pmax"}, indent=1))
    print(t.head(12).to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
