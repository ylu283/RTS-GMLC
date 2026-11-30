# methods_E arm qnehvi seed_id 0 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['V1', 'E1', 'R4'])

Ledger: `lanes/Balt/s0/s0/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5 OPEN: see README.md for the two readings of a fire. Halts ONLY per plan 1.2/1.3
(HALT_FOR_DECISION.md). Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch lanes/Balt/s0/s0/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_EMU_Balt_s0_r1)
- proposed_at: "2026-11-30T21:24:39+00:00"
- wave: "methods_E_EMU_Balt_s0_r1"
- acq: "qnehvi"
- acq_seed: 20261007
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261007, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.4103, "E1": 0.9983, "R4": 0.9853}
- noise_raw: {"V1": 14926.283294801455, "E1": 202425.21792552556, "R4": 19.879583284679043}
- predictions: "waves/methods_E_EMU_Balt_s0_r1/predictions.csv"
- graded_at: "2026-11-30T21:24:40+00:00"
- n_train: 56
- n_hv: 56
- cumulative_hv: 6.440500997967457e+16
- gain: 1.225479514509604e+16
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
- r2_max_mwh: 195.0439305658495
- calibration: {"V1": {"mean_z": 0.013, "rms_z": 0.17, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.126, "rms_z": 0.235, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.788, "rms_z": 1.2, "cov95": 7, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 51.178476803638326, "gap_second_nats": 1.4681590698728542e-07, "n_within_tol": 12, "n_failed": 0, "map_total": -21.83085883258709, "noise_sd_raw": 202425.21792552562, "noise_over_sigma_c": 0.6479208853604725}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 17.2
- r1_shared_designs_with_seed: {}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 225.420, 0.000, 158.098, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 509.183, 746.400]
    - [17.243, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [227.833, 39.422, 65.258, 180.110, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 0.000, 746.400]
    - [217.268, 107.322, 50.854, 147.184, 360.735, 746.400]
    - [330.738, 117.701, 94.196, 137.628, 579.000, 746.400]
    - [0.000, 0.000, 213.546, 185.400, 579.000, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [2.64939e+06, 8.10823e+09, 14931.3]
    - [2.10927e+06, 8.1172e+09, 14938.7]
    - [3.40322e+06, 8.0865e+09, 15223]
    - [1.52099e+06, 8.14136e+09, 14807.7]
    - [3.00564e+06, 8.09835e+09, 14949.7]
    - [1.68379e+06, 8.14656e+09, 14656.4]
    - [1.29726e+06, 8.1531e+09, 14791.7]
    - [1.75532e+06, 8.13034e+09, 14756.7]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_EMU_Balt_s0_r2)
- proposed_at: "2026-11-30T21:25:03+00:00"
- wave: "methods_E_EMU_Balt_s0_r2"
- acq: "qnehvi"
- acq_seed: 20261008
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261008, "dtype": "float64", "bound_snaps": {"to_0": 4, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3695, "E1": 0.9658, "R4": 0.988}
- noise_raw: {"V1": 14708.869128087226, "E1": 214794.0607706611, "R4": 24.06097414872384}
- predictions: "waves/methods_E_EMU_Balt_s0_r2/predictions.csv"
- graded_at: "2026-11-30T21:25:04+00:00"
- n_train: 64
- n_hv: 64
- cumulative_hv: 7.077200772570873e+16
- gain: 6366997746034160.0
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
- r2_max_mwh: 167.30797344449738
- calibration: {"V1": {"mean_z": -0.122, "rms_z": 0.242, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.124, "rms_z": 0.296, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.72, "rms_z": 1.712, "cov95": 5, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 81.9205530279506, "gap_second_nats": 3.7774853467453795e-08, "n_within_tol": 15, "n_failed": 0, "map_total": -9.851587192177707, "noise_sd_raw": 214794.06077066102, "noise_over_sigma_c": 0.6875109704755253}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 23.0
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [88.248, 7.317, 180.446, 149.260, 442.968, 746.400]
    - [0.000, 250.600, 0.000, 31.616, 0.000, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 43.459, 746.400]
    - [0.000, 0.000, 96.749, 142.505, 579.000, 746.400]
    - [187.329, 105.374, 147.612, 131.941, 398.177, 746.400]
    - [0.000, 0.000, 0.000, 0.000, 0.000, 746.400]
    - [0.000, 250.600, 190.769, 173.646, 579.000, 746.400]
    - [0.000, 0.000, 192.598, 144.831, 434.260, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [1.75059e+06, 8.13953e+09, 14816.5]
    - [2.84053e+06, 8.10489e+09, 15033.3]
    - [2.50344e+06, 8.11604e+09, 14741.5]
    - [1.91667e+06, 8.12459e+09, 14911.8]
    - [1.52039e+06, 8.15324e+09, 14701.4]
    - [3.36564e+06, 8.09169e+09, 14972.2]
    - [1.42767e+06, 8.13872e+09, 14805.1]
    - [1.9473e+06, 8.12999e+09, 14768.7]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_EMU_Balt_s0_r3)
- proposed_at: "2026-11-30T21:25:34+00:00"
- wave: "methods_E_EMU_Balt_s0_r3"
- acq: "qnehvi"
- acq_seed: 20261009
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261009, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3605, "E1": 0.9593, "R4": 1.0183}
- noise_raw: {"V1": 14280.434732304639, "E1": 212313.04719803107, "R4": 55.37112431337974}
- predictions: "waves/methods_E_EMU_Balt_s0_r3/predictions.csv"
- graded_at: "2026-11-30T21:25:35+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 7.305119843207936e+16
- gain: 2279190706370632.0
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
- r2_max_mwh: 185.2102426487611
- calibration: {"V1": {"mean_z": -0.074, "rms_z": 0.157, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": 0.112, "rms_z": 0.365, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.402, "rms_z": 0.735, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 88.28134372052733, "gap_second_nats": 7.557492054388604e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 1.6291569396569656, "noise_sd_raw": 212313.04719803107, "noise_over_sigma_c": 0.6795697637076948}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 28.7
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 20.890, 245.703, 185.400, 199.642, 746.400]
    - [0.000, 0.000, 160.844, 185.400, 0.000, 746.400]
    - [54.861, 91.416, 222.807, 185.400, 252.983, 746.400]
    - [0.000, 250.600, 62.575, 185.400, 579.000, 746.400]
    - [154.436, 250.600, 182.089, 157.827, 579.000, 746.400]
    - [53.582, 250.600, 205.554, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 189.404, 185.400, 171.840, 746.400]
    - [0.000, 0.000, 71.083, 185.400, 0.000, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [2.16644e+06, 8.12734e+09, 14740.2]
    - [2.74148e+06, 8.10806e+09, 14891.6]
    - [1.8388e+06, 8.14062e+09, 14823.9]
    - [1.58955e+06, 8.13077e+09, 14971.9]
    - [1.20997e+06, 8.15622e+09, 14704.7]
    - [1.32492e+06, 8.14613e+09, 14822.6]
    - [2.33441e+06, 8.12223e+09, 14793.1]
    - [2.87972e+06, 8.1028e+09, 14902.6]
<!-- END r3 -->

<!-- BEGIN r4 -->
## Round 4 (methods_E_EMU_Balt_s0_r4)
- proposed_at: "2026-11-30T21:26:11+00:00"
- wave: "methods_E_EMU_Balt_s0_r4"
- acq: "qnehvi"
- acq_seed: 20261010
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261010, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"V1": 0.3423, "E1": 0.9759, "R4": 1.0234}
- noise_raw: {"V1": 14291.889356212954, "E1": 191254.4692034616, "R4": 52.51151057038756}
- predictions: "waves/methods_E_EMU_Balt_s0_r4/predictions.csv"
- graded_at: "2026-11-30T21:26:12+00:00"
- n_train: 80
- n_hv: 80
- cumulative_hv: 7.45176855345e+16
- gain: 1466487102420640.0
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
- r2_max_mwh: 213.53142196284978
- calibration: {"V1": {"mean_z": 0.067, "rms_z": 0.201, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "E1": {"mean_z": -0.127, "rms_z": 0.612, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}, "R4": {"mean_z": 0.185, "rms_z": 0.713, "cov95": 8, "n_abs_z_gt3": 0, "transform": "std"}}
- C2_review: false
- C3_review: false
- halt: null
- decision: "graded (record_only)"
- fit_info: {"V1": {"fit_definition": "house"}, "E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 131.4943359259807, "gap_second_nats": 9.770499076466876e-09, "n_within_tol": 15, "n_failed": 0, "map_total": 17.106347434702755, "noise_sd_raw": 191254.46920346151, "noise_over_sigma_c": 0.612165649543945}, "R4": {"fit_definition": "house"}}
- qnehvi_seconds: 35.7
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [194.570, 205.931, 70.528, 109.809, 354.646, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 579.000, 559.967]
    - [0.000, 0.000, 44.138, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 376.599, 746.400]
    - [218.166, 182.424, 123.293, 119.280, 413.476, 746.400]
    - [0.000, 250.600, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 0.000, 746.400]
    - [193.094, 0.000, 82.814, 185.400, 306.037, 746.400]
- realized Y (['V1', 'E1', 'R4']):
    - [1.59568e+06, 8.15025e+09, 14731.9]
    - [2.25337e+06, 8.11351e+09, 14921.1]
    - [1.96202e+06, 8.11985e+09, 14989.3]
    - [1.91704e+06, 8.13287e+09, 14807.8]
    - [1.40805e+06, 8.15697e+09, 14680.2]
    - [1.71204e+06, 8.12606e+09, 14966.9]
    - [2.59725e+06, 8.11239e+09, 14805.4]
    - [1.90558e+06, 8.13711e+09, 14755]
<!-- END r4 -->
