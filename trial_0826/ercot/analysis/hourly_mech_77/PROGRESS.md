# PROGRESS — prompt 77 (ERCOT hourly operating mechanism), executor log

Prompt: `admin/prompt/bogp/77-ercot-hourly-mechanism.md` v1.1. Worktree
`RTS-GMLC-e77`, branch `ercot/77-hourly-mechanism`, base 83726ec.
`E77_EXTRACTS` = main checkout `extracts/` (read-only; nothing written there).
Python `/opt/anaconda3/envs/bogp-botorch/bin/python` (pandas 2.3.3, numpy 2.2.6,
matplotlib 3.10.9, pytest 9.0.3). Zero PCM, no push, no qsub, no ssh.

## Log (EST, 2026-12-15)

| when | part | wall | note |
|---|---|---|---|
| 13:08 | start | — | prompt, READ-FIRST files, schemas, one extract dir read |
| 13:10 | §2.4 PTDF / pool | < 1 s | DC PTDF solve OK (slack bus 1). Buses 2 / 75 / 120 share one PTDF on L252 (−0.3503; difference exactly 0.0). Bus 35 (Rule 2, PV 276, 10.7 MW) is 0.039 from bus 120 → inside the 0.05 rule → pool non-slate = {116, 273, 275, 276} (prompt expected three). T2 a-priori gate closed. |
| 13:11 | §2.2 builder test | 9 s / run | `location_contrast_E:4`, `base_v3:1`: V1 / D1 / R4 (15,154 + 86) / N4 (4,842) reproduce exactly. |
| 13:13 | commit 1 | — | scaffolding + `.gitignore` (cache line) |
| 13:14 | §5.3 pairs | 24 s | 36 BO rows, 0 SUSPECT, 9 eligible pairs; chosen pair = the reviewer's pair (a = `methods_E_qnehvi_s0_r1:3`, b = `methods_E_qnehviB_s0_r1:2`, distance 0.469, share diff 0.107). Commit 2 before any BO hourly read. |
| 13:15–13:19 | §2.2 build, 24 runs | 3.7 min (8.8–9.7 s / run) | `/usr/bin/time -l`: peak memory footprint 0.41 GB; Python `ru_maxrss` grows to 2.5 GB over the 24 runs (pandas allocator; two runs' full tables never held at once). |
| 13:22–13:26 | rebuild | 3.7 min | same 24 runs, with full-precision annual sums recorded in `build_info_77.json` (see deviations). |
| 13:27 | §2 PART0, §3 REPRO | 1 min | all guards pass; all 24 reconstructions pass; commits 3, 4. |
| 13:28 | §4 null | 3 s | 48 oriented series × 10 signals; indicator / annual / concentration / binned nulls. |
| 13:29 | §5 contrasts | 5 s | identity and conservation pass on every hour of every design (storage-precision tolerances, see deviations); T1 SUPPORTED on P, U, B. |
| 13:30 | §7 figures | 10 s | 16 figures (F1 / F3 / F4 / F5 × 3 contrasts, F6 × 2, F2, F7), pdf + png. |
| 13:31 | §8 report, §9 tests | 2 s | `HOURLY_MECH_77.md` (≈ 6,000 words); 8 tests pass in 1.8 s. |
| 13:33 | commits 5–7 | — | total wall ≈ 25 min (prompt estimate ≈ 10 h). |

## Surprises

- **The location effect is a wind-profile effect, and the input-only statistic predicts it.** T1's P_x (design + wind file + base hourly pool
  curtailment) matches ΔV1(a − b) within one seed bar on P (+0.53 B), U (−0.92 B) and B (−0.26 B). T2 is excluded by the network data (identical PTDFs).
- 60–80 % of ΔE1 sits in hours where the base pool curtails nothing (pure displacement); the "≥ 0.5 of ΔE1 in displaced > 0 hours" criterion
  of Q3 is nearly vacuous because displaced > 0 in 68–92 % of all hours.
- Design differences are *less* concentrated in time than seed chatter (F7): seed chatter is a few large commitment flips.
- Q5 on P: the integer-valued transitions curve is one transition outside the integer envelope at 504 ranks (> 438), while |ΔR4| = 0.21 B.
- Base `curt_bin` counts with the rule-defined pool: 4,645 / 859 / 2,822 / 434 (the review quoted 4,295 / 898 / 2,840 / 727 with a different
  pool definition; no bin is empty either way).

