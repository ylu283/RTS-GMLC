"""Every number the A-vs-B selection deck (prompt 73 v1.1) prints, read from its source file at build time.

Imported by make_ab_figs.py and make_ab_deck.py. Nothing is typed in by hand: a value is either computed from a
CSV / JSON cell, or a literal string ASSERTED to occur in the named source file (`text_has`). The prompt-73 value
(§5 / §6 / §7) is asserted against the computed one (`near`), so a drift in a source stops the build.

Sources (prompt 73 §1; read-only; under trial_0826/ercot/ unless absolute):
  Track A: waves/design_space_E_2026-11-24.json, analysis/pool/{pool_ed1b_v2.csv, pool_pairs_v2.csv, pool_n0E_v2.py},
           analysis/ercot_gp/committed_configs.json, analysis/emulator_E/{EMULATOR_BO.md, emulator_E_summary_committed.json}
  Track B: analysis/rts_rule_E/{RTS_RULE_SELECTION.md, rts_criteria_E_candidates.csv, rts_criteria_E_decision.json,
           rts_criteria_E_trackAB.csv, TRACK_B_GP_BO.md, committed_configs_trackB.json, gp_trackB_summary.csv,
           compare_AB.csv, compare_AB_cross.csv, compare_AB_proposals.csv, compare_AB_tables.md, emulator_B_summary.json}
  Batch size: analysis/batch_size_E/{BATCH_SIZE_E.md, batch_size_E_summary.csv, batch_size_E_queue.csv, batch_size_E_calibration.csv}
  Real round: analysis/methods_E/{arms_E.json, r1_table_E.py (run at build), qnehvi/s0/*, qnehvi_B/s0/*},
              waves/methods_E_qnehvi{,B}_s0_r1/{design_matrix.csv, predictions.csv, manifest.json, SUBMITTED},
              waves/n0_E/landing_R.json, ERCOT_BO_PLAN.md (AMENDMENT 2026-12-01), PROGRESS.md (prompt 72 section)
  External (frozen in external_snippets.json at first build): admin/prompt/bogp/{PROGRESS.md (reviewer statements
              and submission record only), 69-…md, 70-…md, 71-…md, 72-…md, 73-…md (§5 / §7 fact-check items)}
extracts/<wave>/ is read only for a landed arm (COLLECTED + wallclock.csv); --results is per arm (A=…,B=…) and must match the files.
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent              # analysis/pi_ab_1201/
E = HERE.parent.parent                              # trial_0826/ercot/
REPO = E.parent.parent
POOL = E / "analysis" / "pool"
GP = E / "analysis" / "ercot_gp"
EMU = E / "analysis" / "emulator_E"
RTS = E / "analysis" / "rts_rule_E"
BS = E / "analysis" / "batch_size_E"
ME = E / "analysis" / "methods_E"
PLAN = E / "ERCOT_BO_PLAN.md"
EPROG = E / "PROGRESS.md"
BOGP = Path("/Users/yilu/Documents/development/nd/research/admin/prompt/bogp")
APROG = BOGP / "PROGRESS.md"
PROMPT = {k: next(BOGP.glob(f"{k}-*.md")) for k in (69, 70, 71, 72, 73)}

P = {
    "ds": E / "waves" / "design_space_E_2026-11-24.json",
    "ed1b": POOL / "pool_ed1b_v2.csv",
    "pairs": POOL / "pool_pairs_v2.csv",
    "cc": GP / "committed_configs.json",
    "emumd": EMU / "EMULATOR_BO.md",
    "emusum": EMU / "emulator_E_summary_committed.json",
    "rtsmd": RTS / "RTS_RULE_SELECTION.md",
    "cands": RTS / "rts_criteria_E_candidates.csv",
    "dec": RTS / "rts_criteria_E_decision.json",
    "trackAB": RTS / "rts_criteria_E_trackAB.csv",
    "tbmd": RTS / "TRACK_B_GP_BO.md",
    "ccB": RTS / "committed_configs_trackB.json",
    "gpB": RTS / "gp_trackB_summary.csv",
    "cmp": RTS / "compare_AB.csv",
    "cross": RTS / "compare_AB_cross.csv",
    "props": RTS / "compare_AB_proposals.csv",
    "cmpmd": RTS / "compare_AB_tables.md",
    "emuB": RTS / "emulator_B_summary.json",
    "bsmd": BS / "BATCH_SIZE_E.md",
    "bssum": BS / "batch_size_E_summary.csv",
    "bsq": BS / "batch_size_E_queue.csv",
    "bscal": BS / "batch_size_E_calibration.csv",
    "arms": ME / "arms_E.json",
    "R": E / "waves" / "n0_E" / "landing_R.json",
}
WAVE = {"A": "methods_E_qnehvi_s0_r1", "B": "methods_E_qnehviB_s0_r1"}
ARM = {"A": "qnehvi", "B": "qnehvi_B"}
SITES = ["110", "140", "146", "163", "270", "274"]

CHECKS: list[str] = []
WARNINGS: list[str] = []


# ---------------------------------------------------------------- helpers (pattern of pi_overnight_1124/overnight_facts.py)
def near(value, expected, tol, what):
    if not abs(float(value) - float(expected)) <= tol:
        raise RuntimeError(f"{what}: source {value!r} vs prompt {expected!r} (tol {tol})")
    CHECKS.append(f"{what}: {float(value):.6g} ≈ {expected} (± {tol})")
    return value


FROZEN_PATH = HERE / "external_snippets.json"   # snippets asserted in files OUTSIDE the repo, frozen at first build
FROZEN = json.load(open(FROZEN_PATH)) if FROZEN_PATH.exists() else {}
_FROZEN_NEW = False


def text_has(path: Path, *needles: str):
    """Assert each needle occurs in the file (whitespace-normalized). Files outside the repo are asserted against the
    frozen copy in external_snippets.json; a live mismatch of a frozen snippet is only listed in WARNINGS."""
    global _FROZEN_NEW
    path = Path(path)
    external = not str(path.resolve()).startswith(str(REPO.resolve()))
    live = " ".join(path.read_text().split()) if path.exists() else None
    needles = tuple(" ".join(n.split()) for n in needles)
    for nd in needles:
        if external:
            key = str(path)
            if nd in FROZEN.get(key, []):
                if live is None or nd not in live:
                    WARNINGS.append(f"external file changed since freeze: {path.name}: '{nd[:60]}'")
            else:
                if live is None or nd not in live:
                    raise RuntimeError(f"'{nd}' not found in {path} (and not frozen)")
                FROZEN.setdefault(key, []).append(nd)
                _FROZEN_NEW = True
            CHECKS.append(f"text in {path.name} (external; frozen): '{nd}'")
        else:
            if live is None or nd not in live:
                raise RuntimeError(f"'{nd}' not found in {path}")
            CHECKS.append(f"text in {path.name}: '{nd}'")
    return needles[0] if len(needles) == 1 else needles


def save_frozen():
    if _FROZEN_NEW or not FROZEN_PATH.exists():
        json.dump(FROZEN, open(FROZEN_PATH, "w"), indent=1, ensure_ascii=False)


def git(*args, repo=REPO) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def jl(p):
    return json.load(open(p))


TX123_PIN = "7d45cf3"      # v1.3 data state: tx123 after arm A's r1 landed + graded (worktree rebased onto origin/ercot/tx123)
TX123 = TX123_PIN
TX123_TIP = git("rev-parse", "--short=7", "ercot/tx123")
subprocess.run(["git", "-C", str(REPO), "merge-base", "--is-ancestor", TX123_PIN, "HEAD"], check=True)
_SRC_DIRS = ["trial_0826/ercot/analysis", "trial_0826/ercot/waves", "trial_0826/ercot/ERCOT_BO_PLAN.md", "trial_0826/ercot/PROGRESS.md"]
_moved = git("diff", "--name-only", TX123_PIN, "HEAD", "--", *_SRC_DIRS).splitlines()
_moved = [m for m in _moved if "/pi_ab_1201/" not in m]
if _moved:
    raise RuntimeError(f"source files differ from the data state {TX123_PIN}: {_moved[:5]}")
CHECKS.append(f"data state: every source file in this worktree equals ercot/tx123 @ {TX123_PIN} (git diff --name-only, pi_ab_1201 excluded); "
              f"worktree HEAD descends from {TX123_PIN}")
if TX123_TIP != TX123_PIN:
    _new = git("log", "--format=%h %ci %s", f"{TX123_PIN}..ercot/tx123").splitlines()
    WARNINGS.append(f"ercot/tx123 tip at build = {TX123_TIP}, past the data state {TX123_PIN}: " + " | ".join(_new))
    CHECKS.append(f"ercot/tx123 tip at build {TX123_TIP} != data state {TX123_PIN} (disclosed on the title slide and in README; see Warnings)")
else:
    CHECKS.append(f"git rev-parse ercot/tx123 = {TX123_TIP} == {TX123_PIN}")
for p_ in P.values():
    assert p_.exists(), p_

# =============================================================================
# Track A: rule v2 vector, the statistics the deck quotes (slides 2, 6; backup B0)
# =============================================================================
ds = jl(P["ds"])
A_OBJ = list(ds["objectives"])
assert A_OBJ == ["V1", "E1"] and ds["M"] == 2
CHECKS.append("design_space_E_2026-11-24.json: objectives V1, E1; M = 2; N1 and N4 co_reported")
assert set(ds["co_reported"]) == {"N1", "N4"}
ed1b = pd.read_csv(P["ed1b"]).set_index("id")
pairs = pd.read_csv(P["pairs"]).set_index("pair")
IDRB = {j: float(ed1b.loc[j, "IDR_over_B"]) for j in ("V1", "E1", "R4", "N4", "N1")}
near(IDRB["V1"], 80.5, 0.05, "V1 IDR/B (rule v2)")
near(IDRB["E1"], 18.0, 0.05, "E1 IDR/B (rule v2)")
near(IDRB["R4"], 1.24, 0.005, "R4 IDR/B (rule v2; < 3 → NOT SEATABLE)")
near(IDRB["N4"], 14.24, 0.005, "N4 IDR/B (rule v2)")
N4_MANTEL = near(ed1b.loc["N4", "mantel_p_resid"], 0.0253, 0.00005, "N4 residual Mantel p (rule v2 composition gate, bar 0.01)")
ETA_V1 = near(ed1b.loc["V1", "eta2_T"], 0.978, 0.0005, "V1 η²_T (rule v2)")
assert str(ed1b.loc["V1", "status"]).startswith("SEATED") and str(ed1b.loc["E1", "status"]).startswith("SEATED")
assert str(ed1b.loc["N4", "status"]).startswith("SUPPRESSED") and str(ed1b.loc["R4", "role"]).startswith("PROXY")
assert str(ed1b.loc["N1", "role"]) == "PROXY"
CHECKS.append("pool_ed1b_v2.csv: V1, E1 SEATED; N4 SUPPRESSED (REDUNDANT given V1); R4 PROXY(E2); N1 PROXY")
N4V1_RAW = near(pairs.loc["N4|V1", "rho_raw"], 0.966, 0.0005, "N4|V1 raw ρ (rule v2, bar 0.90)")
assert bool(pairs.loc["N4|V1", "REDUNDANT_given_p"]) and not bool(pairs.loc["N4|V1", "BORDERLINE_PAIR"])
sys.path.insert(0, str(POOL))
import pool_n0E_v2 as PV2  # noqa: E402

for k_, v_ in zip(("RESOLVED_LO", "MANTEL_ALPHA", "FLOOR_BARS", "FLAGGED", "RHO_RED", "RHO_RESID"), (2.0, 0.01, 2.0, 3.0, 0.90, 0.50)):
    near(getattr(PV2, k_), v_, 0, f"rule-v2 threshold pool_n0E_v2.{k_} (slide-3 S_rule lines)")
cc = jl(P["cc"])
N0 = near(cc["n_star"], 48, 0, "committed_configs.json n_star")
ED7 = near(cc["E-D7_decided"], 48, 0, "committed_configs.json E-D7_decided (D1, PROVISIONAL)")
assert "PROVISIONAL" in cc["E-D7_decided_by"]
HOLD_A = {"V1": tuple(cc["objectives"]["V1"]["holdout_cov95"]), "E1": tuple(cc["objectives"]["E1"]["holdout_cov95"])}
assert HOLD_A["V1"] == (45, 48) and HOLD_A["E1"] == (48, 48)
HOLD_V1_V2 = near(cc["objectives"]["V1"]["holdout_v2"]["cov95"], 37, 0, "V1 fit-v2 holdout cov95 (retired holdout; 54 §13.1b)")
CHECKS.append("committed_configs.json: holdout V1 house 45/48, E1 v2 48/48 (A's copied entries keep their holdout grades)")
FIT_A = {"V1": cc["objectives"]["V1"]["fit_definition"], "E1": cc["objectives"]["E1"]["fit_definition"]}
assert FIT_A["V1"].startswith("house") and FIT_A["E1"].startswith("v2")

# =============================================================================
# Track B: RTS criteria (prompt 69) — slides 2, 4, 5, 6
# =============================================================================
cands = pd.read_csv(P["cands"]).set_index("id")
dec = jl(P["dec"])
B_OBJ = list(dec["objectives"]); B_ALT = list(dec["alternative_coequal"])
assert B_OBJ == ["E1", "R4", "N4"] and B_ALT == ["V1", "E1", "R4"] and dec["M"] == 3
assert dec["alternatives"][1]["objectives"] == ["E1", "N4"] and dec["status"].startswith("PROVISIONAL")
assert dec["co_reported"] == ["V1", "N1"] and dec["rts_1006_pattern_vector"] == ["V1", "E1", "R4"]
CHECKS.append("rts_criteria_E_decision.json: B = (E1, R4, N4), M = 3, PROVISIONAL; co-equal B′ = (V1, E1, R4); alt 2 (E1, N4)")
Q2 = {j: float(cands.loc[j, "q2"]) for j in ("E1", "V1", "R2", "R4", "N1", "N4")}
near(Q2["E1"], 0.936, 0.0005, "E1 LOOCV Q²"); near(Q2["V1"], 0.993, 0.0005, "V1 LOOCV Q²")
near(Q2["R4"], 0.526, 0.0005, "R4 LOOCV Q² (bar 0.5)"); near(Q2["N1"], 0.909, 0.0005, "N1 LOOCV Q²")
near(Q2["N4"], 0.955, 0.0005, "N4 LOOCV Q²"); near(Q2["R2"], 0.064, 0.0005, "R2 LOOCV Q² (UNREADABLE)")
assert bool(cands.loc["R1", "dead"]) and str(cands.loc["R1", "readable"]) == "DEAD"
RMSE_B = {j: float(cands.loc[j, "rmse"]) for j in ("E1", "V1", "R4", "N1", "N4", "R2")}
near(RMSE_B["E1"] / 1e6, 3.30, 0.005, "E1 LOO RMSE ($M)"); near(RMSE_B["V1"], 49843, 1, "V1 LOO RMSE (MWh)")
near(RMSE_B["R4"], 81.1, 0.05, "R4 LOO RMSE (on/offs)"); near(RMSE_B["N4"], 54.5, 0.05, "N4 LOO RMSE (line-h)")
near(RMSE_B["N1"], 88.6, 0.05, "N1 LOO RMSE (line-h)")
R4_RANGE_RMSE = near(cands.loc["R4", "range_over_rmse"], 6.7, 0.05, "R4 range / RMSE")
R4_COV = near(cands.loc["R4", "cov95"], 44, 0, "R4 LOO cov95 (69 read)")
FLIPS = {j: int(cands.loc[j, "dropone_from_survivors_flipped"]) for j in ("E1", "V1", "R4", "N1", "N4")}
assert FLIPS == {"E1": 20, "V1": 0, "R4": 6, "N1": 1, "N4": 5}
CHECKS.append("drop-one flips from the five-survivor set: E1 20, V1 0, R4 6, N1 1, N4 5 (rts_criteria_E_candidates.csv)")
DLOC = {j: float(cands.loc[j, "delta_loc"]) for j in ("E1", "V1", "R4", "N1", "N4")}
near(DLOC["E1"], 0.247, 0.0005, "E1 Δ_loc"); near(DLOC["V1"], 0.0015, 0.0001, "V1 Δ_loc")
near(DLOC["N4"], 0.047, 0.0005, "N4 Δ_loc"); near(DLOC["R4"], 0.059, 0.0005, "R4 Δ_loc"); near(DLOC["N1"], -0.013, 0.0005, "N1 Δ_loc")
HEAD = {j: float(cands.loc[j, "dloc_headroom"]) for j in ("E1", "V1", "N4", "R4", "N1")}
near(HEAD["V1"], 0.009, 0.0005, "V1 Δ_loc headroom 1 − Q²_T"); near(HEAD["N4"], 0.093, 0.0005, "N4 headroom")
Q2T_V1 = near(cands.loc["V1", "q2_T"], 0.991, 0.0005, "V1 Q²_T (total MW alone)")
DLOC_SHARE = {j: float(cands.loc[j, "dloc_over_headroom"]) for j in ("E1", "V1", "N4", "R4", "N1")}
LOC = {j: str(cands.loc[j, "location"]) for j in ("E1", "V1", "R4", "N1", "N4")}
assert LOC == {"E1": "SENSITIVE", "V1": "INSENSITIVE", "R4": "TILT-ONLY", "N1": "TILT-ONLY", "N4": "TILT-ONLY"}
V1N4_R = near(cands.loc["V1", "max_min_r_to_other_readable"], 0.957, 0.0005, "V1–N4 min(r_P, r_S) (bar 0.96)")
near(cands.loc["N4", "max_min_r_to_other_readable"], V1N4_R, 1e-9, "N4's closest readable is V1 (same value)")
assert str(cands.loc["V1", "screening_v3_read"]) == "LOCATIONAL"
PARETO = {"B": int(dec["pareto_count_n0E"]), "Balt": int(dec["alternatives"][0]["pareto_count_n0E"]),
          "E1N4": int(dec["alternatives"][1]["pareto_count_n0E"])}
assert PARETO == {"B": 21, "Balt": 16, "E1N4": 13}
tAB = pd.read_csv(P["trackAB"]).set_index("vector")
PARETO["A"] = int(near(tAB.loc["E1+V1", "pareto_count"], 9, 0, "track A Pareto count of 48"))
near(tAB.loc["E1+R4+N4", "pareto_count"], 21, 0, "track B Pareto count of 48")
near(tAB.loc["E1+V1+R4", "pareto_count"], 16, 0, "B′ Pareto count of 48")
PF = {"A": float(tAB.loc["E1+V1", "pareto_fraction"]), "B": float(tAB.loc["E1+R4+N4", "pareto_fraction"]),
      "Balt": float(tAB.loc["E1+V1+R4", "pareto_fraction"]), "E1N4": float(tAB.loc["E1+N4", "pareto_fraction"])}
near(PF["A"], 0.19, 0.005, "track A Pareto fraction"); near(PF["B"], 0.44, 0.005, "track B Pareto fraction")
near(PF["Balt"], 0.33, 0.005, "B′ Pareto fraction"); near(PF["E1N4"], 0.27, 0.005, "(E1, N4) Pareto fraction")
HVBOX = {"A": float(tAB.loc["E1+V1", "hv_fraction_of_box"]), "B": float(tAB.loc["E1+R4+N4", "hv_fraction_of_box"]),
         "Balt": float(tAB.loc["E1+V1+R4", "hv_fraction_of_box"])}
near(HVBOX["A"], 0.700, 0.0005, "track A HV fraction of the reference box"); near(HVBOX["B"], 0.451, 0.0005, "track B HV fraction")
near(HVBOX["Balt"], 0.550, 0.0005, "B′ HV fraction")
ADJ = dec["adjudication_number"]
assert ADJ == "V1–N4 min(r_P,r_S) 0.957 vs bar 0.96 (Fisher-z 90 % [0.931, 0.974])", ADJ
CHECKS.append(f"rts_criteria_E_decision.json adjudication_number: '{ADJ}'")
text_has(P["rtsmd"],
         "**B = (E1, R4, N4), M = 3**, all minimize",
         "min(r_P, r_S) 0.957 against the 0.96 bar (Fisher-z 90 % interval [0.931, 0.974]; τ_b 0.858 against 0.86)",
         "4 of 5 lie within N4's LOO RMSE (54 line-h)",
         "all 48 rows have all six sites nonzero",
         "grades V1 the MOST locational id (HL/B −33, Holm p 0.036)",
         "*statistics* — ACCEPT WITH NOTES",
         "*power systems* — REJECT B; seat (V1, E1, R4). R6 is bounded by 1 − Q²_T so V1 and N4 cannot be SENSITIVE by construction",
         "V1 (outcome) and N4 (the L252 mechanism) are the same physics on two ledgers and B seats the mechanism and footnotes the outcome",
         "*audience* — ACCEPT WITH NOTES",
         "the V1→N4 swap is a hairline judgment (0.957 vs 0.96)",
         "Bars: Q² 0.5 / 0.8; r 0.96 (complete linkage; Fisher-z 90 %); middle 0.79; τ 0.86; ≤ 1 flip; Δ_loc 0.10; S′ 0.5 at ≥ 2 of 3; M 2–5.",
         "The RTS criteria carry no noise ruler and no residual test.",
         "RTS has no residual Mantel test and no composition-resolvability gate",
         "RTS has no role table and no IDR/B bar",
         "M collapses to 2, (E1, N4), if R4's LOOCV Q² falls below 0.5 on the next wave")
text_has(P["rtsmd"], "E1 SENSITIVE (+0.247 = 80 % of headroom 0.311", "V1 INSENSITIVE (+0.002 = 18 % of headroom 0.009",
         "N4 TILT-ONLY (+0.047 = 51 % of headroom 0.093", "R4 TILT-ONLY (+0.059 = 11 % of 0.533")
# the §4 rule-v2 vs RTS table (backup B0): rows quoted from RTS_RULE_SELECTION.md §4
B0_ROWS = [
    ("V1 SEATED: role OUTCOME, IDR/B 80.5, floor pass, RESOLVED", "ACCEPT \"readable\" (Q² 0.993); the seat is the adjudicated point"),
    ("E1 SEATED: family E MUST, IDR/B 18.0", "ACCEPT: WELL-MODELLED (0.936), SENSITIVE, the strongest trade-off in the pool"),
    ("N4 SUPPRESSED: REDUNDANT given V1 (raw ρ 0.966 ≥ 0.90); no ESCAPE (residual Mantel p 0.025 > 0.01)",
     "REJECT: the RTS bar is 0.96 on min(r_P, r_S) = 0.957, so the pair is BORDERLINE, not redundant"),
    ("N1 role PROXY, REDUNDANT given V1 / E6 / N4, FLAGGED, co-reported", "ACCEPT in effect: N1 adds ≤ 1 flip (R5), TILT-ONLY (R6)"),
    ("R4 role PROXY (E2 start-up cost), NOT SEATABLE (IDR/B 1.24 < 3)", "REJECT: RTS has no role table and no IDR/B bar"),
    ("X1 SUPPRESSED, REDUNDANT given E1 (0.982)", "AGREE: X1 is a diagnostic column by R1 and tracks E1 (0.989 / 0.982)"),
    ("one seat per family (family cap), global survivor order", "NOT an RTS item; B is one seat per family by outcome (E, R, N; V empty)"),
    ("M = 2 as walked", "RTS R8 targets 3–5; V1 · E1 leaves 9 of 48 rows non-dominated (0.19)"),
]
for a_, b_ in B0_ROWS:
    text_has(P["rtsmd"], a_, b_)

# =============================================================================
# GPs side by side (prompt 71 §1) — slides 2, 7; backup B2
# =============================================================================
gpB = pd.read_csv(P["gpB"]).set_index(["objective", "fit"])
GPROW = {}
for obj, fit in (("V1", "house"), ("V1", "v2"), ("E1", "house"), ("E1", "v2"), ("R4", "house"), ("R4", "v2"), ("N4", "house"), ("N4", "v2")):
    r = gpB.loc[(obj, fit)]
    GPROW[(obj, fit)] = dict(arm=str(r["arm"]), cov=int(r["loo_cov95"]), rmsz=float(r["loo_rms_z"]), nlpd=float(r["loo_nlpd"]),
                            rmse=float(r["loo_rmse"]), rr=float(r["loo_rmse_over_range"]), rsc=float(r["loo_rmse_over_sigma_c"]),
                            rB=float(r["loo_rmse_over_B"]), cv=float(r["cv6_cov95"]), cvz=float(r["cv6_rms_z"]),
                            ii=bool(r["rule_ii_pass"]), iii=bool(r["rule_iii_pass"]), iv=bool(r["rule_iv_pass"]),
                            verdict=str(r["rule_verdict"]), committed=bool(r["committed"]), r2=float(r["loo_r2"]),
                            noise_sc=float(r["noise_over_sigma_c"]))
assert GPROW[("V1", "house")]["committed"] and GPROW[("E1", "v2")]["committed"] and GPROW[("R4", "house")]["committed"] and GPROW[("N4", "v2")]["committed"]
near(GPROW[("V1", "house")]["cov"], 47, 0, "V1 house LOO cov95"); near(GPROW[("V1", "house")]["rmsz"], 0.67, 0.005, "V1 house LOO rms z")
near(100 * GPROW[("V1", "house")]["rr"], 1.3, 0.05, "V1 house LOO RMSE % of range")
near(GPROW[("E1", "v2")]["cov"], 45, 0, "E1 v2 LOO cov95"); near(GPROW[("E1", "v2")]["rmsz"], 0.92, 0.005, "E1 v2 LOO rms z")
near(100 * GPROW[("E1", "v2")]["rr"], 3.8, 0.05, "E1 v2 LOO RMSE % of range")
near(GPROW[("N4", "v2")]["cov"], 47, 0, "N4 v2 LOO cov95"); near(GPROW[("N4", "v2")]["rmsz"], 0.88, 0.005, "N4 v2 LOO rms z")
near(100 * GPROW[("N4", "v2")]["rr"], 2.4, 0.05, "N4 v2 LOO RMSE % of range"); near(GPROW[("N4", "v2")]["cv"], 0.908, 0.0005, "N4 v2 CV6 coverage")
near(GPROW[("R4", "house")]["cov"], 44, 0, "R4 house LOO cov95"); near(GPROW[("R4", "house")]["rmsz"], 1.01, 0.005, "R4 house LOO rms z")
near(100 * GPROW[("R4", "house")]["rr"], 15, 0.05, "R4 house LOO RMSE % of range"); near(GPROW[("R4", "house")]["r2"], 0.53, 0.005, "R4 house LOO Q²")
near(GPROW[("R4", "house")]["cv"], 0.865, 0.0005, "R4 house CV6 coverage"); near(GPROW[("R4", "house")]["cvz"], 1.33, 0.005, "R4 house CV6 rms z")
near(GPROW[("R4", "v2")]["cv"], 0.852, 0.0005, "R4 v2 CV6 coverage"); near(GPROW[("R4", "v2")]["cvz"], 1.44, 0.005, "R4 v2 CV6 rms z")
assert not GPROW[("R4", "house")]["iv"] and not GPROW[("R4", "v2")]["iv"]
CHECKS.append("gp_trackB_summary.csv: R4 fails rule (iv) under both fit definitions → FLAGGED")
near(GPROW[("V1", "v2")]["cv"], 0.856, 0.0005, "V1 v2 CV6 coverage"); near(GPROW[("V1", "v2")]["cvz"], 1.33, 0.005, "V1 v2 CV6 rms z")
near(GPROW[("V1", "v2")]["cov"], 44, 0, "V1 v2 LOO cov95"); assert not GPROW[("V1", "v2")]["iv"] and GPROW[("V1", "v2")]["ii"] and GPROW[("V1", "v2")]["iii"]
CHECKS.append("gp_trackB_summary.csv: V1 v2 passes (ii), (iii), fails (iv) → house (the rule agrees in direction with the retired holdout 37/48)")
near(GPROW[("N4", "v2")]["nlpd"], 4.439, 0.0005, "N4 v2 LOO NLPD"); near(GPROW[("N4", "house")]["nlpd"], 5.165, 0.0005, "N4 house LOO NLPD")
near(GPROW[("V1", "house")]["noise_sc"], 3.97, 0.005, "V1 house noise / σ_c")
ccB = jl(P["ccB"])
assert ccB["E-D7_decided"] == 48 and ccB["n_star"] == 48 and ccB["M"] == 3
RULE_TXT = text_has(P["ccB"], "fit v2 is committed iff (i) converged (>= 2 restarts within 1e-3 n nats of the best MAP); (ii) LOO NLPD below the house fit's by > 2 paired se",
                    "(iii) LOO cov95 in [43, 48]; (iv) repeated 6-fold CV (8 held out per fold, 10 random partitions, numpy default_rng(71), hyperparameters refit per fold) pooled coverage >= 0.90 and pooled rms z in [0.7, 1.3]. Else house.",
                    "The holdout (random_E) is RETIRED (exposure 10/24) and was not read.")
text_has(P["tbmd"], "**R4 is FLAGGED: no fit definition passes (iv)**",
         "the binomial se of a coverage near 0.90 is ≈ 0.04",
         "the verdict is a flag, not a measurement of miscalibration",
         "the CV agrees in direction with the holdout on both copied ids — V1 v2 rejected, E1 v2 accepted",
         "LOO on a Sobol prefix is optimistic, 54 §13.1b",
         "R4 latent sd / B_j is 0.15 inside the start hull, 0.20 outside, 0.37 at the vertices, never above 1",
         "N4 latent sd / B_j is 0.22 in hull, 0.39 outside, 1.53 at the vertices (max 1.85)")

# =============================================================================
# Emulator BO + cross-evaluation (prompt 71 §2–§3) — slides 2, 8; backup B1
# =============================================================================
cmp_ = pd.read_csv(P["cmp"])
cmp_ = cmp_[cmp_["section"] == "per track (§9.5)"]


def per(track, item):
    rows = cmp_[(cmp_["item"] == item) & (cmp_[track].notna())]
    assert len(rows) == 1, (track, item)
    return float(rows[track].iloc[0])


HVR4 = {t: (per(t, "hv_frac_r4_min"), per(t, "hv_frac_r4_max"), per(t, "hv_frac_r4_mean")) for t in ("A", "B", "Balt")}
near(HVR4["A"][0], 0.971, 0.0005, "A r4 HV fraction min"); near(HVR4["A"][1], 0.980, 0.0005, "A r4 HV fraction max")
near(HVR4["B"][0], 0.904, 0.0005, "B r4 HV fraction min"); near(HVR4["B"][1], 0.917, 0.0005, "B r4 HV fraction max")
near(HVR4["Balt"][0], 0.906, 0.0005, "B′ r4 HV fraction min"); near(HVR4["Balt"][1], 0.932, 0.0005, "B′ r4 HV fraction max")
HV0 = {t: per(t, "hv_frac_r0") for t in ("A", "B", "Balt")}
near(HV0["A"], 0.660, 0.0005, "A r0 HV fraction"); near(HV0["B"], 0.599, 0.0005, "B r0 HV fraction"); near(HV0["Balt"], 0.611, 0.0005, "B′ r0 HV fraction")
cross = pd.read_csv(P["cross"]).set_index(["truth", "designs"])
SPREAD = {t: float(cross.loc[(t, "plug-in spread (Y's own r0 plug-in front, 32)"), "mean"]) for t in ("A", "B", "Balt")}
near(SPREAD["A"], 0.966, 0.0005, "A plug-in spread"); near(SPREAD["B"], 0.855, 0.0005, "B plug-in spread"); near(SPREAD["Balt"], 0.825, 0.0005, "B′ plug-in spread")
VP95 = {t: per(t, "vertices_p95_r4") for t in ("A", "B", "Balt")}
near(VP95["A"], 0.918, 0.0005, "A random-vertices p95 at r4"); near(VP95["B"], 0.795, 0.0005, "B vertices p95"); near(VP95["Balt"], 0.822, 0.0005, "B′ vertices p95")
LANE = {"A": "A lanes (48 starts ∪ lane k's 32, k = 0..4)", "B": "B lanes (48 starts ∪ lane k's 32, k = 0..4)",
        "Balt": "Balt lanes (48 starts ∪ lane k's 32, k = 0..4)"}
SHARE = {(x, y): float(cross.loc[(y, LANE[x]), "share"]) for x in ("A", "B", "Balt") for y in ("A", "B", "Balt")}
near(SHARE[("A", "B")], 0.61, 0.005, "share A→B (A's designs under B's truth)"); near(SHARE[("B", "A")], 0.66, 0.005, "share B→A")
near(SHARE[("Balt", "A")], 0.89, 0.005, "share B′→A"); near(SHARE[("Balt", "B")], 0.80, 0.005, "share B′→B")
near(SHARE[("A", "Balt")], 0.78, 0.005, "share A→B′"); near(SHARE[("B", "Balt")], 0.85, 0.005, "share B→B′")
for t in ("A", "B", "Balt"):
    near(SHARE[(t, t)], 1.0, 1e-9, f"share {t}→{t} = 1 (diagonal)")
VROW = "random vertices (32 of 64), p50 of 1000"; PROW = "plug-in front random 32, p50 of 1000"; R0ROW = "starts only (r0)"
FLOOR_V = {t: float(cross.loc[(t, VROW), "share"]) for t in ("A", "B", "Balt")}
FLOOR_P = {t: float(cross.loc[(t, PROW), "share"]) for t in ("A", "B", "Balt")}
near(FLOOR_V["A"], 0.72, 0.005, "random-vertex floor share, truth A"); near(FLOOR_V["B"], 0.55, 0.005, "random-vertex floor share, truth B")
near(FLOOR_V["Balt"], 0.60, 0.005, "random-vertex floor share, truth B′")
near(FLOOR_P["A"], 0.90, 0.005, "plug-in-random floor share, truth A"); near(FLOOR_P["B"], 0.68, 0.005, "plug-in-random floor share, truth B")
near(FLOOR_P["Balt"], 0.63, 0.005, "plug-in-random floor share, truth B′")
# §7 item 1: the random-vertex SHARE band (min–max of the vertex baseline over its 1000 replicates), recomputed
R0 = {t: float(cross.loc[(t, R0ROW), "mean"]) for t in ("A", "B", "Balt")}
DIAG = {t: float(cross.loc[(t, LANE[t]), "mean"]) for t in ("A", "B", "Balt")}
VBAND = {t: ((float(cross.loc[(t, VROW), "min"]) - R0[t]) / (DIAG[t] - R0[t]),
             (float(cross.loc[(t, VROW), "max"]) - R0[t]) / (DIAG[t] - R0[t])) for t in ("A", "B", "Balt")}
near(VBAND["A"][0], 0.60, 0.005, "random-vertex share band lo, A (recomputed: (min − r0) / (Cell(A,A) − r0))")
near(VBAND["A"][1], 0.82, 0.005, "random-vertex share band hi, A")
near(VBAND["B"][0], 0.39, 0.01, "random-vertex share band lo, B (csv 0.398 → printed 0.40; prompt 73 §7 says 0.39)")
near(VBAND["B"][1], 0.62, 0.01, "random-vertex share band hi, B (csv 0.627 → printed 0.63; prompt 73 §7 says 0.62)")
near(VBAND["Balt"][0], 0.50, 0.005, "random-vertex share band lo, B′"); near(VBAND["Balt"][1], 0.68, 0.005, "random-vertex share band hi, B′")
assert VBAND["B"][0] <= SHARE[("A", "B")] <= VBAND["B"][1] and VBAND["A"][0] <= SHARE[("B", "A")] <= VBAND["A"][1]
assert SHARE[("Balt", "A")] > VBAND["A"][1] and abs(SHARE[("Balt", "A")] - FLOOR_P["A"]) < 0.015
assert SHARE[("B", "Balt")] > max(VBAND["Balt"][1], FLOOR_P["Balt"]) and SHARE[("A", "Balt")] > max(VBAND["Balt"][1], FLOOR_P["Balt"])
CHECKS.append("only A→B 0.61 and B→A 0.66 lie inside the receiving column's random-vertex share band; B′→A 0.89 sits at A's plug-in-random "
              "floor 0.90; B→B′ 0.85 and A→B′ 0.78 are above both floors (prompt 73 §7 item 1; recomputed from compare_AB_cross.csv)")
text_has(P["tbmd"], "the share mostly measures the geometric overlap of the two objective spaces, not a transferable BO value",
         "a move A's truth prices at $10.3M more E1 for 0.10 TWh less V1 (1.608 TWh / $8,135.8M against A's knee 1.711 TWh / $8,125.5M)",
         "the two fractions are not a ranking of the tracks",
         "f_Y = the posterior means of Y's committed GPs (Y's emulator truth)")
text_has(P["cmpmd"], "| B | best_known | K2 | M-general (all objectives) | 1.000/0.000/0.062/1.000/1.000/1.000 | 1.608, 8136; DOM; 0.027")
props = pd.read_csv(P["props"]).set_index("pair")
VFRAC = {t: float(props.loc[f"{t} alone", "vertex_fraction"]) for t in ("A", "B", "Balt")}
UNIQ = {t: int(props.loc[f"{t} alone", "n_unique"]) for t in ("A", "B", "Balt")}
near(VFRAC["A"], 0.525, 1e-6, "A r1 exact-vertex fraction (emulator, 5 lanes × 8)"); near(VFRAC["B"], 0.125, 1e-6, "B r1 vertex fraction"); near(VFRAC["Balt"], 0.225, 1e-6, "B′ r1 vertex fraction")
assert (UNIQ["A"], UNIQ["B"], UNIQ["Balt"]) == (24, 37, 34)
WALL = {t: per(t, "wall_s_per_round_mean") for t in ("A", "B", "Balt")}
QSEC = {t: per(t, "qnehvi_s_per_round_mean") for t in ("A", "B", "Balt")}
near(WALL["A"], 8.5, 0.05, "A wall s per round"); near(WALL["B"], 31.7, 0.05, "B wall s per round"); near(WALL["Balt"], 27.3, 0.05, "B′ wall s per round")
near(QSEC["A"], 6.9, 0.05, "A qNEHVI s per round"); near(QSEC["B"], 30.2, 0.05, "B qNEHVI s per round"); near(QSEC["Balt"], 25.8, 0.051, "B′ qNEHVI s per round")
C2F = {t: int(per(t, "C2_fires")) for t in ("A", "B", "Balt")}
assert C2F == {"A": 0, "B": 0, "Balt": 1}
emuB = jl(P["emuB"])
assert emuB["label"] == "EMULATOR" and emuB["objectives"] == B_OBJ
emuA = jl(P["emusum"])
assert any("0.971–0.980" in p_["result"] for p_ in emuA["pass_fail"])
CHECKS.append("emulator_E_summary_committed.json pass_fail: 's0 r4 0.971–0.980' (A)")
text_has(P["emumd"], "Both optima are still box vertices outside the data.")

# =============================================================================
# Batch size (prompt 70) — slide 9 row; backup B3
# =============================================================================
bss = pd.read_csv(P["bssum"]).set_index(["variant", "q"])
R1HV = {q: float(bss.loc[("mmB", q), "r1_hv_frac_mean"]) for q in (4, 8, 12, 16)}
near(R1HV[12], 0.960, 0.0005, "one round of q = 12 → HV fraction (mmB)"); near(R1HV[8], 0.939, 0.0005, "one round of q = 8 (mmB)")
near(R1HV[16], 0.974, 0.0005, "one round of q = 16 (mmB)"); near(R1HV[4], 0.872, 0.0005, "one round of q = 4 (mmB)")
B48 = {v: {q: float(bss.loc[(v, q), "b48_hv_frac_mean"]) for q in (4, 8, 12, 16)} for v in ("committed", "mmB")}
D48 = max(abs(float(bss.loc[(v, q), "b48_delta_vs_q8_mean"])) for v in ("committed", "mmB") for q in (4, 12, 16))
near(D48, 0.0034, 0.0001, "largest |paired Δ vs q = 8| at 48 new runs, either truth (HV per PCM run flat over q 4–16)")
REG = {q: float(bss.loc[("mmB", q), "pm_opt_V1_regret_B_r1_mean"]) for q in (8, 12, 16)}
near(REG[12], 0.619, 0.0005, "posterior-mean V1 regret after one round, q = 12 (B)"); near(REG[16], 0.618, 0.0005, "same at q = 16")
near(REG[8], 0.859, 0.0005, "same at q = 8")
bsq = pd.read_csv(P["bsq"]).set_index("q")
COREH = (float(bsq.loc[12, "coreh_per_round_fast"]), float(bsq.loc[12, "coreh_per_round_slow"]))
near(COREH[0], 252, 0.5, "core-h per round per track, fast (q = 12)"); near(COREH[1], 535, 0.5, "core-h per round per track, slow")
COREH2 = (float(bsq.loc[12, "coreh_two_tracks_fast"]), float(bsq.loc[12, "coreh_two_tracks_slow"]))
near(COREH2[0], 504, 0.5, "core-h two tracks, fast"); near(COREH2[1], 1070, 0.5, "core-h two tracks, slow")
OPTC = (float(bsq.loc[12, "share_option_C_lo_pct"]), float(bsq.loc[12, "share_option_C_hi_pct"]))
near(OPTC[0], 7, 0.1, "share of option C, lo %"); near(OPTC[1], 32, 0.2, "share of option C, hi %")
PFAST = near(bsq.loc[12, "p_all_fast"], 0.018, 0.0005, "P(all 12 tasks fast) per track")
PSLOW = 1 - PFAST
near(PSLOW, 0.98, 0.005, "P(any slow) per track = 1 − 0.018")
WALLH = (float(bsq.loc[12, "round_wall_h_all_fast"]), float(bsq.loc[12, "round_wall_h_any_slow"]))
assert WALLH == (6.5, 12.8)
SLOTS2 = int(bsq.loc[12, "slots_two_tracks"]); TASKS2 = int(bsq.loc[12, "tasks_two_tracks"])
assert (TASKS2, SLOTS2) == (24, 96)
assert (str(bsq.loc[12, "landing_all_fast"]), str(bsq.loc[12, "landing_any_slow"])) == ("08:30", "14:48")
CHECKS.append("batch_size_E_queue.csv q = 12: 24 tasks / 96 slots, wall 6.5 / 12.8 h, landing 08:30 / 14:48 for a 02:00 submission")
bscal = pd.read_csv(P["bscal"]).set_index("q")
BAND12 = (int(bscal.loc[12, "cov95_band_5pct"]), int(bscal.loc[12, "cov95_band_95pct"]))
assert BAND12 == (10, 12)
C2_12 = int(bscal.loc[12, "C2_threshold_cov95_le"]); C3_12 = int(bscal.loc[12, "C3_threshold_n3_ge"])
assert (C2_12, C3_12) == (7, 4)
CHECKS.append("batch_size_E_calibration.csv q = 12: Binomial(12, 0.95) 5–95 % band 10–12; C2 cov95 ≤ 7; C3 n3 ≥ 4")
text_has(P["bsmd"], "**Decision: q = 12 on both tracks**",
         "BO statistics: ACCEPT WITH NOTES, q = 12; budget / execution: ACCEPT WITH NOTES, q = 12",
         "The executor's first pick was q = 16",
         "**(i) Prompt 21 was a smoke, not a study.**",
         "a larger batch buys nights, not efficiency",
         "the ledger's q = 8 C2 (cov95 ≤ 4 of 12) is effectively disabled (false alarm 1.6e-08)")

# =============================================================================
# Real round 1 (prompt 72) — slides 2, 9; backups B4, B6; appendices B, C
# =============================================================================
arms = jl(P["arms"])
Q = near(arms["q"], 12, 0, "arms_E.json q"); assert arms["part"] == "B" and arms["hold_after_round"] == 1
assert arms["arms"]["qnehvi"]["seed_ids"] == [0] and arms["arms"]["qnehvi_B"]["seed_ids"] == [0]
assert arms["arms"]["qnehvi_B"]["objectives"] == B_OBJ
assert arms["calibration"]["C2"]["threshold_by_q"]["12"] == 7 and arms["calibration"]["C3"]["threshold_by_q"]["12"] == 4
CHECKS.append("arms_E.json: q = 12, part B, hold_after_round 1, one seed lane per arm, C2(12) = 7 / C3(12) = 4")
Rj = jl(P["R"])
N_POOL_IDS = near(len(Rj["R"]), 29, 0, "landing_R.json: all 29 pool ids (every PCM run returns all of them)")
LED = {}; REC = {}; LOG = {}
for t in ("A", "B"):
    LED[t] = jl(ME / ARM[t] / "s0" / "ledger.json")
    REC[t] = jl(ME / ARM[t] / "s0" / "round_records.json")["1"]
    LOG[t] = (ME / ARM[t] / "s0" / "ROUND_LOG.md").read_text()
assert LED["A"]["objectives"] == A_OBJ and LED["B"]["objectives"] == B_OBJ
assert LED["A"]["q"] == 12 and LED["B"]["q"] == 12 and LED["A"]["hard_cap"] == 4 and LED["B"]["hard_cap"] == 4
assert LED["A"]["entries"][0]["round"] == 0 and LED["B"]["entries"][0]["round"] == 0
TAU_RES = {t: float(LED[t]["tau_res"]["tau_res"]) for t in ("A", "B")}
near(TAU_RES["A"] / 1e11, 4.474, 0.0005, "A τ_res (HV units)"); near(TAU_RES["B"] / 1e11, 9.327, 0.0005, "B τ_res (HV units)")
assert LED["A"]["tau"]["tau_joint"] == 0 and LED["A"]["tau"]["budget_cap_only"] and LED["B"]["tau"]["budget_cap_only"]
HV0_REAL = {t: float(LED[t]["entries"][0]["hv"]) for t in ("A", "B")}
near(HV0_REAL["A"] / 1e14, 1.00918, 0.000005, "A HV_0 at R"); near(HV0_REAL["B"] / 1e13, 1.91735, 0.000005, "B HV_0 at R")
QSEC_R1 = {t: float(REC[t]["qnehvi_seconds"]) for t in ("A", "B")}
assert QSEC_R1 == {"A": 6.9, "B": 34.8}
assert REC["A"]["cross_arm_duplicates"]["total"] == 0 and REC["B"]["cross_arm_duplicates"]["total"] == 0
assert REC["A"]["fit_info"]["V1"]["fit_definition"] == "house" and REC["A"]["fit_info"]["E1"]["fit_definition"] == "v2"
assert REC["B"]["fit_info"]["R4"]["fit_definition"] == "house" and REC["B"]["fit_info"]["N4"]["fit_definition"] == "v2"
PROPOSED_AT = {t: REC[t]["proposed_at"] for t in ("A", "B")}
assert PROPOSED_AT == {"A": "2026-11-30T19:57:35+00:00", "B": "2026-11-30T22:00:08+00:00"}
CHECKS.append("round_records.json proposed_at: A 2026-11-30 19:57:35 UTC (14:57 EST), B 22:00:08 UTC (17:00 EST)")
text_has(ME / "qnehvi" / "s0" / "ROUND_LOG.md", "AMENDMENT 2026-11-30, PROVISIONAL")      # known inconsistency (§7 item 2)
text_has(ME / "qnehvi_B" / "s0" / "ROUND_LOG.md", "AMENDMENT 2026-11-30, PROVISIONAL")
CHECKS.append("both ROUND_LOG.md headers name the plan block 'AMENDMENT 2026-11-30' while ERCOT_BO_PLAN.md names it 'AMENDMENT 2026-12-01' (cited as an inconsistency)")

# r1 tables: analysis/methods_E/r1_table_E.py --json, run at build (no number typed in)
PY_BOTORCH = Path("/opt/anaconda3/envs/bogp-botorch/bin/python")
if not PY_BOTORCH.exists():
    raise RuntimeError("bogp-botorch python missing; r1_table_E.py cannot run")
R1 = {}
for t in ("A", "B"):
    out = HERE / f"r1_{ARM[t]}.json"
    subprocess.run([str(PY_BOTORCH), str(ME / "r1_table_E.py"), "--arm", ARM[t], "--seed", "0", "--round", "1", "--json", str(out)],
                   check=True, capture_output=True, text=True, cwd=str(E))
    R1[t] = jl(out)
    assert R1[t]["summary"]["wave"] == WAVE[t] and R1[t]["summary"]["q"] == 12 and len(R1[t]["rows"]) == 12
DM = {t: pd.read_csv(E / "waves" / WAVE[t] / "design_matrix.csv").set_index("index") for t in ("A", "B")}
PRED = {t: pd.read_csv(E / "waves" / WAVE[t] / "predictions.csv").set_index("index") for t in ("A", "B")}
MAN = {t: jl(E / "waves" / WAVE[t] / "manifest.json") for t in ("A", "B")}
for t in ("A", "B"):
    assert len(DM[t]) == 12 and len(PRED[t]) == 12 and MAN[t]["q"] == 12 and MAN[t]["n_train"] == 48
    for i, row in enumerate(R1[t]["rows"], 1):
        assert row["row"] == i
        np.testing.assert_allclose(row["u"], DM[t].loc[i, [f"u_{s}" for s in SITES]].to_numpy(float), atol=5e-5)
U = {t: DM[t][[f"u_{s}" for s in SITES]].to_numpy(float) for t in ("A", "B")}
MW = {t: DM[t][[f"mw_{s}" for s in SITES]].to_numpy(float) for t in ("A", "B")}
S1 = {t: R1[t]["summary"] for t in ("A", "B")}
NVERT = {t: int(S1[t]["exact_vertex_count"]) for t in ("A", "B")}
assert NVERT == {"A": 7, "B": 4}
for t in ("A", "B"):
    assert S1[t]["in_hull_count"] == 0 and S1[t]["cross_arm_duplicates"] == 0 and S1[t]["replicate_slots"] == [] and S1[t]["reopt_slots"] == []
GAIN = {t: float(S1[t]["predicted_hv_gain"]) for t in ("A", "B")}
GAIN_TAU = {t: float(S1[t]["predicted_hv_gain_over_tau_res"]) for t in ("A", "B")}
near(GAIN_TAU["A"], 98.7, 0.05, "A predicted HV gain / τ_res"); near(GAIN_TAU["B"], 8.1, 0.05, "B predicted HV gain / τ_res")
near(GAIN["A"] / 1e13, 4.41, 0.005, "A predicted HV gain (×1e13)"); near(GAIN["B"] / 1e12, 7.54, 0.005, "B predicted HV gain (×1e12)")
GAIN_PCT = {t: 100 * GAIN[t] / HV0_REAL[t] for t in ("A", "B")}
near(GAIN_PCT["A"], 44, 0.5, "A predicted gain as % of HV_0"); near(GAIN_PCT["B"], 39, 0.5, "B predicted gain as % of HV_0")
MINPAIR = {t: float(S1[t]["min_pairwise_distance_u"]) for t in ("A", "B")}
near(MINPAIR["A"], 0.070, 0.0005, "A min pairwise distance (u)"); near(MINPAIR["B"], 0.277, 0.0005, "B min pairwise distance (u)")
DSTART = {t: (float(S1[t]["min_distance_to_starts_u"]), float(S1[t]["max_distance_to_starts_u"])) for t in ("A", "B")}
near(DSTART["A"][0], 0.39, 0.005, "A min distance to the starts"); near(DSTART["A"][1], 0.82, 0.005, "A max distance to the starts")
near(DSTART["B"][0], 0.38, 0.005, "B min distance to the starts"); near(DSTART["B"][1], 0.94, 0.005, "B max distance to the starts")
# station facts recomputed from the design matrices
AT1 = {t: {s: int((U[t][:, k] >= 1 - 1e-9).sum()) for k, s in enumerate(SITES)} for t in ("A", "B")}
AT0 = {t: {s: int((U[t][:, k] <= 1e-9).sum()) for k, s in enumerate(SITES)} for t in ("A", "B")}
assert AT1["A"]["163"] == 12 and AT1["A"]["270"] == 10
assert AT0["B"]["140"] == 12 and AT1["B"]["274"] == 12 and AT1["B"]["163"] == 9
CHECKS.append("design_matrix.csv: A r1 has 163 at pmax 12/12, 270 at pmax 10/12; B r1 has 140 = 0 and 274 = pmax 12/12, 163 at pmax 9/12 "
              "(the plan AMENDMENT 2026-12-01 arm-B paragraph says '10 of 12 have 163 at pmax'; the design matrix gives 9 — the csv value is printed)")
XD = np.linalg.norm(U["B"][:, None, :] - U["A"][None, :, :], axis=-1)
NEAREST = np.unravel_index(XD.argmin(), XD.shape)
assert NEAREST == (11, 3)     # B row 12 ↔ A row 4 (0-based 11, 3)
NEAREST_D = near(XD.min(), 0.017, 0.0005, "nearest cross-arm pair B12 ↔ A4 (u)")
near(MW["B"][11, 2], 4.5, 0.05, "B row 12: site 146 at 4.5 MW (vs 0 in A row 4)")
# A "look first" rows (§7 item 6): rows 11 / 10 / 5 no-110 corners, row 1 near-corner (110 at 23.8 MW); E1 $9–23M below the lowest observed
E1_YMIN = float(cands.loc["E1", "y_min"]); N4_YMIN = float(cands.loc["N4", "y_min"])
near(E1_YMIN / 1e6, 8107.63, 0.005, "lowest observed E1 ($M; rts_criteria_E_candidates.csv y_min)")
near(N4_YMIN, 3777, 0, "lowest observed N4 (line-h; = the observed ideal)")
vertexA = np.all((U["A"] <= 1e-9) | (U["A"] >= 1 - 1e-9), axis=1)
for r_ in (11, 10, 5):
    assert vertexA[r_ - 1] and U["A"][r_ - 1, 0] == 0
assert (not vertexA[0]) and abs(MW["A"][0, 0] - 23.8) < 0.05
BELOW = {r_: (E1_YMIN - float(PRED["A"].loc[r_, "E1_pred_mean"])) / 1e6 for r_ in (11, 10, 5, 1)}
near(min(BELOW.values()), 9, 0.5, "A rows 11/10/5/1: smallest E1 shortfall below the lowest observed ($M)")
near(max(BELOW.values()), 23, 0.5, "A rows 11/10/5/1: largest E1 shortfall below the lowest observed ($M)")
assert list(U["A"][5]) == [0, 1, 0, 1, 1, 1]        # row 6 = the K1 knee 140+163+270+274
assert list(U["A"][3]) == [0, 0, 0, 1, 1, 1]        # row 4 = 163+270+274
E1SD_A = PRED["A"]["E1_pred_sd"]; V1SD_A = PRED["A"]["V1_pred_sd"]
assert E1SD_A.idxmin() == 4; near(E1SD_A.loc[4] / 1e6, 2.68, 0.005, "A row 4: tightest E1 band ($M)")
assert V1SD_A.idxmin() == 9 and V1SD_A.drop(9).idxmin() == 4
near(V1SD_A.loc[4] / 1e3, 53.2, 0.05, "A row 4 V1 sd (k MWh), second to row 9"); near(V1SD_A.loc[9] / 1e3, 52.5, 0.05, "A row 9 V1 sd (k MWh)")
# B "look first": rows 2 / 8 N4 predicted 1.6–2.0 sd below the observed ideal; row 9 interior with the smallest R4 sd; row 3 = B's K2 knee
N4Z = {r_: (N4_YMIN - float(PRED["B"].loc[r_, "N4_pred_mean"])) / float(PRED["B"].loc[r_, "N4_pred_sd"]) for r_ in (2, 8)}
near(min(N4Z.values()), 1.6, 0.05, "B rows 2/8: N4 predicted below the observed ideal, smallest (sd units)")
near(max(N4Z.values()), 2.0, 0.05, "B rows 2/8: largest (sd units)")
assert PRED["B"]["R4_pred_sd"].idxmin() == 9 and not np.all((U["B"][8] <= 1e-9) | (U["B"][8] >= 1 - 1e-9))
assert list(U["B"][2]) == [1, 0, 0, 1, 1, 1]        # row 3 = B's M-general K2 knee 110+163+270+274
CHECKS.append("B row 3 = 110+163+270+274 at pmax (B's K2 knee, compare_AB_tables.md); row 9 interior with the smallest R4 sd")
# submission record: SUBMITTED markers (JIDs) + the bot commits' git times
SUB = {t: (E / "waves" / WAVE[t] / "SUBMITTED").read_text().strip() for t in ("A", "B")}
assert SUB["A"] == "wave=methods_E_qnehvi_s0_r1 array=1845252 collector=1845253"
assert SUB["B"] == "wave=methods_E_qnehviB_s0_r1 array=1845459 collector=1845460"
CHECKS.append("SUBMITTED markers: A array 1845252 / collector 1845253; B array 1845459 / collector 1845460")
JID = {"A": ("1845252", "1845253"), "B": ("1845459", "1845460")}
GITLOG = [tuple(l_.split("|", 2)) for l_ in git("log", "--format=%h|%ci|%s", "c1b1dd3..c98e8e1").splitlines()]
assert len(GITLOG) == 19 and GITLOG[0][0] == "c98e8e1" and GITLOG[-1][0] == "240fc95"
for sha in ("009f8af", "3160241", "abda3c5", "9dfae7e", "b2479f3", "dbc0858", "7bfd551", "2363c87", "cce8a92", "240fc95"):
    assert any(h == sha for h, _, _ in GITLOG), sha
CHECKS.append("git log c1b1dd3..c98e8e1: 19 commits incl. 009f8af, 3160241, abda3c5, 9dfae7e, b2479f3 and the bot commits dbc0858 / 7bfd551")
BOT = {h: when for h, when, s in GITLOG if s.startswith("ercot-bot: methods_E SUBMITTED markers")}
assert BOT["dbc0858"].startswith("2026-11-30 16:15") and BOT["7bfd551"].startswith("2026-11-30 17:07")
SUBMIT_TIME = {"A": "16:15 EST 11-30", "B": "17:07 EST 11-30"}
CHECKS.append("bot commit times (git %ci, -0500): dbc0858 16:15:43 (arm A SUBMITTED), 7bfd551 17:07:41 (arm B SUBMITTED)")
# plan AMENDMENT 2026-12-01 (D1–D11) and the 72 PROGRESS record
AMEND_START = "## AMENDMENT 2026-12-01 (PROVISIONAL — Kay's 11-30 overnight instruction; PI to ratify): first real round (prompt 72; appendable, §10)"
text_has(PLAN, AMEND_START, "| D11 |", "| D1 | E-D7 = 48 (n* = 48, mixed fit as committed: V1 house fallback, E1 v2)",
         "per round per track 12 × 21 = **252 core-h (fast node)** / 12 × 44.6 ≈ **535 core-h (slow node)**",
         "predicted HV gain (posterior means added at R) 7.54e12 = **8.1 τ_res** (A: 98.7 τ_res — the two rulers are in different HV units and are not comparable across arms)",
         "**D7 cross-arm duplicate report (vs `waves/methods_E_qnehvi_s0_r1`): 0 exact duplicates (1e-10 in u)** — nearest cross-arm pair B row 12 ↔ A row 4 at 0.017 u",
         "NO out-of-sample-calibrated fit exists for R4",
         "The first real round is run before the PI has ratified D1–D11")
AMEND_TEXT = PLAN.read_text().split(AMEND_START, 1)[1]
AMEND_TEXT = AMEND_START + AMEND_TEXT.split("\n## ", 1)[0]      # verbatim block (Appendix C)
text_has(EPROG, "Tests 89 green (methods_E + emulator + rts_rule_E)", "PHASE 2a.1 (machinery-review BLOCKER)",
         "`submit_state_E` array qsub carries `-o waves/<wave> -j y`",
         "Python `repo_lock` via `git rev-parse --git-dir` (same flock file as the shell scripts)",
         "Item 9 stale text: README (M general, lanes from config",
         "`dry_round_E.py` aligned (\"sets differ\", n0 + q − 1, D4 / D9 / D10 report lines) — not re-run (25 min",
         "Tests: 54 -> 64 green", "Tests 66 green")
N_TESTS = 89     # PROGRESS.md (prompt 72 phase 2b): "Tests 89 green"; cited, not re-run at build (prompt 73 §7 item 8)
# 13-item checklist (EMULATOR_BO.md §8) status after 72 — Appendix B
text_has(P["emumd"], "## 8. What remains before a real launch (pre-launch checklist, 55 Part B)",
         "13. CRC: `acquire_E_job.sh --check-env`, `GAP_DECISION.json` present, `submit_ready_E.sh --dry-run`, then one lane first.")
CHK13 = [
    ("1", "Zero-site fix + real-loader ingest test", "DONE", "b2b2142 (66); ingest test on a fake __ALL__ wave (72 phase 1)"),
    ("2", "Duplicate rule; idempotent grade; commit before propose", "DONE (PROV.)", "D4 radius 0.05 u, re-optimise once; grade refuses a graded round"),
    ("3", "Fit v2 in qnehvi_E per fit_definition; convergence flag", "DONE", "36b74b7 hook (66 §A.6); fit_info per round record"),
    ("4", "New committed_configs.json under fit v2; dry run rerun", "DONE", "240bde1 (54 v2); 66 committed block"),
    ("5", "E-D7 decided in committed_configs.json", "DONE (PROV.)", "D1: E-D7_decided = 48 in both configs (Kay 11-30; PI to ratify)"),
    ("6", "E-D5 amendment appended; README wording", "DONE (PROV.)", "AMENDMENT 2026-12-01 E-D5 line; README (72 phase 1)"),
    ("7", "arms_E.json complete (part B; R3 / N3 / N1_off wired)", "DONE (PROV.)", "part B, q 12; D9 round flags via pool_row (72 phase 1 / 2a)"),
    ("8", "τ_res written into the ledger", "DONE", "D8: ledger tau_res A 4.474e11, B 9.327e11"),
    ("9", "Stale README / runbook text (M = 4, 'pairwise distinct')", "DONE", "72 phase 1 item 9 (README, runbook, submit_ready_E.sh)"),
    ("10", "dry_round_E.py aligned; tests for the c7576a6 branches", "DONE (not re-run)", "72 phase 1: aligned, not re-run (25 min); refusal tests"),
    ("11", "Real-loader ingest test on a fake __ALL__ wave", "DONE", "test_real_loader_ingest_fake_all_wave_from_one_n0_run PASS"),
    ("12", "Kay's decision on cross-lane duplicate runs", "DONE (DEFERRED)", "D7: both arms run in full, duplicates reported (0 found); one lane per arm (D2)"),
    ("13", "CRC: --check-env, GAP_DECISION.json, --dry-run, one lane first", "DONE", "check-env PASS; dry-run = array + collector; one lane per arm (D2)"),
]
assert len(CHK13) == 13 and all(c[2].startswith("DONE") for c in CHK13)
text_has(EPROG, "`init-all --arm qnehvi` locally: every Part B assert + the pre-flight", "D7 (deferred per §7 items 2 / 12)")

# =============================================================================
# External: admin PROGRESS (reviewer statements, submission record), prompts' review sections, prompt 73 §5 / §7
# =============================================================================
text_has(APROG,
         "track B = (E1, R4, N4), M = 3, PROVISIONAL by majority (stats ACCEPT WITH NOTES · audience ACCEPT WITH NOTES · power systems REJECT → (V1, E1, R4))",
         "**q DECIDED = 12 on both tracks** (70 acceptance: BO stats ACCEPT WITH NOTES q = 12 · budget/exec ACCEPT WITH NOTES q = 12)",
         "**71 ACCEPTED ×2 (stats · audience, both WITH NOTES):**",
         "**72 arm A r1 reviewed: BO stats GO**",
         "**Machinery review NO-GO → one BLOCKER**: array qsub has no `-o`",
         "BO review of B's r1 GO (batch lives on the N4-vs-E1 face 140 = 0 / 274 = 1",
         "array 1845252 (12 tasks, all started 16:15:41 on d12chas350/348 + d32cepyc128, 4 slots each) + collector 1845253 (hqw, held on the array",
         "Array 1845459 (12 tasks, all started on d32cepyc127) + collector 1845460 (hqw)",
         "check-env PASS; dry-run showed exactly array + collector",
         "**HANDOFF (strategy session hit its usage limit",
         "71 executor was rate-limited once more and resumed",
         "**HANDOFF 2 (usage limit hit again):**",
         "reviewers read the memo's own evidence as favouring B′ over B",
         "The deck (73) uses git/qstat times. The plan block is named \"AMENDMENT 2026-12-01\".")
text_has(PROMPT[69], "## 6. v1 → v1.1 (2026-11-30, reviews: GP/statistics · ERCOT power systems · exec-feasibility")
text_has(PROMPT[70], "## 9. v1 → v1.1 (2026-11-30, reviews: BO statistics · audience (Kay) · CRC/exec")
text_has(PROMPT[71], "## 8. v1 → v1.1 (2026-11-30, review: execution feasibility", "## 9. v1 → v1.1 continued (2026-11-30, review: GP/BO statistics")
text_has(PROMPT[72], "## 7. v1 → v1.1 (2026-11-30, review: CRC / SGE execution", "(BO-machinery review)")
text_has(PROMPT[73], "68: 0 pre / strategy look; 69: 3 pre + 3 acceptance; 70: 3 + 2; 71: 2 + 2; 72: 2 pre + 1 proposal review per arm + 1 machinery review",
         "Landing window: tonight's actual = 21:30–05:00 EST (first A run landed ≈ 20:55 EST, ≈ 4 h 40 min after the 16:15 start (strategy poll; an earlier draft said 21:55 — a UTC/EST slip))",
         "the random-vertex SHARE band (min–max over the vertex baseline) is A 0.60–0.82, B 0.39–0.62, B′ 0.50–0.68",
         "\"29 candidate outputs\" → \"all 29 pool ids (landing_R.json)\"",
         "Rule (iii) \"R4 refit at n = 60 passes (iv)\" is a manual step",
         "\"≥ 10/12 in band\" = the Binomial(12, 0.95) 5–95 % band and is the strategy's stricter reading; the ledger's live gate is C2 cov95 ≤ 7")
LANDING_WINDOW = "21:30–05:00 EST"      # prompt 73 §7 item 3 (fact-check; CRC qstat); not a repo file
import datetime as _dt
_t0 = _dt.datetime.strptime(BOT["dbc0858"][:19], "%Y-%m-%d %H:%M:%S")
FIRST_LANDED = (_t0 + _dt.timedelta(hours=4, minutes=40)).strftime("%H:%M")
assert FIRST_LANDED == "20:55", FIRST_LANDED
CHECKS.append("first A run landed ≈ 20:55 EST = bot commit 16:15:43 (git) + 4 h 40 min (prompt 73 §7 duration; strategy-session poll); the earlier '21:55' was a UTC/EST slip")
CHECKS.append("CRC allocation remaining: no repo or admin file states it (grep 'allocation' in ERCOT_BO_PLAN.md, PROGRESS.md, BATCH_SIZE_E.md, admin PROGRESS.md) → printed 'not in files'")
PARETO_EMU = {t: int(round(48 * per(t, "pareto_fraction_48_starts_true_f"))) for t in ("A", "B", "Balt")}
assert PARETO_EMU == {"A": 9, "B": 20, "Balt": 17}
CHECKS.append("Pareto counts of the 48 starts: observed y (rts_criteria_E_trackAB.csv) A 9 / B 21 / B′ 16; emulator-truth f (compare_AB.csv pareto_fraction_48_starts_true_f × 48) 9 / 20 / 17")
LOOZ_INIT = {"V1": float(REC["A"]["loo_rms_z"]["V1"]), "R4": float(REC["B"]["loo_rms_z"]["R4"])}
near(LOOZ_INIT["V1"], 0.65, 0.005, "init-time LOO rms z V1 (round_records; the plan text quotes 0.65; the committed csv prints 0.67)")
near(LOOZ_INIT["R4"], 0.99, 0.005, "init-time LOO rms z R4 (round_records; plan text 0.99; committed csv 1.01)")
near(GPROW[("V1", "house")]["cvz"], 0.698, 0.0005, "V1 house CV6 rms z printed with 3 decimals (0.698: under the 0.7 bar → criterion (iv) fail)")
assert MAN["B"]["created_at"].startswith("2026-11-30T22:00") and any(h == "cce8a92" and when.startswith("2026-11-30 17:01") for h, when, _ in GITLOG)
CHECKS.append("arm B init date: plan text says 'local, 2026-12-01'; round_records proposed_at 2026-11-30T22:00:08Z (17:00 EST), commit cce8a92 17:01 −0500 — a date-label inconsistency like the ROUND_LOG headers")
REVIEWS = {   # per prompt: pre-execution reviews, acceptance reviews, verdicts (sources: the prompts' review sections; admin PROGRESS)
    "68": ("0 (strategy look)", "—", "integrated (tx123 c1b1dd3 → 240fc95 as deck 67 v1.2)"),
    "69": ("3: GP/statistics · ERCOT power systems · exec-feasibility", "3 votes",
           "statistics ACCEPT WITH NOTES · audience ACCEPT WITH NOTES · power systems REJECT → (V1, E1, R4); majority keeps B PROVISIONAL"),
    "70": ("3: BO statistics · audience (Kay) · CRC/exec", "2",
           "BO statistics ACCEPT WITH NOTES, q = 12 · budget / execution ACCEPT WITH NOTES, q = 12 (executor's first pick 16)"),
    "71": ("2: execution feasibility · GP/BO statistics", "2",
           "statistics · audience, both ACCEPT WITH NOTES; off-diagonal shares inside the random-vertex band; R4 FLAGGED not unseated; memo's evidence favours B′"),
    "72": ("2: CRC / SGE execution · BO machinery", "1 proposal review per arm + 1 machinery review",
           "arm A r1: BO stats GO; machinery NO-GO → one BLOCKER (array -o / -j y), fixed before submission (2dc012e); arm B r1: BO review GO"),
}


# =============================================================================
# v1.2 / v1.3 — landed results, per arm (generic; the arm-B numbers quoted by the strategy session are asserted when t == "B")
# =============================================================================
import datetime as _dt2
from zoneinfo import ZoneInfo as _ZI

WAVE2 = {"A": "methods_E_qnehvi_s0_r2", "B": "methods_E_qnehviB_s0_r2"}
YMIN = {o: float(cands.loc[o, "y_min"]) for o in ("V1", "E1", "R4", "N4")}      # start ideals (min over the 48)


def _arm_state(t):
    collected = (E / "extracts" / WAVE[t] / "COLLECTED").exists()
    graded = any(e_.get("round") == 1 for e_ in LED[t]["entries"])
    return collected, graded


STATE = {t: _arm_state(t) for t in ("A", "B")}
CHECKS.append(f"arm state from the files: A COLLECTED {STATE['A'][0]} / graded {STATE['A'][1]}; B COLLECTED {STATE['B'][0]} / graded {STATE['B'][1]}")
_TIP_LOG = [tuple(l_.split("|", 2)) for l_ in git("log", "--format=%h|%ci|%s", "-60", "ercot/tx123").splitlines()]


def landed_facts(t):
    L = {}
    objs = LED[t]["objectives"]
    e1 = [e_ for e_ in LED[t]["entries"] if e_.get("round") == 1][0]
    assert e1["decision"].startswith("graded") and LED[t]["halt"] is None
    assert e1["violations"] == [] and e1["suspects"] == [] and e1["n_outside_ref"] == 0 and e1["r2_flag"] is False
    assert all(e1["flags"][k_] is False for k_ in ("R3", "N3", "N1_off"))
    L["n"] = int(e1["n"]); assert L["n"] == 48 + 12
    L["hv"] = float(e1["hv"]); L["gain"] = float(e1["gain"]); L["gain_tau"] = float(e1["gain_tau_res"])
    L["gain_frac"] = L["gain"] / GAIN[t]
    near(L["hv"] - HV0_REAL[t], L["gain"], 1e3, f"{t} ledger: hv(r1) − hv(r0) == gain")
    L["C2"] = bool(e1["C2_review"]); L["C3"] = bool(e1["C3_review"])
    rec = REC[t]
    assert rec["decision"].startswith("graded")
    CAL = rec["calibration"]; REAL = np.asarray(rec["realized"], float)
    assert REAL.shape == (12, len(objs))
    PM = np.column_stack([PRED[t][f"{o}_pred_mean"].to_numpy(float) for o in objs])
    PS = np.column_stack([PRED[t][f"{o}_pred_sd"].to_numpy(float) for o in objs])
    Z = (REAL - PM) / PS
    L.update(CAL=CAL, REAL=REAL, Z=Z, PM=PM, objs=objs)
    fired = []
    for j, o in enumerate(objs):
        near(np.sqrt(np.mean(Z[:, j] ** 2)), CAL[o]["rms_z"], 0.0051, f"{t} r1 {o} rms z recomputed from predictions.csv + realized == ledger calibration")
        near(np.mean(Z[:, j]), CAL[o]["mean_z"], 0.0015, f"{t} r1 {o} mean z recomputed == ledger")
        near(int((np.abs(Z[:, j]) <= 1.96).sum()), CAL[o]["cov95"], 0, f"{t} r1 {o} cov95 (|z| ≤ 1.96) recomputed == ledger")
        near(int((np.abs(Z[:, j]) > 3).sum()), CAL[o]["n_abs_z_gt3"], 0, f"{t} r1 {o} n |z| > 3 recomputed == ledger")
        assert CAL[o]["C2_at"] == C2_12 and CAL[o]["C3_at"] == C3_12 and CAL[o]["q"] == 12
        if CAL[o]["cov95"] <= C2_12:
            fired.append(o)
    assert (len(fired) > 0) == L["C2"], (fired, L["C2"])
    assert any(CAL[o]["n_abs_z_gt3"] >= C3_12 for o in objs) == L["C3"]
    L["C2_on"] = fired
    CHECKS.append(f"{t} r1: C2 REVIEW fired on {fired or 'no objective'} (cov95 ≤ {C2_12}); C3 {'fired' if L['C3'] else 'not reached'}")
    L["best"] = {}
    for j, o in enumerate(objs):      # new bests vs the start ideal (min over the 48; all objectives are minimised)
        i_ = int(REAL[:, j].argmin()); v_ = float(REAL[i_, j])
        L["best"][o] = (i_ + 1, v_, YMIN[o] - v_) if v_ < YMIN[o] else None
    wc = pd.read_csv(E / "extracts" / WAVE[t] / "wallclock.csv"); assert len(wc) == 12
    L["wall_h"] = (float(wc["wall_s"].min() / 3600), float(wc["wall_s"].max() / 3600))
    _ny = _ZI("America/New_York")
    L["start_est"] = _dt2.datetime.fromtimestamp(int(wc["start_epoch"].min()), _ny).strftime("%H:%M")
    L["end_est"] = _dt2.datetime.fromtimestamp(int(wc["end_epoch"].max()), _ny).strftime("%H:%M")
    _coll = [(h, w) for h, w, s_ in _TIP_LOG if f"{WAVE[t]} extracts" in s_]
    _grd = [(h, w) for h, w, s_ in _TIP_LOG if f"{ARM[t]} s0 r1 graded" in s_]
    assert _coll and _grd, (t, _coll, _grd)
    L["collected_sha"], L["collected_at"] = _coll[-1][0], _coll[-1][1]
    L["graded_sha"], L["graded_at"] = _grd[-1][0], _grd[-1][1]
    L["collected_est"] = L["collected_at"][11:16]; L["graded_est"] = L["graded_at"][11:16]
    CHECKS.append(f"{t} r1 landed: COLLECTED bot commit {L['collected_sha']} at {L['collected_at']}; graded + r2 proposed {L['graded_sha']} at {L['graded_at']} (git %ci); "
                  f"tasks {L['start_est']}–{L['end_est']} EST, {L['wall_h'][0]:.2f}–{L['wall_h'][1]:.2f} h (wallclock.csv)")
    R2 = jl(ME / ARM[t] / "s0" / "round_records.json")["2"]
    assert R2["decision"] == "proposed (HOLD_FOR_KAY)" and R2["n_train"] == 60 and R2["wave"] == WAVE2[t]
    assert (ME / ARM[t] / "s0" / "HOLD_FOR_KAY_r2.md").exists() and (E / "waves" / WAVE2[t] / "HOLD_FOR_KAY").exists()
    L["r2"] = R2
    L["r2_dm"] = pd.read_csv(E / "waves" / WAVE2[t] / "design_matrix.csv").set_index("index")
    L["r2_pred"] = pd.read_csv(E / "waves" / WAVE2[t] / "predictions.csv").set_index("index")
    assert len(L["r2_dm"]) == 12 and len(L["r2_pred"]) == 12
    L["r2_u"] = np.asarray(R2["designs_u"], float); assert L["r2_u"].shape == (12, 6)
    L["r2_vertex"] = int(np.all((L["r2_u"] <= 1e-9) | (L["r2_u"] >= 1 - 1e-9), axis=1).sum())
    _log2 = (ME / ARM[t] / "s0" / "ROUND_LOG.md").read_text().split("<!-- BEGIN r2 -->", 1)[1]
    _inc = [l_ for l_ in _log2.splitlines() if l_.startswith("    | ") and not l_.startswith("    | key")]   # every incumbent row (header skipped by name)
    L["front_keys"] = [l_.split("|")[1].strip() for l_ in _inc]; L["front_n"] = len(_inc)
    L["r1_in_r2_nd"] = sum(1 for k_ in L["front_keys"] if k_.startswith(WAVE[t] + ":"))
    text_has(ME / ARM[t] / "s0" / "HOLD_FOR_KAY_r2.md", f"round 2 ({WAVE2[t]}) is proposed.")
    CHECKS.append(f"{t} r2 proposal: 12 designs, {L['r2_vertex']} exact vertices, n_train 60, HELD (HOLD_FOR_KAY_r2.md + wave marker present); "
                  f"{L['r1_in_r2_nd']} of 12 r1 designs in the r2 non-dominated incumbent set")
    return L


LAND = {t: landed_facts(t) for t in ("A", "B") if STATE[t] == (True, True)}
BL = LAND.get("B"); AL = LAND.get("A")
A_PENDING = STATE["A"] == (False, False)
if A_PENDING:
    CHECKS.append("arm A: no extracts/methods_E_qnehvi_s0_r1 and only the round-0 ledger entry at this data state → pending (the strategy poll's '6 of 12 landed at 22:30 EST' is not a file and is not printed)")
if BL is not None:
    # the arm-B numbers the strategy session quoted (v1.2 message), asserted
    CAL, REAL, ZB = BL["CAL"], BL["REAL"], BL["Z"]
    near(BL["gain"] / 1e12, 5.91, 0.005, "B r1 realized HV gain (×1e12; ledger)"); near(BL["gain_tau"], 6.33, 0.005, "B r1 realized gain / τ_res (ledger)")
    near(BL["gain_frac"], 0.78, 0.005, "B r1 realized / predicted HV gain"); near(BL["n"], 60, 0, "B after r1: n = 60")
    assert REC["B"]["graded_at"] == "2026-12-01T03:21:38+00:00"
    near(CAL["E1"]["rms_z"], 0.99, 0.005, "B r1 E1 rms z"); near(CAL["E1"]["mean_z"], -0.30, 0.005, "B r1 E1 mean z"); near(CAL["E1"]["cov95"], 11, 0, "B r1 E1 cov95 of 12")
    near(CAL["R4"]["rms_z"], 1.48, 0.005, "B r1 R4 rms z"); near(CAL["R4"]["mean_z"], 0.75, 0.005, "B r1 R4 mean z"); near(CAL["R4"]["cov95"], 10, 0, "B r1 R4 cov95 of 12")
    near(CAL["N4"]["rms_z"], 1.90, 0.0051, "B r1 N4 rms z"); near(CAL["N4"]["mean_z"], 0.90, 0.005, "B r1 N4 mean z"); near(CAL["N4"]["cov95"], 7, 0, "B r1 N4 cov95 of 12 (= C2 threshold 7 → C2 REVIEW)")
    assert BL["C2_on"] == ["N4"] and not BL["C3"]
    near(ZB[1, 2], 1.28, 0.005, "B row 2 N4 z"); near(REAL[1, 2], 3754, 0, "B row 2 N4 observed")
    near(ZB[7, 2], -1.63, 0.005, "B row 8 N4 z"); near(REAL[7, 2], 3523, 0, "B row 8 N4 observed = new best N4")
    near(ZB[8, 1], 0.55, 0.005, "B row 9 R4 z"); near(REAL[8, 1], 14758, 0, "B row 9 R4 observed")
    near(REAL[2, 0] / 1e6, 8136.3, 0.05, "B row 3 E1 observed ($M)"); near(REAL[2, 1], 14746, 0, "B row 3 R4 observed"); near(REAL[2, 2], 3999, 0, "B row 3 N4 observed")
    near(ZB[11, 0], -1.99, 0.005, "B row 12 E1 z"); near(ZB[11, 1], 1.14, 0.005, "B row 12 R4 z"); near(ZB[11, 2], 2.42, 0.005, "B row 12 N4 z")
    near(REAL[5, 0] / 1e6, 8094.5, 0.05, "B row 6 E1 observed = new best E1 ($M)"); near(ZB[5, 1], 3.02, 0.005, "B row 6 R4 z")
    near(ZB[3, 1], 2.79, 0.005, "B row 4 R4 z"); near(ZB[3, 2], 3.10, 0.005, "B row 4 N4 z")
    assert BL["best"]["E1"][0] == 6 and BL["best"]["N4"][0] == 8 and BL["best"]["R4"] is None
    BL["best_E1_row"], BL["best_E1"], BL["E1_below_ideal_M"] = 6, BL["best"]["E1"][1], near(BL["best"]["E1"][2] / 1e6, 13, 0.5, "new best E1 below the start ideal 8107.63 ($M)")
    BL["best_N4_row"], BL["best_N4"], BL["N4_below_ideal"] = 8, BL["best"]["N4"][1], near(BL["best"]["N4"][2], 254, 0, "new best N4 below the start ideal 3777 (line-h)")
    CHECKS.append("B r1: no new best R4 (min realized 14,698 ≥ start min 14,684)")
    near(BL["wall_h"][0], 4.62, 0.005, "B r1 wall h min"); near(BL["wall_h"][1], 4.91, 0.005, "B r1 wall h max")
    assert BL["start_est"] == "17:08" and BL["end_est"] == "22:02" and BL["collected_est"] == "22:20" and BL["collected_sha"] == "af914e2" and BL["graded_sha"] == "c464859"
    near(BL["r2"]["qnehvi_seconds"], 41.7, 0.05, "B r2 qNEHVI seconds")
    near(BL["r2"]["fit_info"]["N4"]["noise_over_sigma_c"], 0.87, 0.005, "B r2 refit N4 noise / σ_c (was 0.49 at r1)")
    near(BL["r2"]["fit_info"]["E1"]["noise_over_sigma_c"], 0.62, 0.005, "B r2 refit E1 noise / σ_c")
    near(REC["B"]["fit_info"]["N4"]["noise_over_sigma_c"], 0.49, 0.005, "B r1 N4 fit noise / σ_c = 0.49 (the band that was too narrow)")
    text_has(ME / "qnehvi_B" / "s0" / "HOLD_FOR_KAY_r2.md", "round 1 is graded (ROUND_LOG.md r1: HV gain, tau ratios, C2/C3, guardrail flags, calibration table, incumbents)")

    # BO reviewer's reading of B's r1 (strategy message "BO review of arm B r1, 11-30"): the checkable numbers, recomputed here.
    def near_soft(value, expected, tol, what):
        v = float(value)
        if abs(v - float(expected)) <= tol:
            CHECKS.append(f"{what}: {v:.4g} ≈ reviewer {expected} (± {tol})")
        else:
            CHECKS.append(f"{what}: files give {v:.4g}; the reviewer wrote {expected} — the file value is printed")
            WARNINGS.append(f"BO-reviewer number not reproduced: {what}: files {v:.4g} vs reviewer {expected}")
        return v
    _u110_0 = [i for i in range(12) if U["B"][i, 0] <= 1e-9]; _u110_1 = [i for i in range(12) if U["B"][i, 0] >= 1 - 1e-9]
    BL["z_N4_u110_0"] = near_soft(float(np.mean(ZB[_u110_0, 2])), 1.9, 0.05, f"B r1: mean N4 z over the {len(_u110_0)} u_110 = 0 rows (reviewer: +1.9)")
    BL["z_N4_u110_1"] = near_soft(float(np.mean(ZB[_u110_1, 2])), 0.0, 0.2, f"B r1: mean N4 z over the {len(_u110_1)} u_110 = 1 rows (reviewer: ≈ 0)")
    assert len(_u110_0) == 5 and len(_u110_1) == 6
    near_soft(REAL[5, 1] - BL["PM"][5, 1], 327, 0.5, "B row 6: R4 observed − predicted = +327 on/offs (reviewer)"); near_soft(float(DM["B"].loc[6, "pem_mw"]), 996, 0.5, "B row 6 = the lowest-MW design, 996 MW")
    _other = [i for i in range(12) if i not in (3, 5)]
    BL["r4_rms_other"] = near_soft(float(np.sqrt(np.mean(ZB[_other, 1] ** 2))), 0.95, 0.005, "B r1 R4 rms z over the ten rows other than 4 and 6 (reviewer: 0.95)")
    _lsv = [float(gpB.loc[("N4", "v2")][f"ls_u_{s_}"]) for s_ in SITES]
    near_soft(min(_lsv[:4]), 5.3, 0.05, "N4 v2 lengthscales on 110/140/146/163: min (reviewer 5.3–7.4 u)"); near_soft(max(_lsv[:4]), 7.4, 0.05, "N4 v2 lengthscales on 110/140/146/163: max")
    near_soft(BL["r1_in_r2_nd"], 12, 0, "all 12 r1 designs are in the r2 non-dominated incumbent set (ROUND_LOG r2 table; reviewer)")
    _n0 = pd.read_csv(E / "waves" / "n0_E" / "design_matrix.csv")
    _n0 = _n0[_n0["sobol_index"].notna()].sort_values("sobol_index").head(48)
    BL["starts_low_110_140"] = int(((_n0["u_110"] < 0.2) & (_n0["u_140"] < 0.2)).sum())
    near_soft(BL["starts_low_110_140"], 2, 0, "n0_E starts with u_110 < 0.2 and u_140 < 0.2 (reviewer: 2 of 48)")

if AL is not None:
    # arm A round 1: the strategy session's numbers (v1.3 message), asserted; the file values are printed where they differ
    CALA, REALA, ZA = AL["CAL"], AL["REAL"], AL["Z"]
    near(AL["gain"] / 1e13, 4.567, 0.0005, "A r1 realized HV gain (×1e13; ledger)"); near(AL["gain_tau"], 102, 0.5, "A r1 realized gain / τ_res (ledger)")
    near(AL["hv"] / 1e14, 1.4659, 0.00005, "A cumulative HV after r1 (ledger)"); near(AL["n"], 60, 0, "A after r1: n = 60")
    near(AL["gain_frac"], 1.03, 0.005, "A r1 realized / predicted HV gain (ledger gain / r1_table predicted gain; = 102.07 / 98.7 τ_res → 103 %)")
    XG = {"note": "pooled cross-grade of the 24 r1 runs (strategy session, pool_row on extracts, 12-01; not a repo file)",
          "V1E1": (10, 8), "E1R4N4": (10, 10), "V1E1R4": (10, 10), "lowest_V1_TWh": 1.2936, "lowest_V1_run": "B8"}
    CHECKS.append("pooled cross-grade of the 24 r1 runs: NOT a repo file (strategy-session computation 'pool_row on extracts, 12-01'); printed with that citation; "
                  "consistency check: B row 8's V1 is not in B's ledger (M = 3), so the 1.2936 TWh is not re-derived here")
    assert not AL["C2"] and not AL["C3"] and AL["C2_on"] == []
    near(CALA["V1"]["cov95"], 9, 0, "A r1 V1 cov95 of 12"); near(CALA["V1"]["rms_z"], 1.71, 0.005, "A r1 V1 rms z"); near(CALA["V1"]["mean_z"], 1.04, 0.0051, "A r1 V1 mean z"); near(CALA["V1"]["n_abs_z_gt3"], 2, 0, "A r1 V1: two rows |z| > 3")
    near(CALA["E1"]["cov95"], 10, 0, "A r1 E1 cov95 of 12"); near(CALA["E1"]["rms_z"], 1.49, 0.005, "A r1 E1 rms z"); near(CALA["E1"]["mean_z"], -0.23, 0.005, "A r1 E1 mean z"); near(CALA["E1"]["n_abs_z_gt3"], 0, 0, "A r1 E1: no |z| > 3")
    near(ZA[0, 0], 3.16, 0.005, "A row 1 V1 z"); near(ZA[10, 0], 3.13, 0.005, "A row 11 V1 z"); near(ZA[6, 1], 2.65, 0.005, "A row 7 E1 z"); near(ZA[3, 1], -2.28, 0.005, "A row 4 E1 z")
    assert U["A"][0, 5] == 0 and U["A"][10, 5] == 0 and U["A"][0, 3] == 1 and U["A"][10, 3] == 1 and U["A"][0, 4] == 1 and U["A"][10, 4] == 1
    CHECKS.append("A rows 1 and 11 (|z| > 3 on V1) are 163+270 designs with 274 = 0 (design_matrix.csv); observed curtailment above the prediction")
    assert AL["best"]["V1"][0] == 7 and AL["best"]["E1"][0] == 11
    near(AL["best"]["V1"][1] / 1e6, 1.3247, 0.00005, "A new best V1 (TWh; row 7)"); near(AL["best"]["V1"][2] / 1e3, 84, 0.5, "A new best V1 below the start best 1.4091 TWh (GWh)")
    near(AL["best"]["E1"][1] / 1e6, 8082.1, 0.05, "A new best E1 ($M; row 11)"); near(AL["best"]["E1"][2] / 1e6, 25.5, 0.05, "A new best E1 below the start best 8107.6 ($M)")
    near((BL["best"]["E1"][1] - AL["best"]["E1"][1]) / 1e6, 12.4, 0.05, "A's best E1 is $12.4M below arm B's r1 best 8094.5")
    near(float(DM["A"].loc[7, "pem_mw"]), 2044, 0.5, "A row 7 = 2,044 MW"); near(float(DM["A"].loc[11, "pem_mw"]), 764, 0.5, "A row 11 = 764 MW")
    near(AL["r2"]["loo_rms_z"]["V1"], 0.69, 0.005, "A r2 refit LOO rms z V1"); near(AL["r2"]["loo_rms_z"]["E1"], 1.04, 0.005, "A r2 refit LOO rms z E1")
    near(AL["r2"]["noise_raw"]["V1"] / 1e3, 19.4, 0.05, "A r2 refit V1 noise (k MWh; was 17.4k)"); near(REC["A"]["noise_raw"]["V1"] / 1e3, 17.4, 0.05, "A r1 V1 noise (k MWh)")
    near(AL["r2"]["noise_raw"]["E1"] / 1e3, 226, 0.5, "A r2 refit E1 noise (k$; was 191k)"); near(REC["A"]["noise_raw"]["E1"] / 1e3, 191, 0.5, "A r1 E1 noise (k$)")
    assert AL["r2"]["cross_arm_duplicates"]["total"] == 0
    near(AL["wall_h"][0], 4.65, 0.005, "A r1 wall h min"); near(AL["wall_h"][1], 10.54, 0.005, "A r1 wall h max (slow group)")
    assert AL["start_est"] == "16:15" and AL["end_est"] == "02:47" and AL["collected_sha"] == "bee81ff" and AL["graded_sha"] == "7d45cf3"
    assert AL["collected_at"].startswith("2026-12-01 03:06") and AL["graded_at"].startswith("2026-12-01 05:01")
    CHECKS.append("A r1 landing: last task ended 02:47 EST (07:47Z); COLLECTED bot commit bee81ff 03:06 EST (08:06Z); graded + r2 proposed 7d45cf3 05:01 EST (10:01Z) — "
                  "the strategy note's 'COLLECTED 10:00Z' is the grading time")
    _logA2 = (ME / "qnehvi" / "s0" / "ROUND_LOG.md").read_text().split("<!-- BEGIN r2 -->", 1)[1]
    _incA = [l_ for l_ in _logA2.splitlines() if l_.startswith("    | ") and not l_.startswith("    | key")]
    assert [l_.split("|")[1].strip() for l_ in _incA] == AL["front_keys"]
    AL["front_r1"] = AL["r1_in_r2_nd"]
    AL["front_n0"] = [k_ for k_ in AL["front_keys"] if k_.startswith("n0_E:")]
    near(AL["front_n"], 14, 0, "A r2 posterior-mean incumbent front: 14 designs (ROUND_LOG r2 table, header skipped by name; first row = r1:7)")
    near(AL["front_r1"], 12, 0, "… = all 12 r1 designs + n0_E:14 + n0_E:37")
    assert AL["front_n0"] == ["n0_E:14", "n0_E:37"] and AL["front_keys"][0] == WAVE["A"] + ":7"
    _knee = [l_ for l_ in _incA if "K1+K2" in l_.split("|")[-2]]
    assert len(_knee) == 1 and _knee[0].split("|")[1].strip() == WAVE["A"] + ":4"
    _kf = [float(x_.strip(" []'")) for x_ in _knee[0].split("|")[3].split(",")]
    AL["knee"] = {"row": 4, "V1_TWh": _kf[0] / 1e6, "E1_M": _kf[1] / 1e6, "MW": float(DM["A"].loc[4, "pem_mw"])}
    near(AL["knee"]["V1_TWh"], 2.057, 0.0015, "A r1 knee (K1+K2, posterior mean) V1 (TWh; the note said 2.055)"); near(AL["knee"]["E1_M"], 8110.6, 0.05, "A r1 knee E1 ($M)")
    near(AL["knee"]["MW"], 1511, 0.5, "A r1 knee = row 4 = 163+270+274 at pmax, 1,511 MW")
    assert list(U["A"][3]) == [0, 0, 0, 1, 1, 1]
    _logA1 = (ME / "qnehvi" / "s0" / "ROUND_LOG.md").read_text().split("<!-- BEGIN r1 -->", 1)[1].split("<!-- END r1 -->", 1)[0]
    assert any(l_.startswith("    | n0_E:17") and "K1+K2" in l_ for l_ in _logA1.splitlines())
    CHECKS.append("A knee moved: r1 record (pre-round GP) K1+K2 = n0_E:17; r2 record (posterior mean after r1) K1+K2 = r1 row 4 = 163+270+274 at pmax (the 68 emulator knee was 140+163+270+274)")
    text_has(ME / "qnehvi" / "s0" / "ROUND_LOG.md", "## Round 2 (methods_E_qnehvi_s0_r2)")

# =============================================================================
# v1.3 — prompt 74: criterion (iv) repeated 6-fold CV at n = 60 for arm B (guarded: present from tx123 f9e1756 on)
# =============================================================================
CV60 = None
P["cv60"] = RTS / "cv6_n60_B.csv"; P["cv60md"] = RTS / "cv6_n60_B.md"; P["cv60pts"] = RTS / "cv6_n60_B_points.csv"
if P["cv60"].exists():
    _cv = pd.read_csv(P["cv60"])
    CV60 = {(r_["objective"], r_["fit"]): r_ for _, r_ in _cv.iterrows()}
    assert set(CV60) == {("R4", "house"), ("N4", "v2"), ("E1", "v2"), ("N4", "v2tight")}
    for key_, cov_, rz_, pas_ in ((("R4", "house"), 0.878, 1.21, False), (("N4", "v2"), 0.898, 1.22, False), (("E1", "v2"), 0.890, 1.24, False), (("N4", "v2tight"), 0.900, 1.20, True)):
        r_ = CV60[key_]
        near(r_["cv6_cov95"], cov_, 0.0005, f"(iv) at n = 60 {key_[0]} {key_[1]}: pooled coverage"); near(r_["cv6_rms_z"], rz_, 0.005, f"(iv) at n = 60 {key_[0]} {key_[1]}: pooled rms z")
        assert bool(r_["pass_iv"]) is pas_ and int(r_["n"]) == 60 and int(r_["n_points"]) == 600 and int(r_["partitions"]) == 10
    near(CV60[("N4", "v2")]["n0_cov95"], 0.965, 0.0005, "(iv) n = 60 N4 v2: coverage of the n0 held-out points"); near(CV60[("N4", "v2")]["r1_cov95"], 0.633, 0.0005, "… of the r1 points")
    near(CV60[("R4", "house")]["r1_cov95"], 0.792, 0.0005, "(iv) n = 60 R4 house: coverage of the r1 points"); near(CV60[("E1", "v2")]["r1_cov95"], 0.975, 0.0005, "(iv) n = 60 E1 v2: r1 coverage")
    near(CV60[("N4", "v2")]["r1_rms_z"], 1.99, 0.005, "(iv) n = 60 N4 v2: r1 rms z"); near(CV60[("N4", "v2")]["r1_max_abs_z"], 4.59, 0.005, "(iv) n = 60 N4 v2: max |z| on r1")
    near(CV60[("N4", "v2")]["ls_u_geomean_n48"], 4.54, 0.005, "N4 v2 lengthscale geomean at n = 48"); near(CV60[("N4", "v2")]["ls_u_geomean_n60"], 3.63, 0.005, "… at n = 60")
    near(CV60[("N4", "v2")]["ls_u_140_n48"], 7.43, 0.005, "N4 v2 lengthscale site 140 at n = 48"); near(CV60[("N4", "v2")]["ls_u_140_n60"], 5.32, 0.005, "… at n = 60")
    near(CV60[("N4", "v2")]["noise_sd_raw_n48"], 5.1, 0.05, "N4 v2 noise sd at n = 48 (line-h)"); near(CV60[("N4", "v2")]["noise_sd_raw_n60"], 9.1, 0.05, "… at n = 60")
    near(CV60[("N4", "v2tight")]["cv6_cov95"] * 600, 540, 0.5, "N4 tighter prior: 540 of 600 covered (vs 539)"); near(CV60[("N4", "v2")]["cv6_cov95"] * 600, 539, 0.5, "N4 v2: 539 of 600")
    for key_ in (("R4", "house"), ("N4", "v2"), ("E1", "v2")):
        assert int(CV60[key_]["n_unconverged_fits"]) == 0
    _pts = pd.read_csv(P["cv60pts"])
    _r1k = _pts[(_pts["objective"] == "N4") & (_pts["fit"] == "v2") & (_pts["key"] == f"{WAVE['B']}:1")]
    assert len(_r1k) == 10 and float(_r1k["z"].max()) < -2.5
    CV60_RI1 = (float(_r1k["z"].min()), float(_r1k["z"].max()), near(float(_r1k["z"].mean()), -3.5, 0.15, "(iv) n = 60 N4 v2: r1 run_index 1 mean z over the 10 partitions (md: 'about -3.5 in every partition'; file range −4.59 to −2.76)"))
    text_has(P["cv60md"], "No committed definition passes (iv) at n = 60",
             "The 12 round-1 rows are the problem for N4 and R4, not the 48 starts",
             "The N4 tighter-prior diagnostic does NOT recover coverage in a meaningful way",
             "The 12 proposals sit in a region (u_274 = 1, u_140 = 0, u_163 mostly 1) that the 48 Sobol starts cover thinly",
             "The E1 control also drops below 0.90 (0.890), so part of the shift is the harder fold geometry at n = 60")
    CHECKS.append("prompt 74 (cv6_n60_B.csv): no committed definition passes criterion (iv) at n = 60 — R4 house FAIL, N4 v2 FAIL, E1 v2 control FAIL; N4 tighter-prior diagnostic 0.900 boundary PASS (not a commit candidate)")


def check_results_mode(spec: str) -> dict:
    """--results A=pending,B=landed (or one word for both arms). `landed` for an arm needs extracts/<wave>/COLLECTED AND a
    graded r1 ledger entry for THAT arm; `pending` needs neither. The files decide; a mismatch refuses the build."""
    want = {}
    for part in spec.split(","):
        if "=" in part:
            a_, m_ = part.split("=", 1); want[a_.strip()] = m_.strip()
        else:
            want = {"A": part.strip(), "B": part.strip()}
    assert set(want) == {"A", "B"} and all(m_ in ("pending", "landed") for m_ in want.values()), spec
    for t, m_ in want.items():
        collected, graded = STATE[t]
        if m_ == "landed" and not (collected and graded):
            raise RuntimeError(f"arm {t}: --results landed refused: COLLECTED {collected}, graded r1 ledger entry {graded}")
        if m_ == "pending" and (collected or graded):
            raise RuntimeError(f"arm {t}: results have landed (COLLECTED {collected}, graded {graded}); rebuild with {t}=landed")
    CHECKS.append("--results " + ", ".join(f"{t} = {want[t]}" for t in ("A", "B")) + " matches the files (COLLECTED + graded r1 entry per arm)")
    return want
