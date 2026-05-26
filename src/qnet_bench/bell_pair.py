"""Core Bell-pair generation and analysis utilities."""

from __future__ import annotations

from typing import Dict

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def build_bell_pair_circuit(measure: bool = True) -> QuantumCircuit:
    """Create a Bell-state (Phi+) circuit over two qubits.

    Args:
        measure: Whether to include measurement operations.

    Returns:
        A 2-qubit quantum circuit.
    """
    circuit = QuantumCircuit(2, 2 if measure else 0)
    circuit.h(0)
    circuit.cx(0, 1)
    if measure:
        circuit.measure([0, 1], [0, 1])
    return circuit


def run_bell_pair(shots: int = 2048, seed: int | None = 42) -> Dict[str, int]:
    """Execute Bell-pair circuit on an ideal simulator and return counts."""
    simulator = AerSimulator(seed_simulator=seed)
    circuit = build_bell_pair_circuit(measure=True)
    compiled = transpile(circuit, simulator)
    result = simulator.run(compiled, shots=shots).result()
    return result.get_counts(compiled)


def bell_pair_correlation_stats(counts: Dict[str, int]) -> Dict[str, float]:
    """Compute simple Bell-pair correlation statistics from counts.

    Returns keys:
        - total_shots
        - correlated_rate: P(00) + P(11)
        - anticorrelated_rate: P(01) + P(10)
    """
    total = float(sum(counts.values()))
    if total == 0:
        return {"total_shots": 0.0, "correlated_rate": 0.0, "anticorrelated_rate": 0.0}

    p00 = counts.get("00", 0) / total
    p11 = counts.get("11", 0) / total
    p01 = counts.get("01", 0) / total
    p10 = counts.get("10", 0) / total

    return {
        "total_shots": total,
        "correlated_rate": p00 + p11,
        "anticorrelated_rate": p01 + p10,
    }
