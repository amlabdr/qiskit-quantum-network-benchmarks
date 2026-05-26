"""Reusable metrics for quantum-network benchmark outputs."""

from __future__ import annotations

from typing import Dict


def success_rate(success_count: int, total_shots: int) -> float:
    """Compute success probability from counts."""
    if total_shots <= 0:
        return 0.0
    return float(success_count) / float(total_shots)


def bell_like_fidelity_from_counts(counts: Dict[str, int]) -> float:
    """Compute Bell-like fidelity proxy F ~= P(00)+P(11)."""
    total = sum(counts.values())
    if total == 0:
        return 0.0
    return (counts.get("00", 0) + counts.get("11", 0)) / total


def correlation_coefficient_from_counts(counts: Dict[str, int]) -> float:
    """Compute <Z0 Z1> from 2-bit outcome counts."""
    total = sum(counts.values())
    if total == 0:
        return 0.0
    p00 = counts.get("00", 0) / total
    p11 = counts.get("11", 0) / total
    p01 = counts.get("01", 0) / total
    p10 = counts.get("10", 0) / total
    return (p00 + p11) - (p01 + p10)


def l1_distance_binary(measured_p1: float, expected_p1: float) -> float:
    """Simple scalar discrepancy for binary outcomes."""
    return abs(measured_p1 - expected_p1)
