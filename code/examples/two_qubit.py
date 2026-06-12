```python
"""
QTC-v1 Example

Two-Qubit Entanglement Example

Author: Bui Dinh Hoang
"""

import numpy as np

from qtc_core.state import QuantumState
from qtc_core.entropy import EntropyCalculator
from qtc_core.rgflow import RGFlow
from qtc_core.geometry import EmergentGeometry
from qtc_core.observables import ObservableCalculator


def reduced_density_matrix(
    state_vector,
    subsystem="A"
):
    """
    Reduced density matrix
    for Bell-state examples.

    Assumes 2 qubits.
    """

    psi = np.asarray(
        state_vector,
        dtype=np.complex128
    )

    rho = np.outer(
        psi,
        psi.conjugate()
    )

    rho = rho.reshape(
        2, 2,
        2, 2
    )

    if subsystem == "A":

        return np.trace(
            rho,
            axis1=1,
            axis2=3
        )

    return np.trace(
        rho,
        axis1=0,
        axis2=2
    )


def main():

    print("= - two_qubit.py:62" * 60)
    print("QTCv1 : Two Qubit Example - two_qubit.py:63")
    print("= - two_qubit.py:64" * 60)

    # --------------------------------------------------
    # Bell State
    #
    # |Φ+> = (|00> + |11>) / √2
    # --------------------------------------------------

    bell = np.array(
        [
            1 / np.sqrt(2),
            0,
            0,
            1 / np.sqrt(2)
        ],
        dtype=np.complex128
    )

    psi = QuantumState(bell)

    print("\nBell State - two_qubit.py:84")
    print("")
    print(psi)

    # --------------------------------------------------
    # Density Matrix
    # --------------------------------------------------

    rho = psi.density_matrix()

    print("\nDensity Matrix - two_qubit.py:94")
    print("")
    print(rho)

    # --------------------------------------------------
    # Global Entropy
    # --------------------------------------------------

    global_entropy = (
        EntropyCalculator
        .von_neumann(rho)
    )

    print("\nGlobal Entropy - two_qubit.py:107")
    print("")
    print(global_entropy)

    # --------------------------------------------------
    # Reduced Density Matrices
    # --------------------------------------------------

    rho_A = reduced_density_matrix(
        bell,
        "A"
    )

    rho_B = reduced_density_matrix(
        bell,
        "B"
    )

    print("\nReduced Density Matrix A - two_qubit.py:125")
    print("")
    print(rho_A)

    print("\nReduced Density Matrix B - two_qubit.py:129")
    print("")
    print(rho_B)

    # --------------------------------------------------
    # Entanglement Entropy
    # --------------------------------------------------

    entropy_A = (
        EntropyCalculator
        .von_neumann(rho_A)
    )

    entropy_B = (
        EntropyCalculator
        .von_neumann(rho_B)
    )

    print("\nSubsystem Entropy - two_qubit.py:147")
    print("")
    print("S(A) = - two_qubit.py:149", entropy_A)
    print("S(B) = - two_qubit.py:150", entropy_B)

    # --------------------------------------------------
    # Mutual Information
    # --------------------------------------------------

    mutual_info = (
        EntropyCalculator
        .mutual_information(
            entropy_A,
            entropy_B,
            global_entropy
        )
    )

    print("\nMutual Information - two_qubit.py:165")
    print("")
    print(mutual_info)

    # --------------------------------------------------
    # RG Flow
    # --------------------------------------------------

    rg = RGFlow()

    psi_rg = rg.step(psi)

    print("\nAfter RG Step - two_qubit.py:177")
    print("")
    print(psi_rg)

    print("\nRG Summary - two_qubit.py:181")
    print("")
    print(rg.summary())

    # --------------------------------------------------
    # Emergent Geometry
    # --------------------------------------------------

    geom = EmergentGeometry()

    metric = geom.build(psi)

    print("\nEmergent Metric - two_qubit.py:193")
    print("")
    print(metric)

    print("\nGeometry Summary - two_qubit.py:197")
    print("")
    print(geom.summary())

    # --------------------------------------------------
    # Observables
    # --------------------------------------------------

    print("\nObservable Summary - two_qubit.py:205")
    print("")
    print(
        ObservableCalculator.summary(
            psi
        )
    )

    print("\nDone. - two_qubit.py:213")
    print("= - two_qubit.py:214" * 60)


if __name__ == "__main__":
    main()
```
