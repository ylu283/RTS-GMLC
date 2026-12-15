"""Prompt 76 tests — the N4 v3-S2 commit in committed_configs_trackB.json (r3 proposal onward).

Run:  cd trial_0826/ercot && EMU_THREADS=4 /opt/anaconda3/envs/bogp-botorch/bin/python -m pytest tests/test_prompt76.py -q
(≈ 1–2 min: test 3 fits the three lane GPs at n = 60 once. Read-only on the live state; random_E is never read.)

Items (prompt 76 §2): 1 the fitter mapping; 2 the Part-B lane constructs; 3 the N4 wrapper equals FitV3(S2) and E1 / R4 are
bit-identical to the pre-edit predictions frozen in tests/prompt76_frozen_predict_raw.npz; 5 grading reads predictions.csv and
never fits; plus the json schema (keys present; previous_fit equals the 12-01 entry).
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ERCOT = Path(__file__).resolve().parents[1]
R75 = ERCOT / "analysis" / "rts_rule_E" / "remodel_75"
for p in (str(ERCOT), str(ERCOT / "analysis" / "methods_E"), str(R75)):
    if p not in sys.path:
        sys.path.insert(0, p)
import common_E  # noqa: E402  (pins bo-gp-qparego first)
pytest.importorskip("botorch")
import verify_76 as V  # noqa: E402
import fit_v3 as F  # noqa: E402

BASE_SHA = "def7350"                      # ercot/tx123 base of prompt 76: the json BEFORE the edit
LIVE = ERCOT / "analysis" / "rts_rule_E" / "committed_configs_trackB.json"
SCRATCH_V1 = R75 / "scratch" / "V1" / "committed_configs_trackB.json"


@pytest.fixture(scope="module")
def J():
    return json.load(open(LIVE))


@pytest.fixture(scope="module")
def frozen():
    if not os.path.isfile(V.FROZEN):
        pytest.skip(f"{V.FROZEN} missing (verify_76.py --record-pre was run before the edit)")
    return np.load(V.FROZEN)


@pytest.fixture(scope="module")
def lane():
    lane, cfg = V.live_lane()
    return lane


# schema ---------------------------------------------------------------------------------------------------------
def test_json_schema_and_previous_fit(J):
    e = J["objectives"]["N4"]
    assert e["fit_definition"] == V.N4_FIT_DEFINITION and e["structure"] == "S2"
    assert e["fit_definition"].startswith("v3-S2") and "first used for the r3 proposal" in e["fit_definition"]
    for k in ("cfg", "floor", "sigma_c", "seated", "role", "loo_cov95", "hyperparameters", "previous_fit", "hyperparameters_v3_S2", "provenance"):
        assert k in e, k
    assert tuple(e["cfg"]) == V.CFG and e["seated"] is True and e["role"] == "seated" and e["floor"] == 0.0
    h = e["hyperparameters_v3_S2"]
    for k in ("lengthscales_u", "ls_t_u", "outputscale_std", "outputscale2_std", "frac_t", "noise_sd_raw", "noise_over_sigma_c",
              "converged", "n_within_tol", "mode_gap_nats", "source"):
        assert k in h, k
    assert sorted(h["lengthscales_u"]) == sorted(V.SITES) and h["free_hyperparameters"] == 11 and h["n"] == 60
    S2 = json.load(open(V.FIT_S2))["full_fit_n60"]["hyper"]
    assert [h["lengthscales_u"][s] for s in V.SITES] == S2["ls_u"] and h["ls_t_u"] == S2["ls_t_u"] and h["noise_sd_raw"] == S2["noise_sd_raw"]
    assert abs(h["noise_over_sigma_c"] - S2["noise_sd_raw"] / e["sigma_c"]) <= 1e-12
    # honesty line, verbatim, in both provenances
    for s in (e["provenance"], J["provenance"]):
        assert "does NOT pass the prospective n48 → r1 check (8/12, mean z +1.49 ± 0.60)" in s
        assert "inside the line's own sampling band (null 527–575)" in s and "moves the r2 batch by 5 slots" in s
    assert J["fit_definition_amendment"].endswith(V.AMEND_76) and J["fit_v3_S2_spec"] == e["fit_spec"] == V.FIT_V3_S2_SPEC
    # previous_fit = the 12-01 entry (verbatim)
    pf = e["previous_fit"]
    assert set(pf) >= {"fit_definition", "fit_spec", "hyperparameters", "provenance"}
    assert pf["fit_definition"].startswith("v2 (AMENDMENT 2026-11-24b fit") and pf["fit_spec"] == J["fit_v2_spec"]
    assert pf["hyperparameters"] == e["hyperparameters"]                     # the kept v2 block is the same object
    v1 = json.load(open(SCRATCH_V1))["objectives"]["N4"]                      # written by prompt 75 from the 12-01 live json
    assert pf["hyperparameters"] == v1["hyperparameters"] and pf["fit_spec"] == v1["fit_spec"] and pf["provenance"] == v1["provenance"]
    try:
        old = subprocess.run(["git", "-C", str(ERCOT), "show", f"{BASE_SHA}:trial_0826/ercot/analysis/rts_rule_E/committed_configs_trackB.json"],
                             capture_output=True, text=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        old = None
    if old:
        o = json.loads(old)["objectives"]["N4"]
        assert all(pf[k] == o[k] for k in ("fit_definition", "fit_spec", "hyperparameters", "provenance"))
        for k in ("cfg", "floor", "sigma_c", "seated", "role", "loo_cov95", "hyperparameters", "commit_rule", "cv6"):
            assert e[k] == o[k], k
    # E1 / R4 untouched vs the prompt-75 scratch copy of the 12-01 json
    V1 = json.load(open(SCRATCH_V1))["objectives"]
    assert J["objectives"]["E1"] == V1["E1"] and J["objectives"]["R4"] == V1["R4"]


# 1 ----------------------------------------------------------------------------------------------------------------
def test_01_gp_fitters_mapping(J, frozen):
    cfg = common_E.load_config(str(ERCOT))
    a = common_E.arm_cfg(cfg, "qnehvi_B")
    assert a["committed_configs"] == "analysis/rts_rule_E/committed_configs_trackB.json" and a["objectives"] == ["E1", "R4", "N4"]
    fl = common_E.gp_fitters(J, a["objectives"])
    assert fl[2] == {"def": "v3", "sigma_c": float(J["objectives"]["N4"]["sigma_c"]), "structure": "S2", "source": V.N4_FIT_DEFINITION}
    assert abs(fl[2]["sigma_c"] - 10.491663357161247) <= 1e-12
    pre = json.loads(str(frozen["fitters"]))
    assert fl[0] == pre[0] and fl[1] == pre[1]                     # E1 v2, R4 house unchanged
    assert fl[0]["def"] == "v2" and fl[1]["def"] == "house" and pre[2]["def"] == "v2"


# 2 ----------------------------------------------------------------------------------------------------------------
def test_02_lane_constructs_part_b(lane):
    assert lane.part == "B" and lane.preflight is not None and lane.n0_tier == 48
    assert [f["def"] for f in lane.gp_fitters] == ["v2", "house", "v3"] and lane.gp_fitters[2]["structure"] == "S2"
    assert lane.hold_after_round == 1 and lane.gates["q"] == 12


# 3 ----------------------------------------------------------------------------------------------------------------
def test_03_n4_wrapper_equals_fitv3_and_e1_r4_bit_identical(lane, frozen):
    import qnehvi_E
    from botorch.models import ModelListGP
    fit, U, Y, acc = V.fit_on_lane(lane)
    assert len(U) == 60 and np.array_equal(U, frozen["U"]) and np.array_equal(Y, frozen["Y"])
    assert isinstance(fit["models"], ModelListGP)
    og = fit["objs"][2]
    assert og.fit_def == "v3" and og.fit_info["structure"] == "S2" and og._fv.structure == "S2"
    Uq = frozen["Uq"]
    pm, ps = qnehvi_E.predict_batch(fit, Uq)
    fv = F.FitV3(U, Y[:, 2], 1e-9, V.CFG, sigma_c=float(lane.gp_fitters[2]["sigma_c"]), structure="S2", pmax=V.pmax())
    mu2, sd2 = fv.predict_t(Uq)
    assert np.allclose(pm[:, 2], mu2, rtol=0, atol=1e-6 * np.std(Y[:, 2])) and np.allclose(ps[:, 2], sd2, rtol=1e-6, atol=0)
    assert np.array_equal(pm[:, 0], frozen["mu"][:, 0]) and np.array_equal(ps[:, 0], frozen["sd"][:, 0])     # E1
    assert np.array_equal(pm[:, 1], frozen["mu"][:, 1]) and np.array_equal(ps[:, 1], frozen["sd"][:, 1])     # R4
    assert not np.array_equal(pm[:, 2], frozen["mu"][:, 2])                                                  # N4 did change


# 5 ----------------------------------------------------------------------------------------------------------------
def test_05_grading_reads_predictions_csv_and_never_fits(lane):
    st = V.calibration_static()
    assert st["fit_tokens_in_body"] == [] and st["read_predictions_line"] > st["def_line"]
    rt = V.calibration_runtime(lane)
    assert rt["fitter_calls"] == 0 and rt["C2"] is False and rt["C3"] is False and rt["q"] == 12
