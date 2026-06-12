```python
"""
QTC-v1 Core Kernel

Central engine for Quantum Topological Cosmology (QTC).

Author: Bui Dinh Hoang
Version: QTC-v1
"""

from typing import Optional

from .state import QuantumState
from .rgflow import RGFlow
from .geometry import EmergentGeometry


class QTCKernel:
    """
    Main QTC engine.

    Responsibilities:
    - Store quantum state
    - Apply RG evolution
    - Reconstruct geometry
    """

    def __init__(
        self,
        state: Optional[QuantumState] = None,
        rgflow: Optional[RGFlow] = None,
        geometry: Optional[EmergentGeometry] = None,
    ):
        self.state = state or QuantumState()
        self.rgflow = rgflow or RGFlow()
        self.geometry = geometry or EmergentGeometry()

    def evolve(self, steps: int = 1):
        """
        Apply RG flow for a number of steps.
        """

        for _ in range(steps):
            self.state = self.rgflow.step(self.state)

        return self.state

    def reconstruct_geometry(self):
        """
        Build emergent geometry from current state.
        """

        return self.geometry.build(self.state)

    def run(self, steps: int = 1):
        """
        Full QTC pipeline:
        State -> RG Flow -> Geometry
        """

        self.evolve(steps)

        metric = self.reconstruct_geometry()

        return {
            "state": self.state,
            "geometry": metric,
        }

    def summary(self):
        """
        Human-readable status report.
        """

        return {
            "state_dimension": self.state.dimension,
            "rg_scale": self.rgflow.scale,
            "geometry_nodes": self.geometry.num_nodes,
        }
```
