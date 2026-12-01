# methods_E_qnehvi_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-01T10:01:38+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 96.883 | 0.000 | 185.400 | 579.000 | 746.400 | 1607.683 | 0.00000 | 0.38660 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 109.430 | 89.952 | 139.820 | 579.000 | 746.400 | 2003.201 | 1.00000 | 0.43667 | 0.33564 | 0.75415 | 1.00000 | 1.00000 |
| 3 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 746.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 5 | 338.600 | 5.345 | 92.866 | 185.400 | 579.000 | 746.400 | 1947.611 | 1.00000 | 0.02133 | 0.34651 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 250.600 | 140.746 | 24.865 | 579.000 | 746.400 | 2080.211 | 1.00000 | 1.00000 | 0.52517 | 0.13412 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 0.000 | 185.400 | 41.253 | 746.400 | 973.053 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.07125 | 1.00000 |
| 8 | 338.600 | 250.600 | 0.000 | 70.005 | 579.000 | 746.400 | 1984.605 | 1.00000 | 1.00000 | 0.00000 | 0.37759 | 1.00000 | 1.00000 |
| 9 | 0.000 | 154.708 | 0.000 | 185.400 | 579.000 | 746.400 | 1665.508 | 0.00000 | 0.61735 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 338.600 | 117.066 | 123.642 | 158.011 | 579.000 | 746.400 | 2062.719 | 1.00000 | 0.46714 | 0.46135 | 0.85227 | 1.00000 | 1.00000 |
| 11 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 829.600 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 12 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehvi_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
