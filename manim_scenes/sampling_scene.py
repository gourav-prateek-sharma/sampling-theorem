from manim import *
import numpy as np
from manim_scenes.signals import continuous_sine, samples_from_func


class SamplingScene(Scene):
    """Show a continuous sine and its sampled points (3Blue1Brown style).

    - Draw axes and continuous sine.
    - Draw vertical sampling lines and sampling dots.
    - Emphasize sample values.
    """

    def construct(self):
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=5,
            axis_config={"include_numbers": True},
        )
        axes.add_coordinate_labels(font_size=20)

        self.play(Create(axes), run_time=1)

        # continuous signal
        freq = 0.8
        cont_fn = continuous_sine(freq=freq, amp=1.2)
        cont_graph = axes.plot(lambda t: cont_fn(t), x_range=[-3, 3], color=BLUE)
        cont_label = MathTex("x(t) = A\sin(2\pi f t)").next_to(axes, UP).set_color(BLUE)

        self.play(Create(cont_graph), FadeIn(cont_label, shift=UP), run_time=2)

        # sampling
        Ts = 0.5
        t_min, t_max = -2.5, 2.5
        samples = samples_from_func(cont_fn, t_min, t_max, Ts)

        sample_lines = VGroup(*[
            DashedLine(
                axes.coords_to_point(tn, -1.8), axes.coords_to_point(tn, 1.8), color=GREY
            )
            for tn, _ in samples
        ])

        sample_dots = VGroup(*[
            Dot(axes.coords_to_point(tn, yn), radius=0.08, color=YELLOW)
            for tn, yn in samples
        ])

        sample_labels = VGroup(*[
            MathTex(f"{yn:.2f}").scale(0.45).next_to(d, UP)
            for (tn, yn), d in zip(samples, sample_dots)
        ])

        self.play(LaggedStartMap(Create, sample_lines, lag_ratio=0.08), run_time=1.5)
        self.play(LaggedStartMap(GrowFromCenter, sample_dots, lag_ratio=0.05), run_time=1.5)
        self.play(LaggedStartMap(FadeIn, sample_labels, lag_ratio=0.06), run_time=1.5)

        self.wait(1.0)

        # zoom inset to show details like 3b1b
        self.play(self.camera.frame.animate.scale(0.6).move_to(axes.coords_to_point(0.8, 0.6)), run_time=2)
        self.wait(0.8)

        # return camera
        self.play(self.camera.frame.animate.scale(1 / 0.6).move_to(ORIGIN), run_time=2)
        self.wait(0.5)
