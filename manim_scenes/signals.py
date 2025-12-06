from manim import *
import numpy as np


def continuous_sine(freq=1.0, amp=1.0, phase=0.0):
    """Return a function f(t) = amp * sin(2*pi*freq*t + phase)."""
    return lambda t: amp * np.sin(2 * np.pi * freq * t + phase)


def sinc(x):
    """Normalized sinc using numpy's convention: np.sinc(x) = sin(pi x)/(pi x)."""
    return np.sinc(x)


def samples_from_func(func, t_min, t_max, Ts):
    """Sample `func` at times from t_min..t_max with period Ts.

    Returns list of (t_n, y_n).
    """
    t_samples = np.arange(t_min, t_max + Ts / 2, Ts)
    return [(float(tn), float(func(tn))) for tn in t_samples]


def make_reconstruction_fn(samples, Ts):
    """Return a function that computes sinc-reconstruction from samples.

    f(t) = sum_{n} y_n * sinc((t - t_n)/Ts)
    """
    def recon(t):
        # allow t to be numpy array or scalar
        x = np.array(t, dtype=float)
        result = np.zeros_like(x, dtype=float)
        for tn, yn in samples:
            result = result + yn * np.sinc((x - tn) / Ts)
        if np.isscalar(t):
            return float(result)
        return result

    return recon
