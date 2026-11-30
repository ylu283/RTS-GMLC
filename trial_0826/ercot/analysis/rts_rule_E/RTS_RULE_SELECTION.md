# RTS_RULE_SELECTION — track B: the ERCOT objective vector by the RTS-GMLC criteria (prompt 69 v1.1)

**STATUS: PROVISIONAL.** Executor recommendation 2026-11-30. The strategy
session's three acceptance reviewers vote on it (§4 protocol); Kay / the
PI ratify. Nothing here enters a plan or a ledger. Zero simulation.
Branch `ercot/69-rts-criteria`, base `ercot/tx123` @ c1b1dd3. Stage 1
(this file §0–§3, §5, §6 + every csv) is committed BEFORE the executor
opens `waves/design_space_E_2026-11-24.json` or any
`POOL_N0E_STANDINGS*.md`; §4 (the track-A comparison) is a second commit.

Every number below is in a csv under `analysis/rts_rule_E/`:
`rts_criteria_E_candidates.csv` (R2, R6, drop-one from the survivor set),
`rts_criteria_E_pairs.csv` (R3, R4), `rts_criteria_E_dropone.csv` (R5),
`rts_criteria_E_vectors.csv` (R8), `rts_criteria_E_matrix_*.csv` (the
full matrices), `rts_criteria_E_decision.json` (vector B).

## 0. Answer (PROVISIONAL; two co-equal readings, one number to adjudicate)

By the RTS-GMLC criteria applied to the 48 n0_E rows the evidence
supports two co-equal readings. The majority vector (two of three
acceptance votes) is **B = (E1, R4, N4), M = 3**, all minimize: system
production cost, thermal on/offs, and L252 pocket flowgate hours. The
co-equal reading is **(V1, E1, R4), M = 3**: true curtailment in the
place of the flowgate hours. R1 is DEAD (0 on 48/48 rows). R2 is
UNREADABLE (LOOCV Q² 0.06). E1 and R4 sit in both vectors. The one
number Kay must adjudicate is the BORDERLINE V1–N4 pair: min(r_P, r_S)
0.957 against the 0.96 bar (Fisher-z 90 % interval [0.931, 0.974]; τ_b
0.858 against 0.86). Read as DISTINCT, the literal drop-one and
location items seat N4 and co-report V1 (V1 flips 0 of 48 points once N4
is present; within the E-D3 slate V1 is small relative to the total-MW
effect, Q²_T 0.991). Read as one cluster, V1 survives by stakeholder
meaning and the vector is (V1, E1, R4). Under RTS's 10-06 judgment
pattern (drop floorless near-copies, keep the stakeholder-clear member)
the vector is (V1, E1, R4). Pareto fractions: B 0.44 (21 of 48), the
co-equal reading 0.33 (16 of 48), track A (V1, E1) 0.19 (9 of 48); front
21 vs 9 is inflation, not quality. The second alternative, (E1, N4),
M = 2, 0.27 (13 of 48), applies if R4's Q² 0.53 is judged too thin to
seat. Prompt 71 consumes `design_space_E_trackB.json` only after
ratification; tonight it runs on the majority vector with the co-equal
alternative as a secondary lane. Label: PROVISIONAL.

## 1. The method, item by item, and what each item gave

