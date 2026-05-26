"""Run teleportation benchmark for representative states."""

from qnet_bench.teleportation import run_teleportation


if __name__ == "__main__":
    for state in ["0", "1", "+"]:
        counts, metrics = run_teleportation(input_state=state, shots=4096, seed=42)
        print(f"State: {state}")
        print("Counts:", counts)
        print("Metrics:", metrics)
        print("-" * 60)
