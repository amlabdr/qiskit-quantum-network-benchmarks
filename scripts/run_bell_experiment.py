"""Run Bell-pair benchmark and print compact metrics."""

from qnet_bench.bell_pair import bell_pair_correlation_stats, run_bell_pair


if __name__ == "__main__":
    counts = run_bell_pair(shots=4096, seed=42)
    stats = bell_pair_correlation_stats(counts)
    print("Counts:", counts)
    print("Stats:", stats)