| # | RTS item | ERCOT application | Result |
|---|---|---|---|
| R1 | Candidate pool = PI-named outcomes + the 09-19 additions | 7 candidates E1, V1, R1, R2, R4, N1, N4 (all min); D1, X1, the net-cost lens E1 − 40·D1 and N1_off = N1 − N4 are diagnostic columns. N4 == N4_L252 asserted on 48/48 and 18/18 rows (congestion admitted because the ERCOT definition audit is done — a stated deviation from RTS, which kept congestion as a diagnostic). Lens disclosure: the 40·D1 swing is $177.8M against an E1 range of $51.0M, so the lens is ≈ −40·D1 (r_P lens–D1 −0.991) and clusters with V1 (0.996) and N4 (0.978). | 7 graded; 4 diagnostics printed |
| R2 | No measured noise floor → LOOCV RMSE is the working resolution | House Matérn-2.5 ARD GP (`ercot_gp_status.fit` / `loo`, `DEFAULT_ARM` m52+std) on u_1..u_6, standardized y, identity transform, hyperparameters fitted once on all 48, exact LOO. READABLE iff Q² ≥ 0.5; WELL-MODELLED iff Q² ≥ 0.8. The RTS bar Q² ≥ 0.97 came from 2-D 81-point grids and does not transfer to a 6-D Sobol design of 48. Candidates are levels, not Δ vs base: every statistic here is shift-invariant. RTS dropped thermal starts as floorless (its LOOCV RMSE was not clearly below its range); here R4 is seated because the ERCOT bar is the LOOCV Q² and R4 clears it (0.526; range/RMSE 6.7). | R1 DEAD; R2 UNREADABLE (0.064); R4 READABLE (0.526, within one sampling spread ≈ ±0.1 of the bar); E1 0.936, N1 0.909, N4 0.955, V1 0.993 WELL-MODELLED |
| R3 | Correlation clusters at r ≥ 0.96 | Oriented Pearson AND Spearman on n0_E; REDUNDANT iff min(r_P, r_S) ≥ 0.96 AND complete linkage AND sign agrees on the 18 wave-D rows; BORDERLINE iff the Fisher-z 90 % interval of min(r_P, r_S) contains 0.96 (disclosed, not clustered). Middle metric = readable candidate with \|r\| ≥ 0.79 to every other readable one. Wave-D null band at n = 18 is ±0.47. | **No pair reaches 0.96; no cluster.** BORDERLINE: V1–N4 0.957 [0.931, 0.974]; V1–N1 0.949 [0.918, 0.969]; N1–N4 0.950 [0.919, 0.969]. No middle metric. Sanity values reproduced: Spearman V1–N4 0.966, E1–X1 0.982, N1–V1 0.950 |
| R4 | Kendall τ_b ≥ 0.86 supports dropping | τ_b on every pair. Under bivariate normality τ 0.86 ≈ ρ 0.976, slightly stricter than r 0.96; null SE at n = 48 is 0.10. | V1–N4 0.858 (just under); V1–N1 0.817; N1–N4 0.821; E1–N4 −0.770 |
| R5 | Drop-one front sensitivity | Overlap = fraction of 48 points whose non-dominated status is unchanged when a member is dropped; "adds nothing" iff ≤ 1 point flips. Computed from the post-R3 survivor set and every 2–5 member vector. Wave D (18 OAT rows) report-only. | From E1+V1+R4+N1+N4 (front 22): V1 0 flips, N1 1 flip (add nothing); N4 5, R4 6, E1 20. From E1+R4+N4 (front 21): N4 12, R4 8, E1 19 |
| R6 | Location sensitivity earns the seat | Δ_loc = Q²_full − Q²_T (same GP class on T = pem_mw alone). SENSITIVE iff Δ_loc ≥ 0.10 AND wave-D S′ ≥ 0.5 at ≥ 2 of 3 levels; TILT-ONLY iff exactly one; INSENSITIVE otherwise. **Headroom bound (acceptance fix):** Δ_loc ≤ 1 − Q²_T by construction, so V1 (Q²_T 0.991, headroom 0.009) and N4 (0.907, headroom 0.093) cannot reach 0.10. Printed beside the verdict: Δ_loc as a share of the headroom, and the LOO residual after T (range and SD) in B units (rule-v2 B_j and noise_v3 B_pert, disclosed, not used). INSENSITIVE means "small relative to the total-MW effect", never "does not respond to where the PEM sits". **Slate artefact:** all 48 rows have all six sites nonzero (min 0.19–6.69 MW per site) and the six sites are the E-D3 top-6 by relief/MW, so every read here is within-slate; screening_v3 (16 sites) grades V1 the MOST locational id (HL/B −33, Holm p 0.036) and N4 the weakest LOCATIONAL (HL/B −2.7). SCREENING_V3 reads cited, not used. | E1 SENSITIVE (+0.247 = 80 % of headroom 0.311; residual after T range $31.1M = 16.7 B_v2; S′ 0.39/0.97/1.62). V1 INSENSITIVE (+0.002 = 18 % of headroom 0.009; residual after T SD 55,552 MWh = 3.0 B_v2 / 3.4 B_pert, range 210,098 MWh = 11.2 / 13.0 B; 0.06/0.14/0.29). N4 TILT-ONLY (+0.047 = 51 % of headroom 0.093; residual range 314 line-h = 7.0 B_v2 / 8.5 B_pert; 0.40/0.53/1.69; screening_v3 LOCATIONAL). N1 TILT-ONLY (−0.013; residual range 337 = 1.6 / 2.9 B; screening_v3 NOT LOCATIONAL). R4 TILT-ONLY (+0.059 = 11 % of 0.533; residual range 348 = 1.4 / 2.4 B). R2 TILT-ONLY (+0.058) |
| R7 | Stakeholder meaning | One line per candidate (§2). | All six alive candidates name one stakeholder question |
| R8 | M target 3–5, inflation warning | Pareto fraction of the 48 rows under every 2–5 member vector of the five survivors (26 vectors) plus the 2-D cost × each fronts. | M = 3 B: 0.44 (21/48). M = 2 E1+N4: 0.27; E1+V1: 0.19. M = 4 E1+R4+N1+N4: 0.46 (N1 adds 1 flip). M = 5: 0.46 |
| R9 | Judgment, written reasons | §3. PROVISIONAL. | B = (E1, R4, N4) |
| R10 | Everything stays stored | All 7 candidate columns and the diagnostics stay in the n0_E pool tables; re-selection needs no re-run. | yes |

