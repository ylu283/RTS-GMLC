#!/usr/bin/env python3
"""Prompt 71 §3 (v1.1, §9.4 / §9.5) — track A vs track B vs B′ on the EMULATOR: cross-evaluation, knees, proposals,
GP quality, Pareto fractions, timing. EMULATOR; PROVISIONAL (B and B′ are prompt 69's provisional vectors).

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python
    $PY analysis/rts_rule_E/compare_AB.py            # compare_AB*.csv, compare_AB_tables.md, figs/fig_AB_panels.png

Tracks: A = (V1, E1) (prompt 66 committed block: analysis/emulator_E/, truth = posterior means of committed_configs.json);
B = (E1, R4, N4) and B′ = (V1, E1, R4) (prompt 71 emulator_B.py, truths = posterior means of committed_configs_trackB{alt}.json).

Cross-evaluation (prompt 71 §9.4, exact definition): D_X^k = the 48 starts ∪ s0 lane k's 32 designs (r1–r4, all), X in
{A, B, B′}, k = 0..4; f_Y = posterior means of track Y's committed GPs (its emulator truth); Ref_Y = Y's best-known HV,
frozen (A from EMU_extras_committed.json; B / B′ from runs_compact_B/<track>/EMU_extras.json; fractions > 1 are reported
as such). Cell(X, Y) = mean [min, max] over k of HV_Y(f_Y(D_X^k)) / Ref_Y. Rows "starts only" (r0) and "plug-in spread"
per column; the diagonal must reproduce §2 and 66. Headline per column: share = (Cell(X≠Y) − r0_Y) / (Cell(Y,Y) − r0_Y).
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ERCOT = os.path.abspath(os.path.join(HERE, "..", ".."))
EMU_DIR = os.path.join(ERCOT, "analysis", "emulator_E")
GP_DIR = os.path.join(ERCOT, "analysis", "ercot_gp")
for p in (HERE, os.path.join(ERCOT, "analysis", "methods_E"), EMU_DIR, GP_DIR, ERCOT):
    if p not in sys.path:
        sys.path.insert(0, p)

import emulator_B as eb  # noqa: E402  (imports emulator_E as em; run_multi / fit_emulator guarded)
import emulator_E as em  # noqa: E402

LABEL = "EMULATOR"
TRACKS = ["A", "B", "Balt"]
NAMES = {"A": "A = (V1, E1)", "B": "B = (E1, R4, N4)", "Balt": "B′ = (V1, E1, R4)"}
OBJS = {"A": ["V1", "E1"], "B": ["E1", "R4", "N4"], "Balt": ["V1", "E1", "R4"]}
LANES = (0, 1, 2, 3, 4)
SITES = eb.SITES
UCOLS = eb.UCOLS
EXTRAS_A = os.path.join(EMU_DIR, "runs_compact", "EMU_extras_committed.json")
MULTI_A = os.path.join(EMU_DIR, "emulator_E_multi_committed.csv")
KNEES_A = os.path.join(EMU_DIR, "knee_E_committed.csv")
FIGS = os.path.join(HERE, "figs")
UNITS = {"V1": ("TWh", 1e-6), "E1": ("$M", 1e-6), "R4": ("on/offs", 1.0), "N4": ("line-h", 1.0)}
FRONT_PAIR = {"A": ("V1", "E1"), "B": ("E1", "N4"), "Balt": ("V1", "E1")}
# §3.1: which selection item put each objective in or out (65's rule-v2 walk for A; 69's evidence table for B)
VECTOR_LINES = [
    ("V1", "A: SEATED (rule v2 item: role OUTCOME, IDR/B 80.5, RESOLVED; 65 walk)", "B: CO-REPORTED (69 R5: 0 flips with N4 seated; R6: INSENSITIVE, T-only Q² 0.991)", "B′: SEATED (69 alt. 1: the BORDERLINE V1–N4 pair read as a cluster, V1 survives by meaning)"),
    ("E1", "A: SEATED (family E MUST, IDR/B 18.0; 65 walk)", "B: SEATED (69 R2 WELL-MODELLED 0.936; R6 SENSITIVE; the one clean trade-off E1–N4 −0.946)", "B′: SEATED (same)"),
    ("R4", "A: NOT SEATABLE (role PROXY, IDR/B 1.24 < 3; 65 walk)", "B: SEATED (69 R2 READABLE 0.526; R5 drop flips 6; thin seat)", "B′: SEATED (same)"),
    ("N4", "A: SUPPRESSED (REDUNDANT given V1 ρ 0.966; no ESCAPE, residual Mantel p 0.025; 65 walk)", "B: SEATED (69 R3: 0.957 < 0.96 BORDERLINE not redundant; R5 flips 5; R6 TILT-ONLY)", "B′: CO-REPORTED (displaced by V1)"),
    ("N1", "A: CO-REPORTED (PROXY, REDUNDANT, FLAGGED; 65 walk)", "B: CO-REPORTED (69 R5 ≤ 1 flip; NOT LOCATIONAL)", "B′: CO-REPORTED"),
]


def out(path):
    ap = os.path.abspath(path)
    assert ap.startswith(HERE + os.sep) and "random_E" not in ap
    os.makedirs(os.path.dirname(ap), exist_ok=True)
    return ap


# --------------------------------------------------------------------------- #
# pure helpers (tested)
# --------------------------------------------------------------------------- #

def cross_cells(truths, Rs, refs, U0, designs):
    """truths[Y](U) -> (n, M_Y); Rs[Y]; refs[Y] (frozen best-known HV); designs[X] = list of (32, d) arrays per lane.
    Cell(X, Y) = HV_Y(f_Y(U0 ∪ D_X^k)) / Ref_Y, mean / min / max over k."""
    cells = {}
    for X, Ds in designs.items():
        for Y, fY in truths.items():
            F0 = fY(np.asarray(U0, float))
            vals = [eb.hv(np.vstack([F0, fY(np.asarray(D, float))]), Rs[Y]) / refs[Y] for D in Ds]
            cells[(X, Y)] = {"mean": float(np.mean(vals)), "min": float(np.min(vals)), "max": float(np.max(vals)), "per_lane": [float(v) for v in vals]}
    return cells


def share(cells, r0):
    """(Cell(X, Y) − r0_Y) / (Cell(Y, Y) − r0_Y): the share of Y's BO gain that X's designs deliver."""
    out_ = {}
    for (X, Y), c in cells.items():
        if (Y, Y) in cells:
            den = cells[(Y, Y)]["mean"] - r0[Y]
            out_[(X, Y)] = float((c["mean"] - r0[Y]) / den) if den != 0 else float("nan")
    return out_


def dominated_by_front(f, front, tol=1e-6):
    """f is dominated iff some front point is <= f on every axis and < f on at least one, with a tolerance of
    tol x the front's per-axis range (a recomputed f can differ from its own stored front copy by round-off)."""
    f, front = np.asarray(f, float), np.atleast_2d(np.asarray(front, float))
    eps = tol * np.where(np.ptp(front, axis=0) > 0, np.ptp(front, axis=0), 1.0)
    return bool(np.any(np.all(front <= f + eps, axis=1) & np.any(front < f - eps, axis=1)))


