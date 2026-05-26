"""Configurable Qiskit Aer noise models for quantum-network experiments."""

from __future__ import annotations

from qiskit_aer.noise import NoiseModel, ReadoutError, depolarizing_error, pauli_error


def create_noise_model(
    depolarizing_prob_1q: float = 0.0,
    depolarizing_prob_2q: float = 0.0,
    dephasing_prob: float = 0.0,
    meas_error_prob: float = 0.0,
) -> NoiseModel:
    """Create a configurable noise model.

    Args:
        depolarizing_prob_1q: Depolarizing probability for 1-qubit gates.
        depolarizing_prob_2q: Depolarizing probability for 2-qubit gates.
        dephasing_prob: Probability for phase-flip Z error after 1-qubit gates.
        meas_error_prob: Symmetric measurement bit-flip probability.
    """
    model = NoiseModel()

    if depolarizing_prob_1q > 0:
        err_1q = depolarizing_error(depolarizing_prob_1q, 1)
        model.add_all_qubit_quantum_error(err_1q, ["h", "x", "z", "ry", "rz"])

    if depolarizing_prob_2q > 0:
        err_2q = depolarizing_error(depolarizing_prob_2q, 2)
        model.add_all_qubit_quantum_error(err_2q, ["cx"])

    if dephasing_prob > 0:
        z_err = pauli_error([("I", 1 - dephasing_prob), ("Z", dephasing_prob)])
        model.add_all_qubit_quantum_error(z_err, ["h", "x", "ry", "rz"])

    if meas_error_prob > 0:
        ro_error = ReadoutError(
            [[1 - meas_error_prob, meas_error_prob], [meas_error_prob, 1 - meas_error_prob]]
        )
        model.add_all_qubit_readout_error(ro_error)

    return model