## 2. Evidence table (prompt-22 Step 4 format)

| candidate | stakeholder meaning | direction | readable (Q², RMSE, range/RMSE) | cluster (r_P, r_S, τ vs closest readable) | drop-one overlap (from the 5-survivor set) | location verdict (Δ_loc = share of headroom 1 − Q²_T; residual after T in B_v2 / B_pert units, disclosed not used; S′ L60/L120/L180) | Pareto fraction effect | recommendation |
|---|---|---|---|---|---|---|---|---|
| E1 | system production cost (ERCOT operator / ratepayers; E4 would be the consumer-payment view) | min | WELL-MODELLED (0.936, $3.30M, 15.4) | R4: −0.742, −0.761, τ −0.577 → DISTINCT (strongest trade-off is E1–N4 −0.946; E1–V1 −0.862, E1–N1 −0.843 are trade-offs too) | 0.583 (20 flip; front 22→2) | SENSITIVE (+0.247 = 80 % of headroom 0.311; residual range $31.1M = 16.7 / 13.0 B; 0.39/0.97/1.62) | in B: 0.44; without E1 (R4+N4) 0.04 | SEAT (both readings) |
| V1 | true VRE curtailment (wind owners: PTC revenue) | min | WELL-MODELLED (0.993, 49,843 MWh, 46.8) | N4: 0.957, 0.966, τ 0.858 → BORDERLINE (the number Kay adjudicates) | 1.000 (0 flip; front 22→22) | INSENSITIVE = small relative to the total-MW effect within the E-D3 slate (+0.002 = 18 % of headroom 0.009, which cannot reach 0.10 by construction; residual after T SD 55,552 MWh = 3.0 / 3.4 B, range 210,098 MWh = 11.2 / 13.0 B; 0.06/0.14/0.29; screening_v3 16 sites: the MOST locational id, HL/B −33) | B + V1: 0.44 (0 flip); V1 for N4: 0.33 | CO-REPORT in B; SEAT in the co-equal reading (V1, E1, R4) |
| R1 | firm-load reliability: load shed | min | DEAD (0 on 48/48 rows; no fit) | – | – | DEAD | – | DROP (dead; guardrail stays) |
| R2 | ancillary-service adequacy: RRS/ECRS reserve shortfall | min | UNREADABLE (0.064, 29.3 MWh, 4.3) | E1: 0.038, 0.014, τ 0.018 → n/a (unreadable) | not in survivor set | TILT-ONLY (+0.058 = 6 % of headroom 0.993; residual range 127 MWh = 1.1 / 1.2 B; 3.05/1.66/1.69) | – | DROP (unreadable; guardrail stays) |
| R4 | thermal fleet cycling O&M: `Total on/offs` counts starts AND stops (≈ 2 × RTS g5) | min | READABLE (0.526, 81.1 on/offs, 6.7; 0.526 is within one sampling spread ≈ ±0.1 of the bar; σ̂ 49 / B 147 disclosed, not used) | N4: 0.763, 0.774, τ 0.586 → DISTINCT | 0.875 (6 flip; front 22→16) | TILT-ONLY (+0.059 = 11 % of headroom 0.533; residual range 348 = 1.4 / 2.4 B; 1.74/1.57/3.06) | B without R4 (E1+N4): 0.27 | SEAT (both readings; thin surface; M collapses to 2 if Q² < 0.5 on the next wave) |
| N1 | ERCOT-wide congestion: line-hours ≥ 99 % over all lines | min | WELL-MODELLED (0.909, 88.6 line-h, 14.4) | N4: 0.956, 0.950, τ 0.821 → BORDERLINE | 0.979 (1 flip; front 22→21) | TILT-ONLY (−0.013 = −16 % of headroom 0.079; residual range 337 = 1.6 / 2.9 B; 1.46/2.83/2.67; screening_v3 NOT LOCATIONAL) | B + N1: 0.46 (1 flip) | CO-REPORT (adds ≤ 1 flip) |
| N4 | bus-120 export (L252) relief: pocket flowgate hours (transmission planner) | min | WELL-MODELLED (0.955, 54.5 line-h, 21.3) | V1: 0.957, 0.966, τ 0.858 → BORDERLINE | 0.896 (5 flip; front 22→17; 1 of the 5 resolved above RMSE) | TILT-ONLY (+0.047 = 51 % of headroom 0.093, which cannot reach 0.10 by construction; residual range 314 line-h = 7.0 / 8.5 B; 0.40/0.53/1.69; screening_v3 LOCATIONAL, the weakest of the seven) | B without N4 (E1+R4): 0.19 | SEAT in B; CO-REPORT in the co-equal reading |