def normalised_gap(f, front):
    """Euclidean distance, in objective space normalised by the front's per-axis range, from f to the nearest point of the front."""
    f, front = np.asarray(f, float), np.atleast_2d(np.asarray(front, float))
    rng = np.ptp(front, axis=0)
    rng = np.where(rng > 0, rng, 1.0)
    return float(np.sqrt((((front - f) / rng) ** 2).sum(1)).min())


# --------------------------------------------------------------------------- #
# track accessors
# --------------------------------------------------------------------------- #

def _a():
    em.set_truth("committed")
    return em.load_emulator()


def truth_fn(track):
    if track == "A":
        _a()
        return lambda U: em.true_f(np.atleast_2d(np.asarray(U, float)))
    return lambda U: eb.true_f(track, U)


def extras(track):
    return json.load(open(EXTRAS_A if track == "A" else eb.extras_path(track)))


def R_of(track):
    return _a()["R"] if track == "A" else eb.load_emulator(track)["R"]


def U0_of(track):
    P = _a()["P"] if track == "A" else eb.load_emulator(track)["P"]
    return np.asarray(P["start_set"]["U"], float)


def lane_U(track, k):
    if track == "A":
        import knee_E as kn
        return kn.lane_designs(k)[0]
    return eb.lane_designs(track, k)[0]


def multi_csv(track):
    if track == "A":
        d = pd.read_csv(MULTI_A)
        return d[(d.variant == "committed") & (d.scenario == "s0")].copy()
    return pd.read_csv(os.path.join(HERE, f"emulator_B_multi{eb.TRACKS[track]['sfx']}.csv"))


def plugin_spread_U(track):
    """A: 66's rule (32 quantile designs of the r0 plug-in front sorted by predicted V1) reconstructed and asserted
    against the stored r4 fraction; B / B′: the designs stored by emulator_B."""
    X = extras(track)
    if track == "A":
        U_pf = np.asarray(X["r0_plugin"]["committed"]["plugin_front_u"], float)
        idx = np.unique(np.round(np.linspace(0, len(U_pf) - 1, 32)).astype(int))
        Ud = U_pf[idx]
        Ud = np.vstack([Ud[k::4] for k in range(4)])
        fr = eb.hv(np.vstack([truth_fn("A")(U0_of("A")), truth_fn("A")(Ud)]), R_of("A")) / X["best_known"]["hv_best_known"]
        assert abs(fr - X["baselines"]["plugin_spread"]["p50"][4]) <= 1e-8, (fr, X["baselines"]["plugin_spread"]["p50"][4])
        return Ud
    return np.asarray(X["baseline_designs_plugin_spread_u"], float)


def knees_of(track):
    """List of {front, knee, projection, u} with a design u (A: lanes + plug-in, V1 x E1; B / B′: every csv row with u)."""
    rows = []
    if track == "A":
        k = pd.read_csv(KNEES_A, float_precision="round_trip")
        for _, r in k.iterrows():
            if np.isnan(r["u_110"]):
                continue
            rows.append({"front": r["front"], "knee": r["knee"], "projection": "V1xE1", "u": np.asarray([r[f"u_{s}"] for s in SITES], float)})
    else:
        k = pd.read_csv(os.path.join(HERE, f"emulator_B_knees{eb.TRACKS[track]['sfx']}.csv"), float_precision="round_trip")
        for _, r in k.iterrows():
            rows.append({"front": r["front"], "knee": r["knee"], "projection": r["projection"], "u": np.asarray([r[f"u_{s}"] for s in SITES], float)})
    return rows


def best_known_front(track):
    return np.asarray(extras(track)["best_known"]["front"], float)


# --------------------------------------------------------------------------- #
# the comparison
# --------------------------------------------------------------------------- #

