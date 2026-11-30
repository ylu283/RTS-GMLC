# methods_E arm qnehvi seed_id 4 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['E1', 'R4', 'N4'])

Ledger: `lanes/B/s0/s4/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/B/s0/s4/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_B_s4_r1)
- proposed_at: "2026-11-30T21:34:37+00:00"
- wave: "methods_E_EMU_B_s4_r1"
- acq: "qnehvi"
- acq_seed: 20261407
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261407, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9984, "R4": 0.9773, "N4": 0.8993}
- noise_raw: {"E1": 202395.95707368548, "R4": 35.99952330835098, "N4": 5.326434434360529}
- predictions: "waves/methods_E_EMU_B_s4_r1/predictions.csv"
- graded_at: "2026-11-30T21:34:38+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 25296784544954.562
- gain: 5135599988670.344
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
- r2_max_mwh: 181.72739527238318
- calibration: {"E1": {"mean_z": 0.137, "rms_z": 0.168, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.856, "rms_z": 0.982, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.528, "rms_z": 0.743, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 52.606932223812755, "gap_second_nats": 7.785818922911858e-08, "n_within_tol": 11, "n_failed": 0, "map_total": -21.830819945828317, "noise_sd_raw": 202395.95707368554, "noise_over_sigma_c": 0.6478272274791823}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 98.57960339772295, "gap_second_nats": 2.230166806782563e-08, "n_within_tol": 13, "n_failed": 0, "map_total": -3.5236995273981915, "noise_sd_raw": 5.32643443436053, "noise_over_sigma_c": 0.5076825526168727}}
- qnehvi_seconds: 22.3
- r1_shared_designs_with_seed: {"0": 0, "1": 1, "2": 1, "3": 1}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 62.228, 181.033, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 360.514, 746.400]
    - [338.600, 0.000, 214.889, 138.513, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 103.314, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 80.383, 185.400, 576.678, 746.400]
    - [132.983, 44.680, 139.137, 149.460, 389.092, 746.400]
    - [0.000, 250.600, 0.000, 185.400, 0.000, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.14045e+09, 14818.9, 3894.83]
    - [8.11639e+09, 14916.6, 4537.69]
    - [8.15232e+09, 14850.7, 3657.39]
    - [8.10555e+09, 15083.5, 4777.42]
    - [8.13427e+09, 14877.4, 4036.86]
    - [8.12293e+09, 14846.5, 4366.29]
    - [8.14369e+09, 14724.5, 4119.72]
    - [8.10971e+09, 14965, 4755.72]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_B_s4_r2)
- proposed_at: "2026-11-30T21:35:07+00:00"
- wave: "methods_E_EMU_B_s4_r2"
- acq: "qnehvi"
- acq_seed: 20261408
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261408, "dtype": "float64", "bound_snaps": {"to_0": 3, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0036, "R4": 0.9766, "N4": 0.9735}
- noise_raw: {"E1": 206842.26811585313, "R4": 36.6686019344871, "N4": 6.406087824912224}
- predictions: "waves/methods_E_EMU_B_s4_r2/predictions.csv"
- graded_at: "2026-11-30T21:35:07+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 27172659415982.945
- gain: 1875874871028.3828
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
- r2_max_mwh: 185.7267358323056
- calibration: {"E1": {"mean_z": 0.279, "rms_z": 0.415, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.442, "rms_z": 1.473, "cov95": 7, "n_abs_z_gt3": 1, "transform": "std"}, "N4": {"mean_z": 0.479, "rms_z": 0.891, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 66.52476709307443, "gap_second_nats": 9.318567428806546e-08, "n_within_tol": 15, "n_failed": 0, "map_total": -14.256532756098425, "noise_sd_raw": 206842.26811585302, "noise_over_sigma_c": 0.66205894137606}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 88.64534765488445, "gap_second_nats": 4.637454775746619e-08, "n_within_tol": 13, "n_failed": 0, "map_total": 7.923829397155803, "noise_sd_raw": 6.406087824912224, "noise_over_sigma_c": 0.6105883887839052}}
- qnehvi_seconds: 28.3
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 0.000, 0.000, 185.400, 531.135, 183.487]
    - [192.022, 114.400, 154.449, 114.217, 300.474, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 531.275, 453.533]
    - [338.600, 7.396, 123.231, 142.535, 579.000, 746.400]
    - [0.000, 189.774, 155.085, 106.972, 47.957, 746.400]
    - [338.600, 250.600, 177.994, 0.000, 579.000, 746.400]
    - [0.000, 103.698, 191.004, 117.551, 256.136, 746.400]
    - [338.600, 0.000, 0.000, 0.000, 579.000, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.10159e+09, 15242.3, 4896.59]
    - [8.15304e+09, 14744.3, 4076.37]
    - [8.11251e+09, 14927.2, 4635.11]
    - [8.14615e+09, 14738.6, 3801]
    - [8.12062e+09, 14827, 4604.03]
    - [8.15926e+09, 14914.4, 3588.74]
    - [8.13266e+09, 14689, 4327.6]
    - [8.13038e+09, 14919.2, 4172.95]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_B_s4_r3)
- proposed_at: "2026-11-30T21:35:41+00:00"
- wave: "methods_E_EMU_B_s4_r3"
- acq: "qnehvi"
- acq_seed: 20261409
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261409, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9791, "R4": 1.0015, "N4": 0.9782}
- noise_raw: {"E1": 199685.67238643774, "R4": 56.00890684204544, "N4": 7.29346381942638}
- predictions: "waves/methods_E_EMU_B_s4_r3/predictions.csv"
- graded_at: "2026-11-30T21:35:41+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 27854568619376.25
- gain: 681909203393.3047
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
- r2_max_mwh: 201.35947738616724
- calibration: {"E1": {"mean_z": 0.448, "rms_z": 0.594, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.635, "rms_z": 1.247, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": -0.236, "rms_z": 0.628, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 1.7730407897431633e-07, "n_within_tol": 16, "n_failed": 0, "map_total": -2.9699252455178, "noise_sd_raw": 199685.6723864378, "noise_over_sigma_c": 0.6391521717122345}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 119.53545729105538, "gap_second_nats": 4.798530639504861e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 23.21614471119769, "noise_sd_raw": 7.293463819426383, "noise_over_sigma_c": 0.6951675412314975}}
- qnehvi_seconds: 32.3
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 0.000, 151.953, 158.821, 426.942, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 0.000, 746.400]
    - [281.039, 20.981, 136.624, 141.334, 452.582, 698.799]
    - [0.000, 0.000, 268.000, 0.000, 579.000, 746.400]
    - [338.600, 250.600, 0.000, 0.000, 93.228, 0.000]
    - [0.000, 0.000, 214.697, 185.400, 160.763, 746.400]
    - [70.987, 0.000, 202.958, 114.144, 414.431, 746.400]
    - [15.090, 205.937, 222.913, 106.344, 265.093, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.12769e+09, 14869.3, 4320.8]
    - [8.11225e+09, 14850.6, 4730.69]
    - [8.14921e+09, 14763.9, 3914.94]
    - [8.13073e+09, 14999.3, 4170.89]
    - [8.09905e+09, 14983.9, 4986.65]
    - [8.12182e+09, 14769.9, 4480.19]
    - [8.13825e+09, 14795.1, 4171.58]
    - [8.14036e+09, 14962.6, 4189.84]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_B_s4_r4)
- proposed_at: "2026-11-30T21:36:22+00:00"
- wave: "methods_E_EMU_B_s4_r4"
- acq: "qnehvi"
- acq_seed: 20261410
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261410, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0269, "R4": 1.0033, "N4": 0.9346}
- noise_raw: {"E1": 219358.3993711049, "R4": 58.07969462837559, "N4": 6.500471300232805}
- predictions: "waves/methods_E_EMU_B_s4_r4/predictions.csv"
- graded_at: "2026-11-30T21:36:23+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 29440375421919.14
- gain: 1585806802542.8906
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
- r2_max_mwh: 176.014492119315
- calibration: {"E1": {"mean_z": 0.361, "rms_z": 0.681, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": -0.457, "rms_z": 1.026, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.333, "rms_z": 1.293, "cov95": 6, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 8.535351270211322e-08, "n_within_tol": 16, "n_failed": 0, "map_total": 6.023427676753592, "noise_sd_raw": 219358.39937110493, "noise_over_sigma_c": 0.7021204659592977}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 2.7495232757246413e-09, "n_within_tol": 16, "n_failed": 0, "map_total": 34.91195908068843, "noise_sd_raw": 6.500471300232802, "noise_over_sigma_c": 0.6195844337490876}}
- qnehvi_seconds: 40.2
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [84.895, 68.443, 208.766, 163.740, 231.064, 746.400]
    - [0.000, 250.600, 0.000, 83.724, 0.000, 492.927]
    - [0.000, 73.669, 204.818, 164.266, 156.830, 746.400]
    - [247.203, 76.765, 147.148, 164.148, 485.833, 694.710]
    - [338.600, 77.728, 268.000, 0.000, 579.000, 746.400]
    - [171.611, 0.000, 98.346, 185.400, 579.000, 695.283]
    - [338.600, 0.000, 268.000, 0.000, 579.000, 746.400]
    - [0.000, 64.977, 198.399, 144.804, 44.086, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.14221e+09, 14767.7, 4227.17]
    - [8.10408e+09, 14944, 4857.8]
    - [8.12687e+09, 14691.9, 4424.64]
    - [8.15353e+09, 14721.9, 3883.18]
    - [8.1572e+09, 14846.2, 3568.21]
    - [8.13744e+09, 14826, 4092.6]
    - [8.15023e+09, 14718.8, 3642.07]
    - [8.11754e+09, 14683.4, 4654.99]
<!-- END r4 -->