Diagnostics (not candidates): D1 Q² 0.979, X1 0.949, LENS 0.988, N1_off
0.388. X1 tracks E1 (r_P 0.989, r_S 0.982) as RTS reported per-site NPV.
Wave-D (18 rows) Pareto fractions are report-only (`rts_criteria_E_vectors.csv`,
column `pareto_fraction_waveD`): OAT singles cannot show trade-offs.

## 3. Recommendation and reasons (PROVISIONAL)

**B = (E1, R4, N4), M = 3, all minimize.** Co-reported: V1, N1.
Guardrails unchanged: R1, R2 (plan §1.3). Diagnostics: D1, X1, lens, N1_off.

Reasons, in the order the method runs:

1. **R2 removes R1 and R2.** R1 is 0 on every row. R2's GP explains 6 % of
   its variance (cov95 45/48 with a band that spans the data): the surface
   has no shape to optimize. Both stay as plan guardrails.
2. **R3 forms no cluster.** The strongest pair, V1–N4, sits at min(r_P,
   r_S) 0.957 against the 0.96 bar, with a Fisher-z 90 % interval
   [0.931, 0.974]: BORDERLINE, disclosed. V1–N1 and N1–N4 are BORDERLINE
   too. Under the letter of R3 all five readable candidates survive. The
   wave-D signs agree on every one of the three pairs (V1–N4 0.77 / 0.65,
   outside the ±0.47 null band; the N1 pairs 0.46–0.53, at the band's
   edge).
3. **R4 agrees with R3.** τ_b V1–N4 is 0.858, just under the 0.86 bar that
   would support dropping one of them.
4. **R5 decides between the near-copies.** From the five-survivor set
   (front 22 of 48), dropping V1 flips 0 points and dropping N1 flips 1:
   both "add nothing" by the ≤ 1-flip rule. Dropping N4 flips 5, R4 6,
   E1 20. Removing V1 and N1 leaves E1+R4+N4, where every member flips
   ≥ 8 points.