def main(log=print):
    rows_long = []

    def add(section, item, A=None, B=None, Balt=None, note=""):
        rows_long.append({"section": section, "item": item, "A": A, "B": B, "Balt": Balt, "note": note})

    truths = {t: truth_fn(t) for t in TRACKS}
    Rs = {t: R_of(t) for t in TRACKS}
    refs = {t: extras(t)["best_known"]["hv_best_known"] for t in TRACKS}
    U0 = U0_of("A")
    for t in TRACKS:
        assert np.allclose(U0_of(t), U0, atol=1e-12), t
    designs = {t: [lane_U(t, k) for k in LANES] for t in TRACKS}
    # ---- §9.4 cross-evaluation ----
    cells = cross_cells(truths, Rs, refs, U0, designs)
    r0 = {Y: eb.hv(truths[Y](U0), Rs[Y]) / refs[Y] for Y in TRACKS}
    spread = {Y: eb.hv(np.vstack([truths[Y](U0), truths[Y](plugin_spread_U(Y))]), Rs[Y]) / refs[Y] for Y in TRACKS}
    sh = share(cells, r0)
    # diagonal must reproduce §2 / 66
    for Y in TRACKS:
        m = multi_csv(Y)
        r4 = m[m["round"] == 4].sort_values("seed_id")["hv_true_frac_best"].to_numpy(float)
        assert len(r4) == 5 and np.allclose(r4, cells[(Y, Y)]["per_lane"], atol=1e-8), (Y, r4, cells[(Y, Y)]["per_lane"])
        assert abs(r0[Y] - float(m[m["round"] == 0]["hv_true_frac_best"].iloc[0])) <= 1e-8
        assert abs(spread[Y] - extras(Y)["baselines"]["plugin_spread"]["p50"][4]) <= 1e-8
        log(f"[diag {Y}] r4 fractions {np.round(r4, 4).tolist()} == §2 / 66 csv")
    # acceptance fix (statistics 1): the random floors per column from the matched-budget baselines (r4 p50 of Y's own)
    floors = {Y: {k: extras(Y)["baselines"][k]["p50"][4] for k in ("vertices", "plugin_random")} for Y in TRACKS}
    # acceptance fix (statistics 2): the M-general farthest-point spread rule applied to A's plug-in front, beside 66's quantile rule
    XA = extras("A")
    U_pfA = np.asarray(XA["r0_plugin"]["committed"]["plugin_front_u"], float)
    M_pfA = np.asarray(XA["r0_plugin"]["committed"]["plugin_front_pred"], float)
    idxA = eb.farthest_point_subset((M_pfA - M_pfA.min(0)) / np.ptp(M_pfA, 0), 32)
    UdA = np.vstack([U_pfA[idxA][k::4] for k in range(4)])
    spread_fp_A = eb.hv(np.vstack([truths["A"](U0), truths["A"](UdA)]), Rs["A"]) / refs["A"]
    crows = []
    for Y in TRACKS:
        crows.append({"designs": "starts only (r0)", "truth": Y, "mean": r0[Y], "min": r0[Y], "max": r0[Y], "share": 0.0})
        for k, lab in (("vertices", "random vertices (32 of 64), p50 of 1000"), ("plugin_random", "plug-in front random 32, p50 of 1000")):
            v = floors[Y][k]
            crows.append({"designs": lab, "truth": Y, "mean": v, "min": extras(Y)["baselines"][k]["p5"][4], "max": extras(Y)["baselines"][k]["p95"][4],
                          "share": (v - r0[Y]) / (cells[(Y, Y)]["mean"] - r0[Y])})
        if Y == "A":
            crows.append({"designs": "plug-in spread by the M-general farthest-point rule (check on A; 66 used V1 quantiles)", "truth": Y,
                          "mean": spread_fp_A, "min": spread_fp_A, "max": spread_fp_A, "share": (spread_fp_A - r0[Y]) / (cells[(Y, Y)]["mean"] - r0[Y])})
        crows.append({"designs": "plug-in spread (Y's own r0 plug-in front, 32)", "truth": Y, "mean": spread[Y], "min": spread[Y], "max": spread[Y],
                      "share": (spread[Y] - r0[Y]) / (cells[(Y, Y)]["mean"] - r0[Y])})
        for X in TRACKS:
            c = cells[(X, Y)]
            crows.append({"designs": f"{X} lanes (48 starts ∪ lane k's 32, k = 0..4)", "truth": Y, "mean": c["mean"], "min": c["min"], "max": c["max"],
                          "share": sh[(X, Y)], "per_lane": json.dumps(np.round(c["per_lane"], 6).tolist())})
    cdf = pd.DataFrame(crows)
    cdf.to_csv(out(os.path.join(HERE, "compare_AB_cross.csv")), index=False, float_format="%.6f")
    for k in ("vertices", "plugin_random"):
        add("cross-evaluation (§9.4)", f"share of Y's BO gain delivered by the {k} baseline (p50)", *[(floors[Y][k] - r0[Y]) / (cells[(Y, Y)]["mean"] - r0[Y]) for Y in TRACKS])
    add("cross-evaluation (§9.4)", "A plug-in spread by the farthest-point rule vs 66's quantile rule", A=spread_fp_A, note=f"quantile rule {spread['A']:.4f}")
    for X in TRACKS:
        add("cross-evaluation (§9.4)", f"HV fraction of Ref_Y, designs of {X} (mean over 5 lanes)", *[cells[(X, Y)]["mean"] for Y in TRACKS],
            "columns = truth Y; Cell(X, Y) = mean_k HV_Y(f_Y(48 starts ∪ lane k of X)) / Ref_Y")
        add("cross-evaluation (§9.4)", f"share of Y's BO gain delivered by {X}'s designs", *[sh[(X, Y)] for Y in TRACKS], "(Cell(X,Y) − r0_Y) / (Cell(Y,Y) − r0_Y)")
    add("cross-evaluation (§9.4)", "starts only (r0_Y)", *[r0[Y] for Y in TRACKS])
    add("cross-evaluation (§9.4)", "plug-in spread_Y", *[spread[Y] for Y in TRACKS])
    # ---- knees under the other truths ----
    krows = []
    fronts = {Y: best_known_front(Y) for Y in TRACKS}
    for X in TRACKS:
        for kr in knees_of(X):
            for Y in TRACKS:
                f = truths[Y](kr["u"][None, :])[0]
                r = {"knee_of": X, "front": kr["front"], "knee": kr["knee"], "projection": kr["projection"], "truth": Y,
                     "dominated_by_Y_best_known": dominated_by_front(f, fronts[Y]), "normalised_gap_to_Y_front": normalised_gap(f, fronts[Y]),
                     "inside_R_Y": bool(np.all(f < Rs[Y])), "u": "/".join(f"{v:.3f}" for v in kr["u"])}
                r.update({f"f_{o}": float(f[j]) for j, o in enumerate(OBJS[Y])})
                krows.append(r)
    kdf = pd.DataFrame(krows)
    kdf.to_csv(out(os.path.join(HERE, "compare_AB_knees.csv")), index=False, float_format="%.8g")
    # ---- proposals (r1 designs) ----
    r1 = {}
    for t in TRACKS:
        r1[t] = np.vstack([lane_U(t, k)[:8] for k in LANES])
    key = lambda U: {tuple(r) for r in np.round(U, 10).tolist()}  # noqa: E731
    prow = []
    for i, X in enumerate(TRACKS):
        for Y in TRACKS[i + 1:]:
            d = np.sqrt(((r1[X][:, None, :] - r1[Y][None, :, :]) ** 2).sum(-1))
            prow.append({"pair": f"{X} vs {Y}", "jaccard_exact_r1": len(key(r1[X]) & key(r1[Y])) / len(key(r1[X]) | key(r1[Y])),
                         "n_shared_exact": len(key(r1[X]) & key(r1[Y])), "min_cross_distance_u": float(d.min()),
                         "median_nearest_cross_distance_u": float(np.median(d.min(1)))})
    for t in TRACKS:
        U = r1[t]
        prow.append({"pair": f"{t} alone", "n_r1": int(len(U)), "n_unique": len(key(U)), "vertex_fraction": float(np.all((U == 0) | (U == 1), 1).mean()),
                     **{f"site_{s}_at0/frac/at1": f"{int((U[:, j] == 0).sum())}/{int(((U[:, j] > 0) & (U[:, j] < 1)).sum())}/{int((U[:, j] == 1).sum())}" for j, s in enumerate(SITES)},
                     "mean_total_u": float(U.sum(1).mean())})
    pdf = pd.DataFrame(prow)
    pdf.to_csv(out(os.path.join(HERE, "compare_AB_proposals.csv")), index=False, float_format="%.6g")
    for t in TRACKS:
        U = r1[t]
        add("proposals (r1, 5 lanes x 8)", "exact-vertex fraction", **{t: float(np.all((U == 0) | (U == 1), 1).mean())})
        add("proposals (r1, 5 lanes x 8)", "unique designs of 40", **{t: len(key(U))})
    for p_ in prow[:3]:
        add("proposals (r1, 5 lanes x 8)", f"Jaccard exact / min cross distance ({p_['pair']})", note=f"{p_['jaccard_exact_r1']:.3f} / {p_['min_cross_distance_u']:.3f}")
    # ---- Pareto fractions, HV gain, effects, timing ----
    for t in TRACKS:
        m = multi_csv(t)
        F0 = truths[t](U0)
        pf48 = float(eb.nd_mask(F0).mean())
        pf32_in80, pf32_alone = [], []
        for k in LANES:
            Fk = truths[t](designs[t][k])
            pf32_in80.append(float(eb.nd_mask(np.vstack([F0, Fk]))[48:].mean()))
            pf32_alone.append(float(eb.nd_mask(Fk).mean()))
        r4 = m[m["round"] == 4]
        vals = {"pareto_fraction_48_starts_true_f": pf48, "pareto_fraction_32_new_in_80_mean": float(np.mean(pf32_in80)),
                "pareto_fraction_32_new_alone_mean": float(np.mean(pf32_alone)),
                "hv_frac_r0": r0[t], "hv_frac_r4_mean": float(r4["hv_true_frac_best"].mean()), "hv_frac_r4_min": float(r4["hv_true_frac_best"].min()),
                "hv_frac_r4_max": float(r4["hv_true_frac_best"].max()), "hv_gain_r0_to_r4": float(r4["hv_true_frac_best"].mean() - r0[t]),
                "bo_minus_plugin_spread_r4": float(r4["effect_vs_plugin_spread"].mean()), "bo_minus_vertices_p95_r4": float(r4["effect_vs_vertices_p95"].mean()),
                "vertices_p95_r4": extras(t)["baselines"]["vertices"]["p95"][4], "uniform_p95_r4": extras(t)["baselines"]["uniform"]["p95"][4],
                "wall_s_per_round_mean": float(m[m["round"] >= 1]["wall_s"].mean()), "qnehvi_s_per_round_mean": float(m[m["round"] >= 1]["qnehvi_s"].astype(float).mean()),
                "M": len(OBJS[t]), "C2_fires": int(m[m["round"] >= 1]["C2"].astype(bool).sum()), "C3_fires": int(m[m["round"] >= 1]["C3"].astype(bool).sum()),
                "C1_ok_all": bool(m[m["round"] >= 1]["C1_ok"].astype(bool).all())}
        for k_, v in vals.items():
            add("per track (§9.5)", k_, **{t: v})
    # ---- new objectives: u*, f*, nearest-start distance ----
    for track in ("B", "Balt"):
        P = eb.load_emulator(track)["P"]
        for o in eb.TRACKS[track]["new"]:
            c = P["objectives"][o]
            add("new objective optimum (§9.5)", f"{o}: f* / f_max / nearest start to u* / u*", **{track: f"{c['f_star']:.6g} / {c['f_max']:.6g} / {c['nearest_start_to_u_star']:.3f} / "
                                                                                                        + "/".join(f"{v:.2f}" for v in c["u_star"])})
    # ---- GP quality side by side ----
    gs = pd.read_csv(os.path.join(HERE, "gp_trackB_summary.csv"))
    gq = []
    for o in ["V1", "E1", "R4", "N4"]:
        for _, r in gs[(gs.objective == o)].iterrows():
            gq.append({"objective": o, "fit": r["fit"], "committed": bool(r["committed"]), "arm": r["arm"], "in_A": o in OBJS["A"], "in_B": o in OBJS["B"], "in_Balt": o in OBJS["Balt"],
                       "loo_cov95": int(r["loo_cov95"]), "loo_rms_z": r["loo_rms_z"], "loo_nlpd": r["loo_nlpd"], "loo_rmse": r["loo_rmse"],
                       "rmse_over_range": r["loo_rmse_over_range"], "rmse_over_sigma_c": r["loo_rmse_over_sigma_c"], "rmse_over_B": r["loo_rmse_over_B"],
                       "converged": r["converged"], "mode_gap_nats": r["mode_gap_nats"], "cv6_cov95": r["cv6_cov95"], "cv6_rms_z": r["cv6_rms_z"],
                       "rule_ii": r["rule_ii_pass"], "rule_iii": r["rule_iii_pass"], "rule_iv": r["rule_iv_pass"], "verdict": r["rule_verdict"],
                       "lengthscales_u": "/".join(f"{r[f'ls_u_{s}']:.2f}" for s in SITES), "noise_over_sigma_c": r["noise_over_sigma_c"]})
    gqdf = pd.DataFrame(gq)
    gqdf.to_csv(out(os.path.join(HERE, "compare_AB_gp.csv")), index=False, float_format="%.6g")
    # ---- predictive sd of each track's GPs at the other tracks' lane designs (panel-a logic of gp_uncertainty_E) ----
    import gp_uncertainty_E as GU
    gpsA, _, U0A, _ = GU.build_gps(log=lambda *a, **k: None)
    Bj = gb_bars()
    gpsB = {}
    for track in ("B", "Balt"):
        cc = json.load(open(eb.TRACKS[track]["configs"]))
        Un, Y, _ = eb.track_rows(track)
        gpsB[track] = {o: eb._fit_committed(Un, Y[o].to_numpy(float), cc["objectives"][o])[0] for o in OBJS[track]}
    srows = []
    gps_all = {"A": gpsA, "B": gpsB["B"], "Balt": gpsB["Balt"]}
    for Y in TRACKS:
        for X in TRACKS:
            Ux = np.vstack(designs[X])
            d = GU.nearest_train(Ux, U0)
            for o in OBJS[Y]:
                _, sl, so = GU.sds(gps_all[Y][o], Ux)
                srows.append({"gp_of": Y, "objective": o, "designs_of": X, "n_designs": int(len(Ux)), "median_latent_sd_over_B": float(np.median(sl) / Bj[o]),
                              "max_latent_sd_over_B": float(sl.max() / Bj[o]), "median_obs_sd_over_B": float(np.median(so) / Bj[o]),
                              "median_dist_to_starts": float(np.median(d)), "frac_latent_sd_over_B_gt_1": float((sl / Bj[o] > 1).mean())})
    sdf = pd.DataFrame(srows)
    sdf.to_csv(out(os.path.join(HERE, "compare_AB_sd.csv")), index=False, float_format="%.6g")
    for _, r in sdf[(sdf.gp_of == "A")].iterrows():
        add("A's predictive sd at the designs (§9.4)", f"A's {r['objective']} latent sd / B_j at {r['designs_of']}'s 160 lane designs (median / max)",
            **{r["designs_of"]: f"{r['median_latent_sd_over_B']:.2f} / {r['max_latent_sd_over_B']:.2f}"})
    long = pd.DataFrame(rows_long)
    long.to_csv(out(os.path.join(HERE, "compare_AB.csv")), index=False, float_format="%.6g")
    md = tables(cdf, kdf, pdf, gqdf, sdf, long, sh, r0, spread, cells)
    with open(out(os.path.join(HERE, "compare_AB_tables.md")), "w") as f:
        f.write(md)
    fig_panels(truths, Rs, designs, cells, U0, log)
    fig_share(cdf, cells, r0, sh, log)
    log(md)
    return cdf, kdf, pdf, gqdf, sdf, long


