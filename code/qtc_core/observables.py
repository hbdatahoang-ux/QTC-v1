```python
"""
QTC-v1 Observables

Physical observables and measurements
for Quantum Topological Cosmology.

Author: Bui Dinh Hoang
Version: QTC-v1
"""

from __future__ import annotations

import numpy as np

from .state import QuantumState
from .entropy import EntropyCalculator


class ObservableCalculator:
    """
    Observable quantities derived from
    quantum information states.
    """

    @staticmethod
    def expectation_value(
        state: QuantumState,
        operator: np.ndarray
    ) -> float:
        """
        <ψ|O|ψ>
        """

        value = np.vdot(
            state.vector,
            operator @ state.vector
        )

        return float(np.real(value))

    @staticmethod
    def variance(
        state: QuantumState,
        operator: np.ndarray
    ) -> float:
        """
        Var(O)
        =
        <O²> - <O>²
        """

        mean = ObservableCalculator.expectation_value(
            state,
            operator
        )

        mean_sq = ObservableCalculator.expectation_value(
            state,
            operator @ operator
        )

        return float(mean_sq - mean**2)

    @staticmethod
    def entropy(
        state: QuantumState
    ) -> float:
        """
        Von Neumann entropy.
        """

        rho = state.density_matrix()

        return EntropyCalculator.von_neumann(
            rho
        )

    @staticmethod
    def information_content(
        state: QuantumState
    ) -> float:
        """
        QTC information measure.

        Q = -Σ p log(p)
        """

        probs = state.probabilities()

        return EntropyCalculator.shannon(
            probs
        )

    @staticmethod
    def effective_energy(
        state: QuantumState
    ) -> float:
        """
        QTC-v1 phenomenological energy.

        E ~ information content.
        """

        return (
            ObservableCalculator
            .information_content(state)
        )

    @staticmethod
    def effective_mass(
        state: QuantumState
    ) -> float:
        """
        QTC-v1 phenomenological mass.

        M ~ E
        (natural units c = 1)
        """

        return (
            ObservableCalculator
            .effective_energy(state)
        )

    @staticmethod
    def correlation_strength(
        state: QuantumState
    ) -> float:
        """
        Simple correlation estimator.
        """

        probs = state.probabilities()

        if len(probs) < 2:
            return 0.0

        return float(
            np.mean(probs)
        )

    @staticmethod
    def measurement(
        state: QuantumState
    ) -> int:
        """
        Simulated projective measurement.
        """

        probs = state.probabilities()

        return int(
            np.random.choice(
                len(probs),
                p=probs
            )
        )

    @staticmethod
    def summary(
        state: QuantumState
    ) -> dict:
        """
        Collection of QTC observables.
        """

        entropy = (
            ObservableCalculator.entropy(state)
        )

        info = (
            ObservableCalculator
            .information_content(state)
        )

        energy = (
            ObservableCalculator
            .effective_energy(state)
        )

        mass = (
            ObservableCalculator
            .effective_mass(state)
        )

        return {
            "dimension":
                state.dimension,
            "entropy":
                entropy,
            "information":
                info,
            "energy":
                energy,
            "mass":
                mass,
        }
```