5. **R6 leans the same way as R5, within its headroom bound.** V1 is
   small relative to the total-MW effect on the box: T gives Q² 0.991 and
   the six-site GP adds 0.002, which is 18 % of a headroom of 0.009; the
   LOO residual after T still has SD 55,552 MWh (3.0 B_v2 / 3.4 B_pert,
   disclosed, not used) and range 210,098 MWh. INSENSITIVE means "small
   relative to the total-MW effect", never "does not respond to where the
   PEM sits". Wave D agrees (S′ 0.06 / 0.14 / 0.29: size-driven). N4
   keeps a location tilt (Δ_loc 51 % of its headroom 0.093; S′ passes at
   L120 and L180; SCREENING_V3 reads N4 LOCATIONAL and N1 NOT
   LOCATIONAL). LOCATION_CONTRAST_E reads N4 LOCATION EFFECT on 3 of 4
   matched-total pairs AND V1 LOCATION EFFECT on 4 of 4, both under the
   shared wind-profile caveat (all six sites behind one cut, L252). E1
   is the one candidate SENSITIVE on both reads. Slate artefact: all 48
   rows have all six sites nonzero and the six sites are the E-D3 top-6
   by relief/MW, so this read is within-slate; screening_v3 (16 sites)
   grades V1 the MOST locational id (HL/B −33, Holm p 0.036) and N4 the
   weakest LOCATIONAL. RTS seated curtailment because it was
   location-sensitive 15/15 pairs; within the E-D3 slate it is not.
6. **R7 does not override.** V1 is the clearer stakeholder quantity, but
   the survivor rule applies inside a cluster, and no cluster formed. N4
   names one flowgate the planner can act on.
7. **R8: M = 3 at 0.44.** The RTS M = 4 fronts were 15 / 71 / 73 of 81
   cells (0.19 / 0.88 / 0.90). ERCOT's M = 3 vector leaves 21 of 48 rows
   non-dominated. M = 4 adds N1 for one flip (0.46). M = 2 (E1+N4) gives
   0.27 but loses R4's 8 front points.

**R4 is the thin seat.** Q² 0.526 is 0.026 above the bar, and 0.526 is
within one sampling spread (≈ ±0.1 at n = 48) of the 0.5 bar; cov95
44/48; range/RMSE 6.7; the range (541 on/offs) is 3.6 % of the level.
Of the 8 front points R4 adds to E1+N4, 6 are separated from their
dominators by more than R4's LOO RMSE (81 on/offs). Disclosed beside the
seat, not used by this method: noise_v3 σ̂ 49 and B_R4 147 (perturbation
bar; rule-v2 B_j 250). Start-up cost is already inside E1, so the E1–R4
trade-off (r −0.74) is one the cost already prices. Pre-registered: M
collapses to 2, (E1, N4), if R4's LOOCV Q² falls below 0.5 on the next
wave. RTS dropped thermal starts as floorless; here R4 is seated because
the ERCOT bar is the LOOCV Q² and R4 clears it. The seat is real at this
resolution but the surface will be the hardest to drive.

**Resolution caveat on V1 vs N4** (R2's working-resolution idea applied to
R5, not an RTS item). The 5 front points N4 adds to E1+V1+R4 have margins
2–41 line-h; 4 of 5 lie within N4's LOO RMSE (54 line-h). The 7 front
points V1 adds to E1+R4 (without N4) have margins ≥ 125,009 MWh, all above
V1's RMSE (49,843 MWh). At RMSE resolution N4 adds 1 resolved point from
the five-set, i.e. it too would meet the ≤ 1 rule; the N4/V1 choice then
rests on R6 and R7, which point in opposite directions. Front size
therefore does not separate V1 from N4; the majority seat goes to N4 on
R5 (V1 adds 0 flips with N4 present) and R6 (V1 small relative to T
within the slate), and the choice is a judgment Kay should ratify or
reverse. If Kay reads 0.957 / 0.966 / 0.858 as "at the bar", the method
returns track A + R4 = (V1, E1, R4): track B then confirms track A, a
legitimate result.

**Does the vector change if the BORDERLINE pair were clustered?** Yes. If
V1–N4 (and by complete linkage V1–N1, N1–N4, all ≥ 0.949) were one
cluster, V1 survives by stakeholder meaning and the vector becomes
**(V1, E1, R4)**, front 16 of 48 (0.33).

