```python
"""
QTC-v1 Example

Spin Chain Example

Author: Bui Dinh Hoang
"""

import numpy as np

from qtc_core.state import QuantumState
from qtc_core.rgflow import RGFlow
from qtc_core.geometry import EmergentGeometry
from qtc_core.observables import ObservableCalculator


def create_uniform_chain(
    n_sites: int
):
    """
    Create a simple normalized state
    distributed across all sites.
    """

    state = np.ones(
        n_sites,
        dtype=np.complex128
    )

    state /= np.linalg.norm(state)

    return state


def create_localized_chain(
    n_sites: int,
    position: int
):
    """
    Localized excitation.
    """

    state = np.zeros(
        n_sites,
        dtype=np.complex128
    )

    state[position] = 1.0

    return state


def print_matrix(
    matrix,
    title
):
    print("\n - spin_chain.py:58" + title)
    print("" * len(title))
    print(
        np.array_str(
            matrix,
            precision=3,
            suppress_small=True
        )
    )


def main():

    print("= - spin_chain.py:71" * 70)
    print("QTCv1 : Spin Chain Example - spin_chain.py:72")
    print("= - spin_chain.py:73" * 70)

    # --------------------------------------------------
    # Chain Size
    # --------------------------------------------------

    n_sites = 8

    # --------------------------------------------------
    # Uniform State
    # --------------------------------------------------

    chain_state = (
        create_uniform_chain(
            n_sites
        )
    )

    psi = QuantumState(
        chain_state
    )

    print("\nSpin Chain State - spin_chain.py:95")
    print("")
    print(psi)

    print("\nHilbert Dimension - spin_chain.py:99")
    print("")
    print(psi.dimension)

    # --------------------------------------------------
    # Probabilities
    # --------------------------------------------------

    print("\nProbability Distribution - spin_chain.py:107")
    print("")
    print(
        np.round(
            psi.probabilities(),
            4
        )
    )

    # --------------------------------------------------
    # Information Content
    # --------------------------------------------------

    info = (
        ObservableCalculator
        .information_content(
            psi
        )
    )

    print("\nInformation Content - spin_chain.py:127")
    print("")
    print(info)

    # --------------------------------------------------
    # Geometry Reconstruction
    # --------------------------------------------------

    geom = EmergentGeometry()

    metric = geom.build(psi)

    print_matrix(
        geom.distance_matrix,
        "Distance Matrix"
    )

    print_matrix(
        metric,
        "Metric Matrix"
    )

    print("\nGeometry Summary - spin_chain.py:149")
    print("")
    print(
        geom.summary()
    )

    # --------------------------------------------------
    # RG Evolution
    # --------------------------------------------------

    rg = RGFlow()

    current = psi

    print("\nRG Evolution - spin_chain.py:163")
    print("")

    for step in range(3):

        current = rg.step(
            current
        )

        print(
            f"Step {step + 1}: "
            f"dimension = "
            f"{current.dimension}"
        )

    print("\nRG Summary - spin_chain.py:178")
    print("")
    print(
        rg.summary()
    )

    # --------------------------------------------------
    # Final Geometry
    # --------------------------------------------------

    geom_final = (
        EmergentGeometry()
    )

    metric_final = (
        geom_final.build(
            current
        )
    )

    print_matrix(
        metric_final,
        "Final Metric"
    )

    # --------------------------------------------------
    # Observables
    # --------------------------------------------------

    print("\nObservable Summary - spin_chain.py:207")
    print("")

    print(
        ObservableCalculator
        .summary(current)
    )

    print("\nDone. - spin_chain.py:215")
    print("= - spin_chain.py:216" * 70)


if __name__ == "__main__":
    main()
```
