"""Prompt 69 (v1.1): re-select the ERCOT objective vector with the RTS-GMLC
criteria (track B). Zero simulation.

Method (prompt 69 §0 R1-R10 as amended by §6):
  R1  candidates = E1, V1, R1, R2, R4, N1, N4 (all minimize); D1, X1 and the
      system net-cost lens E1 - 40*D1 are DIAGNOSTIC columns.
  R2  readable iff LOOCV Q2 >= 0.5 (house Matern-2.5 ARD GP on u_*, standardized
      y, hyperparameters fitted once on all 48, exact LOO); WELL-MODELLED iff
      Q2 >= 0.8. R1 == 0 on every row -> DEAD before any fit.
  R3  oriented Pearson AND Spearman on n0_E; REDUNDANT iff min(r_P, r_S) >= 0.96,
      complete linkage, oriented sign agrees on the 18 wave-D rows; BORDERLINE iff
      the Fisher-z 90 % interval of min(r_P, r_S) contains 0.96.
  R4  Kendall tau_b on every pair.
  R5  drop-one non-dominated status: overlap = fraction of the 48 points whose
      status is unchanged; "adds nothing" iff <= 1 point flips.
  R6  location: Delta_loc = Q2_full - Q2_T (T = pem_mw alone); SENSITIVE iff
      Delta_loc >= 0.10 AND wave-D S' >= 0.5 at >= 2 of 3 levels.
  R7  stakeholder meaning (one line each).
  R8  Pareto fraction of the 48 rows under every 2-5 member vector of survivors.
  R9  judgment, labelled PROVISIONAL.

Data: n0_E through `pool_standings.build_wave(wave="n0_E")` ONLY (never
`ercot_gp_loader.load`, never `land_ercot_n0.load()`, never extracts/random_E).
Candidates are LEVELS, not deltas vs base: every statistic here is shift-invariant.

Run:  /opt/anaconda3/bin/python analysis/rts_rule_E/rts_criteria_E.py --all
"""
import argparse
import datetime as dt
import itertools
import json
import os
import subprocess
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ERCOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for _p in (ERCOT,):
    if _p not in sys.path:
        sys.path.insert(0, _p)

POOL = os.path.join(ERCOT, "analysis", "pool")
WAVES = os.path.join(ERCOT, "waves")
OUT = HERE
FIGS = os.path.join(OUT, "figs")

WAVE = "n0_E"
N_ROWS = 48
SEED = 69

CANDIDATES = ["E1", "V1", "R1", "R2", "R4", "N1", "N4"]      # R1 (7 candidates)
DIAGNOSTICS = ["D1", "X1", "LENS", "N1_off"]                 # never seated
LENS_PRICE = 40.0                                            # $/MWh (65 §2.4)
U_COLS = ["u_110", "u_140", "u_146", "u_163", "u_270", "u_274"]
MW_COLS = [c.replace("u_", "mw_") for c in U_COLS]
BUS120_SITES = ["163", "270", "274"]

# bars (prompt 69 §6)
Q2_READABLE = 0.50
Q2_WELL = 0.80
R_CLUSTER = 0.96
R_MIDDLE = 0.79
TAU_DROP = 0.86
FISHER_LEVEL = 0.90
DLOC_BAR = 0.10
SPRIME_BAR = 0.5
SPRIME_LEVELS_NEEDED = 2
FLIP_ADDS_NOTHING = 1
M_RANGE = (2, 5)
WAVED_NULL_BAND = 0.47

# Disclosure only (acceptance round): rule-v2 B_j (POOL_N0E_STANDINGS_v2 §3, two-run scale, pooled nu) and the
# noise_v3 perturbation bar / sigma_hat (ercot_noise_seed.json per_candidate B_pert / sigma_hat_pert). NOT used by
# this method; printed beside the R6 verdict and the R4 seat because the reviewers asked for the scale.
RULE_V2_B = {"V1": 1.874e4, "E1": 1.862e6, "R4": 250.006, "N1": 216.565, "N4": 45.129, "R2": 111.791}
STAGE_SHAS = {"stage1": "0bd2a55", "stage2": "dc5c5b9"}


def _noise_bars():
    p = os.path.join(ERCOT, "analysis", "noise_v3", "ercot_noise_seed.json")
    try:
        with open(p) as f:
            pc = json.load(f)["per_candidate"]
        return ({k: float(v["B_pert"]) for k, v in pc.items() if "B_pert" in v},
                {k: float(v["sigma_hat_pert"]) for k, v in pc.items() if "sigma_hat_pert" in v})
    except (OSError, KeyError, ValueError):
        return {}, {}


NOISE_B, NOISE_SIGMA = _noise_bars()

DIRECTION = {c: "min" for c in CANDIDATES}
DIRECTION.update({"D1": "-", "X1": "min", "LENS": "min", "N1_off": "min"})

# R7 stakeholder meaning (prompt 69 §6 item 8)
MEANING = {
    "E1": "system production cost (ERCOT operator / ratepayers; E4 would be the consumer-payment view)",
    "V1": "true VRE curtailment (wind owners: PTC revenue)",
    "R1": "firm-load reliability: load shed (DEAD here, 0 on every row)",
    "R2": "ancillary-service adequacy: RRS/ECRS reserve shortfall",
    "R4": "thermal fleet cycling O&M: `Total on/offs` counts starts AND stops (about 2 x RTS g5)",
    "N1": "ERCOT-wide congestion: line-hours >= 99 % over all lines",
    "N4": "bus-120 export (L252) relief: pocket flowgate hours (transmission planner)",
    "D1": "PEM developer: H2 electricity (diagnostic)",
    "X1": "CO2 by fuel factor (diagnostic)",
    "LENS": "system net cost E1 - 40*D1 (diagnostic; the $40 twin offer is excluded from E1)",
    "N1_off": "N1 - N4: congestion outside the pocket (diagnostic)",
}
# survivor judgment inside a cluster: lower = clearer stakeholder meaning (R3)
MEANING_RANK = {"V1": 1, "E1": 2, "N4": 3, "R2": 4, "R4": 5, "N1": 6}
MEANING_REASON = {
    "V1": "PI-named headline outcome; one physical quantity (MWh) with one owner class",
    "E1": "PI-named cost outcome; one ledger line of the operator",
    "N4": "one flowgate (L252) the planner can name; narrower than N1",
    "R2": "one ancillary-service product shortfall",
    "R4": "counts starts and stops together; two fleets mixed",
    "N1": "sums 99 %-loaded hours over every line; many owners, no single question",
}


# --------------------------------------------------------------------------
# data
# --------------------------------------------------------------------------
def load_n0E():
    import pool_standings as ps
    import pool_objectives as po
    wide = ps.build_wave(wave=WAVE, verbose=False)
    assert len(wide) == N_ROWS, len(wide)
    assert int(wide["suspect"].sum()) == 0, "SUSPECT rows on n0_E"
    assert (wide["R1"].astype(float) == 0.0).all(), "R1 not identically 0"
    assert (wide["N4"].astype(float) == wide["N4_L252"].astype(float)).all(), "N4 != N4_L252"
    defs = po.load_defs()["candidates"]
    assert defs["D1"]["unit"] == "MWh" and defs["E1"]["unit"] == "$", "lens units"
    for c in CANDIDATES:
        assert defs[c]["dir"] == "min", (c, defs[c]["dir"])
    wide = wide.copy()
    wide["index"] = wide["index"].astype(int)
    wide = wide.set_index("index", drop=False)
    dm = pd.read_csv(os.path.join(WAVES, WAVE, "design_matrix.csv"), float_precision="round_trip")
    dm["index"] = dm["index"].astype(int)
    dm = dm.set_index("index", drop=False).loc[wide.index]
    assert len(dm) == N_ROWS
    T = dm["pem_mw"].to_numpy(float)
    assert np.allclose(dm[MW_COLS].sum(axis=1).to_numpy(), T, rtol=1e-9, atol=1e-6)
    assert np.allclose(wide["pem_mw"].to_numpy(float), T, rtol=1e-9, atol=1e-6)
    assert ((dm[U_COLS] >= -1e-12) & (dm[U_COLS] <= 1 + 1e-12)).all().all()
    X = pd.DataFrame({"T": T}, index=wide.index)
    for c in U_COLS + MW_COLS:
        X[c] = dm[c].to_numpy(float)
    X["s120"] = sum(dm[f"mw_{s}"].to_numpy(float) for s in BUS120_SITES) / T
    assert ((X["s120"] >= 0) & (X["s120"] <= 1 + 1e-12)).all()
    Y = pd.DataFrame(index=wide.index)
    for c in CANDIDATES + ["D1", "X1"]:
        Y[c] = wide[c].astype(float).to_numpy()
    Y["LENS"] = Y["E1"] - LENS_PRICE * Y["D1"]
    Y["N1_off"] = Y["N1"] - Y["N4"]
    assert not Y.isna().any().any()
    return wide, X, Y


