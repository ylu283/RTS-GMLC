# PROGRESS — prompt 77 (ERCOT hourly operating mechanism), executor log

Prompt: `admin/prompt/bogp/77-ercot-hourly-mechanism.md` v1.1. Worktree
`RTS-GMLC-e77`, branch `ercot/77-hourly-mechanism`, base 83726ec.
`E77_EXTRACTS` = main checkout `extracts/` (read-only). Python
`/opt/anaconda3/envs/bogp-botorch/bin/python` (pandas 2.3.3, numpy 2.2.6,
matplotlib 3.10.9, pytest 9.0.3).

## Log (EST, 2026-12-15)

| when | part | note |
|---|---|---|
| 13:08 | start | read the prompt, READ-FIRST files, schemas, one extract dir |
| 13:10 | §2.4 | `ptdf_77.py`: DC PTDF solve OK (slack bus 1). Buses 2 / 75 / 120 share one PTDF on L252 (−0.3503, difference 0.0). Bus 35 (Rule 2, PV 276, 10.7 MW) is 0.039 from bus 120 → inside the 0.05 rule → pool non-slate = {116, 273, 275, 276} (the prompt expected three). T2 a-priori gate closed. |
| 13:11 | §2.2 | builder tested on `location_contrast_E:4` and `base_v3:1`: V1 / D1 / R4 (15,154 + 86) / N4 (4,842) reproduce exactly; 9.0 s per run (review said 2.2 s for the load alone), peak RSS below. |

## Surprises / deviations (with reasons)

- Pool has four non-slate units (276 added by the PTDF rule); the prompt's
  expected list (275, 116, 273) is asserted as a subset. Rule applied as
  written.
- `hourly_summary.csv` stores 5 decimals: max per-hour |Fixed + Variable −
  Total| = 1.0002e-6 (prompt: "to 1e-6"). Reported; the E1 reconstruction
  (annual rel 1e-15) is the §10 criterion and passes.
