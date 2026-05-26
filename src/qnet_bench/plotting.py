"""Plotting helpers for benchmark result visualization."""

from __future__ import annotations

from pathlib import Path

import matplotlib
import pandas as pd

# Use a non-interactive backend so scripts work in headless/local terminal envs.
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_noise_sweep(df: pd.DataFrame, output_path: str | Path) -> Path:
    """Plot correlated rate and Bell-like fidelity versus noise strength."""
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(df["noise_strength"], df["correlated_rate"], marker="o", label="Correlated rate")
    ax.plot(df["noise_strength"], df["bell_fidelity_proxy"], marker="s", label="Bell-fidelity proxy")
    ax.set_xlabel("Noise strength")
    ax.set_ylabel("Metric value")
    ax.set_title("Entanglement Swapping Robustness Under Noise")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output, dpi=180)
    plt.close(fig)
    return output
