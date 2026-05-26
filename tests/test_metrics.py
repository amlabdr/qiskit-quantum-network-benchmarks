"""Tests for metric utilities."""

from qiskit import transpile
from qiskit_aer import AerSimulator

from qnet_bench.bell_pair import build_bell_pair_circuit
from qnet_bench.metrics import (
    bell_like_fidelity_from_counts,
    correlation_coefficient_from_counts,
    l1_distance_binary,
    success_rate,
)
from qnet_bench.noise_models import create_noise_model


def test_success_rate_and_l1_distance() -> None:
    assert success_rate(90, 100) == 0.9
    assert abs(l1_distance_binary(0.45, 0.5) - 0.05) < 1e-12


def test_fidelity_and_correlation_from_counts() -> None:
    counts = {"00": 450, "11": 450, "01": 50, "10": 50}
    assert bell_like_fidelity_from_counts(counts) == 0.9
    assert correlation_coefficient_from_counts(counts) == 0.8


def test_noise_model_degrades_bell_correlation() -> None:
    ideal_sim = AerSimulator(seed_simulator=1)
    noisy_sim = AerSimulator(
        seed_simulator=1,
        noise_model=create_noise_model(depolarizing_prob_1q=0.02, depolarizing_prob_2q=0.08, meas_error_prob=0.04),
    )

    circuit = build_bell_pair_circuit(measure=True)
    ideal_counts = ideal_sim.run(transpile(circuit, ideal_sim), shots=4096).result().get_counts()
    noisy_counts = noisy_sim.run(transpile(circuit, noisy_sim), shots=4096).result().get_counts()

    ideal_corr = correlation_coefficient_from_counts(ideal_counts)
    noisy_corr = correlation_coefficient_from_counts(noisy_counts)
    assert noisy_corr < ideal_corr
