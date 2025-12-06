"""Top-level package for the Sampling Theorem animations.

This package exposes the `manim_scenes` package that contains the scenes
and utilities. Installable via pip from the GitHub repository.
"""

__version__ = "0.1.0"

# Re-export manim_scenes for convenience
from manim_scenes import *  # noqa: F401,F403

__all__ = ["__version__"]
