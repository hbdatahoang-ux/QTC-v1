```python
"""
QTC-v1 Tests

test_rgflow.py

Unit tests for RGFlow.
"""

import numpy as np

from qtc_core.state import QuantumState
from qtc_core.rgflow import RGFlow


def test_rgflow_initial_state():
    """
    RGFlow should initialize correctly.
    """

    rg = RGFlow()

    assert rg.scale == 1.0
    assert rg.step_count == 0


def test_single_rg_step_updates_scale():
    """
    One RG step doubles scale.
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    rg = RGFlow()

    rg.step(psi)

    assert rg.scale == 2.0
    assert rg.step_count == 1


def test_multiple_rg_steps():
    """
    Multiple RG steps update scale correctly.
    """

    psi = QuantumState(
        np.ones(8)
    )

    rg = RGFlow()

    rg.flow(
        psi,
        steps=3
    )

    assert rg.scale == 8.0
    assert rg.step_count == 3


def test_dimension_reduction():
    """
    Coarse-graining should reduce dimension.
    """

    psi = QuantumState(
        np.ones(8)
    )

    rg = RGFlow()

    reduced = rg.step(psi)

    assert reduced.dimension == 4


def test_dimension_reduction_twice():
    """
    8 -> 4 -> 2
    """

    psi = QuantumState(
        np.ones(8)
    )

    rg = RGFlow()

    psi = rg.step(psi)

    psi = rg.step(psi)

    assert psi.dimension == 2


def test_correlation_length():
    """
    ξ = ξ0 * scale
    """

    rg = RGFlow()

    rg.scale = 4.0

    xi = rg.correlation_length(
        xi0=2.0
    )

    assert xi == 8.0


def test_reset():
    """
    Reset should restore defaults.
    """

    rg = RGFlow()

    rg.scale = 16.0
    rg.step_count = 5

    rg.reset()

    assert rg.scale == 1.0
    assert rg.step_count == 0


def test_coarse_grain_preserves_normalization():
    """
    Output state must remain normalized.
    """

    psi = QuantumState(
        np.ones(8)
    )

    rg = RGFlow()

    reduced = rg.step(psi)

    norm = np.linalg.norm(
        reduced.vector
    )

    assert np.isclose(
        norm,
        1.0
    )


def test_flow_returns_quantum_state():
    """
    RG flow should return QuantumState.
    """

    psi = QuantumState(
        np.ones(8)
    )

    rg = RGFlow()

    result = rg.flow(
        psi,
        steps=2
    )

    assert isinstance(
        result,
        QuantumState
    )


def test_summary_structure():
    """
    Summary should contain expected fields.
    """

    rg = RGFlow()

    summary = rg.summary()

    assert "scale" in summary
    assert "steps" in summary
    assert "correlation_length" in summary
```