def load_waveD():
    w = pd.read_csv(os.path.join(POOL, "pool_wavedD_wide.csv"))
    w = w[w["index"].astype(int).between(1, 18)].copy()
    assert len(w) == 18
    assert (~w["is_nuclear_design"].astype(bool)).all() and (w["unit_type"] == "WIND").all()
    assert sorted(w["site"].astype(str).unique()) == sorted(["110", "140", "146", "163", "270", "274"])
    assert w.groupby("site")["level_id"].nunique().eq(3).all()
    assert (w["N4"].astype(float) == w["N4_L252"].astype(float)).all()
    assert (w["R1"].astype(float) == 0).all()
    Y = pd.DataFrame(index=w["index"].astype(int))
    for c in CANDIDATES + ["D1", "X1"]:
        Y[c] = w[c].astype(float).to_numpy()
    Y["LENS"] = Y["E1"] - LENS_PRICE * Y["D1"]
    Y["N1_off"] = Y["N1"] - Y["N4"]
    meta = w[["index", "site", "level_id", "pem_mw"]].copy()
    return Y, meta


def oriented(Y, cols):
    """Minimize-oriented copy: maximize ids are multiplied by -1 (none here;
    D1 has dir '-' and is left as a level)."""
    O = Y[cols].copy()
    for c in cols:
        if DIRECTION.get(c) == "max":
            O[c] = -O[c]
    return O


# --------------------------------------------------------------------------
# R2: house GP, LOOCV
# --------------------------------------------------------------------------
def house_gp(U, y, seed=SEED):
    from analysis.ercot_gp import ercot_gp_status as egs
    import torch
    assert egs.FIT_IMPL is None, "v2 fit installed; prompt 69 wants the house fit"
    egs.SEED = seed                       # fit() calls torch.manual_seed(egs.SEED); house default is 0
    torch.manual_seed(seed)
    gp = egs.fit(np.asarray(U, float), np.asarray(y, float), egs.DEFAULT_ARM)
    res = egs.loo(gp, np.asarray(y, float), egs.DEFAULT_ARM)
    m = res["metrics"]
    ls = gp.model.covar_module.base_kernel.lengthscale.detach().numpy().ravel()
    s_t, _ = egs.noise_sd(gp)
    return gp, res, {"q2": float(m["r2"]), "rmse": float(m["rmse"]), "cov95": int(m["cov95"]),
                     "rmse_pct_range": float(m["rmse_pct_range"]),
                     "range_over_rmse": float(100.0 / m["rmse_pct_range"]) if m["rmse_pct_range"] > 0 else np.inf,
                     "noise_sd_raw": float(s_t), "lengthscales_std": ";".join(f"{v:.3g}" for v in ls)}


def readable_grade(q2, dead):
    if dead:
        return "DEAD"
    if q2 >= Q2_WELL:
        return "WELL-MODELLED"
    if q2 >= Q2_READABLE:
        return "READABLE"
    return "UNREADABLE"


# --------------------------------------------------------------------------
# R3 / R4: correlations, Fisher z, Kendall, complete-linkage clusters
# --------------------------------------------------------------------------
def fisher_interval(r, n, level=FISHER_LEVEL):
    r = float(np.clip(r, -0.999999, 0.999999))
    z = np.arctanh(r)
    se = 1.0 / np.sqrt(n - 3)
    q = stats.norm.ppf(0.5 + level / 2)
    return float(np.tanh(z - q * se)), float(np.tanh(z + q * se))


def corr_matrices(O):
    rp = O.corr(method="pearson")
    rs = O.corr(method="spearman")
    rk = O.corr(method="kendall")       # pandas kendall = tau_b
    return rp, rs, rk


def kendall_null_se(n):
    return float(np.sqrt(2 * (2 * n + 5) / (9 * n * (n - 1))))


def complete_linkage_clusters(ids, redundant):
    """Agglomerative complete linkage: merge the two clusters whose weakest
    cross pair is redundant (every pair in the merged cluster is redundant);
    `redundant` = {(a, b): bool} for unordered pairs."""
    def red(a, b):
        return bool(redundant.get((a, b), redundant.get((b, a), False)))
    clusters = [[i] for i in ids]
    changed = True
    while changed:
        changed = False
        for i, j in itertools.combinations(range(len(clusters)), 2):
            if all(red(a, b) for a in clusters[i] for b in clusters[j]):
                merged = clusters[i] + clusters[j]
                clusters = [c for k, c in enumerate(clusters) if k not in (i, j)] + [merged]
                changed = True
                break
    return [sorted(c, key=ids.index) for c in clusters]


def survivor(cluster):
    return min(cluster, key=lambda c: MEANING_RANK[c])


# --------------------------------------------------------------------------
# R5 / R8: non-dominated sets, drop-one overlap, Pareto fraction
# --------------------------------------------------------------------------
def nondominated_mask(F):
    """F: (n, m) minimize. Point i is non-dominated iff no j has F[j] <= F[i]
    on every objective and F[j] < F[i] on at least one."""
    F = np.asarray(F, float)
    n = len(F)
    nd = np.ones(n, dtype=bool)
    for i in range(n):
        le = (F <= F[i]).all(axis=1)
        lt = (F < F[i]).any(axis=1)
        dom = le & lt
        dom[i] = False
        if dom.any():
            nd[i] = False
    return nd


def pareto_fraction(F):
    return float(nondominated_mask(F).mean())


def vkey(vector):
    """Canonical vector label: members in CANDIDATES order joined by '+'."""
    return "+".join(sorted(vector, key=CANDIDATES.index))


def front_margins(O, rest, c, full, drop):
    """For every point that is non-dominated under rest + [c] but dominated under
    `rest`, the margin in c units: min over its dominators j (under `rest`) of
    c_j - c_i (> 0 by construction). Compared with c's LOO RMSE this says
    whether the seat's extra front points are resolved by the surface."""
    F = O[rest].to_numpy(float)
    y = O[c].to_numpy(float)
    out = []
    for i in np.where(full & ~drop)[0]:
        dom = (F <= F[i]).all(axis=1) & (F < F[i]).any(axis=1)
        dom[i] = False
        assert dom.any(), (c, i)
        out.append(float((y[dom] - y[i]).min()))
    return np.asarray(out, float)


