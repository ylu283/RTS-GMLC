# HOURLY_MECH_77 — the hourly operating mechanism behind V1 / E1 / R4 / N4 (prompt 77 v1.1)

Zero PCM. Every number below is a cell of a csv / json in this directory, computed from the hourly tables the runs already wrote (`PART0_77.md`, `REPRO_77.md`, `NULL_77.md`, `PAIRS_77.md`, `FIGURES_77.md`). Rule of §8: a mechanism sentence carries a pointer to a figure (F<k>) or a table (table §x); nothing in §1 or §5 is read from annual values alone. 'displaced > 0' means displaced > 1e-6 MWh on the stored 4-decimal tables.

## 0. Inputs and guards

- Extracts root `/Users/yilu/Documents/GitHub/RTS-GMLC-ercot/trial_0826/ercot/extracts` (main checkout, read-only). 24 runs read: base_v3:1; location_contrast_E:4, 5, 6, 7, 8; the BO pair methods_E_qnehvi_s0_r1:3 / methods_E_qnehviB_s0_r1:2 (chosen from X only in `PAIRS_77.md` before any BO hourly read); noise_seed_E:1–16. Nothing under `extracts/random_E`, `waves/random_E` or `extracts/n0_E` was opened (the loader refuses such paths; test 7).
- Guards 1–4 pass on every run (PART0 §1): COLLECTED markers (base_v3: `overall.csv`), identity v3, every gz md5 equals its manifest, mode full, 8,760 distinct (Date, Hour), Minute ∈ {0}, no NaN; wind conservation max 1.0e-06 MW, twin availability = min(mw, W) to 9.7e-07 MW, stream at zero wind 0 h; L252 rating 700, 87 → 120.
- Reconstruction (REPRO_77): V1 rel ≤ 2.7e-09, E1 rel ≤ 8.8e-13, R4 and N4 exact, D1 to 1.9e-09 MWh at full precision on all 24 runs; SUSPECT 0 of 24.
- Bars: B_j^seed re-read from `analysis/noise_v3/ercot_noise_seed.json`: V1 18,567 MWh, E1 $1,325,497, R4 276, N4 44.5.
- Storage precision: the compact tables are written with `%.4f` (prompt §2.2). The §5.1 identity and the displaced-conservation check are exact algebraically; on the stored tables their residuals are 2.0e-04 and 2.0e-04 MWh (bounds 3e-4 / 1.2e-3 from six / 23 rounded terms); the tolerances used are those bounds (deviation, `PROGRESS.md`).

## 1. The five answers

### Q1 — stream split: mostly absorbed; `outside` INSIDE SEED NOISE on every design (table §5.1, F2)

- **P2_800_b120** (800 MW): D1 4.422 TWh; absorbed share 0.573, displaced share 0.427 → **MOSTLY ABSORBED**; Σ outside -3,157 MWh = 0.17 B_V1^seed → **INSIDE SEED NOISE**; hours with displaced > 1e-6: 6,651 (table §5.1, F2).
- **P2_800_b275** (800 MW): D1 3.940 TWh; absorbed share 0.550, displaced share 0.450 → **MOSTLY ABSORBED**; Σ outside +1,831 MWh = 0.10 B_V1^seed → **INSIDE SEED NOISE**; hours with displaced > 1e-6: 6,724 (table §5.1, F2).
- **P2_800_all** (800 MW): D1 5.146 TWh; absorbed share 0.491, displaced share 0.509 → **MOSTLY DISPLACED**; Σ outside +2,234 MWh = 0.12 B_V1^seed → **INSIDE SEED NOISE**; hours with displaced > 1e-6: 6,984 (table §5.1, F2).
- **P2_500_270** (500 MW): D1 2.188 TWh; absorbed share 0.686, displaced share 0.314 → **MOSTLY ABSORBED**; Σ outside +2,827 MWh = 0.15 B_V1^seed → **INSIDE SEED NOISE**; hours with displaced > 1e-6: 5,992 (table §5.1, F2).
- **P2_500_110_140** (500 MW): D1 2.531 TWh; absorbed share 0.573, displaced share 0.427 → **MOSTLY ABSORBED**; Σ outside -2,868 MWh = 0.15 B_V1^seed → **INSIDE SEED NOISE**; hours with displaced > 1e-6: 6,264 (table §5.1, F2).
- **qnehvi r1:3** (1,905 MW): D1 7.992 TWh; absorbed share 0.550, displaced share 0.450 → **MOSTLY ABSORBED**; Σ outside +3,843 MWh = 0.21 B_V1^seed → **INSIDE SEED NOISE**; hours with displaced > 1e-6: 7,996 (table §5.1, F2).
- **qnehviB r1:2** (1,932 MW): D1 8.125 TWh; absorbed share 0.544, displaced share 0.456 → **MOSTLY ABSORBED**; Σ outside +916 MWh = 0.05 B_V1^seed → **INSIDE SEED NOISE**; hours with displaced > 1e-6: 8,042 (table §5.1, F2).

6 of 7 designs are mostly absorbed (absorbed share 0.544–0.686); P2_800_all is the one case below one half (absorbed 0.491). The design that absorbs most is P2_500_270 (0.686). Every |Σ outside| is at most 0.21 B_V1^seed: the PEM changes nothing readable outside the pool (F2, red bars).

### Q2 — location: the extra relief of the bus-120 placement sits in the base's deep-curtailment, at-limit hours; T1 SUPPORTED on P, U and B; T2 excluded by network data (F3, F4, F6, `t1_t2_77.csv`)

