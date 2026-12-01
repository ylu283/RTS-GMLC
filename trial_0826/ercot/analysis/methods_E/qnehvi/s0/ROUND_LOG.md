# methods_E arm qnehvi seed_id 0 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['V1', 'E1'])

Ledger: `analysis/methods_E/qnehvi/s0/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5: moot under tau_exact = 0 -> cap-only (AMENDMENT 2026-11-30, PROVISIONAL); gain / tau_res is report-only.
Halts ONLY per plan 1.2/1.3 (HALT_FOR_DECISION.md); HOLD_FOR_KAY_r<k>.md (72 D10) holds submission only.
Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch analysis/methods_E/qnehvi/s0/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_qnehvi_s0_r1)
- proposed_at: "2026-11-30T19:57:35+00:00"
- wave: "methods_E_qnehvi_s0_r1"
- acq: "qnehvi"
- acq_seed: 20261007
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261007, "dtype": "float64", "bound_snaps": {"to_0": 1, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.6479, "E1": 0.9161}
- noise_raw: {"V1": 17368.43756969241, "E1": 190819.602828824}
- predictions: "waves/methods_E_qnehvi_s0_r1/predictions.csv"
- reopt_slots: {}
- replicate_slots: []
- n_replicate_slots: 0
- replicate_review: false
- replicate_of: ["", "", "", "", "", "", "", "", "", "", "", ""]
- cross_arm_duplicates: {"total": 0, "by_lane": {}, "note": "72 D7 deferred: both arms run in full; a duplicate is the first multi-site exact-replicate check"}
- graded_at: "2026-12-01T10:01:28+00:00"
- n_train: 60
- n_hv: 60
- cumulative_hv: 146586572606456.47
- gain: 45668953276572.125
- gain_tau_joint: null
- would_stop_joint: false
- gain_tau_marginal: null
- would_stop_marginal: false
- joint_vs_marginal: {"ratio_joint_over_marginal": null, "agree": true, "fires": {"joint": false, "marginal": false}}
- first_fire_round: {"tau_joint": null, "tau_marginal": null}
- n_outside_ref: 0
- violations: []
- suspects: []
- r2_flag: false
- r2_max_mwh: 169.072987
- flags: {"evaluated": 12, "of": 12, "values": {"1": {"R3": 0.0, "N3": 90953.570996, "N1": 36000.0, "N4": 5090.0, "N1_off": 30910.0, "dN1_off": 160.0}, "2": {"R3": 0.0, "N3": 90949.497531, "N1": 35747.0, "N4": 4925.0, "N1_off": 30822.0, "dN1_off": 72.0}, "3": {"R3": 0.0, "N3": 90957.428345, "N1": 34612.0, "N4": 3824.0, "N1_off": 30788.0, "dN1_off": 38.0}, "4": {"R3": 0.0, "N3": 90950.67280799999, "N1": 35288.0, "N4": 4576.0, "N1_off": 30712.0, "dN1_off": -38.0}, "5": {"R3": 0.0, "N3": 90950.512045, "N1": 35904.0, "N4": 5015.0, "N1_off": 30889.0, "dN1_off": 139.0}, "6": {"R3": 0.0, "N3": 90959.1762, "N1": 34861.0, "N4": 4162.0, "N1_off": 30699.0, "dN1_off": -51.0}, "7": {"R3": 0.0, "N3": 90952.230518, "N1": 34552.0, "N4": 3579.0, "N1_off": 30973.0, "dN1_off": 223.0}, "8": {"R3": 0.0, "N3": 90954.801052, "N1": 35524.0, "N4": 4904.0, "N1_off": 30620.0, "dN1_off": -130.0}, "9": {"R3": 0.0, "N3": 90953.196607, "N1": 35392.0, "N4": 4664.0, "N1_off": 30728.0, "dN1_off": -22.0}, "10": {"R3": 0.0, "N3": 90950.356628, "N1": 35909.0, "N4": 5050.0, "N1_off": 30859.0, "dN1_off": 109.0}, "11": {"R3": 0.0, "N3": 90952.79385, "N1": 35968.0, "N4": 5129.0, "N1_off": 30839.0, "dN1_off": 89.0}, "12": {"R3": 0.0, "N3": 90950.683747, "N1": 34870.0, "N4": 4011.0, "N1_off": 30859.0, "dN1_off": 109.0}}, "source": {"1": "pool_objectives.pool_row (slim tables)", "2": "pool_objectives.pool_row (slim tables)", "3": "pool_objectives.pool_row (slim tables)", "4": "pool_objectives.pool_row (slim tables)", "5": "pool_objectives.pool_row (slim tables)", "6": "pool_objectives.pool_row (slim tables)", "7": "pool_objectives.pool_row (slim tables)", "8": "pool_objectives.pool_row (slim tables)", "9": "pool_objectives.pool_row (slim tables)", "10": "pool_objectives.pool_row (slim tables)", "11": "pool_objectives.pool_row (slim tables)", "12": "pool_objectives.pool_row (slim tables)"}, "thresholds": {"R3_mwh": 1.0, "N3_mwh": 90973.7, "N1_off_base": 30750.0, "N1_off_flag_a_line_h": 462.7}, "R3": false, "N3": false, "N1_off": false, "N1_off_b_c": "not evaluated in the machinery (per-line data; analysis-time, design space 8.8)", "max": {"R3": 0.0, "N3": 90959.1762, "dN1_off": 223.0}}
- calibration: {"V1": {"mean_z": 1.035, "rms_z": 1.705, "cov95": 9, "n_abs_z_gt3": 2, "transform": "std", "cov95_new": 9, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}, "E1": {"mean_z": -0.233, "rms_z": 1.49, "cov95": 10, "n_abs_z_gt3": 0, "transform": "std", "cov95_new": 10, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}}
- C2_review: false
- C3_review: false
- replicate_c2: false
- halt: null
- decision: "graded (record_only) -> r2"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 52.85438687552646, "gap_second_nats": 9.459363070618565e-09, "n_within_tol": 12, "n_failed": 0, "map_total": -20.024637084618575, "noise_sd_raw": 190819.6028288239, "noise_over_sigma_c": 0.6107737330161715}}
- qnehvi_seconds: 6.9
- reproposal_radius_u: 0.05
- r1_shared_designs_with_seed: {}
- gain_tau_res: 102.07317671174116
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [23.798, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [0.000, 250.600, 143.422, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 250.600, 0.000, 185.400, 579.000, 0.000]
    - [0.000, 250.600, 0.000, 185.400, 579.000, 746.400]
    - [74.787, 250.600, 207.491, 185.400, 579.000, 746.400]
    - [0.000, 250.600, 0.000, 185.400, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 522.123]
    - [0.000, 0.000, 0.000, 185.400, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [0.000, 250.600, 65.981, 185.400, 579.000, 746.400]
- incumbents (72 D6; non-dominated subset of the pre-round GP posterior MEAN over the evaluated HV-eligible designs; K1 = max chord distance, K2 = closest to utopia (68); n_replicates = evaluated designs equal to 1e-10 in u; n_candidates 48):
    | key | u | posterior mean ['V1', 'E1'] | observed | n_replicates | knee |
    |---|---|---|---|---|---|
    | n0_E:14 | [0.630567, 0.91528, 0.808982, 0.001044, 0.799098, 0.991525] | ['1.41429e+06', '8.15863e+09'] | ['1.40914e+06', '8.15863e+09'] | 1 |  |
    | n0_E:7 | [0.868423, 0.286199, 0.879066, 0.761299, 0.484367, 0.933703] | ['1.54126e+06', '8.15862e+09'] | ['1.54e+06', '8.15863e+09'] | 1 |  |
    | n0_E:10 | [0.80744, 0.577017, 0.284521, 0.683479, 0.727039, 0.811002] | ['1.57203e+06', '8.1526e+09'] | ['1.57838e+06', '8.1526e+09'] | 1 |  |
    | n0_E:17 | [0.192861, 0.060195, 0.259493, 0.794492, 0.952716, 0.94627] | ['1.86036e+06', '8.12945e+09'] | ['1.85903e+06', '8.12945e+09'] | 1 | K1+K2 |
    | n0_E:37 | [0.289399, 0.308884, 0.016924, 0.278287, 0.974574, 0.839345] | ['2.04191e+06', '8.12809e+09'] | ['2.0422e+06', '8.1281e+09'] | 1 |  |
    | n0_E:24 | [0.072122, 0.602094, 0.036221, 0.925818, 0.848117, 0.679052] | ['2.11791e+06', '8.12673e+09'] | ['2.11686e+06', '8.12673e+09'] | 1 |  |
    | n0_E:26 | [0.838224, 0.965631, 0.098081, 0.449758, 0.921052, 0.053252] | ['2.50717e+06', '8.12125e+09'] | ['2.50799e+06', '8.12124e+09'] | 1 |  |
    | n0_E:45 | [0.476003, 0.002623, 0.900912, 0.051765, 0.071883, 0.6628] | ['3.04935e+06', '8.11776e+09'] | ['3.04443e+06', '8.11774e+09'] | 1 |  |
    | n0_E:5 | [0.275976, 0.070628, 0.579784, 0.718825, 0.831032, 0.008969] | ['3.2017e+06', '8.10764e+09'] | ['3.20357e+06', '8.10763e+09'] | 1 |  |
- realized Y (['V1', 'E1']):
    - [3.65422e+06, 8.08543e+09]
    - [2.87744e+06, 8.09942e+09]
    - [1.44021e+06, 8.14596e+09]
    - [2.05485e+06, 8.1106e+09]
    - [3.08409e+06, 8.09451e+09]
    - [1.6199e+06, 8.12901e+09]
    - [1.3247e+06, 8.16271e+09]
    - [2.69808e+06, 8.10126e+09]
    - [2.36416e+06, 8.109e+09]
    - [3.30145e+06, 8.08749e+09]
    - [3.72418e+06, 8.08209e+09]
    - [1.529e+06, 8.1378e+09]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_qnehvi_s0_r2)
- proposed_at: "2026-12-01T10:01:38+00:00"
- wave: "methods_E_qnehvi_s0_r2"
- acq: "qnehvi"
- acq_seed: 20261008
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261008, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.6873, "E1": 1.0374}
- noise_raw: {"V1": 19408.7226078059, "E1": 226246.013994295}
- predictions: "waves/methods_E_qnehvi_s0_r2/predictions.csv"
- reopt_slots: {}
- replicate_slots: []
- n_replicate_slots: 0
- replicate_review: false
- replicate_of: ["", "", "", "", "", "", "", "", "", "", "", ""]
- cross_arm_duplicates: {"total": 0, "by_lane": {"qnehvi_B:s0:r2": {"wave": "methods_E_qnehviB_s0_r2", "count": 0, "pairs_this_other": [], "u": []}}, "note": "72 D7 deferred: both arms run in full; a duplicate is the first multi-site exact-replicate check"}
- hold: {"lane_file": "analysis/methods_E/qnehvi/s0/HOLD_FOR_KAY_r2.md", "wave_marker": "waves/methods_E_qnehvi_s0_r2/HOLD_FOR_KAY", "hold_after_round": 1}
- n_train: 60
- decision: "proposed (HOLD_FOR_KAY)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 6.735514546107879e-08, "n_within_tol": 16, "n_failed": 0, "map_total": -1.080203484368674, "noise_sd_raw": 226246.01399429512, "noise_over_sigma_c": 0.7241662832265958}}
- qnehvi_seconds: 7.5
- reproposal_radius_u: 0.05
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 96.883, 0.000, 185.400, 579.000, 746.400]
    - [338.600, 109.430, 89.952, 139.820, 579.000, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 0.000, 0.000, 746.400]
    - [338.600, 5.345, 92.866, 185.400, 579.000, 746.400]
    - [338.600, 250.600, 140.746, 24.865, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 41.253, 746.400]
    - [338.600, 250.600, 0.000, 70.005, 579.000, 746.400]
    - [0.000, 154.708, 0.000, 185.400, 579.000, 746.400]
    - [338.600, 117.066, 123.642, 158.011, 579.000, 746.400]
    - [0.000, 250.600, 0.000, 0.000, 579.000, 0.000]
    - [338.600, 0.000, 0.000, 0.000, 0.000, 746.400]
- incumbents (72 D6; non-dominated subset of the pre-round GP posterior MEAN over the evaluated HV-eligible designs; K1 = max chord distance, K2 = closest to utopia (68); n_replicates = evaluated designs equal to 1e-10 in u; n_candidates 60):
    | key | u | posterior mean ['V1', 'E1'] | observed | n_replicates | knee |
    |---|---|---|---|---|---|
    | methods_E_qnehvi_s0_r1:7 | [0.220872, 1.0, 0.774218, 1.0, 1.0, 1.0] | ['1.31824e+06', '8.16269e+09'] | ['1.3247e+06', '8.16271e+09'] | 1 |  |
    | n0_E:14 | [0.630567, 0.91528, 0.808982, 0.001044, 0.799098, 0.991525] | ['1.41999e+06', '8.15864e+09'] | ['1.40914e+06', '8.15863e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:3 | [0.0, 1.0, 0.535156, 1.0, 1.0, 1.0] | ['1.44503e+06', '8.14599e+09'] | ['1.44021e+06', '8.14596e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:12 | [0.0, 1.0, 0.246196, 1.0, 1.0, 1.0] | ['1.52349e+06', '8.13772e+09'] | ['1.529e+06', '8.1378e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:6 | [0.0, 1.0, 0.0, 1.0, 1.0, 1.0] | ['1.62792e+06', '8.12907e+09'] | ['1.6199e+06', '8.12901e+09'] | 1 |  |
    | n0_E:37 | [0.289399, 0.308884, 0.016924, 0.278287, 0.974574, 0.839345] | ['2.03926e+06', '8.12807e+09'] | ['2.0422e+06', '8.1281e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:4 | [0.0, 0.0, 0.0, 1.0, 1.0, 1.0] | ['2.05677e+06', '8.11061e+09'] | ['2.05485e+06', '8.1106e+09'] | 1 | K1+K2 |
    | methods_E_qnehvi_s0_r1:9 | [0.0, 0.0, 0.0, 1.0, 1.0, 0.699521] | ['2.36658e+06', '8.109e+09'] | ['2.36416e+06', '8.109e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:8 | [0.0, 1.0, 0.0, 1.0, 0.0, 1.0] | ['2.69863e+06', '8.10127e+09'] | ['2.69808e+06', '8.10126e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:2 | [1.0, 0.0, 0.0, 1.0, 1.0, 0.0] | ['2.87406e+06', '8.09943e+09'] | ['2.87744e+06', '8.09942e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:5 | [0.0, 1.0, 0.0, 1.0, 1.0, 0.0] | ['3.08512e+06', '8.09451e+09'] | ['3.08409e+06', '8.09451e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:10 | [0.0, 0.0, 0.0, 1.0, 0.0, 1.0] | ['3.29386e+06', '8.0875e+09'] | ['3.30145e+06', '8.08749e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:1 | [0.070285, 0.0, 0.0, 1.0, 1.0, 0.0] | ['3.65045e+06', '8.08525e+09'] | ['3.65422e+06', '8.08543e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:11 | [0.0, 0.0, 0.0, 1.0, 1.0, 0.0] | ['3.71698e+06', '8.08225e+09'] | ['3.72418e+06', '8.08209e+09'] | 1 |  |
<!-- END r2 -->