def drop_one(O, vector, rmse=None):
    """Rows: dropped member -> front sizes, flipped points, overlap (+ margins of
    the lost front points in the dropped member's units, vs its LOO RMSE)."""
    full = nondominated_mask(O[vector].to_numpy())
    rows = []
    for c in vector:
        rest = [v for v in vector if v != c]
        drop = nondominated_mask(O[rest].to_numpy())
        flipped = int((full != drop).sum())
        row = {"vector": vkey(vector), "M": len(vector), "dropped": c,
               "front_full": int(full.sum()), "front_drop": int(drop.sum()),
               "flipped": flipped, "overlap": float(1 - flipped / len(full)),
               "lost_from_front": int((full & ~drop).sum()),
               "gained_in_front": int((~full & drop).sum()),
               "adds_nothing": bool(flipped <= FLIP_ADDS_NOTHING)}
        mg = front_margins(O, rest, c, full, drop)
        assert len(mg) == row["lost_from_front"] and (mg > 0).all(), c
        row["margin_min"] = float(mg.min()) if len(mg) else np.nan
        row["margin_median"] = float(np.median(mg)) if len(mg) else np.nan
        if rmse is not None and c in rmse and np.isfinite(rmse[c]):
            row["rmse"] = float(rmse[c])
            row["n_lost_resolved_ge_rmse"] = int((mg >= rmse[c]).sum())
            row["n_lost_within_rmse"] = int((mg < rmse[c]).sum())
        else:
            row["rmse"], row["n_lost_resolved_ge_rmse"], row["n_lost_within_rmse"] = np.nan, np.nan, np.nan
        rows.append(row)
    return rows


# --------------------------------------------------------------------------
# figures (bold labels and ticks; assert before draw)
# --------------------------------------------------------------------------
def _mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 12, "font.weight": "bold", "axes.labelweight": "bold",
                         "axes.titleweight": "bold", "figure.titleweight": "bold"})
    return plt


def _bold(ax):
    for t in ax.get_xticklabels() + ax.get_yticklabels():
        t.set_fontweight("bold")


def fig_clustermap(rp, rs, tag, n, title):
    import seaborn as sns
    plt = _mpl()
    ids = list(rp.columns)
    M = rp.to_numpy(float)
    assert M.shape == (len(ids), len(ids)) and np.isfinite(M).all(), tag
    assert np.allclose(M, M.T) and np.allclose(np.diag(M), 1.0), tag
    ann = np.empty(M.shape, dtype=object)
    for i in range(len(ids)):
        for j in range(len(ids)):
            ann[i, j] = f"{rp.iat[i, j]:.2f}\n{rs.iat[i, j]:.2f}"
    from scipy.cluster.hierarchy import linkage
    from scipy.spatial.distance import squareform
    Dm = 1.0 - np.minimum(rp.to_numpy(float), rs.to_numpy(float))
    Dm = 0.5 * (Dm + Dm.T)
    np.fill_diagonal(Dm, 0.0)
    assert (Dm >= -1e-12).all(), tag
    Z = linkage(squareform(np.clip(Dm, 0, None), checks=False), method="complete")
    g = sns.clustermap(rp, row_linkage=Z, col_linkage=Z, cmap="coolwarm", vmin=-1, vmax=1, annot=False,
                       figsize=(8, 8), cbar_pos=(0.02, 0.8, 0.03, 0.15))
    ax = g.ax_heatmap
    order_r = [ids[i] for i in g.dendrogram_row.reordered_ind]
    order_c = [ids[i] for i in g.dendrogram_col.reordered_ind]
    for i, a in enumerate(order_r):
        for j, b in enumerate(order_c):
            ia, jb = ids.index(a), ids.index(b)
            ax.text(j + 0.5, i + 0.5, ann[ia, jb], ha="center", va="center", fontsize=9, fontweight="bold",
                    color="black")
            if a != b and min(rp.iat[ia, jb], rs.iat[ia, jb]) >= R_CLUSTER:
                ax.add_patch(plt.Rectangle((j, i), 1, 1, fill=False, ec="green", lw=3))
    n_green = sum(1 for i in range(len(ids)) for j in range(i + 1, len(ids))
                  if min(rp.iat[i, j], rs.iat[i, j]) >= R_CLUSTER)
    reached = f"({n_green} pair{'s' if n_green != 1 else ''} reached)" if n_green else "(none reached)"
    g.fig.suptitle(f"{title}\nPearson (top) / Spearman (bottom); green = min(r_P, r_S) >= {R_CLUSTER} {reached}; n = {n}",
                   fontsize=11, y=0.995)
    _bold(ax)
    for t in g.ax_cbar.get_yticklabels():
        t.set_fontweight("bold")
    path = os.path.join(FIGS, f"fig_clustermap_{tag}.png")
    g.savefig(path, dpi=130)
    plt.close("all")
    return path


def fig_parity(loo_res, Y, cands):
    plt = _mpl()
    k = len(cands)
    nc = 3
    nr = int(np.ceil(k / nc))
    fig, axes = plt.subplots(nr, nc, figsize=(5.4 * nc, 4.4 * nr), squeeze=False)
    for ax in axes.ravel()[k:]:
        ax.axis("off")
    for p, c in enumerate(cands):
        ax = axes.ravel()[p]
        if loo_res[c] is None:
            ax.text(0.5, 0.5, f"{c}: DEAD\n(0 on every row; no fit)", ha="center", va="center", fontsize=13)
            ax.set_xticks([]); ax.set_yticks([])
            ax.set_title(c)
            continue
        r, m = loo_res[c]
        y = Y[c].to_numpy(float)
        mu, sd = r["mu_t"], r["sd_t"]
        assert len(mu) == len(y) == N_ROWS and np.isfinite(mu).all() and np.isfinite(sd).all() and (sd > 0).all(), c
        o = np.argsort(mu)
        x = np.arange(N_ROWS)
        ax.fill_between(x, (mu - 1.96 * sd)[o], (mu + 1.96 * sd)[o], color="C0", alpha=0.25, label="LOO 95 % band")
        ax.plot(x, mu[o], color="C0", lw=2, label="LOO prediction")
        ax.plot(x, y[o], "o", color="C3", ms=4, label="observed")
        ax.set_title(f"{c}  Q2 = {m['q2']:.3f}  RMSE = {m['rmse']:.3g}\ncov95 = {m['cov95']}/{N_ROWS}  "
                     f"range/RMSE = {m['range_over_rmse']:.1f}", fontsize=10)
        ax.set_xlabel("n0_E row (sorted by LOO prediction)")
        ax.set_ylabel(c)
        ax.grid(alpha=0.3)
        _bold(ax)
        if p == 0:
            ax.legend(fontsize=8)
    fig.suptitle("LOOCV parity, house Matern-2.5 ARD GP on u_1..u_6 (n = 48, seed 69)", fontsize=12)
    fig.tight_layout()
    path = os.path.join(FIGS, "fig_loocv_parity.png")
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