- **P** (P2_800_b120 − P2_800_b275): ΔV1(a − b) = -372,107 MWh = -20.04 B_V1^seed. Which hours: the base `l252_bin ≥ 0.99` bin carries 100.0 % / 100.0 % of each design's ΔV1 and the base `curt_bin (500, 2000]` bin 79.7 % / 78.1 % (F4, table §5.2); the a − b difference in that bin is -332,177 MWh of the -372,107 total. Share of Σ relief_pool in base at-limit hours: 100.0 % (a) / 100.0 % (b). **T1 SUPPORTED**: ΔP = +381,871 MWh from inputs and the base alone vs ΔV1(a − b) = -372,107; residual ΔV1 + ΔP = +9,764 MWh = +0.53 B_V1^seed (|·| ≤ 1); ΔP / |ΔV1| = 1.03. Absorbed shares a / b: 0.573 / 0.550. **T2 NOT SUPPORTED — excluded by network data**: |PTDF_L252(bus 2) − PTDF(120)| = 0.0000, bus 75 0.0000 (PART0 §3); description: unpinned base at-limit hours 780 (a) vs 688 (b), null max 180 (F6).
- **U** (P2_500_270 − P2_500_110_140): ΔV1(a − b) = -45,716 MWh = -2.46 B_V1^seed. Which hours: the base `l252_bin ≥ 0.99` bin carries 100.1 % / 100.2 % of each design's ΔV1 and the base `curt_bin (500, 2000]` bin 77.8 % / 76.2 % (F4, table §5.2); the a − b difference in that bin is -59,007 MWh of the -45,716 total. Share of Σ relief_pool in base at-limit hours: 100.0 % (a) / 100.0 % (b). **T1 SUPPORTED**: ΔP = +28,711 MWh from inputs and the base alone vs ΔV1(a − b) = -45,716; residual ΔV1 + ΔP = -17,005 MWh = -0.92 B_V1^seed (|·| ≤ 1); ΔP / |ΔV1| = 0.63. Absorbed shares a / b: 0.686 / 0.573. **T2 NOT SUPPORTED — excluded by network data**: |PTDF_L252(bus 2) − PTDF(120)| = 0.0000, bus 75 0.0000 (PART0 §3); description: unpinned base at-limit hours 392 (a) vs 501 (b), null max 180 (F6).
- **B** (qnehvi r1:3 − qnehviB r1:2): ΔV1(a − b) = +26,826 MWh = +1.44 B_V1^seed. Which hours: the base `l252_bin ≥ 0.99` bin carries 100.0 % / 100.0 % of each design's ΔV1 and the base `curt_bin (500, 2000]` bin 78.8 % / 78.8 % (F4, table §5.2); the a − b difference in that bin is +20,459 MWh of the +26,826 total. Share of Σ relief_pool in base at-limit hours: 100.0 % (a) / 100.0 % (b). **T1 SUPPORTED**: ΔP = -31,657 MWh from inputs and the base alone vs ΔV1(a − b) = +26,826; residual ΔV1 + ΔP = -4,831 MWh = -0.26 B_V1^seed (|·| ≤ 1); ΔP / |ΔV1| = -1.18. Absorbed shares a / b: 0.550 / 0.544. **T2 NOT SUPPORTED — excluded by network data**: |PTDF_L252(bus 2) − PTDF(120)| = 0.0000, bus 75 0.0000 (PART0 §3); description: unpinned base at-limit hours 1,759 (a) vs 1,816 (b), null max 180 (F6).

Reading: the location effect of prompt 61 is a **wind-profile + host-capacity (u) effect that P_x does not separate**. The statistic P_x = Σ_h min(S_x(h), curt_pool^base(h)) uses only the design, the wind file and the base's hourly pool curtailment; it predicts the observed a − b difference within one seed bar on all three contrasts (`t1_t2_77.csv`). The bus-120 slices coincide, hour by hour, with the base's curtailed energy more often than the bus-2/75 slices do (F5, rows 1–3; table §5.4 week statistics). No network term is needed, and none is possible: the three slate buses have one PTDF on L252 (PART0 §3).

Qualification: P_x conflates wind *timing* with *host-capacity saturation*. At 800 MW the bus-2/75 design runs at u = 0.93 on a 857-MW fleet, so its slice S_x(h) = Σ_s min(mw_s, W_s,h) is capped by W in many windy hours, while the bus-120 design (1,511 MW, u = 0.53) fills its 800 MW whenever the bus-120 capacity factor is at least 0.53; D1 itself differs by 482 GWh (4.42 vs 3.94 TWh, table §5.1). The matched-u contrast U is the cleaner test of timing alone, and there ΔP explains 63 % of ΔV1(a − b) (28,711 of 45,716 MWh; residual -0.92 B, just inside the bar), against 103 % on P. U suggests the pure-timing part is ≈ 63 % at matched u; the rest of the P difference is host-capacity saturation, which P_x and H_C both carry (`t1_t2_77.csv`, table §5.1).

### Q3 — E1: SUPPORTED for the displacement mechanism on all seven designs, with one caveat on the first criterion (table §5.2 E1, F4)

