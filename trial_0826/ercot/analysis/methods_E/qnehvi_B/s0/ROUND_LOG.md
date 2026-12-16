# methods_E arm qnehvi_B seed_id 0 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['E1', 'R4', 'N4'])

Ledger: `analysis/methods_E/qnehvi_B/s0/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5: moot under tau_exact = 0 -> cap-only (AMENDMENT 2026-11-30, PROVISIONAL); gain / tau_res is report-only.
Halts ONLY per plan 1.2/1.3 (HALT_FOR_DECISION.md); HOLD_FOR_KAY_r<k>.md (72 D10) holds submission only.
Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch analysis/methods_E/qnehvi_B/s0/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_qnehviB_s0_r1)
- proposed_at: "2026-11-30T22:00:08+00:00"
- wave: "methods_E_qnehviB_s0_r1"
- acq: "qnehvi"
- acq_seed: 20261007
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261007, "dtype": "float64", "bound_snaps": {"to_0": 0, "to_1": 1, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9161, "R4": 0.9941, "N4": 0.8785}
- noise_raw: {"E1": 190819.602828824, "R4": 55.83126554659233, "N4": 5.0891228107550415}
- predictions: "waves/methods_E_qnehviB_s0_r1/predictions.csv"
- reopt_slots: {}
- replicate_slots: []
- n_replicate_slots: 0
- replicate_review: false
- replicate_of: ["", "", "", "", "", "", "", "", "", "", "", ""]
- cross_arm_duplicates: {"total": 0, "by_lane": {"qnehvi:s0:r1": {"wave": "methods_E_qnehvi_s0_r1", "count": 0, "pairs_this_other": [], "u": []}}, "note": "72 D7 deferred: both arms run in full; a duplicate is the first multi-site exact-replicate check"}
- graded_at: "2026-12-01T03:21:38+00:00"
- n_train: 60
- n_hv: 60
- cumulative_hv: 25080806642689.723
- gain: 5907348940451.129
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
- r2_max_mwh: 155.184859
- flags: {"evaluated": 12, "of": 12, "values": {"1": {"R3": 0.0, "N3": 90956.700534, "N1": 34665.0, "N4": 3695.0, "N1_off": 30970.0, "dN1_off": 220.0}, "2": {"R3": 0.0, "N3": 90949.502283, "N1": 34528.0, "N4": 3754.0, "N1_off": 30774.0, "dN1_off": 24.0}, "3": {"R3": 0.0, "N3": 90953.96876100001, "N1": 34775.0, "N4": 3999.0, "N1_off": 30776.0, "dN1_off": 26.0}, "4": {"R3": 0.0, "N3": 90955.03721899999, "N1": 35671.0, "N4": 4786.0, "N1_off": 30885.0, "dN1_off": 135.0}, "5": {"R3": 0.0, "N3": 90951.29341700001, "N1": 34834.0, "N4": 4088.0, "N1_off": 30746.0, "dN1_off": -4.0}, "6": {"R3": 0.0, "N3": 90951.205035, "N1": 35758.0, "N4": 4960.0, "N1_off": 30798.0, "dN1_off": 48.0}, "7": {"R3": 0.0, "N3": 90952.896926, "N1": 35435.0, "N4": 4548.0, "N1_off": 30887.0, "dN1_off": 137.0}, "8": {"R3": 0.0, "N3": 90954.14455, "N1": 34452.0, "N4": 3523.0, "N1_off": 30929.0, "dN1_off": 179.0}, "9": {"R3": 0.0, "N3": 90952.419153, "N1": 35043.0, "N4": 4076.0, "N1_off": 30967.0, "dN1_off": 217.0}, "10": {"R3": 0.0, "N3": 90952.51861, "N1": 35016.0, "N4": 4291.0, "N1_off": 30725.0, "dN1_off": -25.0}, "11": {"R3": 0.0, "N3": 90948.437198, "N1": 34868.0, "N4": 4004.0, "N1_off": 30864.0, "dN1_off": 114.0}, "12": {"R3": 0.0, "N3": 90951.47633, "N1": 35222.0, "N4": 4566.0, "N1_off": 30656.0, "dN1_off": -94.0}}, "source": {"1": "pool_objectives.pool_row (slim tables)", "2": "pool_objectives.pool_row (slim tables)", "3": "pool_objectives.pool_row (slim tables)", "4": "pool_objectives.pool_row (slim tables)", "5": "pool_objectives.pool_row (slim tables)", "6": "pool_objectives.pool_row (slim tables)", "7": "pool_objectives.pool_row (slim tables)", "8": "pool_objectives.pool_row (slim tables)", "9": "pool_objectives.pool_row (slim tables)", "10": "pool_objectives.pool_row (slim tables)", "11": "pool_objectives.pool_row (slim tables)", "12": "pool_objectives.pool_row (slim tables)"}, "thresholds": {"R3_mwh": 1.0, "N3_mwh": 90973.7, "N1_off_base": 30750.0, "N1_off_flag_a_line_h": 462.7}, "R3": false, "N3": false, "N1_off": false, "N1_off_b_c": "not evaluated in the machinery (per-line data; analysis-time, design space 8.8)", "max": {"R3": 0.0, "N3": 90956.700534, "dN1_off": 220.0}}
- calibration: {"E1": {"mean_z": -0.302, "rms_z": 0.99, "cov95": 11, "n_abs_z_gt3": 0, "transform": "std", "cov95_new": 11, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}, "R4": {"mean_z": 0.746, "rms_z": 1.476, "cov95": 10, "n_abs_z_gt3": 1, "transform": "std", "cov95_new": 10, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}, "N4": {"mean_z": 0.901, "rms_z": 1.905, "cov95": 7, "n_abs_z_gt3": 1, "transform": "std", "cov95_new": 7, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}}
- C2_review: true
- C3_review: false
- replicate_c2: false
- halt: null
- decision: "graded (record_only) -> r2"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 52.85438687552646, "gap_second_nats": 9.459363070618565e-09, "n_within_tol": 12, "n_failed": 0, "map_total": -20.024637084618575, "noise_sd_raw": 190819.6028288239, "noise_over_sigma_c": 0.6107737330161715}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 97.68970493140566, "gap_second_nats": 3.9116418548701404e-08, "n_within_tol": 13, "n_failed": 0, "map_total": -4.395588564347431, "noise_sd_raw": 5.089122810755042, "noise_over_sigma_c": 0.4850634868379934}}
- qnehvi_seconds: 34.8
- reproposal_radius_u: 0.05
- r1_shared_designs_with_seed: {}
- gain_tau_res: 6.333691576618109
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 111.075, 185.400, 579.000, 746.400]
    - [338.600, 0.000, 268.000, 0.000, 579.000, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 122.505, 185.400, 99.772, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 63.970, 746.400]
    - [0.000, 0.000, 181.184, 185.400, 198.266, 746.400]
    - [338.600, 0.000, 253.757, 185.400, 579.000, 746.400]
    - [175.044, 0.000, 180.600, 185.400, 386.841, 746.400]
    - [338.600, 0.000, 0.000, 0.000, 579.000, 746.400]
    - [338.600, 0.000, 127.759, 0.000, 579.000, 746.400]
    - [0.000, 0.000, 4.523, 185.400, 579.000, 746.400]
- incumbents (72 D6; non-dominated subset of the pre-round GP posterior MEAN over the evaluated HV-eligible designs; K1 = max chord distance, K2 = closest to utopia (68); n_replicates = evaluated designs equal to 1e-10 in u; n_candidates 48):
    | key | u | posterior mean ['E1', 'R4', 'N4'] | observed | n_replicates | knee |
    |---|---|---|---|---|---|
    | n0_E:5 | [0.275976, 0.070628, 0.579784, 0.718825, 0.831032, 0.008969] | ['8.10764e+09', '15160.7', '4888.33'] | ['8.10763e+09', '15225', '4889'] | 1 |  |
    | n0_E:12 | [0.336956, 0.784783, 0.240973, 0.828505, 0.083478, 0.136005] | ['8.10847e+09', '15004.4', '4934.74'] | ['8.10846e+09', '14997', '4936'] | 1 |  |
    | n0_E:1 | [0.162092, 0.42157, 0.076715, 0.08876, 0.633545, 0.187538] | ['8.10883e+09', '15090.8', '4915.99'] | ['8.10882e+09', '15082', '4917'] | 1 |  |
    | n0_E:25 | [0.010041, 0.253203, 0.627336, 0.50437, 0.097633, 0.551951] | ['8.11352e+09', '14978.1', '4790.18'] | ['8.11351e+09', '14959', '4790'] | 1 |  |
    | n0_E:45 | [0.476003, 0.002623, 0.900912, 0.051765, 0.071883, 0.6628] | ['8.11776e+09', '15068.1', '4744.93'] | ['8.11774e+09', '15141', '4746'] | 1 |  |
    | n0_E:19 | [0.66275, 0.328981, 0.214968, 0.69341, 0.361889, 0.122839] | ['8.11869e+09', '15012', '4765.93'] | ['8.11868e+09', '14977', '4766'] | 1 |  |
    | n0_E:16 | [0.225013, 0.691882, 0.728505, 0.479079, 0.389897, 0.064826] | ['8.11964e+09', '15075.8', '4741.54'] | ['8.11965e+09', '15117', '4741'] | 1 |  |
    | n0_E:26 | [0.838224, 0.965631, 0.098081, 0.449758, 0.921052, 0.053252] | ['8.12125e+09', '14998.5', '4589.3'] | ['8.12124e+09', '15043', '4589'] | 1 |  |
    | n0_E:3 | [0.693485, 0.190382, 0.401454, 0.423224, 0.05252, 0.864477] | ['8.12385e+09', '14928.1', '4597.86'] | ['8.12384e+09', '14928', '4598'] | 1 |  |
    | n0_E:24 | [0.072122, 0.602094, 0.036221, 0.925818, 0.848117, 0.679052] | ['8.12673e+09', '15030.2', '4401.61'] | ['8.12673e+09', '15091', '4402'] | 1 |  |
    | n0_E:15 | [0.928187, 0.027303, 0.015588, 0.533596, 0.565983, 0.564289] | ['8.12762e+09', '14910.1', '4427.48'] | ['8.12759e+09', '14916', '4429'] | 1 |  |
    | n0_E:37 | [0.289399, 0.308884, 0.016924, 0.278287, 0.974574, 0.839345] | ['8.12809e+09', '14916.4', '4404.3'] | ['8.1281e+09', '14926', '4405'] | 1 |  |
    | n0_E:17 | [0.192861, 0.060195, 0.259493, 0.794492, 0.952716, 0.94627] | ['8.12945e+09', '14853.7', '4287.64'] | ['8.12945e+09', '14829', '4288'] | 1 |  |
    | n0_E:33 | [0.147686, 0.214513, 0.514069, 0.912138, 0.562305, 0.892915] | ['8.13487e+09', '14795.3', '4282.83'] | ['8.13487e+09', '14746', '4283'] | 1 |  |
    | n0_E:40 | [0.02697, 0.639166, 0.783964, 0.812018, 0.644657, 0.732406] | ['8.14143e+09', '14864.9', '4204.85'] | ['8.1414e+09', '14883', '4205'] | 1 |  |
    | n0_E:11 | [0.508866, 0.496185, 0.516398, 0.149015, 0.900066, 0.633735] | ['8.146e+09', '14805.8', '4159.48'] | ['8.14596e+09', '14774', '4158'] | 1 |  |
    | n0_E:21 | [0.369261, 0.46314, 0.771991, 0.397946, 0.521175, 0.751831] | ['8.14957e+09', '14795.8', '4195.27'] | ['8.1496e+09', '14799', '4196'] | 1 |  |
    | n0_E:10 | [0.80744, 0.577017, 0.284521, 0.683479, 0.727039, 0.811002] | ['8.1526e+09', '14751.3', '4002.9'] | ['8.1526e+09', '14741', '4002'] | 1 |  |
    | n0_E:7 | [0.868423, 0.286199, 0.879066, 0.761299, 0.484367, 0.933703] | ['8.15862e+09', '14727.9', '3940.3'] | ['8.15863e+09', '14684', '3940'] | 1 |  |
    | n0_E:14 | [0.630567, 0.91528, 0.808982, 0.001044, 0.799098, 0.991525] | ['8.15863e+09', '14778.4', '3778.07'] | ['8.15863e+09', '14792', '3777'] | 1 |  |
- realized Y (['E1', 'R4', 'N4']):
    - [8.1507e+09, 14808, 3695]
    - [8.14852e+09, 14781, 3754]
    - [8.13631e+09, 14746, 3999]
    - [8.11028e+09, 15121, 4786]
    - [8.13264e+09, 14943, 4088]
    - [8.09451e+09, 15255, 4960]
    - [8.12082e+09, 14956, 4548]
    - [8.16167e+09, 14701, 3523]
    - [8.14414e+09, 14758, 4076]
    - [8.12512e+09, 15004, 4291]
    - [8.14001e+09, 14698, 4004]
    - [8.11183e+09, 15037, 4566]
<!-- END r1 -->

<!-- BEGIN r2 -->
## Round 2 (methods_E_qnehviB_s0_r2)
- proposed_at: "2026-12-01T03:22:22+00:00"
- wave: "methods_E_qnehviB_s0_r2"
- acq: "qnehvi"
- acq_seed: 20261008
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261008, "dtype": "float64", "bound_snaps": {"to_0": 10, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0327, "R4": 1.0063, "N4": 1.0406}
- noise_raw: {"E1": 194882.64926573448, "R4": 61.86730535397462, "N4": 9.112750636722184}
- predictions: "waves/methods_E_qnehviB_s0_r2/predictions.csv"
- reopt_slots: {}
- replicate_slots: []
- n_replicate_slots: 0
- replicate_review: false
- replicate_of: ["", "", "", "", "", "", "", "", "", "", "", ""]
- cross_arm_duplicates: {"total": 0, "by_lane": {}, "note": "72 D7 deferred: both arms run in full; a duplicate is the first multi-site exact-replicate check"}
- hold: {"lane_file": "analysis/methods_E/qnehvi_B/s0/HOLD_FOR_KAY_r2.md", "wave_marker": "waves/methods_E_qnehviB_s0_r2/HOLD_FOR_KAY", "hold_after_round": 1}
- graded_at: "2026-12-16T07:07:28+00:00"
- n_train: 72
- n_hv: 72
- cumulative_hv: 26450993548954.43
- gain: 1370186906264.707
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
- r2_max_mwh: 168.811903
- flags: {"evaluated": 12, "of": 12, "values": {"1": {"R3": 0.0, "N3": 90950.06446600001, "N1": 35658.0, "N4": 4843.0, "N1_off": 30815.0, "dN1_off": 65.0}, "2": {"R3": 0.0, "N3": 90949.662433, "N1": 35350.0, "N4": 4517.0, "N1_off": 30833.0, "dN1_off": 83.0}, "3": {"R3": 0.0, "N3": 90951.380407, "N1": 34793.0, "N4": 3890.0, "N1_off": 30903.0, "dN1_off": 153.0}, "4": {"R3": 0.0, "N3": 90951.78003, "N1": 34568.0, "N4": 3621.0, "N1_off": 30947.0, "dN1_off": 197.0}, "5": {"R3": 0.0, "N3": 90952.506683, "N1": 34913.0, "N4": 3933.0, "N1_off": 30980.0, "dN1_off": 230.0}, "6": {"R3": 0.0, "N3": 90949.497531, "N1": 35747.0, "N4": 4925.0, "N1_off": 30822.0, "dN1_off": 72.0}, "7": {"R3": 0.0, "N3": 90954.51324700001, "N1": 35154.0, "N4": 4382.0, "N1_off": 30772.0, "dN1_off": 22.0}, "8": {"R3": 0.0, "N3": 90951.681743, "N1": 35330.0, "N4": 4591.0, "N1_off": 30739.0, "dN1_off": -11.0}, "9": {"R3": 0.0, "N3": 90954.60071799999, "N1": 35606.0, "N4": 4694.0, "N1_off": 30912.0, "dN1_off": 162.0}, "10": {"R3": 0.0, "N3": 90954.606167, "N1": 35017.0, "N4": 4250.0, "N1_off": 30767.0, "dN1_off": 17.0}, "11": {"R3": 0.0, "N3": 90953.00071000001, "N1": 35532.0, "N4": 4797.0, "N1_off": 30735.0, "dN1_off": -15.0}, "12": {"R3": 0.0, "N3": 90951.559177, "N1": 34862.0, "N4": 3992.0, "N1_off": 30870.0, "dN1_off": 120.0}}, "source": {"1": "pool_objectives.pool_row (slim tables)", "2": "pool_objectives.pool_row (slim tables)", "3": "pool_objectives.pool_row (slim tables)", "4": "pool_objectives.pool_row (slim tables)", "5": "pool_objectives.pool_row (slim tables)", "6": "pool_objectives.pool_row (slim tables)", "7": "pool_objectives.pool_row (slim tables)", "8": "pool_objectives.pool_row (slim tables)", "9": "pool_objectives.pool_row (slim tables)", "10": "pool_objectives.pool_row (slim tables)", "11": "pool_objectives.pool_row (slim tables)", "12": "pool_objectives.pool_row (slim tables)"}, "thresholds": {"R3_mwh": 1.0, "N3_mwh": 90973.7, "N1_off_base": 30750.0, "N1_off_flag_a_line_h": 462.7}, "R3": false, "N3": false, "N1_off": false, "N1_off_b_c": "not evaluated in the machinery (per-line data; analysis-time, design space 8.8)", "max": {"R3": 0.0, "N3": 90954.606167, "dN1_off": 230.0}}
- calibration: {"E1": {"mean_z": -0.36, "rms_z": 0.965, "cov95": 12, "n_abs_z_gt3": 0, "transform": "std", "cov95_new": 12, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}, "R4": {"mean_z": 0.517, "rms_z": 1.009, "cov95": 11, "n_abs_z_gt3": 0, "transform": "std", "cov95_new": 11, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}, "N4": {"mean_z": 1.568, "rms_z": 1.654, "cov95": 9, "n_abs_z_gt3": 0, "transform": "std", "cov95_new": 9, "n_new": 12, "cov95_replicate": 0, "n_replicate": 0, "C2_at": 7, "C3_at": 4, "q": 12}}
- C2_review: false
- C3_review: false
- replicate_c2: false
- halt: null
- decision: "graded (record_only) -> r3"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 3.0260100203349793e-08, "n_within_tol": 16, "n_failed": 0, "map_total": -12.256821078177577, "noise_sd_raw": 194882.64926573448, "noise_over_sigma_c": 0.6237786968820489}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 93.81969105563132, "gap_second_nats": 2.946097410472248e-08, "n_within_tol": 14, "n_failed": 0, "map_total": -0.6540684275426791, "noise_sd_raw": 9.11275063672218, "noise_over_sigma_c": 0.8685706285554933}}
- qnehvi_seconds: 41.7
- reproposal_radius_u: 0.05
- gain_tau_res: 1.4690754438383418
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 0.000, 0.000, 42.741, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 165.534, 746.400]
    - [338.600, 0.000, 45.114, 185.400, 579.000, 746.400]
    - [338.600, 0.000, 166.476, 185.400, 579.000, 746.400]
    - [246.005, 30.763, 163.611, 85.966, 500.398, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [0.000, 0.000, 268.000, 0.000, 579.000, 746.400]
    - [0.000, 0.000, 128.184, 0.000, 579.000, 746.400]
    - [338.600, 0.000, 0.000, 0.000, 156.284, 746.400]
    - [165.739, 0.000, 133.278, 0.000, 579.000, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 0.000, 746.400]
    - [0.000, 250.600, 268.000, 0.000, 579.000, 746.400]
- incumbents (72 D6; non-dominated subset of the pre-round GP posterior MEAN over the evaluated HV-eligible designs; K1 = max chord distance, K2 = closest to utopia (68); n_replicates = evaluated designs equal to 1e-10 in u; n_candidates 60):
    | key | u | posterior mean ['E1', 'R4', 'N4'] | observed | n_replicates | knee |
    |---|---|---|---|---|---|
    | methods_E_qnehviB_s0_r1:6 | [0.0, 0.0, 0.0, 1.0, 0.110484, 1.0] | ['8.09452e+09', '15198.3', '4962.12'] | ['8.09451e+09', '15255', '4960'] | 1 |  |
    | n0_E:5 | [0.275976, 0.070628, 0.579784, 0.718825, 0.831032, 0.008969] | ['8.10765e+09', '15155.3', '4888.24'] | ['8.10763e+09', '15225', '4889'] | 1 |  |
    | n0_E:12 | [0.336956, 0.784783, 0.240973, 0.828505, 0.083478, 0.136005] | ['8.10846e+09', '15014.3', '4934.01'] | ['8.10846e+09', '14997', '4936'] | 1 |  |
    | n0_E:1 | [0.162092, 0.42157, 0.076715, 0.08876, 0.633545, 0.187538] | ['8.10883e+09', '15092.8', '4915.03'] | ['8.10882e+09', '15082', '4917'] | 1 |  |
    | methods_E_qnehviB_s0_r1:4 | [0.0, 0.0, 0.45711, 1.0, 0.172318, 1.0] | ['8.11026e+09', '15060.4', '4777.46'] | ['8.11028e+09', '15121', '4786'] | 1 |  |
    | methods_E_qnehviB_s0_r1:12 | [0.0, 0.0, 0.016878, 1.0, 1.0, 1.0] | ['8.11185e+09', '15018.1', '4562.23'] | ['8.11183e+09', '15037', '4566'] | 1 |  |
    | n0_E:25 | [0.010041, 0.253203, 0.627336, 0.50437, 0.097633, 0.551951] | ['8.11353e+09', '15004.3', '4791.19'] | ['8.11351e+09', '14959', '4790'] | 1 |  |
    | n0_E:19 | [0.66275, 0.328981, 0.214968, 0.69341, 0.361889, 0.122839] | ['8.1187e+09', '15013.4', '4764.93'] | ['8.11868e+09', '14977', '4766'] | 1 |  |
    | methods_E_qnehviB_s0_r1:7 | [0.0, 0.0, 0.676058, 1.0, 0.342429, 1.0] | ['8.12082e+09', '14957.4', '4553.35'] | ['8.12082e+09', '14956', '4548'] | 1 |  |
    | n0_E:3 | [0.693485, 0.190382, 0.401454, 0.423224, 0.05252, 0.864477] | ['8.12385e+09', '14944.8', '4599.84'] | ['8.12384e+09', '14928', '4598'] | 1 |  |
    | methods_E_qnehviB_s0_r1:10 | [1.0, 0.0, 0.0, 0.0, 1.0, 1.0] | ['8.12515e+09', '14920.9', '4292.32'] | ['8.12512e+09', '15004', '4291'] | 1 |  |
    | n0_E:15 | [0.928187, 0.027303, 0.015588, 0.533596, 0.565983, 0.564289] | ['8.12763e+09', '14920.8', '4427.5'] | ['8.12759e+09', '14916', '4429'] | 1 |  |
    | n0_E:17 | [0.192861, 0.060195, 0.259493, 0.794492, 0.952716, 0.94627] | ['8.12943e+09', '14878.1', '4288.34'] | ['8.12945e+09', '14829', '4288'] | 1 |  |
    | n0_E:28 | [0.306206, 0.673393, 0.423797, 0.038144, 0.267761, 0.878617] | ['8.13163e+09', '14875.6', '4503.36'] | ['8.1316e+09', '14872', '4509'] | 1 |  |
    | methods_E_qnehviB_s0_r1:5 | [0.0, 0.0, 1.0, 1.0, 1.0, 1.0] | ['8.13264e+09', '14919.5', '4088.64'] | ['8.13264e+09', '14943', '4088'] | 1 |  |
    | n0_E:33 | [0.147686, 0.214513, 0.514069, 0.912138, 0.562305, 0.892915] | ['8.13483e+09', '14848.3', '4291.27'] | ['8.13487e+09', '14746', '4283'] | 1 |  |
    | methods_E_qnehviB_s0_r1:3 | [1.0, 0.0, 0.0, 1.0, 1.0, 1.0] | ['8.13631e+09', '14825', '3995.02'] | ['8.13631e+09', '14746', '3999'] | 1 |  |
    | methods_E_qnehviB_s0_r1:11 | [1.0, 0.0, 0.476712, 0.0, 1.0, 1.0] | ['8.13997e+09', '14769.6', '3998.57'] | ['8.14001e+09', '14698', '4004'] | 1 |  |
    | methods_E_qnehviB_s0_r1:9 | [0.516963, 0.0, 0.673882, 1.0, 0.668119, 1.0] | ['8.14418e+09', '14748.1', '4068.25'] | ['8.14414e+09', '14758', '4076'] | 1 |  |
    | methods_E_qnehviB_s0_r1:2 | [1.0, 0.0, 1.0, 0.0, 1.0, 1.0] | ['8.14854e+09', '14776', '3755.38'] | ['8.14852e+09', '14781', '3754'] | 1 |  |
    | methods_E_qnehviB_s0_r1:1 | [1.0, 0.0, 0.414459, 1.0, 1.0, 1.0] | ['8.15068e+09', '14746.1', '3706.66'] | ['8.1507e+09', '14808', '3695'] | 1 |  |
    | n0_E:10 | [0.80744, 0.577017, 0.284521, 0.683479, 0.727039, 0.811002] | ['8.15262e+09', '14742.4', '3998.18'] | ['8.1526e+09', '14741', '4002'] | 1 |  |
    | n0_E:7 | [0.868423, 0.286199, 0.879066, 0.761299, 0.484367, 0.933703] | ['8.15861e+09', '14732', '3943.05'] | ['8.15863e+09', '14684', '3940'] | 1 |  |
    | methods_E_qnehviB_s0_r1:8 | [1.0, 0.0, 0.946855, 1.0, 1.0, 1.0] | ['8.16167e+09', '14731.4', '3520.44'] | ['8.16167e+09', '14701', '3523'] | 1 |  |
- realized Y (['E1', 'R4', 'N4']):
    - [8.10412e+09, 15075, 4843]
    - [8.12331e+09, 14939, 4517]
    - [8.14242e+09, 14738, 3890]
    - [8.15551e+09, 14682, 3621]
    - [8.15179e+09, 14845, 3933]
    - [8.09942e+09, 15103, 4925]
    - [8.12267e+09, 15061, 4382]
    - [8.11576e+09, 15041, 4591]
    - [8.11472e+09, 15021, 4694]
    - [8.13253e+09, 14919, 4250]
    - [8.10671e+09, 15097, 4797]
    - [8.14215e+09, 14816, 3992]
<!-- END r2 -->

<!-- BEGIN r3 -->
## Round 3 (methods_E_qnehviB_s0_r3)
- proposed_at: "2026-12-16T07:08:40+00:00"
- wave: "methods_E_qnehviB_s0_r3"
- acq: "qnehvi"
- acq_seed: 20261009
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261009, "dtype": "float64", "bound_snaps": {"to_0": 5, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0611, "R4": 0.9946, "N4": 1.0119}
- noise_raw: {"E1": 258396.89462080816, "R4": 62.066780784350485, "N4": 12.698824365228848}
- predictions: "waves/methods_E_qnehviB_s0_r3/predictions.csv"
- reopt_slots: {}
- replicate_slots: []
- n_replicate_slots: 0
- replicate_review: false
- replicate_of: ["", "", "", "", "", "", "", "", "", "", "", ""]
- cross_arm_duplicates: {"total": 0, "by_lane": {"qnehvi:s0:r3": {"wave": "methods_E_qnehvi_s0_r3", "count": 0, "pairs_this_other": [], "u": []}}, "note": "72 D7 deferred: both arms run in full; a duplicate is the first multi-site exact-replicate check"}
- n_train: 72
- decision: "proposed"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 123.0871722627092, "gap_second_nats": 3.223674838181978e-08, "n_within_tol": 15, "n_failed": 0, "map_total": 0.7296824192389941, "noise_sd_raw": 258396.8946208081, "noise_over_sigma_c": 0.8270745436406376}, "R4": {"fit_definition": "house"}, "N4": {"fit_definition": "v3", "structure": "S2", "converged": true, "mode_gap_nats": 15.599476792734315, "gap_second_nats": 1.0993963250882643e-07, "n_within_tol": 13, "n_failed": 1, "map_total": 15.195558614077427, "noise_sd_raw": 12.698824365228848, "noise_over_sigma_c": 1.2103728391705466, "free_hyperparameters": 11}}
- qnehvi_seconds: 62.1
- reproposal_radius_u: 0.05
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [0.000, 250.600, 233.358, 185.400, 0.000, 746.400]
    - [0.000, 250.600, 0.000, 185.400, 0.000, 746.400]
    - [0.000, 250.600, 268.000, 185.400, 579.000, 746.400]
    - [0.000, 250.600, 185.615, 0.000, 0.000, 746.400]
    - [0.000, 0.000, 0.000, 0.000, 0.000, 0.000]
    - [338.600, 109.073, 0.000, 185.400, 579.000, 746.400]
    - [276.226, 71.245, 142.675, 185.400, 463.485, 715.679]
    - [0.000, 250.600, 5.647, 0.000, 0.000, 746.400]
    - [338.600, 250.600, 33.689, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 63.694, 185.400, 579.000, 746.400]
    - [338.600, 250.600, 0.000, 0.000, 579.000, 746.400]
    - [202.044, 0.000, 0.000, 185.400, 579.000, 746.400]
- incumbents (72 D6; non-dominated subset of the pre-round GP posterior MEAN over the evaluated HV-eligible designs; K1 = max chord distance, K2 = closest to utopia (68); n_replicates = evaluated designs equal to 1e-10 in u; n_candidates 72):
    | key | u | posterior mean ['E1', 'R4', 'N4'] | observed | n_replicates | knee |
    |---|---|---|---|---|---|
    | methods_E_qnehviB_s0_r1:6 | [0.0, 0.0, 0.0, 1.0, 0.110484, 1.0] | ['8.09454e+09', '15192.3', '4966.37'] | ['8.09451e+09', '15255', '4960'] | 1 |  |
    | methods_E_qnehviB_s0_r2:6 | [1.0, 0.0, 0.0, 1.0, 1.0, 0.0] | ['8.09943e+09', '15084', '4921.14'] | ['8.09942e+09', '15103', '4925'] | 1 |  |
    | methods_E_qnehviB_s0_r2:1 | [1.0, 0.0, 0.0, 0.0, 0.073819, 1.0] | ['8.10412e+09', '15069.8', '4844.21'] | ['8.10412e+09', '15075', '4843'] | 1 |  |
    | methods_E_qnehviB_s0_r2:11 | [1.0, 0.0, 0.0, 1.0, 0.0, 1.0] | ['8.10675e+09', '15059.8', '4791.25'] | ['8.10671e+09', '15097', '4797'] | 1 |  |
    | n0_E:12 | [0.336956, 0.784783, 0.240973, 0.828505, 0.083478, 0.136005] | ['8.10846e+09', '15021.2', '4932.56'] | ['8.10846e+09', '14997', '4936'] | 1 |  |
    | methods_E_qnehviB_s0_r1:4 | [0.0, 0.0, 0.45711, 1.0, 0.172318, 1.0] | ['8.11022e+09', '15063.4', '4765.6'] | ['8.11028e+09', '15121', '4786'] | 1 |  |
    | methods_E_qnehviB_s0_r1:12 | [0.0, 0.0, 0.016878, 1.0, 1.0, 1.0] | ['8.11187e+09', '15015', '4554.48'] | ['8.11183e+09', '15037', '4566'] | 1 |  |
    | n0_E:25 | [0.010041, 0.253203, 0.627336, 0.50437, 0.097633, 0.551951] | ['8.11354e+09', '15010.2', '4792.56'] | ['8.11351e+09', '14959', '4790'] | 1 |  |
    | methods_E_qnehviB_s0_r1:7 | [0.0, 0.0, 0.676058, 1.0, 0.342429, 1.0] | ['8.12084e+09', '14970.4', '4560.64'] | ['8.12082e+09', '14956', '4548'] | 1 |  |
    | methods_E_qnehviB_s0_r2:7 | [0.0, 0.0, 1.0, 0.0, 1.0, 1.0] | ['8.12268e+09', '15021.8', '4386.64'] | ['8.12267e+09', '15061', '4382'] | 1 |  |
    | methods_E_qnehviB_s0_r2:2 | [1.0, 0.0, 0.0, 1.0, 0.285896, 1.0] | ['8.12325e+09', '14958', '4519.38'] | ['8.12331e+09', '14939', '4517'] | 1 |  |
    | methods_E_qnehviB_s0_r1:10 | [1.0, 0.0, 0.0, 0.0, 1.0, 1.0] | ['8.12519e+09', '14915.2', '4288.59'] | ['8.12512e+09', '15004', '4291'] | 1 |  |
    | n0_E:17 | [0.192861, 0.060195, 0.259493, 0.794492, 0.952716, 0.94627] | ['8.12942e+09', '14903.3', '4304.5'] | ['8.12945e+09', '14829', '4288'] | 1 |  |
    | n0_E:28 | [0.306206, 0.673393, 0.423797, 0.038144, 0.267761, 0.878617] | ['8.13167e+09', '14875', '4500.99'] | ['8.1316e+09', '14872', '4509'] | 1 |  |
    | methods_E_qnehviB_s0_r2:10 | [0.489483, 0.0, 0.497307, 0.0, 1.0, 1.0] | ['8.13253e+09', '14896.9', '4257.15'] | ['8.13253e+09', '14919', '4250'] | 1 |  |
    | methods_E_qnehviB_s0_r1:5 | [0.0, 0.0, 1.0, 1.0, 1.0, 1.0] | ['8.13263e+09', '14931', '4088.33'] | ['8.13264e+09', '14943', '4088'] | 1 |  |
    | n0_E:33 | [0.147686, 0.214513, 0.514069, 0.912138, 0.562305, 0.892915] | ['8.13478e+09', '14855.1', '4294.72'] | ['8.13487e+09', '14746', '4283'] | 1 |  |
    | methods_E_qnehviB_s0_r1:3 | [1.0, 0.0, 0.0, 1.0, 1.0, 1.0] | ['8.13629e+09', '14807.9', '3999.31'] | ['8.13631e+09', '14746', '3999'] | 1 |  |
    | methods_E_qnehviB_s0_r1:11 | [1.0, 0.0, 0.476712, 0.0, 1.0, 1.0] | ['8.13992e+09', '14806.3', '4006.42'] | ['8.14001e+09', '14698', '4004'] | 1 |  |
    | methods_E_qnehviB_s0_r2:12 | [0.0, 1.0, 1.0, 0.0, 1.0, 1.0] | ['8.14213e+09', '14857', '3990.75'] | ['8.14215e+09', '14816', '3992'] | 1 |  |
    | methods_E_qnehviB_s0_r2:3 | [1.0, 0.0, 0.168337, 1.0, 1.0, 1.0] | ['8.14255e+09', '14770', '3876.03'] | ['8.14242e+09', '14738', '3890'] | 1 |  |
    | methods_E_qnehviB_s0_r1:2 | [1.0, 0.0, 1.0, 0.0, 1.0, 1.0] | ['8.14857e+09', '14797', '3752.49'] | ['8.14852e+09', '14781', '3754'] | 1 |  |
    | methods_E_qnehviB_s0_r1:1 | [1.0, 0.0, 0.414459, 1.0, 1.0, 1.0] | ['8.15042e+09', '14731', '3719.05'] | ['8.1507e+09', '14808', '3695'] | 1 |  |
    | methods_E_qnehviB_s0_r2:4 | [1.0, 0.0, 0.621181, 1.0, 1.0, 1.0] | ['8.15571e+09', '14714', '3617.79'] | ['8.15551e+09', '14682', '3621'] | 1 |  |
    | methods_E_qnehviB_s0_r1:8 | [1.0, 0.0, 0.946855, 1.0, 1.0, 1.0] | ['8.16161e+09', '14721.5', '3519.58'] | ['8.16167e+09', '14701', '3523'] | 1 |  |
<!-- END r3 -->
