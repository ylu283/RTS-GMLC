#!/usr/bin/env python3
"""Prompt 77 §2.2 — compact hourly table (8,760 rows) per run from the full
extract tables, plus the common loader / guard code every other 77 script uses.

    cd trial_0826/ercot
    E77_EXTRACTS=<main checkout>/trial_0826/ercot/extracts \
      /opt/anaconda3/envs/bogp-botorch/bin/python analysis/hourly_mech_77/build_hourly_77.py <wave>:<index> [...]

Writes `hourly_77/<wave>__<index>.csv.gz` (noise_seed_E tables go to
`hourly_77/cache/`, gitignored). Never reads a path containing `random_E` or
`n0_E` (guard 5). Pool membership (§2.4) is read from `pool_77.json`, written
by `ptdf_77.py` before this script runs.
"""
import gzip
import hashlib
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ERCOT = HERE.parents[1]
for p in (str(ERCOT), str(ERCOT / "analysis" / "noise_v3")):
    if p not in sys.path:
        sys.path.insert(0, p)
import pool_objectives as po  # noqa: E402

E77_EXTRACTS = Path(os.environ.get(
    "E77_EXTRACTS",
    "/Users/yilu/Documents/GitHub/RTS-GMLC-ercot/trial_0826/ercot/extracts"))
DATA = ERCOT / "data" / "ercot123_2019_v2"
WAVES = ERCOT / "waves"
OUT = HERE / "hourly_77"
CACHE = OUT / "cache"
POOL_JSON = HERE / "pool_77.json"

BASE_KEY = "base_v3:1"
SITES = ["110", "140", "146", "163", "270", "274"]
SITE_BUS = {"110": 2, "140": 2, "146": 75, "163": 120, "270": 120, "274": 120}
BUS_SITES = {2: ["110", "140"], 75: ["146"], 120: ["163", "270", "274"]}
L252 = "L252"
L252_RATING = 700.0
L252_FROM, L252_TO = 87, 120
AT_LIMIT_FRAC = 0.99
FORBIDDEN = ("random_E", "n0_E")
IDENTITY_V3 = {"ruc_mipgap": 0.001, "ruc_time_limit": 1200.0}
THERMAL_TYPES = ["CT", "COAL", "NUC"]
HOURS = 8760

COLUMNS = (
    ["date", "hour", "t",
     "demand", "shed", "reserve_short", "total_cost", "fixed_cost", "var_cost",
     "renew_used",
     "wind_avail_total", "wind_avail_b2", "wind_avail_b75", "wind_avail_b120",
     "curt_nonpem_total"]
    + [f"curt_nonpem_{s}" for s in SITES]
    + [f"output_nonpem_{s}" for s in SITES]
    + ["curt_nonpem_pool_nonslate", "output_nonpem_pool_nonslate",
       "curt_nonpem_outside", "curt_pool", "pem_stream_total"]
    + [f"pem_stream_{s}" for s in SITES]
    + [f"pem_grid_{s}" for s in SITES]
    + [f"pem_grid_da_{s}" for s in SITES]
    + [f"avail_{s}" for s in SITES]
    + ["thermal_mw", "thermal_cost", "thermal_ct_mw", "thermal_coal_mw",
       "thermal_nuc_mw", "committed_mw", "n_committed", "transitions",
       "l252_export", "l252_abs_frac", "l252_at_limit", "l252_over",
       "l252_violation", "lmp_b120", "lmp_loadw", "lmp_spread"])


# --------------------------------------------------------------------------
# guards and paths
# --------------------------------------------------------------------------
def guard_path(p):
    """Guard 5: refuse any path that names random_E or n0_E."""
    s = str(p)
    for f in FORBIDDEN:
        if f in s:
            raise PermissionError(f"prompt 77 guard 5: refusing to read {s!r} ({f})")
    return Path(p)


def wave_of(key):
    wave, idx = key.split(":")
    return wave, idx


def run_dir(key, extr=None):
    extr = Path(extr) if extr is not None else E77_EXTRACTS
    wave, idx = wave_of(key)
    return guard_path(extr / wave / f"run_index_{idx}")


def compact_path(key):
    wave, idx = wave_of(key)
    base = OUT if wave != "noise_seed_E" else CACHE
    return base / f"{wave}__{idx}.csv.gz"


