"""Figures for the A-vs-B selection deck (prompt 73 v1.1): byte copies of committed figures, crops of them (no pixel
redrawn), and the slide-3 equation PNGs (pre_can mathtext recipe, as analysis/pi_overnight_1124/make_overnight_figs.py).

Run: /opt/anaconda3/bin/python make_ab_figs.py   (also called by make_ab_deck.py)
Every number inside an equation comes from ab_facts.py. Nothing else is drawn.
"""

from __future__ import annotations

import hashlib
import shutil
import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import ab_facts as F  # noqa: E402

FIGS = F.HERE / "figs"
FIGS.mkdir(exist_ok=True)
plt.rcParams.update({"font.weight": "bold", "axes.labelweight": "bold", "axes.titleweight": "bold", "mathtext.fontset": "cm"})
OV = F.E / "analysis" / "pi_overnight_1124" / "figs"      # 67's committed equation PNGs (rule v2 lines; byte-copied)

COPIES = {
    "fig_clustermap_n0E.png": F.RTS / "figs" / "fig_clustermap_n0E.png",             # slide 5
    "fig_dropone_overlap.png": F.RTS / "figs" / "fig_dropone_overlap.png",           # slide 5
    "fig_trackB_parity_loo.png": F.RTS / "figs" / "fig_trackB_parity_loo.png",       # slide 7 (crop)
    "fig_AB_share.png": F.RTS / "figs" / "fig_AB_share.png",                         # slide 8
    "fig_batch_size_mmB.png": F.BS / "figs" / "fig_batch_size_mmB.png",              # slide 9 (panel b crop), B3 (c, d)
    "fig_B_hv.png": F.RTS / "figs" / "fig_B_hv.png",                                 # B1
    "fig_B_knee.png": F.RTS / "figs" / "fig_B_knee.png",                             # B1
    "fig_trackB_training_curves_v2.png": F.RTS / "figs" / "fig_trackB_training_curves_v2.png",  # B2 (crop)
        "fig_trackB_cv6.png": F.RTS / "figs" / "fig_trackB_cv6.png",                     # B2
    "fig_knee_committed.png": F.EMU / "figs" / "fig_knee_committed.png",             # B5 (67 B6 copy; crop)
    "fig_AB_panels.png": F.RTS / "figs" / "fig_AB_panels.png",                       # B1 (full panel figure)
    "eq_rule_1.png": OV / "eq_rule_1.png", "eq_rule_2.png": OV / "eq_rule_2.png",   # slide 3 (67's rule-v2 lines)
    "eq_rule_3.png": OV / "eq_rule_3.png", "eq_rule_4.png": OV / "eq_rule_4.png",
}
if (F.RTS / "figs" / "fig_cv6_n60_B.png").exists():          # prompt 74 (tx123 f9e1756 on): backup B9
    COPIES["fig_cv6_n60_B.png"] = F.RTS / "figs" / "fig_cv6_n60_B.png"
CROPS = {}   # derived PNG name -> (source PNG, description)


def src_commit(p):
    return subprocess.check_output(["git", "-C", str(F.REPO), "log", "-1", "--format=%h", "ercot/tx123", "--",
                                    str(p.relative_to(F.REPO))], text=True).strip()


def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()


def copy_figs():
    out = {}
    for name, src in COPIES.items():
        dst = FIGS / name
        shutil.copyfile(src, dst)
        assert md5(src) == md5(dst)
        out[name] = (src, src_commit(src), md5(src))
    return out


