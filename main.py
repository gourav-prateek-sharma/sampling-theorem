"""Helper runner to render scenes with the Manim CLI.

Not necessary to run this file, but included as a friendly entrypoint.
Prefer using the `manim` CLI: e.g.

    manim -pql manim_scenes/sampling_scene.py SamplingScene

or

    manim -pql manim_scenes/reconstruction_scene.py ReconstructionScene

"""

import sys
from pathlib import Path


def print_help():
    print("Run scenes with the manim CLI. Examples:\n")
    print("  manim -pql manim_scenes/sampling_scene.py SamplingScene")
    print("  manim -pql manim_scenes/reconstruction_scene.py ReconstructionScene")


if __name__ == "__main__":
    print_help()