def read_identity(d):
    from read_noise import read_identity as _ri  # noqa: E402
    return _ri(str(d))


def check_run(key, extr=None):
    """Guard 1. Returns a dict for the inventory table (PART0 §1)."""
    extr = Path(extr) if extr is not None else E77_EXTRACTS
    assert extr.is_dir(), f"E77_EXTRACTS not a directory: {extr}"
    wave, idx = wave_of(key)
    d = run_dir(key, extr)
    assert d.is_dir(), f"{key}: no extract dir {d}"
    if wave == "base_v3":
        assert (d / "overall.csv").is_file(), f"{key}: overall.csv missing (base_v3 guard)"
        marker = "overall.csv (base_v3 has no COLLECTED marker)"
    else:
        assert (extr / wave / "COLLECTED").is_file(), f"{key}: no COLLECTED under {extr / wave}"
        marker = "COLLECTED"
    ident = read_identity(d)
    assert ident is not None, f"{key}: identity.txt missing"
    for k, v in IDENTITY_V3.items():
        assert ident.get(k) == v, f"{key}: identity {k} = {ident.get(k)} != {v}"
    man = json.loads((d / "extract_manifest.json").read_text())
    assert man.get("mode") == "full", f"{key}: manifest mode {man.get('mode')!r} != 'full'"
    md5_ok = {}
    for name, h in man["md5"].items():
        if not name.endswith(".csv.gz"):
            continue
        p = d / name
        assert p.is_file(), f"{key}: {name} missing"
        got = hashlib.md5(p.read_bytes()).hexdigest()
        assert got == h, f"{key}: md5 mismatch on {name}: {got} != {h}"
        md5_ok[name] = True
    assert set(md5_ok) == {"renewables.csv.gz", "thermal.csv.gz", "line_flows.csv.gz",
                           "bus_lmps.csv.gz"}, f"{key}: gz set {sorted(md5_ok)}"
    present = {n: (d / n).is_file() for n in
               ["hourly_summary.csv", "renewables_hourly.csv", "committed_hourly.csv",
                "line_summary.csv", "gen_summary.csv", "overall.csv", "reserves.csv",
                "daily_summary.csv", "extract_manifest.json", "pool_full_metrics.json",
                "renewables.csv.gz", "thermal.csv.gz", "line_flows.csv.gz", "bus_lmps.csv.gz"]}
    rows = {k: v for k, v in man.items() if isinstance(v, int)}
    return {"key": key, "marker": marker, "mode": man["mode"], "identity": ident["line"][:60],
            "md5_pass": sorted(md5_ok), "present": present, "rows": rows}


# --------------------------------------------------------------------------
# design (mw per site) and wind
# --------------------------------------------------------------------------
def design_mw(key, extr=None):
    """mw_<site> for the run from `design_matrix_used.csv` of its wave
    (base_v3 → all zeros)."""
    extr = Path(extr) if extr is not None else E77_EXTRACTS
    wave, idx = wave_of(key)
    if wave == "base_v3":
        return {s: 0.0 for s in SITES}
    dm = pd.read_csv(guard_path(extr / wave / "design_matrix_used.csv"),
                     float_precision="round_trip",
                     dtype={"oat_site": str, "replicate_of": str, "unit_type": str})
    r = dm[dm["index"].astype(int) == int(idx)]
    assert len(r) == 1, f"{key}: {len(r)} design rows"
    r = r.iloc[0]
    return {s: float(r[f"mw_{s}"]) for s in SITES}


def load_wind(data_dir=DATA):
    """REAL_TIME_wind.csv → frame (8,760 rows; index t) with one column per
    WIND GEN UID (string) plus date / hour."""
    W = pd.read_csv(Path(data_dir) / "REAL_TIME_wind.csv")
    W = W[W["Year"].astype(int) == 2019].reset_index(drop=True)
    assert len(W) == HOURS, f"REAL_TIME_wind: {len(W)} rows of 2019"
    date = (W["Year"].astype(int).astype(str) + "-"
            + W["Month"].astype(int).map("{:02d}".format) + "-"
            + W["Day"].astype(int).map("{:02d}".format))
    hour = W["Period"].astype(int) - 1
    cols = [c for c in W.columns if c not in ("Year", "Month", "Day", "Period")]
    gen = pd.read_csv(Path(data_dir) / "gen.csv")
    wind_uids = set(gen.loc[gen["Unit Type"] == "WIND", "GEN UID"].astype(str))
    assert set(map(str, cols)) == wind_uids and len(cols) == 82, (
        f"REAL_TIME_wind columns ({len(cols)}) != the 82 WIND GEN UIDs")
    out = W[cols].astype(float)
    out.columns = [str(c) for c in cols]
    out.insert(0, "hour", hour.to_numpy())
    out.insert(0, "date", date.to_numpy())
    assert out.duplicated(["date", "hour"]).sum() == 0
    return out