- **P2_800_b120**: ΔE1 vs base 43.88M; share in hours with displaced > 1e-6: 1.017 (6,651 h); var share 0.802, fixed share 0.198; base `curt_bin = 0` bin sum 30.20M (68.8 % of ΔE1) lies outside the null whisker [-0.97M, 1.19M] → **SUPPORTED** (F4, table §5.2).
- **P2_800_b275**: ΔE1 vs base 43.16M; share in hours with displaced > 1e-6: 1.002 (6,724 h); var share 0.817, fixed share 0.183; base `curt_bin = 0` bin sum 32.88M (76.2 % of ΔE1) lies outside the null whisker [-0.97M, 1.19M] → **SUPPORTED** (F4, table §5.2).
- **P2_500_270**: ΔE1 vs base 14.91M; share in hours with displaced > 1e-6: 1.017 (5,992 h); var share 1.016, fixed share -0.016; base `curt_bin = 0` bin sum 11.49M (77.1 % of ΔE1) lies outside the null whisker [-0.97M, 1.19M] → **SUPPORTED** (F4, table §5.2).
- **P2_500_110_140**: ΔE1 vs base 24.93M; share in hours with displaced > 1e-6: 1.017 (6,264 h); var share 0.892, fixed share 0.108; base `curt_bin = 0` bin sum 19.93M (79.9 % of ΔE1) lies outside the null whisker [-0.97M, 1.19M] → **SUPPORTED** (F4, table §5.2).
- **qnehvi r1:3**: ΔE1 vs base 84.58M; share in hours with displaced > 1e-6: 1.009 (7,996 h); var share 0.756, fixed share 0.244; base `curt_bin = 0` bin sum 50.46M (59.7 % of ΔE1) lies outside the null whisker [-0.97M, 1.19M] → **SUPPORTED** (F4, table §5.2).
- **qnehviB r1:2**: ΔE1 vs base 87.14M; share in hours with displaced > 1e-6: 1.004 (8,042 h); var share 0.783, fixed share 0.217; base `curt_bin = 0` bin sum 52.53M (60.3 % of ΔE1) lies outside the null whisker [-0.97M, 1.19M] → **SUPPORTED** (F4, table §5.2).

Criterion 3 is read as 'the bin sum lies outside the seed-null whisker' (the whisker is sign-symmetric around 0 and always contains 0; `PROGRESS.md` deviation 11). Caveat on criterion 1: displaced > 0 in 68–92 % of all hours (the twin takes its slice in every windy hour), so the '≥ 0.5 of ΔE1 in displaced > 0 hours' test is nearly always met. The informative read is the bin split: 60–80 % of ΔE1 sits in hours where the base pool curtails nothing (`curt_bin = 0`), i.e. in hours where the stream is pure displacement and thermal units replace the withdrawn wind (F4 lower-left, table §5.2). Variable cost is 76–102 % of ΔE1; fixed cost (no-load + start-up) 11–24 % on the other designs and -1.6 % on P2_500_270. The E1 contrast a − b: P +722,499 $ (+0.55 B_E1^seed, inside noise); U -10,018,179 $ (-7.56 B); B -2,563,495 $ (-1.93 B) (F3 upper-right).

### Q4 — N4: yes, the same hours (share of Σ relief_pool in base at-limit hours ≥ 0.5 on every design) (§5.4 ii, F3, F6)

- **P**: relief share in base at-limit hours 100.0 % (a) / 100.0 % (b) → **SAME HOURS**. Of the base's 5,426 at-limit hours, a unpins 780 and b 688 (null max hours differ 180); newly pinned 196 / 196; ΔN4 vs base -584 / -492 = -13.1 / -11.1 B_N4^seed; ΔN4(a − b) -92 = -2.07 B (F3 lower-right, F6 left). Mean Δ l252_export over base at-limit hours -14.2 / -12.1 MW; 83 % / 85 % of those hours stay within 1 MW of the limit.
- **U**: relief share in base at-limit hours 100.0 % (a) / 100.0 % (b) → **SAME HOURS**. Of the base's 5,426 at-limit hours, a unpins 392 and b 501 (null max hours differ 180); newly pinned 189 / 200; ΔN4 vs base -203 / -301 = -4.6 / -6.8 B_N4^seed; ΔN4(a − b) +98 = +2.20 B (F3 lower-right, F6 left). Mean Δ l252_export over base at-limit hours -3.7 / -6.1 MW; 90 % / 88 % of those hours stay within 1 MW of the limit.
- **B**: relief share in base at-limit hours 100.0 % (a) / 100.0 % (b) → **SAME HOURS**. Of the base's 5,426 at-limit hours, a unpins 1,759 and b 1,816 (null max hours differ 180); newly pinned 157 / 144; ΔN4 vs base -1602 / -1672 = -36.0 / -37.6 B_N4^seed; ΔN4(a − b) +70 = +1.57 B (F3 lower-right, F6 left). Mean Δ l252_export over base at-limit hours -36.5 / -37.1 MW; 64 % / 63 % of those hours stay within 1 MW of the limit.

The pool's V1-counted curtailment exists only when L252 is at its limit (F4 upper-right: the ≥ 0.99 bin carries the whole ΔV1), so relief and unpinning are the same hours by construction of the pocket. Unpinned hours are the hours where the stream is large enough to take the export below 693 MW (F6 left; mean stream in unpinned hours table §5.3).

### Q5 — R4 (F3 lower-left)

- **P**: transitions Δ(a − b) duration curve outside the min–max envelope at 504 of 8,760 ranks (> 438); |ΔR4(a − b)| = 59 = 0.21 B_R4^seed (≤ 1) → **NOT INSIDE SEED NOISE (curve criterion)**; excursion ranks 106–132, 258–276, 617–701, 1,777–1,930, 6,817–6,984, 8,106–8,144, 8,503, 8,651–8,655, 8,736–8,737, 8,747–8,750, every excursion is exactly one transition beyond the integer envelope; annual ΔR4(a − b) = +59.
- **U**: transitions Δ(a − b) duration curve outside the min–max envelope at 411 of 8,760 ranks (≤ 438); |ΔR4(a − b)| = 22 = 0.08 B_R4^seed (≤ 1) → **INSIDE SEED NOISE**.
- **B**: transitions Δ(a − b) duration curve outside the min–max envelope at 15 of 8,760 ranks (≤ 438); |ΔR4(a − b)| = 77 = 0.28 B_R4^seed (≤ 1) → **INSIDE SEED NOISE**.

