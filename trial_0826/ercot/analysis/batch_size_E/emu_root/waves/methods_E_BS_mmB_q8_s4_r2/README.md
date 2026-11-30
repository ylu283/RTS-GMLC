# methods_E_BS_mmB_q8_s4_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 2,
acq qnehvi seed 20261408; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:03:58+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 31.081 | 0.000 | 185.400 | 579.000 | 746.400 | 1541.881 | 0.00000 | 0.12403 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 84.713 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 849.113 | 0.25019 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 73.674 | 185.400 | 579.000 | 746.400 | 1835.074 | 0.00000 | 1.00000 | 0.27490 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 26.817 | 250.600 | 206.950 | 185.400 | 579.000 | 746.400 | 1995.167 | 0.07920 | 1.00000 | 0.77220 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 143.460 | 250.600 | 212.904 | 185.400 | 579.000 | 746.400 | 2117.764 | 0.42369 | 1.00000 | 0.79442 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 723.050 | 1487.450 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.96872 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 473.559 | 1237.959 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.63446 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s4_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
