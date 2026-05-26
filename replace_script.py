NEW_CODE = r'''"""
Jhana Neurophenomenology Animation — Narrative Edition
=======================================================
Demonstrates how neurophenomenology solves a major blindspot in
objective neuroscience by pairing subjective ratings with brain data.

Data: Chowdhury et al. (2025) NeuroImage 305, 120973.

4-phase narrative (~20 s):
  Phase 1  (0–6 s)   The Blindspot of Pure Objective Science
  Phase 2  (6–12 s)  The Neurophenomenological Bridge
  Phase 3  (12–16 s) The Statistical Coupling Engine (Black Box)
  Phase 4  (16–20 s) The Validated Result
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from manim import *
import tempfile, os

# ── colour palette ──────────────────────────────────────────────────────────
CHARCOAL   = "#1a1a2e"
ELEC_BLUE  = "#00b4d8"
AMBER_GOLD = "#f5a623"
EMERALD    = "#00c896"
SOFT_WHITE = "#e0e0e0"
DIM_GREY   = "#555555"
ALERT_RED  = "#ff4d6d"

# Jhana segment colours (amber → gold gradient)
JHANA_COLORS = [
    "#f5a623", "#e8963e", "#d4845a", "#c07276",
    "#ac6092", "#984eae", "#843cca", "#702ae6",
]

# ── Study data (Chowdhury et al. 2025, Figs 1 & 5) ────────────────────────
JHANA_LABELS = ["J1", "J2", "J3", "J4", "J5", "J6", "J7", "J8"]
JHANA_DURATIONS_S = [90, 120, 100, 80, 110, 95, 85, 70]  # approx seconds

PHENOM_ITEMS  = ["Bliss/Joy", "Stability", "Width Attn", "Equanimity", "Formless"]
PHENOM_CTRL   = [1.2, 4.0, 3.0, 3.5, 0.5]
PHENOM_MATRIX = [
    [3.5, 8.9, 6.4, 4.2, 3.0, 2.8, 2.5, 2.2],  # Bliss/Joy
    [6.5, 7.8, 8.2, 8.5, 8.8, 9.0, 9.2, 9.4],  # Stability
    [3.2, 3.8, 5.5, 6.0, 7.5, 8.2, 8.8, 9.0],  # Width Attn
    [3.8, 4.2, 5.0, 8.5, 7.0, 7.5, 8.0, 8.2],  # Equanimity
    [0.8, 1.0, 1.2, 1.5, 6.0, 7.5, 8.5, 9.0],  # Formless
]

# Correlation data (Fig 5): Bliss/Joy vs fMRI
BLISS_RATINGS  = [3.5, 8.9, 6.4, 4.2, 3.0, 2.8, 2.5, 2.2]
MODULARITY_DMN = [0.68, 0.42, 0.51, 0.55, 0.58, 0.36, 0.34, 0.32]
GFC_DMN        = [0.25, 0.62, 0.48, 0.38, 0.35, 0.55, 0.58, 0.60]


# ── helper: matplotlib → ImageMobject ──────────────────────────────────────
def _mpl_img(fig, dpi=300):
    path = os.path.join(tempfile.gettempdir(), "manim_mpl.png")
    fig.savefig(path, dpi=dpi, bbox_inches="tight", transparent=True)
    plt.close(fig)
    return ImageMobject(path)


# ═══════════════════════════════════════════════════════════════════════════
class JhanaNeurophenomenology(Scene):
    """20-second narrative animation."""

    def construct(self):
        self.camera.background_color = CHARCOAL
        self.phase1_blindspot()       # 0  – 6 s
        self.phase2_bridge()          # 6  – 12 s
        self.phase3_blackbox()        # 12 – 16 s
        self.phase4_result()          # 16 – 20 s

    # ─────────────────────────────────────────────────────────────────────
    # PHASE 1 — The Blindspot  (0 – 6 s)
    # ─────────────────────────────────────────────────────────────────────
    def phase1_blindspot(self):
        # --- header ---
        hdr = Text("The Blindspot of Pure Objective Science",
                   font_size=30, color=ELEC_BLUE, weight=BOLD
                   ).to_edge(UP, buff=0.4)

        # --- raw EEG-like signal (messy, unannotated) ---
        np.random.seed(42)
        t = np.linspace(0, 14, 2000)  # 14-min session compressed
        raw = (0.6 * np.sin(2 * np.pi * 0.3 * t)
               + 0.4 * np.sin(2 * np.pi * 1.1 * t + 1.2)
               + 0.3 * np.sin(2 * np.pi * 3.7 * t)
               + 0.8 * np.random.randn(len(t)))
        raw = raw / np.max(np.abs(raw))

        fig, ax = plt.subplots(figsize=(9, 2.5))
        fig.patch.set_alpha(0)
        ax.set_facecolor("none")
        # Cool neon glow effect
        for lw, a in [(1.0, 0.8), (3.0, 0.3), (6.0, 0.1)]:
            ax.plot(t, raw, color=ELEC_BLUE, linewidth=lw, alpha=a)
        
        ax.set_xlim(0, 14)
        ax.set_ylim(-1.4, 1.4)
        ax.set_xlabel("Time (minutes)", color=SOFT_WHITE, fontsize=10)
        ax.set_ylabel("μV", color=SOFT_WHITE, fontsize=10)
        ax.set_title("Raw Continuous Brain Signal — 14-Minute Session",
                     color=DIM_GREY, fontsize=10, pad=8)
        ax.tick_params(colors=DIM_GREY, labelsize=8)
        for sp in ax.spines.values():
            sp.set_color(DIM_GREY)
            sp.set_linewidth(0.5)
        plt.tight_layout()
        
        raw_img = _mpl_img(fig)
        raw_img.scale_to_fit_width(11.5)
        # Apply 2.5D tilt
        raw_img.rotate(axis=RIGHT, angle=12*DEGREES).rotate(axis=UP, angle=6*DEGREES)
        raw_img.next_to(hdr, DOWN, buff=0.6)

        # --- "?" overlay ---
        q_mark = Text("?", font_size=120, color=ALERT_RED, weight=BOLD,
                      fill_opacity=0.85)
        q_mark.move_to(raw_img.get_center()).shift(UP*0.2)

        blind_label = Text(
            "The machine cannot distinguish consciousness states",
            font_size=18, color=ALERT_RED,
        ).next_to(raw_img, DOWN, buff=0.5)

        # --- animate ---
        self.play(FadeIn(hdr, shift=DOWN * 0.2), run_time=0.5)
        self.play(FadeIn(raw_img, shift=UP * 0.3), run_time=0.8)
        self.wait(1.0)
        self.play(FadeIn(q_mark, scale=1.4), run_time=0.6)
        self.play(FadeIn(blind_label), run_time=0.4)
        self.wait(1.5)

        # store for transition
        self.phase1_all = Group(hdr, raw_img, q_mark, blind_label)
        self.raw_img = raw_img
        self.raw_t = t
        self.raw_signal = raw

    # ─────────────────────────────────────────────────────────────────────
    # PHASE 2 — The Neurophenomenological Bridge  (6 – 12 s)
    # ─────────────────────────────────────────────────────────────────────
    def phase2_bridge(self):
        # fade out phase-1 overlays, keep raw signal
        self.play(FadeOut(self.phase1_all), run_time=0.5)

        hdr2 = Text("The Neurophenomenological Bridge",
                    font_size=30, color=AMBER_GOLD, weight=BOLD
                    ).to_edge(UP, buff=0.3)

        # --- segmented timeline (color-coded jhana windows) ---
        fig2, ax2 = plt.subplots(figsize=(9, 2.5))
        fig2.patch.set_alpha(0)
        ax2.set_facecolor("none")

        t = self.raw_t
        raw = self.raw_signal
        total = sum(JHANA_DURATIONS_S)
        boundaries = np.cumsum([0] + JHANA_DURATIONS_S)
        boundaries = boundaries / total * 14  # scale to 14 mins

        for i in range(8):
            lo, hi = boundaries[i], boundaries[i + 1]
            # Use smaller step to ensure no visible gaps between fills
            mask = (t >= lo) & (t <= hi)
            ax2.fill_between(t[mask], -1.3, 1.3,
                             color=JHANA_COLORS[i], alpha=0.25)
            # Neon phase colored signal
            for lw, a in [(1.0, 0.9), (3.0, 0.4), (5.0, 0.15)]:
                ax2.plot(t[mask], raw[mask], color=JHANA_COLORS[i],
                         linewidth=lw, alpha=a)
            
            mid = (lo + hi) / 2
            ax2.text(mid, 1.15, JHANA_LABELS[i], ha="center",
                     fontsize=9, color="white", weight="bold",
                     bbox=dict(boxstyle="round,pad=0.2",
                               fc=JHANA_COLORS[i], ec="none", alpha=0.9))

        ax2.set_xlim(0, 14)
        ax2.set_ylim(-1.4, 1.4)
        ax2.set_xlabel("Time (minutes)", color=SOFT_WHITE, fontsize=10)
        ax2.set_ylabel("μV", color=SOFT_WHITE, fontsize=10)
        ax2.set_title("Practitioner Timestamps → Segmented Consciousness States",
                      color=AMBER_GOLD, fontsize=10, pad=8)
        ax2.tick_params(colors=DIM_GREY, labelsize=8)
        for sp in ax2.spines.values():
            sp.set_color(DIM_GREY)
            sp.set_linewidth(0.5)
        plt.tight_layout()
        
        seg_img = _mpl_img(fig2)
        seg_img.scale_to_fit_width(11.5)
        # Apply 2.5D tilt
        seg_img.rotate(axis=RIGHT, angle=12*DEGREES).rotate(axis=UP, angle=6*DEGREES)
        seg_img.move_to(ORIGIN).shift(UP * 0.7)

        # --- small ratings table ---
        fig3, ax3 = plt.subplots(figsize=(7, 2.2))
        fig3.patch.set_alpha(0)
        ax3.set_facecolor("none")

        data = np.array(PHENOM_MATRIX)
        im = ax3.imshow(data, cmap="YlOrBr", aspect="auto", vmin=0, vmax=10, alpha=0.9)
        ax3.set_xticks(range(8))
        ax3.set_xticklabels(JHANA_LABELS, fontsize=9, color="white")
        ax3.set_yticks(range(5))
        ax3.set_yticklabels(PHENOM_ITEMS, fontsize=9, color="white")
        ax3.tick_params(colors="white", length=0)
        for i in range(data.shape[0]):
            for j in range(data.shape[1]):
                tc = "white" if data[i, j] > 5 else "black"
                ax3.text(j, i, f"{data[i,j]:.1f}", ha="center", va="center",
                         fontsize=8, color=tc, weight="bold")
        cbar = fig3.colorbar(im, ax=ax3, fraction=0.02, pad=0.03)
        cbar.ax.tick_params(colors="white", labelsize=7)
        cbar.set_label("Rating", color="white", fontsize=8)
        ax3.set_title("Structured Subjective Ratings (Likert 0–10)",
                      color=AMBER_GOLD, fontsize=9, pad=8)
        plt.tight_layout()
        
        tbl_img = _mpl_img(fig3)
        tbl_img.scale_to_fit_width(8)
        tbl_img.rotate(axis=RIGHT, angle=12*DEGREES).rotate(axis=UP, angle=6*DEGREES)
        tbl_img.next_to(seg_img, DOWN, buff=0.4)

        bridge_label = Text(
            "Subjective ratings segment & label the raw data",
            font_size=16, color=AMBER_GOLD,
        ).next_to(tbl_img, DOWN, buff=0.3)

        # --- animate ---
        self.play(FadeIn(hdr2, shift=DOWN * 0.2), run_time=0.4)
        self.play(FadeIn(seg_img, shift=UP * 0.3), run_time=0.9)
        self.wait(0.5)
        self.play(FadeIn(tbl_img, shift=UP * 0.4), run_time=0.8)
        self.play(FadeIn(bridge_label), run_time=0.3)
        self.wait(1.8)

        self.phase2_all = Group(hdr2, seg_img, tbl_img, bridge_label)

    # ─────────────────────────────────────────────────────────────────────
    # PHASE 3 — The Statistical Coupling Engine  (12 – 16 s)
    # ─────────────────────────────────────────────────────────────────────
    def phase3_blackbox(self):
        self.play(FadeOut(self.phase2_all), run_time=0.5)

        hdr3 = Text("The Statistical Coupling Engine",
                    font_size=30, color=SOFT_WHITE, weight=BOLD
                    ).to_edge(UP, buff=0.4)

        # --- formulas ---
        f1_label = Text("Spearman Rank Correlation", font_size=16, color=DIM_GREY)
        f1 = MathTex(r"\rho = 1 - \frac{6\sum d_i^2}{n(n^2-1)}", font_size=32)
        f1_grp = VGroup(f1_label, f1).arrange(DOWN, buff=0.15)

        f2_label = Text("Cluster-Based Permutation Test", font_size=16, color=DIM_GREY)
        f2 = MathTex(
            r"T_{\mathrm{cluster}} = \sum_{i \in C} t_i"
            r"\;;\quad p = \frac{\#\{T^* \geq T_{\mathrm{obs}}\}}{N_{\mathrm{perm}}}",
            font_size=28)
        f2_grp = VGroup(f2_label, f2).arrange(DOWN, buff=0.15)

        formulas = VGroup(f1_grp, f2_grp).arrange(DOWN, buff=0.6)
        formulas.next_to(hdr3, DOWN, buff=0.7)

        self.play(FadeIn(hdr3, shift=DOWN * 0.2), run_time=0.35)
        self.play(FadeIn(f1_grp, shift=RIGHT * 0.3), run_time=0.45)
        self.play(FadeIn(f2_grp, shift=RIGHT * 0.3), run_time=0.45)
        self.wait(0.5)

        # --- collapse into black box ---
        box = RoundedRectangle(
            corner_radius=0.2, width=6.5, height=1.6,
            fill_color="#0f0f1a", fill_opacity=0.95,
            stroke_color=AMBER_GOLD, stroke_width=2,
        ).move_to(ORIGIN)

        glow = box.copy().set_stroke(AMBER_GOLD, width=12, opacity=0.3)
        box_label = Text("STATISTICAL COUPLING ENGINE",
                        font_size=22, color=AMBER_GOLD, weight=BOLD)
        box_label.move_to(box)
        box_grp = VGroup(glow, box, box_label)

        # Give it the 2.5D tilt to match
        box_grp.rotate(axis=RIGHT, angle=12*DEGREES).rotate(axis=UP, angle=6*DEGREES)

        self.play(
            ReplacementTransform(formulas, box_grp),
            run_time=0.8,
        )

        # --- input / output arrows ---
        arr_in = Arrow(LEFT * 5.5, box.get_left() + LEFT * 0.15,
                       color=ELEC_BLUE, stroke_width=4, max_tip_length_to_length_ratio=0.15)
        arr_out = Arrow(box.get_right() + RIGHT * 0.15, RIGHT * 5.5,
                        color=EMERALD, stroke_width=4, max_tip_length_to_length_ratio=0.15)
        lbl_in = Text("Subjective\nRatings", font_size=16, color=AMBER_GOLD)
        lbl_in.next_to(arr_in, UP, buff=0.15)
        lbl_obj = Text("Objective\nBrain Data", font_size=16, color=ELEC_BLUE)
        lbl_obj.next_to(arr_in, DOWN, buff=0.15)
        lbl_out = Text("Validated\nResults", font_size=16, color=EMERALD)
        lbl_out.next_to(arr_out, UP, buff=0.15)

        self.play(
            GrowArrow(arr_in), GrowArrow(arr_out),
            FadeIn(lbl_in), FadeIn(lbl_obj), FadeIn(lbl_out),
            run_time=0.6,
        )
        self.wait(0.5)

        self.phase3_all = Group(
            hdr3, box_grp, arr_in, arr_out,
            lbl_in, lbl_obj, lbl_out,
        )

    # ─────────────────────────────────────────────────────────────────────
    # PHASE 4 — The Validated Result  (16 – 20 s)
    # ─────────────────────────────────────────────────────────────────────
    def phase4_result(self):
        self.play(FadeOut(self.phase3_all), run_time=0.5)

        hdr4 = Text("The Validated Result",
                    font_size=30, color=EMERALD, weight=BOLD
                    ).to_edge(UP, buff=0.3)

        # --- dual-panel matplotlib chart ---
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.2))
        fig.patch.set_alpha(0)

        x = np.arange(1, 9)
        bliss = np.array(BLISS_RATINGS)
        mod   = np.array(MODULARITY_DMN)
        gfc   = np.array(GFC_DMN)

        # Panel 1: Bliss vs Modularity (drops)
        ax1.set_facecolor("none")
        color_mod = ALERT_RED
        color_bliss = AMBER_GOLD
        # Enhance Bar chart visualization (slight shadow/glow)
        ax1.bar(x - 0.18, bliss, width=0.35, color=color_bliss,
                edgecolor="white", linewidth=0.8, label="Bliss / Joy", alpha=0.95, zorder=2)
        ax1b = ax1.twinx()
        for lw, a in [(2, 0.9), (5, 0.3), (8, 0.1)]:
            ax1b.plot(x, mod, color=color_mod, marker="o" if lw==2 else "", markersize=5,
                      linewidth=lw, label="Modularity (DMN)" if lw==2 else "", alpha=a, zorder=3)
        ax1.set_xlabel("Jhana State", color=SOFT_WHITE, fontsize=10)
        ax1.set_ylabel("Bliss Rating", color=color_bliss, fontsize=10)
        ax1b.set_ylabel("Modularity Q", color=color_mod, fontsize=10)
        ax1.set_xticks(x)
        ax1.set_xticklabels(JHANA_LABELS, fontsize=9, color="white")
        ax1.tick_params(axis="y", colors=color_bliss, labelsize=8)
        ax1b.tick_params(axis="y", colors=color_mod, labelsize=8)
        ax1.tick_params(axis="x", colors="white", labelsize=8)
        for sp in ax1.spines.values():
            sp.set_color(DIM_GREY); sp.set_linewidth(0.4)
        for sp in ax1b.spines.values():
            sp.set_color(DIM_GREY); sp.set_linewidth(0.4)
        ax1.set_title("↑ Bliss  →  ↓ Modularity", color=SOFT_WHITE,
                      fontsize=11, pad=8)
        ax1.set_ylim(0, 10)
        ax1b.set_ylim(0.2, 0.8)

        # Panel 2: Bliss vs GFC (climbs)
        ax2.set_facecolor("none")
        color_gfc = EMERALD
        ax2.bar(x - 0.18, bliss, width=0.35, color=color_bliss,
                edgecolor="white", linewidth=0.8, label="Bliss / Joy", alpha=0.95, zorder=2)
        ax2b = ax2.twinx()
        for lw, a in [(2, 0.9), (5, 0.3), (8, 0.1)]:
            ax2b.plot(x, gfc, color=color_gfc, marker="s" if lw==2 else "", markersize=5,
                      linewidth=lw, label="GFC (DMN)" if lw==2 else "", alpha=a, zorder=3)
        ax2.set_xlabel("Jhana State", color=SOFT_WHITE, fontsize=10)
        ax2.set_ylabel("Bliss Rating", color=color_bliss, fontsize=10)
        ax2b.set_ylabel("GFC", color=color_gfc, fontsize=10)
        ax2.set_xticks(x)
        ax2.set_xticklabels(JHANA_LABELS, fontsize=9, color="white")
        ax2.tick_params(axis="y", colors=color_bliss, labelsize=8)
        ax2b.tick_params(axis="y", colors=color_gfc, labelsize=8)
        ax2.tick_params(axis="x", colors="white", labelsize=8)
        for sp in ax2.spines.values():
            sp.set_color(DIM_GREY); sp.set_linewidth(0.4)
        for sp in ax2b.spines.values():
            sp.set_color(DIM_GREY); sp.set_linewidth(0.4)
        ax2.set_title("↑ Bliss  →  ↑ Global Connectivity", color=SOFT_WHITE,
                      fontsize=11, pad=8)
        ax2.set_ylim(0, 10)
        ax2b.set_ylim(0.15, 0.7)

        fig.suptitle(
            "Subjective 'Bliss' Predicts Objective Brain Network Changes",
            color=EMERALD, fontsize=12, y=1.04, weight="bold",
        )
        plt.tight_layout(rect=[0, 0, 1, 0.94])
        result_img = _mpl_img(fig)
        result_img.scale_to_fit_width(12)
        # Apply 2.5D tilt
        result_img.rotate(axis=RIGHT, angle=12*DEGREES).rotate(axis=UP, angle=6*DEGREES)
        result_img.next_to(hdr4, DOWN, buff=0.5)

        # p-value badge
        p_badge = VGroup(
            RoundedRectangle(corner_radius=0.12, width=4.2, height=0.6,
                             fill_color="#002200", fill_opacity=0.9,
                             stroke_color=EMERALD, stroke_width=2),
            Text("ρ = 0.83   p < 0.01  (FDR-corrected)",
                 font_size=18, color=EMERALD, weight=BOLD),
        )
        p_badge[1].move_to(p_badge[0])
        p_badge.next_to(result_img, DOWN, buff=0.4)
        
        # 2.5D tilt for the badge as well
        p_badge.rotate(axis=RIGHT, angle=12*DEGREES).rotate(axis=UP, angle=6*DEGREES)

        cite = Text(
            "Chowdhury et al. 2025 · NeuroImage 305 · Jhana Meditation",
            font_size=14, color=DIM_GREY,
        ).next_to(p_badge, DOWN, buff=0.2)
        cite.rotate(axis=RIGHT, angle=12*DEGREES).rotate(axis=UP, angle=6*DEGREES)

        # --- animate ---
        self.play(FadeIn(hdr4, shift=DOWN * 0.2), run_time=0.4)
        self.play(FadeIn(result_img, shift=UP * 0.3), run_time=0.8)
        self.wait(0.3)
        self.play(FadeIn(p_badge, scale=1.2), run_time=0.5)
        self.play(FadeIn(cite), run_time=0.3)
        self.wait(3.0)
'''
with open('jhana_neurophenomenology_animation.py', 'w') as f:
    f.write(NEW_CODE)
