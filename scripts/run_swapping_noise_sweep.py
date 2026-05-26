"""Run entanglement-swapping noise sweep and export CSV/plot."""

from qnet_bench.experiments import run_swapping_noise_sweep


if __name__ == "__main__":
    values = [0.0, 0.005, 0.01, 0.02, 0.03, 0.05, 0.08]
    df = run_swapping_noise_sweep(noise_values=values, shots=4096, seed=42, output_dir="results")
    print(df.to_string(index=False))
    print("Saved results to results/swapping_noise_sweep.csv and results/swapping_noise_sweep.png")
