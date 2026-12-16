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
- graded_at: "2026-12-15T14:41:08+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 150063892656554.38
- gain: 3477320050097.9062
- gain_tau_joint: null
- would_stop_joint: false
- gain_tau_marginal: null
- would_stop_marginal: false
- joint_vs_marginal: {"ratio_joint_over_marginal": null, "agree": true, "fires": {"joint": false, "marginal": false}}
- first_fire_round: {"tau_joint": null, "tau_marginal": null}
- n_outside_ref: 2
- violations: []
- suspects: []
- r2_flag: false
- r2_max_mwh: 175.137023
- flags: {"evaluated": 12, "of": 12, "values": {"1": {"R3": 0.0, "N3": 90949.731046, "N1": 35148.0, "N4": 4399.0, "N1_off": 30749.0, "dN1_off": -1.0}, "2": {"R3": 0.0, "N3": 90951.087065, "N1": 34543.0, "N4": 3611.0, "N1_off": 30932.0, "dN1_off": 182.0}, "3": {"R3": 0.0, "N3": 90953.96876100001, "N1": 34775.0, "N4": 3999.0, "N1_off": 30776.0, "dN1_off": 26.0}, "4": {"R3": 0.0, "N3": 90951.419536, "N1": 36107.0, "N4": 5134.0, "N1_off": 30973.0, "dN1_off": 223.0}, "5": {"R3": 0.0, "N3": 90951.77616499999, "N1": 34640.0, "N4": 3737.0, "N1_off": 30903.0, "dN1_off": 153.0}, "6": {"R3": 0.0, "N3": 90950.681366, "N1": 34443.0, "N4": 3546.0, "N1_off": 30897.0, "dN1_off": 147.0}, "7": {"R3": 0.0, "N3": 90952.077499, "N1": 35839.0, "N4": 4991.0, "N1_off": 30848.0, "dN1_off": 98.0}, "8": {"R3": 0.0, "N3": 90952.823369, "N1": 34490.0, "N4": 3636.0, "N1_off": 30854.0, "dN1_off": 104.0}, "9": {"R3": 0.0, "N3": 90955.88648700001, "N1": 35043.0, "N4": 4312.0, "N1_off": 30731.0, "dN1_off": -19.0}, "10": {"R3": 0.0, "N3": 90956.220036, "N1": 34549.0, "N4": 3558.0, "N1_off": 30991.0, "dN1_off": 241.0}, "11": {"R3": 0.0, "N3": 90953.226403, "N1": 35868.0, "N4": 5058.0, "N1_off": 30810.0, "dN1_off": 60.0}, "12": {"R3": 0.0, "N3": 90955.172027, "N1": 35759.0, "N4": 4940.0, "N1_off": 30819.0, "dN1_off": 69.0}}, "source": {"1": "pool_objectives.pool_row (slim tables)", "2": "pool_objectives.pool_row (slim tables)", "3": "pool_objectives.pool_row (slim tables)", "4": "pool_objectives.pool_row (slim tables)", "5": "pool_objectives.pool_row (slim tables)", "6": "pool_objectives.pool_row (slim tables)", "7": "pool_objectives.pool_row (slim tables)", "8": "pool_objectives.pool_row (slim tables)", "9": "pool_objectives.pool_row (slim tables)", "10": "pool_objectives.pool_row (slim tables)", "11": "pool_objectives.pool_row (slim tables)", "12": "pool_objectives.pool_row (slim tables)"}, "thresholds": {"R3_mwh": 1.0, "N3_mwh": 90973.7, "N1_off_base": 30750.0, "N1_off_flag_a_line_h": 462.7}, "R3": false, "N3": false, "N1_off": false, "N1_off_b_c": "not evaluated in the machinery (per-line data; analysis-time, design space 8.8)", "max": {"R3": 0.0, "N3": 90956.220036, "dN1_off": 241.0}}
- calibration: {"V1": {"mean_z": 0.224, "rms_z": 1.004, "cov95": 11, "n_abs_z_gt3": 0, "transform": "std", "cov95_new": 11, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}, "E1": {"mean_z": 1.141, "rms_z": 1.499, "cov95": 9, "n_abs_z_gt3": 0, "transform": "std", "cov95_new": 9, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}}
- C2_review: false
- C3_review: false
- replicate_c2: false
- halt: null
- decision: "graded (record_only) -> r3"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 6.735514546107879e-08, "n_within_tol": 16, "n_failed": 0, "map_total": -1.080203484368674, "noise_sd_raw": 226246.01399429512, "noise_over_sigma_c": 0.7241662832265958}}
- qnehvi_seconds: 7.5
- reproposal_radius_u: 0.05
- gain_tau_res: 7.772043773532394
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
- realized Y (['V1', 'E1']):
    - [1.85902e+06, 8.1217e+09]
    - [1.32895e+06, 8.16094e+09]
    - [1.5108e+06, 8.13631e+09]
    - [3.76085e+06, 8.08114e+09]
    - [1.40346e+06, 8.14921e+09]
    - [1.28111e+06, 8.16674e+09]
    - [3.18007e+06, 8.09179e+09]
    - [1.34982e+06, 8.15437e+09]
    - [1.766e+06, 8.12518e+09]
    - [1.28848e+06, 8.16631e+09]
    - [3.53991e+06, 8.08832e+09]
    - [2.90985e+06, 8.09972e+09]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_qnehvi_s0_r3)