def fig_dropone(rows, vector_label):
    plt = _mpl()
    df = pd.DataFrame(rows)
    assert len(df) > 0 and df["overlap"].between(0, 1).all()
    fig, ax = plt.subplots(figsize=(1.6 * len(df) + 3, 4.2))
    cols = ["C3" if a else "C0" for a in df["adds_nothing"]]
    ax.bar(df["dropped"], df["flipped"], color=cols)
    for i, (f, fs, fd) in enumerate(zip(df["flipped"], df["front_full"], df["front_drop"])):
        y_txt = max(f + 0.3, FLIP_ADDS_NOTHING + 1.2)       # keep the label clear of the dashed bar line
        ax.text(i, y_txt, f"{f} flip\n{fs}->{fd}", ha="center", fontsize=9, fontweight="bold")
    ax.axhline(FLIP_ADDS_NOTHING + 0.5, color="k", ls="--", lw=1)
    ax.set_xlabel("dropped objective")
    ax.set_ylabel("points whose ND status flips (of 48)")
    ax.set_title(f"Drop-one from {vector_label}: red = adds nothing (<= {FLIP_ADDS_NOTHING} flip)", fontsize=11)
    ax.grid(alpha=0.3, axis="y")
    _bold(ax)
    fig.tight_layout()
    path = os.path.join(FIGS, "fig_dropone_overlap.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def fig_location(X, Y, cand_tab, cands):
    plt = _mpl()
    k = len(cands)
    nc = 3
    nr = int(np.ceil(k / nc))
    fig, axes = plt.subplots(nr, nc, figsize=(5.4 * nc, 4.3 * nr), squeeze=False)
    for ax in axes.ravel()[k:]:
        ax.axis("off")
    T, s = X["T"].to_numpy(float), X["s120"].to_numpy(float)
    assert np.isfinite(T).all() and np.isfinite(s).all()
    for p, c in enumerate(cands):
        ax = axes.ravel()[p]
        row = cand_tab.loc[c]
        y = Y[c].to_numpy(float)
        if row["readable"] == "DEAD":
            ax.text(0.5, 0.5, f"{c}: DEAD", ha="center", va="center", fontsize=13)
            ax.set_xticks([]); ax.set_yticks([]); ax.set_title(c)
            continue
        sc = ax.scatter(T, y, c=s, cmap="viridis", s=40, edgecolor="k", lw=0.4)
        ax.set_title(f"{c}: Q2_full {row['q2']:.3f}, Q2_T {row['q2_T']:.3f}, Delta_loc {row['delta_loc']:+.3f}\n"
                     f"S' {row['s_prime_L60']:.2f}/{row['s_prime_L120']:.2f}/{row['s_prime_L180']:.2f} "
                     f"-> {row['location']}", fontsize=9.5)
        ax.set_xlabel("T = pem_mw (MW)")
        ax.set_ylabel(c)
        ax.grid(alpha=0.3)
        _bold(ax)
        cb = fig.colorbar(sc, ax=ax)
        cb.set_label("bus-120 share s", fontweight="bold")
        for t in cb.ax.get_yticklabels():
            t.set_fontweight("bold")
    fig.suptitle("Location panel: level vs total MW, colour = bus-120 share; Delta_loc = Q2_full - Q2_T\n"
                 "V1 and N4 look identical in T; the R6 verdict (Delta_loc, bounded by 1 - Q2_T) is not visible here",
                 fontsize=11)
    fig.tight_layout()
    path = os.path.join(FIGS, "fig_location_panel.png")
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
def git_sha():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ERCOT, text=True).strip()
    except Exception:
        return "n/a"


def versions():
    import torch, gpytorch, scipy, matplotlib, seaborn
    return {"python": sys.version.split()[0], "torch": torch.__version__, "gpytorch": gpytorch.__version__,
            "botorch": "not installed (not needed)", "numpy": np.__version__, "pandas": pd.__version__,
            "scipy": scipy.__version__, "matplotlib": matplotlib.__version__, "seaborn": seaborn.__version__}


