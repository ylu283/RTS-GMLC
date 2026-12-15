# methods_E arm qnehvi_B seed_id 0 — ROUND_LOG (prompt 55; acq = qnehvi, base = ['n0_E'] nav prefix n0 = 48, objectives = ['E1', 'N4'])

Ledger: `analysis/rts_rule_E/remodel_75/scratch/V5/lane_s0/ledger.json`. stop_rule = record_only: gain_k and
would_stop_k = (gain_k < tau) AND (gain_{k-1} < tau) are graded and logged under tau_joint
(headline) and tau_marginal (recorded) with the joint-vs-marginal sensitivity column; the
rule never halts; every lane runs to hard_cap = 4. tau_joint = 0, tau_marginal = 0 — ZERO: the stop rule is budget-cap-only and the cap governs (plan 3).
E-D5: moot under tau_exact = 0 -> cap-only (AMENDMENT 2026-11-30, PROVISIONAL); gain / tau_res is report-only.
Halts ONLY per plan 1.2/1.3 (HALT_FOR_DECISION.md); HOLD_FOR_KAY_r<k>.md (72 D10) holds submission only.
Acquisition jobs never submit; Kay submits via submit_ready_E.sh.
Stop NOW: `touch analysis/rts_rule_E/remodel_75/scratch/V5/lane_s0/STOP` on the CRC clone, then qdel the lane's JIDs.

<!-- BEGIN r2 -->
## Round 2 (methods_E_qnehviB_s0_r2)
- proposed_at: "2026-12-15T07:37:18+00:00"
- wave: "methods_E_qnehviB_s0_r2"
- acq: "qnehvi"
- acq_seed: 20261008
- guardrail_mode: "monitor"
- settings: {"mc_samples": 128, "num_restarts": 20, "raw_samples": 512, "alpha": 0.0, "prune_baseline": true, "sequential": true, "fast_mode": false, "constraint": "none", "guardrail_mode": "monitor", "seed": 20261008, "dtype": "float64", "bound_snaps": {"to_0": 8, "to_1": 0, "tol": 1e-12, "note": "bound cleanup after x * sx + mx; not lattice snapping"}}
- botorch: "0.16.1"
- bo_gp_sha: "60e6328236e745b3d34dc8cd704bb72888ae5d15"
- loo_rms_z: {"E1": 1.0327, "N4": 1.0406}
- noise_raw: {"E1": 194882.64926573448, "N4": 9.112750636722184}
- predictions: "analysis/rts_rule_E/remodel_75/scratch/V5/waves/methods_E_qnehviB_s0_r2/predictions.csv"
- reopt_slots: {}
- replicate_slots: []
- n_replicate_slots: 0
- replicate_review: false
- replicate_of: ["", "", "", "", "", "", "", "", "", "", "", ""]
- cross_arm_duplicates: {"total": 0, "by_lane": {"qnehvi:s0:r2": {"wave": "methods_E_qnehvi_s0_r2", "count": 0, "pairs_this_other": [], "u": []}}, "note": "72 D7 deferred: both arms run in full; a duplicate is the first multi-site exact-replicate check"}
- hold: {"lane_file": "analysis/rts_rule_E/remodel_75/scratch/V5/lane_s0/HOLD_FOR_KAY_r2.md", "wave_marker": "analysis/rts_rule_E/remodel_75/scratch/V5/waves/methods_E_qnehviB_s0_r2/HOLD_FOR_KAY", "hold_after_round": 1}
- n_train: 60
- decision: "proposed (HOLD_FOR_KAY)"
- fit_info: {"E1": {"fit_definition": "v2", "converged": true, "mode_gap_nats": NaN, "gap_second_nats": 3.0260100203349793e-08, "n_within_tol": 16, "n_failed": 0, "map_total": -12.256821078177577, "noise_sd_raw": 194882.64926573448, "noise_over_sigma_c": 0.6237786968820489}, "N4": {"fit_definition": "v2", "converged": true, "mode_gap_nats": 93.81969105563132, "gap_second_nats": 2.946097410472248e-08, "n_within_tol": 14, "n_failed": 0, "map_total": -0.6540684275426791, "noise_sd_raw": 9.11275063672218, "noise_over_sigma_c": 0.8685706285554933}}
- qnehvi_seconds: 11.4
- reproposal_radius_u: 0.05
- designs (MW per site ['110', '140', '146', '163', '270', '274']):
    - [338.600, 0.000, 0.000, 185.400, 579.000, 0.000]
    - [0.000, 0.000, 65.195, 185.400, 579.000, 746.400]
    - [338.600, 0.000, 0.000, 0.000, 7.371, 746.400]
    - [0.000, 250.600, 268.000, 185.400, 579.000, 746.400]
    - [0.000, 250.600, 0.000, 185.400, 579.000, 0.000]
    - [0.000, 250.600, 268.000, 0.000, 579.000, 746.400]
    - [338.600, 0.000, 167.323, 185.400, 579.000, 746.400]
    - [0.000, 250.600, 33.651, 185.400, 579.000, 746.400]
    - [0.000, 0.000, 0.000, 185.400, 285.743, 746.400]
    - [0.000, 0.000, 268.000, 0.000, 579.000, 746.400]
    - [0.000, 0.000, 33.842, 185.400, 579.000, 746.400]
    - [338.600, 0.000, 0.000, 185.400, 0.000, 746.400]