Thermal unit-state transitions differ between two designs by at most 10 per hour (F3 lower-left); the annual R4 difference is inside the seed bar on all three contrasts (max 0.28 B). On P the integer-valued curve sits one transition outside the envelope at 504 ranks, so the pre-registered curve criterion is not met there; the finding is that the two placements differ in R4 by about as much as two seeds do, slightly more often than any seed pair.

## 2. Part 0 — inventory, stream semantics, pool

Inventory: `PART0_77.md` §1 (24 runs, all tables present, 96 / 96 gz md5 PASS, thermal unit types CT 113 / COAL 13 / NUC 2 on every run; build 8.8–9.4 s per run).

Stream semantics (`PART0_77.md` §2, `stream_semantics_77.csv`):

On the five PEM sites of P2_800_b120 and P2_800_b275 the twin takes the full slice: `pem_stream` equals min(mw, W) (tested at the 1e-3 MW storage precision of the table) in 89.1–93.3 % of hours (table above). In the other hours the twin delivers to the grid: `pem_grid > 0` in 6.7–10.9 % of hours, and in 81–96 % of those hours W < mw, i.e. they are low-wind hours in which the slice is the whole site output. In 99–100 % of the grid-delivery hours the Knox City LMP is at or above the 40 $/MWh twin bid, so grid delivery is the price response of a 40 $/MWh bidder, not a fixed load. Partial streams (0 < stream < min) occur in 1.5–4.5 % of hours. The RUC sees the twin: `pem_grid_da > 0` in 7.6–11.9 % of hours. The original unit keeps curtailing inside V1 (orig Curt column). In §5–§6 'absorbed' means the part of the stream that lowered the pool's V1-counted curtailment, and 'displaced' means the part that took wind the base delivered to the grid; both follow from the exact hourly identity of §5.1.

Pool (`PART0_77.md` §3, `ptdf_77.csv`): DC PTDF of L252, slack bus 1; PTDF(120) = -0.3503; buses 2 and 75 differ from bus 120 by 0.0000 / 0.0000; bus 35 (Rule 2 345, units 276, 10.7 MW) by 0.039; the nearest bus outside the pool by 0.175. Pool = 10 units (110, 116, 140, 146, 163, 270, 273, 274, 275, 276; Σ pmax 3,665 MW); pool non-slate = 116, 273, 275, 276 (the prompt expected 275, 116, 273; the 0.05 rule also admits 276 — a finding of the rule, kept). T2 gate: closed.

## 3. Reproduction

`REPRO_77.md`: all four objectives and D1 reproduce on all 24 runs within the §1.3 tolerances (V1 max rel 2.7e-09; E1 max rel 8.8e-13; R4 = transitions + units OFF at h = 0 exactly, e.g. base 15,327 + 82 = 15,409; N4 = N4_L252 exactly). Per-hour Fixed + Variable − Total max 1.000e-06 $ (5-decimal storage).

## 4. Null

`NULL_77.md`: 48 oriented seed-pair series per signal (24 distinct, ≈ 12 effective). Envelope at rank 1: curt_pool 444 MW, total_cost 223,447 $/h, transitions 11. Indicator null: max hours differ 180, max |net| 39. Annual check: max |Δ| / B_j^seed = V1 0.80, E1 0.45, R4 0.64, N4 0.88 (all ≤ 1). Concentration null (top-438-hour share of Σ|Δ|): V1 0.71–0.83, E1 0.50–0.55. Caveat (verbatim in NULL_77 §6): the null comes from four PEM designs at 800–1,460 MW and one year; a seed pair is not a design pair; the base has no seed replicate.

## 5. Contrasts

### 5.0 Designs

| contrast | a | b | T_a / T_b (MW) | H_C a / b (MWh) | e_V1 a / b | headline |
|---|---|---|---|---|---|---|
| P | P2_800_b120 | P2_800_b275 | 800 / 800 | 3,092,965 / 2,691,591 | 0.8204 / 0.8044 | V1 |
| U | P2_500_270 | P2_500_110_140 | 500 / 500 | 1,655,333 / 1,729,211 | 0.9048 / 0.8397 | V1 |
| B | qnehvi r1:3 | qnehviB r1:2 | 1,905 / 1,932 | 6,005,986 / 6,079,701 | 0.7307 / 0.7262 | V1 |

### 5.1 Stream split (pool level; every design vs base_v3:1) — `split_77.csv`, F2

| design | T (MW) | ΔV1 (MWh) | −Σ relief_pool | Σ outside | D1 | absorbed share | displaced share | hours displaced > 1e-6 | hours relief < −1e-6 | max identity resid | max conservation resid |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P2_800_b120 | 800 | -2,537,357 | -2,534,200 | -3,157 | 4,421,790 | 0.573 | 0.427 | 6,651 | 27 | 2.0e-04 | 2.0e-04 |
| P2_800_b275 | 800 | -2,165,250 | -2,167,081 | +1,831 | 3,939,544 | 0.550 | 0.450 | 6,724 | 104 | 2.0e-04 | 2.0e-04 |
| P2_800_all | 800 | -2,525,115 | -2,527,348 | +2,234 | 5,145,993 | 0.491 | 0.509 | 6,984 | 0 | 2.0e-04 | 2.0e-04 |
| P2_500_270 | 500 | -1,497,734 | -1,500,560 | +2,827 | 2,187,566 | 0.686 | 0.314 | 5,992 | 68 | 2.0e-04 | 2.0e-04 |
| P2_500_110_140 | 500 | -1,452,018 | -1,449,150 | -2,868 | 2,530,848 | 0.573 | 0.427 | 6,264 | 138 | 2.0e-04 | 2.0e-04 |
| qnehvi r1:3 | 1,905 | -4,388,519 | -4,392,362 | +3,843 | 7,992,043 | 0.550 | 0.450 | 7,996 | 0 | 2.0e-04 | 1.0e-04 |
| qnehviB r1:2 | 1,932 | -4,415,345 | -4,416,261 | +916 | 8,125,357 | 0.544 | 0.456 | 8,042 | 0 | 2.0e-04 | 1.0e-04 |

