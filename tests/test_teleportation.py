"""Tests for teleportation module."""

from qnet_bench.teleportation import build_teleportation_circuit, run_teleportation


def test_build_teleportation_circuit_shape() -> None:
    circuit = build_teleportation_circuit(input_state="+", measure=True)
    assert circuit.num_qubits == 3
    assert circuit.num_clbits == 3


def test_teleportation_zero_state_accuracy() -> None:
    _, metrics = run_teleportation(input_state="0", shots=1024, seed=123)
    assert metrics["abs_error"] < 0.05


def test_teleportation_plus_state_accuracy() -> None:
    _, metrics = run_teleportation(input_state="+", shots=4096, seed=999)
    assert abs(metrics["measured_p1"] - 0.5) < 0.08
