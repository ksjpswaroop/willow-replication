"""Tests for the surface code construction."""

import sys
from pathlib import Path

import numpy as np
import stim

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from qec.surface_code import logical_error_rate, rotated_surface_code


def test_rotated_surface_code_d3():
    code, circuit = rotated_surface_code(d=3, rounds=3, noise=0.0)
    assert code.n == 3 * 3 + 2 * 2  # 13
    assert code.k == 1
    assert circuit.num_observables == 1


def test_rotated_surface_code_d5():
    code, circuit = rotated_surface_code(d=5, rounds=1, noise=0.0)
    assert code.n == 5 * 5 + 4 * 4  # 41
    assert code.k == 1


def test_logical_error_rate_low_noise_is_low():
    """At p=0.0001 the d=3 surface code should be essentially error-free."""
    ler = logical_error_rate(d=3, p=0.0001, rounds=3, shots=2000)
    assert ler < 0.01, f"d=3 at p=0.0001 should have LER < 1%, got {ler}"


def test_logical_error_rate_high_noise_is_high():
    """At p=0.05 the d=3 surface code should fail often."""
    ler = logical_error_rate(d=3, p=0.05, rounds=3, shots=2000)
    assert ler > 0.05, f"d=3 at p=0.05 should have LER > 5%, got {ler}"


def test_logical_error_rate_decreases_with_distance_below_threshold():
    """The whole point of Willow: at low p, d=7 has lower LER than d=3."""
    p = 0.001
    rounds = 5
    shots = 5000
    ler3 = logical_error_rate(d=3, p=p, rounds=rounds, shots=shots)
    ler5 = logical_error_rate(d=5, p=p, rounds=rounds, shots=shots)
    assert ler5 < ler3, (
        f"Below threshold: LER(d=5)={ler5:.4e} should be < LER(d=3)={ler3:.4e}"
    )
