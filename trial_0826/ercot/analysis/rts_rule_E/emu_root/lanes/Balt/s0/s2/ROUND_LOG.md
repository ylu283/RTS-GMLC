# methods_E arm qnehvi seed_id 2 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['V1', 'E1', 'R4'])

Ledger: `lanes/Balt/s0/s2/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/Balt/s0/s2/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_Balt_s2_r1)
- proposed_at: "2026-11-30T21:28:23+00:00"
- wave: "methods_E_EMU_Balt_s2_r1"
- acq: "qnehvi"
- acq_seed: 20261207
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261207, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.4103, "E1": 0.9983, "R4": 0.9853}
- noise_raw: {"V1": 14926.283294801455, "E1": 202425.21792552556, "R4": 19.879583284679043}
- predictions: "waves/methods_E_EMU_Balt_s2_r1/predictions.csv"
- graded_at: "2026-11-30T21:28:24+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 6.48300575147545e+16
- gain: 1.2679842680175968e+16
- gain_tau_joint: null
- would_stop_joint: false
- gain_tau_marginal: null
- would_stop_marginal: false
- joint_vs_marginal: {"ratio_joint_over_marginal": null, "agree": true, "fires": {"joint": false, "marginal": false}}
- first_fire_round: {"tau_joint": null, "tau_marginal": null}
- n_outside_ref: 1
- violations: []
- suspects: []
- r2_flag: false
- r2_max_mwh: 174.7959687343274
- calibration: {"V1": {"mean_z": 0.062, "rms_z": 0.144, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.134, "rms_z": 0.212, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.903, "rms_z": 1.299, "cov95": 7, "n_abs_z_gt3": 1, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 51.178476803638326, "gap_second_nats": 1.4681590698728542e-07, "n_within_tol": 12, "n_failed": 0, "map_total": -21.83085883258709, "noise_sd_raw": 202425.21792552562, "noise_over_sigma_c": 0.6479208853604725}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 17.5
- r1_shared_designs_with_seed: {"0": 1, "1": 1}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 228.292, 0.000, 155.805, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 498.371, 746.400]
    - [19.464, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [235.237, 40.804, 54.107, 180.829, 579.000, 746.400]
    - [221.111, 112.852, 47.416, 143.685, 358.283, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 0.000, 746.400]
    - [326.903, 129.430, 86.914, 132.853, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 245.985, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [2.6517e+06, 8.10851e+09, 14931.9]
    - [2.1201e+06, 8.11761e+09, 14858]
    - [3.39152e+06, 8.08616e+09, 15283.7]
    - [1.53207e+06, 8.14052e+09, 14771.1]
    - [1.68989e+06, 8.14659e+09, 14713.1]
    - [2.99911e+06, 8.09838e+09, 14926.7]
    - [1.29774e+06, 8.15289e+09, 14771.8]
    - [2.49445e+06, 8.11294e+09, 14916.7]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_Balt_s2_r2)
- proposed_at: "2026-11-30T21:28:46+00:00"
- wave: "methods_E_EMU_Balt_s2_r2"
- acq: "qnehvi"
- acq_seed: 20261208
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261208, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3765, "E1": 0.9695, "R4": 1.0324}
- noise_raw: {"V1": 14501.388503910643, "E1": 213043.859769054, "R4": 28.816882351164377}
- predictions: "waves/methods_E_EMU_Balt_s2_r2/predictions.csv"
- graded_at: "2026-11-30T21:28:47+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 7.040016221850458e+16
- gain: 5570104703750080.0
- gain_tau_joint: null
- would_stop_joint: false
- gain_tau_marginal: null
- would_stop_marginal: false
- joint_vs_marginal: {"ratio_joint_over_marginal": null, "agree": true, "fires": {"joint": false, "marginal": false}}
- first_fire_round: {"tau_joint": null, "tau_marginal": null}
- n_outside_ref: 1
- violations: []
- suspects: []
- r2_flag: false
- r2_max_mwh: 169.15500560614393
- calibration: {"V1": {"mean_z": -0.208, "rms_z": 0.251, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.069, "rms_z": 0.241, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.494, "rms_z": 1.089, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 72.89636357979057, "gap_second_nats": 1.8976107796220276e-08, "n_within_tol": 15, "n_failed": 0, "map_total": -8.485438972154087, "noise_sd_raw": 213043.8597690541, "noise_over_sigma_c": 0.6819089422591736}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 21.8
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [107.726, 5.885, 146.484, 168.176, 448.902, 746.400]
    - [0.000, 0.000, 89.682, 185.400, 579.000, 746.400]
    - [0.000, 250.600, 0.000, 5.898, 0.000, 746.400]
    - [164.241, 71.635, 165.078, 151.689, 424.114, 746.400]
    - [0.000, 250.600, 173.565, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 0.000, 0.000, 746.400]
    - [68.749, 0.000, 129.970, 179.874, 579.000, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 0.000, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [1.74308e+06, 8.13929e+09, 14793.3]
    - [1.88996e+06, 8.12355e+09, 14905.4]
    - [2.88673e+06, 8.1036e+09, 14971.6]
    - [1.53375e+06, 8.15063e+09, 14703.5]
    - [1.43365e+06, 8.13749e+09, 14909.3]
    - [3.36066e+06, 8.09236e+09, 15003.1]
    - [1.71471e+06, 8.13214e+09, 14833.7]
    - [2.58724e+06, 8.11202e+09, 14774.5]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_Balt_s2_r3)
- proposed_at: "2026-11-30T21:29:16+00:00"
- wave: "methods_E_EMU_Balt_s2_r3"
- acq: "qnehvi"
- acq_seed: 20261209
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261209, "dtype": "float64", "bound_snaps": {"to_0": 2, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3667, "E1": 0.9708, "R4": 1.0326}
- noise_raw: {"V1": 14271.730373972581, "E1": 211059.85600546587, "R4": 35.64821912748993}
- predictions: "waves/methods_E_EMU_Balt_s2_r3/predictions.csv"
- graded_at: "2026-11-30T21:29:17+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 7.193608619379168e+16
- gain: 1535923975287104.0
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
- r2_max_mwh: 172.397666665428
- calibration: {"V1": {"mean_z": 0.144, "rms_z": 0.282, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.377, "rms_z": 0.581, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.699, "rms_z": 1.095, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 108.73684799979993, "gap_second_nats": 5.22601446562021e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 2.71539931776557, "noise_sd_raw": 211059.85600546596, "noise_over_sigma_c": 0.6755585601860493}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 28.0
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 68.370, 239.664, 182.330, 115.162, 746.400]
    - [78.422, 90.101, 206.471, 157.775, 221.721, 746.400]
    - [202.357, 165.061, 123.152, 106.198, 390.048, 746.400]
    - [0.000, 0.000, 135.746, 185.400, 0.000, 746.400]
    - [157.564, 250.600, 193.728, 142.447, 579.000, 746.400]
    - [0.000, 78.690, 268.000, 185.400, 0.000, 746.400]
    - [53.147, 250.600, 204.883, 162.136, 579.000, 746.400]
    - [4.513, 0.000, 0.000, 71.405, 579.000, 0.000]
- realized Y (['V1', 'E1', 'R4']):
    - [2.23767e+06, 8.12517e+09, 14797.7]
    - [1.90921e+06, 8.14187e+09, 14708.8]
    - [1.48999e+06, 8.15482e+09, 14778.6]
    - [2.77484e+06, 8.10618e+09, 14858.3]
    - [1.19538e+06, 8.15702e+09, 14849.7]
    - [2.43239e+06, 8.11782e+09, 14793.8]
    - [1.33175e+06, 8.14686e+09, 14871.3]
    - [3.71133e+06, 8.08408e+09, 15323.7]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_Balt_s2_r4)
- proposed_at: "2026-11-30T21:29:54+00:00"
- wave: "methods_E_EMU_Balt_s2_r4"
- acq: "qnehvi"
- acq_seed: 20261210
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261210, "dtype": "float64", "bound_snaps": {"to_0": 2, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.341, "E1": 0.9849, "R4": 1.0364}
- noise_raw: {"V1": 14644.110133768496, "E1": 211648.1797695896, "R4": 39.125123213760354}
- predictions: "waves/methods_E_EMU_Balt_s2_r4/predictions.csv"
- graded_at: "2026-11-30T21:29:55+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 7.278715855560106e+16
- gain: 851072361809376.0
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
- r2_max_mwh: 192.50000590471984
- calibration: {"V1": {"mean_z": 0.075, "rms_z": 0.171, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": -0.14, "rms_z": 0.711, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.653, "rms_z": 1.15, "cov95": 6, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 112.43247212179415, "gap_second_nats": 3.4432154905061907e-09, "n_within_tol": 15, "n_failed": 0, "map_total": 20.958774184577557, "noise_sd_raw": 211648.17976958954, "noise_over_sigma_c": 0.6774416617977754}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 36.3
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [212.438, 71.495, 103.873, 185.400, 374.581, 672.779]
    - [0.000, 250.600, 38.156, 185.400, 579.000, 746.400]
    - [97.713, 9.721, 253.187, 185.400, 103.918, 746.400]
    - [139.211, 65.228, 171.695, 185.400, 244.723, 746.400]
    - [182.084, 39.745, 38.814, 185.400, 442.562, 665.463]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 595.681]
    - [0.000, 0.000, 268.000, 185.400, 124.779, 746.400]
    - [314.298, 216.867, 0.000, 0.000, 372.877, 572.560]
- realized Y (['V1', 'E1', 'R4']):
    - [1.66003e+06, 8.14726e+09, 14705]
    - [1.63846e+06, 8.12831e+09, 14944.3]
    - [2.18073e+06, 8.13112e+09, 14778.6]
    - [1.8224e+06, 8.14453e+09, 14704.2]
    - [1.80685e+06, 8.13823e+09, 14879.9]
    - [2.20335e+06, 8.11384e+09, 14977.7]
    - [2.33163e+06, 8.12234e+09, 14927.9]
    - [1.96568e+06, 8.14079e+09, 14809.3]
<!-- END r4 -->
