"""Tests for Bell-pair module."""

from qnet_bench.bell_pair import (
    bell_pair_correlation_stats,
    build_bell_pair_circuit,
    run_bell_pair,
)


def test_build_bell_pair_circuit_has_expected_size() -> None:
    circuit = build_bell_pair_circuit(measure=True)
    assert circuit.num_qubits == 2
    assert circuit.num_clbits == 2


def test_run_bell_pair_outputs_correlation() -> None:
    counts = run_bell_pair(shots=1024, seed=123)
    stats = bell_pair_correlation_stats(counts)

    assert int(stats["total_shots"]) == 1024
    assert stats["correlated_rate"] > 0.9
    assert stats["anticorrelated_rate"] < 0.1
