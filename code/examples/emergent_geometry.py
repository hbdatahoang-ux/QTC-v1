```python
"""
QTC-v1 Example

Emergent Geometry Demonstration

Author: Bui Dinh Hoang
"""

import numpy as np

from qtc_core.state import QuantumState
from qtc_core.geometry import EmergentGeometry
from qtc_core.entropy import EntropyCalculator


def create_clustered_state():
    """
    Construct a state with two
    information clusters.

    Sites:
        0 1 | 2 3

    Cluster A: strong amplitudes
    Cluster B: weak amplitudes
    """

    state = np.array(
        [
            0.70,
            0.70,
            0.10,
            0.10
        ],
        dtype=np.complex128
    )

    return QuantumState(state)


def print_matrix(name, matrix):

    print(f"\n{name} - emergent_geometry.py:44")
    print("" * len(name))

    print(
        np.array_str(
            matrix,
            precision=3,
            suppress_small=True
        )
    )


def analyze_geometry(geom):

    D = geom.distance_matrix

    print("\nPairwise Distances - emergent_geometry.py:60")
    print("")

    n = len(D)

    for i in range(n):
        for j in range(i + 1, n):

            print(
                f"d({i},{j}) = "
                f"{D[i,j]:.4f}"
            )


def main():

    print("= - emergent_geometry.py:76" * 70)
    print("QTCv1 : Emergent Geometry Example - emergent_geometry.py:77")
    print("= - emergent_geometry.py:78" * 70)

    # -----------------------------------
    # Build quantum state
    # -----------------------------------

    psi = create_clustered_state()

    print("\nQuantum State - emergent_geometry.py:86")
    print("")
    print(psi)

    # -----------------------------------
    # Probability structure
    # -----------------------------------

    probs = psi.probabilities()

    print("\nProbabilities - emergent_geometry.py:96")
    print("")
    print(
        np.round(
            probs,
            4
        )
    )

    # -----------------------------------
    # Information content
    # -----------------------------------

    info = (
        EntropyCalculator.shannon(
            probs
        )
    )

    print("\nInformation Content - emergent_geometry.py:115")
    print("")
    print(info)

    # -----------------------------------
    # Geometry reconstruction
    # -----------------------------------

    geom = EmergentGeometry()

    metric = geom.build(psi)

    print_matrix(
        "Distance Matrix",
        geom.distance_matrix
    )

    print_matrix(
        "Metric Matrix",
        metric
    )

    analyze_geometry(geom)

    # -----------------------------------
    # Curvature estimate
    # -----------------------------------

    curvature = (
        geom.curvature_proxy()
    )

    print("\nCurvature Proxy - emergent_geometry.py:147")
    print("")
    print(curvature)

    # -----------------------------------
    # Geometry summary
    # -----------------------------------

    print("\nGeometry Summary - emergent_geometry.py:155")
    print("")

    print(
        geom.summary()
    )

    print("\nInterpretation - emergent_geometry.py:162")
    print("")

    print(
        "High information overlap "
        "corresponds to shorter "
        "effective distance."
    )

    print(
        "Weak information overlap "
        "corresponds to larger "
        "effective distance."
    )

    print(
        "Geometry emerges from "
        "the information structure."
    )

    print("\nDone. - emergent_geometry.py:182")
    print("= - emergent_geometry.py:183" * 70)


if __name__ == "__main__":
    main()
```
