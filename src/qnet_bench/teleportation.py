"""Quantum teleportation circuit construction and benchmarking utilities."""

from __future__ import annotations

from typing import Dict, Tuple

import numpy as np
from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator


SUPPORTED_INPUT_STATES = {"0", "1", "+"}


def _prepare_input_state(circuit: QuantumCircuit, qubit: int, state: str, theta: float, phi: float) -> None:
    if state in SUPPORTED_INPUT_STATES:
        if state == "1":
            circuit.x(qubit)
        elif state == "+":
            circuit.h(qubit)
        return

    if state == "custom":
        circuit.ry(theta, qubit)
        circuit.rz(phi, qubit)
        return

    raise ValueError(f"Unsupported state '{state}'. Use one of {SUPPORTED_INPUT_STATES} or 'custom'.")


def build_teleportation_circuit(
    input_state: str = "0", theta: float = 0.0, phi: float = 0.0, measure: bool = True
) -> QuantumCircuit:
    """Build a standard 3-qubit quantum teleportation circuit."""
    qreg = QuantumRegister(3, "q")
    m0 = ClassicalRegister(1, "m0")
    m1 = ClassicalRegister(1, "m1")
    out = ClassicalRegister(1, "out") if measure else ClassicalRegister(0)
    circuit = QuantumCircuit(qreg, m0, m1, out)

    _prepare_input_state(circuit, 0, input_state, theta, phi)

    circuit.h(1)
    circuit.cx(1, 2)

    circuit.cx(0, 1)
    circuit.h(0)
    circuit.measure(0, m0[0])
    circuit.measure(1, m1[0])

    with circuit.if_test((m1[0], 1)):
        circuit.x(2)
    with circuit.if_test((m0[0], 1)):
        circuit.z(2)

    if measure:
        circuit.measure(2, out[0])

    return circuit


def expected_output_prob_one(input_state: str, theta: float = 0.0) -> float:
    """Expected probability of measuring |1> at output qubit after teleportation."""
    if input_state == "0":
        return 0.0
    if input_state == "1":
        return 1.0
    if input_state == "+":
        return 0.5
    if input_state == "custom":
        return float(np.sin(theta / 2.0) ** 2)
    raise ValueError(f"Unsupported state '{input_state}'.")


def run_teleportation(
    input_state: str = "0", theta: float = 0.0, phi: float = 0.0, shots: int = 2048, seed: int | None = 42
) -> Tuple[Dict[str, int], Dict[str, float]]:
    """Execute teleportation and return output counts and correctness metrics."""
    simulator = AerSimulator(seed_simulator=seed)
    circuit = build_teleportation_circuit(input_state=input_state, theta=theta, phi=phi, measure=True)
    compiled = transpile(circuit, simulator)
    result = simulator.run(compiled, shots=shots).result()
    counts = result.get_counts(compiled)

    total = float(sum(counts.values()))
    ones = float(sum(v for k, v in counts.items() if k.split(" ")[0] == "1"))
    measured_p1 = ones / total if total else 0.0
    expected_p1 = expected_output_prob_one(input_state=input_state, theta=theta)

    metrics = {
        "total_shots": total,
        "measured_p1": measured_p1,
        "expected_p1": expected_p1,
        "abs_error": abs(measured_p1 - expected_p1),
        "correctness": 1.0 - abs(measured_p1 - expected_p1),
    }
    return counts, metrics
