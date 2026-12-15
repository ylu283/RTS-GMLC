# methods_E arm `qnehvi_B` — README (prompt 55 v3.1 + 72 v1.1; written at init, regenerated per lane init)

Lanes: seed_ids [0] (1 seed lane x cap 4 x q 12;
plan 8 arithmetic is q = 8). Each lane `s<seed>/` has its own ledger; the start set is
shared (`['n0_E']` nav prefix, n0 = 48 — E-D7 source: committed_configs (real: analysis/rts_rule_E/remodel_75/scratch/V3_r1/committed_configs_trackB.json) E-D7_decided).
The decisions of AMENDMENT 2026-11-30 (E-D7 = 48, one seed lane per arm, q, D4-D11) are
PROVISIONAL (Kay's overnight instruction; the PI ratifies).

## Objectives (M = 3) and their status

- `E1`: PROVISIONAL (prompt 69, RTS criteria)
- `R4`: PROVISIONAL (prompt 69, RTS criteria)
- `N4`: PROVISIONAL (prompt 69, RTS criteria)

Design space `analysis/rts_rule_E/design_space_E_trackB.json`; committed configs `analysis/rts_rule_E/remodel_75/scratch/V3_r1/committed_configs_trackB.json`
(per-arm overrides: {'objectives': 'arms.qnehvi_B', 'committed_configs': 'arms.qnehvi_B', 'design_space': 'arms.qnehvi_B'}). The cost objective is never
switched mid-campaign.

## Sources at this init (Part B)

- loader: **real** · committed configs: **real** · R: waves/n0_E/landing_R.json
- Sigma for tau: analysis/noise_v3/ercot_noise_exact_cov.csv · form: homoscedastic (Sigma_exact for every start)
- bo-gp SHA 60e6328236e745b3d34dc8cd704bb72888ae5d15 (hypervolume_exact, M-general recursive sweep)

## tau rulers (computed ONCE at init from the 48 starts; equality-asserted every round)

| ruler | value | role |
|---|---|---|
| tau_joint | 0 | HEADLINE (plan 6.1/6.2: noise vectors drawn jointly from N(0, Sigma_exact)) |
| tau_marginal | 0 | RECORDED (independent per-objective normals, marginal sds) |
| joint / marginal | None | the plan 6.2 joint-vs-marginal sensitivity row (third ledger column) |
| tau_res | 9.32687e+11 | REPORT-ONLY resolution ruler (72 D8; Sigma_c analysis/noise_v3/ercot_noise_seed_sigma_c.csv); never a stop rule |

**The exact cross-batch replicate covariance is identically zero, so tau_joint = tau_marginal = 0: the stop rule is budget-cap-only and the cap governs (plan 3). This is a finding about a deterministic instrument, not a failure.**

Note on the Sigma convention: plan 6.2 pins Sigma = the covariance of the
replicate DELTAS (A - B). Under independent replicate noise that is 2x the
per-run covariance, so tau is larger by sqrt(2) than a per-run-noise tau. The
plan is immutable; the recipe is used as frozen and this is a disclosure, not
a change.

## The stop rule — E-D5: moot under tau_exact = 0 -> cap-only (AMENDMENT 2026-11-30, PROVISIONAL)

tau_joint = tau_marginal = 0: would_stop never fires, gain / tau is null, and the budget cap is the
stop (plan 3). The two E-D5 readings of a fire do not arise. gain / tau_res is printed beside as a
REPORT-ONLY resolution ratio (prompt 63 A5; never a stop rule).

From prompt 49 v2.1 section 2, verbatim:

**Banned framings (pinned)**: "the rule now works" · "validated live" ·
"rescued/fixed the rule" · "V1 beats / outperforms / confirms P1–N1" ·
any V1-vs-arm HV comparison not expressed as "within/outside the
prompt-35 claim-(ii) dispersion band" · describing a no-stop outcome
as "convergence not reached".

## Calibration gates (plan 6.4; per-objective numbers immutable; thresholds by q = 72 D11)

C1 ingest = fail-stop (FAILED_r<k>.md, nothing proposed). C2 (covered <= 7 of 12
for any objective) and C3 (>= 4 of 12 with |z| > 3 for any objective) = record +
REVIEW flag, never a halt (q = 8 is the plan's 4 of 8 / 3 of 8; other q by the binomial
rule in arms_E.json calibration.*.threshold_by_q). The per-objective false-alarm rates are
the plan's (C2 3.7e-04, C3 1.1e-06); at M = 3 the ANY-objective rates are
C2 1 - (1 - 3.7e-04)^3 = **1.1e-03** and C3 **3.3e-06**. Reading note: with the
noise inferred small, |z| inflates by construction — judge against the
committed-config cov95. D5: C2 on a batch with replicate slots = `replicate_c2`
(REVIEW only; cov95 printed split new / replicate).

## Re-proposal rule (72 D4), incumbents (D6), cross-arm duplicates (D7)

A proposed design within 0.05 (u, Euclidean) of an evaluated design or of
another design of the batch is re-optimized ONCE for that slot (optimize_acqf q = 1,
X_pending = the other designs, seed + 1000 + slot; `reopt_slots`); if still
within the radius it is kept as a replicate (`replicate_slots`; an exact duplicate fills
`replicate_of`); more than q / 2 replicate slots = REVIEW. Never an assert. Incumbents are
reported by the posterior MEAN of the pre-round GP (non-dominated subset + knee K1 / K2 of
prompt 68, with `n_replicates`), never by best observed alone. Cross-arm duplicates are
REPORTED (count, index pairs, u); tonight both arms run in full (shared runs deferred).

## Guardrails and SUSPECT (plan 1.2-1.3; wiring = build requirement)

- R1 shed > 1.0 MWh: the run stays in the ledger as infeasible-for-claims,
  excluded from reported fronts and from HV/gain (kept in GP training); the
  round AFTER the first violation flips `guardrail_mode` monitor -> constrain
  (constrained qNEHVI, shed GP constraint shed <= 1.0 MWh; a constant shed
  column is degenerate -> feasibility = 1, recorded); >= 2 violations in one
  round -> `HALT_FOR_DECISION.md` (Kay decides; rename it to HALT_r<k>_DECIDED.md to resume).
- R2 reserve shortfall > 312.16 MWh (2 x base): round flag, recorded, never halts.
- R3 over-generation > 1 MWh, N3 thermal-limit slack > base + 2 B_N3, N1_off flag (a)
  dN1_off >= 462.7 line-h (72 D9): round flags from the collected pool columns, recorded,
  never halt; N1_off flags (b) / (c) are analysis-time.
- SUSPECT (S1-S3, `meta.suspect`): excluded from HV, gain and (build choice)
  GP training; flagged; >= 2 in one round -> HALT FOR DECISION.

## Hold after round 1 (72 D10)

After grading round 1 the acquisition proposes the next round and writes
`s<seed>/HOLD_FOR_KAY_r<k+1>.md` + `waves/<wave>/HOLD_FOR_KAY`: submit_ready_E.sh submits
nothing for the lane and the array exits 1 until Kay releases (rename + remove).

## Acquisition

botorch `qNoisyExpectedHypervolumeImprovement` (the plan's pinned form; botorch
0.16 advises `qLogNoisyExpectedHypervolumeImprovement` for numerics — NOT
adopted, a one-line config alternative), ref_point = R, alpha 0.0,
prune_baseline, SobolQMCNormalSampler(128, seed s), optimize_acqf over
[0, 1]^6, q = 12, 20 restarts x 512 raw samples, sequential.
Seed s = 20261006 + 100 x seed_id + k, `torch.manual_seed(s)` once per process;
the RTS integers are reused on a different X / Y, which is statistically
harmless (the tau RNG is numpy `default_rng(20261006)`, distinct). Proposals
u -> MW = u x gen_pmax at full precision, no snapping; exact 0 = site absent.
