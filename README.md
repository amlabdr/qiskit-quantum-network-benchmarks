# qiskit-quantum-network-benchmarks

A production-style Qiskit benchmark toolkit for evaluating core quantum networking primitives under ideal and noisy conditions.

## Project Description
`qiskit-quantum-network-benchmarks` implements repeatable benchmarks for:
- Bell-pair generation
- Quantum teleportation
- Entanglement swapping
- Configurable noise-model experiments
- Fidelity/success/correlation evaluation

The codebase is organized as a reusable Python package with experiment scripts, tests, and artifact export for analysis pipelines.

## Why the Project Matters
Quantum-network protocols are sensitive to gate, decoherence, and measurement noise. This project makes protocol-level behavior measurable and reproducible so engineering tradeoffs can be quantified and compared.

## Installation
```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```

## Quick Start
Run the benchmark scripts:
```bash
python scripts/run_bell_experiment.py
python scripts/run_teleportation_experiment.py
python scripts/run_swapping_noise_sweep.py
```

## Example Commands
```bash
# Bell-state benchmark
python scripts/run_bell_experiment.py

# Teleportation for representative inputs
python scripts/run_teleportation_experiment.py

# Entanglement-swapping noise sweep (exports CSV + plot)
python scripts/run_swapping_noise_sweep.py

# Test suite
pytest -q
```

## Example Output
```text
State: +
Counts: {'0 0 0': 1021, '1 0 0': 1027, '0 1 1': 1040, '1 1 1': 1008}
Metrics: {'total_shots': 4096.0, 'measured_p1': 0.497..., 'expected_p1': 0.5, 'abs_error': 0.002..., 'correctness': 0.997...}

 noise_strength  shots  correlated_rate  bell_fidelity_proxy  success_rate
          0.000 4096.0         0.997314             0.997314      0.997314
          0.050 4096.0         0.821289             0.821289      0.821289
```

Outputs are written under `results/`:
- `results/swapping_noise_sweep.csv`
- `results/swapping_noise_sweep.png`

## Project Structure
```text
qiskit-quantum-network-benchmarks/
+-- README.md
+-- LICENSE
+-- pyproject.toml
+-- requirements.txt
+-- .gitignore
+-- src/
¦   +-- qnet_bench/
¦       +-- __init__.py
¦       +-- bell_pair.py
¦       +-- teleportation.py
¦       +-- entanglement_swapping.py
¦       +-- noise_models.py
¦       +-- metrics.py
¦       +-- experiments.py
¦       +-- plotting.py
+-- scripts/
¦   +-- run_bell_experiment.py
¦   +-- run_teleportation_experiment.py
¦   +-- run_swapping_noise_sweep.py
+-- notebooks/
¦   +-- demo_entanglement_swapping.ipynb
+-- tests/
¦   +-- test_bell_pair.py
¦   +-- test_teleportation.py
¦   +-- test_entanglement_swapping.py
¦   +-- test_metrics.py
+-- results/
    +-- .gitkeep
```

## Technologies Used
- Python 3.10+
- Qiskit + Qiskit Aer
- NumPy
- Pandas
- Matplotlib
- Pytest

## Resume Bullet
Built a Qiskit-based quantum-network benchmarking toolkit implementing Bell-pair generation, teleportation, entanglement swapping, configurable noise models, and reproducible fidelity/success-rate evaluation.

## Future Work
- Add density-matrix based fidelity against ideal target states.
- Add asynchronous/parallel experiment schedulers for larger parameter sweeps.
- Add CHSH and multi-basis validation metrics for richer nonlocal-correlation analysis.
- Add CI workflow for tests and artifact publishing.