Appendix (not read): within-pool split of Σ relief_pool into hosts' original units and pool non-slate units. Per-unit curtailment inside the pool is an LP tie (prompt 61 §8); this table is not read.

| design | Σ relief hosts' originals | Σ relief pool non-slate | relief 110 | relief 140 | relief 146 | relief 163 | relief 270 | relief 274 |
|---|---|---|---|---|---|---|---|---|
| P2_800_b120 | 1,720,434 | 813,766 | 25,625 | 22,430 | -26,296 | 284,104 | 742,076 | 672,495 |
| P2_800_b275 | 1,191,652 | 975,429 | 128,518 | 103,710 | 56,204 | 38,986 | 386,802 | 477,432 |
| P2_800_all | 1,446,254 | 1,081,095 | 75,366 | 62,644 | -33,390 | 206,341 | 570,105 | 565,187 |
| P2_500_270 | 1,091,008 | 409,552 | -3,583 | -5,625 | -52,413 | 19,879 | 1,044,417 | 88,334 |
| P2_500_110_140 | 811,856 | 637,294 | 69,177 | 59,372 | 31,209 | 23,803 | 259,193 | 369,103 |
| qnehvi r1:3 | 3,012,551 | 1,379,811 | 72,283 | 120,575 | 29,583 | 439,189 | 1,159,767 | 1,191,153 |
| qnehviB r1:2 | 2,949,376 | 1,466,885 | 151,259 | 64,810 | 62,788 | 319,599 | 1,159,767 | 1,191,153 |

### 5.2 Binned contributions (bins on the base; null = mirrored seed bins) — `bins_77.csv`, F4

**P — ΔV1 (design − base) by `curt_bin` and `l252_bin`** (MWh; null min / p05 / p95 / max of the mirrored seed bins):

| kind | bin | hours (base) | P2_800_b120 | share | P2_800_b275 | share | a − b | null min | null p05 | null p95 | null max |
|---|---|---|---|---|---|---|---|---|---|---|---|
| curt_bin | 0 | 4,645 | -101 | 0.000 | 5,400 | -0.002 | -5,501 | -7,247 | -5,641 | 8,240 | 10,110 |
| curt_bin | (0, 500] | 859 | -175,255 | 0.069 | -150,855 | 0.070 | -24,400 | -5,445 | -4,383 | 4,344 | 6,115 |
| curt_bin | (500, 2000] | 2,822 | -2,022,202 | 0.797 | -1,690,025 | 0.781 | -332,177 | -12,099 | -7,359 | 3,081 | 4,966 |
| curt_bin | > 2000 | 434 | -339,798 | 0.134 | -329,770 | 0.152 | -10,029 | -535 | -370 | 2 | 54 |
| l252_bin | < 0.8 | 2,169 | -37 | 0.000 | -259 | 0.000 | +222 | -3,957 | -2,185 | 2,113 | 2,233 |
| l252_bin | [0.8, 0.99) | 1,164 | 442 | -0.000 | 332 | -0.000 | +110 | -2,275 | -1,950 | 2,398 | 2,994 |
| l252_bin | >= 0.99 | 5,427 | -2,537,762 | 1.000 | -2,165,323 | 1.000 | -372,438 | -12,823 | -11,742 | 11,535 | 13,330 |

**P — ΔE1 (design − base) by `curt_bin` and `l252_bin`** ($; null min / p05 / p95 / max of the mirrored seed bins):

| kind | bin | hours (base) | P2_800_b120 | share | P2_800_b275 | share | a − b | null min | null p05 | null p95 | null max |
|---|---|---|---|---|---|---|---|---|---|---|---|
| curt_bin | 0 | 4,645 | 30,201,690 | 0.688 | 32,881,162 | 0.762 | -2,679,472 | -969,493 | -530,788 | 996,072 | 1,192,877 |
| curt_bin | (0, 500] | 859 | 7,530,359 | 0.172 | 6,215,358 | 0.144 | +1,315,001 | -915,142 | -747,669 | 767,203 | 853,398 |
| curt_bin | (500, 2000] | 2,822 | 6,068,478 | 0.138 | 3,880,736 | 0.090 | +2,187,742 | -1,119,177 | -839,114 | 829,295 | 932,839 |
| curt_bin | > 2000 | 434 | 80,452 | 0.002 | 181,225 | 0.004 | -100,772 | -90,029 | -49,533 | 47,345 | 89,585 |
| l252_bin | < 0.8 | 2,169 | 10,022,864 | 0.228 | 11,408,206 | 0.264 | -1,385,342 | -1,419,515 | -1,006,081 | 358,335 | 474,686 |
| l252_bin | [0.8, 0.99) | 1,164 | 9,782,069 | 0.223 | 10,446,035 | 0.242 | -663,967 | -1,229,940 | -698,876 | 678,145 | 1,054,746 |
| l252_bin | >= 0.99 | 5,427 | 24,076,047 | 0.549 | 21,304,239 | 0.494 | +2,771,808 | -842,043 | -510,022 | 1,143,357 | 1,456,095 |

