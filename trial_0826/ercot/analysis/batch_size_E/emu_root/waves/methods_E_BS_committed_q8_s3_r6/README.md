# methods_E_BS_committed_q8_s3_r6 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 6,
acq qnehvi seed 20261312; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:56:03+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 291.982 | 146.787 | 159.506 | 163.618 | 562.178 | 641.231 | 1965.303 | 0.86232 | 0.58574 | 0.59517 | 0.88252 | 0.97095 | 0.85910 |
| 2 | 136.902 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 901.302 | 0.40432 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 238.139 | 23.331 | 260.064 | 137.781 | 577.778 | 692.574 | 1929.667 | 0.70331 | 0.09310 | 0.97039 | 0.74315 | 0.99789 | 0.92789 |
| 4 | 338.600 | 1.587 | 268.000 | 123.170 | 579.000 | 746.400 | 2056.757 | 1.00000 | 0.00633 | 1.00000 | 0.66435 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 185.400 | 152.216 | 746.400 | 1084.016 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.26289 | 1.00000 |
| 6 | 85.256 | 250.600 | 241.646 | 185.400 | 579.000 | 746.400 | 2088.302 | 0.25179 | 1.00000 | 0.90166 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 138.044 | 185.400 | 579.000 | 746.400 | 1899.444 | 0.00000 | 1.00000 | 0.51509 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 143.356 | 120.298 | 130.397 | 579.000 | 746.400 | 2058.051 | 1.00000 | 0.57205 | 0.44887 | 0.70333 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q8_s3_r6`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
