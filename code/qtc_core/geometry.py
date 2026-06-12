```python
"""
QTC-v1 Emergent Geometry

Geometry reconstruction from quantum information.

Author: Bui Dinh Hoang
Version: QTC-v1
"""

from __future__ import annotations

import numpy as np

from .state import QuantumState


class EmergentGeometry:
    """
    Reconstruct geometry from quantum information.

    QTC Principle:
        Information -> Entropy -> Distance -> Geometry
    """

    def __init__(self):

        self.metric = None
        self.distance_matrix = None
        self.num_nodes = 0

    def information_distance(
        self,
        p_i: float,
        p_j: float,
        eps: float = 1e-12
    ) -> float:
        """
        Effective distance from information content.

        d = -log(I)

        For QTC-v1 we use probability overlap
        as a simple proxy for mutual information.
        """

        info = max(min(p_i, p_j), eps)

        return float(-np.log(info))

    def build_distance_matrix(
        self,
        state: QuantumState
    ) -> np.ndarray:
        """
        Construct pairwise information distances.
        """

        probs = state.probabilities()

        n = len(probs)

        D = np.zeros((n, n))

        for i in range(n):
            for j in range(n):

                if i == j:
                    D[i, j] = 0.0

                else:
                    D[i, j] = self.information_distance(
                        probs[i],
                        probs[j]
                    )

        return D

    def reconstruct_metric(
        self,
        distance_matrix: np.ndarray
    ) -> np.ndarray:
        """
        Simplified metric reconstruction.

        g_ij = exp(-d_ij)
        """

        return np.exp(-distance_matrix)

    def build(
        self,
        state: QuantumState
    ) -> np.ndarray:
        """
        Full geometry reconstruction.
        """

        self.distance_matrix = (
            self.build_distance_matrix(state)
        )

        self.metric = (
            self.reconstruct_metric(
                self.distance_matrix
            )
        )

        self.num_nodes = len(state.vector)

        return self.metric

    def curvature_proxy(self) -> float:
        """
        Simple curvature estimator.

        QTC hypothesis:
            curvature ~ entropy gradient
        """

        if self.metric is None:
            return 0.0

        return float(
            np.var(self.metric)
        )

    def summary(self):
        """
        Geometry status report.
        """

        return {
            "nodes": self.num_nodes,
            "metric_shape":
                None
                if self.metric is None
                else self.metric.shape,
            "curvature_proxy":
                self.curvature_proxy(),
        }

    def __repr__(self):

        return (
            f"EmergentGeometry("
            f"nodes={self.num_nodes})"
        )
```
