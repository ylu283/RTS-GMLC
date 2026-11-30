# methods_E arm qnehvi seed_id 3 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['E1', 'R4', 'N4'])

Ledger: `lanes/B/s0/s3/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/B/s0/s3/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_B_s3_r1)
- proposed_at: "2026-11-30T21:32:37+00:00"
- wave: "methods_E_EMU_B_s3_r1"
- acq: "qnehvi"
- acq_seed: 20261307
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261307, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9984, "R4": 0.9773, "N4": 0.8993}
- noise_raw: {"E1": 202395.95707368548, "R4": 35.99952330835098, "N4": 5.326434434360529}
- predictions: "waves/methods_E_EMU_B_s3_r1/predictions.csv"
- graded_at: "2026-11-30T21:32:38+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 26101676681859.34
- gain: 5940492125575.121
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
- r2_max_mwh: 183.18812042971763
- calibration: {"E1": {"mean_z": 0.126, "rms_z": 0.191, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.439, "rms_z": 0.743, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.338, "rms_z": 0.697, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 52.606932223812755, "gap_second_nats": 7.785818922911858e-08, "n_within_tol": 11, "n_failed": 0, "map_total": -21.830819945828317, "noise_sd_raw": 202395.95707368554, "noise_over_sigma_c": 0.6478272274791823}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 98.57960339772295, "gap_second_nats": 2.230166806782563e-08, "n_within_tol": 13, "n_failed": 0, "map_total": -3.5236995273981915, "noise_sd_raw": 5.32643443436053, "noise_over_sigma_c": 0.5076825526168727}}
- qnehvi_seconds: 24.2
- r1_shared_designs_with_seed: {"0": 0, "1": 1, "2": 1}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 61.689, 181.426, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 345.834, 746.400]
    - [338.600, 3.198, 203.149, 146.811, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 97.247, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 202.324, 173.955, 579.000, 746.400]
    - [0.000, 0.000, 62.851, 185.400, 579.000, 746.400]
    - [156.247, 46.673, 135.993, 150.232, 387.848, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.13985e+09, 14803.9, 3909.99]
    - [8.11657e+09, 14939.3, 4541.69]
    - [8.15223e+09, 14782.7, 3676.09]
    - [8.10489e+09, 14867, 4766.39]
    - [8.13409e+09, 14827.5, 4040.15]
    - [8.12964e+09, 14772.6, 4166.87]
    - [8.12229e+09, 14895.2, 4394.29]
    - [8.14553e+09, 14717.3, 4087.83]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_B_s3_r2)
- proposed_at: "2026-11-30T21:33:04+00:00"
- wave: "methods_E_EMU_B_s3_r2"
- acq: "qnehvi"
- acq_seed: 20261308
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261308, "dtype": "float64", "bound_snaps": {"to_0": 1, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9824, "R4": 0.9858, "N4": 0.976}
- noise_raw: {"E1": 201219.11950966174, "R4": 44.32010883795466, "N4": 5.7218896204730605}
- predictions: "waves/methods_E_EMU_B_s3_r2/predictions.csv"
- graded_at: "2026-11-30T21:33:05+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 27623543296803.168
- gain: 1521866614943.8281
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
- r2_max_mwh: 165.26434909340657
- calibration: {"E1": {"mean_z": 0.363, "rms_z": 0.461, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.296, "rms_z": 0.776, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.692, "rms_z": 0.878, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 68.16418683416731, "gap_second_nats": 8.10556795016737e-08, "n_within_tol": 13, "n_failed": 0, "map_total": -14.784140411630908, "noise_sd_raw": 201219.11950966163, "noise_over_sigma_c": 0.6440604159908608}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 92.43376160101344, "gap_second_nats": 1.3428326894882048e-08, "n_within_tol": 14, "n_failed": 0, "map_total": 8.951125159906919, "noise_sd_raw": 5.72188962047306, "noise_over_sigma_c": 0.5453748777182691}}
- qnehvi_seconds: 25.5
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 250.600, 104.378, 134.645, 0.000, 746.400]
    - [338.600, 0.000, 131.750, 129.897, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 12.471, 649.582]
    - [0.000, 0.000, 194.539, 169.628, 175.013, 746.400]
    - [36.930, 54.992, 219.226, 126.861, 359.356, 746.400]
    - [338.600, 100.588, 186.390, 92.483, 579.000, 746.400]
    - [0.000, 0.000, 237.788, 185.400, 27.349, 746.400]
    - [0.000, 0.000, 146.828, 135.483, 579.000, 698.982]
- realized Y (['E1', 'R4', 'N4']):
    - [8.11583e+09, 14860.8, 4668.38]
    - [8.14611e+09, 14729.1, 3807.82]
    - [8.09811e+09, 14988.8, 4921.37]
    - [8.1228e+09, 14862.6, 4508.79]
    - [8.13951e+09, 14709.8, 4195.72]
    - [8.15812e+09, 14717.3, 3624.49]
    - [8.11338e+09, 14851.3, 4682.82]
    - [8.12703e+09, 14885.8, 4307.08]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_B_s3_r3)
- proposed_at: "2026-11-30T21:33:36+00:00"
- wave: "methods_E_EMU_B_s3_r3"
- acq: "qnehvi"
- acq_seed: 20261309
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261309, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0097, "R4": 0.9867, "N4": 1.0076}
- noise_raw: {"E1": 204934.27634325484, "R4": 50.62879451199446, "N4": 6.927548603286293}
- predictions: "waves/methods_E_EMU_B_s3_r3/predictions.csv"
- graded_at: "2026-11-30T21:33:37+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 28331546062211.457
- gain: 708002765408.2891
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
- r2_max_mwh: 184.5276196227462
- calibration: {"E1": {"mean_z": 0.378, "rms_z": 0.627, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.172, "rms_z": 0.819, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.908, "rms_z": 1.416, "cov95": 6, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 97.1654551271946, "gap_second_nats": 8.679706908765183e-08, "n_within_tol": 15, "n_failed": 0, "map_total": -2.495387362719786, "noise_sd_raw": 204934.27634325487, "noise_over_sigma_c": 0.6559518578257431}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 104.49664185607507, "gap_second_nats": 1.545835814908969e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 24.097860378123176, "noise_sd_raw": 6.927548603286294, "noise_over_sigma_c": 0.6602907820672484}}
- qnehvi_seconds: 30.4
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [172.693, 82.529, 189.638, 134.844, 397.991, 746.400]
    - [0.000, 250.600, 268.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 204.029, 672.262]
    - [0.000, 130.803, 189.330, 163.087, 131.021, 746.400]
    - [338.600, 250.600, 200.125, 0.000, 579.000, 746.400]
    - [186.698, 0.000, 177.929, 185.400, 579.000, 746.400]
    - [338.600, 0.000, 162.979, 185.400, 579.000, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.15381e+09, 14740.8, 3950.85]
    - [8.14273e+09, 14896.3, 3880.27]
    - [8.13318e+09, 14710.5, 4119.69]
    - [8.11035e+09, 14960.5, 4654.97]
    - [8.12783e+09, 14799, 4444.14]
    - [8.16178e+09, 14890.1, 3537.57]
    - [8.14478e+09, 14716.8, 3918.4]
    - [8.14852e+09, 14772.5, 3746.51]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_B_s3_r4)
- proposed_at: "2026-11-30T21:34:12+00:00"
- wave: "methods_E_EMU_B_s3_r4"
- acq: "qnehvi"
- acq_seed: 20261310
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261310, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0129, "R4": 0.993, "N4": 0.975}
- noise_raw: {"E1": 181224.14127189846, "R4": 49.760133751216394, "N4": 9.122452092075955}
- predictions: "waves/methods_E_EMU_B_s3_r4/predictions.csv"
- graded_at: "2026-11-30T21:34:13+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 29709302856392.633
- gain: 1377756794181.1758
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
- r2_max_mwh: 185.02009286798867
- calibration: {"E1": {"mean_z": -0.469, "rms_z": 0.902, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": -0.177, "rms_z": 0.817, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "N4": {"mean_z": 0.072, "rms_z": 0.992, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 90.9439754597015, "gap_second_nats": 1.742433397566856e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 10.806355295973209, "noise_sd_raw": 181224.1412718984, "noise_over_sigma_c": 0.5800606627222673}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 114.83464993707858, "gap_second_nats": 1.5888730331425904e-09, "n_within_tol": 15, "n_failed": 0, "map_total": 40.8978571098486, "noise_sd_raw": 9.122452092075953, "noise_over_sigma_c": 0.869495310850713}}
- qnehvi_seconds: 34.9
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [63.534, 14.616, 258.221, 185.400, 479.118, 746.400]
    - [338.600, 0.000, 268.000, 139.248, 579.000, 746.400]
    - [131.621, 34.259, 268.000, 133.280, 539.276, 746.400]
    - [0.000, 0.000, 131.476, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 225.616, 185.400, 418.352, 746.400]
    - [149.109, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [338.600, 0.000, 0.000, 185.400, 88.181, 746.400]
    - [0.000, 250.600, 268.000, 0.000, 579.000, 746.400]
- realized Y (['E1', 'R4', 'N4']):
    - [8.14136e+09, 14708.8, 4051.4]
    - [8.15511e+09, 14643.4, 3613.61]
    - [8.15067e+09, 14683.6, 3856.94]
    - [8.12578e+09, 14839.7, 4301.64]
    - [8.13167e+09, 14800.7, 4213.03]
    - [8.09533e+09, 15048.7, 4987.06]
    - [8.11986e+09, 14862.5, 4484.12]
    - [8.13854e+09, 14835.3, 3958.29]
<!-- END r4 -->
