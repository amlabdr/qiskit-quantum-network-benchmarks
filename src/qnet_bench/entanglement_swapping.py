"""Entanglement swapping circuits and analysis utilities."""

from __future__ import annotations

from typing import Dict

from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel


def build_entanglement_swapping_circuit(apply_corrections: bool = True, measure: bool = True) -> QuantumCircuit:
    """Build a 4-qubit entanglement swapping circuit."""
    q = QuantumRegister(4, "q")
    b0 = ClassicalRegister(1, "b0")
    b1 = ClassicalRegister(1, "b1")
    r = ClassicalRegister(2, "r") if measure else ClassicalRegister(0)
    circuit = QuantumCircuit(q, b0, b1, r)

    circuit.h(0)
    circuit.cx(0, 1)
    circuit.h(2)
    circuit.cx(2, 3)

    circuit.cx(1, 2)
    circuit.h(1)

    circuit.measure(1, b0[0])
    circuit.measure(2, b1[0])

    if apply_corrections:
        with circuit.if_test((b1[0], 1)):
            circuit.x(3)
        with circuit.if_test((b0[0], 1)):
            circuit.z(3)

    if measure:
        circuit.measure(0, r[0])
        circuit.measure(3, r[1])

    return circuit


def run_entanglement_swapping(
    shots: int = 4096,
    seed: int | None = 42,
    apply_corrections: bool = True,
    noise_model: NoiseModel | None = None,
) -> Dict[str, Dict[str, int] | float]:
    """Execute entanglement swapping and report BSM/remote correlations."""
    simulator = AerSimulator(seed_simulator=seed, noise_model=noise_model)
    circuit = build_entanglement_swapping_circuit(apply_corrections=apply_corrections, measure=True)
    compiled = transpile(circuit, simulator)
    result = simulator.run(compiled, shots=shots).result()
    counts = result.get_counts(compiled)

    remote_counts: Dict[str, int] = {}
    bsm_counts: Dict[str, int] = {}
    for bitstring, count in counts.items():
        parts = bitstring.split(" ")
        if len(parts) != 3:
            continue
        remote = parts[0]
        bsm = parts[1] + parts[2]
        remote_counts[remote] = remote_counts.get(remote, 0) + count
        bsm_counts[bsm] = bsm_counts.get(bsm, 0) + count

    total = float(sum(remote_counts.values()))
    correlated = (remote_counts.get("00", 0) + remote_counts.get("11", 0)) / total if total else 0.0

    return {
        "counts": counts,
        "remote_counts": remote_counts,
        "bsm_counts": bsm_counts,
        "correlated_rate": correlated,
    }
