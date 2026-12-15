# PART0_77 — field inventory, stream semantics, pool membership (prompt 77 §2)

Extracts root: `/Users/yilu/Documents/GitHub/RTS-GMLC-ercot/trial_0826/ercot/extracts` (read-only). Runs read: 24 (base, 5 location-contrast, 2 BO, 16 seed). The prompt's §2.2 says 26; 1 + 7 + 16 = 24 — no run named in §1.1 is missing.

## 1. Field inventory (guards 1, 2, 3, 4 pass on every run; a failure is an assert)

Guard 1: `COLLECTED` present for every wave except `base_v3` (guard = `overall.csv`); identity v3 (ruc_mipgap 0.001, ruc_time_limit 1200) on every run; every gz md5 equals the manifest; mode `full`. Guard 2: 8,760 distinct (Date, Hour) in every hourly table, Minute ∈ {0}, Date `YYYY-MM-DD`, Hour 0–23, no NaN in used columns (asserted in `build_hourly_77.load_full`). Guard 4: L252 in `line_flows` for 8,760 h; `branch.csv` L252 Cont Rating 700.0, From 87, To 120 (asserted in `ptdf_77.py`).

| key | label | marker | mode | tables | md5 PASS | renewables rows | thermal rows | line_flows rows | bus_lmps rows | CT | COAL | NUC | CC | twins | build s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_v3:1 | base | overall.csv | full | 14/14 | 4/4 | 1,436,640 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | — | 8.8 |
| location_contrast_E:4 | P2_800_b120 | COLLECTED | full | 14/14 | 4/4 | 1,462,920 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 163 270 274 | 8.9 |
| location_contrast_E:5 | P2_800_b275 | COLLECTED | full | 14/14 | 4/4 | 1,462,920 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 | 9.0 |
| location_contrast_E:6 | P2_800_all | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.4 |
| location_contrast_E:7 | P2_500_270 | COLLECTED | full | 14/14 | 4/4 | 1,445,400 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 270 | 9.1 |
| location_contrast_E:8 | P2_500_110_140 | COLLECTED | full | 14/14 | 4/4 | 1,454,160 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 | 9.4 |
| methods_E_qnehvi_s0_r1:3 | BO | COLLECTED | full | 14/14 | 4/4 | 1,480,440 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 140 146 163 270 274 | 9.2 |
| methods_E_qnehviB_s0_r1:2 | BO | COLLECTED | full | 14/14 | 4/4 | 1,471,680 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 146 270 274 | 9.2 |
| noise_seed_E:1 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.0 |
| noise_seed_E:2 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.1 |
| noise_seed_E:3 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.4 |
| noise_seed_E:4 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.1 |
| noise_seed_E:5 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.1 |
| noise_seed_E:6 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.3 |
| noise_seed_E:7 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.2 |
| noise_seed_E:8 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.0 |
| noise_seed_E:9 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.2 |
| noise_seed_E:10 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.1 |
| noise_seed_E:11 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.1 |
| noise_seed_E:12 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.2 |
| noise_seed_E:13 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.2 |
| noise_seed_E:14 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.3 |
| noise_seed_E:15 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.3 |
| noise_seed_E:16 | seed | COLLECTED | full | 14/14 | 4/4 | 1,489,200 | 1,121,280 | 2,233,800 | 1,077,480 | 113 | 13 | 2 | 0 | 110 140 146 163 270 274 | 9.2 |

Columns present in the four gz tables (identical on every run):

- `renewables.csv.gz`: Date, Hour, Minute, Generator, Output, Output DA, Curtailment, Unit Market Revenue, Unit Uplift Payment, unit_type, is_pem
- `thermal.csv.gz`: Date, Hour, Generator, Dispatch, Unit State, Unit Cost, Unit Market Revenue, unit_type
- `line_flows.csv.gz`: Date, Hour, Minute, Line, Flow, Violation
- `bus_lmps.csv.gz`: Date, Hour, Bus, LMP, LMP DA

### Guard 3 maxima (wind conservation per slate site and hour)

