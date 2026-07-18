"""Tests for the Pauli / stabilizer module."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from qec.stabilizers import (
    commutes,
    pauli_int,
    pauli_matrix,
    pauli_to_string,
    pauli_weight,
)


def test_pauli_anticommutation():
    n = 3
    x0 = pauli_int(n, [0], "X")
    z0 = pauli_int(n, [0], "Z")
    assert not commutes(x0, z0, n), "X and Z on same qubit must anticommute"


def test_pauli_commutation():
    n = 3
    x0 = pauli_int(n, [0], "X")
    x1 = pauli_int(n, [1], "X")
    assert commutes(x0, x1, n), "X on disjoint qubits commute"


def test_pauli_weight():
    n = 5
    p = pauli_int(n, [0, 2, 4], "X")
    assert pauli_weight(p) == 3


def test_pauli_roundtrip():
    n = 4
    p = pauli_int(n, [0, 2], "Z")
    s = pauli_to_string(p, n)
    assert len(s) == n
    assert s.count("Z") == 2


def test_pauli_matrix_hermitian():
    n = 2
    for label in ["I", "X", "Y", "Z"]:
        s = label * n
        m = pauli_matrix(n, s)
        assert m.shape == (2**n, 2**n)
        # Pauli matrices are Hermitian and unitary
        import numpy as np
        assert np.allclose(m, m.conj().T)
        assert np.allclose(m @ m, np.eye(2**n))
