# methods_E arm qnehvi seed_id 4 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['V1', 'E1', 'R4'])

Ledger: `lanes/Balt/s0/s4/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/Balt/s0/s4/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_Balt_s4_r1)
- proposed_at: "2026-11-30T21:32:03+00:00"
- wave: "methods_E_EMU_Balt_s4_r1"
- acq: "qnehvi"
- acq_seed: 20261407
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261407, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.4103, "E1": 0.9983, "R4": 0.9853}
- noise_raw: {"V1": 14926.283294801455, "E1": 202425.21792552556, "R4": 19.879583284679043}
- predictions: "waves/methods_E_EMU_Balt_s4_r1/predictions.csv"
- graded_at: "2026-11-30T21:32:04+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 6.556215003406752e+16
- gain: 1.3411935199488992e+16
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
- r2_max_mwh: 157.8903317112309
- calibration: {"V1": {"mean_z": 0.041, "rms_z": 0.118, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.168, "rms_z": 0.265, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.887, "rms_z": 1.471, "cov95": 6, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 51.178476803638326, "gap_second_nats": 1.4681590698728542e-07, "n_within_tol": 12, "n_failed": 0, "map_total": -21.83085883258709, "noise_sd_raw": 202425.21792552562, "noise_over_sigma_c": 0.6479208853604725}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 17.2
- r1_shared_designs_with_seed: {"0": 1, "1": 2, "2": 1, "3": 2}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 225.081, 0.000, 160.071, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [18.386, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [232.330, 37.911, 58.816, 181.436, 579.000, 746.400]
    - [0.000, 250.600, 0.000, 0.000, 0.000, 746.400]
    - [208.040, 99.282, 56.933, 153.606, 361.065, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 0.000, 746.400]
    - [331.836, 118.251, 89.248, 136.507, 579.000, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [2.65736e+06, 8.10829e+09, 14839.4]
    - [2.03817e+06, 8.11757e+09, 15039.5]
    - [3.39115e+06, 8.08605e+09, 15204.9]
    - [1.52899e+06, 8.14129e+09, 14797.7]
    - [2.90832e+06, 8.1031e+09, 14887.6]
    - [1.69403e+06, 8.14649e+09, 14754.2]
    - [2.99954e+06, 8.09856e+09, 14966]
    - [1.30362e+06, 8.15251e+09, 14688.1]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_Balt_s4_r2)
- proposed_at: "2026-11-30T21:32:26+00:00"
- wave: "methods_E_EMU_Balt_s4_r2"
- acq: "qnehvi"
- acq_seed: 20261408
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261408, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3698, "E1": 0.9613, "R4": 0.9878}
- noise_raw: {"V1": 14605.553591155127, "E1": 212324.88351264948, "R4": 32.411414867819815}
- predictions: "waves/methods_E_EMU_Balt_s4_r2/predictions.csv"
- graded_at: "2026-11-30T21:32:27+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 6.908191725587274e+16
- gain: 3519767221805216.0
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
- r2_max_mwh: 204.24685405233058
- calibration: {"V1": {"mean_z": -0.193, "rms_z": 0.295, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.336, "rms_z": 0.441, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.845, "rms_z": 1.134, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 72.1394568176386, "gap_second_nats": 4.414883232328748e-07, "n_within_tol": 13, "n_failed": 0, "map_total": -8.287056669693525, "noise_sd_raw": 212324.88351264957, "noise_over_sigma_c": 0.6796076492810716}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 22.2
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [117.624, 0.000, 156.898, 138.866, 480.478, 746.400]
    - [0.000, 250.600, 101.320, 125.208, 11.000, 746.400]
    - [193.027, 62.192, 148.809, 128.417, 505.322, 746.400]
    - [0.000, 0.000, 183.696, 152.070, 269.158, 746.400]
    - [0.000, 250.600, 79.378, 107.316, 579.000, 746.400]
    - [0.000, 0.000, 268.000, 177.612, 0.000, 746.400]
    - [0.000, 0.000, 119.246, 129.387, 579.000, 746.400]
    - [17.211, 250.600, 215.836, 150.299, 579.000, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [1.71335e+06, 8.13983e+09, 14775.6]
    - [2.45513e+06, 8.11555e+09, 14798.8]
    - [1.46724e+06, 8.15044e+09, 14773.8]
    - [2.20451e+06, 8.12603e+09, 14777.5]
    - [1.61536e+06, 8.13149e+09, 14927.5]
    - [2.60188e+06, 8.11246e+09, 14981.6]
    - [1.90222e+06, 8.12579e+09, 14825.2]
    - [1.37613e+06, 8.14321e+09, 14987.5]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_Balt_s4_r3)
- proposed_at: "2026-11-30T21:32:56+00:00"
- wave: "methods_E_EMU_Balt_s4_r3"
- acq: "qnehvi"
- acq_seed: 20261409
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261409, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3598, "E1": 0.971, "R4": 0.9925}
- noise_raw: {"V1": 14306.926858500472, "E1": 220304.80095449762, "R4": 38.50258083012725}
- predictions: "waves/methods_E_EMU_Balt_s4_r3/predictions.csv"
- graded_at: "2026-11-30T21:32:57+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 7.029748791609638e+16
- gain: 1215570660223648.0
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
- r2_max_mwh: 187.46922822532952
- calibration: {"V1": {"mean_z": 0.025, "rms_z": 0.183, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.409, "rms_z": 0.523, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 1.605, "rms_z": 1.994, "cov95": 5, "n_abs_z_gt3": 1, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 98.69146152191348, "gap_second_nats": 1.4447540053197372e-07, "n_within_tol": 14, "n_failed": 0, "map_total": -0.9356770813253235, "noise_sd_raw": 220304.80095449762, "noise_over_sigma_c": 0.7051496999554491}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 27.8
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [241.278, 224.870, 23.807, 60.856, 324.555, 746.400]
    - [0.000, 0.000, 0.000, 0.000, 0.000, 746.400]
    - [0.000, 250.600, 0.000, 88.178, 0.000, 746.400]
    - [290.638, 172.176, 84.216, 92.083, 423.755, 746.400]
    - [147.729, 250.600, 19.393, 65.724, 154.117, 746.400]
    - [0.000, 250.600, 58.122, 123.941, 130.361, 746.400]
    - [338.600, 223.939, 105.902, 104.068, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 83.377, 579.000, 0.000]
- realized Y (['V1', 'E1', 'R4']):
    - [1.74609e+06, 8.1468e+09, 15025.2]
    - [3.36862e+06, 8.09185e+09, 15008.8]
    - [2.73314e+06, 8.10737e+09, 14958.1]
    - [1.43455e+06, 8.155e+09, 14753.8]
    - [2.14528e+06, 8.1331e+09, 14947.4]
    - [2.27107e+06, 8.12159e+09, 14933.8]
    - [1.21474e+06, 8.15859e+09, 14737.1]
    - [3.69023e+06, 8.08436e+09, 15234.4]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_Balt_s4_r4)
- proposed_at: "2026-11-30T21:33:30+00:00"
- wave: "methods_E_EMU_Balt_s4_r4"
- acq: "qnehvi"
- acq_seed: 20261410
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261410, "dtype": "float64", "bound_snaps": {"to_0": 3, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3426, "E1": 0.9938, "R4": 0.994}
- noise_raw: {"V1": 14386.50396878947, "E1": 225925.34738801673, "R4": 55.358621527398086}
- predictions: "waves/methods_E_EMU_Balt_s4_r4/predictions.csv"
- graded_at: "2026-11-30T21:33:31+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 7.054044100721563e+16
- gain: 242953091119248.0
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
- r2_max_mwh: 187.80779301829605
- calibration: {"V1": {"mean_z": -0.056, "rms_z": 0.154, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.063, "rms_z": 0.78, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 1.005, "rms_z": 1.105, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 2.8213712255364953e-08, "n_within_tol": 16, "n_failed": 0, "map_total": 17.544337924031844, "noise_sd_raw": 225925.3473880167, "noise_over_sigma_c": 0.7231398963288828}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 32.8
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [257.720, 7.053, 114.089, 168.892, 427.611, 685.792]
    - [0.000, 0.000, 113.029, 185.400, 351.970, 746.400]
    - [165.917, 64.281, 141.775, 183.377, 353.171, 746.400]
    - [338.600, 0.000, 74.514, 118.794, 579.000, 672.430]
    - [0.000, 250.600, 48.634, 185.400, 0.000, 746.400]
    - [120.523, 0.000, 113.873, 185.400, 399.157, 741.813]
    - [0.000, 250.600, 116.703, 0.000, 0.000, 746.400]
    - [338.600, 51.880, 109.848, 159.932, 485.468, 678.136]
- realized Y (['V1', 'E1', 'R4']):
    - [1.63773e+06, 8.14424e+09, 14816.4]
    - [2.12258e+06, 8.12375e+09, 14920.7]
    - [1.64961e+06, 8.14747e+09, 14798.5]
    - [1.55356e+06, 8.14023e+09, 14851.7]
    - [2.48958e+06, 8.11273e+09, 14960.9]
    - [1.8331e+06, 8.13633e+09, 14799]
    - [2.70178e+06, 8.11044e+09, 14876.1]
    - [1.43352e+06, 8.14929e+09, 14768]
<!-- END r4 -->
