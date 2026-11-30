"""Prompt 72 phase 1 — 55 Part B machinery tests (analysis/methods_E/): per-arm overrides (§1.1), q general
+ the C2/C3 thresholds by q (D3 / D11), the D4 re-proposal rule + replicate_of (§7 items 2, 11), D5
replicate_c2, D6 incumbents, D7 cross-arm duplicate report, D8 tau_res in the ledger, D9 R3 / N3 / N1_off
flags, D10 HOLD_FOR_KAY (acquire_E + submit_state_E + the array template), grade_round idempotency
(checklist 2), -w n (§7 item 3), the Part B refusals / injected loader (checklist 10), and a REAL-loader
ingest of a fake `__ALL__` methods_E wave copied from one n0_E run (checklist 1 / 11).

Run:  cd trial_0826/ercot && /opt/anaconda3/envs/bogp-botorch/bin/python -m pytest tests/test_methods_E_partb.py -q -p no:cacheprovider
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ERCOT = Path(__file__).resolve().parents[1]
ME = ERCOT / "analysis" / "methods_E"
sys.path.insert(0, str(ME))
import common_E  # noqa: E402,F401  (pins bo-gp-qparego first)
pytest.importorskip("botorch")
import _scratch_E as sc  # noqa: E402

PY = sys.executable


@pytest.fixture()
def scratch(tmp_path, monkeypatch):
    def _make(cheap=True, **overrides):
        root = sc.build_scratch(str(tmp_path), cfg_overrides=overrides or None)
        ae = sc.lane_modules(root)
        if cheap:
            import qnehvi_E
            monkeypatch.setattr(qnehvi_E, "propose", sc.cheap_propose)
            monkeypatch.setattr(qnehvi_E, "reoptimize_slot", sc.cheap_reoptimize_slot)
        cfg = ae.load_config(root)
        return root, ae, cfg
    return _make


def _lane(ae, root, cfg, s=0, arm="qnehvi"):
    return ae.Lane(root, cfg, arm, s)


# --------------------------------------------------------------------------- #
# §7 item 1 (D3) + item 9 (D11): q general, thresholds by q
# --------------------------------------------------------------------------- #

def test_q_assert_and_calibration_thresholds_by_q(scratch):
    ce = common_E
    assert [ce.calibration_rule(q) for q in (4, 8, 12, 16)] == [(0, 3), (4, 3), (7, 4), (10, 4)]
    live = json.load(open(ME / "arms_E.json"))
    for q in range(1, 17):                                   # the arms_E.json table IS the binomial rule
        assert (int(live["calibration"]["C2"]["threshold_by_q"][str(q)]),
                int(live["calibration"]["C3"]["threshold_by_q"][str(q)])) == ce.calibration_rule(q), q
    g = ce.calibration_thresholds(live, 8)
    assert (g["C2"], g["C3"]) == (4, 3) and "arms_E.json" in g["source"]      # plan 6.4 recovered exactly
    assert ce.calibration_thresholds({"q": 12}) == {"q": 12, "C2": 7, "C3": 4, "source": ce.calibration_thresholds({"q": 12})["source"]}
    assert "of q" in live["calibration"]["C2"]["rule"] and "of q" in live["calibration"]["C3"]["rule"]
    # load_config: 1 <= q <= 16
    root, ae, cfg = scratch(q=12)
    assert cfg["q"] == 12
    for bad in (0, 17, 8.0):
        json.dump(dict(cfg, q=bad), open(ae.ce.config_path(root), "w"))
        with pytest.raises(AssertionError, match="q ="):
            ae.load_config(root)
    json.dump(cfg, open(ae.ce.config_path(root), "w"))
    # a q = 12 lane: wave of 12 rows, C1 counts 12, README says "of 12", _calibration uses 7 / 4
    lane = _lane(ae, root, cfg)
    led = ae.cmd_init(lane)
    assert led["calibration_thresholds"]["C2"] == 7 and led["calibration_thresholds"]["C3"] == 4 and led["q"] == 12
    readme = open(os.path.join(root, cfg["arms"]["qnehvi"]["dir"], "README.md")).read()
    assert "covered <= 7 of 12" in readme and ">= 4 of 12" in readme
    assert "of 8" not in readme.replace("plan's 4 of 8 / 3 of 8", "")      # the only "of 8" left is the plan's q = 8 reference
    ae.propose_round(lane, 1)
    dm = pd.read_csv(os.path.join(root, "waves", lane.wave(1), "design_matrix.csv"))
    assert len(dm) == 12 and len(ae.load_records(lane.dir)["1"]["designs_u"]) == 12
    sc.fake_collect(root, lane.wave(1), skip=(12,))
    ok, why, _ = ae.ingest_gate(lane, 1)
    assert not ok and "11 of 12" in why
    sc.fake_collect(root, lane.wave(1))
    led, halted = ae.grade_round(lane, 1)
    cal = ae.load_records(lane.dir)["1"]["calibration"]
    assert all(cal[o]["q"] == 12 and cal[o]["C2_at"] == 7 and cal[o]["C3_at"] == 4 for o in lane.objectives) and not halted


# --------------------------------------------------------------------------- #
# §1.1 per-arm overrides with a fake second arm; D7 cross-arm duplicate report; -w n; status
# --------------------------------------------------------------------------- #

def _fake_arm_b(root):
    """Files for a fake arm B: its own committed configs (E-D7 32) and its own design space (a marked copy)."""
    stub = json.load(open(ME / "_stub_committed_configs.json"))
    stub["_fake_B"] = True
    cfgp = os.path.join(root, "analysis", "methods_E", "_fake_B_configs.json")
    json.dump(stub, open(cfgp, "w"))
    ds = json.load(open(os.path.join(root, "waves", "design_space_E.json")))
    ds["_fake_B"] = True
    dsp = os.path.join(root, "waves", "design_space_E_B.json")
    json.dump(ds, open(dsp, "w"))
    return {"acq": "qnehvi", "seed_ids": [0], "dir": "analysis/methods_E/qnehvi_B",
            "lane_dir_pattern": "analysis/methods_E/qnehvi_B/s{seed}", "round_wave_pattern": "methods_E_qnehviB_s{seed}_r{k}",
            "env": "BOGP_CRC_botorch", "local_env": "bogp-botorch", "init": "tau_R_from_files",
            "objectives": ["V1", "N1"], "committed_configs": "analysis/methods_E/_fake_B_configs.json",
            "design_space": "waves/design_space_E_B.json"}


def test_per_arm_overrides_fake_second_arm_and_d7_report(scratch, tmp_path):
    root, ae, cfg = scratch()
    armb = _fake_arm_b(root)
    cfg["arms"]["qnehvi_B"] = armb
    json.dump(cfg, open(ae.ce.config_path(root), "w"))
    cfg = ae.load_config(root)
    ce = ae.ce
    a, b = ce.arm_cfg(cfg, "qnehvi"), ce.arm_cfg(cfg, "qnehvi_B")
    assert a["objectives"] == ["V1", "E1"] and a["_override_source"] == {k: "top-level" for k in ce.ARM_OVERRIDES}
    assert b["objectives"] == ["V1", "N1"] and b["_override_source"] == {k: "arms.qnehvi_B" for k in ce.ARM_OVERRIDES}
    assert ce.design_space_path(root, cfg).endswith(cfg["design_space"]) and ce.design_space_path(root, cfg, "qnehvi_B").endswith("design_space_E_B.json")
    assert ce.committed_configs(root, cfg, "qnehvi")[1] == "stub" and ce.committed_configs(root, cfg, "qnehvi_B")[1] == "real"
    with pytest.raises(SystemExit, match="unknown arm"):
        ce.arm_cfg(cfg, "nope")
    la, lb = _lane(ae, root, cfg), _lane(ae, root, cfg, arm="qnehvi_B")
    assert la.objectives == ["V1", "E1"] and la.configs_source == "stub" and not la.ds.raw.get("_fake_B")
    assert lb.objectives == ["V1", "N1"] and lb.configs_source == "real" and lb.configs["_fake_B"] and lb.ds.raw["_fake_B"]
    assert lb.dir.endswith("analysis/methods_E/qnehvi_B/s0") and lb.wave(1) == "methods_E_qnehviB_s0_r1"
    leda, ledb = ae.cmd_init(la), ae.cmd_init(lb)
    assert leda["objectives"] == ["V1", "E1"] and ledb["objectives"] == ["V1", "N1"] and len(ledb["ref_point"]) == 2
    assert ledb["design_space"] == "waves/design_space_E_B.json" and ledb["committed_configs"] == armb["committed_configs"]
    assert ledb["arm_override_source"]["objectives"] == "arms.qnehvi_B" and ledb["n0_source"].startswith("committed_configs (real")
    assert leda["tau_res"]["tau_res"] > 0 and leda["tau_res"]["report_only"] and leda["tau_res_source"].endswith("ercot_noise_seed_sigma_c.csv")
    assert ledb["tau_res"]["tau_res"] > 0 and ledb["tau_res"]["sigma_c"][0][0] == leda["tau_res"]["sigma_c"][0][0]   # V1 block shared
    assert ledb["tau_res"]["sd_marginal"][1] != leda["tau_res"]["sd_marginal"][1]                                     # N1 != E1
    wa = ae.propose_round(la, 1)
    wb = ae.propose_round(lb, 1)
    assert wb.endswith("methods_E_qnehviB_s0_r1") and os.path.isfile(os.path.join(wb, "design_matrix.csv"))
    ra, rb = ae.load_records(la.dir)["1"], ae.load_records(lb.dir)["1"]
    # the cheap stand-in draws from the same acq seed in both arms -> every r1 design is a cross-arm duplicate (D7 report)
    assert ra["cross_arm_duplicates"]["total"] == 0 and rb["cross_arm_duplicates"]["total"] == cfg["q"]
    d = rb["cross_arm_duplicates"]["by_lane"]["qnehvi:s0:r1"]
    assert d["count"] == cfg["q"] and d["pairs_this_other"][0] == [1, 1] and len(d["u"]) == cfg["q"]
    man = json.load(open(os.path.join(wb, "manifest.json")))
    assert man["objectives"] == ["V1", "N1"] and man["design_space_arm"] == "waves/design_space_E_B.json" and man["cross_arm_duplicates"] == {"qnehvi:s0:r1": cfg["q"]}
    pr = pd.read_csv(os.path.join(wb, "predictions.csv"))
    assert "N1_pred_mean" in pr.columns and "E1_pred_mean" not in pr.columns
    # readme per arm, status rows per arm with objectives
    assert os.path.isfile(os.path.join(root, "analysis", "methods_E", "qnehvi_B", "README.md"))
    st = {(r["arm"], r["seed"]): r for r in ae.status(root, cfg)}
    assert st[("qnehvi_B", 0)]["objectives"] == ["V1", "N1"] and st[("qnehvi", 0)]["objectives"] == ["V1", "E1"] and st[("qnehvi_B", 0)]["proposed"] == [1]
    # submit_state_E on the scratch: both r1 lanes READY_ARRAY; every qsub carries -w n and -t 1-q
    import submit_state_E as ss
    assert ss.lane_state(root, cfg, "qnehvi", 0)["state"] == "READY_ARRAY" and ss.lane_state(root, cfg, "qnehvi_B", 0)["state"] == "READY_ARRAY"
    lines = []
    ss.run(root, execute=False, hold=False, out=lines.append)
    qs = [ln for ln in lines if ln.strip().startswith("qsub")]
    assert all("-w n" in ln for ln in qs) and len(qs) == 4 + 4            # 2 arrays + 2 collectors + 4 READY_ACQ0 acqs (seeds 1-4 of arm A)
    arr = [ln for ln in qs if "methods_E_qnehviB_s0_r1_array" in ln]
    assert len(arr) == 1 and f"-t 1-{cfg['q']}" in arr[0] and "methods_E_array.sh" in arr[0]
    assert not os.path.exists(os.environ["SHIM_LOG"])                   # dry run: qsub never called


# --------------------------------------------------------------------------- #
# D4 re-proposal + replicate_of; D5 replicate_c2; D6 incumbents
# --------------------------------------------------------------------------- #

def test_d4_reproposal_rule_replicates_and_d5_d6(scratch, monkeypatch):
    root, ae, cfg = scratch()
    import qnehvi_E
    lane = _lane(ae, root, cfg)
    ae.cmd_init(lane)
    q, d = cfg["q"], lane.ds.d
    U_eval = lane.start_set()[1].to_numpy(float)
    e0, e1 = U_eval[0].copy(), U_eval[1].copy()
    calls = {}

    def propose_near(U, Y, ref_point, cfgs, floors, seed, q=8, **kw):
        res = sc.cheap_propose(U, Y, ref_point, cfgs, floors, seed, q=q, **kw)
        ub = res["u_batch"]
        ub[2] = e0                                            # slot 3: exactly an evaluated design (n0_E:1)
        ub[5] = np.clip(ub[4] + np.r_[0.01, np.zeros(d - 1)], 0, 1)   # slots 5 / 6: 0.01 apart
        return res

    def reopt_scripted(res, slot, seed, log=print):
        calls[slot] = seed
        r = sc.cheap_reoptimize_slot(res, slot, seed, log)
        if slot == 4:
            r["u"] = np.asarray(res["u_batch"])[4].copy()     # slot 5: the re-run returns the same design (unresolved)
        if slot == 5:
            r["u"] = e1.copy()                                # slot 6: lands exactly on evaluated n0_E:2 -> replicate
        return r

    monkeypatch.setattr(qnehvi_E, "propose", propose_near)
    monkeypatch.setattr(qnehvi_E, "reoptimize_slot", reopt_scripted)
    wdir = ae.propose_round(lane, 1)
    rec = ae.load_records(lane.dir)["1"]
    seed = rec["acq_seed"]
    assert sorted(calls) == [2, 4, 5] and calls == {2: seed + 1000 + 3, 4: seed + 1000 + 5, 5: seed + 1000 + 6}
    ro = rec["reopt_slots"]
    assert set(ro) == {"3", "5", "6"} and ro["3"]["near_before"][:2] == ["evaluated", "n0_E:1"] and ro["3"]["resolved"]
    assert ro["5"]["near_before"][0] == "batch" and ro["5"]["resolved"] is False
    assert ro["6"]["near_after"] == ["evaluated", "n0_E:2", 0.0] and ro["6"]["acq_before"] == 0.0 and ro["6"]["acq_after"] == 1.0
    assert rec["replicate_slots"] == [{"slot": 6, "of": "n0_E:2", "kind": "evaluated", "dist_u": 0.0, "exact": True}]
    assert rec["n_replicate_slots"] == 1 and rec["replicate_review"] is False and rec["reproposal_radius_u"] == 0.05
    assert rec["replicate_of"] == ["", "", "", "", "", "n0_E:2", "", ""]
    ub = np.asarray(rec["designs_u"])
    assert np.array_equal(ub[5], e1) and not np.array_equal(ub[2], e0) and len({tuple(r) for r in ub.round(10).tolist()}) == q
    dm = pd.read_csv(os.path.join(wdir, "design_matrix.csv"), dtype={"replicate_of": str})
    assert dm.loc[5, "replicate_of"] == "n0_E:2" and dm["replicate_of"].isna().sum() == q - 1
    assert json.load(open(os.path.join(wdir, "manifest.json")))["replicate_rows"] == {"6": "n0_E:2"}
    assert "D4" in open(os.path.join(wdir, "README.md")).read() or "Replicate rows" in open(os.path.join(wdir, "README.md")).read()
    # D6: incumbents by posterior mean (cheap stand-in: mean = observed) with n_replicates and the knee
    inc = rec["incumbents"]
    assert inc["n_candidates"] == 32 and len(inc["rows"]) >= 3 and all(r["n_replicates"] == 1 for r in inc["rows"])
    assert sum(r["K1"] for r in inc["rows"]) == 1 and sum(r["K2"] for r in inc["rows"]) == 1
    pm = np.asarray([r["posterior_mean"] for r in inc["rows"]])
    assert np.all(np.diff(pm[:, 0]) > 0) and np.all(np.diff(pm[:, 1]) < 0)          # a non-dominated chain
    rl = open(ae.round_log_path(lane.dir)).read()
    assert "incumbents (72 D6" in rl and "| n0_E:" in rl and "replicate_slots" in rl
    # the wave ingests (keys unique) and grades; D5 replicate_c2 when C2 fires with a replicate slot in the batch
    far = {"V1": 1e9, "E1": 1e13}
    sc.fake_collect(root, lane.wave(1), overrides={i: dict(far) for i in range(1, q + 1)})
    ok, why, _ = ae.ingest_gate(lane, 1)
    assert ok, why
    led, halted = ae.grade_round(lane, 1)
    e = led["entries"][1]
    assert e["C2_review"] and e["replicate_c2"] is True and led["replicate_c2_rounds"] == [1] and not halted
    cal = ae.load_records(lane.dir)["1"]["calibration"]["V1"]
    assert cal["n_replicate"] == 1 and cal["n_new"] == q - 1 and cal["cov95_new"] + cal["cov95_replicate"] == cal["cov95"]
    # n_replicates counts the evaluated duplicate from the next proposal's GP view
    monkeypatch.setattr(qnehvi_E, "propose", sc.cheap_propose)
    monkeypatch.setattr(qnehvi_E, "reoptimize_slot", sc.cheap_reoptimize_slot)
    ae.propose_round(lane, 2)
    inc2 = ae.load_records(lane.dir)["2"]["incumbents"]
    assert inc2["n_candidates"] == 32 + q
    assert {r["n_replicates"] for r in inc2["rows"]} <= {1, 2}


def test_d4_review_when_more_than_half_replicates(scratch, monkeypatch):
    root, ae, cfg = scratch()
    import qnehvi_E
    lane = _lane(ae, root, cfg)
    ae.cmd_init(lane)
    e0 = lane.start_set()[1].to_numpy(float)[0].copy()
    q = cfg["q"]

    def propose_all_e0(U, Y, ref_point, cfgs, floors, seed, q=8, **kw):
        res = sc.cheap_propose(U, Y, ref_point, cfgs, floors, seed, q=q, **kw)
        res["u_batch"][:] = e0
        return res

    def reopt_same(res, slot, seed, log=print):
        r = sc.cheap_reoptimize_slot(res, slot, seed, log)
        r["u"] = e0.copy()
        return r

    monkeypatch.setattr(qnehvi_E, "propose", propose_all_e0)
    monkeypatch.setattr(qnehvi_E, "reoptimize_slot", reopt_same)
    wdir = ae.propose_round(lane, 1)                          # never an assert: 8 replicates of n0_E:1
    rec = ae.load_records(lane.dir)["1"]
    assert rec["n_replicate_slots"] == q and rec["replicate_review"] is True and len(rec["reopt_slots"]) == q
    assert rec["replicate_of"] == ["n0_E:1"] * q and ae.load_ledger(lane.dir)["replicate_review_rounds"] == [1]
    dm = pd.read_csv(os.path.join(wdir, "design_matrix.csv"), dtype={"replicate_of": str})
    assert (dm["replicate_of"] == "n0_E:1").all() and list(dm["index"]) == list(range(1, q + 1))
    sc.fake_collect(root, lane.wave(1))
    assert ae.ingest_gate(lane, 1)[0]
    led, _ = ae.grade_round(lane, 1)
    assert led["entries"][1]["n"] == 32 + q and led["entries"][1]["gain"] == 0.0        # replicates add no HV


# --------------------------------------------------------------------------- #
# D10 HOLD_FOR_KAY; grade_round idempotent; D9 flags; D8 tau_res absent
# --------------------------------------------------------------------------- #

def test_hold_for_kay_submit_state_and_idempotent_grade(scratch):
    root, ae, cfg = scratch()
    assert cfg["hold_after_round"] == 1
    lane = _lane(ae, root, cfg)
    assert ae.run_round(lane, 0, no_submit=True) == 0
    assert not ae.hold_files(lane.dir)                         # r1 proposed: no hold
    sc.fake_collect(root, lane.wave(1))
    assert ae.run_round(lane, 1, no_submit=True) == 0
    hp = ae.hold_path(lane.dir, 2)
    wm = os.path.join(root, "waves", lane.wave(2), "HOLD_FOR_KAY")
    assert os.path.isfile(hp) and os.path.isfile(wm) and ae.hold_files(lane.dir) == [hp]
    rec2 = ae.load_records(lane.dir)["2"]
    assert rec2["hold"]["hold_after_round"] == 1 and rec2["decision"] == "proposed (HOLD_FOR_KAY)"
    assert "Release (Kay)" in open(hp).read() and "ROUND_LOG.md r1" in open(hp).read()
    st = [r for r in ae.status(root, cfg) if r["seed"] == 0][0]
    assert st["files"] == ["HOLD_FOR_KAY_r2.md"] and st["proposed"] == [1, 2]
    log = subprocess.run(["git", "-C", os.path.join(root, "..", ".."), "log", "--oneline", "origin/" + cfg["repo_branch"]],
                         capture_output=True, text=True).stdout
    assert "r1 graded + r2 proposed" in log
    import submit_state_E as ss
    assert ss.lane_state(root, cfg, "qnehvi", 0)["state"] == "HOLD_FOR_KAY"
    lines = []
    ss.run(root, execute=False, hold=False, out=lines.append)
    assert not any(lane.wave(2) in ln for ln in lines if ln.strip().startswith("qsub"))
    assert any(ln.startswith("qnehvi s0: HOLD_FOR_KAY") for ln in lines)
    # a half release (lane file renamed, wave marker left) still holds
    os.rename(hp, os.path.join(lane.dir, "HOLD_r2_RELEASED.md"))
    assert ss.lane_state(root, cfg, "qnehvi", 0)["state"] == "HOLD_FOR_KAY"
    os.remove(wm)
    assert ss.lane_state(root, cfg, "qnehvi", 0)["state"] == "READY_ARRAY"
    lines = []
    ss.run(root, execute=False, hold=False, out=lines.append)
    arr = [ln for ln in lines if f"{lane.wave(2)}_array" in ln]
    assert len(arr) == 1 and "-w n" in arr[0] and f"-t 1-{cfg['q']}" in arr[0]
    # idempotent grading (checklist item 2)
    with pytest.raises(SystemExit, match="already graded"):
        ae.grade_round(lane, 1)
    assert ae.run_round(lane, 1, no_submit=True) == 0                    # guard: FAILED marker, nothing new
    assert "already graded" in open(os.path.join(lane.dir, "FAILED_r1.md")).read()
    assert len(ae.load_ledger(lane.dir)["entries"]) == 2 and sorted(ae.load_records(lane.dir)) == ["1", "2"]
    # no hold at other rounds
    os.remove(os.path.join(lane.dir, "FAILED_r1.md"))
    sc.fake_collect(root, lane.wave(2))
    assert ae.run_round(lane, 2, no_submit=True) == 0
    assert not ae.hold_files(lane.dir) and os.path.isdir(os.path.join(root, "waves", lane.wave(3)))
    assert not os.path.exists(os.environ["SHIM_LOG"])


def test_hold_disabled_when_null(scratch):
    root, ae, cfg = scratch(hold_after_round=None)
    lane = _lane(ae, root, cfg)
    ae.run_round(lane, 0, no_submit=True)
    sc.fake_collect(root, lane.wave(1))
    ae.run_round(lane, 1, no_submit=True)
    assert not ae.hold_files(lane.dir) and "hold" not in ae.load_records(lane.dir)["2"]


def test_d9_flags_recorded_never_halt_and_tau_res_absent(scratch):
    root, ae, cfg = scratch(noise_sigma_c="analysis/noise_v3/does_not_exist.csv")
    lane = _lane(ae, root, cfg)
    led = ae.cmd_init(lane)
    assert led["tau_res"] is None and led["tau_res_source"].startswith("ABSENT")
    assert "not computed" in open(os.path.join(root, cfg["arms"]["qnehvi"]["dir"], "README.md")).read()
    ae.propose_round(lane, 1)
    sc.fake_collect(root, lane.wave(1), overrides={3: {"R3": 5.0}, 4: {"N3": 91000.0}, 5: {"N1": 36000.0, "N4": 4000.0}})
    led, halted = ae.grade_round(lane, 1)
    e = led["entries"][1]
    assert e["flags"] == {"R3": True, "N3": True, "N1_off": True} and not halted and e["gain_tau_res"] is None
    assert led["flag_rounds"] == {"R3": [1], "N3": [1], "N1_off": [1]}
    fl = ae.load_records(lane.dir)["1"]["flags"]
    assert fl["evaluated"] == 8 and fl["values"]["3"]["R3"] == 5.0 and fl["values"]["5"]["dN1_off"] == 36000.0 - 4000.0 - 30750
    assert fl["values"]["1"]["dN1_off"] == 0.0 and fl["source"]["1"].startswith("stub_pool_row") and "not evaluated" in fl["N1_off_b_c"]
    assert fl["thresholds"] == {"R3_mwh": 1.0, "N3_mwh": 90951.0 + 22.7, "N1_off_base": 30750.0, "N1_off_flag_a_line_h": 462.7}
    ae.propose_round(lane, 2)
    sc.fake_collect(root, lane.wave(2))
    led, _ = ae.grade_round(lane, 2)
    assert led["entries"][2]["flags"] == {"R3": False, "N3": False, "N1_off": False} and led["flag_rounds"]["R3"] == [1]
    assert "flags" in open(ae.round_log_path(lane.dir)).read()


# --------------------------------------------------------------------------- #
# checklist 10: Part B refusals, injected loader
# --------------------------------------------------------------------------- #

def test_part_b_refusals_and_injected_loader(scratch, monkeypatch):
    root, ae, cfg = scratch()
    with pytest.raises(AssertionError, match="real loader"):              # stub loader active
        ae.Lane(root, dict(cfg, part="B"), "qnehvi", 0)
    import _stub_loader as sl
    monkeypatch.setattr(ae.ce, "get_loader", lambda r=None: (sl.load, "real"))
    with pytest.raises(AssertionError, match="committed_configs"):        # stub configs
        ae.Lane(root, dict(cfg, part="B"), "qnehvi", 0)
    real_cfgs = ({"E-D7_decided": 32, "objectives": json.load(open(ME / "_stub_committed_configs.json"))["objectives"]}, "real")
    monkeypatch.setattr(ae.ce, "committed_configs", lambda r, c, arm=None: real_cfgs)
    with pytest.raises(AssertionError, match="landing_R"):                # no landing_R.json in the scratch
        ae.Lane(root, dict(cfg, part="B"), "qnehvi", 0)
    with pytest.raises(RuntimeError, match="provisional n0 tier is REFUSED"):
        monkeypatch.setattr(ae.ce, "committed_configs", lambda r, c, arm=None: ({"E-D7_decided": None, "objectives": {}}, "real"))
        ae.Lane(root, dict(cfg, part="B", n0_tier_provisional=48), "qnehvi", 0)
    # injected loader (prompt 66 emulator path): recorded in the ledger; the arm fallback still resolves
    monkeypatch.undo()
    calls = []

    def injected(waves, **kw):
        calls.append(list(waves))
        return sl.load(waves, **kw)

    lane = ae.Lane(root, cfg, "qnehvi", 0, loader=(injected, "injected-test"))
    led = ae.cmd_init(lane)
    assert led["loader"] == "injected-test" and calls == [["n0_E"]] and led["arm_override_source"]["objectives"] == "top-level"


# --------------------------------------------------------------------------- #
# checklist 1 / 11: REAL-loader ingest of a fake __ALL__ methods_E wave copied from one n0_E run
# --------------------------------------------------------------------------- #

REAL_SCRIPT = r'''
import json, os, shutil, sys
import numpy as np, pandas as pd
root = sys.argv[1]
os.environ["ERCOT_ROOT"] = root
sys.path.insert(0, os.path.join(root, "analysis", "methods_E"))
import common_E as ce, acquire_E as ae, wave_writer_E as ww
cfg = ce.load_config(root)
lane = ae.Lane(root, cfg, "qnehvi", 0)
out = {"loader": lane.loader_source, "configs": lane.configs_source, "n0_tier": lane.n0_tier}
try:                                                 # live E-D7 decided (72 D1) -> every Part B assert passes
    lb = ae.Lane(root, dict(cfg, part="B"), "qnehvi", 0); out["partB"] = "PASS" if lb.preflight else "no preflight"
except (RuntimeError, AssertionError) as ex:
    out["partB"] = str(ex)
pf = ae.part_b_preflight(lane)                      # the live V1 / E1 memberships (72 item 13)
out["preflight"] = {o: all(v for k, v in m.items() if k != "design_space_status") for o, m in pf["objectives"].items()}
X0, U0, Y0, m0, _ = lane.start_set()
q = cfg["q"]
wave = lane.wave(1)
u1 = U0.loc["n0_E:1"].to_numpy(float)
U = np.tile(u1, (q, 1))
wdir = ww.build_round_wave(root, lane.ds, wave, U, manifest_extra={"methods_arm": "qnehvi", "seed_id": 0, "methods_round": 1,
                           "acq": "qnehvi", "acq_seed": 1}, pred_mean=np.tile(Y0.loc["n0_E:1"].to_numpy(float), (q, 1)),
                           pred_sd=np.full((q, 2), 1.0), objectives=lane.objectives, transforms=["std", "std"],
                           replicate_of=["n0_E:1"] + [""] * (q - 1))
src = os.path.join(root, "extracts", "n0_E", "run_index_1")
for i in range(1, q + 1):
    shutil.copytree(src, os.path.join(root, "extracts", wave, f"run_index_{i}"))
os.makedirs(lane.dir, exist_ok=True)
rec = {"1": {"round": 1, "wave": wave, "designs_u": U.tolist(), "designs_mw": lane.ds.u_to_mw(U).tolist(),
             "replicate_slots": [{"slot": i, "of": "n0_E:1", "kind": "evaluated", "dist_u": 0.0, "exact": True} for i in range(1, q + 1)]}}
json.dump(rec, open(os.path.join(lane.dir, "round_records.json"), "w"))
dm = pd.read_csv(os.path.join(wdir, "design_matrix.csv"), dtype={"replicate_of": str})
out["replicate_of"] = dm["replicate_of"].tolist()
ok, why, info = ae.ingest_gate(lane, 1)
out["ingest"] = [bool(ok), why, info]
X, Uw, Y, meta = lane._load([wave])
out["load"] = {"n": int(len(X)), "finite": bool(np.isfinite(Y.to_numpy(float)).all()), "R1": meta["R1"].astype(float).tolist(),
               "refused": meta.attrs.get("n_refused"), "Y1": Y.iloc[0].tolist(), "Y0": Y0.loc["n0_E:1"].tolist(),
               "u_ok": bool(np.allclose(Uw.to_numpy(float), U, atol=1e-12))}
acc = lane.accumulated(1)
out["acc"] = {"n": int(len(acc["X"])), "unique": bool(acc["X"].index.is_unique), "n_hv": int(acc["hv"].sum())}
fl = ae.round_flags(lane, 1)
out["flags"] = {"R3": fl["R3"], "N3": fl["N3"], "N1_off": fl["N1_off"], "evaluated": fl["evaluated"], "src": fl["source"]["1"],
                "v1": fl["values"]["1"]}
Yk = Y.sort_index(key=lambda s: [int(k.split(":")[1]) for k in s])
cal, c2, c3 = ae._calibration(lane, 1, Yk, replicate_slots=list(range(1, q + 1)))
out["calib"] = {"V1": cal["V1"], "c2": bool(c2), "c3": bool(c3)}
print("RESULT " + json.dumps(out))
'''


def _mirror_live_root(tmp):
    """A tmp ERCOT root that symlinks the live tree except: waves/ and extracts/ (real dirs of symlinks, so a fake
    wave can be added), analysis/methods_E (real dir of symlinks + a copied arms_E.json with n0_tier_provisional
    so a Part A lane can select the 48 starts; the live committed_configs has E-D7_decided null)."""
    root = os.path.join(tmp, "ercot")
    os.makedirs(root)
    for name in os.listdir(ERCOT):
        if name in ("waves", "extracts", "analysis", "__pycache__"):
            continue
        os.symlink(os.path.join(ERCOT, name), os.path.join(root, name))
    for sub in ("waves", "extracts", "analysis"):
        os.makedirs(os.path.join(root, sub))
        for name in os.listdir(ERCOT / sub):
            if sub == "analysis" and name == "methods_E":
                continue
            if name.startswith("methods_E_"):                # the REAL lanes' waves / extracts stay out of the mirror
                continue
            os.symlink(os.path.join(ERCOT, sub, name), os.path.join(root, sub, name))
    me = os.path.join(root, "analysis", "methods_E")
    os.makedirs(me)
    for name in os.listdir(ME):
        if name in ("arms_E.json", "__pycache__") or os.path.isdir(ME / name):
            continue
        os.symlink(os.path.join(ME, name), os.path.join(me, name))
    cfg = json.load(open(ME / "arms_E.json"))
    cfg["part"] = "A"                                        # the lane is built in Part A; Part B is tried explicitly
    cfg["n0_tier_provisional"] = 48                          # unused once E-D7 is decided (72 D1); kept for a null file
    json.dump(cfg, open(os.path.join(me, "arms_E.json"), "w"), indent=1)
    return root


def test_real_loader_ingest_fake_all_wave_from_one_n0_run(tmp_path):
    if not (ERCOT / "extracts" / "n0_E" / "run_index_1" / "overall.csv").is_file():
        pytest.skip("live n0_E extracts not present")
    root = _mirror_live_root(str(tmp_path))
    r = subprocess.run([PY, "-c", REAL_SCRIPT, root], capture_output=True, text=True, cwd=str(tmp_path),
                       env={**os.environ, "ERCOT_ROOT": root})
    assert r.returncode == 0, r.stderr[-4000:]
    out = json.loads([ln for ln in r.stdout.splitlines() if ln.startswith("RESULT ")][-1][7:])
    q = json.load(open(ME / "arms_E.json"))["q"]
    assert out["loader"] == "real" and out["configs"] == "real" and out["n0_tier"] == 48
    assert out["partB"] == "PASS", out["partB"]                                     # 72 D1: E-D7 = 48 -> Part B asserts pass
    assert out["preflight"] == {"V1": True, "E1": True}                             # 72 item 13 on the live files
    assert out["replicate_of"] == ["n0_E:1"] + [f"{'methods_E_qnehvi_s0_r1'}:1"] * (q - 1)
    assert out["ingest"][0], out["ingest"]
    ld = out["load"]
    assert ld["n"] == q and ld["finite"] and ld["R1"] == [0.0] * q and ld["refused"] == 0 and ld["u_ok"]
    assert ld["Y1"] == ld["Y0"]                                                    # the copied run reproduces n0_E:1's objectives
    assert out["acc"] == {"n": 48 + q, "unique": True, "n_hv": 48 + q}
    fl = out["flags"]
    assert fl["evaluated"] == q and fl["src"].startswith("pool_objectives.pool_row") and fl == {**fl, "R3": False, "N3": False, "N1_off": False}
    assert fl["v1"]["R3"] == 0.0 and 90000 < fl["v1"]["N3"] < 91000 and fl["v1"]["N1_off"] == fl["v1"]["N1"] - fl["v1"]["N4"]
    c = out["calib"]["V1"]
    assert c["n_replicate"] == q and c["cov95"] == q and c["q"] == q and not out["calib"]["c2"] and not out["calib"]["c3"]


# --------------------------------------------------------------------------- #
# D4 on the REAL botorch path: reoptimize_slot (q = 1, X_pending) returns a new in-box design with acq before / after
# --------------------------------------------------------------------------- #

def test_reoptimize_slot_real_botorch_path():
    import importlib.util
    spec = importlib.util.spec_from_file_location("qnehvi_E_live72", ME / "qnehvi_E.py")    # the live file, never a scratch copy
    qe = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qe)
    rng = np.random.default_rng(0)
    U = rng.uniform(0.2, 1.0, size=(12, 3))
    Y = np.column_stack([U.sum(1), (1 - U).sum(1) + 0.3 * U[:, 0]])
    res = qe.propose(U, Y, Y.max(0) + 0.5, [("m52", "std", "inferred", "none")] * 2, [1e-9, 1e-9], seed=5,
                     q=3, qcfg={"num_restarts": 2, "raw_samples": 32, "mc_samples": 16}, log=lambda *_: None)
    assert res["_acq"] is not None and res["pred_mean_train"].shape == (12, 2) and res["u_batch"].shape == (3, 3)
    before = res["u_batch"].copy()
    r = qe.reoptimize_slot(res, 1, seed=5 + 1000 + 2, log=lambda *_: None)
    assert r["u"].shape == (3,) and np.all(r["u"] >= 0) and np.all(r["u"] <= 1) and r["seed"] == 1007
    assert np.isfinite(r["acq_before"]) and np.isfinite(r["acq_after"]) and r["pred_mean"].shape == (2,) and r["pred_sd"].shape == (2,)
    assert set(r["bound_snaps"]) >= {"to_0", "to_1"} and not np.any((r["u"] > 0) & (r["u"] < 1e-9))
    assert np.array_equal(res["u_batch"], before)                         # the caller replaces the slot, not the optimizer
    assert res["_acq"].X_pending is None                                  # X_pending restored after the call
    r2 = qe.reoptimize_slot(res, 1, seed=1007, log=lambda *_: None)
    assert np.allclose(r2["u"], r["u"]) and r2["acq_after"] == pytest.approx(r["acq_after"], rel=1e-6)   # seeded, repeatable


# --------------------------------------------------------------------------- #
# 72 phase 2a.1 (BLOCKER): the array's job logs must land where the collector globs them
# --------------------------------------------------------------------------- #

def test_array_qsub_o_dir_matches_collector_glob_and_row_count(scratch):
    root, ae, cfg = scratch()
    lane = _lane(ae, root, cfg)
    ae.cmd_init(lane)
    ae.propose_round(lane, 1)
    wave = lane.wave(1)
    waves_dir = os.path.join(root, "waves")
    wdir = os.path.join(waves_dir, wave)
    import submit_state_E as ss
    lines = []
    ss.run(root, execute=False, hold=False, out=lines.append)
    arr = [ln for ln in lines if f"{wave}_array" in ln and ln.strip().startswith("qsub")]
    assert len(arr) == 1
    argv = arr[0].split()
    i_o = argv.index("-o")
    assert argv[i_o + 1] == wdir and argv[argv.index("-j") + 1] == "y" and argv[argv.index("-wd") + 1] == waves_dir
    assert argv[argv.index("-t") + 1] == f"1-{cfg['q']}"
    # the collector's JOBLOG line (generated template) resolves against the directory -o points to
    import wave_writer_E as ww
    paths = ww.write_templates(root, out_dir=os.path.join(root, "analysis", "methods_E"))
    col = open(paths["methods_E_collect.sh"]).read()
    joblog_line = next(ln for ln in col.splitlines() if ln.strip().startswith("JOBLOG="))
    assert '"$WAVE_DIR"/"$WAVE"_array.o*."$i"' in joblog_line
    fake = os.path.join(argv[i_o + 1], f"{wave}_array.o123456.3")           # what SGE writes under -o <dir> for task 3
    open(fake, "w").write("IDENTITY from GAP_DECISION.json: ruc_mipgap=0.001 ruc_time_limit=1200.0 (x)\nMETHODS_E_START x epoch=1\nMETHODS_E_END x epoch=5\n")
    script = f'WAVES_DIR={waves_dir!r}; WAVE={wave!r}; WAVE_DIR="$WAVES_DIR/$WAVE"; i=3\n{joblog_line}\necho "JOBLOG=$JOBLOG"'
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.strip() == f"JOBLOG={fake}", (r.stdout, r.stderr)
    script2 = script.replace("i=3", "i=4")
    assert subprocess.run(["bash", "-c", script2], capture_output=True, text=True).stdout.strip() == "JOBLOG="
    # a log written where the pre-2a.1 submission put it (waves/, no -o) is NOT found: the bug the -o fixes
    stray = os.path.join(waves_dir, f"{wave}_array.o123456.4")
    open(stray, "w").write("x\n")
    assert subprocess.run(["bash", "-c", script2], capture_output=True, text=True).stdout.strip() == "JOBLOG="
    # row-count assert before -t 1-q
    dm = os.path.join(wdir, "design_matrix.csv")
    rows = open(dm).read().splitlines()
    open(dm, "w").write("\n".join(rows[:-1]) + "\n")
    with pytest.raises(AssertionError, match="design_matrix.csv has 7 rows"):
        ss.run(root, execute=False, hold=False, out=lambda *_: None)
    open(dm, "w").write("\n".join(rows) + "\n")
    ss.run(root, execute=False, hold=False, out=lambda *_: None)
    assert not os.path.exists(os.environ["SHIM_LOG"])


def test_emu_cfg_pins_its_own_settings():
    sys.path.insert(0, str(ERCOT / "analysis" / "emulator_E"))
    import emulator_E as em
    cfg = em.emu_cfg(next(iter(em.VARIANTS)), next(iter(em.SCEN)))
    assert cfg["q"] == 8 and cfg["hold_after_round"] is None and cfg["arms"]["qnehvi"]["seed_ids"] == [0, 1, 2, 3, 4]
    assert cfg["part"] == "EMULATOR"


# --------------------------------------------------------------------------- #
# tx123 9dfae7e / b6b34d7: the Python repo lock is the same file the shell scripts flock (git rev-parse --git-dir)
# --------------------------------------------------------------------------- #

def test_repo_lock_path_matches_shell_git_dir(scratch, tmp_path):
    root, ae, cfg = scratch()
    repo = os.path.abspath(os.path.join(root, "..", ".."))
    shell = subprocess.run(["bash", "-c", f'echo "$(git -C {repo!r} rev-parse --git-dir)/methods_E.flock"'],
                           capture_output=True, text=True).stdout.strip()
    want = shell if os.path.isabs(shell) else os.path.join(repo, shell)
    assert os.path.normpath(ae.lock_path(root)) == os.path.normpath(want) and want.endswith(".git/methods_E.flock")
    with ae.repo_lock(root):
        assert os.path.isfile(ae.lock_path(root))
    # a git WORKTREE (the CRC clone): .git is a pointer file; both sides resolve into <main>/.git/worktrees/<name>/
    wt = str(tmp_path / "wt")
    subprocess.run(["git", "-C", repo, "worktree", "add", "-q", "--detach", wt], check=True, capture_output=True)
    wt_root = os.path.join(wt, "trial_0826", "ercot")
    assert os.path.isfile(os.path.join(wt, ".git"))
    shell_wt = subprocess.run(["bash", "-c", f'echo "$(git -C {wt!r} rev-parse --git-dir)/methods_E.flock"'],
                              capture_output=True, text=True).stdout.strip()
    got = ae.lock_path(wt_root)
    assert os.path.normpath(got) == os.path.normpath(shell_wt) and "/.git/worktrees/" in got.replace(os.sep, "/")
    with ae.repo_lock(wt_root):
        assert os.path.isfile(got)
    # no git at all -> <repo_root>/methods_E.flock (scratch without git)
    bare = str(tmp_path / "nogit" / "trial_0826" / "ercot")
    os.makedirs(bare)
    assert ae.lock_path(bare) == os.path.join(str(tmp_path / "nogit"), "methods_E.flock")
