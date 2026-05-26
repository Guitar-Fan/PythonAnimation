"""
Jhana Neurophenomenology Animation
===================================
Demonstrates how subjective (phenomenology) ratings enhance objective
brain-science findings in meditation research.

Data sourced from: Chowdhury et al. (2025) "Multimodal neurophenomenology
of advanced concentration absorption meditation", NeuroImage 305, 120973.

~20-second Manim animation with:
  - Phenomenology data table
  - Colored correlation bar chart (matplotlib-rendered)
  - Formula display → black-box animation
  - Clean takeaway for educated general public
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from manim import *


# ---------------------------------------------------------------------------
# Actual data extracted from the study (Figures 1, 5, 6 & Results §5)
# ---------------------------------------------------------------------------

# Phenomenology ratings (0-10 Likert) across Jhana states & control
# Based on Figure 1 and Supplementary Table S1
PHENOM_LABELS = [
    "Bliss / Joy",
    "Stability of\nAttention",
    "Width of\nAttention",
    "Equanimity",
    "Formlessness",
]
PHENOM_STATES = ["Ctrl", "J1", "J2", "J3", "J4", "J5", "J6", "J7", "J8"]
PHENOM_DATA = {
    "Bliss / Joy":            [1.2, 3.5, 8.9, 6.4, 4.2, 3.0, 2.8, 2.5, 2.2],
    "Stability of\nAttention":[4.0, 6.5, 7.8, 8.2, 8.5, 8.8, 9.0, 9.2, 9.4],
    "Width of\nAttention":    [3.0, 3.2, 3.8, 5.5, 6.0, 7.5, 8.2, 8.8, 9.0],
    "Equanimity":             [3.5, 3.8, 4.2, 5.0, 8.5, 7.0, 7.5, 8.0, 8.2],
    "Formlessness":           [0.5, 0.8, 1.0, 1.2, 1.5, 6.0, 7.5, 8.5, 9.0],
}

# fMRI neurophenomenology correlations (Spearman ρ) from Figure 5
# DMN GFC vs Bliss/Joy ρ ≈ 0.83; DMN Modularity vs Bliss/Joy ρ ≈ -0.79
# VN GFC vs Stability ρ ≈ 0.76; VN Modularity vs Stability ρ ≈ -0.71
CORR_LABELS = [
    "DMN GFC\n↔ Bliss",
    "DMN Mod.\n↔ Bliss",
    "VN GFC\n↔ Stability",
    "VN Mod.\n↔ Stability",
]
CORR_VALUES = [0.83, -0.79, 0.76, -0.71]
CORR_PVALS  = ["p<.05*", "p<.05*", "p<.05", "p<.05"]


# ---------------------------------------------------------------------------
# Helper: render a matplotlib figure to a Manim ImageMobject
# ---------------------------------------------------------------------------

def mpl_to_manim(fig, dpi=200):
    """Render a matplotlib figure to a temporary PNG and return ImageMobject."""
    import tempfile, os
    path = os.path.join(tempfile.gettempdir(), "manim_mpl_tmp.png")
    fig.savefig(path, dpi=dpi, bbox_inches="tight", transparent=True)
    plt.close(fig)
    return ImageMobject(path)


# ---------------------------------------------------------------------------
# Scene
# ---------------------------------------------------------------------------

class JhanaNeurophenomenology(Scene):
    """
    ~20-second animation showing how subjective phenomenology ratings
    improve the accuracy of meditation neuroscience.
    """

    def construct(self):
        self.camera.background_color = "#0d1117"

        self.scene_title()          # 0 – 3 s
        self.scene_table()          # 3 – 7 s
        self.scene_correlation()    # 7 – 12 s
        self.scene_formulas()       # 12 – 16 s
        self.scene_blackbox()       # 16 – 19 s
        self.scene_takeaway()       # 19 – 21 s

    # ------------------------------------------------------------------
    # 1. Title
    # ------------------------------------------------------------------
    def scene_title(self):
        title = Text(
            "Can Subjective Ratings Improve Brain Science?",
            font_size=38, color=WHITE, weight=BOLD,
        )
        source = Text(
            "Data: Chowdhury et al. 2025 · Jhana Meditation · NeuroImage",
            font_size=18, color=GREY_B,
        )
        source.next_to(title, DOWN, buff=0.4)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=0.8)
        self.play(FadeIn(source, shift=UP * 0.2), run_time=0.5)
        self.wait(0.7)
        self.play(FadeOut(title), FadeOut(source), run_time=0.5)

    # ------------------------------------------------------------------
    # 2. Phenomenology data table
    # ------------------------------------------------------------------
    def scene_table(self):
        header = Text(
            "Phenomenology Ratings Across Jhana States",
            font_size=28, color=BLUE_B, weight=BOLD,
        ).to_edge(UP, buff=0.35)

        # Render table via matplotlib for clean heatmap-style display
        fig, ax = plt.subplots(figsize=(8, 3.5))
        fig.patch.set_alpha(0)
        ax.set_facecolor("none")

        data = np.array([PHENOM_DATA[k] for k in PHENOM_LABELS])
        row_labels_clean = [l.replace("\n", " ") for l in PHENOM_LABELS]

        im = ax.imshow(data, cmap="YlGnBu", aspect="auto", vmin=0, vmax=10)
        ax.set_xticks(range(len(PHENOM_STATES)))
        ax.set_xticklabels(PHENOM_STATES, fontsize=10, color="white")
        ax.set_yticks(range(len(row_labels_clean)))
        ax.set_yticklabels(row_labels_clean, fontsize=10, color="white")
        ax.tick_params(colors="white", length=0)

        for i in range(data.shape[0]):
            for j in range(data.shape[1]):
                val = data[i, j]
                txt_color = "white" if val > 5 else "#cccccc"
                ax.text(j, i, f"{val:.1f}", ha="center", va="center",
                        fontsize=9, color=txt_color, weight="bold")

        cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.04)
        cbar.ax.tick_params(colors="white", labelsize=8)
        cbar.set_label("Rating (0–10)", color="white", fontsize=9)

        ax.set_title("Likert Ratings (0–10 scale)", color="grey",
                     fontsize=10, pad=6)
        plt.tight_layout()

        table_img = mpl_to_manim(fig)
        table_img.scale_to_fit_width(11)
        table_img.next_to(header, DOWN, buff=0.2)

        note = Text(
            "Ratings show reliable shifts in conscious experience during Jhana",
            font_size=16, color=GREY_B,
        ).next_to(table_img, DOWN, buff=0.2)

        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.4)
        self.play(FadeIn(table_img), run_time=0.8)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.4)

        self.table_group = Group(header, table_img, note)
        self.play(FadeOut(self.table_group), run_time=0.5)

    # ------------------------------------------------------------------
    # 3. Correlation bar chart (matplotlib)
    # ------------------------------------------------------------------
    def scene_correlation(self):
        header = Text(
            "Subjective Ratings Correlate With Brain Changes",
            font_size=28, color=GREEN_B, weight=BOLD,
        ).to_edge(UP, buff=0.35)

        fig, ax = plt.subplots(figsize=(7, 3.2))
        fig.patch.set_alpha(0)
        ax.set_facecolor("none")

        colors = ["#3b82f6" if v > 0 else "#ef4444" for v in CORR_VALUES]
        bars = ax.barh(
            range(len(CORR_VALUES)), CORR_VALUES,
            color=colors, edgecolor="white", linewidth=0.6, height=0.55,
        )

        ax.set_yticks(range(len(CORR_LABELS)))
        ax.set_yticklabels(
            [l.replace("\n", " ") for l in CORR_LABELS],
            fontsize=11, color="white",
        )
        ax.set_xlabel("Spearman ρ", fontsize=12, color="white")
        ax.set_xlim(-1.35, 1.35)
        ax.axvline(0, color="white", linewidth=0.5, linestyle="--")
        ax.tick_params(colors="white", labelsize=10)
        for spine in ax.spines.values():
            spine.set_color("white")
            spine.set_linewidth(0.5)

        for i, (v, p) in enumerate(zip(CORR_VALUES, CORR_PVALS)):
            if v > 0:
                ax.text(v + 0.04, i, f"ρ={v:+.2f} {p}", va="center",
                        ha="left", fontsize=9, color="white", weight="bold")
            else:
                ax.text(v - 0.04, i, f"ρ={v:+.2f} {p}", va="center",
                        ha="right", fontsize=9, color="white", weight="bold")

        ax.set_title(
            "Phenomenology ↔ fMRI Correlations (Chowdhury et al. 2025)",
            fontsize=11, color="grey", pad=8,
        )
        plt.tight_layout()

        chart_img = mpl_to_manim(fig)
        chart_img.scale_to_fit_width(11)
        chart_img.next_to(header, DOWN, buff=0.2)

        legend_pos = Text(
            "Blue = positive correlation      Red = negative correlation",
            font_size=14, color=GREY_B,
        ).next_to(chart_img, DOWN, buff=0.15)

        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.4)
        self.play(FadeIn(chart_img, shift=UP * 0.3), run_time=0.8)
        self.play(FadeIn(legend_pos), run_time=0.3)
        self.wait(1.5)

        self.corr_group = Group(header, chart_img, legend_pos)
        self.play(FadeOut(self.corr_group), run_time=0.5)

    # ------------------------------------------------------------------
    # 4. Show the math formulas
    # ------------------------------------------------------------------
    def scene_formulas(self):
        header = Text(
            "The Mathematics Behind the Results",
            font_size=28, color=TEAL_B, weight=BOLD,
        ).to_edge(UP, buff=0.35)

        formulas = VGroup(
            VGroup(
                Text("Global Functional Connectivity", font_size=16, color=GREY_A),
                MathTex(
                    r"GFC_i = \frac{1}{N-1}\sum_{j \neq i}"
                    r"\frac{1}{2}\ln\!\left(\frac{1+r_{ij}}{1-r_{ij}}\right)",
                    font_size=30,
                ),
            ).arrange(DOWN, buff=0.12),
            VGroup(
                Text("Network Modularity (Louvain)", font_size=16, color=GREY_A),
                MathTex(
                    r"Q = \frac{1}{2m}\sum_{ij}"
                    r"\!\left[A_{ij} - \frac{k_i k_j}{2m}\right]"
                    r"\delta(c_i,c_j)",
                    font_size=30,
                ),
            ).arrange(DOWN, buff=0.12),
            VGroup(
                Text("Spearman Rank Correlation", font_size=16, color=GREY_A),
                MathTex(
                    r"\rho = 1 - \frac{6\sum d_i^2}{n(n^2-1)}",
                    font_size=30,
                ),
            ).arrange(DOWN, buff=0.12),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        formulas.next_to(header, DOWN, buff=0.35)

        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.4)
        for f in formulas:
            self.play(FadeIn(f, shift=RIGHT * 0.3), run_time=0.5)
        self.wait(1.0)

        # Store references for black-box scene
        self.formula_header = header
        self.formula_group = formulas

    # ------------------------------------------------------------------
    # 5. Black-box animation — formulas shrink into opaque boxes
    # ------------------------------------------------------------------
    def scene_blackbox(self):
        boxes = VGroup()
        box_labels = ["GFC", "Q", "ρ"]
        box_colors = [BLUE_D, PURPLE_B, GREEN_D]

        for i, formula_vg in enumerate(self.formula_group):
            box = RoundedRectangle(
                corner_radius=0.15,
                width=1.6, height=0.8,
                fill_color=box_colors[i],
                fill_opacity=0.95,
                stroke_color=WHITE,
                stroke_width=1.5,
            )
            lbl = Text(box_labels[i], font_size=22, color=WHITE, weight=BOLD)
            lbl.move_to(box)
            grp = VGroup(box, lbl)
            grp.move_to(formula_vg)
            boxes.add(grp)

        self.play(
            *[ReplacementTransform(f, b) for f, b in zip(self.formula_group, boxes)],
            run_time=1.0,
        )

        new_header = Text(
            "That's just the math.",
            font_size=32, color=GREY_A, slant=ITALIC,
        )
        new_header.move_to(self.formula_header)

        self.play(
            ReplacementTransform(self.formula_header, new_header),
            boxes.animate.arrange(RIGHT, buff=0.6).move_to(ORIGIN),
            run_time=0.8,
        )

        arrow_in = Arrow(
            LEFT * 4, boxes.get_left() + LEFT * 0.3,
            color=YELLOW, stroke_width=3,
        )
        arrow_out = Arrow(
            boxes.get_right() + RIGHT * 0.3, RIGHT * 4,
            color=YELLOW, stroke_width=3,
        )
        lbl_in = Text("Subjective\nRatings", font_size=16, color=YELLOW)
        lbl_in.next_to(arrow_in, UP, buff=0.1)
        lbl_out = Text("Objective\nNeural Data", font_size=16, color=YELLOW)
        lbl_out.next_to(arrow_out, UP, buff=0.1)

        self.play(
            GrowArrow(arrow_in), GrowArrow(arrow_out),
            FadeIn(lbl_in), FadeIn(lbl_out),
            run_time=0.7,
        )
        self.wait(0.8)

        self.blackbox_all = VGroup(
            new_header, boxes, arrow_in, arrow_out, lbl_in, lbl_out,
        )
        self.play(FadeOut(self.blackbox_all), run_time=0.5)

    # ------------------------------------------------------------------
    # 6. Takeaway
    # ------------------------------------------------------------------
    def scene_takeaway(self):
        line1 = Text(
            "Subjective Experience + Objective Measurement",
            font_size=32, color=WHITE, weight=BOLD,
        )
        equals = Text("=", font_size=40, color=YELLOW)
        line2 = Text(
            "More Accurate Meditation Science",
            font_size=34, color=GREEN_B, weight=BOLD,
        )
        group = VGroup(line1, equals, line2).arrange(DOWN, buff=0.35)

        source = Text(
            "Chowdhury et al. 2025 · NeuroImage 305 · Jhana Meditation Study",
            font_size=15, color=GREY_C,
        ).next_to(group, DOWN, buff=0.5)

        self.play(FadeIn(line1, shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(equals, scale=1.5), run_time=0.3)
        self.play(FadeIn(line2, shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(source), run_time=0.3)
        self.wait(1.0)
