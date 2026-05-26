"""Experiment runners for reproducible quantum-network benchmarks."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from .entanglement_swapping import run_entanglement_swapping
from .metrics import bell_like_fidelity_from_counts, success_rate
from .noise_models import create_noise_model
from .plotting import plot_noise_sweep


def run_swapping_noise_sweep(
    noise_values: list[float],
    shots: int = 4096,
    seed: int = 42,
    output_dir: str | Path = "results",
) -> pd.DataFrame:
    """Run entanglement-swapping experiments across a noise sweep and save outputs."""
    rows: list[dict[str, float]] = []

    for noise in noise_values:
        model = create_noise_model(
            depolarizing_prob_1q=noise,
            depolarizing_prob_2q=min(2 * noise, 0.35),
            dephasing_prob=noise,
            meas_error_prob=min(noise / 2.0, 0.1),
        )
        result = run_entanglement_swapping(shots=shots, seed=seed, apply_corrections=True, noise_model=model)
        remote_counts = result["remote_counts"]
        total = int(sum(remote_counts.values()))
        success = int(remote_counts.get("00", 0) + remote_counts.get("11", 0))

        rows.append(
            {
                "noise_strength": noise,
                "shots": float(total),
                "correlated_rate": float(result["correlated_rate"]),
                "bell_fidelity_proxy": float(bell_like_fidelity_from_counts(remote_counts)),
                "success_rate": float(success_rate(success, total)),
            }
        )

    df = pd.DataFrame(rows).sort_values("noise_strength").reset_index(drop=True)

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / "swapping_noise_sweep.csv"
    png_path = out_dir / "swapping_noise_sweep.png"
    df.to_csv(csv_path, index=False)
    plot_noise_sweep(df, png_path)
    return df