def run_all():
    os.makedirs(FIGS, exist_ok=True)
    wide, X, Y = load_n0E()
    YD, metaD = load_waveD()
    standings = pd.read_csv(os.path.join(POOL, "pool_standings.csv")).set_index("id")
    sv3 = pd.read_csv(os.path.join(POOL, "screening_v3_locational.csv")).set_index("id")
    alive = [c for c in CANDIDATES if c != "R1"]
    cols_all = CANDIDATES + DIAGNOSTICS

    # ---- R2: LOOCV per candidate and diagnostic -------------------------------
    U = X[U_COLS].to_numpy(float)
    T = X[["T"]].to_numpy(float)
    loo_res, rows = {}, []
    for c in cols_all:
        y = Y[c].to_numpy(float)
        dead = bool(np.ptp(y) == 0)
        rec = {"id": c, "role": "candidate" if c in CANDIDATES else "diagnostic", "direction": DIRECTION[c],
               "meaning": MEANING[c], "dead": dead, "n": N_ROWS,
               "y_min": float(y.min()), "y_max": float(y.max()), "y_range": float(np.ptp(y)),
               "y_mean": float(y.mean()), "y_sd": float(y.std(ddof=1))}
        if dead:
            loo_res[c] = None
            rec.update({"q2": np.nan, "rmse": np.nan, "cov95": np.nan, "rmse_pct_range": np.nan,
                        "range_over_rmse": np.nan, "noise_sd_raw": np.nan, "lengthscales_std": "",
                        "q2_T": np.nan, "delta_loc": np.nan})
        else:
            gp, r, m = house_gp(U, y)
            loo_res[c] = (r, m)
            rec.update(m)
            _, rT, mT = house_gp(T, y)
            rec["q2_T"] = mT["q2"]
            rec["rmse_T"] = mT["rmse"]
            rec["delta_loc"] = m["q2"] - mT["q2"]
            # acceptance fix (power-systems vote): Delta_loc is bounded by the headroom 1 - Q2_T
            rec["dloc_headroom"] = 1.0 - mT["q2"]
            rec["dloc_over_headroom"] = rec["delta_loc"] / rec["dloc_headroom"] if rec["dloc_headroom"] > 0 else np.nan
            resid_T = y - rT["mu_t"]                     # LOO residual after T alone
            rec["resid_after_T_range"] = float(np.ptp(resid_T))
            rec["resid_after_T_sd"] = float(resid_T.std(ddof=1))
            for src, B in (("B_v2", RULE_V2_B.get(c)), ("B_pert", NOISE_B.get(c))):
                rec[f"resid_after_T_range_over_{src}"] = rec["resid_after_T_range"] / B if B else np.nan
            rec["B_v2_not_used"] = RULE_V2_B.get(c, np.nan)
            rec["B_pert_not_used"] = NOISE_B.get(c, np.nan)
            rec["sigma_hat_pert_not_used"] = NOISE_SIGMA.get(c, np.nan)
            _, _, m0 = house_gp(U, y, seed=0)          # house default seed, sensitivity only
            rec["q2_seed0"] = m0["q2"]
        rec["readable"] = readable_grade(rec["q2"], dead)
        # wave-D S' (ruler-free column of ERCOT_POOL_STANDINGS / pool_standings.csv)
        if c in standings.index:
            sp = [float(standings.loc[c, f"S_prime_L{L}"]) for L in (60, 120, 180)]
        else:
            sp = [np.nan] * 3
        rec.update({"s_prime_L60": sp[0], "s_prime_L120": sp[1], "s_prime_L180": sp[2]})
        n_sp = int(np.sum(np.array(sp) >= SPRIME_BAR)) if np.isfinite(sp).all() else 0
        rec["s_prime_levels_ge_0.5"] = n_sp
        dloc_ok = bool(np.isfinite(rec["delta_loc"]) and rec["delta_loc"] >= DLOC_BAR)
        sp_ok = n_sp >= SPRIME_LEVELS_NEEDED
        rec["location"] = ("DEAD" if dead else "SENSITIVE" if (dloc_ok and sp_ok)
                           else "TILT-ONLY" if (dloc_ok or sp_ok) else "INSENSITIVE")
        rec["location_delta_ok"] = dloc_ok
        rec["location_sprime_ok"] = sp_ok
        rec["screening_v3_read"] = str(sv3.loc[c, "verdict"]) if c in sv3.index else ""
        rows.append(rec)
    cand = pd.DataFrame(rows).set_index("id")
    readable = [c for c in alive if cand.loc[c, "readable"] in ("READABLE", "WELL-MODELLED")]
    print("R2 readable:", readable, "unreadable:", [c for c in alive if c not in readable])

    # ---- R3 / R4: matrices on n0_E (7 x 7 with R1 DEAD) and wave D (6 x 6) ----
    O = oriented(Y, cols_all)
    OD = oriented(YD, [c for c in cols_all if c != "R1"])
    rp, rs, rk = corr_matrices(O[alive + DIAGNOSTICS])
    rpD, rsD, rkD = corr_matrices(OD[alive + DIAGNOSTICS])
    for mat, name in ((rp, "n0E_pearson"), (rs, "n0E_spearman"), (rk, "n0E_kendall"),
                      (rpD, "waveD_pearson"), (rsD, "waveD_spearman"), (rkD, "waveD_kendall")):
        full = mat.reindex(index=cols_all, columns=cols_all) if name.startswith("n0E") else mat
        full.to_csv(os.path.join(OUT, f"rts_criteria_E_matrix_{name}.csv"), float_format="%.4f")
    # sanity values the executor must reproduce (prompt 69 §6 item 4)
    for a, b, v in (("V1", "N4", 0.966), ("E1", "X1", 0.982), ("N1", "V1", 0.950)):
        assert abs(rs.loc[a, b] - v) < 5e-4, (a, b, rs.loc[a, b])

    pairs = []
    for a, b in itertools.combinations(alive + DIAGNOSTICS, 2):
        r_p, r_s, tau = float(rp.loc[a, b]), float(rs.loc[a, b]), float(rk.loc[a, b])
        rmin = min(r_p, r_s)
        lo, hi = fisher_interval(rmin, N_ROWS)
        rpd, rsd = float(rpD.loc[a, b]), float(rsD.loc[a, b])
        sign_agree = bool(np.sign(rpd) == np.sign(rmin) and np.sign(rsd) == np.sign(rmin))
        both_readable = a in readable and b in readable
        redundant = bool(both_readable and rmin >= R_CLUSTER and sign_agree)
        borderline = bool(both_readable and not redundant and lo <= R_CLUSTER <= hi)
        pairs.append({"a": a, "b": b, "both_readable_candidates": both_readable,
                      "r_pearson": r_p, "r_spearman": r_s, "r_min": rmin,
                      "fisher90_lo": lo, "fisher90_hi": hi, "kendall_tau_b": tau,
                      "tau_supports_drop": bool(tau >= TAU_DROP),
                      "waveD_r_pearson": rpd, "waveD_r_spearman": rsd,
                      "waveD_sign_agrees": sign_agree,
                      "waveD_outside_null_band": bool(abs(rpd) > WAVED_NULL_BAND and abs(rsd) > WAVED_NULL_BAND),
                      "status": ("REDUNDANT" if redundant else "BORDERLINE" if borderline
                                 else "DISTINCT" if both_readable else "n/a (diagnostic or unreadable)")})
    pairs = pd.DataFrame(pairs)
    red_map = {(r.a, r.b): bool(r.status == "REDUNDANT") for r in pairs.itertuples()}
    clusters = complete_linkage_clusters(readable, red_map)
    surv = {}
    for cl in clusters:
        s = survivor(cl)
        for c in cl:
            surv[c] = s
    pairs["cluster_a"] = [next(i for i, cl in enumerate(clusters) if r.a in cl) if r.a in readable else -1
                          for r in pairs.itertuples()]
    pairs["cluster_b"] = [next(i for i, cl in enumerate(clusters) if r.b in cl) if r.b in readable else -1
                          for r in pairs.itertuples()]
    pairs["survivor"] = [surv[r.a] if (r.status == "REDUNDANT" and pairs.loc[k, "cluster_a"] == pairs.loc[k, "cluster_b"])
                         else "" for k, r in enumerate(pairs.itertuples())]
    pairs["survivor_reason"] = [MEANING_REASON[s] if s else "" for s in pairs["survivor"]]
    pairs.to_csv(os.path.join(OUT, "rts_criteria_E_pairs.csv"), index=False, float_format="%.4f")
    survivors = [c for c in readable if surv[c] == c]
    # middle metric: readable candidate with |r| >= 0.79 to every other readable candidate (Pearson AND Spearman)
    middle = []
    for c in readable:
        others = [o for o in readable if o != c]
        if others and all(min(abs(rp.loc[c, o]), abs(rs.loc[c, o])) >= R_MIDDLE for o in others):
            middle.append(c)
    cand["cluster"] = [";".join(next((cl for cl in clusters if c in cl), [])) if c in readable else "" for c in cand.index]
    cand["survivor"] = [surv.get(c, "") for c in cand.index]
    cand["is_survivor"] = [c in survivors for c in cand.index]
    cand["middle_metric"] = [c in middle for c in cand.index]
    cand["max_min_r_to_other_readable"] = [
        max((min(abs(rp.loc[c, o]), abs(rs.loc[c, o])) for o in readable if o != c), default=np.nan)
        if c in readable else np.nan for c in cand.index]
    cand["min_min_r_to_other_readable"] = [
        min((min(abs(rp.loc[c, o]), abs(rs.loc[c, o])) for o in readable if o != c), default=np.nan)
        if c in readable else np.nan for c in cand.index]
    print("R3 clusters:", clusters, "survivors:", survivors, "middle:", middle)

    # ---- R5 / R8: vectors of size 2-5 among survivors; drop-one; Pareto fraction ----
    vectors = []
    for M in range(M_RANGE[0], min(M_RANGE[1], len(survivors)) + 1):
        for combo in itertools.combinations(survivors, M):
            vectors.append(list(combo))
    post_r3 = list(survivors)
    if post_r3 not in vectors:
        vectors.append(post_r3)
    rmse = {c: float(cand.loc[c, "rmse"]) for c in readable}
    dro, vrows = [], []
    for vec in vectors:
        F = O[vec].to_numpy()
        FD = OD[vec].to_numpy()
        pf = pareto_fraction(F)
        pfD = pareto_fraction(FD)
        rows_v = drop_one(O, vec, rmse)
        for r in rows_v:
            r["dataset"] = "n0_E"
        dro.extend(rows_v)
        rows_d = drop_one(OD, vec)
        for r in rows_d:
            r["dataset"] = "waveD_18_report_only"
        dro.extend(rows_d)
        vrows.append({"vector": vkey(vec), "M": len(vec), "is_post_R3_survivor_set": vec == post_r3,
                      "pareto_count_n0E": int(round(pf * N_ROWS)), "pareto_fraction_n0E": pf,
                      "pareto_count_waveD": int(round(pfD * 18)), "pareto_fraction_waveD": pfD,
                      "max_flipped_dropone": max(r["flipped"] for r in rows_v),
                      "min_flipped_dropone": min(r["flipped"] for r in rows_v),
                      "members_adding_nothing": ";".join(r["dropped"] for r in rows_v if r["adds_nothing"])})
    # 2-D front sizes cost x each (R5 "front cardinalities")
    for c in readable:
        if c != "E1":
            F2 = O[["E1", c]].to_numpy()
            vrows.append({"vector": vkey(["E1", c]), "M": 2, "is_post_R3_survivor_set": False,
                          "pareto_count_n0E": int(nondominated_mask(F2).sum()),
                          "pareto_fraction_n0E": pareto_fraction(F2),
                          "pareto_count_waveD": int(nondominated_mask(OD[["E1", c]].to_numpy()).sum()),
                          "pareto_fraction_waveD": pareto_fraction(OD[["E1", c]].to_numpy()),
                          "max_flipped_dropone": np.nan, "min_flipped_dropone": np.nan, "members_adding_nothing": ""})
    dro = pd.DataFrame(dro)
    dro.to_csv(os.path.join(OUT, "rts_criteria_E_dropone.csv"), index=False, float_format="%.4f")
    vec_tab = pd.DataFrame(vrows).drop_duplicates(subset=["vector"]).reset_index(drop=True)
    vec_tab.to_csv(os.path.join(OUT, "rts_criteria_E_vectors.csv"), index=False, float_format="%.4f")

    # per-candidate "Pareto fraction effect": flips when dropped from the full survivor set
    full_rows = {r["dropped"]: r for r in drop_one(O, post_r3, rmse)}
    cand["dropone_from_survivors_flipped"] = [full_rows[c]["flipped"] if c in full_rows else np.nan for c in cand.index]
    cand["dropone_from_survivors_overlap"] = [full_rows[c]["overlap"] if c in full_rows else np.nan for c in cand.index]
    cand["dropone_front_full"] = [full_rows[c]["front_full"] if c in full_rows else np.nan for c in cand.index]
    cand["dropone_front_drop"] = [full_rows[c]["front_drop"] if c in full_rows else np.nan for c in cand.index]
    cand["dropone_adds_nothing"] = [full_rows[c]["adds_nothing"] if c in full_rows else "" for c in cand.index]
    cand.to_csv(os.path.join(OUT, "rts_criteria_E_candidates.csv"), float_format="%.6g")

    # ---- figures ----------------------------------------------------------------
    figs = {}
    figs["clustermap_n0E"] = fig_clustermap(rp.loc[alive, alive], rs.loc[alive, alive], "n0E", N_ROWS,
                                            "n0_E (48 rows, the box): 6 alive candidates (R1 DEAD)")
    figs["clustermap_waveD"] = fig_clustermap(rpD.loc[alive, alive], rsD.loc[alive, alive], "waveD", 18,
                                              f"wave D (18 WIND rows, 6 sites x 3 levels); null band +/-{WAVED_NULL_BAND}")
    figs["parity"] = fig_parity(loo_res, Y, CANDIDATES + ["D1", "X1", "LENS"])
    figs["dropone"] = fig_dropone([r for r in dro.to_dict("records")
                                   if r["dataset"] == "n0_E" and r["vector"] == vkey(post_r3)], vkey(post_r3))
    figs["location"] = fig_location(X, Y, cand, CANDIDATES)

    # ---- evidence table (prompt 22 Step 4 format) ------------------------------
    lines = ["| candidate | stakeholder meaning | direction | readable (Q2, RMSE, range/RMSE) | "
             "cluster (r_P, r_S, tau vs closest readable) | drop-one overlap (from survivor set) | "
             "location verdict (Delta_loc = share of headroom 1 - Q2_T; residual-after-T range in B units; "
             "S' L60/L120/L180) | Pareto fraction effect | recommendation |",
             "|---|---|---|---|---|---|---|---|---|"]
    for c in CANDIDATES:
        r = cand.loc[c]
        if r["readable"] == "DEAD":
            lines.append(f"| {c} | {MEANING[c]} | min | DEAD (0 on 48/48 rows; no fit) | - | - | DEAD | - | DROP (dead) |")
            continue
        # closest readable partner by min(r_P, r_S)
        partner, best = "", -2
        for o in readable:
            if o != c:
                v = min(rp.loc[c, o], rs.loc[c, o])
                if v > best:
                    partner, best = o, v
        cl = (f"{partner}: {rp.loc[c, partner]:.3f}, {rs.loc[c, partner]:.3f}, tau {rk.loc[c, partner]:.3f}"
              if partner else "n/a")
        st = pairs[(pairs.a.isin([c, partner])) & (pairs.b.isin([c, partner]))]["status"].iloc[0] if partner else ""
        d1 = (f"{r['dropone_from_survivors_overlap']:.3f} ({int(r['dropone_from_survivors_flipped'])} flip; "
              f"front {int(r['dropone_front_full'])}->{int(r['dropone_front_drop'])})"
              if np.isfinite(r["dropone_from_survivors_overlap"]) else "not in survivor set")
        lines.append(
            f"| {c} | {MEANING[c]} | min | {r['readable']} ({r['q2']:.3f}, {r['rmse']:.3g}, {r['range_over_rmse']:.1f}) | "
            f"{cl} -> {st} | {d1} | {r['location']} ({r['delta_loc']:+.3f} = {100 * r['dloc_over_headroom']:.0f} % of "
            f"headroom {r['dloc_headroom']:.3f}; resid-after-T range {r['resid_after_T_range']:.3g} = "
            f"{r['resid_after_T_range_over_B_v2']:.1f} B_v2 / {r['resid_after_T_range_over_B_pert']:.1f} B_pert; "
            f"S' {r['s_prime_L60']:.2f}/{r['s_prime_L120']:.2f}/{r['s_prime_L180']:.2f}) | see vectors csv | __REC_{c}__ |")
    with open(os.path.join(OUT, "rts_criteria_E_evidence_table.md"), "w") as f:
        f.write("\n".join(lines) + "\n")

    # matrices as markdown
    def md_mat(mat, ids, title):
        out = [f"**{title}**", "", "| | " + " | ".join(ids) + " |", "|---|" + "---|" * len(ids)]
        for a in ids:
            out.append(f"| {a} | " + " | ".join("DEAD" if (a == "R1" or b == "R1") else f"{mat.loc[a, b]:.3f}"
                                                for b in ids) + " |")
        return "\n".join(out) + "\n"
    ids7 = CANDIDATES + DIAGNOSTICS
    mats = [md_mat(rp.reindex(index=ids7, columns=ids7), ids7, "n0_E Pearson (oriented; R1 DEAD)"),
            md_mat(rs.reindex(index=ids7, columns=ids7), ids7, "n0_E Spearman"),
            md_mat(rk.reindex(index=ids7, columns=ids7), ids7, "n0_E Kendall tau_b"),
            md_mat(rpD, alive + DIAGNOSTICS, "wave D Pearson (18 rows; R1 absent)"),
            md_mat(rsD, alive + DIAGNOSTICS, "wave D Spearman (18 rows)")]
    with open(os.path.join(OUT, "rts_criteria_E_matrices.md"), "w") as f:
        f.write("\n".join(mats))

    summary = {
        "prompt": "69 v1.1 (track B, RTS-GMLC criteria)", "sha": git_sha(), "utc": dt.datetime.utcnow().isoformat(),
        "versions": versions(), "seed": SEED, "n_rows": N_ROWS, "wave": WAVE,
        "candidates": CANDIDATES, "diagnostics": DIAGNOSTICS, "readable": readable,
        "clusters": clusters, "survivors": survivors, "middle_metric": middle,
        "bars": {"q2_readable": Q2_READABLE, "q2_well": Q2_WELL, "r_cluster": R_CLUSTER, "r_middle": R_MIDDLE,
                 "tau_drop": TAU_DROP, "fisher_level": FISHER_LEVEL, "delta_loc": DLOC_BAR, "s_prime": SPRIME_BAR,
                 "flip_adds_nothing": FLIP_ADDS_NOTHING, "waveD_null_band": WAVED_NULL_BAND,
                 "kendall_null_se_n48": kendall_null_se(N_ROWS),
                 "tau_0.86_as_rho_bivariate_normal": float(np.sin(np.pi / 2 * TAU_DROP))},
        "lens_disclosure": {"abs_40D1_range": float(np.ptp(LENS_PRICE * Y["D1"])), "E1_range": float(np.ptp(Y["E1"])),
                            "r_pearson_LENS_D1": float(rp.loc["LENS", "D1"]),
                            "r_pearson_LENS_V1": float(rp.loc["LENS", "V1"]), "r_pearson_LENS_N4": float(rp.loc["LENS", "N4"]),
                            "r_spearman_LENS_V1": float(rs.loc["LENS", "V1"]), "r_spearman_LENS_N4": float(rs.loc["LENS", "N4"])},
        "figs": figs, "random_E_grep": "see PASS block printed by --all",
        "stage_shas": dict(STAGE_SHAS),
        "slate_note": "all 48 n0_E rows have all six sites nonzero (min mw per site 0.19-6.69 MW); the six sites are "
                      "the E-D3 slate (wave-D top-6 by relief/MW); location reads are within-slate",
    }
    with open(os.path.join(OUT, "rts_criteria_E_summary.json"), "w") as f:
        json.dump(summary, f, indent=1, default=float)
    print(json.dumps({k: summary[k] for k in ("readable", "clusters", "survivors", "middle_metric", "lens_disclosure")},
                     indent=1, default=float))
    print(cand[["readable", "q2", "rmse", "range_over_rmse", "cov95", "q2_T", "delta_loc", "location",
                "s_prime_L60", "s_prime_L120", "s_prime_L180"]].to_string())
    print(vec_tab.to_string())
    return cand, pairs, vec_tab, dro, summary


