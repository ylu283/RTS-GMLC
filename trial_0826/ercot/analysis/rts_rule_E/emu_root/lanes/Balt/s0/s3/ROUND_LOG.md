# methods_E arm qnehvi seed_id 3 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['V1', 'E1', 'R4'])

Ledger: `lanes/Balt/s0/s3/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/Balt/s0/s3/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_Balt_s3_r1)
- proposed_at: "2026-11-30T21:30:13+00:00"
- wave: "methods_E_EMU_Balt_s3_r1"
- acq: "qnehvi"
- acq_seed: 20261307
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261307, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.4103, "E1": 0.9983, "R4": 0.9853}
- noise_raw: {"V1": 14926.283294801455, "E1": 202425.21792552556, "R4": 19.879583284679043}
- predictions: "waves/methods_E_EMU_Balt_s3_r1/predictions.csv"
- graded_at: "2026-11-30T21:30:14+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 6.393740988637342e+16
- gain: 1.1787195051794896e+16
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
- r2_max_mwh: 188.93975758557372
- calibration: {"V1": {"mean_z": 0.042, "rms_z": 0.17, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.067, "rms_z": 0.156, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 1.24, "rms_z": 1.66, "cov95": 5, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 51.178476803638326, "gap_second_nats": 1.4681590698728542e-07, "n_within_tol": 12, "n_failed": 0, "map_total": -21.83085883258709, "noise_sd_raw": 202425.21792552562, "noise_over_sigma_c": 0.6479208853604725}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 16.8
- r1_shared_designs_with_seed: {"0": 1, "1": 2, "2": 1}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 228.033, 0.000, 156.180, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [18.488, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [240.218, 42.721, 57.903, 175.966, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 0.000, 746.400]
    - [219.692, 108.559, 49.636, 147.619, 360.334, 746.400]
    - [325.684, 121.478, 92.828, 136.223, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 314.002, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [2.64912e+06, 8.10772e+09, 14918.7]
    - [2.03827e+06, 8.11712e+09, 14997.5]
    - [3.38912e+06, 8.08635e+09, 15220.7]
    - [1.51435e+06, 8.14099e+09, 14767]
    - [2.99558e+06, 8.09815e+09, 14946.7]
    - [1.69021e+06, 8.14625e+09, 14825.1]
    - [1.29462e+06, 8.15273e+09, 14729.9]
    - [2.37882e+06, 8.11505e+09, 14931.4]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_Balt_s3_r2)
- proposed_at: "2026-11-30T21:30:36+00:00"
- wave: "methods_E_EMU_Balt_s3_r2"
- acq: "qnehvi"
- acq_seed: 20261308
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261308, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3807, "E1": 0.9714, "R4": 1.0146}
- noise_raw: {"V1": 14620.050479881847, "E1": 214339.98102847845, "R4": 51.36025466122988}
- predictions: "waves/methods_E_EMU_Balt_s3_r2/predictions.csv"
- graded_at: "2026-11-30T21:30:37+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 7.237556115552362e+16
- gain: 8438151269150192.0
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
- r2_max_mwh: 186.28149616461778
- calibration: {"V1": {"mean_z": -0.071, "rms_z": 0.209, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.108, "rms_z": 0.287, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.032, "rms_z": 0.909, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 72.3887107298464, "gap_second_nats": 8.66385896358679e-09, "n_within_tol": 13, "n_failed": 0, "map_total": -8.68633622722323, "noise_sd_raw": 214339.98102847836, "noise_over_sigma_c": 0.686057555967223}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 21.7
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [115.381, 0.000, 158.006, 161.589, 491.989, 746.400]
    - [0.000, 0.000, 166.773, 185.400, 202.576, 746.400]
    - [187.173, 58.171, 160.498, 144.966, 516.530, 746.400]
    - [0.000, 250.600, 113.755, 79.879, 0.000, 746.400]
    - [0.000, 250.600, 125.420, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 122.908, 185.400, 0.000, 746.400]
    - [0.000, 0.000, 163.124, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 0.000, 0.000, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [1.68667e+06, 8.14009e+09, 14844.3]
    - [2.30091e+06, 8.12137e+09, 14812.9]
    - [1.44712e+06, 8.14978e+09, 14629.1]
    - [2.53252e+06, 8.1137e+09, 14832.8]
    - [1.49269e+06, 8.13492e+09, 14958.7]
    - [2.80094e+06, 8.10507e+09, 14761.8]
    - [1.79849e+06, 8.12745e+09, 14871.7]
    - [3.37857e+06, 8.09234e+09, 15082]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_Balt_s3_r3)
- proposed_at: "2026-11-30T21:31:05+00:00"
- wave: "methods_E_EMU_Balt_s3_r3"
- acq: "qnehvi"
- acq_seed: 20261309
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261309, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3694, "E1": 0.9733, "R4": 0.9968}
- noise_raw: {"V1": 14149.757419122574, "E1": 214043.93798935908, "R4": 54.46821104230899}
- predictions: "waves/methods_E_EMU_Balt_s3_r3/predictions.csv"
- graded_at: "2026-11-30T21:31:06+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 7.324016266775677e+16
- gain: 864601512233152.0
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
- r2_max_mwh: 191.67556846333002
- calibration: {"V1": {"mean_z": -0.108, "rms_z": 0.28, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.538, "rms_z": 0.624, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.789, "rms_z": 1.126, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 1.5833926170216728e-08, "n_within_tol": 16, "n_failed": 0, "map_total": 2.3133279827729254, "noise_sd_raw": 214043.93798935902, "noise_over_sigma_c": 0.6851099839701332}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 27.6
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 85.950, 199.345, 185.400, 0.000, 746.400]
    - [156.288, 105.030, 132.982, 118.751, 579.000, 746.400]
    - [63.970, 94.624, 187.456, 163.034, 125.684, 746.400]
    - [259.905, 135.692, 163.101, 116.039, 579.000, 746.400]
    - [0.000, 96.808, 147.971, 127.173, 579.000, 746.400]
    - [95.373, 94.611, 172.373, 146.154, 276.137, 746.400]
    - [23.662, 250.600, 212.786, 174.753, 579.000, 746.400]
    - [0.000, 0.000, 247.720, 185.400, 0.000, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [2.51079e+06, 8.11563e+09, 14866.4]
    - [1.42312e+06, 8.14793e+09, 14747.9]
    - [2.12897e+06, 8.13272e+09, 14745.9]
    - [1.23218e+06, 8.15704e+09, 14741.2]
    - [1.67729e+06, 8.13351e+09, 14944.4]
    - [1.82456e+06, 8.14429e+09, 14879.4]
    - [1.37024e+06, 8.14361e+09, 14878.4]
    - [2.61629e+06, 8.112e+09, 14865]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_Balt_s3_r4)
- proposed_at: "2026-11-30T21:31:43+00:00"
- wave: "methods_E_EMU_Balt_s3_r4"
- acq: "qnehvi"
- acq_seed: 20261310
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261310, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3602, "E1": 0.9684, "R4": 0.9929}
- noise_raw: {"V1": 14256.868378611538, "E1": 195380.62916411943, "R4": 61.74911458613216}
- predictions: "waves/methods_E_EMU_Balt_s3_r4/predictions.csv"
- graded_at: "2026-11-30T21:31:44+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 7.455780101402709e+16
- gain: 1317638346270320.0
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
- r2_max_mwh: 187.9226627972251
- calibration: {"V1": {"mean_z": 0.043, "rms_z": 0.208, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 1.252, "rms_z": 1.627, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.274, "rms_z": 1.06, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 114.14133451615822, "gap_second_nats": 1.283157047282657e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 16.19651530028117, "noise_sd_raw": 195380.6291641194, "noise_over_sigma_c": 0.6253726266303274}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 36.0
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 250.600, 171.368, 185.400, 62.886, 746.400]
    - [274.093, 0.000, 142.140, 144.004, 579.000, 746.400]
    - [311.997, 0.000, 0.000, 185.400, 579.000, 680.492]
    - [0.000, 0.000, 61.990, 185.400, 0.000, 746.400]
    - [0.000, 250.600, 58.141, 185.400, 0.000, 746.400]
    - [0.000, 250.600, 0.000, 185.400, 579.000, 746.400]
    - [241.892, 0.000, 80.375, 153.767, 579.000, 685.693]
    - [254.180, 75.224, 158.639, 140.769, 461.545, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [2.13398e+06, 8.12486e+09, 14914.4]
    - [1.44748e+06, 8.14639e+09, 14713.2]
    - [1.68765e+06, 8.13314e+09, 14942.5]
    - [2.8948e+06, 8.10199e+09, 14798.5]
    - [2.46429e+06, 8.11339e+09, 14835.8]
    - [1.71512e+06, 8.12539e+09, 15061.5]
    - [1.59845e+06, 8.13924e+09, 14739]
    - [1.39791e+06, 8.15593e+09, 14849.6]
<!-- END r4 -->
