# methods_E arm qnehvi seed_id 1 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['E1', 'R4', 'N4'])

Ledger: `lanes/B/s0/s1/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/B/s0/s1/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_B_s1_r1)
- proposed_at: "2026-11-30T21:28:21+00:00"
- wave: "methods_E_EMU_B_s1_r1"
- acq: "qnehvi"
- acq_seed: 20261107
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261107, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9984, "R4": 0.9773, "N4": 0.8993}
- noise_raw: {"E1": 202395.95707368548, "R4": 35.99952330835098, "N4": 5.326434434360529}
- predictions: "waves/methods_E_EMU_B_s1_r1/predictions.csv"
- graded_at: "2026-11-30T21:28:22+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 26563661502124.28
- gain: 6402476945840.0625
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
- r2_max_mwh: 184.21921734973503
- calibration: {"E1": {"mean_z": 0.049, "rms_z": 0.266, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.655, "rms_z": 1.103, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.333, "rms_z": 0.521, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 52.606932223812755, "gap_second_nats": 7.785818922911858e-08, "n_within_tol": 11, "n_failed": 0, "map_total": -21.830819945828317, "noise_sd_raw": 202395.95707368554, "noise_over_sigma_c": 0.6478272274791823}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 98.57960339772295, "gap_second_nats": 2.230166806782563e-08, "n_within_tol": 13, "n_failed": 0, "map_total": -3.5236995273981915, "noise_sd_raw": 5.32643443436053, "noise_over_sigma_c": 0.5076825526168727}}
- qnehvi_seconds: 24.2
- r1_shared_designs_with_seed: {"0": 0}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 63.448, 181.052, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 351.767, 746.400]
    - [338.600, 0.000, 205.709, 148.160, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 95.433, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 79.981, 185.400, 579.000, 746.400]
    - [134.186, 39.477, 137.024, 151.219, 397.501, 746.400]
    - [0.000, 250.600, 2.069, 185.400, 0.092, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.13892e+09, 14761.3, 3928.39]
    - [8.11572e+09, 14932.3, 4552.46]
    - [8.15173e+09, 14772.3, 3670.05]
    - [8.10403e+09, 14814.6, 4763.12]
    - [8.13454e+09, 14812.5, 4046.95]
    - [8.12205e+09, 14912.2, 4355.39]
    - [8.14388e+09, 14790.2, 4095.47]
    - [8.10907e+09, 15043.5, 4730.29]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_B_s1_r2)
- proposed_at: "2026-11-30T21:28:48+00:00"
- wave: "methods_E_EMU_B_s1_r2"
- acq: "qnehvi"
- acq_seed: 20261108
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261108, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0467, "R4": 0.9932, "N4": 0.8992}
- noise_raw: {"E1": 231188.37257783933, "R4": 52.727732231247, "N4": 5.068299201159948}
- predictions: "waves/methods_E_EMU_B_s1_r2/predictions.csv"
- graded_at: "2026-11-30T21:28:49+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 29319452385887.23
- gain: 2755790883762.949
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
- r2_max_mwh: 190.1032666490168
- calibration: {"E1": {"mean_z": 0.38, "rms_z": 0.942, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.428, "rms_z": 1.062, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.245, "rms_z": 1.136, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 64.6709455530295, "gap_second_nats": 2.7670154167935834e-08, "n_within_tol": 14, "n_failed": 0, "map_total": -16.520546306392, "noise_sd_raw": 231188.37257783933, "noise_over_sigma_c": 0.7399857418001666}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 51.31054458012278, "gap_second_nats": 5.054491580835929e-08, "n_within_tol": 13, "n_failed": 0, "map_total": 9.445291428830185, "noise_sd_raw": 5.068299201159947, "noise_over_sigma_c": 0.483078710078941}}
- qnehvi_seconds: 25.7
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 0.000, 136.800, 185.400, 93.433, 746.400]
    - [338.600, 0.000, 130.418, 149.286, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 9.020, 654.473]
    - [0.000, 86.531, 208.176, 133.768, 155.673, 746.400]
    - [338.600, 72.997, 115.515, 124.751, 446.829, 746.400]
    - [0.000, 0.000, 199.591, 161.772, 579.000, 746.400]
    - [338.600, 0.609, 268.000, 102.008, 579.000, 746.400]
    - [0.000, 250.600, 268.000, 3.097, 579.000, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.11393e+09, 14902.2, 4646.76]
    - [8.14597e+09, 14650.1, 3783.15]
    - [8.09831e+09, 15009.2, 4920.32]
    - [8.12823e+09, 14790.3, 4444.04]
    - [8.15291e+09, 14820.9, 3839.09]
    - [8.1299e+09, 14884.3, 4186.27]
    - [8.15484e+09, 14815.5, 3623.28]
    - [8.13977e+09, 14902.5, 3934.36]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_B_s1_r3)
- proposed_at: "2026-11-30T21:29:20+00:00"
- wave: "methods_E_EMU_B_s1_r3"
- acq: "qnehvi"
- acq_seed: 20261109
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261109, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.033, "R4": 0.9879, "N4": 0.927}
- noise_raw: {"E1": 437384.41605101904, "R4": 61.82178822534837, "N4": 7.09459686014335}
- predictions: "waves/methods_E_EMU_B_s1_r3/predictions.csv"
- graded_at: "2026-11-30T21:29:21+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 29909218982762.85
- gain: 589766596875.6211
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
- r2_max_mwh: 190.18426594971044
- calibration: {"E1": {"mean_z": 0.506, "rms_z": 0.648, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.77, "rms_z": 1.241, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.231, "rms_z": 0.668, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 72.18821687290726, "gap_second_nats": 2.768468121416845e-08, "n_within_tol": 15, "n_failed": 0, "map_total": -6.284495765263539, "noise_sd_raw": 437384.416051019, "noise_over_sigma_c": 1.3999762529336235}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 114.08057782904248, "gap_second_nats": 1.906391133843499e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 25.60553197638405, "noise_sd_raw": 7.094596860143348, "noise_over_sigma_c": 0.6762127813890274}}
- qnehvi_seconds: 30.2
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 250.600, 203.653, 0.000, 579.000, 746.400]
    - [338.600, 0.000, 114.785, 185.400, 579.000, 679.257]
    - [0.000, 0.000, 91.486, 185.400, 251.035, 746.400]
    - [338.600, 0.000, 32.305, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 189.179, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 138.310]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 577.928]
    - [338.600, 0.000, 170.486, 185.400, 579.000, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.16069e+09, 14737.3, 3536.73]
    - [8.14371e+09, 14872, 3854.56]
    - [8.11986e+09, 14890.5, 4500.31]
    - [8.13725e+09, 14837.2, 3984.32]
    - [8.11065e+09, 14984.6, 4662.74]
    - [8.09744e+09, 15249.6, 4943.05]
    - [8.13163e+09, 14810.3, 4131.49]
    - [8.14879e+09, 14792, 3741.54]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_B_s1_r4)
- proposed_at: "2026-11-30T21:30:03+00:00"
- wave: "methods_E_EMU_B_s1_r4"
- acq: "qnehvi"
- acq_seed: 20261110
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261110, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0027, "R4": 0.9959, "N4": 0.9079}
- noise_raw: {"E1": 443918.38568791014, "R4": 64.18886746460201, "N4": 6.297225882553375}
- predictions: "waves/methods_E_EMU_B_s1_r4/predictions.csv"
- graded_at: "2026-11-30T21:30:04+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 30532397421638.242
- gain: 623178438875.3906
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
- r2_max_mwh: 178.36864961768563
- calibration: {"E1": {"mean_z": 0.339, "rms_z": 0.562, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": -0.168, "rms_z": 1.092, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.516, "rms_z": 0.911, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 82.52987211538182, "gap_second_nats": 7.63065344244751e-09, "n_within_tol": 15, "n_failed": 0, "map_total": 8.192877772305867, "noise_sd_raw": 443918.3856879102, "noise_over_sigma_c": 1.4208901263898968}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 104.44724554402357, "gap_second_nats": 5.5630607675993815e-08, "n_within_tol": 13, "n_failed": 0, "map_total": 46.18618035328339, "noise_sd_raw": 6.297225882553377, "noise_over_sigma_c": 0.6002123465251207}}
- qnehvi_seconds: 42.1
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [143.249, 170.651, 187.459, 113.729, 285.908, 746.400]
    - [0.000, 0.000, 137.626, 185.400, 579.000, 746.400]
    - [0.000, 250.600, 227.324, 81.153, 0.000, 746.400]
    - [338.600, 0.000, 93.567, 89.161, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 43.714, 746.400]
    - [338.600, 0.000, 0.000, 0.000, 579.000, 746.400]
    - [0.000, 0.000, 24.848, 185.400, 579.000, 746.400]
    - [243.130, 103.967, 167.909, 109.100, 559.554, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.15426e+09, 14878.5, 4058.98]
    - [8.12651e+09, 14893, 4265.52]
    - [8.12073e+09, 14834.4, 4604.29]
    - [8.14238e+09, 14756.5, 3907.64]
    - [8.10074e+09, 14843.3, 4853.67]
    - [8.1304e+09, 14980, 4154]
    - [8.11806e+09, 14835.7, 4458.27]
    - [8.15586e+09, 14662.9, 3749.86]
<!-- END r4 -->