def load_pool(path=POOL_JSON):
    """§2.4 pool membership written by ptdf_77.py."""
    j = json.loads(Path(path).read_text())
    return {"nonslate": [str(u) for u in j["pool_nonslate"]],
            "members": [str(u) for u in j["pool_members"]]}


# --------------------------------------------------------------------------
# full tables
# --------------------------------------------------------------------------
def _check_hours(df, name, has_minute):
    if has_minute:
        assert set(df["Minute"].unique()) == {0}, f"{name}: Minute values {df['Minute'].unique()}"
    d = df["Date"].astype(str)
    assert d.str.fullmatch(r"\d{4}-\d{2}-\d{2}").all(), f"{name}: Date format"
    assert d.str.startswith("2019").all(), f"{name}: non-2019 rows after the drop"
    h = df["Hour"].astype(int)
    assert h.between(0, 23).all(), f"{name}: Hour out of 0–23"
    n = df[["Date", "Hour"]].drop_duplicates().shape[0]
    assert n == HOURS, f"{name}: {n} distinct (Date, Hour) != {HOURS}"


def drop_2020(df):
    return df[~df["Date"].astype(str).str.startswith("2020")]


def load_full(d):
    """The four gz tables + hourly_summary + committed_hourly of one run."""
    d = guard_path(d)
    rd = pd.read_csv(d / "renewables.csv.gz", dtype={"Generator": str})
    rd = drop_2020(rd)
    _check_hours(rd, "renewables", True)
    rd["is_pem"] = rd["is_pem"].astype(str).str.lower().eq("true")
    for c in ("Output", "Output DA", "Curtailment"):
        assert rd[c].notna().all(), f"renewables: NaN in {c}"
    td = pd.read_csv(d / "thermal.csv.gz", dtype={"Generator": str})
    td = drop_2020(td)
    _check_hours(td, "thermal", False)
    td["Unit State"] = td["Unit State"].astype(str).str.lower().eq("true").astype(int)
    for c in ("Dispatch", "Unit Cost"):
        assert td[c].notna().all(), f"thermal: NaN in {c}"
    lf = pd.read_csv(d / "line_flows.csv.gz", dtype={"Line": str})
    lf = drop_2020(lf)
    l252 = lf[lf["Line"] == L252].copy()
    assert len(l252) == HOURS, f"line_flows: {len(l252)} L252 rows"
    _check_hours(l252, "line_flows L252", True)
    assert l252[["Flow", "Violation"]].notna().all().all()
    del lf
    lm = pd.read_csv(d / "bus_lmps.csv.gz", usecols=["Date", "Hour", "Bus", "LMP"],
                     dtype={"Bus": str})
    lm = drop_2020(lm)
    _check_hours(lm, "bus_lmps", False)
    assert lm["LMP"].notna().all()
    hs = pd.read_csv(d / "hourly_summary.csv")
    hs = drop_2020(hs)
    _check_hours(hs, "hourly_summary", False)
    ch = pd.read_csv(d / "committed_hourly.csv")
    ch = drop_2020(ch)
    _check_hours(ch, "committed_hourly", False)
    return {"ren": rd, "th": td, "l252": l252, "lmp": lm, "hs": hs, "ch": ch}


def hour_index(hs):
    """Ordered (Date, Hour) → t mapping from hourly_summary."""
    key = hs[["Date", "Hour"]].copy()
    key["Date"] = key["Date"].astype(str)
    key["Hour"] = key["Hour"].astype(int)
    key = key.sort_values(["Date", "Hour"]).reset_index(drop=True)
    key["t"] = np.arange(len(key))
    return key