ΔE1 split by displaced hours (> 1e-6) and by cost type (P): a: displaced > 0 hours 44.63M of 43.88M (var 35.17M, fixed 8.71M); b: 43.26M of 43.16M (var 35.25M, fixed 7.91M). For the a − b pair no regression-to-the-mean correction is needed (neither member is the base); the mirrored null is attached for reference only.

**U — ΔV1 (design − base) by `curt_bin` and `l252_bin`** (MWh; null min / p05 / p95 / max of the mirrored seed bins):

| kind | bin | hours (base) | P2_500_270 | share | P2_500_110_140 | share | a − b | null min | null p05 | null p95 | null max |
|---|---|---|---|---|---|---|---|---|---|---|---|
| curt_bin | 0 | 4,645 | 4,823 | -0.003 | 1,076 | -0.001 | +3,748 | -7,247 | -5,641 | 8,240 | 10,110 |
| curt_bin | (0, 500] | 859 | -127,338 | 0.085 | -135,074 | 0.093 | +7,736 | -5,445 | -4,383 | 4,344 | 6,115 |
| curt_bin | (500, 2000] | 2,822 | -1,165,608 | 0.778 | -1,106,601 | 0.762 | -59,007 | -12,099 | -7,359 | 3,081 | 4,966 |
| curt_bin | > 2000 | 434 | -209,611 | 0.140 | -211,418 | 0.146 | +1,808 | -535 | -370 | 2 | 54 |
| l252_bin | < 0.8 | 2,169 | 1,836 | -0.001 | 55 | -0.000 | +1,781 | -3,957 | -2,185 | 2,113 | 2,233 |
| l252_bin | [0.8, 0.99) | 1,164 | -46 | 0.000 | 2,247 | -0.002 | -2,293 | -2,275 | -1,950 | 2,398 | 2,994 |
| l252_bin | >= 0.99 | 5,427 | -1,499,523 | 1.001 | -1,454,320 | 1.002 | -45,204 | -12,823 | -11,742 | 11,535 | 13,330 |

**U — ΔE1 (design − base) by `curt_bin` and `l252_bin`** ($; null min / p05 / p95 / max of the mirrored seed bins):

| kind | bin | hours (base) | P2_500_270 | share | P2_500_110_140 | share | a − b | null min | null p05 | null p95 | null max |
|---|---|---|---|---|---|---|---|---|---|---|---|
| curt_bin | 0 | 4,645 | 11,491,406 | 0.771 | 19,928,083 | 0.799 | -8,436,677 | -969,493 | -530,788 | 996,072 | 1,192,877 |
| curt_bin | (0, 500] | 859 | 1,644,521 | 0.110 | 3,101,720 | 0.124 | -1,457,199 | -915,142 | -747,669 | 767,203 | 853,398 |
| curt_bin | (500, 2000] | 2,822 | 2,221,475 | 0.149 | 2,300,099 | 0.092 | -78,624 | -1,119,177 | -839,114 | 829,295 | 932,839 |
| curt_bin | > 2000 | 434 | -445,433 | -0.030 | -399,753 | -0.016 | -45,680 | -90,029 | -49,533 | 47,345 | 89,585 |
| l252_bin | < 0.8 | 2,169 | 2,629,361 | 0.176 | 6,207,471 | 0.249 | -3,578,110 | -1,419,515 | -1,006,081 | 358,335 | 474,686 |
| l252_bin | [0.8, 0.99) | 1,164 | 4,402,762 | 0.295 | 6,301,136 | 0.253 | -1,898,375 | -1,229,940 | -698,876 | 678,145 | 1,054,746 |
| l252_bin | >= 0.99 | 5,427 | 7,879,846 | 0.528 | 12,421,541 | 0.498 | -4,541,695 | -842,043 | -510,022 | 1,143,357 | 1,456,095 |

ΔE1 split by displaced hours (> 1e-6) and by cost type (U): a: displaced > 0 hours 15.17M of 14.91M (var 15.15M, fixed -0.24M); b: 25.36M of 24.93M (var 22.23M, fixed 2.70M). For the a − b pair no regression-to-the-mean correction is needed (neither member is the base); the mirrored null is attached for reference only.

**B — ΔV1 (design − base) by `curt_bin` and `l252_bin`** (MWh; null min / p05 / p95 / max of the mirrored seed bins):

| kind | bin | hours (base) | qnehvi r1:3 | share | qnehviB r1:2 | share | a − b | null min | null p05 | null p95 | null max |
|---|---|---|---|---|---|---|---|---|---|---|---|
| curt_bin | 0 | 4,645 | 1,234 | -0.000 | -936 | 0.000 | +2,170 | -7,247 | -5,641 | 8,240 | 10,110 |
| curt_bin | (0, 500] | 859 | -187,783 | 0.043 | -187,742 | 0.043 | -41 | -5,445 | -4,383 | 4,344 | 6,115 |
| curt_bin | (500, 2000] | 2,822 | -3,459,065 | 0.788 | -3,479,524 | 0.788 | +20,459 | -12,099 | -7,359 | 3,081 | 4,966 |
| curt_bin | > 2000 | 434 | -742,906 | 0.169 | -747,144 | 0.169 | +4,238 | -535 | -370 | 2 | 54 |
| l252_bin | < 0.8 | 2,169 | 1,847 | -0.000 | -183 | 0.000 | +2,030 | -3,957 | -2,185 | 2,113 | 2,233 |
| l252_bin | [0.8, 0.99) | 1,164 | -45 | 0.000 | -296 | 0.000 | +250 | -2,275 | -1,950 | 2,398 | 2,994 |
| l252_bin | >= 0.99 | 5,427 | -4,390,321 | 1.000 | -4,414,866 | 1.000 | +24,546 | -12,823 | -11,742 | 11,535 | 13,330 |