| key | max |W − Σ(Output + Curt)| (MW) | max |twin avail − min(mw, W)| (MW) | max (twin Curt − mw) (MW) | stream ≠ 0 at W = 0 (hours) | units OFF at h = 0 |
|---|---|---|---|---|---|
| base_v3:1 | 1.14e-13 | 0.00e+00 | — | 0 | 82 |
| location_contrast_E:4 | 1.00e-06 | 8.93e-07 | 2.57e-07 | 0 | 86 |
| location_contrast_E:5 | 1.00e-06 | 7.18e-07 | 2.82e-07 | 0 | 87 |
| location_contrast_E:6 | 1.00e-06 | 7.88e-07 | 2.12e-07 | 0 | 85 |
| location_contrast_E:7 | 1.14e-13 | 5.68e-14 | 0.00e+00 | 0 | 82 |
| location_contrast_E:8 | 1.00e-06 | 5.60e-07 | 4.40e-07 | 0 | 83 |
| methods_E_qnehvi_s0_r1:3 | 1.00e-06 | 9.43e-07 | 3.53e-07 | 0 | 83 |
| methods_E_qnehviB_s0_r1:2 | 1.00e-06 | 9.43e-07 | 8.09e-07 | 0 | 83 |
| noise_seed_E:1 | 1.00e-06 | 9.40e-07 | 3.80e-07 | 0 | 82 |
| noise_seed_E:2 | 1.00e-06 | 8.43e-07 | 3.80e-07 | 0 | 81 |
| noise_seed_E:3 | 1.00e-06 | 8.43e-07 | 3.80e-07 | 0 | 87 |
| noise_seed_E:4 | 1.00e-06 | 9.40e-07 | 3.80e-07 | 0 | 82 |
| noise_seed_E:5 | 1.00e-06 | 8.82e-07 | 2.75e-07 | 0 | 87 |
| noise_seed_E:6 | 1.00e-06 | 9.69e-07 | 2.75e-07 | 0 | 82 |
| noise_seed_E:7 | 1.00e-06 | 9.69e-07 | 2.75e-07 | 0 | 83 |
| noise_seed_E:8 | 1.00e-06 | 9.69e-07 | 2.75e-07 | 0 | 84 |
| noise_seed_E:9 | 1.00e-06 | 8.35e-07 | -1.65e-07 | 0 | 82 |
| noise_seed_E:10 | 1.00e-06 | 8.35e-07 | -1.65e-07 | 0 | 82 |
| noise_seed_E:11 | 1.00e-06 | 8.35e-07 | -1.65e-07 | 0 | 82 |
| noise_seed_E:12 | 1.00e-06 | 8.35e-07 | -1.65e-07 | 0 | 82 |
| noise_seed_E:13 | 1.00e-06 | 8.79e-07 | 4.07e-07 | 0 | 87 |
| noise_seed_E:14 | 1.00e-06 | 8.79e-07 | 4.07e-07 | 0 | 87 |
| noise_seed_E:15 | 1.00e-06 | 8.79e-07 | 4.07e-07 | 0 | 83 |
| noise_seed_E:16 | 1.00e-06 | 8.79e-07 | 4.07e-07 | 0 | 81 |

Overall maxima: conservation 1.00e-06 MW (limit 1e-3), twin availability 9.69e-07 MW (limit 1e-3), twin curtailment over mw 8.09e-07 MW (limit 1e-6), stream at zero wind 0 hours (limit 0). §0.1 holds on every run.

## 2. Stream semantics (base, P2_800_b120, P2_800_b275; per slate site)

