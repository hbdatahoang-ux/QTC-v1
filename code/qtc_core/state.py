```python
"""
QTC-v1 Quantum State

Defines the fundamental quantum information state
used throughout the QTC framework.

Author: Bui Dinh Hoang
Version: QTC-v1
"""

from __future__ import annotations

import numpy as np


class QuantumState:
    """
    Fundamental quantum information state.

    Parameters
    ----------
    vector : np.ndarray
        State vector in Hilbert space.
    """

    def __init__(self, vector=None):

        if vector is None:
            vector = np.array([1.0, 0.0], dtype=np.complex128)

        self.vector = np.asarray(vector, dtype=np.complex128)

        self.normalize()

    @property
    def dimension(self) -> int:
        """
        Hilbert space dimension.
        """
        return len(self.vector)

    def normalize(self):
        """
        Normalize state vector.
        """

        norm = np.linalg.norm(self.vector)

        if norm == 0:
            raise ValueError("State vector cannot have zero norm.")

        self.vector = self.vector / norm

    def density_matrix(self) -> np.ndarray:
        """
        Construct density matrix:

            ρ = |ψ><ψ|
        """

        psi = self.vector.reshape(-1, 1)

        return psi @ psi.conjugate().T

    def probabilities(self) -> np.ndarray:
        """
        Measurement probabilities.
        """

        return np.abs(self.vector) ** 2

    def entropy(self) -> float:
        """
        Von Neumann entropy.

        Pure states return zero.
        """

        rho = self.density_matrix()

        eigenvalues = np.linalg.eigvalsh(rho)

        eigenvalues = eigenvalues[eigenvalues > 1e-12]

        if len(eigenvalues) == 0:
            return 0.0

        return float(
            -np.sum(
                eigenvalues * np.log(eigenvalues)
            )
        )

    def expectation(self, operator: np.ndarray):
        """
        Expectation value:

            <ψ|O|ψ>
        """

        return np.vdot(
            self.vector,
            operator @ self.vector
        )

    def evolve(self, unitary: np.ndarray):
        """
        Unitary evolution.

            |ψ'> = U|ψ>
        """

        self.vector = unitary @ self.vector

        self.normalize()

    def copy(self) -> "QuantumState":
        """
        Deep copy.
        """

        return QuantumState(
            self.vector.copy()
        )

    def __repr__(self):

        return (
            f"QuantumState("
            f"dimension={self.dimension}, "
            f"entropy={self.entropy():.6f})"
        )
```