**B — ΔE1 (design − base) by `curt_bin` and `l252_bin`** ($; null min / p05 / p95 / max of the mirrored seed bins):

| kind | bin | hours (base) | qnehvi r1:3 | share | qnehviB r1:2 | share | a − b | null min | null p05 | null p95 | null max |
|---|---|---|---|---|---|---|---|---|---|---|---|
| curt_bin | 0 | 4,645 | 50,458,840 | 0.597 | 52,534,388 | 0.603 | -2,075,548 | -969,493 | -530,788 | 996,072 | 1,192,877 |
| curt_bin | (0, 500] | 859 | 11,202,074 | 0.132 | 11,703,727 | 0.134 | -501,652 | -915,142 | -747,669 | 767,203 | 853,398 |
| curt_bin | (500, 2000] | 2,822 | 22,222,417 | 0.263 | 22,042,538 | 0.253 | +179,879 | -1,119,177 | -839,114 | 829,295 | 932,839 |
| curt_bin | > 2000 | 434 | 697,212 | 0.008 | 863,385 | 0.010 | -166,173 | -90,029 | -49,533 | 47,345 | 89,585 |
| l252_bin | < 0.8 | 2,169 | 16,727,516 | 0.198 | 17,008,705 | 0.195 | -281,189 | -1,419,515 | -1,006,081 | 358,335 | 474,686 |
| l252_bin | [0.8, 0.99) | 1,164 | 15,515,526 | 0.183 | 16,645,935 | 0.191 | -1,130,409 | -1,229,940 | -698,876 | 678,145 | 1,054,746 |
| l252_bin | >= 0.99 | 5,427 | 52,337,501 | 0.619 | 53,489,398 | 0.614 | -1,151,897 | -842,043 | -510,022 | 1,143,357 | 1,456,095 |

ΔE1 split by displaced hours (> 1e-6) and by cost type (B): a: displaced > 0 hours 85.31M of 84.58M (var 63.96M, fixed 20.62M); b: 87.47M of 87.14M (var 68.23M, fixed 18.91M). For the a − b pair no regression-to-the-mean correction is needed (neither member is the base); the mirrored null is attached for reference only.

**B, H_C-scaled read.** The ≤ 5 % total-MW difference alone is worth ≈ 0.2 B_V1 per MW (prompt 61 P rows), so only the H_C-scaled residual is read for B. R_a = 4,388,519, R_b = 4,415,345 MWh; H_C a / b = 6,005,986 / 6,079,701; e = 0.7307 / 0.7262; residual R_a − R_b · H_C,a / H_C,b = +26,709 MWh = +1.44 B_V1^seed (raw ΔV1(a − b) +26,826). E1: raw ΔE1(a − b) -2,563,495 $; ΔE1 per MWh of H_C 14.083 / 14.334 $/MWh; H_C-scaled residual -1,506,898 $ = -1.14 B_E1^seed. T1 on B: residual -0.26 B → the 1.4-bar raw V1 difference is what the wind profile of the two allocations predicts (`t1_t2_77.csv`).

### 5.3 T1 / T2 — `t1_t2_77.csv`, F6

| contrast | P_a | P_b | ΔP | ΔV1(a − b) | residual / B_V1 | T1 | gate | a: stay / unpinned / newly | b: stay / unpinned / newly | stream mean in unpinned (a / b, MW) | Δ export in unpinned (a / b, MW) | LMP-spread slope a / b ($/MWh per MW) | null slope range | T2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P | 2,667,933 | 2,286,062 | +381,871 | -372,107 | +0.53 | **SUPPORTED** | closed | 4,646 / 780 / 196 | 4,738 / 688 / 196 | 603 / 549 | -99 / -95 | +0.0015 / -0.0021 | [-0.0009, +0.0006] | **NOT SUPPORTED** |
| U | 1,564,876 | 1,536,166 | +28,711 | -45,716 | -0.92 | **SUPPORTED** | closed | 5,034 / 392 / 189 | 4,925 / 501 / 200 | 246 / 351 | -51 / -66 | +0.0071 / -0.0016 | [-0.0009, +0.0006] | **NOT SUPPORTED** |
| B | 4,519,453 | 4,551,110 | -31,657 | +26,826 | -0.26 | **SUPPORTED** | closed | 3,667 / 1,759 / 157 | 3,610 / 1,816 / 144 | 1,218 / 1,226 | -112 / -111 | -0.0023 / -0.0015 | [-0.0009, +0.0006] | **NOT SUPPORTED** |

Violation hours: the base has 89 hours with |flow| > 700 MW (Jul–Aug, Violation > 0); reserve shortfall in them (`reserves.csv` → `reserve_short`): base 15.0 MWh, P a / b 5.9 / 18.0, U a / b 5.0 / 15.0, B a / b 15.0 / 24.6 MWh. The LMP-spread slopes are small (|slope| ≤ 0.0071 $/MWh per MW, |r| ≤ 0.11): the largest slope of each contrast is P 2.4×, U 8.1×, B 2.6× the null half-range, and the largest r² is 0.012. The stream does not move the Knox City price spread in at-limit hours (F6 right).

### 5.4 Concentration and weeks — `conc_77.csv`, `weeks_77.csv`, `weeks_stats_77.csv`, F5, F7

| contrast | obj | top-438-hour share of Σ|Δ(a − b)| | null min / p50 / max | above null max |
|---|---|---|---|---|
| P | V1 | 0.460 | 0.707 / 0.757 / 0.828 | no |
| P | E1 | 0.393 | 0.496 / 0.528 / 0.548 | no |
| U | V1 | 0.377 | 0.707 / 0.757 / 0.828 | no |
| U | E1 | 0.435 | 0.496 / 0.528 / 0.548 | no |
| B | V1 | 0.554 | 0.707 / 0.757 / 0.828 | no |
| B | E1 | 0.462 | 0.496 / 0.528 / 0.548 | no |

