# methods_E arm qnehvi seed_id 2 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['E1', 'R4', 'N4'])

Ledger: `lanes/B/s0/s2/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/B/s0/s2/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_B_s2_r1)
- proposed_at: "2026-11-30T21:30:31+00:00"
- wave: "methods_E_EMU_B_s2_r1"
- acq: "qnehvi"
- acq_seed: 20261207
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261207, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9984, "R4": 0.9773, "N4": 0.8993}
- noise_raw: {"E1": 202395.95707368548, "R4": 35.99952330835098, "N4": 5.326434434360529}
- predictions: "waves/methods_E_EMU_B_s2_r1/predictions.csv"
- graded_at: "2026-11-30T21:30:32+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 26221031682108.098
- gain: 6059847125823.879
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
- r2_max_mwh: 181.15539574795716
- calibration: {"E1": {"mean_z": 0.047, "rms_z": 0.126, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.313, "rms_z": 0.514, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.594, "rms_z": 0.82, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 52.606932223812755, "gap_second_nats": 7.785818922911858e-08, "n_within_tol": 11, "n_failed": 0, "map_total": -21.830819945828317, "noise_sd_raw": 202395.95707368554, "noise_over_sigma_c": 0.6478272274791823}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 98.57960339772295, "gap_second_nats": 2.230166806782563e-08, "n_within_tol": 13, "n_failed": 0, "map_total": -3.5236995273981915, "noise_sd_raw": 5.32643443436053, "noise_over_sigma_c": 0.5076825526168727}}
- qnehvi_seconds: 24.7
- r1_shared_designs_with_seed: {"0": 0, "1": 1}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 60.384, 183.017, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 353.332, 746.400]
    - [338.600, 0.000, 207.600, 145.465, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 103.033, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 81.841, 185.400, 485.437, 746.400]
    - [146.255, 46.322, 138.476, 148.681, 392.893, 746.400]
    - [0.000, 0.000, 224.372, 179.594, 579.000, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.14013e+09, 14828.8, 3918.81]
    - [8.11582e+09, 14837, 4549.83]
    - [8.15209e+09, 14743.3, 3689.55]
    - [8.10537e+09, 14926.5, 4767.67]
    - [8.13373e+09, 14774.3, 4048]
    - [8.12324e+09, 14821, 4378.33]
    - [8.1446e+09, 14718.2, 4104.2]
    - [8.13133e+09, 14862.5, 4170.7]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_B_s2_r2)
- proposed_at: "2026-11-30T21:30:57+00:00"
- wave: "methods_E_EMU_B_s2_r2"
- acq: "qnehvi"
- acq_seed: 20261208
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261208, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0123, "R4": 0.9866, "N4": 0.9898}
- noise_raw: {"E1": 208953.5436047011, "R4": 37.23905070093518, "N4": 6.057238324962011}
- predictions: "waves/methods_E_EMU_B_s2_r2/predictions.csv"
- graded_at: "2026-11-30T21:30:58+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 27701999823249.29
- gain: 1480968141141.1914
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
- r2_max_mwh: 190.8544209448689
- calibration: {"E1": {"mean_z": 0.347, "rms_z": 0.418, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.835, "rms_z": 1.375, "cov95": 6, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.05, "rms_z": 0.584, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 65.79887221834441, "gap_second_nats": 1.0427084973230194e-08, "n_within_tol": 12, "n_failed": 0, "map_total": -14.656451696184904, "noise_sd_raw": 208953.54360470103, "noise_over_sigma_c": 0.6688166936857428}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 91.58931575649183, "gap_second_nats": 2.8156097897635846e-08, "n_within_tol": 14, "n_failed": 0, "map_total": 8.634016353912468, "noise_sd_raw": 6.05723832496201, "noise_over_sigma_c": 0.5773382273867517}}
- qnehvi_seconds: 24.3
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 0.000, 0.000, 185.400, 579.000, 160.815]
    - [0.000, 250.600, 56.533, 136.222, 0.000, 746.400]
    - [338.600, 36.139, 100.309, 132.232, 579.000, 746.400]
    - [338.600, 98.494, 268.000, 0.000, 579.000, 746.400]
    - [338.600, 139.281, 94.752, 98.868, 284.741, 746.400]
    - [0.000, 148.245, 169.277, 112.175, 154.631, 746.400]
    - [0.000, 0.000, 22.454, 185.400, 579.000, 713.314]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 437.541]
- realized Y (['E1', 'R4', 'N4']):
    - [8.09892e+09, 15141.5, 4888.59]
    - [8.11248e+09, 14855.9, 4714.25]
    - [8.14746e+09, 14871.1, 3823.9]
    - [8.15914e+09, 14734.8, 3538.42]
    - [8.15218e+09, 14676.7, 4001.26]
    - [8.12866e+09, 14817, 4441.25]
    - [8.11834e+09, 14975.8, 4449.36]
    - [8.11106e+09, 14958.5, 4651.29]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_B_s2_r3)
- proposed_at: "2026-11-30T21:31:31+00:00"
- wave: "methods_E_EMU_B_s2_r3"
- acq: "qnehvi"
- acq_seed: 20261209
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261209, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0111, "R4": 0.9843, "N4": 0.9708}
- noise_raw: {"E1": 223138.7574421875, "R4": 55.22613915395917, "N4": 6.856842058520744}
- predictions: "waves/methods_E_EMU_B_s2_r3/predictions.csv"
- graded_at: "2026-11-30T21:31:31+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 28604006332114.95
- gain: 902006508865.6602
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
- r2_max_mwh: 176.9846787909344
- calibration: {"E1": {"mean_z": -0.011, "rms_z": 0.586, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.355, "rms_z": 0.767, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": -0.255, "rms_z": 0.598, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 88.70283542438973, "gap_second_nats": 1.8115757782766195e-08, "n_within_tol": 15, "n_failed": 0, "map_total": -2.13071713641072, "noise_sd_raw": 223138.75744218755, "noise_over_sigma_c": 0.7142206033507595}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 104.06152074804407, "gap_second_nats": 4.905309936020785e-08, "n_within_tol": 14, "n_failed": 0, "map_total": 23.431131124213373, "noise_sd_raw": 6.856842058520743, "noise_over_sigma_c": 0.6535514746420547}}
- qnehvi_seconds: 32.4
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [190.851, 0.000, 94.134, 185.400, 368.258, 746.400]
    - [338.600, 0.000, 268.000, 0.000, 579.000, 746.400]
    - [0.000, 0.000, 163.419, 185.400, 350.838, 746.400]
    - [210.355, 78.412, 183.428, 127.283, 381.250, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 311.824, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 10.517, 604.583]
    - [338.600, 0.000, 100.896, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 0.000, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.13895e+09, 14819.6, 4146.64]
    - [8.14953e+09, 14782.1, 3649.23]
    - [8.12718e+09, 14832.8, 4326.16]
    - [8.15473e+09, 14761.1, 3948.74]
    - [8.13224e+09, 14868.7, 4220.17]
    - [8.09726e+09, 14953.6, 4934.37]
    - [8.14332e+09, 14807.7, 3853.38]
    - [8.11189e+09, 14822.4, 4728.45]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_B_s2_r4)
- proposed_at: "2026-11-30T21:32:10+00:00"
- wave: "methods_E_EMU_B_s2_r4"
- acq: "qnehvi"
- acq_seed: 20261210
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261210, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0122, "R4": 0.9905, "N4": 0.974}
- noise_raw: {"E1": 264184.84157839254, "R4": 55.706268184225834, "N4": 5.724904335142334}
- predictions: "waves/methods_E_EMU_B_s2_r4/predictions.csv"
- graded_at: "2026-11-30T21:32:11+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 30895622167892.777
- gain: 2291615835777.828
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
- r2_max_mwh: 173.36513536062444
- calibration: {"E1": {"mean_z": 0.286, "rms_z": 0.351, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": -0.61, "rms_z": 1.131, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": -0.01, "rms_z": 1.116, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 126.97454137841068, "gap_second_nats": 2.3196953691240196e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 11.230720751626933, "noise_sd_raw": 264184.8415783926, "noise_over_sigma_c": 0.8456005541624951}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 143.07151911928074, "gap_second_nats": 2.4560385725180822e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 41.555726366330994, "noise_sd_raw": 5.724904335142333, "noise_over_sigma_c": 0.5456622215422792}}
- qnehvi_seconds: 37.8
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 250.600, 0.000, 67.382, 162.891, 746.400]
    - [338.600, 0.000, 201.055, 0.000, 579.000, 746.400]
    - [0.000, 250.600, 213.726, 185.400, 0.000, 746.400]
    - [0.000, 0.000, 268.000, 0.000, 579.000, 746.400]
    - [64.607, 104.534, 219.216, 177.894, 225.050, 746.400]
    - [338.600, 0.000, 0.000, 0.000, 579.000, 746.400]
    - [338.600, 0.000, 0.000, 0.000, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 176.623, 642.602]
- realized Y (['E1', 'R4', 'N4']):
    - [8.14004e+09, 14893.9, 4291.93]
    - [8.14635e+09, 14629.3, 3776.33]
    - [8.12198e+09, 14787.3, 4522.31]
    - [8.13026e+09, 14892.8, 4188.26]
    - [8.14187e+09, 14690.7, 4221.06]
    - [8.12975e+09, 14876, 4186.01]
    - [8.10504e+09, 14890.9, 4821.94]
    - [8.10891e+09, 14854.2, 4662.53]
<!-- END r4 -->