| run | site | bus | mw | W (MWh) | orig Output | orig Curt | pem_grid | pem_stream | stream = min(mw, W) | 0 < stream < min | grid > 0 | of grid > 0: W < mw | of grid > 0: LMP_120 ≥ 40 | grid DA > 0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 110 | 2 | 0.0 | 1,688,778 | 1,537,519 | 151,259 | 0 | 0 | — | — | — | — | — | — |
| base | 140 | 2 | 0.0 | 1,249,875 | 1,129,300 | 120,575 | 0 | 0 | — | — | — | — | — | — |
| base | 146 | 75 | 0.0 | 1,420,937 | 1,358,150 | 62,788 | 0 | 0 | — | — | — | — | — | — |
| base | 163 | 120 | 0.0 | 758,084 | 318,895 | 439,189 | 0 | 0 | — | — | — | — | — | — |
| base | 270 | 120 | 0.0 | 2,375,511 | 1,215,744 | 1,159,767 | 0 | 0 | — | — | — | — | — | — |
| base | 274 | 120 | 0.0 | 3,067,404 | 1,876,251 | 1,191,153 | 0 | 0 | — | — | — | — | — | — |
| P2_800_b120 | 110 | 2 | 0.0 | 1,688,778 | 1,563,144 | 125,634 | 0 | 0 | — | — | — | — | — | — |
| P2_800_b120 | 140 | 2 | 0.0 | 1,249,875 | 1,151,730 | 98,145 | 0 | 0 | — | — | — | — | — | — |
| P2_800_b120 | 146 | 75 | 0.0 | 1,420,937 | 1,331,854 | 89,084 | 0 | 0 | — | — | — | — | — | — |
| P2_800_b120 | 163 | 120 | 98.2 | 758,084 | 35,681 | 155,085 | 17,611 | 549,706 | 93.3 % | 1.5 % | 6.7 % | 95.4 % | 99.5 % | 7.6 % |
| P2_800_b120 | 270 | 120 | 306.6 | 2,375,511 | 184,736 | 417,691 | 73,417 | 1,699,667 | 91.2 % | 2.5 % | 8.8 % | 96.4 % | 100.0 % | 10.8 % |
| P2_800_b120 | 274 | 120 | 395.2 | 3,067,404 | 262,282 | 518,658 | 114,048 | 2,172,416 | 89.6 % | 4.5 % | 10.4 % | 93.6 % | 99.9 % | 11.8 % |
| P2_800_b275 | 110 | 2 | 316.0 | 1,688,778 | 43,249 | 22,740 | 99,831 | 1,522,957 | 89.1 % | 4.4 % | 10.9 % | 81.0 % | 99.9 % | 11.9 % |
| P2_800_b275 | 140 | 2 | 233.9 | 1,249,875 | 31,974 | 16,865 | 62,785 | 1,138,251 | 90.5 % | 3.0 % | 9.5 % | 86.9 % | 99.9 % | 11.3 % |
| P2_800_b275 | 146 | 75 | 250.1 | 1,420,937 | 50,679 | 6,583 | 85,339 | 1,278,336 | 90.9 % | 1.8 % | 9.1 % | 84.1 % | 100.0 % | 10.3 % |
| P2_800_b275 | 163 | 120 | 0.0 | 758,084 | 357,880 | 400,203 | 0 | 0 | — | — | — | — | — | — |
| P2_800_b275 | 270 | 120 | 0.0 | 2,375,511 | 1,602,546 | 772,965 | 0 | 0 | — | — | — | — | — | — |
| P2_800_b275 | 274 | 120 | 0.0 | 3,067,404 | 2,353,683 | 713,721 | 0 | 0 | — | — | — | — | — | — |

**Stream paragraph.** On the five PEM sites of P2_800_b120 and P2_800_b275 the twin takes the full slice: `pem_stream` equals min(mw, W) (tested at the 1e-3 MW storage precision of the table) in 89.1–93.3 % of hours (table above). In the other hours the twin delivers to the grid: `pem_grid > 0` in 6.7–10.9 % of hours, and in 81–96 % of those hours W < mw, i.e. they are low-wind hours in which the slice is the whole site output. In 99–100 % of the grid-delivery hours the Knox City LMP is at or above the 40 $/MWh twin bid, so grid delivery is the price response of a 40 $/MWh bidder, not a fixed load. Partial streams (0 < stream < min) occur in 1.5–4.5 % of hours. The RUC sees the twin: `pem_grid_da > 0` in 7.6–11.9 % of hours. The original unit keeps curtailing inside V1 (orig Curt column). In §5–§6 'absorbed' means the part of the stream that lowered the pool's V1-counted curtailment, and 'displaced' means the part that took wind the base delivered to the grid; both follow from the exact hourly identity of §5.1.