The design differences are **less** concentrated than seed chatter: the contrast Lorenz curves lie below the 24 null curves for V1 and E1 (F7). Seed chatter is a few large commitment flips; a placement change acts in most windy hours.

| contrast | week 1 (largest Σ|ΔV1(a − b)|) | Σ|Δ| (MWh) | week 2 (26th of 51) | Σ|Δ| (MWh) |
|---|---|---|---|---|
| P | Mon 2019-03-25 | 24,446 | Mon 2019-02-18 | 9,926 |
| U | Mon 2019-03-25 | 17,964 | Mon 2019-02-11 | 8,554 |
| B | Mon 2019-07-15 | 8,960 | Mon 2019-10-14 | 2,110 |

Week-1 statistics (`weeks_stats_77.csv`; 168 h from Mon 00:00):

| contrast | week 1 | base curt > 0 hours | base curt p50 when > 0 (MW) | base curt max (MW) | base at-limit hours | a stream p10 / p50 in base-curt hours (MW) | b stream p10 / p50 (MW) | max relief a / b (MW) | median |Δ thermal| a / b (MW) |
|---|---|---|---|---|---|---|---|---|---|
| P | Mon 2019-03-25 | 104 | 1,298 | 2,776 | 115 | 701 / 800 | 90 / 800 | 818 / 824 | 32 / 64 |
| U | Mon 2019-03-25 | 104 | 1,298 | 2,776 | 115 | 269 / 466 | 59 / 500 | 563 / 541 | 22 / 31 |
| B | Mon 2019-07-15 | 122 | 1,559 | 2,645 | 137 | 964 / 1,528 | 1,030 / 1,566 | 1,911 / 1,834 | 243 / 291 |

F5 (P, week of Mon 2019-03-25): the base pool curtails in 104 of 168 hours (median 1,298 MW when it curtails, max 2,776 MW) with L252 at its limit in 115 hours; in the base-curtailment hours the bus-120 stream has p10 / p50 of 701 / 800 MW and the pool curtailment falls by up to 818 MW, while the bus-2/75 stream has p10 / p50 of 90 / 800 MW (it falls whenever bus-2/75 wind is low; F5 rows 1–3). L252 export stays at the limit in both designs (F5 row 4); the median |Δ thermal dispatch| vs base is 32 / 64 MW (F5 row 5), consistent with ΔE1(a − b) inside the seed bar (F3).

## 6. Alternative explanations the data allow, and what would exclude them

- **A second congested path.** The pocket's other lines (L4 / L5 to bus 2, L100, L113, L197 / L198 parallel to L252, L240 to bus 121) never reach 99 % in any landed run (prompt 61; `line_summary.csv`), and the base `l252_bin ≥ 0.99` bin carries the whole ΔV1 on every design (shares 1.000–1.002; F4, table §5.2). A second path would show ΔV1 in the < 0.99 bins; it does not. Excluded by these outputs.
- **DA–RT commitment differences.** The RUC sees the twin (`pem_grid_da > 0` in 7.6–11.9 % of hours, PART0 §2) and fixed cost is -1.6 % to 24.4 % of ΔE1 across the six contrast designs (table §5.2), so part of ΔE1 is commitment, not dispatch. The a − b E1 differences are 0.55 / 7.56 / 1.93 seed bars on P / U / B, and the transitions curves are within one transition of the envelope (F3). To exclude a DA mechanism for the location effect one would compare `Output DA` of the twins between a and b (available in the gz; not a pre-registered read here).
- **Host-capacity saturation vs timing (Q2 qualification).** P_x carries both; the matched-u contrast U isolates timing and gives ΔP / |ΔV1| = 0.63 against 1.03 on P (`t1_t2_77.csv`). A matched-u pair at 800 MW on both bus groups (infeasible for bus 2/75 above 857 MW) or a P_x variant that normalises by host availability would separate the two.
- **Reserve procurement in the violation hours.** 89 base hours with |flow| > 700 MW carry 15.0 MWh of reserve shortfall in the base and 5.0–24.6 MWh in the designs (table §5.3); the hours are Jul–Aug while the V1 differences are spring (F5). Not a driver of ΔV1.

## 7. What these outputs cannot identify

- A flexible-load PEM: the twin is a fixed 40 $/MWh bidder (PART0 §2: 99.5–100.0 % of grid-delivery hours have LMP ≥ 40), so no other bid or load-following rule is observed; the absorbed / displaced split is a property of this bid.
- Which pool unit relieves: per-unit curtailment inside the pool is an LP tie (appendix §5.1 is not read).
- A network (T2) mechanism between the slate buses: the three buses have one PTDF on L252, so no run in this design space can separate network from profile; a slate site at a bus with a different PTDF would be needed.
- Timing vs host-capacity saturation inside P_x (Q2 qualification): only matched-u pairs read timing alone.
- A no-PEM-vs-PEM seed null: the base has no seed replicate (NULL_77 §6).
- Thermal unit identity behind ΔE1 (which CT / COAL units start): `thermal.csv.gz` has it; not a pre-registered read.

## 8. Left for later

- Write the T1 statistic P_x as an acquisition-side covariate (replacing H_C), with a host-availability normalisation, and test it on the 36 BO rows and the location wave.
- The `Output DA` comparison of §6 and a per-unit thermal read of ΔE1.
- A seed replicate of the base (one run) to close the NULL_77 §6 caveat.
