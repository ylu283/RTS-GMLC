# methods_E_BS_committed_q4_s0_r10 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 10,
acq qnehvi seed 20261016; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:15+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 181.071 | 164.523 | 185.400 | 579.000 | 668.870 | 2117.465 | 1.00000 | 0.72255 | 0.61389 | 1.00000 | 1.00000 | 0.89613 |
| 2 | 338.600 | 157.486 | 156.671 | 185.400 | 579.000 | 661.426 | 2078.584 | 1.00000 | 0.62844 | 0.58459 | 1.00000 | 1.00000 | 0.88616 |
| 3 | 338.600 | 250.600 | 157.076 | 185.400 | 579.000 | 641.717 | 2152.393 | 1.00000 | 1.00000 | 0.58610 | 1.00000 | 1.00000 | 0.85975 |
| 4 | 338.600 | 65.548 | 208.915 | 185.400 | 579.000 | 661.906 | 2039.369 | 1.00000 | 0.26156 | 0.77953 | 1.00000 | 1.00000 | 0.88680 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q4_s0_r10`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