- incumbents (72 D6; non-dominated subset of the pre-round GP posterior MEAN over the evaluated HV-eligible designs; K1 = max chord distance, K2 = closest to utopia (68); n_replicates = evaluated designs equal to 1e-10 in u; n_candidates 60):
    | key | u | posterior mean ['E1', 'N4'] | observed | n_replicates | knee |
    |---|---|---|---|---|---|
    | methods_E_qnehviB_s0_r1:6 | [0.0, 0.0, 0.0, 1.0, 0.110484, 1.0] | ['8.09452e+09', '4962.12'] | ['8.09451e+09', '4960'] | 1 |  |
    | n0_E:5 | [0.275976, 0.070628, 0.579784, 0.718825, 0.831032, 0.008969] | ['8.10765e+09', '4888.24'] | ['8.10763e+09', '4889'] | 1 |  |
    | methods_E_qnehviB_s0_r1:4 | [0.0, 0.0, 0.45711, 1.0, 0.172318, 1.0] | ['8.11026e+09', '4777.46'] | ['8.11028e+09', '4786'] | 1 |  |
    | methods_E_qnehviB_s0_r1:12 | [0.0, 0.0, 0.016878, 1.0, 1.0, 1.0] | ['8.11185e+09', '4562.23'] | ['8.11183e+09', '4566'] | 1 |  |
    | methods_E_qnehviB_s0_r1:7 | [0.0, 0.0, 0.676058, 1.0, 0.342429, 1.0] | ['8.12082e+09', '4553.35'] | ['8.12082e+09', '4548'] | 1 |  |
    | methods_E_qnehviB_s0_r1:10 | [1.0, 0.0, 0.0, 0.0, 1.0, 1.0] | ['8.12515e+09', '4292.32'] | ['8.12512e+09', '4291'] | 1 |  |
    | n0_E:17 | [0.192861, 0.060195, 0.259493, 0.794492, 0.952716, 0.94627] | ['8.12943e+09', '4288.34'] | ['8.12945e+09', '4288'] | 1 |  |
    | methods_E_qnehviB_s0_r1:5 | [0.0, 0.0, 1.0, 1.0, 1.0, 1.0] | ['8.13264e+09', '4088.64'] | ['8.13264e+09', '4088'] | 1 | K2 |
    | methods_E_qnehviB_s0_r1:3 | [1.0, 0.0, 0.0, 1.0, 1.0, 1.0] | ['8.13631e+09', '3995.02'] | ['8.13631e+09', '3999'] | 1 | K1 |
    | methods_E_qnehviB_s0_r1:2 | [1.0, 0.0, 1.0, 0.0, 1.0, 1.0] | ['8.14854e+09', '3755.38'] | ['8.14852e+09', '3754'] | 1 |  |
    | methods_E_qnehviB_s0_r1:1 | [1.0, 0.0, 0.414459, 1.0, 1.0, 1.0] | ['8.15068e+09', '3706.66'] | ['8.1507e+09', '3695'] | 1 |  |
    | methods_E_qnehviB_s0_r1:8 | [1.0, 0.0, 0.946855, 1.0, 1.0, 1.0] | ['8.16167e+09', '3520.44'] | ['8.16167e+09', '3523'] | 1 |  |
<!-- END r2 -->