def write_decision(summary_path=os.path.join(OUT, "rts_criteria_E_summary.json")):
    """Decision json: the recommendation is the executor's written judgment (R9),
    entered here as DECISION; the numbers it rests on are in the csvs."""
    with open(summary_path) as f:
        s = json.load(f)
    vec = pd.read_csv(os.path.join(OUT, "rts_criteria_E_vectors.csv")).set_index("vector")
    dec = json.loads(json.dumps(DECISION))
    key = vkey(dec["objectives"])
    assert key in vec.index, key
    dec["pareto_fraction_n0E"] = float(vec.loc[key, "pareto_fraction_n0E"])
    dec["pareto_count_n0E"] = int(vec.loc[key, "pareto_count_n0E"])
    for alt in dec["alternatives"]:
        k = vkey(alt["objectives"])
        assert k in vec.index, k
        alt["pareto_fraction_n0E"] = float(vec.loc[k, "pareto_fraction_n0E"])
        alt["pareto_count_n0E"] = int(vec.loc[k, "pareto_count_n0E"])
    dec.update({"M": len(dec["objectives"]), "status": "PROVISIONAL (prompt 69, RTS criteria)",
                "directions": {c: DIRECTION[c] for c in dec["objectives"]},
                "readable": s["readable"], "clusters": s["clusters"], "survivors": s["survivors"],
                "sha_stage1_inputs": s["sha"], "seed": SEED})
    with open(os.path.join(OUT, "rts_criteria_E_decision.json"), "w") as f:
        json.dump(dec, f, indent=1)
    print(json.dumps(dec, indent=1))
    return dec