def crops():
    from PIL import Image
    par = Image.open(FIGS / "fig_trackB_parity_loo.png"); assert par.size == (2376, 1122)
    par.crop((0, 100, 2376, 610)).save(FIGS / "fig_trackB_parity_loo_committed.png")
    CROPS["fig_trackB_parity_loo_committed.png"] = ("fig_trackB_parity_loo.png", "cropped: top row = the committed definition per objective; y 100–610 px")
    bs = Image.open(FIGS / "fig_batch_size_mmB.png"); assert bs.size == (2229, 1549)
    bs.crop((1130, 60, 2229, 785)).save(FIGS / "fig_batch_size_mmB_b.png")
    CROPS["fig_batch_size_mmB_b.png"] = ("fig_batch_size_mmB.png", "cropped: panel (b) HV reached vs q, one round and 16 new runs; x 1130–2229, y 60–785 px")
    bs.crop((0, 785, 2229, 1549)).save(FIGS / "fig_batch_size_mmB_cd.png")
    CROPS["fig_batch_size_mmB_cd.png"] = ("fig_batch_size_mmB.png", "cropped: panels (c) diversity and (d) calibration vs q; y 785–1549 px")
    kn = Image.open(FIGS / "fig_knee_committed.png"); assert kn.size == (2250, 960)
    kn.crop((0, 62, 2250, 960)).save(FIGS / "fig_knee_committed_panels.png")
    CROPS["fig_knee_committed_panels.png"] = ("fig_knee_committed.png", "cropped: suptitle removed, y 62–960 px; both panels (as deck 67 v1.2 B6)")
    kb = Image.open(FIGS / "fig_B_knee.png"); assert kb.size == (2808, 728)
    kb.crop((0, 95, 940, 728)).save(FIGS / "fig_B_knee_K2.png")
    CROPS["fig_B_knee_K2.png"] = ("fig_B_knee.png", "cropped: the K2 (M-general) station-MW panel only; x 0–940, y 95–728 px")
    cv = Image.open(FIGS / "fig_trackB_cv6.png"); assert cv.size == (1430, 572)
    cv.crop((0, 55, 1430, 572)).save(FIGS / "fig_trackB_cv6_panels.png")
    CROPS["fig_trackB_cv6_panels.png"] = ("fig_trackB_cv6.png", "cropped: the clipped suptitle removed; y 55–572 px")
    tr = Image.open(FIGS / "fig_trackB_training_curves_v2.png"); assert tr.size == (2376, 1848)
    leg = tr.crop((820, 1800, 1550, 1848))
    pan = tr.crop((1178, 115, 2376, 1795))        # R4, N4 columns (the new objectives)
    out = Image.new("RGB", (pan.width, pan.height + leg.height + 10), "white")
    out.paste(pan, (0, 0)); out.paste(leg, ((pan.width - leg.width) // 2, pan.height + 5))
    out.save(FIGS / "fig_trackB_training_curves_v2_R4N4.png")
    CROPS["fig_trackB_training_curves_v2_R4N4.png"] = ("fig_trackB_training_curves_v2.png", "cropped: R4, N4 columns (x 1178–2376, y 115–1795 px) + the arm legend strip")


def render_eq(filename, latex, fontsize=20, figwidth=12, figheight=0.7):
    """pre_can recipe: one mathtext line, cm math font, 300 dpi, transparent."""
    fig, ax = plt.subplots(figsize=(figwidth, figheight))
    ax.text(0.0, 0.5, latex, fontsize=fontsize, ha="left", va="center", transform=ax.transAxes, math_fontfamily="cm")
    ax.axis("off")
    path = FIGS / filename
    fig.savefig(path, dpi=300, bbox_inches="tight", transparent=True, pad_inches=0.06)
    plt.close(fig)
    return path


def equations():
    """Slide 3: the BO problem with tonight's symbols (q = 12, one lane, cap 4, two tracks) and the RTS operator's four lines.
    Thresholds: RTS_RULE_SELECTION.md §6 bars (asserted in ab_facts); rule v2 lines = 67's PNGs (byte copies)."""
    bo = [
        ("eq_bo_1.png", r"$\min_{u\,\in\,[0,1]^{6}}\ f_S(u),\quad S = \mathcal{S}(\mathrm{48\ Sobol\ runs}):\ \ "
                        r"\mathcal{S}_{\mathrm{rule}} \to (V_1, E_1),\ M = 2;\quad \mathcal{S}_{\mathrm{RTS}} \to (E_1, R_4, N_4),\ M = 3$"),
        ("eq_bo_2.png", r"$y = f(u) + \varepsilon,\quad f = \mathrm{PCM\ (Prescient,\ identity\ v3)},\quad "
                        r"\varepsilon\ :\ \mathrm{solver\ seed\ chatter}\ \Sigma_c\ \ (\mathrm{every\ run\ returns\ all\ 29\ pool\ ids})$"),
        ("eq_bo_3.png", r"$n_0 = %d\ \mathrm{(same\ runs\ for\ both\ tracks)};\quad \hat f_j \sim \mathcal{GP}_j:\ "
                        r"V_1\ \mathrm{house},\ E_1\ \mathrm{v2},\ N_4\ \mathrm{v2},\ R_4\ \mathrm{house\ (FLAGGED)}$" % F.N0),
        ("eq_bo_4.png", r"$\mathrm{qNEHVI},\ q = %d,\ \mathrm{one\ seed\ lane\ per\ arm},\ \mathrm{cap}\ %d,\ \mathrm{round\ 1\ only};"
                        r"\quad R_A = (%s\ \mathrm{MWh};\ \$%s\mathrm{M}),\ R_B = (\$%s\mathrm{M};\ %s;\ %s)$"
         % (F.Q, F.LED["A"]["hard_cap"], f"{F.LED['A']['ref_point'][0]:,.0f}".replace(",", "{,}"),
            f"{F.LED['A']['ref_point'][1] / 1e6:,.1f}".replace(",", "{,}"), f"{F.LED['B']['ref_point'][0] / 1e6:,.1f}".replace(",", "{,}"),
            f"{F.LED['B']['ref_point'][1]:,.1f}".replace(",", "{,}"), f"{F.LED['B']['ref_point'][2]:,.1f}".replace(",", "{,}"))),
        ("eq_bo_5.png", r"$\tau_{\mathrm{exact}} = 0\ \Rightarrow\ \mathrm{cap\ only};\quad \tau_{\mathrm{res}}\ \mathrm{report\ only};"
                        r"\quad \mathrm{C2}:\ \mathrm{cov95} \leq %d\ \mathrm{of}\ %d,\ \ \mathrm{C3}:\ n_{|z|>3} \geq %d\ \ (\mathrm{REVIEW\ only})$"
         % (F.C2_12, F.Q, F.C3_12)),
    ]
    rts = [
        ("eq_rts_1.png", r"$\mathrm{R2\ READABLE}(j)\ \Leftrightarrow\ Q^2_{\mathrm{LOO}}(j) \geq 0.5\ \ (\mathrm{WELL}\text{-}\mathrm{MODELLED} \geq 0.8);"
                         r"\quad \mathrm{DEAD\ if\ constant\ on\ 48/48}$"),
        ("eq_rts_2.png", r"$\mathrm{R3\ CLUSTER}(c,p)\ \Leftrightarrow\ \min(r_P, r_S) \geq 0.96\ \ (\mathrm{complete\ linkage});"
                         r"\quad \mathrm{BORDERLINE\ if}\ 0.96 \in \mathrm{CI}_{90};\quad \mathrm{R4}:\ \tau_b \geq 0.86\ \mathrm{supports\ a\ drop}$"),
        ("eq_rts_3.png", r"$\mathrm{R5\ ADDS\ NOTHING}(j)\ \Leftrightarrow\ \#\{\mathrm{front\ flips\ when}\ j\ \mathrm{dropped}\} \leq 1;"
                         r"\quad \mathrm{R6\ SENSITIVE}(j)\ \Leftrightarrow\ \Delta_{\mathrm{loc}} = Q^2_{\mathrm{full}} - Q^2_T \geq 0.10$"),
        ("eq_rts_4.png", r"$\mathrm{R7\ stakeholder\ meaning};\quad \mathrm{R8}:\ M \in [3, 5];\quad "
                         r"\mathrm{R9\ judgment\ with\ written\ reasons}\ \ (\mathrm{no\ noise\ ruler},\ \mathrm{no\ residual\ test})$"),
    ]
    return [render_eq(n, t) for n, t in bo], [render_eq(n, t) for n, t in rts]


if __name__ == "__main__":
    copy_figs(); crops(); equations()
    print("figs written to", FIGS)
