# pi_ab_1201 — A-vs-B selection deck for the 1-on-1 (prompt 73 v1.1, 2026-12-01; results PENDING)

> **Current deck: `ercot_ab_selection.pptx` (29 slides), built with `--results pending`.** Both arms' round 1 were
> RUNNING on CRC at build (arrays 1845252 / 1845459, submitted 16:15 / 17:07 EST 11-30). When
> `extracts/<wave>/COLLECTED` and a graded r1 ledger entry exist for both arms, the deck is rebuilt as v1.1 with
> `--results landed` (the graded-round slide is not written yet; the script refuses `landed` until then).

Two selection methods read the same 48 n0_E runs: rule v2 (track A = V1 · E1, M = 2) and the RTS-GMLC criteria
(track B = E1 · R4 · N4, M = 3, PROVISIONAL; co-equal B′ = V1 · E1 · R4). The deck compares the vectors, the GPs,
the emulator BO and the first real round, and ends on one decision page. 11 main slides (prompt 73 §6 item 8
order, with the §7 fact-check corrections), a Backup divider, B0–B6, Appendices A (3 slides), B, C (the plan
amendment verbatim, 5 slides), D. Pattern = `analysis/pi_overnight_1124/` (prompt 67). Zero simulation; no PCM, no
qsub, no ssh, no push; `extracts/` never read.

## Build order

```bash
cd trial_0826/ercot/analysis/pi_ab_1201
/opt/anaconda3/bin/python make_ab_deck.py --results pending     # runs make_ab_figs.py; writes the pptx + the four sidecar MDs
/opt/anaconda3/bin/python ~/.claude/skills/synced/*/pptx/scripts/office/validate.py ercot_ab_selection.pptx \
    --original "/Users/yilu/Documents/development/nd/research/admin/group_meeting/Sprint Week End June 6 2025.pptx"
```

python-pptx 1.0.2 (/opt/anaconda3). `r1_table_E.py --json` runs at build with `/opt/anaconda3/envs/bogp-botorch/bin/python`
(the r1 design tables are not typed in). Validator: "All validations PASSED!". Render check: Codex runtime
(`render.mjs` + node + `@oai/artifact-tool`), all 29 slides rendered and looked at; slides 2, 9, 11 (and 3, 4, 6, 7, 8)
fixed for overflow across four render rounds. Fonts ≥ 13 pt everywhere except footers (9 pt) and figure captions
(10 pt), as deck 67. No `[FILL]` marker survives (the build greps and refuses).

## Files

