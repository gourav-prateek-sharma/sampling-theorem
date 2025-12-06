from manim import *
import numpy as np
from manim_scenes.signals import continuous_sine, samples_from_func, make_reconstruction_fn


class ReconstructionScene(Scene):
    """Animate sinc interpolation building up from samples.

    Visual approach:
    - Show sampled dots
    - Add sinc kernels one by one (fade/scale in)
    - At each step update the reconstructed sum curve
    """

    def construct(self):
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=5,
            axis_config={"include_numbers": True},
        )
        self.play(Create(axes), run_time=1)

        # underlying continuous signal (for reference)
        freq = 0.8
        cont_fn = continuous_sine(freq=freq, amp=1.2)
        cont_graph = axes.plot(lambda t: cont_fn(t), x_range=[-3, 3], color=BLUE, stroke_opacity=0.5)
        self.play(Create(cont_graph), run_time=1.5)

        # samples
        Ts = 0.5
        t_min, t_max = -2.5, 2.5
        samples = samples_from_func(cont_fn, t_min, t_max, Ts)

        sample_dots = VGroup(*[
            Dot(axes.coords_to_point(tn, yn), radius=0.07, color=YELLOW)
            for tn, yn in samples
        ])
        self.play(LaggedStartMap(GrowFromCenter, sample_dots, lag_ratio=0.05), run_time=1.5)

        # progressively add sinc kernels and update sum
        current_sum = axes.plot(lambda t: 0 * t, x_range=[-3, 3], color=RED)
        self.add(current_sum)

        kernels = []
        for tn, yn in samples:
            kernel = axes.plot(lambda t, tn=tn, yn=yn, Ts=Ts: yn * np.sinc((t - tn) / Ts), x_range=[-3, 3], color=ORANGE)
            kernel.set_opacity(0.0)
            kernels.append((kernel, tn, yn))

        # reveal kernels one-by-one and morph the sum curve
        sum_graph = current_sum
        for i, (kernel, tn, yn) in enumerate(kernels):
            # fade in kernel
            self.play(FadeIn(kernel), kernel.animate.set_opacity(0.9), run_time=0.6)

            # compute new sum function up to i
            def sum_fn_factory(k):
                def s(t):
                    x = np.array(t, dtype=float)
                    res = np.zeros_like(x)
                    for tn2, yn2 in samples[: k + 1]:
                        res = res + yn2 * np.sinc((x - tn2) / Ts)
                    if np.isscalar(t):
                        return float(res)
                    return res

                return s

            new_sum = axes.plot(sum_fn_factory(i), x_range=[-3, 3], color=RED)
            self.play(Transform(sum_graph, new_sum), run_time=0.6)
            sum_graph = new_sum

        # show final overlay: sampled dots + reconstructed curve + original
        recon_label = MathTex("\text{Reconstruction (sinc)}").set_color(RED).next_to(axes, UP)
        self.play(FadeIn(recon_label, shift=UP), run_time=0.6)
        self.wait(1.2)