# Executor judgment (R9). Filled after reading the Stage-1 numbers; see RTS_RULE_SELECTION.md §3.
DECISION = {
    "track": "B (RTS-GMLC criteria, prompt 69)",
    "objectives": ["E1", "R4", "N4"],
    "co_reported": ["V1", "N1"],
    "guardrails": ["R1", "R2"],
    "diagnostics": ["D1", "X1", "LENS", "N1_off"],
    "reasons": [
        "R2: R1 DEAD (0 on 48/48); R2 UNREADABLE (Q2 0.06); E1, V1, N1, N4 WELL-MODELLED (Q2 0.94 / 0.99 / 0.91 / 0.95); "
        "R4 READABLE (Q2 0.53, above the 0.5 bar; range/RMSE 6.7).",
        "R3: no pair reaches min(r_P, r_S) >= 0.96, so no cluster forms. V1-N4 (0.957 / 0.966), V1-N1 (0.949 / 0.951) and "
        "N1-N4 (0.957 / 0.950) are BORDERLINE (Fisher 90 % intervals contain 0.96) and are disclosed, not clustered. "
        "No middle metric (R4 correlates 0.72-0.76 with the rest).",
        "R4: tau_b V1-N4 0.858, just under the 0.86 drop-support bar; V1-N1 0.817; N1-N4 0.821.",
        "R5: drop-one from the five survivors (front 22 of 48): V1 flips 0 points, N1 flips 1 -> both ADD NOTHING "
        "(<= 1 flip); N4 flips 5, R4 flips 6, E1 flips 20. Removing V1 then N1 leaves E1+R4+N4 (front 21), where every "
        "member flips >= 8 points.",
        "R6: E1 SENSITIVE (Delta_loc +0.25; S' 0.39 / 0.97 / 1.62). V1 INSENSITIVE: T alone gives Q2 0.991 "
        "(Delta_loc +0.002; S' 0.06 / 0.14 / 0.29). N4 TILT-ONLY (Delta_loc +0.05 < 0.10; S' 0.40 / 0.53 / 1.69; "
        "screening_v3 LOCATIONAL). N1 TILT-ONLY (Delta_loc -0.01; screening_v3 NOT LOCATIONAL). R4 TILT-ONLY (+0.06).",
        "R7: N4 (L252 flowgate hours) is the planner's question; V1 is the wind owner's. Both are clear; V1 is clearer, "
        "but with no cluster formed the survivor rule does not apply and R5/R6 decide between the near-copies.",
        "R8: M = 3 at Pareto fraction 0.44 (21 of 48). M = 4 (E1+R4+N1+N4) 0.46 with N1 adding 1 flip; M = 2 (E1+N4) 0.27.",
        "Resolution caveat (R2's working-resolution idea, applied to R5): N4's 5 extra front points over E1+V1+R4 have "
        "margins 2-41 line-h, 4 of 5 within N4's LOO RMSE 54 line-h; V1's 7 front points in E1+V1+R4 are all resolved "
        "(margins >= 125,009 MWh vs RMSE 49,843). The V1/N4 choice therefore rests on R5 and R6, not on front size.",
    ],
    "vector_if_borderline_clustered": {
        "objectives": ["V1", "E1", "R4"],
        "note": "If V1-N4 (and by complete linkage V1-N1, N1-N4) were clustered, V1 survives by stakeholder meaning and "
                "the vector becomes V1+E1+R4 (front 16 of 48, 0.33). The vector CHANGES."},
    "alternatives": [
        {"objectives": ["V1", "E1", "R4"], "M": 3,
         "why": "read the BORDERLINE V1-N4 pair as a cluster with V1 as survivor (clearest stakeholder meaning), or weigh "
                "the resolution caveat (N4's extra front points within one LOO RMSE); Pareto fraction 0.33 (16 of 48)"},
        {"objectives": ["E1", "N4"], "M": 2,
         "why": "if R4 at Q2 0.53 (cov95 44/48, range/RMSE 6.7) is judged too thin a surface to seat; "
                "Pareto fraction 0.27 (13 of 48)"},
    ],
    # acceptance round (three votes: statistics ACCEPT WITH NOTES, audience ACCEPT WITH NOTES, power systems REJECT
    # -> (V1, E1, R4)); majority keeps B; the two readings are co-equal and Kay adjudicates one number.
    "alternative_coequal": ["V1", "E1", "R4"],
    "adjudication_number": "V1–N4 min(r_P,r_S) 0.957 vs bar 0.96 (Fisher-z 90 % [0.931, 0.974])",
    "rts_1006_pattern_vector": ["V1", "E1", "R4"],
    "preregistered_collapse": "M collapses to 2 (E1, N4) if R4's LOOCV Q2 falls below 0.5 on the next wave",
}


# --------------------------------------------------------------------------
# Stage 2 (second commit): hypervolume, track-A comparison, design_space_E_trackB.json
# --------------------------------------------------------------------------
TRACK_A_JSON = os.path.join(WAVES, "design_space_E_2026-11-24.json")
HV_REF_FRACTION = 0.10          # reference = worst observed + 10 % of the observed range, per objective


def hypervolume(F, ref):
    """Exact hypervolume of the non-dominated set of F (minimize) against `ref`
    (every point must be <= ref). Recursive slicing on the last objective:
    HV_d = integral over the last coordinate of HV_{d-1} of the points at or
    beyond it. Points are first mapped to gains g = ref - f >= 0 (maximize)."""
    F = np.asarray(F, float)
    ref = np.asarray(ref, float)
    assert F.ndim == 2 and (F <= ref + 1e-12).all(), "a point lies beyond the reference"
    G = ref - F
    G = G[nondominated_mask(-G)]

    def hv(P):
        if len(P) == 0:
            return 0.0
        if P.shape[1] == 1:
            return float(P[:, 0].max())
        order = np.argsort(-P[:, -1])
        P = P[order]
        total, prev_z = 0.0, None
        for i in range(len(P)):
            z = P[i, -1]
            if i == 0:
                prev_z = z
            if i > 0 and z < prev_z:
                sub = P[:i, :-1]
                sub = sub[nondominated_mask(-sub)]
                total += (prev_z - z) * hv(sub)
                prev_z = z
        sub = P[:, :-1]
        sub = sub[nondominated_mask(-sub)]
        total += prev_z * hv(sub)
        return float(total)

    return hv(G)


