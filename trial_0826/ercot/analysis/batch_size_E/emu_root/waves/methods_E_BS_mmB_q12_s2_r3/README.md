# methods_E_BS_mmB_q12_s2_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 3,
acq qnehvi seed 20261209; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:00:16+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 243.286 | 134.129 | 185.400 | 579.000 | 746.400 | 2226.815 | 1.00000 | 0.97081 | 0.50048 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 38.488 | 250.600 | 234.556 | 185.400 | 579.000 | 746.400 | 2034.444 | 0.11367 | 1.00000 | 0.87521 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 29.108 | 185.400 | 579.000 | 746.400 | 1790.508 | 0.00000 | 1.00000 | 0.10861 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 105.189 | 185.400 | 579.000 | 746.400 | 1866.589 | 0.00000 | 1.00000 | 0.39249 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 6 | 338.600 | 250.600 | 74.778 | 185.400 | 579.000 | 746.400 | 2174.778 | 1.00000 | 1.00000 | 0.27902 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 56.292 | 0.000 | 185.400 | 579.000 | 0.000 | 820.692 | 0.00000 | 0.22463 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 8 | 0.000 | 250.600 | 0.000 | 77.556 | 579.000 | 746.400 | 1653.556 | 0.00000 | 1.00000 | 0.00000 | 0.41832 | 1.00000 | 1.00000 |
| 9 | 184.562 | 250.600 | 217.990 | 185.400 | 579.000 | 746.400 | 2163.952 | 0.54507 | 1.00000 | 0.81339 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 701.800 | 1466.200 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.94025 |
| 11 | 0.000 | 161.805 | 0.000 | 185.400 | 579.000 | 746.400 | 1672.605 | 0.00000 | 0.64567 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 338.600 | 250.600 | 36.587 | 185.400 | 579.000 | 746.400 | 2136.587 | 1.00000 | 1.00000 | 0.13652 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s2_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