def _pivot_sum(df, mask, col, idx):
    """Σ col over rows of df[mask], grouped by (Date, Hour), aligned on idx."""
    g = df.loc[mask].groupby(["Date", "Hour"])[col].sum()
    out = idx.set_index(["Date", "Hour"]).join(g.rename("v"))["v"].fillna(0.0)
    return out.to_numpy(dtype=float)


def _unit_series(df, unit, col, idx):
    sub = df[df["Generator"] == unit]
    if len(sub) == 0:
        return np.zeros(len(idx))
    assert len(sub) == len(idx), f"unit {unit}: {len(sub)} rows"
    s = sub.set_index(["Date", "Hour"])[col]
    return s.reindex(pd.MultiIndex.from_frame(idx[["Date", "Hour"]])).to_numpy(dtype=float)


# --------------------------------------------------------------------------
# the compact table
# --------------------------------------------------------------------------
def build_table(full, wind, mw, pool_nonslate, data_dir=DATA, check_wind=True):
    """Assemble the §2.2 table from loaded tables.

    `full`: dict from load_full (or a synthetic equivalent); `wind`: load_wind
    frame; `mw`: {site: mw_s}; `pool_nonslate`: list of unit ids.
    Returns (DataFrame, guard3 dict).
    """
    hs, ch, rd, td, l252, lm = (full["hs"], full["ch"], full["ren"], full["th"],
                                full["l252"], full["lmp"])
    for df in (hs, ch, rd, td, l252, lm):
        df["Date"] = df["Date"].astype(str)
        df["Hour"] = df["Hour"].astype(int)
    idx = hour_index(hs)
    n = len(idx)
    out = pd.DataFrame({"date": idx["Date"].to_numpy(), "hour": idx["Hour"].to_numpy(),
                        "t": idx["t"].to_numpy()})
    hsi = hs.set_index(["Date", "Hour"]).reindex(pd.MultiIndex.from_frame(idx[["Date", "Hour"]]))
    for c, src in [("demand", "Demand"), ("shed", "LoadShedding"),
                   ("reserve_short", "ReserveShortfall"), ("total_cost", "TotalCosts"),
                   ("fixed_cost", "FixedCosts"), ("var_cost", "VariableCosts"),
                   ("renew_used", "RenewablesUsed")]:
        out[c] = hsi[src].to_numpy(dtype=float)

    # wind availability
    wkey = wind[["date", "hour"]].rename(columns={"date": "Date", "hour": "Hour"})
    assert (wkey["Date"].to_numpy() == idx["Date"].to_numpy()).all() and \
        (wkey["Hour"].to_numpy() == idx["Hour"].to_numpy()).all(), \
        "REAL_TIME_wind (Date, Hour) order != the run's"
    wcols = [c for c in wind.columns if c not in ("date", "hour")]
    out["wind_avail_total"] = wind[wcols].sum(axis=1).to_numpy()
    for b, ss in BUS_SITES.items():
        out[f"wind_avail_b{b}"] = wind[ss].sum(axis=1).to_numpy()

    # renewables
    vre = (~rd["is_pem"]) & rd["unit_type"].isin(["WIND", "PV"])
    out["curt_nonpem_total"] = _pivot_sum(rd, vre, "Curtailment", idx)
    for s in SITES:
        out[f"curt_nonpem_{s}"] = _unit_series(rd, s, "Curtailment", idx)
    for s in SITES:
        out[f"output_nonpem_{s}"] = _unit_series(rd, s, "Output", idx)
    pns = rd["Generator"].isin(pool_nonslate) & vre
    assert rd.loc[pns, "Generator"].nunique() == len(pool_nonslate), (
        f"pool non-slate units missing from renewables: "
        f"{set(pool_nonslate) - set(rd.loc[pns, 'Generator'])}")
    out["curt_nonpem_pool_nonslate"] = _pivot_sum(rd, pns, "Curtailment", idx)
    out["output_nonpem_pool_nonslate"] = _pivot_sum(rd, pns, "Output", idx)
    six_curt = sum(out[f"curt_nonpem_{s}"].to_numpy() for s in SITES)
    out["curt_nonpem_outside"] = (out["curt_nonpem_total"].to_numpy() - six_curt
                                  - out["curt_nonpem_pool_nonslate"].to_numpy())
    out["curt_pool"] = six_curt + out["curt_nonpem_pool_nonslate"].to_numpy()
    twins = {s: f"{s}_PEM" for s in SITES}
    present = {s: (rd["Generator"] == twins[s]).any() for s in SITES}
    out["pem_stream_total"] = _pivot_sum(rd, rd["is_pem"], "Curtailment", idx)
    for s in SITES:
        out[f"pem_stream_{s}"] = _unit_series(rd, twins[s], "Curtailment", idx)
    for s in SITES:
        out[f"pem_grid_{s}"] = _unit_series(rd, twins[s], "Output", idx)
    for s in SITES:
        out[f"pem_grid_da_{s}"] = _unit_series(rd, twins[s], "Output DA", idx)
    for s in SITES:
        out[f"avail_{s}"] = wind[s].to_numpy(dtype=float)
    tw_sum = sum(out[f"pem_stream_{s}"].to_numpy() for s in SITES)
    assert np.allclose(tw_sum, out["pem_stream_total"], atol=1e-6), \
        "Σ pem_stream_<site> != pem_stream_total (an is_pem unit outside the slate?)"

    # guard 3: wind conservation per slate site and hour
    g3 = {"max_conservation_abs": 0.0, "max_twin_avail_abs": 0.0,
          "max_twin_curt_over_mw": -np.inf, "stream_at_zero_wind_hours": 0,
          "twins_present": [s for s in SITES if present[s]]}
    for s in SITES:
        W = out[f"avail_{s}"].to_numpy()
        orig = out[f"curt_nonpem_{s}"].to_numpy() + out[f"output_nonpem_{s}"].to_numpy()
        twin = out[f"pem_stream_{s}"].to_numpy() + out[f"pem_grid_{s}"].to_numpy()
        g3["max_conservation_abs"] = max(g3["max_conservation_abs"],
                                         float(np.abs(W - orig - twin).max()))
        if present[s]:
            assert mw[s] > 0, f"site {s}: twin present but mw = {mw[s]}"
            g3["max_twin_avail_abs"] = max(g3["max_twin_avail_abs"],
                                           float(np.abs(twin - np.minimum(mw[s], W)).max()))
            g3["max_twin_curt_over_mw"] = max(g3["max_twin_curt_over_mw"],
                                              float((out[f"pem_stream_{s}"] - mw[s]).max()))
            g3["stream_at_zero_wind_hours"] += int(
                ((W == 0) & (out[f"pem_stream_{s}"].to_numpy() != 0)).sum())
        else:
            assert mw[s] == 0, f"site {s}: mw = {mw[s]} but no twin in renewables"
    if check_wind:
        assert g3["max_conservation_abs"] <= 1e-3, g3
        assert g3["max_twin_avail_abs"] <= 1e-3, g3
        assert g3["max_twin_curt_over_mw"] <= 1e-6, g3
        assert g3["stream_at_zero_wind_hours"] == 0, g3

    # thermal
    out["thermal_mw"] = _pivot_sum(td, td["Dispatch"].notna(), "Dispatch", idx)
    out["thermal_cost"] = _pivot_sum(td, td["Unit Cost"].notna(), "Unit Cost", idx)
    for ut in THERMAL_TYPES:
        out[f"thermal_{ut.lower()}_mw"] = _pivot_sum(td, td["unit_type"] == ut, "Dispatch", idx)
    chi = ch.set_index(["Date", "Hour"]).reindex(pd.MultiIndex.from_frame(idx[["Date", "Hour"]]))
    out["committed_mw"] = chi["committed_mw"].to_numpy(dtype=float)
    out["n_committed"] = chi["num_committed"].to_numpy(dtype=float)
    st = td.pivot(index=["Date", "Hour"], columns="Generator", values="Unit State")
    st = st.reindex(pd.MultiIndex.from_frame(idx[["Date", "Hour"]]))
    S = st.to_numpy(dtype=float)
    assert not np.isnan(S).any(), "thermal Unit State: missing unit-hours"
    trans = np.zeros(n)
    trans[1:] = (np.diff(S, axis=0) != 0).sum(axis=1)
    out["transitions"] = trans
    off_at_h0 = int((S[0] == 0).sum())

    # L252
    l2 = l252.set_index(["Date", "Hour"]).reindex(pd.MultiIndex.from_frame(idx[["Date", "Hour"]]))
    flow = l2["Flow"].to_numpy(dtype=float)
    out["l252_export"] = -flow
    out["l252_abs_frac"] = np.abs(flow) / L252_RATING
    out["l252_at_limit"] = (np.abs(flow) >= AT_LIMIT_FRAC * L252_RATING).astype(float)
    out["l252_over"] = (np.abs(flow) > L252_RATING).astype(float)
    out["l252_violation"] = l2["Violation"].to_numpy(dtype=float)

    # LMPs
    piv = lm.pivot(index=["Date", "Hour"], columns="Bus", values="LMP")
    knox = po.bus_name(str(data_dir), 120)
    assert knox in piv.columns, f"{knox!r} not in bus_lmps"
    load = po.hourly_load(str(data_dir)).rename(columns=po.bus_id_to_name(str(data_dir)))
    common = [c for c in piv.columns if c in load.columns]
    assert len(common) == piv.shape[1], "bus-name join incomplete"
    joined = piv.index.intersection(load.index)
    assert len(joined) == len(piv) == n, "(Date, Hour) join with REAL_TIME_load"
    P = piv.loc[joined, common]
    Wl = load.loc[joined, common].astype(float)
    wmean = pd.Series((P.to_numpy() * Wl.to_numpy()).sum(axis=1) / Wl.to_numpy().sum(axis=1),
                      index=joined)
    mi = pd.MultiIndex.from_frame(idx[["Date", "Hour"]])
    out["lmp_b120"] = P[knox].reindex(mi).to_numpy(dtype=float)
    out["lmp_loadw"] = wmean.reindex(mi).to_numpy(dtype=float)
    out["lmp_spread"] = out["lmp_loadw"] - out["lmp_b120"]

    out = out[COLUMNS]
    assert list(out.columns) == COLUMNS
    assert out.drop(columns=["date"]).notna().all().all(), "NaN in the compact table"
    assert len(out) == n
    g3["off_at_h0"] = off_at_h0
    g3["n_thermal_units"] = int(S.shape[1])
    # full-precision annual sums (the written table is rounded to 4 decimals)
    g3["annual_full"] = {"V1": float(out["curt_nonpem_total"].sum()), "E1": float(out["total_cost"].sum()),
                         "thermal_cost": float(out["thermal_cost"].sum()), "D1": float(out["pem_stream_total"].sum()),
                         "N4": float(out["l252_at_limit"].sum()), "transitions": float(out["transitions"].sum()),
                         "R4": float(out["transitions"].sum() + off_at_h0),
                         "max_abs_fixed_plus_var_minus_total": float(
                             (out["fixed_cost"] + out["var_cost"] - out["total_cost"]).abs().max())}
    return out, g3