**Two closest alternatives.**

| alternative | M | Pareto fraction | when to prefer it |
|---|---|---|---|
| (V1, E1, R4) — CO-EQUAL reading | 3 | 0.33 (16/48) | the BORDERLINE V1–N4 pair is read as a cluster with V1 as survivor; or the resolution caveat is weighed (N4's extra front points within one LOO RMSE); V1's front points are all 7 resolved above its RMSE, the others a majority (E1 3 of 14 and R4 1 of 7 within RMSE) |
| (E1, N4) | 2 | 0.27 (13/48) | R4 at Q² 0.53 is judged too thin a surface to seat; the E1–N4 trade-off (r −0.946) is the strongest conflict in the pool (E1–V1 −0.862 and E1–N1 −0.843 are trade-offs too) |

**Acceptance votes (three fresh-context reviewers, quoted verbatim;
majority keeps B PROVISIONAL, with (V1, E1, R4) co-equal):**

*statistics* — ACCEPT WITH NOTES — rules applied as written; every
recomputed number reproduces (V1–N4 0.9572/0.9661, Fisher-z [0.9311,
0.9736], τ_b 0.8582; drop-one 20/0/6/1/5; Pareto 9/21/16/13/11/14/22;
Δ_loc V1 +0.0015, N4 +0.047, R4 +0.059); R4 seat defensible but 0.526
crosses the bar inside its own sampling spread; V1 rejection is not an
order artefact but the N4-over-V1 margin is exactly one resolved point;
(V1, E1, R4) is an equally faithful reading.

*power systems* — REJECT B; seat (V1, E1, R4). R6 is bounded by 1 − Q²_T
so V1 and N4 cannot be SENSITIVE by construction; the E-D3 slate (all six
sites nonzero, near-equal relief/MW) hides location while screening_v3
grades V1 the most locational id; V1 (outcome) and N4 (the L252
mechanism) are the same physics on two ledgers and B seats the mechanism
and footnotes the outcome; R4 is thin (range 3.6 % of level, σ̂ 49, B
147, start cost already in E1) but tolerable under RTS R8.

*audience* — ACCEPT WITH NOTES — faithful item by item; the V1→N4 swap is
a hairline judgment (0.957 vs 0.96) the memo itself undercuts (4 of N4's
5 extra front points within its LOO RMSE); present the two vectors as
co-equal and name the number Kay adjudicates; clustermap is the slide
figure.

## 4. Side by side with track A (Stage 2, second commit)

Track A = `waves/design_space_E_2026-11-24.json`: **V1 · E1, M = 2**
(rule v2, AMENDMENT 2026-11-24; N1 and N4 co-reported). Track B = **E1 ·
R4 · N4, M = 3** (PROVISIONAL). The two share E1. Track B drops V1 to
co-reported and seats R4 and N4. `design_space_E_trackB.json` (under
`analysis/rts_rule_E/`, never under `waves/`) is the 11-24 json with
`objectives` and `M` replaced, V1 and N1 in `co_reported`, the same
top-level keys; `ercot_gp_loader.read_design_space` and
`methods_E.common_E.DesignSpace` both load it. Numbers:
`rts_criteria_E_trackAB.csv`.

**Which rule-v2 reasons would the RTS criteria accept or reject** (one
line each; the rule-v2 statements are quoted from POOL_N0E_STANDINGS_v2
§3, §4 and the 11-24 json, and are not re-derived here):

| rule-v2 reason (track A) | RTS criteria read |
|---|---|
| V1 SEATED: role OUTCOME, IDR/B 80.5, floor pass, RESOLVED | ACCEPT "readable" (Q² 0.993); the seat is the adjudicated point: under the majority reading V1 adds 0 flips once N4 is present (R5) and is small relative to T within the slate (R6, Δ_loc +0.002 of a 0.009 headroom; rule v2's own η²_T 0.978 says the same but does not demote for it); under the co-equal reading (V1–N4 as one cluster) V1 keeps the seat |
| E1 SEATED: family E MUST, IDR/B 18.0 | ACCEPT: WELL-MODELLED (0.936), SENSITIVE, the strongest trade-off in the pool (E1–N4 r −0.946; E1–V1 −0.862 and E1–N1 −0.843 are trade-offs too) |
| N4 SUPPRESSED: REDUNDANT given V1 (raw ρ 0.966 ≥ 0.90); no ESCAPE (residual Mantel p 0.025 > 0.01); not a BORDERLINE-PAIR | REJECT: the RTS bar is 0.96 on min(r_P, r_S) = 0.957, so the pair is BORDERLINE, not redundant; RTS has no residual Mantel test and no composition-resolvability gate (§5) |
| N1 role PROXY, REDUNDANT given V1 / E6 / N4, FLAGGED, co-reported | ACCEPT in effect: N1 adds ≤ 1 flip (R5), TILT-ONLY (R6), screening_v3 NOT LOCATIONAL; co-reported in both tracks |
| R4 role PROXY (E2 start-up cost), NOT SEATABLE (IDR/B 1.24 < 3) | REJECT: RTS has no role table and no IDR/B bar; thermal starts is a PI-named outcome, READABLE (Q² 0.526) and carries 8 front points over E1+N4 (6 above its RMSE) |
| X1 SUPPRESSED, REDUNDANT given E1 (0.982) | AGREE: X1 is a diagnostic column by R1 and tracks E1 (0.989 / 0.982) |
| R2 role GUARD, NOT SEATABLE | AGREE by another route: UNREADABLE (Q² 0.064); guardrail stays |
| one seat per family (family cap), global survivor order | NOT an RTS item; B is one seat per family by outcome (E, R, N; V empty) |
| trade-off E1\|V1 residual −0.054 ("size-only") | NO residual test in RTS; the raw E1–V1 −0.862 is read as a trade-off and the 9-point front as real |
| M = 2 as walked | RTS R8 targets 3–5; V1 · E1 leaves 9 of 48 rows non-dominated (0.19) |

**Pareto fraction and hypervolume on the same 48 rows** (reference =
worst observed + 10 % of the observed range per objective; HV also in
the unit box with reference 1.1 per axis; HV is comparable only within
one M):

| vector | M | non-dominated of 48 | Pareto fraction | HV, fraction of the reference box | exact HV time |
|---|---|---|---|---|---|
| track A: E1 + V1 | 2 | 9 | 0.19 | 0.700 | 0.5 ms |
| **track B: E1 + R4 + N4** | 3 | 21 | 0.44 | 0.451 | 4.1 ms |
| alternative 1: E1 + V1 + R4 | 3 | 16 | 0.33 | 0.550 | 3.3 ms |
| alternative 2: E1 + N4 | 2 | 13 | 0.27 | 0.549 | 0.7 ms |
| v1 pre-registered: E1 + V1 + N1 | 3 | 11 | 0.23 | 0.492 | 1.8 ms |
| v2 pre-read prediction: E1 + V1 + N4 | 3 | 14 | 0.29 | 0.444 | 2.4 ms |
| all five survivors | 5 | 22 | 0.46 | 0.297 | 125 ms |

HV tractability: exact HV of every vector up to M = 5 runs in under 0.2 s
on a 22-point front, so the qNEHVI box decomposition is routine at M = 3
(21 points) and still tractable at M = 5. The cost of M = 3 over M = 2 is
the Pareto inflation (0.44 against 0.19), not the hypervolume arithmetic.
Track A's front of 9 is the sharpest; track B's front of 21 is inflated
by R4's thin surface and by N4's points that sit within one LOO RMSE of
their dominators (§3).

## 5. What this method cannot see

The RTS criteria carry no noise ruler and no residual test. "Readable"
here means a GP explains the LOOCV variance above a bar chosen for a 6-D
Sobol design; it does not say whether the unexplained part is PCM chatter
or a real surface the GP misses, and it cannot say whether a front point
separated by less than one LOO RMSE is a trade-off or a repeat of the
same design. The cluster test compares ranks and levels across the 48
rows; it cannot say whether two near-copies would separate after total MW
is removed, and the BORDERLINE band (0.931–0.974 around 0.957) is wide
at n = 48. The drop-one count depends on the 48 rows sampled; a different
Sobol draw would move the small counts (0, 1, 5). The location read on
n0_E is a nested-Q² difference, which is bounded by 1 − Q²_T (a
candidate that total MW already explains to 0.99 has 0.01 of headroom and
can never reach the 0.10 bar), is blind to a location effect that the
ARD GP absorbs into the same lengthscales as total MW, and is a
within-slate read (all six E-D3 sites nonzero on every row); the wave-D
S′ comes from six wind sites at three fixed levels. None of these
items measures replicate noise; prompt 52's σ_c and B_j exist but are not
used here by design (an appendix in `rts_criteria_E_candidates.csv` is
not provided: this method does not quote them).

## 6. Parameters and SHAs

- Base `ercot/tx123` @ c1b1dd3; branch `ercot/69-rts-criteria`; worktree
  `RTS-GMLC-e69`. Stage-1 commit 0bd2a55 (§0–§3, §5, §6, csvs, decision
  json, figures); Stage-2 commit dc5c5b9 (§4, `rts_criteria_E_trackAB.csv`,
  `design_space_E_trackB.json`); third commit = acceptance fixes
  (co-equal readings, R6 headroom, location contrast, stale text; SHA in
  PROGRESS.md / `git log`). HV reference = worst observed + 10 % of the
  observed range per objective (the prompt's "worst + 10 %" read as 10 %
  of range, not 10 % of the level: 10 % of E1's level would be 16 × its
  range).
- Interpreter `/opt/anaconda3/bin/python` 3.13.9; torch 2.10.0; gpytorch
  1.15.1; botorch not installed (not needed); numpy 2.3.5; pandas 2.3.3;
  scipy 1.16.3; matplotlib 3.10.6; seaborn 0.13.2.
- GP: `analysis/ercot_gp/ercot_gp_status.fit(U, y, DEFAULT_ARM)`
  (m52 + std, inferred noise, no prior, `FIT_IMPL is None` asserted);
  `loo(gp, y, DEFAULT_ARM)["metrics"]` (`r2` = Q², `rmse`, `cov95`,
  `rmse_pct_range`); `torch.manual_seed(69)` via `ercot_gp_status.SEED =
  69`. The house default seed 0 gives identical Q² on every candidate
  (`q2_seed0` column): the fit is deterministic.
- Data: `pool_standings.build_wave(wave="n0_E", verbose=False)` (48 rows,
  suspect 0); X from `waves/n0_E/design_matrix.csv` (`u_*`, `mw_*`,
  `pem_mw`); bus-120 share s = (mw_163 + mw_270 + mw_274) / T. Wave D =
  rows 1–18 of `analysis/pool/pool_wavedD_wide.csv`; S′ from
  `analysis/pool/pool_standings.csv` (`S_prime_L60/L120/L180`);
  screening reads from `analysis/pool/screening_v3_locational.csv`.
  E1's twin-offer exclusion: POOL_N0E_v2 §2's assert, cited, not re-run.
- Bars: Q² 0.5 / 0.8; r 0.96 (complete linkage; Fisher-z 90 %); middle
  0.79; τ 0.86; ≤ 1 flip; Δ_loc 0.10; S′ 0.5 at ≥ 2 of 3; M 2–5.
- Never read: `extracts/random_E`, `waves/random_E`;
  `ercot_gp_loader.load` and `land_ercot_n0.load()` not called. `grep -n
  random_E rts_criteria_E.py` returns only the docstring and the grep
  line itself (printed by `--all`).
- Tests: `test_rts_criteria_E.py` 9/9 (cluster rule, survivor, Fisher
  interval, Kendall vs scipy with ties, non-dominated mask and Pareto
  fraction, drop-one overlap and margins, vector key, readable grades,
  exact hypervolume vs closed form in 2-D / 3-D and Monte Carlo in 4-D).
- Figures (`figs/`): `fig_clustermap_n0E.png`, `fig_clustermap_waveD.png`,
  `fig_loocv_parity.png` (Q², RMSE, cov95, range/RMSE per panel),
  `fig_dropone_overlap.png`, `fig_location_panel.png`. Bold labels and
  ticks; assert-before-draw.
