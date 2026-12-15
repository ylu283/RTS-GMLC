# methods_E arm qnehvi_B seed_id 0 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['E1', 'R4', 'N4'])

Ledger: `analysis/rts_rule_E/remodel_75/scratch/V3_r1/lane_s0/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5: moot under tau_exact = 0 -> cap-only (AMENDMENT 2026-11-30, PROVISIONAL); gain / tau_res is report-only.
Halts ONLY per plan 1.2/1.3 (HALT_FOR_DECISION.md); HOLD_FOR_KAY_r<k>.md (72 D10) holds submission only.
Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch analysis/rts_rule_E/remodel_75/scratch/V3_r1/lane_s0/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r1 -->
## Round 1 (methods_E_qnehviB_s0_r1)
- proposed_at: "2026-12-15T07:39:31+00:00"
- wave: "methods_E_qnehviB_s0_r1"
- acq: "qnehvi"
- acq_seed: 20261007
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261007, "dtype": "float64", "bound_snaps": {"to_0": 1, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 0.9161, "R4": 0.9212, "N4": 0.8482}
- noise_raw: {"E1": 190819.602828824, "R4": 65.08686540805812, "N4": 4.958748549813688}
- predictions: "analysis/rts_rule_E/remodel_75/scratch/V3_r1/waves/methods_E_qnehviB_s0_r1/predictions.csv"
- reopt_slots: {}
- replicate_slots: []
- n_replicate_slots: 0
- replicate_review: false
- replicate_of: ["", "", "", "", "", "", "", "", "", "", "", ""]
- cross_arm_duplicates: {"total": 2, "by_lane": {"qnehvi:s0:r1": {"wave": "methods_E_qnehvi_s0_r1", "count": 2, "pairs_this_other": [[7, 10], [11, 8]], "u": [[0.0, 0.0, 0.0, 1.0, 0.0, 1.0], [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]]}}, "note": "72 D7 deferred: both arms run in full; a duplicate is the first multi-site exact-replicate check"}
- n_train: 48
- decision: "proposed"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 52.85438687552646, "gap_second_nats": 9.459363070618565e-09, "n_within_tol": 12, "n_failed": 0, "map_total": -20.024637084618575, "noise_sd_raw": 190819.6028288239, "noise_over_sigma_c": 0.6107737330161715}, "R4": {"fit_definition": "v3", "structure": "S4", "converged": true, "mode_gap_nats": 10.393984202679775, "gap_second_nats": 5.097407864695924e-07, "n_within_tol": 7, "n_failed": 0, "map_total": -69.80221942889614, "noise_sd_raw": 65.08686540805812, "noise_over_sigma_c": 1.000000005741646, "free_hyperparameters": 9}, "N4": {"fit_definition": "v3", "structure": "S2", "converged": true, "mode_gap_nats": 19.80404604210933, "gap_second_nats": 6.347794232475223e-07, "n_within_tol": 13, "n_failed": 0, "map_total": -0.22818061048109706, "noise_sd_raw": 4.958748549813688, "noise_over_sigma_c": 0.47263702436935484, "free_hyperparameters": 11}}
- qnehvi_seconds: 44.7
- reproposal_radius_u: 0.05
- r1_shared_designs_with_seed: {}
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 76.126, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 125.409, 185.400, 23.882, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 579.000, 746.400]
    - [338.600, 0.000, 202.644, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 268.000, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 160.007, 185.400, 159.859, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 0.000, 746.400]
    - [0.000, 250.600, 268.000, 185.400, 579.000, 746.400]
    - [168.487, 0.000, 180.327, 185.400, 360.932, 746.400]
    - [0.000, 0.000, 14.110, 185.400, 579.000, 746.400]
    - [0.000, 250.600, 0.000, 185.400, 0.000, 746.400]
    - [338.600, 0.000, 0.000, 0.000, 579.000, 746.400]
- incumbents (72 D6; non-dominated subset of the pre-round GP posterior MEAN over the evaluated HV-eligible designs; K1 = max chord distance, K2 = closest to utopia (68); n_replicates = evaluated designs equal to 1e-10 in u; n_candidates 48):
    | key | u | posterior mean ['E1', 'R4', 'N4'] | observed | n_replicates | knee |
    |---|---|---|---|---|---|
    | n0_E:5 | [0.275976, 0.070628, 0.579784, 0.718825, 0.831032, 0.008969] | ['8.10764e+09', '15142', '4887.85'] | ['8.10763e+09', '15225', '4889'] | 1 |  |
    | n0_E:12 | [0.336956, 0.784783, 0.240973, 0.828505, 0.083478, 0.136005] | ['8.10847e+09', '15007.1', '4935.16'] | ['8.10846e+09', '14997', '4936'] | 1 |  |
    | n0_E:1 | [0.162092, 0.42157, 0.076715, 0.08876, 0.633545, 0.187538] | ['8.10883e+09', '15091.5', '4916.57'] | ['8.10882e+09', '15082', '4917'] | 1 |  |
    | n0_E:25 | [0.010041, 0.253203, 0.627336, 0.50437, 0.097633, 0.551951] | ['8.11352e+09', '14982.2', '4790.67'] | ['8.11351e+09', '14959', '4790'] | 1 |  |
    | n0_E:45 | [0.476003, 0.002623, 0.900912, 0.051765, 0.071883, 0.6628] | ['8.11776e+09', '15042.5', '4744.76'] | ['8.11774e+09', '15141', '4746'] | 1 |  |
    | n0_E:19 | [0.66275, 0.328981, 0.214968, 0.69341, 0.361889, 0.122839] | ['8.11869e+09', '15014.1', '4766.33'] | ['8.11868e+09', '14977', '4766'] | 1 |  |
    | n0_E:16 | [0.225013, 0.691882, 0.728505, 0.479079, 0.389897, 0.064826] | ['8.11964e+09', '15070.8', '4742.34'] | ['8.11965e+09', '15117', '4741'] | 1 |  |
    | n0_E:26 | [0.838224, 0.965631, 0.098081, 0.449758, 0.921052, 0.053252] | ['8.12125e+09', '14994.9', '4588.75'] | ['8.12124e+09', '15043', '4589'] | 1 |  |
    | n0_E:3 | [0.693485, 0.190382, 0.401454, 0.423224, 0.05252, 0.864477] | ['8.12385e+09', '14928.5', '4597.57'] | ['8.12384e+09', '14928', '4598'] | 1 |  |
    | n0_E:24 | [0.072122, 0.602094, 0.036221, 0.925818, 0.848117, 0.679052] | ['8.12673e+09', '15010.7', '4401.66'] | ['8.12673e+09', '15091', '4402'] | 1 |  |
    | n0_E:15 | [0.928187, 0.027303, 0.015588, 0.533596, 0.565983, 0.564289] | ['8.12762e+09', '14902.1', '4428.5'] | ['8.12759e+09', '14916', '4429'] | 1 |  |
    | n0_E:37 | [0.289399, 0.308884, 0.016924, 0.278287, 0.974574, 0.839345] | ['8.12809e+09', '14916.4', '4404.07'] | ['8.1281e+09', '14926', '4405'] | 1 |  |
    | n0_E:17 | [0.192861, 0.060195, 0.259493, 0.794492, 0.952716, 0.94627] | ['8.12945e+09', '14861.3', '4287.51'] | ['8.12945e+09', '14829', '4288'] | 1 |  |
    | n0_E:33 | [0.147686, 0.214513, 0.514069, 0.912138, 0.562305, 0.892915] | ['8.13487e+09', '14807.1', '4283.59'] | ['8.13487e+09', '14746', '4283'] | 1 |  |
    | n0_E:40 | [0.02697, 0.639166, 0.783964, 0.812018, 0.644657, 0.732406] | ['8.14143e+09', '14860.4', '4204.25'] | ['8.1414e+09', '14883', '4205'] | 1 |  |
    | n0_E:11 | [0.508866, 0.496185, 0.516398, 0.149015, 0.900066, 0.633735] | ['8.146e+09', '14815', '4159.67'] | ['8.14596e+09', '14774', '4158'] | 1 |  |
    | n0_E:21 | [0.369261, 0.46314, 0.771991, 0.397946, 0.521175, 0.751831] | ['8.14957e+09', '14802.2', '4196.89'] | ['8.1496e+09', '14799', '4196'] | 1 |  |
    | n0_E:10 | [0.80744, 0.577017, 0.284521, 0.683479, 0.727039, 0.811002] | ['8.1526e+09', '14758.8', '4002.26'] | ['8.1526e+09', '14741', '4002'] | 1 |  |
    | n0_E:7 | [0.868423, 0.286199, 0.879066, 0.761299, 0.484367, 0.933703] | ['8.15862e+09', '14742.6', '3939.83'] | ['8.15863e+09', '14684', '3940'] | 1 |  |
    | n0_E:14 | [0.630567, 0.91528, 0.808982, 0.001044, 0.799098, 0.991525] | ['8.15863e+09', '14769', '3777.51'] | ['8.15863e+09', '14792', '3777'] | 1 |  |
<!-- END r1 -->
