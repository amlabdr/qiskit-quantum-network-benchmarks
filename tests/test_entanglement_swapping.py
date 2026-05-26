"""Tests for entanglement swapping module."""

from qnet_bench.entanglement_swapping import (
    build_entanglement_swapping_circuit,
    run_entanglement_swapping,
)


def test_build_swapping_circuit_shape() -> None:
    circuit = build_entanglement_swapping_circuit(apply_corrections=True, measure=True)
    assert circuit.num_qubits == 4
    assert circuit.num_clbits == 4


def test_swapping_remote_correlation_high() -> None:
    result = run_entanglement_swapping(shots=2048, seed=7, apply_corrections=True)
    assert result["correlated_rate"] > 0.85
    assert sum(result["remote_counts"].values()) == 2048
