# pi_ab_1201 — A-vs-B selection deck for the 1-on-1 (prompt 73 v1.2: arm B round 1 landed, A pending; 2026-12-01)

> **Current deck: `ercot_ab_selection.pptx` (33 slides), built with `--results A=pending,B=landed` at data state
> `ercot/tx123` @ c464859.** v1.2 = arm B's round 1 landed (COLLECTED af914e2 22:20 EST; graded + r2 proposed under
> HOLD_FOR_KAY c464859 22:22 EST) and is read into slide 2, slide 8 (predicted → observed, z), slide 9, decision row (2) and
> the two new backups B8; arm A is pending at this data state (no `extracts/methods_E_qnehvi_s0_r1`). v1.1 = the
> post-build review round (see below). `--results` is per arm; `landed` for an arm is accepted only if
> `extracts/<wave>/COLLECTED` and a graded r1 ledger entry exist for THAT arm (`A=landed` is refused until the arm-A
> content is written, v1.3).

## v1.2 — arm B round 1 landed (sources: `analysis/methods_E/qnehvi_B/s0/{ledger.json, round_records.json, ROUND_LOG.md, HOLD_FOR_KAY_r2.md}`, `waves/methods_E_qnehviB_s0_r1/predictions.csv`, `extracts/methods_E_qnehviB_s0_r1/wallclock.csv`, `waves/methods_E_qnehviB_s0_r2/`)

Observed values = the round record's `realized` block (the collected pool rows); z = (observed − predicted) / predicted sd
from `predictions.csv`; per-objective rms z, mean z, cov95 and n|z| > 3 are recomputed and asserted equal to the ledger's
calibration block (E1 0.99 / −0.30 / 11 / 0; R4 1.48 / +0.75 / 10 / 1; N4 1.90 / +0.90 / 7 / 1 → C2 REVIEW on N4 at the
q = 12 gate ≤ 7; C3 not reached; no guardrail flags, no HALT). Realized HV gain 5.91e12 = 6.33 τ_res = 78 % of the
predicted 7.54e12. New bests: E1 row 6 $8,094.5M ($13M below the start ideal $8,107.63M); N4 row 8 3,523 line-h (254 h
below the start ideal 3,777); no new R4 best. Landing: tasks started 17:08 EST, 4.62–4.91 h each, last ended 22:02 EST
(wallclock.csv); "landed 22:20 EST" = git %ci of the COLLECTED bot commit af914e2. r2: 12 designs on the n = 60 refit
(proposed 03:22:22 UTC = 22:22 EST; qNEHVI 41.7 s; N4 fit noise 0.49 → 0.87 σ_c), HELD by `HOLD_FOR_KAY_r2.md` + the wave
marker (B8 2/2). Decision row (2) against the rule: (i) N4 7/12 FAIL (live C2 fired), E1 11/12 and R4 10/12 pass; (ii) 0.78
PASS; (iii) manual, not run → B stays HOLD_FOR_KAY; A pending. The BO reviewer's reading and CONTINUE recommendation
("BO review of arm B r1, 11-30", a strategy-session message, not a file) are quoted in the notes of slides 8, 10 and B8
and on the decision page marked as the reviewer's; its checkable numbers are recomputed at build and logged beside the
reviewer's values in `ASSERTIONS.md` — one differs: the R4 rms z over the ten rows other than 4 and 6 is **0.96** by the
files (the reviewer wrote 0.95); the slide prints 0.96. Not printed (no file): the strategy poll's "arm A: 6 of 12 landed
at 22:30 EST".

## v1.3 — prepared, not yet built on this branch (build after the strategy session confirms arm A landed; rebase onto tx123 ≥ f9e1756)

