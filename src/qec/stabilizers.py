"""Pauli algebra and stabilizer formalism from first principles.

A single-qubit Pauli is one of {I, X, Y, Z}, indexed 0..3.
An n-qubit Pauli is an integer with 2 bits per qubit:
    bit 2q   -> X on qubit q
    bit 2q+1 -> Z on qubit q
Y is represented as the product X*Z (phase ignored for stabilizer commutation).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

# Canonical 2x2 single-qubit Paulis
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

PAULIS = {0: I, 1: X, 2: Y, 3: Z}
LABELS = {0: "I", 1: "X", 2: "Y", 3: "Z"}


def single_pauli_matrix(label: str) -> np.ndarray:
    """Return 2x2 matrix for a single-qubit Pauli by character label."""
    return PAULIS["IXZY".index(label)]


def pauli_matrix(n: int, string: str) -> np.ndarray:
    """Build the n-qubit Pauli matrix from a string like 'IXYZ'."""
    if len(string) != n:
        raise ValueError(f"string length {len(string)} != n_qubits {n}")
    out = np.array([[1.0 + 0j]])
    for ch in string:
        out = np.kron(out, single_pauli_matrix(ch))
    return out


def commutes(p1: int, p2: int, n_qubits: int) -> bool:
    """Return True if two n-qubit Paulis commute (ignoring phase).

    Two Paulis commute iff the symplectic inner product of their (X|Z) vectors
    is even.  This is O(n) bit ops.
    """
    s = 0
    for q in range(n_qubits):
        a1 = (p1 >> (2 * q)) & 1      # X component on qubit q
        b1 = (p1 >> (2 * q + 1)) & 1  # Z component on qubit q
        a2 = (p2 >> (2 * q)) & 1
        b2 = (p2 >> (2 * q + 1)) & 1
        s += (a1 * b2 + b1 * a2) % 2
    return s % 2 == 0


def pauli_int(n: int, qubits: list[int], basis: str) -> int:
    """Pack an n-qubit Pauli (Z or X on given qubit indices) as an integer.

    Args:
        n: total number of qubits
        qubits: indices of qubits on which to place a non-identity Pauli
        basis: 'X' or 'Z' (Y would be X*Z, but for stabilizer codes we use X or Z)

    Returns:
        integer representation of the Pauli
    """
    bit = 1 if basis == "X" else 2
    out = 0
    for q in qubits:
        out |= bit << (2 * q)
    return out


def pauli_weight(p: int) -> int:
    """Number of non-identity tensor factors in a Pauli."""
    w = 0
    while p:
        a = p & 1
        b = (p >> 1) & 1
        if a or b:
            w += 1
        p >>= 2
    return w


def pauli_to_string(p: int, n: int) -> str:
    """Render an integer Pauli as a length-n string like 'IXXI'."""
    s = ""
    for q in range(n):
        a = (p >> (2 * q)) & 1
        b = (p >> (2 * q + 1)) & 1
        s += "IXZY"[a + 2 * b]
    return s[::-1]  # qubit 0 is leftmost


@dataclass
class StabilizerCode:
    """A stabilizer code defined by generators and logical operators.

    Attributes:
        n: number of physical qubits
        k: number of logical qubits encoded
        generators: list of (n-k) independent commuting Pauli ints
        logical_x: list of k logical-X operators
        logical_z: list of k logical-Z operators
    """

    n: int
    k: int
    generators: list[int]
    logical_x: list[int]
    logical_z: list[int]

    def num_stabilizers(self) -> int:
        return len(self.generators)

    def is_valid(self) -> bool:
        """Sanity check: all generators mutually commute."""
        n = self.n
        gens = self.generators
        for i in range(len(gens)):
            for j in range(i + 1, len(gens)):
                if not commutes(gens[i], gens[j], n):
                    return False
        return True


if __name__ == "__main__":
    # Self-check: Pauli commutation basics
    n = 3
    p_x0 = pauli_int(n, [0], "X")
    p_z0 = pauli_int(n, [0], "Z")
    p_x1 = pauli_int(n, [1], "X")
    print(f"[X0, Z0] commute? {commutes(p_x0, p_z0, n)}")  # False
    print(f"[X0, X1] commute? {commutes(p_x0, p_x1, n)}")  # True
    print(f"X0 as string: {pauli_to_string(p_x0, n)}")
    print(f"weight of X0: {pauli_weight(p_x0)}")
    print("OK")
