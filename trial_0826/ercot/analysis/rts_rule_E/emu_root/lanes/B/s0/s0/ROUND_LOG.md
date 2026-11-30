# methods_E arm qnehvi seed_id 0 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['E1', 'R4', 'N4'])

Ledger: `lanes/B/s0/s0/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/B/s0/s0/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_B_s0_r1)
- proposed_at: "2026-11-30T21:26:09+00:00"
- wave: "methods_E_EMU_B_s0_r1"
- acq: "qnehvi"
- acq_seed: 20261007
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261007, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9984, "R4": 0.9773, "N4": 0.8993}
- noise_raw: {"E1": 202395.95707368548, "R4": 35.99952330835098, "N4": 5.326434434360529}
- predictions: "waves/methods_E_EMU_B_s0_r1/predictions.csv"
- graded_at: "2026-11-30T21:26:10+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 25675401379420.297
- gain: 5514216823136.078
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
- r2_max_mwh: 173.91170699749514
- calibration: {"E1": {"mean_z": 0.078, "rms_z": 0.174, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.822, "rms_z": 1.217, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.542, "rms_z": 0.796, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 52.606932223812755, "gap_second_nats": 7.785818922911858e-08, "n_within_tol": 11, "n_failed": 0, "map_total": -21.830819945828317, "noise_sd_raw": 202395.95707368554, "noise_over_sigma_c": 0.6478272274791823}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 98.57960339772295, "gap_second_nats": 2.230166806782563e-08, "n_within_tol": 13, "n_failed": 0, "map_total": -3.5236995273981915, "noise_sd_raw": 5.32643443436053, "noise_over_sigma_c": 0.5076825526168727}}
- qnehvi_seconds: 24.1
- r1_shared_designs_with_seed: {}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 60.814, 182.340, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 347.902, 746.400]
    - [338.600, 1.159, 202.387, 150.377, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 90.795, 746.400]
    - [268.526, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 74.686, 185.400, 579.000, 746.400]
    - [149.892, 54.550, 134.965, 145.856, 368.440, 746.400]
    - [0.000, 250.600, 0.000, 174.861, 17.138, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.14021e+09, 14888.2, 3916.03]
    - [8.11654e+09, 15078.2, 4545.09]
    - [8.1515e+09, 14789.8, 3679.21]
    - [8.1049e+09, 14923.1, 4779.44]
    - [8.1334e+09, 14853.1, 4116.12]
    - [8.12183e+09, 14872.7, 4358.48]
    - [8.14515e+09, 14688.2, 4114.12]
    - [8.10964e+09, 14918.2, 4717.78]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_B_s0_r2)
- proposed_at: "2026-11-30T21:26:36+00:00"
- wave: "methods_E_EMU_B_s0_r2"
- acq: "qnehvi"
- acq_seed: 20261008
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261008, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9877, "R4": 0.9786, "N4": 0.9749}
- noise_raw: {"E1": 211764.75099443784, "R4": 50.230119498878324, "N4": 5.738850781479767}
- predictions: "waves/methods_E_EMU_B_s0_r2/predictions.csv"
- graded_at: "2026-11-30T21:26:37+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 27161147013031.316
- gain: 1485745633611.0195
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
- r2_max_mwh: 168.9506705836211
- calibration: {"E1": {"mean_z": 0.579, "rms_z": 0.775, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.395, "rms_z": 0.699, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.281, "rms_z": 0.655, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 67.0157547534584, "gap_second_nats": 5.00443473328005e-08, "n_within_tol": 15, "n_failed": 0, "map_total": -14.23534428754404, "noise_sd_raw": 211764.75099443784, "noise_over_sigma_c": 0.6778147819652391}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 95.91166900940733, "gap_second_nats": 2.686466515910979e-08, "n_within_tol": 13, "n_failed": 0, "map_total": 8.271823361635146, "noise_sd_raw": 5.738850781479767, "noise_over_sigma_c": 0.5469915099365655}}
- qnehvi_seconds: 25.8
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 181.161, 0.000, 579.000, 746.400]
    - [0.000, 0.000, 164.709, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 167.263, 185.400, 108.179, 746.400]
    - [338.600, 250.600, 174.929, 0.000, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 148.181]
    - [210.415, 47.947, 168.356, 125.286, 408.157, 746.400]
    - [121.341, 0.000, 143.938, 160.283, 520.123, 746.400]
    - [0.000, 250.600, 158.948, 185.400, 43.269, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.14459e+09, 14867.5, 3795.48]
    - [8.12784e+09, 14884.4, 4245.65]
    - [8.11652e+09, 14939.2, 4604.12]
    - [8.15826e+09, 14783.5, 3580.13]
    - [8.09789e+09, 15109.3, 4927.09]
    - [8.15191e+09, 14687.3, 3978.09]
    - [8.13969e+09, 14774.7, 4080.03]
    - [8.12347e+09, 14769.2, 4496.73]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_B_s0_r3)
- proposed_at: "2026-11-30T21:27:11+00:00"
- wave: "methods_E_EMU_B_s0_r3"
- acq: "qnehvi"
- acq_seed: 20261009
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261009, "dtype": "float64", "bound_snaps": {"to_0": 9, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0316, "R4": 0.983, "N4": 1.0035}
- noise_raw: {"E1": 220283.77433415706, "R4": 46.1231378539226, "N4": 6.401584433004247}
- predictions: "waves/methods_E_EMU_B_s0_r3/predictions.csv"
- graded_at: "2026-11-30T21:27:12+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 28309673115178.617
- gain: 1148526102147.3008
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
- r2_max_mwh: 170.32488957348852
- calibration: {"E1": {"mean_z": 0.07, "rms_z": 0.314, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.428, "rms_z": 1.135, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.48, "rms_z": 0.844, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 84.81260885336256, "gap_second_nats": 9.954689517144288e-09, "n_within_tol": 15, "n_failed": 0, "map_total": -4.209013998959886, "noise_sd_raw": 220283.77433415718, "noise_over_sigma_c": 0.705082398131068}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 131.50080816307275, "gap_second_nats": 1.6782781386837087e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 24.374276043245935, "noise_sd_raw": 6.401584433004247, "noise_over_sigma_c": 0.6101591535182785}}
- qnehvi_seconds: 33.4
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 250.600, 163.175, 170.241, 234.710, 746.400]
    - [0.000, 250.600, 80.811, 185.400, 0.000, 642.364]
    - [0.000, 0.000, 0.000, 185.400, 25.949, 609.820]
    - [201.102, 139.923, 153.630, 139.641, 377.137, 746.400]
    - [338.600, 0.000, 268.000, 0.000, 579.000, 746.400]
    - [338.600, 0.000, 16.506, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 33.453, 185.400, 579.000, 691.346]
    - [228.572, 0.000, 117.921, 185.400, 448.885, 673.588]
- realized Y (['E1', 'R4', 'N4']):
    - [8.13389e+09, 14950.6, 4247.89]
    - [8.11462e+09, 14972.7, 4660.96]
    - [8.09867e+09, 14928.6, 4907.35]
    - [8.15597e+09, 14686.9, 3932.13]
    - [8.14993e+09, 14889.8, 3666.46]
    - [8.1364e+09, 14850.5, 4010.22]
    - [8.11835e+09, 14965, 4461.16]
    - [8.14311e+09, 14672.3, 4032.6]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_B_s0_r4)
- proposed_at: "2026-11-30T21:27:54+00:00"
- wave: "methods_E_EMU_B_s0_r4"
- acq: "qnehvi"
- acq_seed: 20261010
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261010, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0204, "R4": 0.9892, "N4": 0.975}
- noise_raw: {"E1": 199254.80773965013, "R4": 44.25912865607396, "N4": 6.777308106679828}
- predictions: "waves/methods_E_EMU_B_s0_r4/predictions.csv"
- graded_at: "2026-11-30T21:27:55+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 28547592625942.67
- gain: 237919510764.0547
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
- r2_max_mwh: 195.66368486582397
- calibration: {"E1": {"mean_z": -0.646, "rms_z": 0.882, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.577, "rms_z": 0.826, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.641, "rms_z": 0.999, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 107.30389631301799, "gap_second_nats": 1.0505271319516396e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 11.002623980781184, "noise_sd_raw": 199254.80773965013, "noise_over_sigma_c": 0.6377730638803245}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 148.23276109158832, "gap_second_nats": 1.995258358533647e-07, "n_within_tol": 15, "n_failed": 0, "map_total": 41.44488239348445, "noise_sd_raw": 6.7773081066798255, "noise_over_sigma_c": 0.6459707937592059}}
- qnehvi_seconds: 41.1
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [108.194, 0.000, 102.644, 185.400, 449.940, 624.583]
    - [0.000, 250.600, 206.632, 88.691, 0.000, 746.400]
    - [338.600, 0.000, 145.120, 169.694, 441.602, 746.400]
    - [4.005, 0.000, 123.305, 185.400, 421.174, 704.014]
    - [172.152, 0.000, 115.544, 185.400, 412.540, 606.648]
    - [338.600, 250.600, 0.000, 0.000, 94.218, 0.000]
    - [0.000, 250.600, 182.819, 0.000, 0.000, 746.400]
    - [230.672, 55.251, 131.464, 157.109, 410.861, 641.561]
- realized Y (['E1', 'R4', 'N4']):
    - [8.13319e+09, 14785.1, 4233.47]
    - [8.11966e+09, 14892.3, 4604.2]
    - [8.14816e+09, 14717.7, 3863.21]
    - [8.12556e+09, 14882.7, 4343.08]
    - [8.13897e+09, 14748, 4172.9]
    - [8.09828e+09, 14910.6, 4999.6]
    - [8.11478e+09, 14914.8, 4746.06]
    - [8.14902e+09, 14738.2, 4020.97]
<!-- END r4 -->