## 3. Pool membership from network data (§2.4; computed before any Δ was read)

DC PTDFs of L252 from `branch.csv` (reactance X; all 255 branches in service; no status column) and `bus.csv` (123 buses); slack bus 1 (pairwise differences are slack-independent). PTDF_L252(bus 120) = -0.3503 (an injection at Knox City reduces the 87 → 120 flow, i.e. raises the export). Pool rule: non-PEM WIND + PV units at buses with |PTDF − PTDF(120)| ≤ 0.05.

| bus | name | PTDF_L252 | PTDF − PTDF(120) | in pool | units | pmax (MW) | slate sites |
|---|---|---|---|---|---|---|---|
| 2 | Wheeler 345 | -0.3503 | 0.0000 | yes | 110 140 | 589.2 | 110 140 |
| 75 | Panhandle 3 345 | -0.3503 | 0.0000 | yes | 146 | 268.0 | 146 |
| 120 | Knox City 345 | -0.3503 | 0.0000 | yes | 116 163 270 273 274 275 | 2,796.8 | 163 270 274 |
| 35 | Rule 2 345 | -0.3112 | 0.0391 | yes | 276 | 10.7 | — |
| 14 | O'Donnell 345 | -0.1752 | 0.1751 | no | 141 142 67 | 1,466.7 | — |
| 16 | Adrian 1 345 | -0.1752 | 0.1751 | no | 157 158 | 786.7 | — |
| 74 | Snyder 2 345 | -0.1181 | 0.2323 | no | 102 103 104 161 68 | 297.5 | — |
| 48 | Roscoe 2 345 | -0.1028 | 0.2475 | no | 131 132 | 247.0 | — |
| 119 | Trent 2 345 | -0.0693 | 0.2810 | no | 77 78 79 80 81 82 83 | 1,186.7 | — |
| 94 | Merkel 2 345 | -0.0693 | 0.2810 | no | 88 89 90 91 92 | 1,622.8 | — |
| 34 | Abilene 5 345 | -0.0646 | 0.2857 | no | 277 278 279 | 916.7 | — |
| 30 | Abilene 2 345 | -0.0615 | 0.2888 | no | 113 115 117 272 | 811.3 | — |
| 22 | Carlsbad 345 | -0.0523 | 0.2980 | no | 206 96 97 | 2,511.9 | — |
| 53 | Monahans 2 345 | -0.0521 | 0.2982 | no | 143 | 238.5 | — |
| 26 | Mccamey 345 | -0.0521 | 0.2982 | no | 101 281 282 30 31 52 53 56 57 58 59 | 3,502.8 | — |
| 3 | Alpine 2 345 | -0.0521 | 0.2982 | no | 164 | 33.3 | — |
| 59 | Odessa 8 345 | -0.0519 | 0.2984 | no | 55 | 623.0 | — |
| 50 | Crane 2 345 | -0.0519 | 0.2984 | no | 106 123 125 126 127 128 21 22 23 24 9 | 2,342.3 | — |

The other 43 WIND / PV buses have |PTDF − PTDF(120)| between 0.304 and 0.493 (full table `ptdf_77.csv`).

**Pool** = 10 units at buses [2, 35, 75, 120], Σ pmax 3,664.7 MW: 110 (338.6), 116 (199.3), 140 (250.6), 146 (268.0), 163 (185.4), 270 (579.0), 273 (47.7), 274 (746.4), 275 (1,039.0), 276 (10.7).

**Pool non-slate** = ['116', '273', '275', '276']. The prompt expected 275, 116, 273; the rule also admits PV 276 (bus 35 Rule 2, 10.7 MW, PTDF difference 0.039 < 0.05). The six slate sites are all inside the tolerance (difference exactly 0.0: buses 2 and 75 connect to the rest of the system only through bus 120, so every injection there reaches L252 through the same path).

**T2 a-priori gate (§5.4 i):** |PTDF(bus 2) − PTDF(120)| = 0.0000, |PTDF(bus 75) − PTDF(120)| = 0.0000; both ≤ 0.05 → **T2 excluded by network data: all slate buses see L252 alike.** §5.4 (ii)–(iii) are reported as description.