def hv_table(O, vectors, labels):
    import time
    rows = []
    for vec, lab in zip(vectors, labels):
        vec = sorted(vec, key=CANDIDATES.index)
        F = O[vec].to_numpy(float)
        lo, hi = F.min(axis=0), F.max(axis=0)
        ref = hi + HV_REF_FRACTION * (hi - lo)
        t0 = time.perf_counter()
        hv_raw = hypervolume(F, ref)
        dt_ms = 1e3 * (time.perf_counter() - t0)
        Fn = (F - lo) / (hi - lo)                       # unit box, ref = 1.1 per axis
        hv_norm = hypervolume(Fn, np.full(len(vec), 1.0 + HV_REF_FRACTION))
        box = float(np.prod(np.full(len(vec), 1.0 + HV_REF_FRACTION)))
        nd = nondominated_mask(F)
        rows.append({"label": lab, "vector": vkey(vec), "M": len(vec), "pareto_count": int(nd.sum()),
                     "pareto_fraction": float(nd.mean()), "hv_raw": hv_raw,
                     "hv_normalized": hv_norm, "hv_fraction_of_box": hv_norm / box,
                     "ref_point": ";".join(f"{v:.6g}" for v in ref), "exact_hv_ms": dt_ms})
    return pd.DataFrame(rows)


def write_trackB_json(dec):
    from analysis.ercot_gp import ercot_gp_loader as loader
    import pool_objectives as po
    with open(TRACK_A_JSON) as f:
        ds = json.load(f)
    keys_before = list(ds.keys())
    status = "PROVISIONAL (prompt 69, RTS criteria)"
    seat = {"V": "V", "E": "E", "X": "X", "R": "R", "N": "N"}
    new_obj = {o: {"seat": seat[o[0]], "status": status} for o in dec["objectives"]}
    co = {}
    for o in ds["objectives"]:                  # displaced seats -> co_reported
        if o not in new_obj:
            co[o] = {"status": f"track-A seat (rule v2) displaced; co-reported under track B ({status})"}
    for o, v in ds["co_reported"].items():
        if o not in new_obj:
            co[o] = dict(v)
            co[o]["status"] = f"co-reported under track B ({status}); track A: " + str(v.get("status", ""))
    for o in dec["co_reported"]:
        if o not in new_obj and o not in co:
            co[o] = {"status": f"co-reported under track B ({status})"}
    ds["objectives"] = new_obj
    ds["M"] = len(new_obj)
    ds["co_reported"] = co
    ds["objective_rule"] = "prompt 69 track B (RTS-GMLC criteria); PROVISIONAL; track A = AMENDMENT 2026-11-24"
    # stale track-A text with N4 seated: keep the originals for diff, state the track-B reading beside them
    rep = ds["reporting"]
    rep["beside_N4_co_reported__trackA_text_kept_for_diff"] = rep.pop("beside_N4_co_reported")
    rep["beside_N4_seated"] = ("N4 is a SEATED objective under track B: report -N5 and L252 mean flow beside it; "
                               "assert every round N4 == N4_L252, else report the pocket sum with the split; V1 "
                               "(displaced) and N1 are co-reported at every station")
    rep["vectors"] = ("track B (PROVISIONAL): every station reports B = E1 · R4 · N4, the co-equal reading "
                      "V1 · E1 · R4 as a secondary lane, and track A V1 · E1; prompt 71 consumes this file only "
                      "after ratification. [track A text kept for diff: " + rep["vectors"] + "]")
    ds["disclosure"] = ("Track B (prompt 69, RTS-GMLC criteria) is PROVISIONAL and post hoc to the same data as "
                        "track A: it was selected on the 48 n0_E rows after the track-A walk was known. Three "
                        "acceptance votes: statistics ACCEPT WITH NOTES, audience ACCEPT WITH NOTES, power systems "
                        "REJECT (would seat V1 · E1 · R4). The majority keeps E1 · R4 · N4; (V1, E1, R4) is a "
                        "co-equal reading; the one number Kay adjudicates is V1–N4 min(r_P, r_S) 0.957 vs the 0.96 "
                        "bar. [track A text kept for diff: " + ds["disclosure"] + "]")
    assert list(ds.keys()) == keys_before, "top-level keys changed"
    assert not (set(new_obj) & set(ds["guardrails"])), "an id is both objective and guardrail"
    assert not (set(new_obj) & set(co)), "an id is both objective and co_reported"
    defs = po.load_defs()["candidates"]
    for o in new_obj:
        assert o in defs and defs[o]["dir"] == "min", o
    path = os.path.join(OUT, "design_space_E_trackB.json")
    with open(path, "w") as f:
        json.dump(ds, f, indent=2)
    chk = loader.read_design_space(path)
    assert list(chk["objectives"]) == dec["objectives"] and chk["M"] == len(dec["objectives"])
    try:
        from analysis.methods_E import common_E
        dsp = common_E.DesignSpace(path)
        assert dsp.objectives_json == dec["objectives"], dsp.objectives_json
        methods_ok = "common_E.DesignSpace loads; objectives_json == " + "+".join(dsp.objectives_json)
    except Exception as e:                     # noqa: BLE001  (report, do not hide)
        methods_ok = f"common_E check not run: {type(e).__name__}: {e}"
    print("trackB json:", path, "|", methods_ok)
    return path, methods_ok


def stage2():
    wide, X, Y = load_n0E()
    with open(os.path.join(OUT, "rts_criteria_E_decision.json")) as f:
        dec = json.load(f)
    O = oriented(Y, CANDIDATES + DIAGNOSTICS)
    vectors = [["V1", "E1"], dec["objectives"], dec["alternatives"][0]["objectives"],
               dec["alternatives"][1]["objectives"], ["V1", "E1", "N1"], ["V1", "E1", "N4"],
               ["E1", "V1", "R4", "N1", "N4"]]
    labels = ["track A (rule v2, AMENDMENT 2026-11-24)", "track B (RTS criteria, PROVISIONAL)",
              "track B alternative 1", "track B alternative 2", "v1 pre-registered (co-reported)",
              "v2 pre-read prediction", "all five RTS survivors"]
    tab = hv_table(O, vectors, labels)
    # every track-B seat is a Y column of the pool table (methods_E/common_E reads pool_row ids)
    for o in dec["objectives"]:
        assert o in wide.columns and np.isfinite(wide[o].astype(float)).all(), o
    tab.to_csv(os.path.join(OUT, "rts_criteria_E_trackAB.csv"), index=False, float_format="%.6g")
    path, methods_ok = write_trackB_json(dec)
    with open(os.path.join(OUT, "rts_criteria_E_summary.json")) as f:
        s = json.load(f)
    s["stage2"] = {"trackB_json": path, "methods_E_check": methods_ok, "hv_ref": f"worst + {HV_REF_FRACTION:.0%} of range",
                   "trackA_source": TRACK_A_JSON, "sha": STAGE_SHAS["stage2"], "head_at_run": git_sha()}
    with open(os.path.join(OUT, "rts_criteria_E_summary.json"), "w") as f:
        json.dump(s, f, indent=1, default=float)
    print(tab.to_string())
    return tab


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--all", action="store_true", help="Stage 1: run every item R2-R8 and write csvs + figures")
    ap.add_argument("--decision", action="store_true", help="write rts_criteria_E_decision.json from DECISION")
    ap.add_argument("--stage2", action="store_true",
                    help="Stage 2 (after the Stage-1 commit): HV + track-A comparison + design_space_E_trackB.json")
    a = ap.parse_args(argv)
    if a.all:
        run_all()
        write_decision()
        grep = subprocess.run(["grep", "-n", "random_E", os.path.join(OUT, "rts_criteria_E.py")],
                              capture_output=True, text=True).stdout
        print("PASS block: grep random_E in rts_criteria_E.py ->\n" + grep)
    elif a.decision:
        write_decision()
    elif a.stage2:
        stage2()
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
