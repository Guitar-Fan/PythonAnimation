import numpy as np
import matplotlib
matplotlib.use('Agg')               # non-interactive backend
import matplotlib.pyplot as plt
import tempfile
import os
from manim import *

# --------------------------------------------------------------------
#  GLOBAL CONFIG (dark theme, resolution, frame rate)
# --------------------------------------------------------------------
config.background_color = "#1E1E1E"   # charcoal/dark gray
config.pixel_width       = 1920
config.pixel_height      = 1080
config.frame_rate        = 30

# --------------------------------------------------------------------
#  COLOUR PALETTE
# --------------------------------------------------------------------
ELECTRIC_BLUE  = "#00BFFF"
WARM_AMBER     = "#FFB347"
EMERALD_GREEN  = "#50C878"

# --------------------------------------------------------------------
#  HELPER: Spearman rank correlation (pure numpy)
# --------------------------------------------------------------------
def spearman_r(x, y):
    n = len(x)
    rank_x = np.argsort(np.argsort(x))
    rank_y = np.argsort(np.argsort(y))
    d = rank_x - rank_y
    return 1 - (6 * np.sum(d**2)) / (n * (n**2 - 1))

# ====================================================================
#  MAIN ANIMATION
# ====================================================================
class NeurophenomenologyAnimation(Scene):
    def construct(self):
        # ------------------------------------------------------------
        #  SIMULATE ALL DATA
        # ------------------------------------------------------------
        np.random.seed(42)
        time_total = 840          # 14 minutes
        sample_rate = 1           # Hz
        t = np.arange(0, time_total, 1 / sample_rate)

        # 7 states: J1–J6 and Formless, each 120 s
        state_duration = 120
        n_states = 7
        state_names = ["J1", "J2", "J3", "J4", "J5", "J6", "Formless"]

        # Subjective ratings (Likert 1–10)
        bliss_ratings     = np.array([3, 4, 5, 6, 7, 8, 9])   # ascending
        stability_ratings = np.array([4, 5, 6, 7, 8, 9, 10])

        # Objective fMRI metrics (mean per state) – correlate with Bliss
        # GFC: positive linear relationship
        alpha0_gfc = 0.20
        alpha1_gfc = 0.05
        gfc_baseline = alpha0_gfc + alpha1_gfc * bliss_ratings

        # DMN modularity: negative linear relationship
        beta0_mod = 0.80
        beta1_mod = 0.06
        mod_baseline = beta0_mod - beta1_mod * bliss_ratings

        # Build continuous time series (means + noise)
        gfc_series = np.empty_like(t)
        mod_series = np.empty_like(t)
        state_labels = np.empty_like(t, dtype=int)
        for i in range(n_states):
            start_idx = int(i * state_duration * sample_rate)
            end_idx   = int((i + 1) * state_duration * sample_rate)
            noise_gfc = np.random.normal(0, 0.02, size=end_idx - start_idx)
            noise_mod = np.random.normal(0, 0.02, size=end_idx - start_idx)
            gfc_series[start_idx:end_idx] = gfc_baseline[i] + noise_gfc
            mod_series[start_idx:end_idx] = mod_baseline[i] + noise_mod
            state_labels[start_idx:end_idx] = i

        # ------------------------------------------------------------
        #  SCENE 1 – THE OBJECTIVE BLINDSPOT  (0 – ~5 s)
        # ------------------------------------------------------------
        # Matplotlib: messy unannotated line with flat baseline
        fig1, ax1 = plt.subplots(figsize=(8, 4))
        ax1.plot(t, gfc_series, color=ELECTRIC_BLUE, linewidth=1)
        ax1.axhline(y=np.mean(gfc_series), color='gray', linestyle='--',
                    linewidth=1.5, label='Mean baseline')
        ax1.set_title('Raw Brain Data (GFC)', color='white')
        # Remove all annotations
        ax1.set_xticklabels([])
        ax1.set_yticklabels([])
        ax1.set_xlabel('')
        ax1.set_ylabel('')
        # Dark styling
        ax1.set_facecolor('#2b2b2b')
        fig1.patch.set_facecolor('#2b2b2b')
        for spine in ax1.spines.values():
            spine.set_color('white')
        ax1.tick_params(colors='white')
        # Save to temporary file
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
            fig1_path = tmp.name
        fig1.savefig(fig1_path, dpi=150, bbox_inches='tight',
                     facecolor=fig1.get_facecolor())
        plt.close(fig1)

        messy_graph = ImageMobject(fig1_path).scale_to_fit_width(12)

        # Text overlays
        title_scene1 = Text("The Objective Blindspot", font_size=36, color=WHITE)
        title_scene1.to_edge(UP)
        caption_scene1 = Text("Machine sees only noise ...", font_size=24,
                              color=ELECTRIC_BLUE).next_to(title_scene1, DOWN)
        baseline_text = Text("Flat Baseline: No significant change",
                             font_size=20, color=GRAY).next_to(messy_graph, DOWN)

        self.play(FadeIn(title_scene1, run_time=0.6),
                  Write(caption_scene1, run_time=0.6))
        self.play(FadeIn(messy_graph, run_time=0.8))
        self.wait(1.0)
        self.play(Write(baseline_text, run_time=0.6))
        self.wait(1.0)
        self.play(FadeOut(title_scene1), FadeOut(caption_scene1),
                  FadeOut(messy_graph), FadeOut(baseline_text),
                  run_time=1.0)

        # ------------------------------------------------------------
        #  SCENE 2 – THE NEUROPHENOMENOLOGICAL BRIDGE  (5 – ~11 s)
        # ------------------------------------------------------------
        # Manim axes for the same GFC time series
        axes = Axes(
            x_range=[0, time_total, 120],
            y_range=[0, 1, 0.2],
            x_length=10,
            y_length=4,
            axis_config={"color": WHITE, "include_numbers": True},
            x_axis_config={"numbers_to_include": np.arange(0, time_total+1, 120)},
            y_axis_config={"numbers_to_include": np.arange(0, 1.1, 0.2)},
        ).to_edge(DOWN)
        x_label = axes.get_x_axis_label("Time (s)", edge=DOWN, direction=DOWN, buff=0.3)
        y_label = axes.get_y_axis_label("GFC", edge=LEFT, direction=LEFT, buff=0.3)

        gfc_line = axes.plot_line_graph(
            t, gfc_series, line_color=ELECTRIC_BLUE, add_vertex_dots=False
        )

        # Table of subjective ratings
        table_data = [["State", "Bliss", "Stability"]]
        for i in range(n_states):
            table_data.append([state_names[i],
                               str(bliss_ratings[i]),
                               str(stability_ratings[i])])
        subj_table = Table(
            table_data,
            include_outer_lines=True,
            line_config={"color": WHITE},
            element_to_mobject_config={"color": WHITE}
        ).scale(0.5).to_edge(LEFT, buff=0.5)
        table_title = Text("Practitioner's Subjective Ratings",
                           font_size=20, color=WARM_AMBER).next_to(subj_table, UP)

        self.play(FadeIn(axes), Write(x_label), Write(y_label),
                  Create(gfc_line), run_time=1.0)
        self.play(FadeIn(subj_table), Write(table_title, run_time=0.8))
        self.wait(0.5)

        # Coloured rectangles = temporal "buckets"
        state_colors = color_gradient([WARM_AMBER, "#FFD700"], n_states)
        rects = VGroup()
        for i in range(n_states):
            start_t = i * state_duration
            end_t   = (i + 1) * state_duration
            rect = Rectangle(
                width=axes.x_length * (end_t - start_t) / time_total,
                height=axes.y_length,
                fill_color=state_colors[i],
                fill_opacity=0.3,
                stroke_width=0
            )
            # Position centre of rectangle at (mid time, mid y‑range)
            mid_time = (start_t + end_t) / 2
            mid_y = (axes.y_range[0] + axes.y_range[1]) / 2
            rect.move_to(axes.coords_to_point(mid_time, mid_y))
            rects.add(rect)

        # Labels inside each bucket
        state_labels_mob = VGroup()
        for i in range(n_states):
            lbl = Text(state_names[i], font_size=16, color=BLACK).move_to(rects[i].get_center())
            state_labels_mob.add(lbl)

        # Animate the buckets appearing sequentially (fast)
        for i in range(n_states):
            self.play(FadeIn(rects[i]), Write(state_labels_mob[i]),
                      run_time=0.2)

        slice_text = Text("Subjective ratings act as temporal filters",
                          font_size=24, color=WARM_AMBER).to_edge(UP)
        self.play(Write(slice_text, run_time=0.6))
        self.wait(0.8)
        self.play(FadeOut(subj_table), FadeOut(table_title), FadeOut(slice_text),
                  run_time=0.6)

        # ------------------------------------------------------------
        #  SCENE 3 – THE MATHEMATICAL COUPLING ENGINE  (11 – 15 s)
        # ------------------------------------------------------------
        spearman_formula = MathTex(
            r"r_s = 1 - \frac{6 \sum d_i^2}{n(n^2 - 1)}",
            color=ELECTRIC_BLUE
        ).scale(1.2).to_edge(UP, buff=0.5)
        perm_text = Text("Cluster‑Based Permutation Test", font_size=20, color=WHITE)
        perm_text.next_to(spearman_formula, DOWN, buff=0.3)
        perm_desc = Text("Shuffle ratings 10,000× to beat null",
                         font_size=16, color=WHITE).next_to(perm_text, DOWN)

        self.play(Write(spearman_formula, run_time=0.8),
                  FadeIn(perm_text, run_time=0.5),
                  FadeIn(perm_desc, run_time=0.5))
        self.wait(0.7)

        # Black box "STATISTICAL COUPLING ENGINE"
        black_box = RoundedRectangle(
            width=5, height=3, corner_radius=0.3,
            fill_color=BLACK, fill_opacity=1,
            stroke_color=EMERALD_GREEN, stroke_width=4
        )
        box_label = Text("STATISTICAL COUPLING ENGINE",
                         font_size=18, color=EMERALD_GREEN)
        black_box.move_to(ORIGIN).shift(UP*0.2)
        box_label.move_to(black_box.get_center() + DOWN*0.5)
        formulas_group = VGroup(spearman_formula, perm_text, perm_desc)

        self.play(FadeIn(black_box), Write(box_label), run_time=0.8)
        # Shrink and move to corner
        coupling_group = VGroup(black_box, box_label, formulas_group)
        self.play(coupling_group.animate.scale(0.6).to_corner(UR),
                  run_time=0.8)

        # Clean background of axes & buckets
        self.play(FadeOut(axes), FadeOut(gfc_line), FadeOut(rects),
                  FadeOut(state_labels_mob), FadeOut(x_label), FadeOut(y_label),
                  run_time=0.5)
        self.wait(0.2)

        # ------------------------------------------------------------
        #  SCENE 4 – THE SOUND AND VALIDATED RESULT  (15 – 20 s)
        # ------------------------------------------------------------
        # Compute true Spearman r (perfect monotonic by construction)
        true_r_gfc = spearman_r(bliss_ratings, gfc_baseline)

        # Permutation test (10,000 shuffles) – p will be 0 for perfect correlation
        n_perm = 10_000
        null_r = np.empty(n_perm)
        for i in range(n_perm):
            shuffled = np.random.permutation(bliss_ratings)
            null_r[i] = spearman_r(shuffled, gfc_baseline)
        p_value = np.mean(null_r >= true_r_gfc)   # one‑tailed

        # Matplotlib: final two‑panel figure
        fig2, (axL, axR) = plt.subplots(1, 2, figsize=(10, 4),
                                        facecolor='#2b2b2b')
        # Left panel: coupling evidence
        axL.plot(bliss_ratings, mod_baseline, 'o-', color=EMERALD_GREEN,
                 label='DMN Modularity (↓)')
        axL.plot(bliss_ratings, gfc_baseline, 's-', color=ELECTRIC_BLUE,
                 label='GFC (↑)')
        axL.set_xlabel('Subjective Bliss/Joy Rating', color='white')
        axL.set_ylabel('Metric Value', color='white')
        axL.legend(facecolor='#2b2b2b', edgecolor='white', labelcolor='white')
        axL.set_title('Neurophenomenological Coupling', color='white')
        axL.set_facecolor('#2b2b2b')
        for spine in axL.spines.values():
            spine.set_color('white')
        axL.tick_params(colors='white')
        axL.xaxis.label.set_color('white')
        axL.yaxis.label.set_color('white')

        # Right panel: permutation histogram
        axR.hist(null_r, bins=30, color='gray', alpha=0.7, label='Null distribution')
        axR.axvline(true_r_gfc, color=EMERALD_GREEN, linewidth=2,
                    label=f'Observed r = {true_r_gfc:.2f}')
        axR.set_title('Permutation Test', color='white')
        axR.set_xlabel("Spearman's r", color='white')
        axR.set_ylabel('Frequency', color='white')
        axR.legend(facecolor='#2b2b2b', edgecolor='white', labelcolor='white')
        axR.set_facecolor('#2b2b2b')
        for spine in axR.spines.values():
            spine.set_color('white')
        axR.tick_params(colors='white')
        axR.xaxis.label.set_color('white')
        axR.yaxis.label.set_color('white')
        # p‑value annotation
        axR.text(0.95, 0.9, 'p < 0.01', transform=axR.transAxes,
                 color=EMERALD_GREEN, fontsize=14, ha='right', va='top',
                 bbox=dict(facecolor='black', alpha=0.8, edgecolor=EMERALD_GREEN))
        fig2.tight_layout()

        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
            fig2_path = tmp.name
        fig2.savefig(fig2_path, dpi=150, bbox_inches='tight',
                     facecolor=fig2.get_facecolor())
        plt.close(fig2)

        final_graph = ImageMobject(fig2_path).scale_to_fit_width(12)

        # Black box “outputs” the final graph
        self.play(coupling_group.animate.move_to(ORIGIN), run_time=0.6)
        self.play(FadeOut(coupling_group), FadeIn(final_graph), run_time=0.8)

        # Flash the statistically significant p‑value
        p_val_text = Text("p < 0.01", font_size=48, color=EMERALD_GREEN,
                           weight=BOLD).move_to(ORIGIN + DOWN*2)
        self.play(Flash(p_val_text, flash_radius=0.5, line_length=0.8,
                        color=EMERALD_GREEN, run_time=1.0))
        self.wait(0.5)
        self.play(FadeOut(final_graph), FadeOut(p_val_text), run_time=0.5)

        # Final message
        final_msg = Text("Validated: Mind guides Brain", font_size=36,
                         color=EMERALD_GREEN).move_to(ORIGIN)
        self.play(Write(final_msg, run_time=0.8))
        self.wait(1.0)

        # Clean up temporary files
        try:
            os.unlink(fig1_path)
            os.unlink(fig2_path)
        except OSError:
            pass