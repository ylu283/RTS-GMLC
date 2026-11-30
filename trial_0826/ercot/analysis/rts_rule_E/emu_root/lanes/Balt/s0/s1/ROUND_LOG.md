# methods_E arm qnehvi seed_id 1 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['V1', 'E1', 'R4'])

Ledger: `lanes/Balt/s0/s1/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/Balt/s0/s1/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_Balt_s1_r1)
- proposed_at: "2026-11-30T21:26:30+00:00"
- wave: "methods_E_EMU_Balt_s1_r1"
- acq: "qnehvi"
- acq_seed: 20261107
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261107, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.4103, "E1": 0.9983, "R4": 0.9853}
- noise_raw: {"V1": 14926.283294801455, "E1": 202425.21792552556, "R4": 19.879583284679043}
- predictions: "waves/methods_E_EMU_Balt_s1_r1/predictions.csv"
- graded_at: "2026-11-30T21:26:31+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 6.60947229320354e+16
- gain: 1.3944508097456872e+16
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
- r2_max_mwh: 171.9660505645238
- calibration: {"V1": {"mean_z": 0.096, "rms_z": 0.136, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.11, "rms_z": 0.208, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.954, "rms_z": 1.083, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 51.178476803638326, "gap_second_nats": 1.4681590698728542e-07, "n_within_tol": 12, "n_failed": 0, "map_total": -21.83085883258709, "noise_sd_raw": 202425.21792552562, "noise_over_sigma_c": 0.6479208853604725}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 16.9
- r1_shared_designs_with_seed: {"0": 1}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 226.031, 0.000, 156.873, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [20.727, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [242.261, 43.255, 52.307, 178.184, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 0.000, 746.400]
    - [217.579, 109.054, 46.851, 146.749, 357.943, 746.400]
    - [320.268, 133.538, 87.877, 128.967, 579.000, 746.400]
    - [198.584, 0.000, 0.000, 185.400, 579.000, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [2.66163e+06, 8.10879e+09, 14863]
    - [2.04668e+06, 8.1171e+09, 14972.5]
    - [3.39036e+06, 8.0855e+09, 15057.9]
    - [1.52435e+06, 8.14144e+09, 14891]
    - [3.00163e+06, 8.09825e+09, 14993.4]
    - [1.69724e+06, 8.14575e+09, 14692]
    - [1.29605e+06, 8.15288e+09, 14839.2]
    - [1.74755e+06, 8.13116e+09, 14852.4]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_Balt_s1_r2)
- proposed_at: "2026-11-30T21:26:55+00:00"
- wave: "methods_E_EMU_Balt_s1_r2"
- acq: "qnehvi"
- acq_seed: 20261108
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261108, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3699, "E1": 0.978, "R4": 0.9737}
- noise_raw: {"V1": 14839.89329231295, "E1": 211943.56812598617, "R4": 27.204574484768354}
- predictions: "waves/methods_E_EMU_Balt_s1_r2/predictions.csv"
- graded_at: "2026-11-30T21:26:56+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 6.938430597850843e+16
- gain: 3289583046473032.0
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
- r2_max_mwh: 190.8850375846738
- calibration: {"V1": {"mean_z": -0.114, "rms_z": 0.171, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.308, "rms_z": 0.647, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 1.484, "rms_z": 2.096, "cov95": 4, "n_abs_z_gt3": 2, "transform": "std"}}
- C2_review: true
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 72.53879220794077, "gap_second_nats": 9.570547909731886e-08, "n_within_tol": 14, "n_failed": 0, "map_total": -8.638667708210036, "noise_sd_raw": 211943.56812598623, "noise_over_sigma_c": 0.6783871382920733}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 23.4
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 250.600, 0.000, 27.177, 0.000, 746.400]
    - [93.731, 18.679, 152.189, 151.168, 429.631, 746.400]
    - [0.000, 0.000, 73.344, 161.659, 385.331, 746.400]
    - [230.963, 146.394, 115.735, 110.396, 377.912, 746.400]
    - [0.000, 250.600, 0.000, 109.125, 93.871, 746.400]
    - [0.000, 250.600, 200.808, 174.528, 579.000, 746.400]
    - [70.125, 0.000, 89.488, 154.184, 426.138, 746.400]
    - [250.738, 192.737, 0.998, 74.889, 340.067, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [2.84056e+06, 8.104e+09, 14851.5]
    - [1.77506e+06, 8.1397e+09, 14790]
    - [2.16582e+06, 8.12202e+09, 14783.7]
    - [1.50054e+06, 8.15576e+09, 14802.3]
    - [2.4872e+06, 8.11489e+09, 15034.5]
    - [1.41397e+06, 8.13941e+09, 14969.3]
    - [1.95489e+06, 8.1316e+09, 14859.6]
    - [1.77135e+06, 8.14466e+09, 14879.5]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_Balt_s1_r3)
- proposed_at: "2026-11-30T21:27:26+00:00"
- wave: "methods_E_EMU_Balt_s1_r3"
- acq: "qnehvi"
- acq_seed: 20261109
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261109, "dtype": "float64", "bound_snaps": {"to_0": 7, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3653, "E1": 0.9898, "R4": 0.9919}
- noise_raw: {"V1": 14019.607496234807, "E1": 216827.21621143143, "R4": 63.963116764674346}
- predictions: "waves/methods_E_EMU_Balt_s1_r3/predictions.csv"
- graded_at: "2026-11-30T21:27:27+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 7.162401916281518e+16
- gain: 2239713184306752.0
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
- r2_max_mwh: 199.1174136770026
- calibration: {"V1": {"mean_z": -0.215, "rms_z": 0.326, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.193, "rms_z": 0.717, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": -0.397, "rms_z": 0.752, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 102.20052402441898, "gap_second_nats": 1.690613160576504e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 1.0146021844816069, "noise_sd_raw": 216827.21621143154, "noise_over_sigma_c": 0.6940186768115223}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 29.1
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [132.562, 66.994, 177.622, 181.538, 359.680, 746.400]
    - [0.000, 0.000, 137.078, 185.400, 579.000, 746.400]
    - [0.000, 60.829, 0.000, 0.000, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 283.579, 746.400]
    - [0.000, 64.253, 231.824, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 0.000, 746.400]
    - [0.000, 44.922, 184.422, 185.400, 281.674, 746.400]
    - [0.000, 250.600, 210.203, 0.000, 0.000, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [1.63585e+06, 8.14756e+09, 14664.4]
    - [1.82979e+06, 8.12565e+09, 14850.4]
    - [3.25835e+06, 8.0964e+09, 14960.8]
    - [2.42106e+06, 8.11355e+09, 14832.4]
    - [1.60967e+06, 8.13544e+09, 14799.7]
    - [2.59211e+06, 8.11254e+09, 14833]
    - [2.03879e+06, 8.12946e+09, 14788.2]
    - [2.55081e+06, 8.11598e+09, 14998.3]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_Balt_s1_r4)
- proposed_at: "2026-11-30T21:28:03+00:00"
- wave: "methods_E_EMU_Balt_s1_r4"
- acq: "qnehvi"
- acq_seed: 20261110
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261110, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3725, "E1": 1.0345, "R4": 0.998}
- noise_raw: {"V1": 13546.913931255747, "E1": 253687.7698745654, "R4": 60.11505320848787}
- predictions: "waves/methods_E_EMU_Balt_s1_r4/predictions.csv"
- graded_at: "2026-11-30T21:28:04+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 7.406327036159131e+16
- gain: 2439251198776128.0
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
- r2_max_mwh: 186.14913961517172
- calibration: {"V1": {"mean_z": 0.106, "rms_z": 0.321, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.386, "rms_z": 0.591, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.124, "rms_z": 1.426, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 117.7506647911911, "gap_second_nats": 6.279466191472238e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 11.03529116222682, "noise_sd_raw": 253687.7698745654, "noise_over_sigma_c": 0.8120016179146491}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 35.3
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [85.168, 77.168, 183.298, 185.400, 262.479, 746.400]
    - [139.635, 250.600, 217.877, 171.589, 579.000, 746.400]
    - [0.000, 128.651, 0.000, 185.400, 0.000, 746.400]
    - [0.000, 0.000, 148.141, 185.400, 207.354, 746.400]
    - [189.082, 88.253, 175.844, 185.400, 345.603, 746.400]
    - [0.000, 0.000, 0.000, 97.062, 579.000, 0.000]
    - [46.460, 250.600, 230.398, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 557.322]
- realized Y (['V1', 'E1', 'R4']):
    - [1.84081e+06, 8.14078e+09, 14745.4]
    - [1.20214e+06, 8.15747e+09, 14840.8]
    - [2.76789e+06, 8.10601e+09, 14878.1]
    - [2.32285e+06, 8.12076e+09, 14865.2]
    - [1.53616e+06, 8.15353e+09, 14586.9]
    - [3.65269e+06, 8.08428e+09, 15271.1]
    - [1.31712e+06, 8.14713e+09, 14797.5]
    - [2.26245e+06, 8.11406e+09, 15072.4]
<!-- END r4 -->
