"""Build the A-vs-B selection deck (prompt 73 v1.1: §6 storyboard, §7 fact-check, and the post-build review round).

Run:  /opt/anaconda3/bin/python make_ab_deck.py --results pending   (tonight; `landed` refuses unless
      extracts/<wave>/COLLECTED and a graded r1 ledger entry exist for both arms)
Out:  ercot_ab_selection.pptx, OUTLINE.md, SLIDE_TEXT.md, FIGURES_USED.md, ASSERTIONS.md, external_snippets.json

Every quoted number is read from its source file at build time by ab_facts.py (F) and asserted there; this script
only formats F's values. Body text follows ASD-STE100 style; fonts >= 13 pt on every slide (footers 9 pt, figure
captions 10 pt as deck 67). Each slide carries a source line (footer + speaker notes). A leftover fill-in marker is
refused (grep). Terms: "track" = an objective vector and its GPs; "arm" = the BO lane that runs on CRC.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
_ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
_ap.add_argument("--results", required=True, help="per arm, e.g. A=pending,B=landed (one word applies to both arms)")
_ap.add_argument("--out", default="ercot_ab_selection.pptx")
ARGS = _ap.parse_args()
sys.path.insert(0, str(HERE))

from lxml import etree  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN  # noqa: E402
from pptx.oxml.ns import qn  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402

import deck_lib as L  # noqa: E402
import ab_facts as F  # noqa: E402
import make_ab_figs as MF  # noqa: E402
from deck_lib import (ACCENT, ACCENT2, INK, MUTED, WARN, card, content_slide, figure, new_deck,  # noqa: E402
                      notes, section_slide, table, text_box)

RES = F.check_results_mode(ARGS.results)
assert RES["B"] == "landed" and F.BL is not None, "v1.2+ builds need arm B landed"
if RES["A"] == "landed" and ARGS.out == "ercot_ab_selection.pptx":
    raise SystemExit("ercot_ab_selection.pptx is the frozen v1.2 deck (arm B landed only); use --out ercot_ab_selection_v1_3.pptx")
SUF = Path(ARGS.out).stem.replace("ercot_ab_selection", "")      # "" for v1.2, "_v1_3" for v1.3: sidecars get the same suffix
RES_LABEL = f"B {RES['B'].upper()} · A {RES['A'].upper()}"
REV = ('BO review of arm B r1 (11-30; the reviewer\'s reading, not a file): "N4\'s miss is a mean-shift from over-smoothness, not band width: the v2 fit\'s lengthscales of '
       '5.3–7.4 u on sites 110/140/146/163 make the GP treat those sites as near-irrelevant and extrapolate the interior trend with small sd into the u_110 = 0 corner that the '
       'Sobol starts never sampled (2/48 starts with u_110, u_140 < 0.2); the five u_110 = 0 rows average z +1.9, the six u_110 = 1 rows ≈ 0, and the largest |z| sit on the '
       'smallest sd — over-confidence, not noise (no replicates; §A.3 mechanism excluded). R4\'s miss is two rows (4, 6; +327 on/offs at the lowest-MW design, 996 MW); the other '
       'ten have rms z 0.95. The search worked (gain 0.78 of predicted; new bests E1 and N4 ×3; all 12 r1 designs enter the r2 non-dominated set); the n = 60 refit absorbed the '
       'shift as noise (N4 noise 0.49 → 0.87 σ_c), not as mean structure. Recommendation: CONTINUE to r2 with C2 recorded, after running criterion (iv) CV at n = 60 for R4 and '
       'N4 (manual, minutes); r2 gate: N4 ≥ 10/12 in band and |z_N4| < 2 on r2 rows 3/4; a second N4 ≤ 7/12, or R4 CV rms z > 1.3 with coverage < 0.85, → STOP before r3 for a '
       'refit with tighter lengthscale priors or a 110 × 270 interaction term." The checkable numbers (mean z +1.9 over the five u_110 = 0 rows, ≈ 0 over the six u_110 = 1 rows, '
       '+327 on/offs at 996 MW, rms z over the other ten R4 rows, lengthscales 5.3–7.4 u, r1 designs in the r2 non-dominated set, 2 of 48 starts) are recomputed at build and '
       'logged beside the reviewer\'s values in ASSERTIONS.md (the file value is what the slides print).')
for src in (HERE / "make_ab_deck.py", HERE / "ab_facts.py", HERE / "make_ab_figs.py"):
    if "[FILL" + "]" in src.read_text():
        raise SystemExit(f"{src.name} still contains a fill-in marker")

FIGS = HERE / "figs"
DATE = "2026-12-01"
SRC_LINES: dict[int, str] = {}
GREEN = RGBColor(0x2E, 0x7D, 0x32)
AMBER = RGBColor(0xB2, 0x6A, 0x00)
n = 0


def nxt():
    global n
    n += 1
    return n


def slide(heading, src, amend=None):
    k = nxt()
    foot = f"Source: {src}" + (f" · plan {amend}" if amend else "")
    assert len(foot) <= 130, (len(foot), foot)   # one 9-pt footer line in the 8.3-in box (the wrapped v1 footers were >= 140)
    SRC_LINES[k] = foot
    s = content_slide(prs, heading, k, foot)
    tsize = 22 if len(heading) <= 90 else (20 if len(heading) <= 125 else 18)
    for r_ in s.shapes.title.text_frame.paragraphs[0].runs:
        r_.font.size = Pt(tsize)
    return s, k


def bullets(s, x, y, w, h, items, size=13, space_after=5):
    return text_box(s, x, y, w, h, items, size=size, bullets=True, space_after=space_after)


def chip(s, x, y, w, h, text, fill, size=13):
    card(s, x, y, w, h, fill=fill)
    text_box(s, x, y, w, h, text, size=size, bold=True, color=L.WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def eq(s, path, x, y, scale_in_per_px):
    from PIL import Image
    with Image.open(path) as im:
        w, h = im.size
    s.shapes.add_picture(str(path), x, y, int(Inches(w * scale_in_per_px)), int(Inches(h * scale_in_per_px)))
    L.FIGURES_USED.append((n, str(path)))
    return h * scale_in_per_px


def MINUS(v, d):
    return f"{v:.{d}f}".replace("-", "−")


def ustr(u):
    return " ".join("1" if v >= 1 - 1e-9 else ("0" if v <= 1e-9 else f"{v:.2f}".lstrip("0")) for v in u)


# --------------------------------------------------------------- real sub/superscripts (pi_objectives scripts_pass)
_TOK = re.compile(r"(?<![A-Za-z_])(B|σ|τ|η²|M|ρ|s|u|r|GP|Q²|Δ|HV|R|f|S|n|r|τ_b)(_(?:i|j|c|exact|res|old|285|het|T|raw|res|P|S|b|loc|LOO|full|0|rule|RTS|A|B))(?![A-Za-z0-9′])")


def _split_run(r):
    t_el = r.find(qn("a:t"))
    if t_el is None or not t_el.text or not _TOK.search(t_el.text):
        return
    text = t_el.text
    parts, pos = [], 0
    for m in _TOK.finditer(text):
        parts.append((text[pos:m.start()] + m.group(1), 0))
        parts.append((m.group(2)[1:], -25000))
        pos = m.end()
    parts.append((text[pos:], 0))
    parent = r.getparent()
    idx = parent.index(r)
    for k_, (txt, base) in enumerate([p_ for p_ in parts if p_[0]]):
        nr = etree.fromstring(etree.tostring(r))
        nr.find(qn("a:t")).text = txt
        if base:
            nr.find(qn("a:rPr")).set("baseline", str(base))
        parent.insert(idx + k_, nr)
    parent.remove(r)


def scripts_pass(prs_):
    for sl in prs_.slides:
        for sh in sl.shapes:
            frames = []
            if sh.has_text_frame and not sh.text_frame.text.startswith("Source: "):
                frames.append(sh.text_frame)
            if sh.has_table:
                frames += [c.text_frame for row in sh.table.rows for c in row.cells]
            for tf in frames:
                for r in list(tf._txBody.iter(qn("a:r"))):
                    _split_run(r)


MF.copy_figs(); MF.crops(); MF.equations()
prs = new_deck()
SL = {"answer": 2, "walk": 3, "agree": 4, "disagree": 5, "gp": 6, "sunk": 7, "round": 8, "cannot": 9, "decision": 10,
      "math": 12, "overlap": 13, "B0": 14, "B1": 15, "B2": 16, "B3": 17, "B4": 18, "B5": 19, "B6": 20, "B7": 21, "B8a": 22, "B8b": 23}
if F.CV60 is not None:
    SL["B9"] = 24
A_STR = "A = (V1, E1), M = 2"; B_STR = "B = (E1, R4, N4), M = 3"; BP_STR = "B′ = (V1, E1, R4), M = 3"
g = F.GPROW
hv = lambda t: f"{F.HVR4[t][0]:.3f}–{F.HVR4[t][1]:.3f}"  # noqa: E731
VOTE = "three reviewer readings: 2 accept with notes, 1 reject → B′"
SUBMIT = f"SUBMITTED markers committed {F.SUBMIT_TIME['A'].split(' EST')[0]} / {F.SUBMIT_TIME['B'].split(' EST')[0]} EST 11-30 (qsub in the same minute)"
SUNK = f"{F.COREH2[0]:.0f}–{F.COREH2[1]:,.0f} core-h"
PARETO_NOTE = (f"Fronts of the 48: observed y A {F.PARETO['A']} / B {F.PARETO['B']} / B′ {F.PARETO['Balt']} (trackAB.csv); "
               f"emulator-truth f {F.PARETO_EMU['A']} / {F.PARETO_EMU['B']} / {F.PARETO_EMU['Balt']} (compare_AB.csv).")

# =============================================================================
# 1. Title
# =============================================================================
k = nxt()
s = section_slide(prs, f"ERCOT TX-123BT · TWO SELECTION METHODS, ONE DATASET · 1-ON-1 · {DATE}",
                  "Two selection methods, one dataset: what changes downstream",
                  f"rule v2 (track {A_STR}) vs RTS-GMLC criteria (track {B_STR}, PROVISIONAL) → GPs → emulator BO → the first real round "
                  f"(two arms, q = {F.Q} each; results: {RES_LABEL})\n"
                  f"Kay Lu · data state ercot/tx123 @ {F.TX123} · every number read from its source file at build"
                  + "\n" + " ".join(f"Arm {t} round 1 landed {L['collected_est']} EST (COLLECTED commit) and was graded {L['graded_est']} EST; r2 proposed and HELD."
                                  for t, L in (("A", F.AL), ("B", F.BL)) if L is not None) + ("" if F.AL is not None else " Arm A pending at this data state.")
                  + (f" At build the tx123 tip was {F.TX123_TIP}, past this data state: rebuild." if F.TX123_TIP != F.TX123 else ""), n=k)
for sh in s.shapes:
    if sh.has_text_frame and sh.text_frame.text.startswith("Two selection"):
        for r_ in sh.text_frame.paragraphs[0].runs:
            r_.font.size = Pt(34)
    elif sh.has_text_frame and sh.text_frame.text.startswith("rule v2"):
        sh.top = Inches(3.75)
        for p_ in sh.text_frame.paragraphs:
            for r_ in p_.runs:
                r_.font.size = Pt(14)
SRC_LINES[k] = "Source: design_space_E_2026-11-24.json, rts_criteria_E_decision.json, arms_E.json; git rev-parse ercot/tx123"
L.footer(s, SRC_LINES[k])
notes(s, SRC_LINES[k] + ". Say: the same 48 Sobol runs were read by two selection methods. One is ours (rule v2), one is "
         "the RTS-GMLC pattern. Both give a vector (a track), a GP set and a BO arm; both arms are running their first real PCM round "
         "on CRC since 16:15 / 17:07 EST. Results are pending; this deck is rebuilt when they land. 'Track' = objective vector + GPs; "
         "'arm' = the BO lane that runs.")

# =============================================================================
# 2. ANSWER
# =============================================================================
s, k = slide("Both methods pick E1 and split on one hairline threshold; both first real rounds landed and graded, and today's decisions are "
             "the ratifications, the r2 releases and the r2 rule" if F.AL is not None else
             "Both methods pick E1 and split on one hairline threshold; the two first real rounds are running, and today's decisions are the ratifications and the r2 rule",
             "rts_criteria_E_decision.json; gp_trackB_summary.csv; compare_AB_cross.csv; SUBMITTED markers + git %ci")
rows2 = [
    ("VECTORS", ACCENT,
     f"Both methods pick E1. They split on V1–N4 r = {F.V1N4_R:.3f} vs the 0.96 bar (A seats V1; B seats N4) and on admitting "
     f"R4 (Q² {g[('R4', 'house')]['r2']:.2f}, FLAGGED). B is PROVISIONAL ({VOTE}); B′ = (V1, E1, R4) is co-equal."),
    ("GP QUALITY (LOO on 48)", ACCENT,
     f"V1 house {g[('V1', 'house')]['cov']}/48 (rms z {g[('V1', 'house')]['rmsz']:.2f}, RMSE {100 * g[('V1', 'house')]['rr']:.1f} % of range) · "
     f"E1 v2 {g[('E1', 'v2')]['cov']}/48 ({g[('E1', 'v2')]['rmsz']:.2f}, {100 * g[('E1', 'v2')]['rr']:.1f} %) · "
     f"N4 v2 {g[('N4', 'v2')]['cov']}/48 ({g[('N4', 'v2')]['rmsz']:.2f}, {100 * g[('N4', 'v2')]['rr']:.1f} %; CV cov {g[('N4', 'v2')]['cv']:.3f}) · "
     f"R4 house {g[('R4', 'house')]['cov']}/48 ({g[('R4', 'house')]['rmsz']:.2f}, {100 * g[('R4', 'house')]['rr']:.0f} %; CV cov "
     f"{g[('R4', 'house')]['cv']:.3f} / rms z {g[('R4', 'house')]['cvz']:.2f}) → R4 FLAGGED: no fit definition passes criterion (iv)."),
    ("EMULATOR CROSS-CHECK", ACCENT,
     f"A↔B shares ({F.SHARE[('A', 'B')]:.2f}, {F.SHARE[('B', 'A')]:.2f}) are inside the random-vertex band; B′ transfers more "
     f"({F.SHARE[('Balt', 'A')]:.2f} of A's gain) — overlap, not value (plug-in truths; references differ by M); real "
     "cross-grading of the 24 runs replaces this."),
    (("REAL ROUND 1 · BOTH LANDED" if F.AL is not None else "REAL ROUND 1 · B LANDED · A PENDING"), WARN,
     f"q = {F.Q} on both arms; {SUBMIT}. " + " ".join(
         f"{t} landed {L['collected_est']} EST (12/12 in {L['wall_h'][0]:.1f}–{L['wall_h'][1]:.1f} h): gain {L['gain_tau']:.{2 if t == 'B' else 0}f} τ_res = {100 * L['gain_frac']:.0f} % of predicted; in band "
         + " · ".join(f"{o} {L['CAL'][o]['cov95']}/12" for o in L['objs']) + (f" → C2 REVIEW on {', '.join(L['C2_on'])}" if L['C2_on'] else "; no C2") + "; r2 proposed, HELD."
         for t, L in (("B", F.BL), ("A", F.AL)) if L is not None)
     + (" A pending." if F.AL is None else "") + (" Criterion (iv) at n = 60: FAIL for R4 and N4 (prompt 74, B9)." if F.CV60 is not None else "")
     + f" The {F.TASKS2} runs were submitted on Kay's instruction under the per-night grant before PI ratification; they land as data either way (sunk {SUNK})."),
]
y = 1.12
for lab, col, txt in rows2:
    hh = 1.05 if lab.startswith("GP") else (1.5 if lab.startswith("REAL") else 0.85)
    chip(s, Inches(0.45), Inches(y + 0.05), Inches(2.0), Inches(hh - 0.1), lab, col, size=13)
    text_box(s, Inches(2.6), Inches(y), Inches(10.35), Inches(hh), txt, size=14, anchor=MSO_ANCHOR.MIDDLE)
    y += hh + 0.04
card(s, Inches(0.35), Inches(y + 0.05), Inches(12.65), Inches(1.0), fill=L.HEADER_BG)
text_box(s, Inches(0.45), Inches(y + 0.05), Inches(12.45), Inches(1.0), [
    (f"Decisions today (slide {SL['decision']}):", {"bold": True, "color": ACCENT}),
    f"(1) ratify E-D7 = {F.ED7} + D1–D11 and settle the open D-items · (2) the r2 continue rule per arm · (3) the real cross-grade of the "
    f"{F.TASKS2} runs · (4) V1 vs N4, M = 2 vs M = 3 vs B′ — after r1 grades · (5) the r2 budget (A only / A + B / A + B′). "
    "D1–D11 = the eleven overnight plan decisions (Appendix C)."
    + (f" Status: A landed {F.AL['collected_est']} + graded {F.AL['graded_est']} EST; B landed {F.BL['collected_est']} + graded {F.BL['graded_est']} EST; both r2 HELD for Kay." if F.AL is not None else ""),
], size=14, anchor=MSO_ANCHOR.MIDDLE)
notes(s, SRC_LINES[k] + f". Vectors: rts_criteria_E_decision.json (objectives, alternative_coequal, adjudication_number '{F.ADJ}'); "
         "the three readings: RTS_RULE_SELECTION.md §3 (statistics ACCEPT WITH NOTES · audience ACCEPT WITH NOTES · power systems REJECT → B′). "
         "GP row: gp_trackB_summary.csv (loo_cov95, loo_rms_z, loo_rmse_over_range, loo_r2, cv6_cov95, cv6_rms_z, rule_iv_pass). "
         "Cross-check: compare_AB_cross.csv shares and the random-vertex min / max rows (prompt 73 §7 item 1 wording). Real round: "
         "waves/<wave>/SUBMITTED (array JIDs); times = git %ci of the bot commits dbc0858 / 7bfd551 (the qsub ran in the same minute: admin "
         "PROGRESS 'all started 16:15:41'); predicted gain as % of HV_0 from r1_table_E.py --json (run at build) over the ledger HV_0; "
         "landing window 21:30–05:00 EST = prompt 73 §7 item 3 (CRC qstat; not a repo file); sunk core-h: batch_size_E_queue.csv.")

# =============================================================================
# 3. Track B walk (with the dissent)
# =============================================================================
s, k = slide(f"The RTS criteria read the same 48 runs as B = (E1, R4, N4): no pair clusters, V1 drops by drop-one (0 flips), "
             f"R4 is seated at Q² {F.Q2['R4']:.2f} — {VOTE}",
             "RTS_RULE_SELECTION.md §1–§3; rts_criteria_E_candidates.csv; rts_criteria_E_decision.json")
rows = [["candidate", "readable (Q², LOO RMSE)", "cluster: r_P / r_S / τ_b vs closest", "drop-one", "location Δ_loc (share of headroom)", "verdict"],
        ["E1 system cost", f"WELL-MODELLED ({F.Q2['E1']:.3f}, ${F.RMSE_B['E1'] / 1e6:.2f}M)", "R4: −0.74 / −0.76 / −0.58 DISTINCT", f"{F.FLIPS['E1']} flips",
         f"SENSITIVE (+{F.DLOC['E1']:.3f}, {100 * F.DLOC_SHARE['E1']:.0f} %)", "SEAT (both)"],
        ["V1 curtailment", f"WELL-MODELLED ({F.Q2['V1']:.3f}, {F.RMSE_B['V1'] / 1e3:.1f}k MWh)", f"N4: {F.V1N4_R:.3f} / 0.966 / 0.858 BORDERLINE", f"{F.FLIPS['V1']} flips",
         f"INSENSITIVE (+{F.DLOC['V1']:.3f}, {100 * F.DLOC_SHARE['V1']:.0f} % of {F.HEAD['V1']:.3f})", "CO-REPORT B · SEAT B′"],
        ["R1 load shed", "DEAD (0 on 48/48)", "—", "—", "—", "DROP (guardrail)"],
        ["R2 reserve shortfall", f"UNREADABLE ({F.Q2['R2']:.3f})", "—", "—", "TILT-ONLY", "DROP (guardrail)"],
        ["R4 thermal on/offs", f"READABLE ({F.Q2['R4']:.3f}, {F.RMSE_B['R4']:.0f}; range/RMSE {F.R4_RANGE_RMSE:.1f})", "N4: 0.76 / 0.77 / 0.59 DISTINCT", f"{F.FLIPS['R4']} flips",
         f"TILT-ONLY (+{F.DLOC['R4']:.3f}, {100 * F.DLOC_SHARE['R4']:.0f} %)", "SEAT (thin; both)"],
        ["N1 all-line congestion", f"WELL-MODELLED ({F.Q2['N1']:.3f}, {F.RMSE_B['N1']:.0f} line-h)", "N4: 0.956 / 0.950 / 0.821 BORDERLINE", f"{F.FLIPS['N1']} flip",
         f"TILT-ONLY ({MINUS(F.DLOC['N1'], 3)})", "CO-REPORT"],
        ["N4 L252 flowgate h", f"WELL-MODELLED ({F.Q2['N4']:.3f}, {F.RMSE_B['N4']:.1f} line-h)", f"V1: {F.V1N4_R:.3f} / 0.966 / 0.858 BORDERLINE", f"{F.FLIPS['N4']} flips",
         f"TILT-ONLY (+{F.DLOC['N4']:.3f}, {100 * F.DLOC_SHARE['N4']:.0f} % of {F.HEAD['N4']:.3f})", "SEAT B · CO-REPORT B′"]]
table(s, Inches(0.35), Inches(1.03), Inches(12.65), rows, col_widths=[1.6, 2.85, 2.8, 1.0, 2.55, 1.85], size=13, row_h=Inches(0.37))
F.text_has(F.P["rtsmd"], "R4: −0.742, −0.761, τ −0.577 → DISTINCT", "N4: 0.763, 0.774, τ 0.586 → DISTINCT",
           "N4: 0.956, 0.950, τ 0.821 → BORDERLINE", "V1: 0.957, 0.966, τ 0.858 → BORDERLINE")
text_box(s, Inches(0.45), Inches(4.88), Inches(12.4), Inches(0.75), [
    (f"PROVISIONAL: {B_STR} (Pareto fraction {F.PF['B']:.2f}, {F.PARETO['B']} of 48) · co-equal {BP_STR} ({F.PF['Balt']:.2f}, {F.PARETO['Balt']}) · "
     f"alternative (E1, N4), M = 2 ({F.PF['E1N4']:.2f}, {F.PARETO['E1N4']}) · track A: {F.PF['A']:.2f}, {F.PARETO['A']}. "
     f"Pre-registered collapse: M → 2 (E1, N4) if R4's Q² falls below 0.5 on the next wave. {PARETO_NOTE}", {"bold": True, "color": ACCENT, "size": 13}),
], size=13, space_after=0)
votes = [("ACCEPT WITH NOTES", GREEN, "statistics: every number reproduces; the R4 seat is defensible but 0.526 crosses the bar inside its own sampling spread; (V1, E1, R4) is an equally faithful reading."),
         ("ACCEPT WITH NOTES", GREEN, "audience: faithful item by item; the V1→N4 swap is a hairline judgment (0.957 vs 0.96) that the memo itself undercuts (4 of N4's 5 extra front points within its LOO RMSE)."),
         ("REJECT → B′", WARN, "power systems: R6 is bounded by 1 − Q²_T, so V1 and N4 cannot be SENSITIVE by construction; the E-D3 slate hides location; V1 (outcome) and N4 (the L252 mechanism) are the same physics on two ledgers.")]
y = 5.66
for lab, col, txt in votes:
    chip(s, Inches(0.45), Inches(y + 0.03), Inches(1.75), Inches(0.39), lab, col, size=13)
    text_box(s, Inches(2.3), Inches(y), Inches(10.65), Inches(0.45), txt, size=13, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    y += 0.46
F.text_has(F.P["rtsmd"], "R4 seat defensible but 0.526 crosses the bar inside its own sampling spread", "(V1, E1, R4) is an equally faithful reading",
           "the E-D3 slate (all six sites nonzero, near-equal relief/MW) hides location")
notes(s, SRC_LINES[k] + ". Table: rts_criteria_E_candidates.csv (q2, rmse, range_over_rmse, dropone_from_survivors_flipped, delta_loc, "
         "dloc_over_headroom, dloc_headroom, location, readable); cluster triples quoted from RTS_RULE_SELECTION.md §2 (asserted). "
         "Pareto: rts_criteria_E_decision.json + rts_criteria_E_trackAB.csv (observed y); the emulator-truth counts (compare_AB.csv "
         "pareto_fraction_48_starts_true_f × 48) differ by one point for B and B′. Votes: RTS_RULE_SELECTION.md §3 (verbatim; asserted).")

# =============================================================================
# 4. Agreement core / one threshold
# =============================================================================
s, k = slide(f"The two methods agree on E1 and differ on one third-decimal threshold: V1–N4 r = {F.V1N4_R:.3f} against a 0.96 bar "
             f"whose 90 % interval [0.931, 0.974] contains the bar",
             "fig_clustermap_n0E.png, fig_dropone_overlap.png (69); rts_criteria_E_candidates.csv; pool_pairs_v2.csv")
figure(s, FIGS / "fig_clustermap_n0E.png", Inches(0.3), Inches(1.1), Inches(4.6), Inches(4.65), k, show_path=False)
figure(s, FIGS / "fig_dropone_overlap.png", Inches(5.0), Inches(1.1), Inches(8.0), Inches(3.1), k, show_path=False)
bullets(s, Inches(5.05), Inches(4.2), Inches(7.95), Inches(2.8), [
    f"Agreement core: E1 — rule v2 IDR/B {F.IDRB['E1']:.1f} (family E MUST); RTS Q² {F.Q2['E1']:.3f}, SENSITIVE, {F.FLIPS['E1']} drop-one flips.",
    f"The split: rule v2 reads raw ρ(N4, V1) = {F.N4V1_RAW:.3f} ≥ 0.90 as REDUNDANT (composition gate failed, Mantel p {F.N4_MANTEL:.4f} > 0.01); "
    f"the RTS bar is 0.96 on min(r_P, r_S) = {F.V1N4_R:.3f}: BORDERLINE, not clustered. A single-threshold gate decides in the third decimal.",
    f"Drop-one then prefers N4: V1 flips {F.FLIPS['V1']} points with N4 present, N4 flips {F.FLIPS['N4']} — but 4 of those 5 lie within N4's LOO RMSE.",
    "The one domain reviewer rejected N4 → B′ = (V1, E1, R4): same physics on two ledgers; V1 is the outcome.",
    f"Slate artefact: all 48 rows have all six sites nonzero, so Δ_loc is a within-slate read with a 1 − Q²_T ceiling (V1 {F.HEAD['V1']:.3f}); "
    "screening_v3 (16 sites) grades V1 the most locational id.",
], size=13, space_after=4)
bullets(s, Inches(0.35), Inches(5.85), Inches(4.6), Inches(1.15), [
    (f"Clustermap: Pearson (top) / Spearman (bottom) on the 48 rows; no pair reaches 0.96 on min(r_P, r_S) (max {F.V1N4_R:.3f}). "
     "Bars: drop-one flips from the five-survivor set (red = adds nothing).", {"size": 13, "color": MUTED}),
], size=13)
notes(s, SRC_LINES[k] + ". Figures copied byte for byte from analysis/rts_rule_E/figs/ (69). Rule-v2 side: pool_pairs_v2.csv N4|V1 rho_raw, "
         "pool_ed1b_v2.csv mantel_p_resid, IDR_over_B; RTS side: rts_criteria_E_candidates.csv (max_min_r_to_other_readable = 0.957); '4 of 5 within "
         "N4's LOO RMSE', slate artefact and screening_v3 read: RTS_RULE_SELECTION.md §3 (asserted). 'The decision hinges on a third-decimal threshold' = "
         "prompt 73 §6 item 4 reading.")

# =============================================================================
# 5. Where they disagree
# =============================================================================
s, k = slide("Where the two methods disagree and why: five objectives, three verdicts that flip, and the one statistic behind each",
             "compare_AB_tables.md §3.1; pool_ed1b_v2.csv; pool_pairs_v2.csv; rts_criteria_E_candidates.csv; trackAB.csv")
rows = [["objective", "rule v2 (track A)", "RTS criteria (track B)", "the statistic that decided", "B′"],
        ["V1 curtailment", f"SEATED (OUTCOME, IDR/B {F.IDRB['V1']:.1f}, RESOLVED)", "CO-REPORTED (drop-one 0 flips with N4; INSENSITIVE within the slate)",
         f"RTS R5 / R6: 0 flips; Δ_loc +{F.DLOC['V1']:.3f} of a {F.HEAD['V1']:.3f} headroom (η²_T {F.ETA_V1:.3f} says the same; rule v2 does not demote for it)", "SEATED"],
        ["E1 system cost", f"SEATED (family E MUST, IDR/B {F.IDRB['E1']:.1f})", f"SEATED (Q² {F.Q2['E1']:.3f}, SENSITIVE, strongest trade-off E1–N4 −0.946)", "both: no disagreement", "SEATED"],
        ["R4 thermal on/offs", f"NOT SEATABLE (PROXY of E2 start-up cost; IDR/B {F.IDRB['R4']:.2f} < 3)", f"SEATED (READABLE Q² {F.Q2['R4']:.3f}; {F.FLIPS['R4']} flips; thin)",
         f"rule v2's noise bar: IDR is {F.IDRB['R4']:.2f} B_j (bar 3); RTS has no role table and no IDR/B bar", "SEATED"],
        ["N4 L252 flowgate hours", f"SUPPRESSED (REDUNDANT given V1, ρ {F.N4V1_RAW:.3f} ≥ 0.90; no ESCAPE, residual Mantel p {F.N4_MANTEL:.4f} > 0.01)",
         f"SEATED (min(r_P, r_S) {F.V1N4_R:.3f} < 0.96 BORDERLINE; {F.FLIPS['N4']} flips)", "the cluster bar: 0.90 on raw ρ with a residual escape (A) vs 0.96 with no residual test (B)", "CO-REPORTED"],
        ["N1 all-line congestion", "CO-REPORTED (PROXY, REDUNDANT, FLAGGED)", "CO-REPORTED (≤ 1 flip; NOT LOCATIONAL)", "both: no disagreement", "CO-REPORTED"]]
table(s, Inches(0.35), Inches(1.1), Inches(12.65), rows, col_widths=[1.5, 2.9, 3.0, 3.6, 1.65], size=13, row_h=Inches(0.72))
bullets(s, Inches(0.45), Inches(5.6), Inches(12.4), Inches(1.4), [
    f"Same data, same 48 runs. Rule v2 carries a noise ruler (B_j) and a residual test; the RTS criteria carry neither (RTS_RULE_SELECTION.md §5). "
    f"HV of the reference box: A {F.HVBOX['A']:.3f}, B {F.HVBOX['B']:.3f}, B′ {F.HVBOX['Balt']:.3f} — front size is inflation by M, not quality. {PARETO_NOTE}",
    "The next dataset is the real test of both operators: rule v2 is pre-registered unchanged; the RTS bars (0.5, 0.96, 0.86, ≤ 1 flip, 0.10) are now written down.",
], size=13, space_after=4)
F.text_has(F.P["cmpmd"], "B: SEATED (69 R2 WELL-MODELLED 0.936; R6 SENSITIVE; the one clean trade-off E1–N4 −0.946)")
F.text_has(F.P["ds"], "Rule v2 is pre-registered unchanged for the next dataset, which is its real test.")
notes(s, SRC_LINES[k] + ". Verdict strings: compare_AB_tables.md §3.1 and RTS_RULE_SELECTION.md §4 (asserted); numbers: pool_ed1b_v2.csv (IDR_over_B, "
         "mantel_p_resid, eta2_T), pool_pairs_v2.csv (N4|V1 rho_raw), rts_criteria_E_candidates.csv (q2, delta_loc, dloc_headroom, flips); fronts and HV: "
         "rts_criteria_E_trackAB.csv (pareto_count on observed y, hv_fraction_of_box; HV comparable only within one M); emulator-truth fronts: compare_AB.csv.")

# =============================================================================
# 6. GPs side by side
# =============================================================================
s, k = slide(f"Four committed GPs on the same 48 runs: V1, E1 and N4 pass the pre-registered commit rule; R4 fails criterion (iv) under "
             f"both fit definitions (CV coverage {g[('R4', 'house')]['cv']:.3f}, rms z {g[('R4', 'house')]['cvz']:.2f}) and is FLAGGED",
             "gp_trackB_summary.csv; committed_configs_trackB.json (commit rule); committed_configs.json; TRACK_B_GP_BO.md §1")
figure(s, FIGS / "fig_trackB_parity_loo_committed.png", Inches(0.3), Inches(1.0), Inches(12.7), Inches(2.2), k, show_path=False)
rows = [["objective (track)", "fit · arm", "LOO cov95", "rms z", "NLPD", "RMSE / range", "RMSE / σ_c", "CV6 cov · z", "criteria (ii) · (iii) · (iv)", "holdout (A)"],
        ["V1 (A, B′)", "house · rbf+std", f"{g[('V1', 'house')]['cov']}/48", f"{g[('V1', 'house')]['rmsz']:.2f}", f"{g[('V1', 'house')]['nlpd']:.3f}", f"{g[('V1', 'house')]['rr']:.3f}", f"{g[('V1', 'house')]['rsc']:.2f}",
         f"{g[('V1', 'house')]['cv']:.3f} · {g[('V1', 'house')]['cvz']:.3f}", "— · pass · fail (0.698 < 0.7)", f"{F.HOLD_A['V1'][0]}/48"],
        ["V1 fit v2 (rejected)", "v2 · rbf+std", f"{g[('V1', 'v2')]['cov']}/48", f"{g[('V1', 'v2')]['rmsz']:.2f}", f"{g[('V1', 'v2')]['nlpd']:.3f}", f"{g[('V1', 'v2')]['rr']:.3f}", f"{g[('V1', 'v2')]['rsc']:.2f}",
         f"{g[('V1', 'v2')]['cv']:.3f} · {g[('V1', 'v2')]['cvz']:.2f}", "pass · pass · FAIL", f"{F.HOLD_V1_V2}/48 (retired)"],
        ["E1 (A, B, B′)", "v2 · m52+std", f"{g[('E1', 'v2')]['cov']}/48", f"{g[('E1', 'v2')]['rmsz']:.2f}", f"{g[('E1', 'v2')]['nlpd']:.3f}", f"{g[('E1', 'v2')]['rr']:.3f}", f"{g[('E1', 'v2')]['rsc']:.2f}",
         f"{g[('E1', 'v2')]['cv']:.3f} · {g[('E1', 'v2')]['cvz']:.2f}", "pass · pass · pass", f"{F.HOLD_A['E1'][0]}/48"],
        ["R4 (B, B′)", "house · m52+std", f"{g[('R4', 'house')]['cov']}/48", f"{g[('R4', 'house')]['rmsz']:.2f}", f"{g[('R4', 'house')]['nlpd']:.3f}", f"{g[('R4', 'house')]['rr']:.3f}", f"{g[('R4', 'house')]['rsc']:.2f}",
         f"{g[('R4', 'house')]['cv']:.3f} · {g[('R4', 'house')]['cvz']:.2f}", f"v2: pass · pass · FAIL ({g[('R4', 'v2')]['cv']:.3f} / {g[('R4', 'v2')]['cvz']:.2f})", "none (new id)"],
        ["N4 (B)", "v2 · m52+std", f"{g[('N4', 'v2')]['cov']}/48", f"{g[('N4', 'v2')]['rmsz']:.2f}", f"{g[('N4', 'v2')]['nlpd']:.3f}", f"{g[('N4', 'v2')]['rr']:.3f}", f"{g[('N4', 'v2')]['rsc']:.2f}",
         f"{g[('N4', 'v2')]['cv']:.3f} · {g[('N4', 'v2')]['cvz']:.2f}", "pass · pass · pass", "none (new id)"]]
table(s, Inches(0.35), Inches(3.25), Inches(12.65), rows, col_widths=[1.6, 1.6, 0.85, 0.65, 0.75, 1.1, 0.95, 1.3, 2.55, 1.3], size=13, row_h=Inches(0.3))
bullets(s, Inches(0.45), Inches(5.55), Inches(12.4), Inches(1.5), [
    f"Commit rule (71 §9.3, pre-registered): v2 iff (i) converged, (ii) LOO NLPD better by > 2 paired se, (iii) LOO cov95 ∈ [43, 48], (iv) repeated 6-fold CV coverage ≥ 0.90 and rms z ∈ [0.7, 1.3]. "
    f"On A's V1 it rejects v2 by criterion (iv), the direction of the retired holdout ({F.HOLD_V1_V2}/48). R4's (iv) verdict is marginal (se ≈ 0.04): a flag, not a measured miscalibration.",
    f"R4's LOO RMSE ≈ {g[('R4', 'house')]['rsc']:.2f} σ_c and its IDR ≈ {F.IDRB['R4']:.2f} B_j: the GP resolves little beyond solver chatter. B's round 1 runs on this R4 GP; row 9 of its batch (interior, smallest R4 sd) is the test.",
    "Holdout retired (exposure 10/24): track B is graded by LOO + repeated 6-fold CV; A's copied V1 / E1 keep their holdout grades.",
], size=13, space_after=2)
notes(s, SRC_LINES[k] + ". Figure: top row of analysis/rts_rule_E/figs/fig_trackB_parity_loo.png (committed definition per objective), cropped. Table: gp_trackB_summary.csv "
         "(loo_cov95, loo_rms_z, loo_nlpd, loo_rmse_over_range, loo_rmse_over_sigma_c, cv6_cov95, cv6_rms_z, rule_ii/iii/iv_pass; V1 house CV rms z printed with 3 decimals, 0.698); "
         "holdout: committed_configs.json holdout_cov95 / holdout_v2. Commit rule: committed_configs_trackB.json commit_rule (asserted). 'se ≈ 0.04', 'flag not a "
         "measurement': TRACK_B_GP_BO.md §1.2. R4 IDR/B 1.24: pool_ed1b_v2.csv. The plan AMENDMENT 2026-12-01 quotes the init-time LOO rms z (V1 0.65, R4 0.99, "
         "round_records.json); this slide prints the committed csv (0.67 / 1.01).")

# =============================================================================
# 7. NEW — submitted before ratification: sunk vs decide
# =============================================================================
s, k = slide("Round 1 was submitted before ratification; here is what is sunk and what you decide",
             "SUBMITTED markers + git %ci; plan AMENDMENT 2026-12-01; batch_size_E_queue.csv; compare_AB_cross.csv; landing_R.json")
card(s, Inches(0.35), Inches(1.1), Inches(6.2), Inches(5.3), line=WARN)
text_box(s, Inches(0.5), Inches(1.15), Inches(5.9), Inches(5.2), [
    ("SUNK — executed, irreversible", {"bold": True, "color": WARN, "size": 15}),
    f"•  {F.TASKS2} real PCM runs (12 per arm): {SUBMIT}, on Kay's instruction under the per-night qsub grant, before PI ratification (arrays {F.JID['A'][0]} / {F.JID['B'][0]}).",
    f"•  ≈ {SUNK} ({F.OPTC[0]:.0f}–{F.OPTC[1]:.0f} % of plan option C); landing window {F.LANDING_WINDOW}.",
    f"•  Baked into those runs: E-D7 = {F.ED7} (D1); q = {F.Q} (D3); one seed lane per arm (D2); D4 radius 0.05 u as applied to r1; D6 incumbents by posterior mean; "
    f"D7 both arms in full (0 cross-arm duplicates); D8 τ_res in the ledger; D9 round flags; D11 C2 ≤ {F.C2_12} / C3 ≥ {F.C3_12} at q = {F.Q}.",
    f"•  Every run returns all {F.N_POOL_IDS} pool ids, so all {F.TASKS2} points extend both tracks' GPs to n = {F.N0 + F.TASKS2} whichever vector is ratified. "
    f"If D1–D11 are not ratified, the runs still land as data.",
    f"•  But a run is worth more to its own track: B's 12 designs deliver about a random vertex's share of A's BO gain ({F.SHARE[('B', 'A')]:.2f}; vertex floor {F.FLOOR_V['A']:.2f}), "
    f"A's 12 deliver {F.SHARE[('A', 'B')]:.2f} of B's (floor {F.FLOOR_V['B']:.2f}) — emulator numbers, backup B0b.",
], size=13, space_after=5)
card(s, Inches(6.75), Inches(1.1), Inches(6.25), Inches(5.3), line=ACCENT)
text_box(s, Inches(6.9), Inches(1.15), Inches(5.95), Inches(5.2), [
    (f"YOU DECIDE — slide {SL['decision']}", {"bold": True, "color": ACCENT, "size": 15}),
    f"•  (1) Ratify E-D7 = {F.ED7} + D1–D11 as executed, and settle the D-items still open before r2: the D4 rule for r2 (keep / change the radius), the D10 HOLD_FOR_KAY release, the D5 reading of a C2 on replicates.",
    "•  (2) The rule under which an arm continues to r2 — set it now, before the results land.",
    f"•  (3) The real cross-grade: score B's 12 runs in (V1, E1) and A's 12 in (E1, R4, N4) from the same slim tables; it replaces the emulator shares."
    + (f" First pass (strategy, 12-01; not a file): non-dominated of the 24 r1 runs A {F.XG['V1E1'][0]} / B {F.XG['V1E1'][1]} under (V1, E1), 10 / 10 under the two M = 3 vectors; B8 has the lowest V1 ({F.XG['lowest_V1_TWh']:.4f} TWh)." if F.AL is not None else ""),
    "•  (4) V1 vs N4: M = 2 (A) vs B vs B′ — after r1 grades and the cross-grade.",
    f"•  (5) The r2 budget: A only / A + B / A + B′ (B′ has no runs yet: its init round is 12 runs, {F.COREH[0]:.0f}–{F.COREH[1]:.0f} core-h); CRC allocation remaining: not in files.",
    ("D1–D11 = the eleven overnight plan decisions, verbatim in Appendix C. 'Track' = objective vector + GPs; 'arm' = the BO lane that runs.", {"color": MUTED}),
], size=13, space_after=5)
text_box(s, Inches(0.45), Inches(6.5), Inches(12.4), Inches(0.5),
         "What a non-ratification changes: which arm continues, not whether the 24 runs count. The sunk cost buys n = 72 for both tracks' GPs either way.",
         size=14, bold=True, color=ACCENT)
notes(s, SRC_LINES[k] + ". Times: git %ci of dbc0858 / 7bfd551 (SUBMITTED markers); 'qsub in the same minute': admin PROGRESS 'all started 16:15:41'. Core-h: "
         "batch_size_E_queue.csv coreh_two_tracks fast / slow, share_option_C; D-items: plan AMENDMENT 2026-12-01 table; C2 / C3: ledger calibration_thresholds. "
         "29 ids: landing_R.json. Shares and floors: compare_AB_cross.csv. 'not ratified → still data': every run carries every id (landing_R.json; the slim tables). "
         "Allocation remaining: no file states it.")

# =============================================================================
# 8. The first real round (per arm: predictions while pending; predicted → observed, z once landed)
# =============================================================================
UNITS = {"V1": ("V1 TWh", lambda v: f"{v / 1e6:.2f}"), "E1": ("E1 $M", lambda v: f"{v / 1e6:,.1f}"), "R4": ("R4 on/off", lambda v: f"{v:,.0f}"), "N4": ("N4 line-h", lambda v: f"{v:,.0f}")}
LOOK = {"A": ([(11, f"new best E1 (−${F.AL['best']['E1'][2] / 1e6:.1f}M); V1 z {F.AL['Z'][10, 0]:+.2f}: 163+270 only, 274 = 0"), (1, f"V1 z {F.AL['Z'][0, 0]:+.2f}: 163+270 only, 274 = 0"),
               (7, f"new best V1 (−{F.AL['best']['V1'][2] / 1e3:.0f} GWh); E1 z {F.AL['Z'][6, 1]:+.2f}"), (4, "r1 posterior-mean knee K1+K2 (163+270+274)"),
               (6, "the 68 emulator knee 140+163+270+274")] if F.AL is not None else
              [(11, "no-110 vertex; E1 predicted below the lowest observed"), (10, "no-110 vertex"), (5, "no-110 vertex"), (1, "near-corner: 110 at 23.8 MW"),
               (6, "A's knee 140+163+270+274"), (4, "163+270+274; tightest E1 band")]),
        "B": [(2, "N4 inside its band"), (8, f"new best N4 (−{F.BL['N4_below_ideal']:.0f} h vs ideal)"), (9, "interior; cleanest R4 test"),
              (3, "B's K2 knee 110+163+270+274"), (12, "146 at 4.5 MW; A row 4 pending" if F.AL is None else "146 at 4.5 MW vs A row 4"), (6, f"new best E1 (−${F.BL['E1_below_ideal_M']:.0f}M); R4 z {F.BL['Z'][5, 1]:+.2f}"),
              (4, f"R4 z {F.BL['Z'][3, 1]:+.2f}, N4 z {F.BL['Z'][3, 2]:+.2f} outside")]}


def ZS(z):
    return f"{z:+.2f}".replace("-", "−")


def r1_rows(t, rows_sel=None, why=False):
    hdr = ["#", "u (110 … 274)", "ΣMW"]
    objs = F.LED[t]["objectives"]
    hdr += [UNITS[o][0] for o in objs] + ["v"] + (["why look"] if why else [])
    out = [hdr]
    sel = rows_sel if rows_sel else [(i, "") for i in range(1, 13)]
    for i, w_ in sel:
        r = F.R1[t]["rows"][i - 1]
        assert r["row"] == i
        cells = [str(i), ustr(r["u"]), f"{float(F.DM[t].loc[i, 'pem_mw']):,.0f}"]
        for o in objs:
            m_, sd = r[f"{o}_mean"], r[f"{o}_sd"]
            cells.append(f"{UNITS[o][1](m_)} ± {UNITS[o][1](sd) if o != 'E1' else f'{sd / 1e6:.1f}'}")
        cells.append("Y" if r["vertex"] else "")
        if why:
            cells.append(w_)
        out.append(cells)
    return out


def r1_rows_obs(t, sel, why=True):
    L = F.LAND[t]; objs = L["objs"]
    hdr = ["#", "u (110 … 274)", "ΣMW"] + [f"{UNITS[o][0]} pred→obs (z)" for o in objs] + (["why look"] if why else [])
    out = [hdr]
    for i, w_ in sel:
        r = F.R1[t]["rows"][i - 1]; j = i - 1
        assert r["row"] == i
        cells = [str(i), ustr(r["u"]), f"{float(F.DM[t].loc[i, 'pem_mw']):,.0f}"]
        cells += [f"{UNITS[o][1](r[f'{o}_mean'])}→{UNITS[o][1](L['REAL'][j, jj])} ({ZS(L['Z'][j, jj])})" for jj, o in enumerate(objs)]
        if why:
            cells.append(w_.replace("-", "−") if w_.startswith("R4 z") else w_)
        out.append(cells)
    return out


def cal_line(t):
    L = F.LAND[t]; c = L["CAL"]
    return (f"{t} calibration, q = 12: " + " · ".join(f"{o} rms z {c[o]['rms_z']:.2f}, mean z {MINUS(c[o]['mean_z'], 2)} ({c[o]['cov95']}/12)" for o in L["objs"])
            + (f" → C2 REVIEW on {', '.join(L['C2_on'])}" if L["C2_on"] else " → no C2") + (f" (gate ≤ {F.C2_12}); no guardrail flags on either arm; both r2 HELD." if t == "A" else "."))


BOTH = F.AL is not None
s, k = slide((f"Round 1 landed on both arms ({F.TASKS2} PCM runs, SUBMITTED {F.SUBMIT_TIME['A'].split(' EST')[0]} / {F.SUBMIT_TIME['B'].split(' EST')[0]} EST 11-30 under Kay's "
              f"per-night grant, before PI ratification); on real runs each arm's batch is about as good on the other vector as on its own (pooled fronts A {F.XG['V1E1'][0]} / B {F.XG['V1E1'][1]} "
              f"and {F.XG['E1R4N4'][0]} / {F.XG['E1R4N4'][1]})") if BOTH else
             (f"Round 1 is running on arm A and landed on arm B ({F.TASKS2} PCM runs, SUBMITTED {F.SUBMIT_TIME['A'].split(' EST')[0]} / {F.SUBMIT_TIME['B'].split(' EST')[0]} EST 11-30 under Kay's "
              f"per-night grant, before PI ratification); every run adds data to both GPs, but B's 12 designs are worth about a random vertex to A (share {F.SHARE[('B', 'A')]:.2f})"),
             "waves/<wave>/{design_matrix,predictions}.csv + SUBMITTED; r1_table_E.py --json; ledgers + round_records; wallclock.csv")
text_box(s, Inches(0.35), Inches(1.03), Inches(12.65), Inches(0.5),
         f"Authority: {SUBMIT}, on Kay's instruction under the per-night qsub grant, before PI ratification (arrays {F.JID['A'][0]} / {F.JID['B'][0]}); "
         f"sunk ≈ {SUNK}; every run returns all {F.N_POOL_IDS} pool ids → both GPs to n = {F.N0 + F.TASKS2}.",
         size=13, bold=True, color=ACCENT, space_after=0)
if BOTH:
    text_box(s, Inches(0.35), Inches(1.55), Inches(12.65), Inches(0.26),
             f"Arm A (landed {F.AL['collected_est']} EST; pred → obs, z): {F.NVERT['A']} vertices; gain {F.AL['gain_tau']:.0f} τ_res = {100 * F.AL['gain_frac']:.0f} % of predicted; V1 {F.AL['CAL']['V1']['cov95']}/12 · E1 {F.AL['CAL']['E1']['cov95']}/12 in band, no C2 (B10)",
             size=13, bold=True, color=ACCENT, space_after=0)
    table(s, Inches(0.35), Inches(1.8), Inches(12.65), r1_rows_obs("A", LOOK["A"], why=True), col_widths=[0.35, 1.6, 0.65, 2.35, 2.45, 5.25], size=13, row_h=Inches(0.26))
else:
    text_box(s, Inches(0.35), Inches(1.55), Inches(12.65), Inches(0.26),
             f"Arm A (pending; predictions): {F.NVERT['A']} vertices, 0/12 in hull, predicted gain {F.GAIN_PCT['A']:.0f} % of HV_0 — look first (full tables: B6)",
             size=13, bold=True, color=ACCENT, space_after=0)
    table(s, Inches(0.35), Inches(1.82), Inches(12.65), r1_rows("A", LOOK["A"], why=True), col_widths=[0.4, 1.9, 0.75, 1.25, 1.3, 0.35, 6.7], size=13, row_h=Inches(0.26))
text_box(s, Inches(0.35), Inches(3.4) if BOTH else Inches(3.72), Inches(12.65), Inches(0.26),
         f"Arm B (landed {F.BL['collected_est']} EST; pred → obs, z): {F.NVERT['B']} vertices + 8 on the 140=0/274=1 face; gain {F.BL['gain_tau']:.2f} τ_res = "
         f"{100 * F.BL['gain_frac']:.0f} % of predicted (B8)" + ("; (iv) at n = 60 FAIL (B9)" if F.CV60 is not None else ""),
         size=13, bold=True, color=ACCENT, space_after=0)
table(s, Inches(0.35), Inches(3.66) if BOTH else Inches(3.99), Inches(12.65), r1_rows_obs("B", [r_ for r_ in LOOK["B"] if not (BOTH and r_[0] == 12)], why=True), col_widths=[0.35, 1.6, 0.65, 2.45, 2.25, 2.15, 3.2], size=13, row_h=Inches(0.26))
bul8 = [cal_line("B") + ("" if BOTH else f" A: rows 11 / 10 / 5 = no-110 vertices (E1 predicted ${min(F.BELOW[r_] for r_ in (11, 10, 5)):.1f}–{max(F.BELOW[r_] for r_ in (11, 10, 5)):.1f}M below the lowest observed).")]
if BOTH:
    bul8.append(cal_line("A"))
if BOTH:
    XG = F.XG
    bul8.append(f"Pooled cross-grade of the 24 r1 runs (strategy, pool_row on extracts, 12-01; not a file): non-dominated A {XG['V1E1'][0]} / B {XG['V1E1'][1]} under (V1, E1); "
                f"{XG['E1R4N4'][0]} / {XG['E1R4N4'][1]} under both M = 3 vectors; {XG['lowest_V1_run']} has the lowest V1 of all 24 ({XG['lowest_V1_TWh']:.4f} TWh). "
                f"The emulator said B's designs deliver {F.SHARE[('B', 'A')]:.2f} of A's gain (B0b); the real runs say overlap.")
else:
    bul8.append(f"q = {F.Q} (70): HV per run flat for q 4–16; one round of 12 → {F.R1HV[12]:.3f} (mmB); B3. Landing window {F.LANDING_WINDOW}; B took {F.BL['wall_h'][0]:.1f}–{F.BL['wall_h'][1]:.1f} h per task (wallclock.csv).")
bullets(s, Inches(0.35), Inches(5.55) if BOTH else Inches(6.18), Inches(12.7), Inches(1.5) if BOTH else Inches(0.9), bul8, size=13, space_after=2)
notes(s, SRC_LINES[k] + ". Rows: r1_table_E.py --json (run at build; u, vertex flag, hull count, predicted HV gain / τ_res) checked against waves/<wave>/design_matrix.csv "
         "and predictions.csv; ΣMW printed from design_matrix.csv pem_mw (A row 9 = 1,286.52 → 1,287). Station counts recomputed from design_matrix.csv (B: 163 at pmax "
         "9/12 — the amendment's arm-B paragraph says 10 of 12; the csv value governs). Authority and sunk cost: SUBMITTED markers, git %ci of dbc0858 / 7bfd551, admin "
         "PROGRESS 'all started 16:15:41', batch_size_E_queue.csv (coreh_two_tracks fast / slow), landing_R.json (29 ids). Share 0.66: compare_AB_cross.csv. Batch-size row: "
         "batch_size_E_summary.csv (mmB r1_hv_frac_mean). Landing window: prompt 73 §7 item 3 (CRC qstat). Look-first rows: predictions.csv vs rts_criteria_E_candidates.csv "
         "y_min; reviewer wording from admin PROGRESS (72 r1 reviews). Observed values of a landed arm: round_records.json 'realized' (the collected pool rows); z = (observed − "
         "predicted) / predicted sd; per-objective rms z, mean z, cov95 recomputed and asserted against the ledger calibration block; landing time = git %ci of the COLLECTED bot "
         "commit; task walls from extracts/<wave>/wallclock.csv. The strategy poll's 'A: 6 of 12 landed at 22:30 EST' is not a file and is not printed. "
         + REV + (" Prompt 74 (criterion (iv) at n = 60 for arm B): backup B9." if F.CV60 is not None else ""))

# =============================================================================
# 9. What this night cannot show
# =============================================================================
s, k = slide("What this night cannot show: one seed lane, one round, emulator truths that are the GPs themselves, no holdout for the "
             "new fits, and eleven PROVISIONAL decisions",
             "TRACK_B_GP_BO.md §1.2; committed_configs_trackB.json; plan AMENDMENT 2026-12-01; KNEE_UNCERTAINTY_E.md; arms_E.json")
bullets(s, Inches(0.45), Inches(1.2), Inches(12.4), Inches(5.8), [
    f"GP grading: the holdout is retired (exposure 10/24). B's new fits (R4, N4) are graded by LOO + repeated 6-fold CV only; A's V1 / E1 keep their holdout grades. "
    f"LOO on a Sobol prefix is optimistic (V1 v2: LOO cov95 {g[('V1', 'v2')]['cov']}/48, CV {g[('V1', 'v2')]['cv']:.3f}, holdout {F.HOLD_V1_V2}/48).",
    f"R4 has no out-of-sample-calibrated fit: both definitions fail CV criterion (iv) by about one se (0.04). Its LOO RMSE is {g[('R4', 'house')]['rr']:.2f} of the range (Q² {g[('R4', 'house')]['r2']:.2f}); "
    "C2 on R4 is nearly powerless, so 'no flag' is not 'calibrated'.",
    f"Emulator BO ≈ plug-in on a self-consistent truth: the truth is the committed GP's own posterior mean, so A's BO ends {F.HVR4['A'][0]:.3f}–{F.HVR4['A'][1]:.3f} against a no-search spread of {F.SPREAD['A']:.3f}. "
    "The cross-evaluation inherits this: shares measure overlap, not value (backup B0b).",
    f"One round, one lane per arm (D2): no seed-dispersion claim, no stop-rule evidence (τ_exact = 0 → cap only; τ_res report-only). N4's v2 band (fit noise "
    f"{F.REC['B']['fit_info']['N4']['noise_over_sigma_c']:.2f} σ_c) was too narrow on the 140 = 0 / 274 = pmax face: {F.BL['CAL']['N4']['cov95']}/12 in band, rms z {F.BL['CAL']['N4']['rms_z']:.2f}, "
    f"C2 REVIEW; the r2 refit on n = 60 raised it to {F.BL['r2']['fit_info']['N4']['noise_over_sigma_c']:.2f} σ_c."
    + (f" Prompt 74: a tighter lengthscale prior does not recover coverage ({F.CV60[('N4', 'v2tight')]['cv6_cov95'] * 600:.0f} vs {F.CV60[('N4', 'v2')]['cv6_cov95'] * 600:.0f} of 600 covered); "
       "the r1 region (274 = pmax, 140 = 0) is thinly covered by the Sobol starts." if F.CV60 is not None else ""),
    f"Both vectors are PROVISIONAL: B by {VOTE} with a co-equal B′; A's rule v2 is post hoc (disclosed) and pre-registered unchanged for the next dataset.",
    "D1–D11 are PROVISIONAL (Kay's 11-30 overnight instruction; PI to ratify); the first real round ran before ratification, under the per-night qsub grant. "
    "Both ROUND_LOG headers name the plan block 'AMENDMENT 2026-11-30'; the plan names it 'AMENDMENT 2026-12-01' (a known inconsistency).",
    f"Round 1 cannot resolve a one-bar V1 difference anywhere in the box (V1 house noise sd = {g[('V1', 'house')]['noise_sc']:.2f} σ_c; deck 67 B7).",
] + ([f"Arm A: V1's house band missed the two 274 = 0 designs (rows 1 and 11, z {F.AL['Z'][0, 0]:+.2f} / {F.AL['Z'][10, 0]:+.2f}; {F.AL['CAL']['V1']['cov95']}/12 in band, no C2): curtailment is higher than the GP predicts when site 274 is off. "
      f"The r1 posterior-mean knee dropped site 140 (row 4 = 163+270+274) — one round, one lane; the 68 emulator knee was 140+163+270+274."] if F.AL is not None else []), size=14, space_after=8)
F.text_has(F.EMU / "KNEE_UNCERTAINTY_E.md", "The first real round cannot resolve a one-bar V1 difference anywhere in the box.")
notes(s, SRC_LINES[k] + ". Holdout retired, LOO + CV: committed_configs_trackB.json holdout / commit_rule; optimistic LOO: TRACK_B_GP_BO.md §0 item 5. R4: "
         "gp_trackB_summary.csv + TRACK_B_GP_BO.md §1.2 (se ≈ 0.04); 'C2 on R4 nearly powerless': admin PROGRESS (B r1 review). Emulator ≈ plug-in: "
         "compare_AB.csv (A hv_frac_r4 vs plug-in spread). One lane: arms_E.json seed_ids [0]; D2. PROVISIONAL: plan AMENDMENT 2026-12-01 header + disclosure; "
         "ROUND_LOG.md headers (asserted). One-bar V1: KNEE_UNCERTAINTY_E.md §2 (asserted); noise / σ_c: gp_trackB_summary.csv.")

# =============================================================================
# 10. Decision page (five rows)
# =============================================================================
s, k = slide("Five decisions today: ratify what already ran, fix the r2 continue rule before the results land, approve the real cross-grade, "
             "adjudicate V1 vs N4 after r1 grades, and set the r2 budget",
             "plan AMENDMENT 2026-12-01; batch_size_E_queue / _calibration.csv; ledgers; TRACK_B_GP_BO.md; rts_criteria_E_decision.json")
rows = [["decision", "options", "cost", "recommendation (Kay's proposal, not the files')", "what would change it"],
        ["(1) Ratify what ran; settle the open D-items",
         f"Executed: E-D7 = {F.ED7}; q = {F.Q}; one lane per arm (D2); D4 radius 0.05 u as applied to r1; D6, D7, D8, D9; D11 C2 ≤ {F.C2_12} / C3 ≥ {F.C3_12}. "
         "Still open: D4 rule for r2; D10 HOLD release; D5 reading of a C2 on replicates",
         f"sunk: {SUNK}", "Ratify as executed (PROVISIONAL → ratified); keep D4 / D5; release HOLD only after the r1 grade is read.",
         "A HALT-class finding in r1 (C1 fail, R1 violation, SUSPECT ≥ 2); a replicate-heavy r2 proposal."],
        ["(2) Continue an arm to r2 iff",
         f"(i) ≥ {F.BAND12[0]}/{F.Q} r1 points inside the 95 % band per objective (Binomial(12, 0.95) 5–95 %; live gate C2 cov95 ≤ {F.C2_12}); "
         "(ii) realized HV gain ≥ 0.5 × predicted (strategy's proposal); "
         f"(iii) B only: R4 refit at n = 60 passes criterion (iv) and LOO Q² ≥ 0.5; Q² < 0.5 → collapse to (E1, N4) (pre-registered); (iv) fail → HOLD_FOR_KAY — MANUAL"
         + (f"; RUN (74): R4 FAIL ({F.CV60[('R4', 'house')]['cv6_cov95']:.3f} / {F.CV60[('R4', 'house')]['cv6_rms_z']:.2f}), N4 FAIL ({F.CV60[('N4', 'v2')]['cv6_cov95']:.3f} / {F.CV60[('N4', 'v2')]['cv6_rms_z']:.2f})" if F.CV60 is not None else ""),
         f"r2 per arm {F.COREH[0]:.0f}–{F.COREH[1]:.0f} core-h; wall {F.WALLH[0]} h all-fast / {F.WALLH[1]} h any-slow",
         f"Adopt (i)–(iii). B vs the rule: (i) N4 {F.BL['CAL']['N4']['cov95']}/12 FAIL (C2 fired), E1 {F.BL['CAL']['E1']['cov95']}/12 · R4 {F.BL['CAL']['R4']['cov95']}/12 pass; "
         + (f"(ii) {F.BL['gain_frac']:.2f} PASS; (iii) FAIL (0.878 / 0.898, prompt 74) → B's r2 stays HELD; the reviewer's CONTINUE was conditional on (iv)." if F.CV60 is not None
            else f"(ii) {F.BL['gain_frac']:.2f} PASS; (iii) not run → B HELD. BO reviewer (11-30; not the files'): CONTINUE B to r2 after the criterion-(iv) CV at n = 60.")
         + (" A pending." if F.AL is None else f" A: (i) " + ", ".join(f"{o} {F.AL['CAL'][o]['cov95']}/12" for o in F.AL['objs']) + f"; (ii) {F.AL['gain_frac']:.2f} PASS → may continue on HOLD release."),
         "BO reviewer: r2 gate N4 ≥ 10/12 and |z_N4| < 2 on r2 rows 3 / 4; a second N4 ≤ 7/12, or R4 CV rms z > 1.3 with coverage < 0.85 → STOP before r3."],
        ["(3) Approve the r1 cross-grading", f"score B's 12 runs in (V1, E1) and A's 12 in (E1, R4, N4) from the same slim tables (every run carries all {F.N_POOL_IDS} ids); HV gain under each truth"
         + (" (first pass on slide 8; strategy, 12-01; not a file)" if F.AL is not None else ""),
         "none (analysis only)",
         (f"Done (first pass): A {F.XG['V1E1'][0]} / B {F.XG['V1E1'][1]} under (V1, E1), {F.XG['E1R4N4'][0]} / {F.XG['E1R4N4'][1]} under both M = 3 vectors — overlap; ratify the method and let the executor commit it as a file."
          if F.AL is not None else "Approve: this is the real cross-evaluation that replaces the emulator shares (backup B0b)."),
         "Nothing: both arms' outputs carry every id."],
        ["(4) M = 2 (A) vs B vs B′", f"V1–N4 min(r_P, r_S) {F.V1N4_R:.3f} vs the 0.96 bar (90 % [0.931, 0.974]); N4's extra front points 4 of 5 within its LOO RMSE; R4 FLAGGED (Q² {g[('R4', 'house')]['r2']:.2f}); the memo's own evidence favours B′",
         "no new runs",
         ("The cross-grade shows overlap, so the split is moot for what gets found; decide M = 2 vs 3 by physics / reporting (which knee is reported), not by r1 results."
          if F.AL is not None else "Decide after r1 grades and the cross-grade (row 3); until then both arms continue under rule (2)."),
         "The cross-grade: if one vector's designs deliver the other's gain, the split is moot."],
        ["(5) r2 budget", f"A only / A + B / A + B′ (B′ has no runs: its init round = 12 runs); CRC allocation remaining: not in files",
         f"{F.COREH[0]:.0f}–{F.COREH[1]:.0f} core-h per arm",
         (f"A r2 now (rule (2) passes on (ii); {F.AL['CAL']['V1']['cov95']}/12 on V1 noted); B r2 after N4 / R4 re-modelling." if F.AL is not None else "A only until the real cross-grade."),
         f"B's designs beat A's vertex floor (share > {F.FLOOR_V['A']:.2f})."]]
shp11 = table(s, Inches(0.35), Inches(1.0), Inches(12.65), rows, col_widths=[1.25, 4.35, 1.4, 3.65, 2.0], size=13, row_h=Inches(0.4))
shp11.table.rows[0].height = Inches(0.42)
F.text_has(F.PLAN, "Kay releases by renaming the lane file and removing the wave marker", "more than q/2 replicate slots → REVIEW flag")
notes(s, SRC_LINES[k] + ". Row (1): plan AMENDMENT 2026-12-01 D1–D11 (asserted); sunk core-h: batch_size_E_queue.csv coreh_two_tracks fast / slow. Row (2): "
         "band 10–12 = batch_size_E_calibration.csv cov95_band_5pct / 95pct at q = 12; C2 7 = ledger calibration_thresholds; r2 cost and wall: batch_size_E_queue.csv "
         "q = 12 (coreh_per_round fast / slow; round_wall_h all-fast / any-slow); (ii) 0.5 × predicted has no file source (strategy's proposal); (iii) is a manual step "
         "(gp_trackB.py CV path; prompt 73 §7 item 10); the Q² < 0.5 collapse is pre-registered in RTS_RULE_SELECTION.md §3. Row (3): landing_R.json 29 ids. "
         "Row (4): rts_criteria_E_decision.json adjudication_number; TRACK_B_GP_BO.md executor's reading; admin PROGRESS 71 acceptance. Row (5): queue csv q = 12 "
         "per-arm core-h; no file states the CRC allocation remaining. Every 'recommendation' is Kay's proposal (strategy session), not a file statement; row (2)'s "
         "CONTINUE line and its 'what would change it' are the BO reviewer's (message 11-30), checkable numbers asserted at build (B8 notes). The next-dataset hybrid is backup B0's closing line. " + REV)

# =============================================================================
# Backup divider
# =============================================================================
k = nxt()
section_slide(prs, "BACKUP", "Backup slides B0a–B7 and Appendices A–D",
              "B0a the BO problem and the two selection operators (math) · B0b emulator overlap check (cross-evaluation shares) · B0 method table · "
              "B1 track-B emulator HV and knee · B2 track-B GP curves and CV · B3 batch-size study · B4 prompt-72 code changes and tests · "
              "B5 knee point (67 B6 copy) · B6 the two r1 design tables in full · B7 CRC submission record · B8 arm B round 1 landed (1/2 predicted / observed / z; 2/2 the r2 proposal, held) · "
              + ("B9 criterion (iv) at n = 60 for arm B (prompt 74) · " if F.CV60 is not None else "") + ("B10 arm A round 1 landed (two slides) · " if F.AL is not None else "")
              + 
              "A process log (git times) · B the 13-item checklist after 72 · C AMENDMENT 2026-12-01 verbatim · D review verdicts", n=k)
SRC_LINES[k] = ""

# B0a math
s, k = slide("B0a · One BO problem, two selection operators: S_rule fixes f and M by noise-bar gates, S_RTS by LOO Q², "
             "clusters, drop-one and judgment",
             "ledgers (R, τ_res, q, cap); arms_E.json (C2 / C3 by q); pool_n0E_v2 constants; RTS_RULE_SELECTION.md §6 bars")
assert k == SL["math"], k
SC = 12.3 / 5010 * 0.985
text_box(s, Inches(0.45), Inches(1.05), Inches(12), Inches(0.3), "The BO problem (both arms; tonight's symbols)", size=14, bold=True, color=ACCENT)
y = 1.36
for i in range(5):
    eq(s, FIGS / f"eq_bo_{i + 1}.png", Inches(0.45), Inches(y), SC)
    y += 0.36
text_box(s, Inches(0.45), Inches(3.2), Inches(5.9), Inches(0.3), "S_rule (rule v2): fixes f = (V1, E1), M = 2; scale = the noise bar B_j",
         size=13, bold=True, color=ACCENT)
text_box(s, Inches(6.4), Inches(3.2), Inches(6.6), Inches(0.3), "S_RTS (RTS criteria): fixes f = (E1, R4, N4), M = 3; scale = LOO RMSE",
         size=13, bold=True, color=ACCENT)
y = 3.55
for i in range(4):
    eq(s, FIGS / f"eq_rule_{i + 1}.png", Inches(0.45), Inches(y), SC)
    y += 0.36
y = 5.0
for i in range(4):
    eq(s, FIGS / f"eq_rts_{i + 1}.png", Inches(0.45), Inches(y), SC)
    y += 0.36
text_box(s, Inches(0.45), Inches(6.45), Inches(12.4), Inches(0.55), [
    ("Same data: the 48 n0_E runs. Same PCM, same R rule, same qNEHVI. The operators differ in what they measure "
     "against: S_rule asks 'does the objective move above its own noise bar and carry new information?'; S_RTS asks 'is it "
     "readable, distinct, and does it change the front?'", {"size": 13}),
], size=13)
notes(s, SRC_LINES[k] + ". Equations: figs/eq_bo_1..5.png (rendered here; q, cap, R_A, R_B, C2 / C3 from the ledgers and arms_E.json), "
         "figs/eq_rule_1..4.png (byte copies of deck 67's rule-v2 lines; thresholds 2, 0.01, 2·B_j, 3, 0.90, 0.50 asserted against "
         "pool_n0E_v2 constants), figs/eq_rts_1..4.png (rendered here; bars from RTS_RULE_SELECTION.md §6: Q² 0.5 / 0.8, r 0.96, "
         "τ 0.86, ≤ 1 flip, Δ_loc 0.10, M 3–5 target). 'all 29 pool ids': landing_R.json R has 29 ids. 'no noise ruler, no residual "
         "test': RTS_RULE_SELECTION.md §5.")

# B0b emulator overlap check
s, k = slide("B0b · Emulator overlap check, pending the real cross-grade: each track's BO reaches 0.90–0.98 of its own reference, and the "
             "A↔B transfer shares sit inside the random-vertex band",
             "compare_AB.csv, compare_AB_cross.csv (§9.4 / §9.5); fig_AB_share.png (71 fix commit); TRACK_B_GP_BO.md §0, §3.2")
assert k == SL["overlap"], k
figure(s, FIGS / "fig_AB_share.png", Inches(0.3), Inches(1.05), Inches(7.1), Inches(3.9), k, show_path=False)
rows = [["track (M)", "r0 → r4 HV of own ref.", "plug-in spread", "vertices p95", "qNEHVI s / round"],
        ["A (2)", f"{F.HV0['A']:.3f} → {hv('A')}", f"{F.SPREAD['A']:.3f}", f"{F.VP95['A']:.3f}", f"{F.QSEC['A']:.1f}"],
        ["B (3)", f"{F.HV0['B']:.3f} → {hv('B')}", f"{F.SPREAD['B']:.3f}", f"{F.VP95['B']:.3f}", f"{F.QSEC['B']:.1f}"],
        ["B′ (3)", f"{F.HV0['Balt']:.3f} → {hv('Balt')}", f"{F.SPREAD['Balt']:.3f}", f"{F.VP95['Balt']:.3f}", f"{F.QSEC['Balt']:.1f}"]]
table(s, Inches(7.55), Inches(1.1), Inches(5.45), rows, col_widths=[0.8, 1.75, 1.0, 0.95, 0.95], size=13, row_h=Inches(0.36))
bullets(s, Inches(7.55), Inches(3.0), Inches(5.45), Inches(2.0), [
    "Cross-evaluation uses the other track's committed GP as truth — plug-in, not PCM. References differ by M, so the fractions are not a ranking.",
    f"Floors (share): random vertices p50 {F.FLOOR_V['A']:.2f} / {F.FLOOR_V['B']:.2f} / {F.FLOOR_V['Balt']:.2f}; plug-in random {F.FLOOR_P['A']:.2f} / {F.FLOOR_P['B']:.2f} / {F.FLOOR_P['Balt']:.2f} (A / B / B′).",
], size=13, space_after=4)
bullets(s, Inches(0.45), Inches(5.05), Inches(12.5), Inches(1.95), [
    f"Random-vertex SHARE band (min–max of the vertex baseline): A {F.VBAND['A'][0]:.2f}–{F.VBAND['A'][1]:.2f}, B {F.VBAND['B'][0]:.2f}–{F.VBAND['B'][1]:.2f}, "
    f"B′ {F.VBAND['Balt'][0]:.2f}–{F.VBAND['Balt'][1]:.2f}. Only A→B {F.SHARE[('A', 'B')]:.2f} and B→A {F.SHARE[('B', 'A')]:.2f} sit inside the receiving column's band; "
    f"B′→A {F.SHARE[('Balt', 'A')]:.2f} sits at A's plug-in-random floor ({F.FLOOR_P['A']:.2f}); B→B′ {F.SHARE[('B', 'Balt')]:.2f} and A→B′ {F.SHARE[('A', 'Balt')]:.2f} are above both floors.",
    f"Memo reading (71): the share measures objective-space overlap, not transferable BO value. The real cross-grade of the {F.TASKS2} PCM runs (slide {SL['decision']}, row 3) replaces this table.",
    f"Knees: B's K2 knee = 110+163+270+274 at pmax; A's truth prices that move at $10.3M more E1 for 0.10 TWh less V1 than A's knee (140+163+270+274). "
    f"r1 pattern (5 lanes × 8): exact-vertex fraction A {F.VFRAC['A']:.3f} / B {F.VFRAC['B']:.3f} / B′ {F.VFRAC['Balt']:.3f}; unique {F.UNIQ['A']} / {F.UNIQ['B']} / {F.UNIQ['Balt']} of 40.",
], size=13, space_after=3)
notes(s, SRC_LINES[k] + ". HV fractions, spreads, vertices p95, qNEHVI seconds: compare_AB.csv per track (§9.5). Shares and floors: compare_AB_cross.csv "
         "(share column; vertex band recomputed as (min − r0) / (Cell(Y,Y) − r0) from the vertex row's min / max: A 0.596–0.817, B 0.398–0.627, B′ 0.501–0.678; "
         "prompt 73 §7 item 1 rounds B to 0.39–0.62). Knee pricing: TRACK_B_GP_BO.md §3.2 (asserted). Figure: analysis/rts_rule_E/figs/fig_AB_share.png (c98e8e1), copied.")

# B0 method table
s, k = slide("B0 · Rule v2 vs the RTS criteria on the same 48 runs: which rule-v2 reasons the RTS read accepts or rejects (8 of 10 rows)",
             "RTS_RULE_SELECTION.md §4 (rows quoted, asserted); pool_ed1b_v2.csv (Mantel p 0.0253)")
assert k == SL["B0"], k
rows = [["rule-v2 reason (track A)", "RTS criteria read"]] + [[a_.replace("residual Mantel p 0.025 >", f"residual Mantel p {F.N4_MANTEL:.4f} >"), b_] for a_, b_ in F.B0_ROWS]
table(s, Inches(0.35), Inches(1.1), Inches(12.65), rows, col_widths=[5.4, 7.25], size=13, row_h=Inches(0.5))
text_box(s, Inches(0.45), Inches(5.75), Inches(12.4), Inches(1.25), [
    ("Next-dataset hybrid (strategy's proposal, not a file statement): keep the pool freeze, role gate, noise ruler, family cap and override protocol; "
     "replace single-threshold gates by interval reports + a human call; use location / front sensitivity as descriptive evidence; hold out a small "
     "independent selection set outside the BO starts.", {"size": 13, "color": MUTED}),
], size=13)
notes(s, SRC_LINES[k] + ". Rows: RTS_RULE_SELECTION.md §4 'Which rule-v2 reasons would the RTS criteria accept or reject' (10 rows; the R2-guard and "
         "trade-off-residual rows are omitted here); the N4 row prints the pool csv's Mantel p 0.0253 where the §4 text rounds to 0.025. The hybrid: prompt 73 §5 "
         "decision row (4).")

# B1 track-B emulator
s, k = slide(f"B1 · Track B on the emulator: five lanes reach {hv('B')} of B's best-known HV from {F.HV0['B']:.3f}; its K2 knee turns site 110 on and 140 off",
             "fig_B_hv.png, fig_B_knee.png (71; K2 panel crop); emulator_B_summary.json; compare_AB_tables.md knees")
assert k == SL["B1"], k
figure(s, FIGS / "fig_B_hv.png", Inches(0.3), Inches(1.05), Inches(6.6), Inches(4.2), k, show_path=False)
figure(s, FIGS / "fig_B_knee_K2.png", Inches(7.0), Inches(1.05), Inches(6.0), Inches(4.2), k, show_path=False)
bullets(s, Inches(0.45), Inches(5.3), Inches(12.4), Inches(1.7), [
    f"Machinery on B: 5/5 lanes to the cap, C1 20/20, fit v2 converged 40/40 (E1, N4), C2 0 / C3 0 in the multi path (R4 single path: C2 1); HV fraction r4 {hv('B')} (mean {F.HVR4['B'][2]:.3f}).",
    "B's emulator knee (K2, M-general; right panel) is the vertex 110+163+270+274 at pmax on every lane and the plug-in; A's knee is 140+163+270+274 (B5). The two differ by one site swap.",
    f"Full panel figure (LOO parity · HV · front with knee · r1 station pattern for A, B, B′): analysis/rts_rule_E/figs/fig_AB_panels.png ({F.TX123}); the E1×R4 and E1×N4 K1 knee panels: fig_B_knee.png.",
], size=13, space_after=4)
assert all(p_["pass"] for p_ in F.emuB["pass_fail"] if p_["n"] in (1, 2, 6, 7))
F.CHECKS.append("emulator_B_summary.json pass_fail 1, 2, 6, 7 PASS; 8: '0.904–0.917 (mean 0.911)'")
notes(s, SRC_LINES[k] + ". pass_fail: emulator_B_summary.json; hv_frac_r4: compare_AB.csv; knees: compare_AB_tables.md 'Knees under every truth'. Figures: "
         "fig_B_hv.png byte copy; fig_B_knee.png cropped to its K2 panel (x 0–940, y 95–728 px).")

# B2 track-B GPs
s, k = slide("B2 · Track-B GP study: R4's LOO RMSE ratio is still 1.0 at n = 44 → 48 under v2 (non-monotone), N4 converges; the repeated-CV criterion (iv) per objective",
             "fig_trackB_training_curves_v2.png (R4, N4 crop), fig_trackB_cv6.png (suptitle cropped) (71); gp_trackB_summary.csv")
assert k == SL["B2"], k
figure(s, FIGS / "fig_trackB_training_curves_v2_R4N4.png", Inches(0.3), Inches(1.05), Inches(4.3), Inches(5.9), k, show_path=False)
figure(s, FIGS / "fig_trackB_cv6_panels.png", Inches(4.7), Inches(1.05), Inches(8.3), Inches(3.3), k, show_path=False)
bullets(s, Inches(4.75), Inches(4.45), Inches(8.25), Inches(2.55), [
    f"Criterion (iv) (pooled 480 held-out points, 10 partitions × 6 folds): V1 house {g[('V1', 'house')]['cv']:.3f} / {g[('V1', 'house')]['cvz']:.3f} (rms z just under the 0.7 bar), "
    f"V1 v2 {g[('V1', 'v2')]['cv']:.3f} / {g[('V1', 'v2')]['cvz']:.2f}, E1 v2 {g[('E1', 'v2')]['cv']:.3f} / {g[('E1', 'v2')]['cvz']:.2f}, R4 house {g[('R4', 'house')]['cv']:.3f} / {g[('R4', 'house')]['cvz']:.2f}, "
    f"R4 v2 {g[('R4', 'v2')]['cv']:.3f} / {g[('R4', 'v2')]['cvz']:.2f}, N4 v2 {g[('N4', 'v2')]['cv']:.3f} / {g[('N4', 'v2')]['cvz']:.2f}.",
    "Posterior sd in B_j units (fig_trackB_uncertainty.png, not shown): R4 latent sd / B_j 0.15 in hull, 0.20 outside, 0.37 at the vertices, never above 1 (the bar is 4× its σ_c); "
    "N4 0.22 / 0.39 / 1.53 (max 1.85).",
    "Left: training-size curves for the two new objectives (LOO RMSE ratio, NLPD, cov95 / n with the binomial 90 % region, inferred noise / σ_c); black = the selected arm.",
], size=13, space_after=4)
F.text_has(F.P["tbmd"], "its LOO RMSE ratio is still 1.0 at n = 44 → 48 under v2 with a non-monotone curve")
notes(s, SRC_LINES[k] + ". Uncertainty numbers: TRACK_B_GP_BO.md §1.2 (asserted); CV: gp_trackB_summary.csv cv6_*. Figures: crop (R4, N4 columns + legend strip); "
         "fig_trackB_cv6.png with its clipped suptitle cropped off (y 55–572 px).")

# B3 batch size
s, k = slide(f"B3 · Batch-size study (70, EMULATOR): HV per PCM run is flat over q = 4–16 at 48 new runs (|Δ| ≤ {F.D48:.4f}); "
             f"one round reaches more with bigger q ({F.R1HV[4]:.3f} → {F.R1HV[16]:.3f})",
             "batch_size_E_summary.csv, _queue.csv, _calibration.csv; BATCH_SIZE_E.md §0, §2; fig_batch_size_mmB.png (b, c, d)")
assert k == SL["B3"], k
figure(s, FIGS / "fig_batch_size_mmB_b.png", Inches(0.3), Inches(1.05), Inches(4.4), Inches(2.9), k, show_path=False)
rows = [["q (mmB truth)", "one round HV", "16 new runs", "48 new runs", "Δ vs q = 8 at 48", "V1 regret after r1 (B)", "core-h / round (fast / slow)", "two arms: tasks / slots"]]
for q_ in (4, 8, 12, 16):
    r_ = F.bss.loc[("mmB", q_)]; qq = F.bsq.loc[q_]
    b16 = r_["b16_hv_frac_mean"]
    rows.append([str(q_), f"{r_['r1_hv_frac_mean']:.3f}", "—" if b16 != b16 else f"{b16:.3f}", f"{r_['b48_hv_frac_mean']:.4f}", MINUS(float(r_["b48_delta_vs_q8_mean"]), 4),
                 f"{r_['pm_opt_V1_regret_B_r1_mean']:.3f}", f"{qq['coreh_per_round_fast']:.0f} / {qq['coreh_per_round_slow']:.0f}", f"{int(qq['tasks_two_tracks'])} / {int(qq['slots_two_tracks'])}"])
table(s, Inches(4.85), Inches(1.1), Inches(8.15), rows, col_widths=[0.9, 1.0, 0.95, 1.0, 1.15, 1.2, 1.3, 1.1], size=13, row_h=Inches(0.42))
figure(s, FIGS / "fig_batch_size_mmB_cd.png", Inches(0.3), Inches(4.0), Inches(7.6), Inches(3.0), k, show_path=False)
bullets(s, Inches(8.05), Inches(3.9), Inches(4.95), Inches(3.1), [
    "DECISION q = 12 on both arms (BO statistics ACCEPT WITH NOTES · budget / execution ACCEPT WITH NOTES); the executor's first pick was 16.",
    f"P(all 12 fast) {F.PFAST:.3f} per arm; the round ends with its slowest task: wall {F.WALLH[0]} / {F.WALLH[1]} h; for a 02:00 submission 08:30 / 14:48.",
    f"q-scaled gates at 12: C2 cov95 ≤ {F.C2_12}, C3 n3 ≥ {F.C3_12}; the q = 8 constants would be disabled at q = 12 (false alarm 1.6e-08).",
    "Prompt 21's 'batch 8' evidence was a smoke, not a study.",
], size=13, space_after=4)
notes(s, SRC_LINES[k] + ". Table: batch_size_E_summary.csv (variant mmB: r1_hv_frac_mean, b16_hv_frac_mean, b48_hv_frac_mean, b48_delta_vs_q8_mean, "
         "pm_opt_V1_regret_B_r1_mean) and batch_size_E_queue.csv (coreh_per_round_fast / slow, tasks / slots two tracks, p_all_fast, round_wall_h). "
         f"Title: |Δ| ≤ {F.D48:.4f} = the largest |b48_delta_vs_q8_mean| over both truths (BATCH_SIZE_E.md: '≤ 0.0034 … on either truth'); 0.872 → 0.974 = "
         "r1_hv_frac_mean at q = 4 and 16 on mmB (panel b). Decision, votes, first pick, smoke: BATCH_SIZE_E.md §0 / §3 (asserted). Figure: panels (b), (c), (d) cropped.")

# B4 prompt-72 code changes
s, k = slide(f"B4 · Prompt 72 machinery (55 Part B): eleven D-items as code, {F.N_TESTS} tests green, one review BLOCKER fixed before submission",
             "PROGRESS.md prompt 72 phases 1 / 2a / 2a.1 / 2b; plan AMENDMENT 2026-12-01; git log c1b1dd3..c98e8e1")
assert k == SL["B4"], k
bullets(s, Inches(0.45), Inches(1.15), Inches(12.4), Inches(5.85), [
    "Phase 1 (009f8af): per-arm overrides (objectives / configs / design space); Part B asserts + pre-flight per arm; q-general gates with C2 / C3 by q (D11); "
    "re-proposal rule with one re-optimisation and replicate slots (D4); replicate-C2 reading (D5); posterior-mean incumbents + knee (D6); HOLD_FOR_KAY after round 1 (D10); "
    "-w n on every qsub; idempotent grade; R3 / N3 / N1_off round flags (D9; via pool_row — the live pool_full_metrics.json lacks them); τ_res in the ledger (D8); "
    "cross-arm duplicate report (D7); real-loader ingest test on a fake __ALL__ wave; stale text (item 9); tests 54 → 64.",
    f"Phase 2a (3160241): q = {F.Q}, part B, seed_ids [0], hold_after_round 1; D1 E-D7 = {F.ED7}; plan AMENDMENT 2026-12-01; arm A init + r1 proposal.",
    "Phase 2a.1 (2dc012e, machinery-review BLOCKER): the array qsub had no -o, so the collector's job-log glob would miss, identity.txt never written, C1 '0 of 12' → FAILED_r1. "
    "Fix: -o waves/<wave> -j y + a row-count assert before -t 1-q; test evaluates the collector's own JOBLOG line. Tests 66.",
    "Flock path (9dfae7e, b6b34d7, b2479f3): the CRC clone is a worktree (.git is a file) → git rev-parse --git-dir in the acquisition job, the collector template and the Python repo_lock.",
    f"Phase 2b (cce8a92): arm qnehvi_B = track B init (E1 · R4 · N4; configs from analysis/rts_rule_E/), pre-flight PASS, r1 proposal, D7 report (0 duplicates). Tests {F.N_TESTS} green (methods_E + emulator + rts_rule_E).",
    "Bot commits dbc0858 / 7bfd551: SUBMITTED markers after each qsub (16:15:43 / 17:07:41 -0500).",
], size=14, space_after=8)
notes(s, SRC_LINES[k] + ". Every line: PROGRESS.md prompt 72 section (asserted snippets) and git log (SHAs asserted as ancestors of c98e8e1). "
         "'89 tests' is the PROGRESS claim ('Tests 89 green'), cited, not re-run at build (prompt 73 §7 item 8).")

# B5 knee (67 B6 copy)
s, k = slide("B5 · Reference (deck 67 B6): on A's emulator all seven fronts share one knee vertex, 140+163+270+274 at pmax (1.711 TWh, $8,125.5M)",
             "analysis/emulator_E/figs/fig_knee_committed.png (68; crop as deck 67 v1.2 B6); KNEE_UNCERTAINTY_E.md §1")
assert k == SL["B5"], k
figure(s, FIGS / "fig_knee_committed_panels.png", Inches(0.3), Inches(1.08), Inches(12.7), Inches(4.6), k, show_path=False)
bullets(s, Inches(0.45), Inches(5.75), Inches(12.4), Inches(1.25), [
    "A's knee is non-dominated under all three truths (A, B, B′); B's K2 knee (110 on, 140 off) is dominated under A by 0.027 of A's front range (compare_AB_tables.md). "
    "A's r1 row 6 and B's r1 row 3 are these two knees; both are in flight.",
], size=13)
F.text_has(F.EMU / "KNEE_UNCERTAINTY_E.md", "The knee is one vertex, on every front.")
F.text_has(F.P["tbmd"], "A's K1 knee (140+163+270+274) is non-dominated under all three truths")
notes(s, SRC_LINES[k] + ". Figure: byte copy of analysis/emulator_E/figs/fig_knee_committed.png with the suptitle cropped (as deck 67 v1.2 B6). Knee dominance: TRACK_B_GP_BO.md §3.2 (asserted).")

# B6 full r1 tables
s, k = slide(f"B6 · The two round-1 design tables in full: arm A {F.NVERT['A']} vertices (gain {F.GAIN_TAU['A']:.1f} τ_res), arm B {F.NVERT['B']} vertices + 8 on the "
             f"140=0/274=1 face (gain {F.GAIN_TAU['B']:.1f} τ_res; different rulers)",
             "waves/<wave>/{design_matrix,predictions}.csv; r1_table_E.py --json (at build); ledgers (τ_res, HV_0)")
assert k == SL["B6"], k
text_box(s, Inches(0.35), Inches(1.05), Inches(6.1), Inches(0.26),
         f"Arm A (V1, E1): 0/12 in hull; 163 at pmax 12/12, 270 10/12; gain {F.GAIN_PCT['A']:.0f} % of HV_0",
         size=13, bold=True, color=ACCENT, space_after=0)
table(s, Inches(0.35), Inches(1.32), Inches(6.1), r1_rows("A"), col_widths=[0.42, 1.9, 0.7, 1.25, 1.3, 0.3], size=13, row_h=Inches(0.26))
text_box(s, Inches(6.55), Inches(1.05), Inches(6.5), Inches(0.26),
         f"Arm B: 0/12 in hull; 140 = 0, 274 = 1 on 12/12, 163 on {F.AT1['B']['163']}/12; gain {F.GAIN_PCT['B']:.0f} %",
         size=13, bold=True, color=ACCENT, space_after=0)
table(s, Inches(6.55), Inches(1.32), Inches(6.5), r1_rows("B"), col_widths=[0.42, 1.5, 0.7, 1.2, 1.3, 1.1, 0.28], size=13, row_h=Inches(0.26))
text_box(s, Inches(0.35), Inches(5.35), Inches(12.65), Inches(1.65), [
    (f"Predicted HV gain (posterior means added at R): A {F.GAIN['A'] / 1e13:.2f}e13 = {F.GAIN_TAU['A']:.1f} τ_res ({F.GAIN_PCT['A']:.0f} % of HV_0 {F.HV0_REAL['A'] / 1e14:.5f}e14); "
     f"B {F.GAIN['B'] / 1e12:.2f}e12 = {F.GAIN_TAU['B']:.1f} τ_res ({F.GAIN_PCT['B']:.0f} % of HV_0 {F.HV0_REAL['B'] / 1e13:.5f}e13); τ_res A {F.TAU_RES['A'] / 1e11:.3f}e11, B {F.TAU_RES['B'] / 1e11:.3f}e11 "
     f"(report-only rulers in different HV units — not comparable across arms). Distance to the 48 starts: A {F.DSTART['A'][0]:.2f}–{F.DSTART['A'][1]:.2f} u, B {F.DSTART['B'][0]:.2f}–{F.DSTART['B'][1]:.2f} u; "
     f"min pairwise distance A {F.MINPAIR['A']:.3f} / B {F.MINPAIR['B']:.3f} u; 0 cross-arm duplicates (nearest B12 ↔ A4 at {F.NEAREST_D:.3f} u). qNEHVI {F.QSEC_R1['A']:.1f} s (A) / {F.QSEC_R1['B']:.1f} s (B). u = 1 means pmax; ΣMW from design_matrix.csv pem_mw. "
     "'v' = exact box vertex.", {"size": 13}),
], size=13)
notes(s, SRC_LINES[k] + ". r1_table_E.py --json at build (u, vertex, hull, predicted gain, τ_res ratio), cross-checked against design_matrix.csv / predictions.csv; "
         "ΣMW printed from pem_mw (A row 9 = 1,286.52 → 1,287). 163-at-pmax for B = 9/12 from the design matrix (the plan amendment's arm-B paragraph says 10 of 12).")

# B7 CRC submission record
s, k = slide("B7 · CRC submission record: two arrays of 12 tasks, two collectors held on them, times from git and qstat",
             "waves/<wave>/SUBMITTED; git %ci of dbc0858 / 7bfd551; round_records.json proposed_at; admin PROGRESS (qstat; frozen)")
assert k == SL["B7"], k
rows = [["arm", "wave", "proposed (UTC → EST)", "array JID (12 tasks)", "collector JID", "SUBMITTED marker commit (git %ci)", "nodes (qstat, admin PROGRESS)"],
        ["A: qnehvi (V1, E1)", F.WAVE["A"], "19:57:35 → 14:57 EST", F.JID["A"][0], F.JID["A"][1], f"dbc0858 · {F.BOT['dbc0858']}", "all started 16:15:41 on d12chas350/348 + d32cepyc128, 4 slots each"],
        ["B: qnehvi_B (E1, R4, N4)", F.WAVE["B"], "22:00:08 → 17:00 EST", F.JID["B"][0], F.JID["B"][1], f"7bfd551 · {F.BOT['7bfd551']}", "all started on d32cepyc127"]]
table(s, Inches(0.35), Inches(1.15), Inches(12.65), rows, col_widths=[1.6, 2.1, 1.5, 1.2, 1.0, 2.3, 2.95], size=13, row_h=Inches(0.6))
bullets(s, Inches(0.45), Inches(3.3), Inches(12.4), Inches(3.7), [
    f"{SUBMIT}: the arrays started within the marker's minute (A 16:15:41 per qstat). Before submission: 72 integrated into tx123; check-env PASS; dry-run showed exactly "
    f"array + collector; CRC clone synced to {F.TX123} after the 71 fix commit.",
    f"Landing window {F.LANDING_WINDOW}; first A run landed ≈ {F.FIRST_LANDED} EST (≈ 4 h 40 min after the 16:15 start; strategy-session poll — an earlier draft said 21:55, a UTC/EST slip). "
    "Collector writes extracts/<wave>/COLLECTED; then `acquire_E.py run --arm <arm> --seed 0 --round 1 --no-submit --no-push` grades r1 and proposes r2 under HOLD_FOR_KAY.",
    "Stop now: `touch analysis/methods_E/<arm>/s0/STOP` on the CRC clone, then qdel the lane's JIDs (ROUND_LOG.md header).",
    "Date labels: both arms' ROUND_LOG.md headers cite 'AMENDMENT 2026-11-30, PROVISIONAL' and the plan's arm-B paragraph says 'local, 2026-12-01', while the plan block is "
    "'AMENDMENT 2026-12-01' and arm B's proposal is stamped 2026-11-30 22:00:08 UTC (17:00 EST; commit cce8a92 17:01 −0500) — inconsistencies, cited.",
], size=13, space_after=8)
F.text_has(F.ME / "qnehvi" / "s0" / "ROUND_LOG.md", "Stop NOW: `touch analysis/methods_E/qnehvi/s0/STOP` on the CRC clone, then qdel the lane's JIDs.")
F.text_has(F.PLAN, "after init (72 phase 2b, local, 2026-12-01)")
notes(s, SRC_LINES[k] + ". JIDs: SUBMITTED markers (asserted); times: round_records.json proposed_at (UTC) and git %ci (-0500); node lines: admin PROGRESS 11-30 "
         "entries (external; frozen in external_snippets.json). 20:55 = 16:15:43 + 4 h 40 min (prompt 73 §7 item 3, strategy poll). This deck used no ssh and read no extracts.")

# B8 / B10: landed-round backups, two slides per landed arm (generic; the arm-B pages carry the BO reviewer's reading)
def landed_backup(t, lab):
    L = F.LAND[t]; objs = L["objs"]; c = L["CAL"]
    s, k = slide(f"{lab} (1/2) · Arm {t} round 1 landed {L['collected_est']} EST: 12 of 12 in {L['wall_h'][0]:.1f}–{L['wall_h'][1]:.1f} h; HV gain "
                 + f"{L['gain_tau']:.{2 if t == 'B' else 0}f} τ_res = {100 * L['gain_frac']:.0f} % of predicted" + "; in band " + " · ".join(f"{o} {c[o]['cov95']}/12" for o in objs)
                 + (f" → C2 REVIEW on {', '.join(L['C2_on'])}" if L["C2_on"] else " → no C2"),
                 f"{F.ARM[t]}/s0/{{ledger,round_records}}.json + ROUND_LOG.md; waves/…{F.WAVE[t][10:]}/predictions.csv; extracts/…/wallclock.csv")
    if t == "B":
        assert k == SL["B8a"], k
    ncol = len(objs)
    cw = [0.45, 2.3, 0.9] + [9.0 / ncol] * ncol
    table(s, Inches(0.35), Inches(1.05), Inches(12.65), r1_rows_obs(t, [(i, "") for i in range(1, 13)], why=False), col_widths=cw, size=13, row_h=Inches(0.26))
    def _d(o, v):
        return f"{v / 1e6:.3f} TWh" if o == "V1" else (f"${v / 1e6:.1f}M" if o == "E1" else f"{v:,.0f}")
    bests = "; ".join(f"{o} row {L['best'][o][0]} {_d(o, L['best'][o][1])} = {_d(o, L['best'][o][2])} below the start ideal {_d(o, F.YMIN[o])}"
                      for o in objs if L["best"][o] is not None) or "none"
    lines = [
        (f"Calibration at q = 12 (ledger): " + " · ".join(f"{o} rms z {c[o]['rms_z']:.2f}, mean z {MINUS(c[o]['mean_z'], 2)}, {c[o]['cov95']}/12 inside the 95 % band, {c[o]['n_abs_z_gt3']} with |z| > 3" for o in objs)
         + f". Gates: C2 cov95 ≤ {F.C2_12} → " + (f"fired on {', '.join(L['C2_on'])} (REVIEW only)" if L["C2_on"] else "not fired") + f"; C3 n|z| > 3 ≥ {F.C3_12} → "
         + ("fired" if L["C3"] else "not reached") + ". Guardrails R3 / N3 / N1_off: no flag; SUSPECT 0; no HALT.", {"size": 13}),
        (f"HV at R: {F.HV0_REAL[t]:.4e} → {L['hv']:.4e} (n = {L['n']}); realized gain {L['gain']:.2e} = {L['gain_tau']:.2f} τ_res vs predicted {F.GAIN[t]:.2e} = {F.GAIN_TAU[t]:.1f} τ_res"
         + f" ({100 * L['gain_frac']:.0f} %)" + f". New bests: {bests}. Timeline: tasks started {L['start_est']} EST, last ended {L['end_est']}, COLLECTED committed {L['collected_est']} "
         f"({L['collected_sha']}), graded + r2 proposed {L['graded_est']} ({L['graded_sha']}).", {"size": 13}),
    ]
    if t == "A":
        lines.append((f"Posterior-mean front after r1 (ROUND_LOG r2 incumbents): {L['front_n']} designs = all {L['front_r1']} r1 designs + {', '.join(L['front_n0'])}; r1 row 7 (the new best V1) "
                      f"is its lowest-V1 end. The K1+K2 knee moved from n0_E:17 (pre-round GP) to r1 row {L['knee']['row']} = 163+270+274 at pmax ({L['knee']['MW']:,.0f} MW; V1 {L['knee']['V1_TWh']:.3f} TWh / "
                      f"E1 ${L['knee']['E1_M']:,.1f}M) — one round, one lane; the 68 emulator knee was 140+163+270+274. Rows 1 and 11 (163+270 only, 274 = 0): observed curtailment above the "
                      f"prediction (V1 z {L['Z'][0, 0]:+.2f} / {L['Z'][10, 0]:+.2f}); A's best E1 ${L['best']['E1'][1] / 1e6:,.1f}M is ${(F.BL['best']['E1'][1] - L['best']['E1'][1]) / 1e6:.1f}M below arm B's r1 best. "
                      f"Timeline: the six runs on the slow group ended {L['end_est']} EST.", {"size": 13, "color": MUTED}))
    if t == "B":
        lines.append((f"BO review of arm B r1 (11-30; the reviewer's reading): N4's miss is a mean-shift from over-smoothness, not band width — lengthscales 5.3–7.4 u on sites 110/140/146/163, extrapolated into the "
                      f"u_110 = 0 corner the starts never sampled ({F.BL['starts_low_110_140']}/48 with u_110, u_140 < 0.2): the five u_110 = 0 rows average N4 z {F.BL['z_N4_u110_0']:+.1f}, the six u_110 = 1 rows ≈ {F.BL['z_N4_u110_1']:+.1f}. "
                      f"R4's miss is rows 4 and 6 (+327 on/offs at the lowest-MW design, 996 MW); the other ten have rms z {F.BL['r4_rms_other']:.2f} (reviewer: 0.95). {F.BL['r1_in_r2_nd']} of 12 r1 designs enter the r2 non-dominated set. "
                      f"Full text and the recommendation: notes, slide {SL['decision']}." + (" Prompt 74 ran criterion (iv) at n = 60: FAIL for R4 and N4 (B9)." if F.CV60 is not None else ""), {"size": 13, "color": MUTED}))
    text_box(s, Inches(0.35), Inches(4.62), Inches(12.65), Inches(2.4), lines, size=13, space_after=4)
    notes(s, SRC_LINES[k] + ". Observed = round_records.json r1 'realized' (collected pool rows; = ROUND_LOG incumbents 'observed'); predicted = predictions.csv; z recomputed; "
             "rms z / mean z / cov95 / n|z|>3 asserted equal to the ledger calibration block (ASSERTIONS.md). Gain, τ_res ratio, flags, C2/C3: ledger entry round 1. Start ideals: "
             "rts_criteria_E_candidates.csv y_min. Times: wallclock.csv epochs (America/New_York) and git %ci of the COLLECTED / graded bot commits." + (" " + REV if t == "B" else ""))
    # (2/2) the r2 proposal, held
    r2 = L["r2"]
    s, k = slide(f"{lab} (2/2) · Arm {t} round 2 proposed on n = 60 and HELD (HOLD_FOR_KAY): 12 designs, {L['r2_vertex']} exact vertices; refit noise / σ_c "
                 + ", ".join(f"{o} {r2['fit_info'][o]['noise_over_sigma_c']:.2f}" for o in objs if "noise_over_sigma_c" in r2["fit_info"][o]),
                 f"{F.ARM[t]}/s0/round_records.json (r2), HOLD_FOR_KAY_r2.md; waves/…{F.WAVE2[t][10:]}/{{design_matrix,predictions}}.csv, HOLD marker")
    if t == "B":
        assert k == SL["B8b"], k
    rows = [["#", "u (110 … 274)", "ΣMW"] + [f"{UNITS[o][0]} pred ± sd" for o in objs] + ["v"]]
    for i in range(1, 13):
        u_ = L["r2_u"][i - 1]; p_ = L["r2_pred"].loc[i]
        rows.append([str(i), ustr(u_), f"{float(L['r2_dm'].loc[i, 'pem_mw']):,.0f}"]
                    + [f"{UNITS[o][1](p_[f'{o}_pred_mean'])} ± {UNITS[o][1](p_[f'{o}_pred_sd']) if o != 'E1' else f'{p_[f'{o}_pred_sd'] / 1e6:.1f}'}" for o in objs]
                    + ["Y" if bool(np.all((u_ <= 1e-9) | (u_ >= 1 - 1e-9))) else ""])
    table(s, Inches(0.35), Inches(1.05), Inches(12.65), rows, col_widths=[0.45, 2.5, 0.9] + [8.4 / ncol] * ncol + [0.4], size=13, row_h=Inches(0.26))
    iii = ("(iii) R4 refit criterion (iv) at n = 60: RUN — FAIL for R4 and N4 (prompt 74, B9) → B stays HELD; the BO reviewer's CONTINUE was conditional on (iv) and does not hold."
           if (t == "B" and F.CV60 is not None) else "(iii) R4 refit criterion (iv) at n = 60: manual, not run → stays HELD until Kay reads this." if t == "B" else "(iii) does not apply to arm A.")
    text_box(s, Inches(0.35), Inches(4.62), Inches(12.65), Inches(2.4), [
        (f"Proposed {r2['proposed_at'][11:19]} UTC = {L['graded_est']} EST on the n = 60 refit (acq seed {r2['acq_seed']}, qNEHVI {r2['qnehvi_seconds']:.1f} s); refit LOO rms z "
         + " · ".join(f"{o} {r2['loo_rms_z'][o]:.2f}" for o in objs) + ". Re-proposal radius 0.05 u: no re-optimisation, no replicate slots; cross-arm duplicates 0.", {"size": 13}),
        ("HOLD (D10): `submit_ready_E.sh` submits nothing for this lane while `s0/HOLD_FOR_KAY_r2.md` and the wave's `HOLD_FOR_KAY` marker exist; the array exits 1 on the marker. "
         "Release = Kay: `git mv` the lane file to `HOLD_r2_RELEASED.md`, `git rm` the wave marker, commit, push, record the decision in PROGRESS.md, then `submit_ready_E.sh --no-hold`.", {"size": 13}),
        (f"Against decision row (2): (i) " + ", ".join(f"{o} {c[o]['cov95']}/12 {'FAIL' if c[o]['cov95'] <= F.C2_12 else 'pass'}" for o in objs)
         + f"; (ii) {L['gain_frac']:.2f} {'PASS' if L['gain_frac'] >= 0.5 else 'FAIL'}; " + iii, {"size": 13, "bold": True, "color": ACCENT}),
    ], size=13, space_after=4)
    F.text_has(F.ME / F.ARM[t] / "s0" / "HOLD_FOR_KAY_r2.md", "`bash analysis/methods_E/submit_ready_E.sh --no-hold`")
    notes(s, SRC_LINES[k] + ". Designs: round_records.json round 2 designs_u (asserted 12 × 6) and the r2 wave's design_matrix.csv (pem_mw); predictions: that wave's "
             "predictions.csv; fit_info / loo_rms_z / qnehvi_seconds / acq_seed: the round-2 record; HOLD mechanics and release: HOLD_FOR_KAY_r2.md (asserted). Nothing here was submitted.")


landed_backup("B", "B8")

# B9: prompt 74 — criterion (iv) at n = 60 for arm B
if F.CV60 is not None:
    cv = F.CV60
    s, k = slide(f"B9 · Criterion (iv) at n = 60 for arm B (prompt 74): no committed definition passes — R4 house cov {cv[('R4', 'house')]['cv6_cov95']:.3f} / rms z "
                 f"{cv[('R4', 'house')]['cv6_rms_z']:.2f}, N4 v2 {cv[('N4', 'v2')]['cv6_cov95']:.3f} / {cv[('N4', 'v2')]['cv6_rms_z']:.2f}; the 12 r1 rows are the problem",
                 "analysis/rts_rule_E/cv6_n60_B.{csv,md}, cv6_n60_B_points.csv, figs/fig_cv6_n60_B.png (prompt 74, tx123 f9e1756)")
    assert k == SL["B9"], k
    figure(s, FIGS / "fig_cv6_n60_B.png", Inches(0.3), Inches(1.0), Inches(12.7), Inches(2.75), k, show_path=False)
    rows = [["objective · fit", "role", "cov95", "rms z", "r1 cov", "r1 rms z", "n0 cov", "(iv)"]]
    for key_ in (("R4", "house"), ("N4", "v2"), ("E1", "v2"), ("N4", "v2tight")):
        r_ = cv[key_]
        rows.append([f"{key_[0]} · {key_[1]}", str(r_["role"]), f"{r_['cv6_cov95']:.3f}", f"{r_['cv6_rms_z']:.2f}", f"{r_['r1_cov95']:.3f}", f"{r_['r1_rms_z']:.2f}", f"{r_['n0_cov95']:.3f}",
                     "PASS (on bar)" if bool(r_["pass_iv"]) else "FAIL"])
    table(s, Inches(0.35), Inches(3.8), Inches(7.6), rows, col_widths=[1.45, 1.0, 0.72, 0.72, 0.78, 0.9, 0.78, 1.45], size=13, row_h=Inches(0.33))
    n4 = cv[("N4", "v2")]
    bullets(s, Inches(8.1), Inches(3.75), Inches(4.9), Inches(1.75), [
        f"The E1 v2 control also fails ({cv[('E1', 'v2')]['cv6_cov95']:.3f} / {cv[('E1', 'v2')]['cv6_rms_z']:.2f}; its r1 rows are fine, {cv[('E1', 'v2')]['r1_cov95']:.3f}): part of the shift is the harder fold geometry at n = 60 (10 held out, 50 trained).",
        f"N4 tighter-prior diagnostic: {cv[('N4', 'v2tight')]['cv6_cov95']:.3f} = {cv[('N4', 'v2tight')]['cv6_cov95'] * 600:.0f} vs {n4['cv6_cov95'] * 600:.0f} of 600 covered — one point, on the bar; not a commit candidate.",
    ], size=13, space_after=3)
    bullets(s, Inches(0.45), Inches(5.55), Inches(12.5), Inches(1.5), [
        f"The 12 r1 rows are the problem, not the 48 starts: N4 v2 covers {n4['n0_cov95']:.3f} of the n0 held-out points but {n4['r1_cov95']:.3f} of the r1 points (rms z {n4['r1_rms_z']:.2f}, max |z| {n4['r1_max_abs_z']:.2f}); "
        f"R4 house r1 coverage {cv[('R4', 'house')]['r1_cov95']:.3f}, rms z {cv[('R4', 'house')]['r1_rms_z']:.2f}; r1 run_index 1 (u = 1, 0, .41, 1, 1, 1) has z {MINUS(F.CV60_RI1[1], 1)} to {MINUS(F.CV60_RI1[0], 1)} in every partition (mean {MINUS(F.CV60_RI1[2], 1)}).",
        f"N4 lengthscales shorten from n = 48 to 60 (geomean {n4['ls_u_geomean_n48']:.2f} → {n4['ls_u_geomean_n60']:.2f} u; site 140 {n4['ls_u_140_n48']:.2f} → {n4['ls_u_140_n60']:.2f}) and the inferred noise rises "
        f"{n4['noise_sd_raw_n48']:.1f} → {n4['noise_sd_raw_n60']:.1f} line-h: the model is adjusting to a region (274 = pmax, 140 = 0, 163 mostly 1) that the Sobol starts cover thinly. LOO at n = 60 is in band for all.",
        "Consequence for row (2)(iii): FAIL → B's r2 stays HOLD_FOR_KAY; the reviewer's CONTINUE was conditional on (iv) and does not hold. A tighter prior does not recover coverage; next: more starts in the r1 region or a 110 × 270 term (reviewer).",
    ], size=13, space_after=2)
    F.text_has(F.P["cv60md"], "LOO at n = 60")
    notes(s, SRC_LINES[k] + ". Table: cv6_n60_B.csv (cv6_cov95, cv6_rms_z, r1_cov95, r1_rms_z, n0_cov95, pass_iv; 10 partitions × 6 folds × 10 held out = 600 points; "
             "numpy default_rng(71)); lengthscales / noise: ls_u_*_n48 / _n60, noise_sd_raw_n48 / _n60; run_index 1: cv6_n60_B_points.csv (key methods_E_qnehviB_s0_r1:1, 10 partitions, "
             "mean z asserted ≈ −3.5); readings: cv6_n60_B.md §Reading (asserted). Figure: byte copy of figs/fig_cv6_n60_B.png.")

if F.AL is not None:
    landed_backup("A", "B10")

# Appendix A (three slides)
verdict = {"8ec3817": "69 stage 1", "0a2afbc": "69 stage 2", "46e30d0": "69 acceptance: stats · audience ACCEPT WITH NOTES, power systems REJECT → B′",
           "b1e0c5b": "70 study (first pick q = 16)", "73f0cad": "70 acceptance ×2 ACCEPT WITH NOTES → q = 12",
           "009f8af": "72 phase 1 (tests 54 → 64)", "3160241": "72 phase 2a: arm A r1 — BO stats GO", "2dc012e": "72 2a.1: machinery review NO-GO → BLOCKER fixed",
           "dbc0858": "ARM A SUBMITTED (bot)", "2363c87": "71 — acceptance ×2 ACCEPT WITH NOTES", "cce8a92": "72 phase 2b: arm B r1 — BO review GO (89 tests)",
           "7bfd551": "ARM B SUBMITTED (bot)", "c98e8e1": "71 acceptance fixes (random floor etc.)", "240fc95": "67 v1.2 deck (68 figures)"}
rowsA = [[h, when[5:19], subj if len(subj) <= 70 else subj[:67] + "…", verdict.get(h, "")] for h, when, subj in reversed(F.GITLOG)]
assert all(when.endswith("-0500") for _, when, _ in F.GITLOG)
for part, chunk in ((1, rowsA[:7]), (2, rowsA[7:14]), (3, rowsA[14:])):
    s, k = slide(f"Appendix A ({part}/3): process log — SHA · commit time (git %ci, 2026, EST) · subject · review / event; oldest first",
                 "git log --format='%h %ci %s' c1b1dd3..c98e8e1; reviews: admin PROGRESS 11-30 (frozen); prompts 69–72 review sections")
    table(s, Inches(0.35), Inches(1.1), Inches(12.65), [["SHA", "time (git %ci)", "subject", "review / event"]] + chunk,
          col_widths=[0.9, 1.55, 6.4, 3.8], size=13, row_h=Inches(0.42))
    if part == 3:
        text_box(s, Inches(0.45), Inches(4.6), Inches(12.4), Inches(2.3), [
            ("Pre-execution reviews: 68: 0 (strategy look); 69: 3 (GP/statistics · power systems · exec-feasibility); 70: 3 (BO statistics · audience · CRC/exec); "
             "71: 2 (execution feasibility · GP/BO statistics); 72: 2 (CRC/SGE execution · BO machinery) + 1 proposal review per arm + 1 machinery review. "
             "Acceptance: 69: 3 readings; 70: 2; 71: 2. At least three rate-limit interruptions (two strategy handoffs, the 71 executor); executors resumed from saved state. "
             "All times are git commit times (-0500); the admin board's '12-01 hh:xx' labels are the strategy session's own clock and are not used here.", {"size": 13, "color": MUTED}),
        ], size=13)
    notes(s, SRC_LINES[k] + ". SHAs and times: git log on ercot/tx123 (19 commits c1b1dd3..c98e8e1; all asserted). Review labels: admin PROGRESS 11-30 entries and the prompts' "
             "v1 → v1.1 review headers (asserted, external snippets frozen).")

# Appendix B checklist
s, k = slide("Appendix B: the 55 Part B checklist (EMULATOR_BO.md §8, 13 items) after prompt 72 — all 13 closed, six of them PROVISIONALLY (D-items)",
             "EMULATOR_BO.md §8; plan AMENDMENT 2026-12-01 (D1–D11); PROGRESS.md prompt 72 phases; admin PROGRESS (check-env)")
y = 1.1
for num, txt, st, how in F.CHK13:
    col = GREEN if st == "DONE" else AMBER
    chip(s, Inches(0.4), Inches(y + 0.04), Inches(1.9), Inches(0.36), st, col, size=13)
    text_box(s, Inches(2.4), Inches(y), Inches(10.6), Inches(0.44), f"{num}. {txt} — {how}", size=13, anchor=MSO_ANCHOR.MIDDLE)
    y += 0.45
notes(s, SRC_LINES[k] + ". Items 1–13 from EMULATOR_BO.md §8 (asserted header + item 13); closure evidence: plan AMENDMENT 2026-12-01 D-items and PROGRESS.md "
         "prompt 72 phase 1 / 2a / 2a.1 / 2b lines (asserted). 'PROV.' = closed by Kay's 11-30 overnight instruction, PI to ratify; item 10's dry round was "
         "aligned but not re-run (25 min); item 12 deferred by D7 (both arms run in full; 0 duplicates found).")

# Appendix C: amendment verbatim
paras = [p_ for p_ in F.AMEND_TEXT.split("\n") if p_.strip()]
chunks, cur, cur_len = [], [], 0
for p_ in paras:
    L_ = max(1, len(p_) // 150 + 1)
    if cur and cur_len + L_ > 20:
        chunks.append(cur); cur, cur_len = [], 0
    cur.append(p_); cur_len += L_
chunks.append(cur)
for i, ch in enumerate(chunks, 1):
    s, k = slide(f"Appendix C ({i}/{len(chunks)}): ERCOT_BO_PLAN.md AMENDMENT 2026-12-01, verbatim", "ERCOT_BO_PLAN.md (the block from its header to the next '## ')")
    text_box(s, Inches(0.45), Inches(1.1), Inches(12.4), Inches(5.9), [(p_, {"size": 13}) for p_ in ch], size=13, space_after=4)
    extra = ""
    if any(p_.startswith("**Arm A") for p_ in ch):
        extra = (f" Discrepancy: this paragraph quotes the init-time LOO rms z (V1 {F.LOOZ_INIT['V1']:.2f}; round_records.json); slide {SL['gp']} prints the committed "
                 f"csv value {g[('V1', 'house')]['rmsz']:.2f} (gp_trackB_summary.csv). Also '10 of 12 have 270 at pmax' is confirmed by the design matrix (10/12).")
    if any(p_.startswith("**Arm B") for p_ in ch):
        extra = (f" Discrepancies: 'local, 2026-12-01' vs round_records proposed_at 2026-11-30T22:00:08Z (17:00 EST) and commit cce8a92 17:01 −0500 (a date-label "
                 f"inconsistency, like the ROUND_LOG headers); R4 init-time LOO rms z {F.LOOZ_INIT['R4']:.2f} vs the committed csv {g[('R4', 'house')]['rmsz']:.2f} (slide {SL['gp']}); "
                 f"'10 of 12 have 163 at pmax' vs the design matrix's {F.AT1['B']['163']}/12 (B6).")
    notes(s, SRC_LINES[k] + ". Verbatim text (markdown markers kept). Split by length only." + extra)

# Appendix D review verdicts
s, k = slide("Appendix D: review verdicts — every reviewer, every round (prompts 68–72)",
             "RTS_RULE_SELECTION.md §3 (69); BATCH_SIZE_E.md §0 (70); admin PROGRESS 11-30 (71, 72; frozen); prompts' review sections")
revrows = [[p_, v_[0], ("3 readings" if p_ == "69" else v_[1]), v_[2] + (" (pre-§7 wording; see the overlap-check backup B0b)" if p_ == "71" else "")]
           for p_, v_ in F.REVIEWS.items()]
table(s, Inches(0.35), Inches(1.1), Inches(12.65), [["prompt", "pre-execution reviews", "acceptance", "verdicts"]] + revrows,
      col_widths=[0.8, 3.0, 1.6, 7.25], size=13, row_h=Inches(0.85))
text_box(s, Inches(0.45), Inches(6.35), Inches(12.4), Inches(0.6), [
    ("Prompt 73 (this deck): storyboard fact-check + PI-persona review before the build (§6, §7 applied); post-build fact-check, PI persona and consistency QA "
     "→ FIX THEN SHIP, applied as v1.1.", {"size": 13, "color": MUTED}),
], size=13)
notes(s, SRC_LINES[k] + ". 69: RTS_RULE_SELECTION.md §3 acceptance votes (verbatim, asserted) — three reviewer readings: 2 accept with notes, 1 reject → B′. "
         "70: BATCH_SIZE_E.md §0 decision line. 71 / 72: admin PROGRESS 11-30 entries (asserted; external snippets frozen); the 71 line reproduces the acceptance "
         "reviewers' wording ('inside the random-vertex band') which predates the §7 band recomputation (B0b). Pre-execution counts: the prompts' v1 → v1.1 headers (asserted).")

# =============================================================================
# write
# =============================================================================
scripts_pass(prs)
out = HERE / ARGS.out
prs.save(out)
F.save_frozen()
copies = {name: (src, MF.src_commit(src), MF.md5(src)) for name, src in MF.COPIES.items()}
with open(HERE / f"FIGURES_USED{SUF}.md", "w") as fh:
    fh.write(f"# Figures used in {ARGS.out} (slide → path, origin; tx123 {F.TX123})\n\n")
    seen = set()
    for sl, p in L.FIGURES_USED:
        name = Path(p).name
        if (sl, name) in seen:
            continue
        seen.add((sl, name))
        if name in MF.CROPS:
            srcname, what = MF.CROPS[name]
            src, com, h = copies[srcname]
            origin = f"CROPPED from `{src.relative_to(F.REPO)}` @ {com} ({what}); no pixel redrawn"
        elif name in copies:
            src, com, h = copies[name]
            origin = f"COPIED byte for byte from `{src.relative_to(F.REPO)}` @ {com} (md5 {h})"
        else:
            origin = "NEW, make_ab_figs.py equations() (pre_can mathtext recipe; numbers from ab_facts.py)"
        fh.write(f"- slide {sl}: `figs/{name}` — {origin}\n")
    if L.MISSING:
        fh.write("\n## Missing at build time\n\n" + "\n".join(f"- `{m}`" for m in L.MISSING) + "\n")
with open(HERE / f"SLIDE_TEXT{SUF}.md", "w") as fh:
    fh.write(f"# {ARGS.out} — slide text, source line and speaker notes (results {ARGS.results})\n\n")
    for i, sl in enumerate(prs.slides, 1):
        fh.write(f"## Slide {i}\n\n**Source line:** {SRC_LINES.get(i, '')}\n\n")
        for sh in sl.shapes:
            if sh.has_text_frame and sh.text_frame.text.strip() and sh.text_frame.text.strip() != "#":
                for para in sh.text_frame.paragraphs:
                    t = "".join(r.text for r in para.runs).strip()
                    if t and not t.startswith("Source: "):
                        fh.write(t + "\n")
                fh.write("\n")
            if sh.has_table:
                for r in sh.table.rows:
                    fh.write("| " + " | ".join(c.text_frame.text.replace("\n", " ") for c in r.cells) + " |\n")
                fh.write("\n")
        if sl.has_notes_slide and sl.notes_slide.notes_text_frame.text.strip():
            fh.write("**Notes:** " + sl.notes_slide.notes_text_frame.text.strip() + "\n\n")
with open(HERE / f"OUTLINE{SUF}.md", "w") as fh:
    fh.write(f"# ERCOT A-vs-B selection deck — outline (prompt 73 {'v1.3' if F.CV60 is not None else 'v1.2'}: landed rounds, {DATE}; {ARGS.out}; results {ARGS.results}; data state {F.TX123})\n\n")
    fh.write("Built by `make_ab_deck.py` on `deck_lib.py` (byte copy of pi_overnight_1124's) and the ND group-meeting template. Slides 1–10 = main "
             "(title · answer · track-B walk · agreement/threshold · where they disagree · GPs · submitted-before-ratification (sunk vs decide) · real round "
             "(look-first rows; arm B predicted → observed) · what this cannot show · decision page); slide 11 = Backup divider; B0a (math), B0b (emulator overlap check), B0–B7, "
             "B8 (2 slides: arm B round 1 landed, r2 held)" + (", B9 (criterion (iv) at n = 60, prompt 74)" if F.CV60 is not None else "") + (", B10 (2 slides: arm A round 1 landed)" if F.AL is not None else "")
             + "; Appendices A (3 slides), B, C (verbatim amendment, 5 slides), D.\n\n")
    fh.write(f"## Slide list (as built, {len(prs.slides)} slides)\n\n| # | Title | Figures | Source line |\n|---|---|---|---|\n")
    counts = {}
    for sl_, _ in L.FIGURES_USED:
        counts[sl_] = counts.get(sl_, 0) + 1
    for i, sl in enumerate(prs.slides, 1):
        t = sl.shapes.title.text_frame.text if sl.shapes.title is not None else ""
        if not t:
            texts = [sh.text_frame.text.strip() for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip() not in ("", "#")]
            t = texts[1] if len(texts) > 1 else texts[0]
        fh.write(f"| {i} | {t} | {counts.get(i, 0)} | {SRC_LINES.get(i, '')} |\n")
with open(HERE / f"ASSERTIONS{SUF}.md", "w") as fh:
    fh.write("# Build-time assertions (ab_facts.py + make_ab_deck.py; every one passed at build)\n\n")
    fh.write(f"Data state: ercot/tx123 {F.TX123}; results {ARGS.results}; r1 tables from r1_table_E.py --json at build.\n\n")
    fh.write("\n".join(f"- {c}" for c in F.CHECKS) + "\n")
    if F.WARNINGS:
        fh.write("\n## Warnings\n\n" + "\n".join(f"- {w}" for w in F.WARNINGS) + "\n")
print("wrote", out, "slides:", len(prs.slides), "missing figures:", len(L.MISSING), "assertions:", len(F.CHECKS))
