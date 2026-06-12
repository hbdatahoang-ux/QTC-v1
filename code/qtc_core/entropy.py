```python
"""
QTC-v1 Entropy Module

Information-theoretic quantities used in
Quantum Topological Cosmology.

Author: Bui Dinh Hoang
Version: QTC-v1
"""

from __future__ import annotations

import numpy as np


class EntropyCalculator:
    """
    Entropy calculations for QTC.

    Supports:
    - Shannon entropy
    - Von Neumann entropy
    - Mutual information (simplified)
    """

    EPS = 1e-12

    @staticmethod
    def shannon(probabilities) -> float:
        """
        Shannon entropy.

        H = -Σ p log(p)
        """

        p = np.asarray(probabilities, dtype=float)

        p = p[p > EntropyCalculator.EPS]

        if len(p) == 0:
            return 0.0

        return float(
            -np.sum(p * np.log(p))
        )

    @staticmethod
    def von_neumann(rho) -> float:
        """
        Von Neumann entropy.

        S = -Tr(ρ log ρ)
        """

        rho = np.asarray(rho, dtype=np.complex128)

        eigenvalues = np.linalg.eigvalsh(rho)

        eigenvalues = eigenvalues[
            eigenvalues > EntropyCalculator.EPS
        ]

        if len(eigenvalues) == 0:
            return 0.0

        return float(
            -np.sum(
                eigenvalues *
                np.log(eigenvalues)
            )
        )

    @staticmethod
    def mutual_information(
        entropy_a: float,
        entropy_b: float,
        entropy_ab: float
    ) -> float:
        """
        Mutual information.

        I(A,B)
        =
        S(A)+S(B)-S(A,B)
        """

        return (
            entropy_a
            + entropy_b
            - entropy_ab
        )

    @staticmethod
    def relative_entropy(
        p,
        q
    ) -> float:
        """
        Kullback-Leibler divergence.

        D(P||Q)
        =
        Σ p log(p/q)
        """

        p = np.asarray(p, dtype=float)
        q = np.asarray(q, dtype=float)

        mask = (
            (p > EntropyCalculator.EPS)
            &
            (q > EntropyCalculator.EPS)
        )

        p = p[mask]
        q = q[mask]

        if len(p) == 0:
            return 0.0

        return float(
            np.sum(
                p * np.log(p / q)
            )
        )

    @staticmethod
    def entropy_density(
        entropy: float,
        volume: float
    ) -> float:
        """
        Entropy per unit volume.
        """

        if volume <= 0:
            raise ValueError(
                "Volume must be positive."
            )

        return entropy / volume

    @staticmethod
    def curvature_proxy(
        entropy_values
    ) -> float:
        """
        QTC-v1 curvature estimator.

        Curvature ~ entropy variation.
        """

        values = np.asarray(
            entropy_values,
            dtype=float
        )

        if len(values) < 2:
            return 0.0

        return float(
            np.var(values)
        )
```
