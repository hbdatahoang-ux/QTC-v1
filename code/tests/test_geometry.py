"""
QTC-v1 Tests

test_geometry.py

Unit tests for EmergentGeometry.
"""

import numpy as np

from qtc_core.state import QuantumState
from qtc_core.geometry import EmergentGeometry


def test_geometry_initialization():
    """
    Geometry object initializes correctly.
    """

    geom = EmergentGeometry()

    assert geom.metric is None
    assert geom.distance_matrix is None
    assert geom.num_nodes == 0


def test_information_distance_positive():
    """
    Distances should be non-negative.
    """

    geom = EmergentGeometry()

    d = geom.information_distance(
        0.5,
        0.5
    )

    assert d >= 0.0


def test_information_distance_symmetry():
    """
    d(i,j) = d(j,i)
    """

    geom = EmergentGeometry()

    d1 = geom.information_distance(
        0.5,
        0.2
    )

    d2 = geom.information_distance(
        0.2,
        0.5
    )

    assert np.isclose(d1, d2)


def test_distance_matrix_shape():
    """
    Distance matrix dimensions.
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    geom = EmergentGeometry()

    D = geom.build_distance_matrix(
        psi
    )

    assert D.shape == (4, 4)


def test_distance_matrix_diagonal_zero():
    """
    d(i,i)=0
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    geom = EmergentGeometry()

    D = geom.build_distance_matrix(
        psi
    )

    assert np.allclose(
        np.diag(D),
        0.0
    )


def test_distance_matrix_symmetric():
    """
    D = D^T
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    geom = EmergentGeometry()

    D = geom.build_distance_matrix(
        psi
    )

    assert np.allclose(
        D,
        D.T
    )


def test_metric_shape():
    """
    Metric dimensions.
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    geom = EmergentGeometry()

    metric = geom.build(
        psi
    )

    assert metric.shape == (4, 4)


def test_metric_diagonal_unity():
    """
    g(i,i)=1
    because exp(0)=1
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    geom = EmergentGeometry()

    metric = geom.build(
        psi
    )

    assert np.allclose(
        np.diag(metric),
        1.0
    )


def test_build_updates_node_count():
    """
    Geometry should know number of nodes.
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    geom = EmergentGeometry()

    geom.build(psi)

    assert geom.num_nodes == 4


def test_curvature_proxy_nonnegative():
    """
    Variance must be non-negative.
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    geom = EmergentGeometry()

    geom.build(psi)

    curvature = geom.curvature_proxy()

    assert curvature >= 0.0


def test_summary_contains_expected_fields():
    """
    Summary output structure.
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    geom = EmergentGeometry()

    geom.build(psi)

    summary = geom.summary()

    assert "nodes" in summary
    assert "metric_shape" in summary
    assert "curvature_proxy" in summary


def test_metric_values_bounded():
    """
    Since metric = exp(-distance),
    all values should lie in (0,1].
    """

    psi = QuantumState(
        [1, 1, 1, 1]
    )

    geom = EmergentGeometry()

    metric = geom.build(
        psi
    )

    assert np.all(metric > 0)
    assert np.all(metric <= 1.0)