- proposed_at: "2026-12-15T14:41:18+00:00"
- wave: "methods_E_qnehvi_s0_r3"
- acq: "qnehvi"
- acq_seed: 20261009
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261009, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.6503, "E1": 1.0219}
- noise_raw: {"V1": 20771.16413957307, "E1": 316018.9735695256}
- predictions: "waves/methods_E_qnehvi_s0_r3/predictions.csv"
- reopt_slots: {}
- replicate_slots: []
- n_replicate_slots: 0
- replicate_review: false
- replicate_of: ["", "", "", "", "", "", "", "", "", "", "", ""]
- cross_arm_duplicates: {"total": 0, "by_lane": {}, "note": "72 D7 deferred: both arms run in full; a duplicate is the first multi-site exact-replicate check"}
- graded_at: "2026-12-16T07:06:47+00:00"
- n_train: 84
- n_hv: 84
- cumulative_hv: 152914890348932.06
- gain: 2850997692377.6875
- gain_tau_joint: null
- would_stop_joint: false
- gain_tau_marginal: null
- would_stop_marginal: false
- joint_vs_marginal: {"ratio_joint_over_marginal": null, "agree": true, "fires": {"joint": false, "marginal": false}}
- first_fire_round: {"tau_joint": null, "tau_marginal": null}
- n_outside_ref: 2
- violations: []
- suspects: []
- r2_flag: false
- r2_max_mwh: 142.258293
- flags: {"evaluated": 12, "of": 12, "values": {"1": {"R3": 0.0, "N3": 90952.674683, "N1": 35586.0, "N4": 4756.0, "N1_off": 30830.0, "dN1_off": 80.0}, "2": {"R3": 0.0, "N3": 90958.74049200001, "N1": 34550.0, "N4": 3670.0, "N1_off": 30880.0, "dN1_off": 130.0}, "3": {"R3": 0.0, "N3": 90953.058905, "N1": 34823.0, "N4": 3921.0, "N1_off": 30902.0, "dN1_off": 152.0}, "4": {"R3": 0.0, "N3": 90951.097287, "N1": 34640.0, "N4": 3762.0, "N1_off": 30878.0, "dN1_off": 128.0}, "5": {"R3": 0.0, "N3": 90952.62433500001, "N1": 34653.0, "N4": 3934.0, "N1_off": 30719.0, "dN1_off": -31.0}, "6": {"R3": 0.0, "N3": 90956.499027, "N1": 34338.0, "N4": 3594.0, "N1_off": 30744.0, "dN1_off": -6.0}, "7": {"R3": 0.0, "N3": 90950.850611, "N1": 35046.0, "N4": 4371.0, "N1_off": 30675.0, "dN1_off": -75.0}, "8": {"R3": 0.0, "N3": 90949.915561, "N1": 34761.0, "N4": 3858.0, "N1_off": 30903.0, "dN1_off": 153.0}, "9": {"R3": 0.0, "N3": 90953.678304, "N1": 35228.0, "N4": 4442.0, "N1_off": 30786.0, "dN1_off": 36.0}, "10": {"R3": 0.0, "N3": 90953.262094, "N1": 34600.0, "N4": 3608.0, "N1_off": 30992.0, "dN1_off": 242.0}, "11": {"R3": 0.0, "N3": 90951.559177, "N1": 34862.0, "N4": 3992.0, "N1_off": 30870.0, "dN1_off": 120.0}, "12": {"R3": 0.0, "N3": 90954.46607600001, "N1": 34877.0, "N4": 4102.0, "N1_off": 30775.0, "dN1_off": 25.0}}, "source": {"1": "pool_objectives.pool_row (slim tables)", "2": "pool_objectives.pool_row (slim tables)", "3": "pool_objectives.pool_row (slim tables)", "4": "pool_objectives.pool_row (slim tables)", "5": "pool_objectives.pool_row (slim tables)", "6": "pool_objectives.pool_row (slim tables)", "7": "pool_objectives.pool_row (slim tables)", "8": "pool_objectives.pool_row (slim tables)", "9": "pool_objectives.pool_row (slim tables)", "10": "pool_objectives.pool_row (slim tables)", "11": "pool_objectives.pool_row (slim tables)", "12": "pool_objectives.pool_row (slim tables)"}, "thresholds": {"R3_mwh": 1.0, "N3_mwh": 90973.7, "N1_off_base": 30750.0, "N1_off_flag_a_line_h": 462.7}, "R3": false, "N3": false, "N1_off": false, "N1_off_b_c": "not evaluated in the machinery (per-line data; analysis-time, design space 8.8)", "max": {"R3": 0.0, "N3": 90958.74049200001, "dN1_off": 242.0}}
- calibration: {"V1": {"mean_z": 0.099, "rms_z": 0.494, "cov95": 12, "n_abs_z_gt3": 0, "transform": "std", "cov95_new": 12, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}, "E1": {"mean_z": -0.283, "rms_z": 0.595, "cov95": 12, "n_abs_z_gt3": 0, "transform": "std", "cov95_new": 12, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}}
- C2_review: false
- C3_review: false
- replicate_c2: false
- halt: null
- decision: "graded (record_only) -> r4"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 6.800391361139191e-09, "n_within_tol": 16, "n_failed": 0, "map_total": 18.618387910237868, "noise_sd_raw": 316018.9735695257, "noise_over_sigma_c": 1.0115107951678555}}
- qnehvi_seconds: 8.0
- reproposal_radius_u: 0.05
- gain_tau_res: 6.372171253772098
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 0.000, 0.000, 0.000, 579.000, 746.400]
    - [254.707, 250.600, 0.000, 185.400, 579.000, 746.400]
    - [107.188, 250.600, 0.000, 185.400, 579.000, 746.400]
    - [178.141, 250.600, 0.000, 185.400, 579.000, 746.400]
    - [338.600, 0.000, 28.719, 185.400, 579.000, 746.400]
    - [276.407, 250.600, 21.578, 165.646, 579.000, 746.400]
    - [106.987, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [338.600, 71.328, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 250.600, 0.000, 0.000, 579.000, 746.400]
    - [232.417, 250.600, 42.710, 106.087, 579.000, 746.400]
    - [0.000, 250.600, 268.000, 0.000, 579.000, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 504.581, 746.400]
- incumbents (72 D6; non-dominated subset of the pre-round GP posterior MEAN over the evaluated HV-eligible designs; K1 = max chord distance, K2 = closest to utopia (68); n_replicates = evaluated designs equal to 1e-10 in u; n_candidates 72):
    | key | u | posterior mean ['V1', 'E1'] | observed | n_replicates | knee |
    |---|---|---|---|---|---|
    | methods_E_qnehvi_s0_r2:6 | [1.0, 1.0, 0.525172, 0.134115, 1.0, 1.0] | ['1.27939e+06', '8.1667e+09'] | ['1.28111e+06', '8.16674e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:10 | [1.0, 0.467142, 0.461352, 0.852271, 1.0, 1.0] | ['1.28237e+06', '8.16625e+09'] | ['1.28848e+06', '8.16631e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:2 | [1.0, 0.436672, 0.33564, 0.754152, 1.0, 1.0] | ['1.31801e+06', '8.16094e+09'] | ['1.32895e+06', '8.16094e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:8 | [1.0, 1.0, 0.0, 0.377587, 1.0, 1.0] | ['1.35732e+06', '8.15438e+09'] | ['1.34982e+06', '8.15437e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:5 | [1.0, 0.021329, 0.346514, 1.0, 1.0, 1.0] | ['1.40835e+06', '8.14923e+09'] | ['1.40346e+06', '8.14921e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:3 | [0.0, 1.0, 0.535156, 1.0, 1.0, 1.0] | ['1.44568e+06', '8.146e+09'] | ['1.44021e+06', '8.14596e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:3 | [1.0, 0.0, 0.0, 1.0, 1.0, 1.0] | ['1.51855e+06', '8.13632e+09'] | ['1.5108e+06', '8.13631e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:6 | [0.0, 1.0, 0.0, 1.0, 1.0, 1.0] | ['1.62544e+06', '8.12911e+09'] | ['1.6199e+06', '8.12901e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:9 | [0.0, 0.617351, 0.0, 1.0, 1.0, 1.0] | ['1.76093e+06', '8.12545e+09'] | ['1.766e+06', '8.12518e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:1 | [0.0, 0.386604, 0.0, 1.0, 1.0, 1.0] | ['1.86205e+06', '8.12133e+09'] | ['1.85902e+06', '8.1217e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:4 | [0.0, 0.0, 0.0, 1.0, 1.0, 1.0] | ['2.05475e+06', '8.11077e+09'] | ['2.05485e+06', '8.1106e+09'] | 1 | K1+K2 |
    | methods_E_qnehvi_s0_r1:9 | [0.0, 0.0, 0.0, 1.0, 1.0, 0.699521] | ['2.36623e+06', '8.10902e+09'] | ['2.36416e+06', '8.109e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:8 | [0.0, 1.0, 0.0, 1.0, 0.0, 1.0] | ['2.69882e+06', '8.10126e+09'] | ['2.69808e+06', '8.10126e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:2 | [1.0, 0.0, 0.0, 1.0, 1.0, 0.0] | ['2.87358e+06', '8.09945e+09'] | ['2.87744e+06', '8.09942e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:5 | [0.0, 1.0, 0.0, 1.0, 1.0, 0.0] | ['3.08827e+06', '8.09452e+09'] | ['3.08409e+06', '8.09451e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:7 | [0.0, 0.0, 0.0, 1.0, 0.071249, 1.0] | ['3.18026e+06', '8.09172e+09'] | ['3.18007e+06', '8.09179e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:10 | [0.0, 0.0, 0.0, 1.0, 0.0, 1.0] | ['3.29686e+06', '8.08756e+09'] | ['3.30145e+06', '8.08749e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:1 | [0.070285, 0.0, 0.0, 1.0, 1.0, 0.0] | ['3.65031e+06', '8.08508e+09'] | ['3.65422e+06', '8.08543e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:11 | [0.0, 0.0, 0.0, 1.0, 1.0, 0.0] | ['3.71709e+06', '8.08239e+09'] | ['3.72418e+06', '8.08209e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:4 | [0.0, 0.0, 0.0, 0.0, 0.0, 1.0] | ['3.75338e+06', '8.08116e+09'] | ['3.76085e+06', '8.08114e+09'] | 1 |  |
- realized Y (['V1', 'E1']):
    - [2.41367e+06, 8.1025e+09]
    - [1.34878e+06, 8.15396e+09]
    - [1.48094e+06, 8.14313e+09]
    - [1.40436e+06, 8.14877e+09]
    - [1.48216e+06, 8.1402e+09]
    - [1.31253e+06, 8.15784e+09]
    - [1.84566e+06, 8.1238e+09]
    - [1.4297e+06, 8.14536e+09]
    - [1.89302e+06, 8.11907e+09]
    - [1.34296e+06, 8.15796e+09]
    - [1.50319e+06, 8.14215e+09]
    - [1.55858e+06, 8.13416e+09]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_qnehvi_s0_r4)
- proposed_at: "2026-12-16T07:07:15+00:00"
- wave: "methods_E_qnehvi_s0_r4"
- acq: "qnehvi"
- acq_seed: 20261010
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261010, "dtype": "float64", "bound_snaps": {"to_0": 3, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.5927, "E1": 1.0215}
- noise_raw: {"V1": 20271.576787812428, "E1": 332674.16713454924}
- predictions: "waves/methods_E_qnehvi_s0_r4/predictions.csv"
- reopt_slots: {}
- replicate_slots: []
- n_replicate_slots: 0
- replicate_review: false
- replicate_of: ["", "", "", "", "", "", "", "", "", "", "", ""]
- cross_arm_duplicates: {"total": 0, "by_lane": {}, "note": "72 D7 deferred: both arms run in full; a duplicate is the first multi-site exact-replicate check"}
- n_train: 84
- decision: "proposed"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 7.66157626230779e-09, "n_within_tol": 16, "n_failed": 0, "map_total": 37.37361587505415, "noise_sd_raw": 332674.16713454924, "noise_over_sigma_c": 1.0648205945648375}}
- qnehvi_seconds: 9.6
- reproposal_radius_u: 0.05
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 250.600, 0.000, 185.400, 476.281, 746.400]
    - [338.600, 134.748, 0.000, 185.400, 560.335, 746.400]
    - [338.600, 250.600, 32.837, 158.713, 539.306, 746.400]
    - [338.600, 250.600, 0.000, 172.812, 550.182, 746.400]
    - [0.000, 0.000, 268.000, 0.000, 579.000, 746.400]
    - [338.600, 250.600, 46.259, 152.490, 537.892, 746.400]
    - [0.000, 0.000, 268.000, 0.000, 579.000, 0.000]
    - [338.600, 250.600, 20.799, 169.042, 525.176, 746.400]
    - [338.600, 250.600, 0.000, 185.400, 579.000, 627.257]
    - [0.000, 0.000, 34.015, 185.400, 579.000, 746.400]
    - [338.600, 250.600, 0.000, 185.400, 410.445, 746.400]
    - [338.600, 0.000, 204.008, 185.400, 573.432, 746.400]
- incumbents (72 D6; non-dominated subset of the pre-round GP posterior MEAN over the evaluated HV-eligible designs; K1 = max chord distance, K2 = closest to utopia (68); n_replicates = evaluated designs equal to 1e-10 in u; n_candidates 84):
    | key | u | posterior mean ['V1', 'E1'] | observed | n_replicates | knee |
    |---|---|---|---|---|---|
    | methods_E_qnehvi_s0_r2:6 | [1.0, 1.0, 0.525172, 0.134115, 1.0, 1.0] | ['1.28233e+06', '8.16672e+09'] | ['1.28111e+06', '8.16674e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:10 | [1.0, 0.467142, 0.461352, 0.852271, 1.0, 1.0] | ['1.28374e+06', '8.1661e+09'] | ['1.28848e+06', '8.16631e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:6 | [0.816324, 1.0, 0.080516, 0.893453, 1.0, 1.0] | ['1.31123e+06', '8.15814e+09'] | ['1.31253e+06', '8.15784e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:10 | [0.686406, 1.0, 0.159367, 0.572208, 1.0, 1.0] | ['1.33633e+06', '8.15773e+09'] | ['1.34296e+06', '8.15796e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:2 | [0.752236, 1.0, 0.0, 1.0, 1.0, 1.0] | ['1.34812e+06', '8.15375e+09'] | ['1.34878e+06', '8.15396e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:4 | [0.52611, 1.0, 0.0, 1.0, 1.0, 1.0] | ['1.40538e+06', '8.14912e+09'] | ['1.40436e+06', '8.14877e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:8 | [1.0, 0.284628, 0.0, 1.0, 1.0, 1.0] | ['1.43069e+06', '8.14526e+09'] | ['1.4297e+06', '8.14536e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:5 | [1.0, 0.0, 0.107162, 1.0, 1.0, 1.0] | ['1.48021e+06', '8.14029e+09'] | ['1.48216e+06', '8.1402e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:3 | [1.0, 0.0, 0.0, 1.0, 1.0, 1.0] | ['1.5182e+06', '8.13634e+09'] | ['1.5108e+06', '8.13631e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:12 | [1.0, 0.0, 0.0, 1.0, 0.87147, 1.0] | ['1.5624e+06', '8.13412e+09'] | ['1.55858e+06', '8.13416e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:6 | [0.0, 1.0, 0.0, 1.0, 1.0, 1.0] | ['1.62814e+06', '8.12912e+09'] | ['1.6199e+06', '8.12901e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:9 | [0.0, 0.617351, 0.0, 1.0, 1.0, 1.0] | ['1.76058e+06', '8.1255e+09'] | ['1.766e+06', '8.12518e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:7 | [0.315968, 0.0, 0.0, 1.0, 1.0, 1.0] | ['1.83891e+06', '8.12381e+09'] | ['1.84566e+06', '8.1238e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:1 | [0.0, 0.386604, 0.0, 1.0, 1.0, 1.0] | ['1.86175e+06', '8.12134e+09'] | ['1.85902e+06', '8.1217e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:9 | [0.0, 1.0, 0.0, 0.0, 1.0, 1.0] | ['1.89241e+06', '8.11912e+09'] | ['1.89302e+06', '8.11907e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:4 | [0.0, 0.0, 0.0, 1.0, 1.0, 1.0] | ['2.05831e+06', '8.11073e+09'] | ['2.05485e+06', '8.1106e+09'] | 1 | K1+K2 |
    | methods_E_qnehvi_s0_r1:9 | [0.0, 0.0, 0.0, 1.0, 1.0, 0.699521] | ['2.36593e+06', '8.10903e+09'] | ['2.36416e+06', '8.109e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r3:1 | [0.0, 0.0, 0.0, 0.0, 1.0, 1.0] | ['2.41153e+06', '8.10252e+09'] | ['2.41367e+06', '8.1025e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:8 | [0.0, 1.0, 0.0, 1.0, 0.0, 1.0] | ['2.69876e+06', '8.10126e+09'] | ['2.69808e+06', '8.10126e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:2 | [1.0, 0.0, 0.0, 1.0, 1.0, 0.0] | ['2.87377e+06', '8.09946e+09'] | ['2.87744e+06', '8.09942e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:5 | [0.0, 1.0, 0.0, 1.0, 1.0, 0.0] | ['3.08874e+06', '8.09452e+09'] | ['3.08409e+06', '8.09451e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:7 | [0.0, 0.0, 0.0, 1.0, 0.071249, 1.0] | ['3.17979e+06', '8.09175e+09'] | ['3.18007e+06', '8.09179e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:10 | [0.0, 0.0, 0.0, 1.0, 0.0, 1.0] | ['3.29673e+06', '8.08754e+09'] | ['3.30145e+06', '8.08749e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:1 | [0.070285, 0.0, 0.0, 1.0, 1.0, 0.0] | ['3.6506e+06', '8.08505e+09'] | ['3.65422e+06', '8.08543e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r1:11 | [0.0, 0.0, 0.0, 1.0, 1.0, 0.0] | ['3.7165e+06', '8.08241e+09'] | ['3.72418e+06', '8.08209e+09'] | 1 |  |
    | methods_E_qnehvi_s0_r2:4 | [0.0, 0.0, 0.0, 0.0, 0.0, 1.0] | ['3.75345e+06', '8.08115e+09'] | ['3.76085e+06', '8.08114e+09'] | 1 |  |
<!-- END r4 -->