tx123 f9e1756 = prompt 74 "criterion (iv) CV at n = 60 for arm B" (`analysis/rts_rule_E/cv6_n60_B.{csv,md}`, `cv6_n60_B_points.csv`,
`figs/fig_cv6_n60_B.png`). The scripts already read those files when present (guarded; absent at this branch's data state
c464859, so the v1.2 deck is unchanged except the slide-8 title "Round 1 is running on arm A and landed on arm B"): backup
B9 "Criterion (iv) at n = 60" (table + figure), decision row (2)(iii) "RUN (prompt 74): R4 house FAIL (0.878 / 1.21), N4 v2
FAIL (0.898 / 1.22) → B's r2 stays HOLD_FOR_KAY; the BO reviewer's CONTINUE was conditional on (iv) and does not hold",
the slide-2 chip and slide-8 B line "(iv) at n = 60: FAIL for R4 and N4", and the slide-9 clause "a tighter lengthscale prior
does not recover coverage; the r1 region (274 = pmax, 140 = 0) is thinly covered by the Sobol starts". The landed-round
facts and backups are generic per arm: when arm A's `extracts/…/COLLECTED` + graded r1 entry exist, `--results
A=landed,B=landed` gives arm A the predicted → observed rows on slide 8, its calibration line, and backup B10 (two slides),
and the slide-8 title becomes "Round 1 landed on both arms". Dry-tested against f9e1756 in a detached scratch worktree
(34 slides, 414 assertions, validator PASS); the md's "run_index 1 has z about −3.5 in every partition" reads −2.8 to −4.6
(mean −3.5) in `cv6_n60_B_points.csv`, which is what B9 prints.

## v1.3 — both arms landed; criterion (iv) at n = 60 for B (data state tx123 @ 7d45cf3)

> **Current deck: `ercot_ab_selection_v1_3.pptx` (36 slides; sidecars `OUTLINE_v1_3.md`, `SLIDE_TEXT_v1_3.md`,
> `FIGURES_USED_v1_3.md`, `ASSERTIONS_v1_3.md`), built with `--results A=landed,B=landed --out ercot_ab_selection_v1_3.pptx`
> after rebasing onto tx123 7d45cf3.** `ercot_ab_selection.pptx` and its unsuffixed sidecars are the frozen v1.2 (the script
> refuses to overwrite them once arm A is landed).

Arm A round 1 (sources: `analysis/methods_E/qnehvi/s0/{ledger.json, round_records.json, ROUND_LOG.md, HOLD_FOR_KAY_r2.md}`,
`waves/methods_E_qnehvi_s0_r1/predictions.csv`, `extracts/methods_E_qnehvi_s0_r1/wallclock.csv`, `waves/methods_E_qnehvi_s0_r2/`):
12/12 runs, no violations / suspects, R3 / N3 / N1_off false (max dN1_off 223 h vs 462.7); HV 1.0092e14 → 1.4659e14 (n = 60),
gain 4.567e13 = 102.07 τ_res = **103 % of the r1-table predicted 4.41e13 = 98.7 τ_res** (the strategy session's correction:
the 72 BO review quoted 98.7 as the predicted gain); calibration V1 9/12, rms z 1.71, mean z +1.03 (file 1.035; the note
said +1.04), two |z| > 3 (rows 1 and 11, +3.16 / +3.13 — both 163+270 designs with 274 = 0; observed curtailment above
the prediction); E1 10/12, 1.49, −0.23 (row 7 +2.65, row 4 −2.28); C2 / C3 not fired. New bests: V1 row 7 1.3247 TWh (−0.084
TWh vs the start best 1.4091); E1 row 11 $8,082.1M (−$25.5M vs 8,107.6; $12.4M below arm B's r1 best 8,094.5). r2 proposed
on the n = 60 refit (LOO rms z V1 0.69 / E1 1.04; noise V1 17.4k → 19.4k MWh, E1 191k → 226k $) and HELD; 0 cross-arm
duplicates. Posterior-mean incumbent front after r1: 14 designs = all 12 r1 designs + n0_E:14 + n0_E:37 (r1 row 7, the new best V1, is
its first row; an earlier build mis-parsed the table as 13 / 11, corrected in the v1.3 fix commit). **Where the files
differ from the strategy note (file values printed):** the K1+K2 knee moved from n0_E:17 to r1 row 4 = 163+270+274 at pmax (1,511 MW; V1 **2.057** TWh,
note 2.055; E1 $8,110.6M); landing: tasks 16:15 EST → last (slow group) 02:47 EST (07:47Z), COLLECTED bot commit bee81ff
**03:06 EST** (08:06Z), graded + r2 proposed 7d45cf3 **05:01 EST** (10:01Z) — the note's "COLLECTED 10:00Z" is the grading
time. Slide-2 status line therefore reads "A landed 03:06 + graded 05:01 EST; B landed 22:20 + graded 22:22 EST; both r2 HELD".

Prompt 74 (criterion (iv) at n = 60 for arm B; `analysis/rts_rule_E/cv6_n60_B.{csv,md}`, `_points.csv`, `figs/fig_cv6_n60_B.png`):
no committed definition passes — R4 house 0.878 / 1.21 FAIL, N4 v2 0.898 / 1.22 FAIL, E1 v2 control 0.890 / 1.24 FAIL (fold
geometry explains part), N4 tighter-prior diagnostic 0.900 / 1.20 on the bar (540 vs 539 of 600; not a commit candidate);
N4 covers 0.965 of the n0 held-out points vs 0.633 of the r1 points (rms z 1.99, max |z| 4.59), R4 r1 0.792; r1 run_index 1
z −2.8 to −4.6 over the 10 partitions (mean −3.5; the md says "about −3.5 in every partition"); N4 lengthscales 4.54 → 3.63 u
geomean (site 140 7.43 → 5.32), noise 5.1 → 9.1 line-h. Deck: backup B9 (table + figure); decision row (2)(iii) "RUN (prompt
74): FAIL → B's r2 stays HELD; the BO reviewer's CONTINUE was conditional on (iv) and does not hold"; slide-2 chip,
slide-8 B line, slide-9 clause.

Also on the deck, cited as a strategy-session computation and **not a repo file**: the pooled cross-grade of the 24 r1 runs
("pool_row on extracts, 12-01"): non-dominated A 10 / B 8 under (V1, E1), 10 / 10 under (E1, R4, N4) and (V1, E1, R4); B8 holds
the lowest V1 of all 24 (1.2936 TWh) — slide 8, decision row (3), slide 7. Structure: slide 8 "Round 1 landed on both arms"
with both arms' predicted → observed rows; backups B8 (arm B, 2 slides), B9 (criterion (iv)), B10 (arm A, 2 slides); the
landed-round facts are generic per arm (`landed_facts(t)`), the arm-specific numbers above are asserted.

## v1.1 (superseded header kept for the record)

> Both arms' round 1 were RUNNING on CRC at the v1.1 build (arrays 1845252 / 1845459; SUBMITTED markers committed
> 16:15 / 17:07 EST 11-30).

Two selection methods read the same 48 n0_E runs: rule v2 (track A = V1 · E1, M = 2) and the RTS-GMLC criteria
(track B = E1 · R4 · N4, M = 3, PROVISIONAL; co-equal B′ = V1 · E1 · R4). The deck compares the vectors, the GPs,
the emulator BO and the first real round, and ends on one decision page. 10 main slides (title · answer · track-B walk ·
agreement/threshold · where they disagree · GPs · submitted-before-ratification · real round · what this cannot show ·
decision page), a Backup divider, B0a / B0b / B0–B7, Appendices A (3 slides), B, C (the plan amendment verbatim,
5 slides), D. "Track" = an objective vector and its GPs; "arm" = the BO lane that runs on CRC. Pattern = `analysis/pi_overnight_1124/` (prompt 67). Zero simulation; no PCM, no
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

Data state at build: `ercot/tx123` @ c98e8e1 = this worktree's base; `ab_facts.py` asserts that every source file in
the worktree equals c98e8e1 (`git diff --name-only`, `pi_ab_1201/` excluded). In this data state both ledgers hold only
the round-0 entry, `SUBMITTED` markers are present and there is no `COLLECTED`. **At the time of the v1.1 build the live
tx123 tip had moved to c464859** (af914e2: `methods_E_qnehviB_s0_r1` extracts + COLLECTED; c464859: arm B r1 graded,
r2 proposed under HOLD_FOR_KAY). The facts script records that as a Warning in `ASSERTIONS.md` and the title slide says
so; this deck is the pre-landing build ("results PENDING"). The landed-results rebuild is v1.2 (rebase the worktree onto
tx123, add the graded-round content for arm B — HV gain, calibration, flags, the r2 proposal — and a per-arm results
mode; arm A was still pending at c464859).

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

## v1.1 review round (post-build fact-check, PI persona, consistency QA → FIX THEN SHIP; all items applied)

Structure: the math slide and the emulator overlap check are demoted to backups B0a / B0b; a new main slide 7 "Round 1 was
submitted before ratification; here is what is sunk and what you decide" sits after the GP slide; the real-round slide (8)
shows only the look-first rows (A 11 / 10 / 5 / 1 / 6 / 4; B 2 / 8 / 9 / 3 / 12) with the authority clause as its first line
and a pointer to backup B6, which now holds the two full 12-row tables; the CRC submission record is B7. Main deck =
10 slides (title + 9 content; the review's "11" counted before the two demotions and the one addition). Slide 2: predicted
gain as % of HV_0 (the τ_res numbers moved to B6), the "submitted before ratification … still land as data" line,
"D1–D11 = the eleven overnight plan decisions (Appendix C)". Decision page: five rows labelled (1)–(5) — (1) merges the
executed D-items (D4 "as applied to r1") with the still-open ones (D4 rule for r2, D10 release, D5 reading); (2) "Continue
an arm", (ii) marked "(strategy's proposal)", (iii) the R4 refit rule with the pre-registered Q² < 0.5 collapse to (E1, N4)
and HOLD_FOR_KAY on a criterion-(iv) fail, MANUAL; new (5) r2 budget (A only / A + B / A + B′; B′ init = 12 runs,
252–535 core-h; "CRC allocation remaining: not in files" — no repo or admin file states it); header "recommendation
(Kay's proposal, not the files')". GP slide: the R4 "≈ 1.25 σ_c RMSE, IDR ≈ 1.24 B_j" bullet; V1 house CV rms z printed
0.698; "criteria (ii) · (iii) · (iv)" header; "criterion (iv)" is the one term on every slide. Terminology: "track" =
objective vector + GPs, "arm" = the BO lane (titles, decision row 2, B3 "two arms"). "2–1 vote" → "three reviewer
readings: 2 accept with notes, 1 reject → B′" everywhere.

Facts: A row 9 ΣMW printed from `design_matrix.csv` `pem_mw` (1,286.52 → 1,287; no double rounding); the look-first
wording ("the no-110 vertices whose E1 is predicted $8.8–22.8M below the lowest observed", row 1 "near-corner, 110 at
23.8 MW"); slide 4 caption "no pair reaches 0.96 on min(r_P, r_S) (max 0.957)"; B0 prints Mantel p 0.0253 (pool csv) where
the §4 text rounds to 0.025; Appendix D's 71 line marked "(pre-§7 wording; see the overlap-check backup B0b)"; "SUBMITTED
markers committed 16:15 / 17:07 EST (qsub in the same minute)" on slides 2, 7, 8, B7; B7 "first A run landed ≈ 20:55 EST
(≈ 4 h 40 min after the 16:15 start; strategy-session poll)" — computed at build as the bot commit time + 4 h 40 min
(prompt 73 §7 now carries that wording; the earlier 21:55 was a UTC/EST slip; `external_snippets.json` re-frozen); the arm-B
date-label inconsistency (plan "local, 2026-12-01" vs proposed_at 2026-11-30 22:00:08Z / cce8a92 17:01 −0500) on B7 and in
the Appendix C notes; the init-time LOO rms z quoted by the plan (V1 0.65 / R4 0.99, `round_records.json`) vs the committed
csv printed on slide 6 (0.67 / 1.01) in the Appendix C notes; the Pareto-count footnote on slides 3 and 5 (observed y:
A 9 / B 21 / B′ 16; emulator-truth f: 9 / 20 / 17); B3 title "HV per PCM run is flat over q = 4–16 at 48 new runs
(|Δ| ≤ 0.0034); one round reaches more with bigger q (0.872 → 0.974)" (the review wrote "Δ ≤ 0.003"; the csv's largest
paired |Δ| over both truths is 0.0034, as `BATCH_SIZE_E.md` states, so that value is printed).

Figures: B1 shows `fig_B_knee.png` cropped to its K2 panel at 6 in wide; B2 shows `fig_trackB_cv6.png` with the clipped
suptitle cropped off and drops the unreadable uncertainty strip (its numbers are in the text); the drop-one and RMSE / range
columns on slides 3 and 6 were widened; every footer is ≤ 126 characters (one 9-pt line). The phrase "per track" survives
only inside quoted csv section names (notes) and the verbatim amendment (Appendix C).

## Deviations from prompt 73 §6 (disclosed)

1. The 11-slide main deck follows §6 item 8 exactly; the clustermap + drop-one bars sit on slide 5 (agreement / threshold)
   rather than a backup, because §6 item 4 asks that slide to show the one threshold.
2. Appendix A takes three slides (19 commits at 13 pt); Appendix C takes five (the amendment verbatim at 13 pt).
3. Every "recommendation" on slide 11 is the strategy session's, marked as such in the header and the notes.