def build(key, extr=None, data_dir=DATA, pool_nonslate=None, write=True):
    """Build (and write) the compact table of one run; returns (df, info)."""
    t0 = time.time()
    extr = Path(extr) if extr is not None else E77_EXTRACTS
    inv = check_run(key, extr)
    d = run_dir(key, extr)
    if pool_nonslate is None:
        pool_nonslate = load_pool()["nonslate"]
    full = load_full(d)
    wind = load_wind(data_dir)
    mw = design_mw(key, extr)
    df, g3 = build_table(full, wind, mw, pool_nonslate, data_dir)
    del full
    info = {"key": key, "inventory": inv, "guard3": g3, "mw": mw,
            "thermal_unit_types": None, "build_s": None}
    if write:
        p = compact_path(key)
        p.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(p, "wt", newline="") as f:
            df.to_csv(f, index=False, float_format="%.4f")
        info["path"] = str(p)
    info["build_s"] = round(time.time() - t0, 1)
    return df, info


def load_compact(key):
    """Read a committed / cached compact table (no extract access)."""
    p = compact_path(key)
    assert p.is_file(), f"compact table missing: {p} (run build_hourly_77.py {key})"
    df = pd.read_csv(p, dtype={"date": str})
    assert list(df.columns) == COLUMNS, f"{p}: column set differs from §2.2"
    assert len(df) == HOURS
    return df


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    assert argv, "usage: build_hourly_77.py <wave>:<index> [...]"
    import resource
    infos = []
    for key in argv:
        df, info = build(key)
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e9
        print(f"{key}: {info['path']} ({info['build_s']} s; peak RSS {rss:.2f} GB) "
              f"guard3 {info['guard3']}")
        infos.append(info)
        del df
    (HERE / "build_info_77.json").write_text(json.dumps(infos, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
