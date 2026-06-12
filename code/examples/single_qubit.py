```python
"""
QTC-v1 Example

Single Qubit Demonstration

Author: Bui Dinh Hoang
"""

import numpy as np

from qtc_core.state import QuantumState
from qtc_core.entropy import EntropyCalculator
from qtc_core.rgflow import RGFlow
from qtc_core.geometry import EmergentGeometry
from qtc_core.observables import ObservableCalculator


def main():

    print("= - single_qubit.py:21" * 60)
    print("QTCv1 : Single Qubit Example - single_qubit.py:22")
    print("= - single_qubit.py:23" * 60)

    # --------------------------------------------------
    # Create quantum state
    # |ψ> = (|0> + |1>) / √2
    # --------------------------------------------------

    psi = QuantumState(
        [
            1 / np.sqrt(2),
            1 / np.sqrt(2)
        ]
    )

    print("\nQuantum State - single_qubit.py:37")
    print("")
    print(psi)

    # --------------------------------------------------
    # Density Matrix
    # --------------------------------------------------

    rho = psi.density_matrix()

    print("\nDensity Matrix - single_qubit.py:47")
    print("")
    print(rho)

    # --------------------------------------------------
    # Entropy
    # --------------------------------------------------

    entropy = EntropyCalculator.von_neumann(
        rho
    )

    print("\nVon Neumann Entropy - single_qubit.py:59")
    print("")
    print(entropy)

    # --------------------------------------------------
    # Information Content
    # --------------------------------------------------

    info = ObservableCalculator.information_content(
        psi
    )

    print("\nInformation Content - single_qubit.py:71")
    print("")
    print(info)

    # --------------------------------------------------
    # RG Flow
    # --------------------------------------------------

    rg = RGFlow()

    psi_rg = rg.step(psi)

    print("\nAfter RG Step - single_qubit.py:83")
    print("")
    print(psi_rg)

    print("\nRG Summary - single_qubit.py:87")
    print("")
    print(rg.summary())

    # --------------------------------------------------
    # Emergent Geometry
    # --------------------------------------------------

    geom = EmergentGeometry()

    metric = geom.build(psi)

    print("\nEmergent Metric - single_qubit.py:99")
    print("")
    print(metric)

    print("\nGeometry Summary - single_qubit.py:103")
    print("")
    print(geom.summary())

    # --------------------------------------------------
    # Observables
    # --------------------------------------------------

    print("\nObservable Summary - single_qubit.py:111")
    print("")
    print(
        ObservableCalculator.summary(
            psi
        )
    )

    # --------------------------------------------------
    # Example Operator
    # Pauli Z
    # --------------------------------------------------

    sigma_z = np.array(
        [
            [1, 0],
            [0, -1]
        ]
    )

    expectation = (
        ObservableCalculator
        .expectation_value(
            psi,
            sigma_z
        )
    )

    print("\n<σz> - single_qubit.py:139")
    print("")
    print(expectation)

    print("\nDone. - single_qubit.py:143")
    print("= - single_qubit.py:144" * 60)


if __name__ == "__main__":
    main()
```