def gb_bars():
    t = pd.read_csv(eb.POOL_B).set_index("id")
    return {o: float(t.loc[o, "B_j"]) for o in ("V1", "E1", "R4", "N4", "N1")}


def tables(cdf, kdf, pdf, gqdf, sdf, long, sh, r0, spread, cells):
    L = [f"<!-- generated by compare_AB.py ({LABEL}; PROVISIONAL) -->", "", "### Vectors (§3.1)", "", "| objective | track A (65 walk) | track B (69 evidence table) | B′ |", "|---|---|---|---|"]
    for o, a, b, c in VECTOR_LINES:
        L.append(f"| {o} | {a} | {b} | {c} |")
    L += ["", "### Cross-evaluation (§9.4): HV_Y(f_Y(D_X)) / Ref_Y, mean [min, max] over the 5 lanes; share = (Cell − r0_Y) / (Cell(Y,Y) − r0_Y)", "",
          "| designs \\ truth | " + " | ".join(NAMES[Y] for Y in TRACKS) + " |", "|---|" + "---|" * len(TRACKS)]
    L.append("| starts only (r0) | " + " | ".join(f"{r0[Y]:.3f}" for Y in TRACKS) + " |")
    for lab, k in (("random vertices, p50", "vertices"), ("plug-in front random 32, p50", "plugin_random")):
        L.append(f"| {lab} | " + " | ".join(f"{cdf[(cdf.truth == Y) & cdf.designs.str.startswith(lab.split(',')[0])]['mean'].iloc[0]:.3f} (share "
                                           f"{cdf[(cdf.truth == Y) & cdf.designs.str.startswith(lab.split(',')[0])]['share'].iloc[0]:.2f})" for Y in TRACKS) + " |")
    L.append("| plug-in spread (own) | " + " | ".join(f"{spread[Y]:.3f} (share {(spread[Y] - r0[Y]) / (cells[(Y, Y)]['mean'] - r0[Y]):.2f})" for Y in TRACKS) + " |")
    for X in TRACKS:
        L.append(f"| **{NAMES[X]} lanes** | " + " | ".join(f"{cells[(X, Y)]['mean']:.3f} [{cells[(X, Y)]['min']:.3f}, {cells[(X, Y)]['max']:.3f}] share {sh[(X, Y)]:.2f}" for Y in TRACKS) + " |")
    L += ["", "### Knees under every truth (§9.4)", "", "| knee of | front | knee | projection | u | under A: f (V1 TWh, E1 $M); dominated; gap | under B: f (E1 $M, R4, N4); dominated; gap | under B′: f (V1 TWh, E1 $M, R4); dominated; gap |", "|---|---|---|---|---|---|---|---|"]
    for (X, fr, kn, pj, u), g in kdf.groupby(["knee_of", "front", "knee", "projection", "u"], sort=False):
        cells_ = []
        for Y in TRACKS:
            r = g[g.truth == Y].iloc[0]
            fs = ", ".join(f"{r[f'f_{o}'] * UNITS[o][1]:.4g}" for o in OBJS[Y])
            cells_.append(f"{fs}; {'DOM' if r['dominated_by_Y_best_known'] else 'nd'}; {r['normalised_gap_to_Y_front']:.3f}")
        L.append(f"| {X} | {fr} | {kn} | {pj} | {u} | " + " | ".join(cells_) + " |")
    L += ["", "### Proposals, r1 (§3.3)", "", "| item | " + " | ".join(pdf['pair']) + " |", "|---|" + "---|" * len(pdf)]
    for col in [c for c in pdf.columns if c != "pair"]:
        L.append(f"| {col} | " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else (f"{v:.3f}" if isinstance(v, float) else str(v)) for v in pdf[col]) + " |")
    L += ["", "### GP quality side by side (§3.2; every objective of A, B, B′; both fit definitions; committed in bold)", "",
          "| objective | in A / B / B′ | fit | arm | LOO cov95 | LOO rms z | LOO NLPD | LOO RMSE | RMSE / range | RMSE / σ_c | RMSE / B_j | converged (mode gap) | CV6 cov95 | CV6 rms z | (ii) | (iii) | (iv) | verdict | lengthscales u (110/140/146/163/270/274) | noise / σ_c |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in gqdf.iterrows():
        b = "**" if r["committed"] else ""
        conv = "—" if pd.isna(r["converged"]) or r["converged"] is None else f"{bool(r['converged'])} ({r['mode_gap_nats']:.1f})"
        L.append(f"| {b}{r['objective']}{b} | {'A' if r['in_A'] else '·'} / {'B' if r['in_B'] else '·'} / {'B′' if r['in_Balt'] else '·'} | {b}{r['fit']}{b} | {r['arm']} | {r['loo_cov95']}/48 | {r['loo_rms_z']:.2f} | {r['loo_nlpd']:.3f} | {r['loo_rmse']:.4g} | {r['rmse_over_range']:.3f} | {r['rmse_over_sigma_c']:.2f} | {r['rmse_over_B']:.2f} | {conv} | {r['cv6_cov95']:.3f} | {r['cv6_rms_z']:.2f} | {r['rule_ii']} | {r['rule_iii']} | {r['rule_iv']} | {r['verdict']} | {r['lengthscales_u']} | {r['noise_over_sigma_c']:.2f} |")
    L += ["", "### Predictive sd of each track's committed GPs at the lane designs of every track (latent sd / B_j; §9.4)", "",
          "| GP of | objective | designs of | median latent sd / B | max | median obs sd / B | median distance to the 48 | fraction with latent sd / B > 1 |", "|---|---|---|---|---|---|---|---|"]
    for _, r in sdf.iterrows():
        L.append(f"| {r['gp_of']} | {r['objective']} | {r['designs_of']} | {r['median_latent_sd_over_B']:.2f} | {r['max_latent_sd_over_B']:.2f} | {r['median_obs_sd_over_B']:.2f} | {r['median_dist_to_starts']:.3f} | {100 * r['frac_latent_sd_over_B_gt_1']:.0f} % |")
    L += ["", "### Per track (§9.5)", "", "| item | A | B | B′ |", "|---|---|---|---|"]
    pt = long[long.section.isin(["per track (§9.5)", "new objective optimum (§9.5)"])]
    for item, g in pt.groupby("item", sort=False):
        vals = {}
        for _, r in g.iterrows():
            for t in TRACKS:
                v = r[t]
                if v is not None and not (isinstance(v, float) and np.isnan(v)):
                    vals[t] = v
        L.append(f"| {item} | " + " | ".join((f"{vals[t]:.4g}" if isinstance(vals.get(t), float) else str(vals.get(t, ""))) for t in TRACKS) + " |")
    return "\n".join(L) + "\n"


# --------------------------------------------------------------------------- #
# figure (3 rows = A, B, B′; columns: parity per objective, HV curve + baselines, front + knee, r1 station pattern)
# --------------------------------------------------------------------------- #

def fig_panels(truths, Rs, designs, cells, U0, log=print):
    plt = eb._plt()
    loo = pd.read_csv(os.path.join(HERE, "gp_trackB_loo.csv"))
    gs = pd.read_csv(os.path.join(HERE, "gp_trackB_summary.csv"))
    fig = plt.figure(figsize=(30, 17))
    G = fig.add_gridspec(3, 6, width_ratios=[1, 1, 1, 1.25, 1.25, 1.1])
    cols = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    for i, t in enumerate(TRACKS):
        objs = OBJS[t]
        for j in range(3):
            ax = fig.add_subplot(G[i, j])
            if j >= len(objs):
                ax.axis("off"); ax.text(0.5, 0.5, f"{NAMES[t]}: M = {len(objs)}\n(no third objective)", ha="center", va="center", fontweight="bold")
                continue
            o = objs[j]
            s = gs[(gs.objective == o) & gs.committed.astype(bool)].iloc[0]
            d = loo[(loo.objective == o) & (loo.fit == s["fit"])].sort_values("row")
            y, mu, sd = d["y"].to_numpy(float), d["loo_mean"].to_numpy(float), d["loo_sd"].to_numpy(float)
            z = (y - mu) / sd
            assert len(d) == 48 and int((np.abs(z) <= 1.96).sum()) == int(s["loo_cov95"])
            k = UNITS[o][1]
            inside = np.abs(z) <= 1.96
            ax.vlines(y * k, (mu - 1.96 * sd) * k, (mu + 1.96 * sd) * k, color="C0", alpha=0.3, lw=4)
            ax.plot(y[inside] * k, mu[inside] * k, "o", color="k", ms=3.5)
            ax.plot(y[~inside] * k, mu[~inside] * k, "o", color="C3", ms=5)
            lim = np.array([y.min(), y.max()]) * k
            ax.plot(lim, lim, "--", color="0.3", lw=1)
            ax.set_xlabel(f"observed {o} ({UNITS[o][0]})"); ax.set_ylabel(f"LOO predicted {o}")
            ax.set_title(f"{NAMES[t]}: {o} {s['arm']} {s['fit']}; cov95 {int(s['loo_cov95'])}/48, rms z {s['loo_rms_z']:.2f}", fontsize=9.5)
            eb._bold(ax)
        # HV curve
        ax = fig.add_subplot(G[i, 3])
        m = multi_csv(t)
        X = extras(t)
        rk = np.arange(5)
        for name, c_ in (("uniform", "0.6"), ("vertices", "tab:orange"), ("plugin_random", "tab:purple")):
            b = X["baselines"][name]
            ax.fill_between(rk, b["p5"], b["p95"], color=c_, alpha=0.18, label=f"{name} p5–p95")
        ax.plot(rk, X["baselines"]["plugin_spread"]["p50"], "k:", lw=2, label="plug-in spread")
        for s_ in LANES:
            d = m[m.seed_id == s_].sort_values("round")
            v = d["hv_true_frac_best"].to_numpy(float)
            assert len(v) == 5 and abs(v[-1] - cells[(t, t)]["per_lane"][s_]) <= 1e-8
            ax.plot(d["round"], v, "o-", color=cols[s_], lw=1.8, ms=5, label=f"lane {s_} (r4 {v[-1]:.3f})")
        ax.axhline(1, color="firebrick", ls="--", lw=1)
        ax.set_xticks(rk); ax.set_xlabel("round"); ax.set_ylabel("true-f HV / best-known")
        ax.set_title(f"{NAMES[t]}: HV fraction vs\nmatched-budget baselines (M = {len(objs)})", fontsize=9.5)
        ax.legend(fontsize=6.5, loc="lower right")
        eb._bold(ax)
        # front with knee (projection)
        ax = fig.add_subplot(G[i, 4])
        pi, pj = [objs.index(o) for o in FRONT_PAIR[t]]
        oi, oj = FRONT_PAIR[t]
        Fb = np.asarray(X["best_known"]["front"], float)
        F0 = truths[t](U0)
        assert np.isfinite(Fb).all()
        ax.scatter(Fb[:, pi] * UNITS[oi][1], Fb[:, pj] * UNITS[oj][1], s=5, color="0.55", alpha=0.6, label=f"best-known front ({len(Fb)})")
        ax.scatter(F0[:, pi] * UNITS[oi][1], F0[:, pj] * UNITS[oj][1], s=24, marker="^", color="tab:green", edgecolor="k", lw=0.4, label="48 starts")
        for s_ in LANES:
            F = truths[t](designs[t][s_])
            ax.scatter(F[:, pi] * UNITS[oi][1], F[:, pj] * UNITS[oj][1], s=12, color=cols[s_], alpha=0.85, label=f"lane {s_} designs" if s_ == 0 else None)
        for kr in knees_of(t):
            if kr["front"] == "lane0" and ((t == "A" and kr["knee"] == "K1") or (t != "A" and kr["knee"] == "K2" and kr["projection"].startswith("M-general"))):
                f = truths[t](kr["u"][None, :])[0]
                ax.plot(f[pi] * UNITS[oi][1], f[pj] * UNITS[oj][1], "*", color="gold", ms=18, mec="k", label=f"lane-0 {kr['knee']} knee ({kr['projection']})")
        ax.axvline(Rs[t][pi] * UNITS[oi][1], color="firebrick", ls="--", lw=1); ax.axhline(Rs[t][pj] * UNITS[oj][1], color="firebrick", ls="--", lw=1)
        ax.set_xlabel(f"f_{oi} ({UNITS[oi][0]})"); ax.set_ylabel(f"f_{oj} ({UNITS[oj][0]})")
        ax.set_title(f"{NAMES[t]}: front ({oi} x {oj}{' projection' if len(objs) > 2 else ''})\nwith the lane-0 knee", fontsize=9.5)
        ax.legend(fontsize=6.5)
        eb._bold(ax)
        # r1 station pattern
        ax = fig.add_subplot(G[i, 5])
        U = np.vstack([designs[t][k][:8] for k in LANES])
        at0 = (U == 0).mean(0); at1 = (U == 1).mean(0); fr = 1 - at0 - at1
        assert np.allclose(at0 + at1 + fr, 1)
        x = np.arange(6)
        ax.bar(x, at0, color="0.75", label="at 0 (absent)")
        ax.bar(x, fr, bottom=at0, color="tab:blue", label="fractional")
        ax.bar(x, at1, bottom=at0 + fr, color="tab:red", label="at 1 (pmax)")
        ax.set_xticks(x); ax.set_xticklabels([f"site {s}" for s in SITES], fontsize=8)
        ax.set_ylabel("fraction of the 40 r1 designs")
        ax.set_title(f"{NAMES[t]}: r1 station-MW pattern\n(exact-vertex fraction {np.all((U == 0) | (U == 1), 1).mean():.2f})", fontsize=9.5)
        ax.set_ylim(0, 1.28)
        ax.legend(fontsize=7, loc="upper center", ncol=3, frameon=True)
        eb._bold(ax)
    fig.suptitle(f"{LABEL} — tracks A, B, B′ (PROVISIONAL): LOO parity of the committed GPs | HV fraction with baselines | front with knee | r1 station pattern", fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    p = out(os.path.join(FIGS, "fig_AB_panels.png"))
    fig.savefig(p, dpi=110)
    plt.close(fig)
    log(f"[fig] {os.path.relpath(p, ERCOT)}")


def fig_share(cdf, cells, r0, sh, log=print):
    """fig_AB_share.png: the 3 x 3 share matrix (rows = designs of X, columns = truth Y) as grouped bars with the random-vertex
    and plug-in-random floors of each column drawn (acceptance fix, audience 8). Every number is re-derived from compare_AB_cross.csv."""
    plt = eb._plt()
    fig, ax = plt.subplots(figsize=(11, 6))
    cols = ["tab:blue", "tab:orange", "tab:green"]
    x = np.arange(len(TRACKS))
    w = 0.25
    for i, X in enumerate(TRACKS):
        vals = []
        for Y in TRACKS:
            r = cdf[(cdf.truth == Y) & cdf.designs.str.startswith(f"{X} lanes")].iloc[0]
            assert abs(float(r["share"]) - sh[(X, Y)]) <= 1e-9 and abs(float(r["mean"]) - cells[(X, Y)]["mean"]) <= 1e-9
            vals.append(float(r["share"]))
        bars = ax.bar(x + (i - 1) * w, vals, width=w, color=cols[i], edgecolor="k", lw=0.6, label=f"designs of {NAMES[X]}")
        for b_, v in zip(bars, vals):
            ax.text(b_.get_x() + b_.get_width() / 2, v + 0.012, f"{v:.2f}", ha="center", va="bottom", fontsize=9, fontweight="bold")
    for j, Y in enumerate(TRACKS):
        fv = cdf[(cdf.truth == Y) & cdf.designs.str.startswith("random vertices")].iloc[0]
        fp = cdf[(cdf.truth == Y) & cdf.designs.str.startswith("plug-in front random")].iloc[0]
        assert abs((float(fv["mean"]) - r0[Y]) / (cells[(Y, Y)]["mean"] - r0[Y]) - float(fv["share"])) <= 1e-9
        ax.hlines(float(fv["share"]), j - 0.45, j + 0.45, color="firebrick", ls="--", lw=1.8, label="random-vertex floor (p50 share)" if j == 0 else None)
        ax.hlines(float(fp["share"]), j - 0.45, j + 0.45, color="purple", ls=":", lw=1.8, label="plug-in-random floor (p50 share)" if j == 0 else None)
    ax.axhline(1.0, color="0.3", lw=1)
    ax.set_xticks(x); ax.set_xticklabels([f"truth {NAMES[Y]}" for Y in TRACKS])
    ax.set_ylabel("share of Y's BO gain = (Cell − r0_Y) / (Cell(Y,Y) − r0_Y)")
    ax.set_ylim(0, 1.12)
    ax.set_title(f"{LABEL} (PROVISIONAL) — share of each track's BO gain delivered by the other tracks' lane designs,\nagainst each column's random-vertex and plug-in-random floors", fontsize=10.5)
    ax.legend(fontsize=8.5, loc="lower left")
    eb._bold(ax)
    fig.tight_layout()
    p = out(os.path.join(FIGS, "fig_AB_share.png"))
    fig.savefig(p, dpi=130)
    plt.close(fig)
    log(f"[fig] {os.path.relpath(p, ERCOT)}")


if __name__ == "__main__":
    main()
