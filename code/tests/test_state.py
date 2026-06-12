```python
"""
QTC-v1 Tests

test_state.py

Unit tests for QuantumState.
"""

import numpy as np

from qtc_core.state import QuantumState


def test_state_normalization():
    """
    State should automatically normalize.
    """

    psi = QuantumState(
        [2.0, 0.0]
    )

    expected = np.array(
        [1.0, 0.0],
        dtype=np.complex128
    )

    assert np.allclose(
        psi.vector,
        expected
    )


def test_dimension():
    """
    Hilbert-space dimension.
    """

    psi = QuantumState(
        [1, 0, 0, 0]
    )

    assert psi.dimension == 4


def test_density_matrix_shape():
    """
    Density matrix dimensions.
    """

    psi = QuantumState(
        [1, 0]
    )

    rho = psi.density_matrix()

    assert rho.shape == (2, 2)


def test_density_matrix_trace():
    """
    Trace(ρ) must equal 1.
    """

    psi = QuantumState(
        [1, 0]
    )

    rho = psi.density_matrix()

    assert np.isclose(
        np.trace(rho),
        1.0
    )


def test_probabilities_sum_to_one():
    """
    Probabilities must sum to one.
    """

    psi = QuantumState(
        [
            1 / np.sqrt(2),
            1 / np.sqrt(2)
        ]
    )

    probs = psi.probabilities()

    assert np.isclose(
        np.sum(probs),
        1.0
    )


def test_entropy_pure_state():
    """
    Pure state entropy should be zero.
    """

    psi = QuantumState(
        [1, 0]
    )

    assert np.isclose(
        psi.entropy(),
        0.0
    )


def test_copy_creates_new_object():
    """
    Copy must be independent.
    """

    psi1 = QuantumState(
        [1, 0]
    )

    psi2 = psi1.copy()

    psi2.vector[0] = 0

    assert not np.array_equal(
        psi1.vector,
        psi2.vector
    )


def test_expectation_pauli_z_up():
    """
    <0|σz|0> = +1
    """

    psi = QuantumState(
        [1, 0]
    )

    sigma_z = np.array(
        [
            [1, 0],
            [0, -1]
        ]
    )

    value = psi.expectation(
        sigma_z
    )

    assert np.isclose(
        value,
        1.0
    )


def test_expectation_pauli_z_plus_state():
    """
    <+|σz|+> = 0
    """

    psi = QuantumState(
        [
            1 / np.sqrt(2),
            1 / np.sqrt(2)
        ]
    )

    sigma_z = np.array(
        [
            [1, 0],
            [0, -1]
        ]
    )

    value = psi.expectation(
        sigma_z
    )

    assert np.isclose(
        value,
        0.0
    )


def test_unitary_evolution_preserves_norm():
    """
    Unitary evolution should preserve norm.
    """

    psi = QuantumState(
        [1, 0]
    )

    sigma_x = np.array(
        [
            [0, 1],
            [1, 0]
        ]
    )

    psi.evolve(
        sigma_x
    )

    norm = np.linalg.norm(
        psi.vector
    )

    assert np.isclose(
        norm,
        1.0
    )
```