## Deviations from the prompt (with reasons)

1. **Pool has four non-slate units.** The 0.05-PTDF rule admits PV 276 (bus 35) besides 275 / 116 / 273. The rule is applied as written; the
   prompt's expected three are asserted as a subset.
2. **24 runs, not 26.** §1.1 names 1 base + 5 location + 2 BO + 16 seed runs = 24; the "26" in §2.2 / §3 is a miscount. No named run is missing.
3. **Storage precision.** The compact tables are written with `float_format="%.4f"` (§2.2). Three checks the prompt sets at 1e-6 cannot hold on
   4-decimal tables: (a) D1 = Σ `pem_stream_total` — asserted at full precision (max 1.9e-9 MWh) from `build_info_77.json`; the table sum differs
   by up to 0.11 MWh; (b) the §5.1 identity — exact algebraically; residual on the stored tables ≤ 2.0e-4 MWh (bound 3e-4 from six rounded terms);
   asserted at 3e-4; (c) `displaced` conservation — residual ≤ 2e-4 (bound 1.2e-3 from 23 rounded terms); asserted at 1.2e-3. The synthetic test
   (full precision) uses the prompt's 1e-6 / 1e-3. The "stream = min(mw, W)" share of §2.3 is tested at 1e-3 MW for the same reason.
4. Per-hour `FixedCosts + VariableCosts − TotalCosts`: max 1.0002e-6 $ (the csv stores 5 decimals; prompt says 1e-6). Reported, not a stop.
5. **Binned null uses the 48 oriented bin sums**, not 24: because the bins follow the subtrahend, the two orientations fall in different
   bins; both are kept and the band is not exactly symmetric (stated in NULL_77 §5).
6. **Concentration** is defined as the share of Σ_h |Δ(h)| in the top 438 hours (the prompt's "annual |Δ|" read as the sum of absolute hourly
   differences, which the Lorenz curve of F7 needs).
7. **BO pair orientation**: the prompt does not say which member is a; a = the member with the larger bus-120 share (as in P and U). Same
   unordered pair as the reviewer's.
8. The final-report writer lives in `final_77.py` (called by `report_77.py final`) to keep `report_77.py` readable; one extra module.
9. N4 at-limit threshold uses `0.99 * 700.0` exactly as `extract_ercot.py` does (floating 692.99…), not the literal 693.
10. ΔR4(a − b) in the null's annual check and in the contrasts includes the hour-0 OFF term (R4 = transitions + units OFF at h = 0).
11. **Q3 criterion 3 ("the `curt_bin = 0` whisker excludes 0")** is read as "the design's bin sum lies outside the seed-null whisker
    [min, max]": the whisker is built from both orientations of each seed pair, so it is sign-symmetric around 0 and always contains 0;
    the literal reading can never be met. `hours with displaced > 0` means displaced > 1e-6 MWh on the stored 4-decimal tables (strict > 0
    gives 6,749 vs 6,651 on run 4); the threshold is now named in the report and tables.

## Review fixes (12-15, after the acceptance review; one commit)

- Every prose range in `HOURLY_MECH_77.md` is formatted at write time from the csv / json (`split_77.csv`, `bins_77.csv`,
  `contrasts_77.json`, `t1_t2_77.csv`, `stream_semantics_77.csv`, `ptdf_77.csv`, `inventory_77.csv`); the F5 week narrative reads
  `weeks_stats_77.csv` (written by `final_77.week_stats` from the committed compact tables); the "0.03 % of ΔE1" clause had no table and was deleted.
- Q2 reading replaced by "a wind-profile + host-capacity (u) effect that P_x does not separate"; the matched-u share ΔP / |ΔV1| is computed
  from `t1_t2_77.csv`; u and fleet sizes from `design_space_E.json`; the D1 difference from `split_77.csv`.
- Q3 wording: "bin sum X lies outside the null whisker [min, max]"; displaced > 1e-6 label (deviation 11).
- Figures: F4 suptitle shortened; F3 legends moved to the free lower-left corners; F5 legends moved below the panels.

## Commits (branch `ercot/77-hourly-mechanism`, no push)

See `git log` — seven commits, messages starting `77:`, in the §11 order, plus one review-fix commit.