| file | content |
|---|---|
| `deck_lib.py` | byte copy of `analysis/pi_overnight_1124/deck_lib.py` (md5 865c231de4890a797bda07133fa3f485) |
| `ab_facts.py` | reads every source (prompt 73 §1), computes every printed number, asserts it against the prompt value (§5 / §7) or a text match in the source; pins `ercot/tx123 == c98e8e1`; `check_results_mode()` refuses `landed` without `COLLECTED` + a graded entry |
| `make_ab_figs.py` | byte copies of 12 committed figures + 67's four rule-v2 equation PNGs; 5 crops (no pixel redrawn); 9 equation PNGs rendered with the pre_can mathtext recipe (numbers from `ab_facts.py`) |
| `make_ab_deck.py` | the deck and the sidecar MDs; one source line per slide (footer + notes); `--results {pending,landed}` |
| `r1_qnehvi.json`, `r1_qnehvi_B.json` | the two r1 proposal tables as written by `analysis/methods_E/r1_table_E.py --json` at build (kept as the record of what slide 9 printed) |
| `external_snippets.json` | asserted text snippets of files OUTSIDE the repo (admin `PROGRESS.md` reviewer statements and the qstat lines; the prompts' review headers; prompt 73 §5 / §7 items), frozen at the first build |
| `ercot_ab_selection.pptx` | the deck (ND group-meeting template, TITLE_ONLY layout) |
| `OUTLINE.md`, `SLIDE_TEXT.md`, `FIGURES_USED.md`, `ASSERTIONS.md` | slide list with source lines; full text + notes; slide → figure + source commit + md5; assertion log (307 checks) |

Data state at build: `ercot/tx123` c98e8e1 (pinned). Both ledgers hold only the round-0 entry; `SUBMITTED` markers
present; no `COLLECTED`.

## §7 fact-check items, as applied

1. Slide 2 chip + slide 8: the random-vertex SHARE band is recomputed from `compare_AB_cross.csv` as
   (min − r0) / (Cell(Y,Y) − r0) over the vertex baseline's min / max: A 0.596–0.817, B 0.398–0.627, B′ 0.501–0.678.
   Only A→B 0.61 and B→A 0.66 sit inside the receiving column's band; B′→A 0.89 sits at A's plug-in-random floor 0.90;
   B→B′ 0.85 and A→B′ 0.78 are above both floors. Slide 8 is titled as an "emulator overlap check, pending the real
   cross-grade". The csv rounds B's band to **0.40–0.63** (the prompt's §7 says 0.39–0.62); the csv value is printed.
2. Every time on the deck is a git `%ci` (-0500) or the SUBMITTED / qstat record; the admin board's "12-01 hh:xx"
   labels are not used. tx123 pinned to c98e8e1; Appendix A lists all 19 commits `c1b1dd3..c98e8e1` incl. the bot
   commits. The plan block is named "AMENDMENT 2026-12-01" everywhere; both ROUND_LOG headers say "AMENDMENT
   2026-11-30" (cited as an inconsistency on slides 10 and B6).
3. Landing window 21:30–05:00 EST (first A run landed 21:55 EST): from prompt 73 §7 item 3 (CRC qstat), frozen as an
   external snippet — **not a repo file**. P(all fast) 0.018 / P(any slow) 0.98 per track from `batch_size_E_queue.csv`;
   0.995 is not quoted.
4. r2 cost 252–535 core-h per track; wall 6.5 h all-fast / 12.8 h any-slow (queue csv, q = 12).
5. "B graded by LOO + repeated 6-fold CV"; A's copied V1 / E1 keep their holdout grades (45/48, 48/48); the V1 fit-v2
   holdout 37/48 is shown as "retired".
6. B r1 wording "4 vertices + 8 on the 140 = 0 / 274 = pmax face; 0/12 in the start hull"; A "look first" rows 11 / 10 / 5
   = no-110 corners, row 1 a near-corner (110 at 23.8 MW); row 4 the tightest E1 band ($2.68M), its V1 sd (53.2k)
   second to row 9's (52.5k) — all recomputed from `predictions.csv` / `design_matrix.csv`.
7. Round wall 8.5 / 31.7 / 27.3 s and qNEHVI 6.9 / 30.2 / 25.8 s (`compare_AB.csv` per track).
8. "At least three rate-limit interruptions" (admin PROGRESS: two strategy handoffs + the 71 executor). "89 tests" is
   cited from `PROGRESS.md` (prompt 72 phase 2b: "Tests 89 green"), not re-run at build.
9. "all 29 pool ids (`landing_R.json`)" — asserted `len(R) == 29`; 69's candidate pool of 7 is on slide 4.
10. Decision row (2): "(i) ≥ 10/12 in band" = Binomial(12, 0.95) 5–95 % band from `batch_size_E_calibration.csv`, marked
    as the strategy's stricter reading; the ledger's live gate C2 cov95 ≤ 7 is printed beside it. Rule (iii) is marked
    MANUAL (gp_trackB.py CV path). The memo's wording "objective-space overlap, not transferable BO value" is used.

## Numbers NOT printed / discrepancies found (disclosed)

1. **Arm B r1 "163 at pmax 10 of 12"** (plan AMENDMENT 2026-12-01, arm-B paragraph; prompt 73 §5 did not quote it): the
   design matrix gives **9 of 12** (rows 2, 10, 11 have u_163 = 0). The deck prints nothing for this count on slide 9
   (the verbatim amendment in Appendix C still carries "10 of 12"); the assertion log records the discrepancy.
2. The artifact v9 §5 method table (prompt 73 §1) was not located in the repo; backup B0 uses the in-repo copy of the same
   comparison (`RTS_RULE_SELECTION.md` §4, 8 of its 10 rows, each quoted and asserted).
3. The landing window and "first A run landed 21:55 EST" come from prompt 73 §7 (CRC qstat), not from a repo file.
4. The "random-vertex band B 0.39–0.62" of §7 item 1 is printed as 0.40–0.63 (the csv values; see item 1 above).
5. Slide 3's rule-v2 lines are 67's committed equation PNGs (byte copies); the BO lines and the RTS lines are new PNGs
   with tonight's symbols (q = 12, one lane, cap 4, R per track, C2 ≤ 7 / C3 ≥ 4).

## Deviations from prompt 73 §6 (disclosed)

1. The 11-slide main deck follows §6 item 8 exactly; the clustermap + drop-one bars sit on slide 5 (agreement / threshold)
   rather than a backup, because §6 item 4 asks that slide to show the one threshold.
2. Appendix A takes three slides (19 commits at 13 pt); Appendix C takes five (the amendment verbatim at 13 pt).
3. Every "recommendation" on slide 11 is the strategy session's, marked as such in the header and the notes.
