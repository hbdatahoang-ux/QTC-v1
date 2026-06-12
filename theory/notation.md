# QTC-v1 Notation

## Purpose

This document defines the notation used throughout the Quantum Topological Cosmology (QTC) framework.

All symbols appearing in the axioms, definitions, theorems, proofs, codebase, and papers should conform to this reference.

---

# 1. Fundamental Objects

| Symbol            | Meaning                       |                      |
| ----------------- | ----------------------------- | -------------------- |
| ( \mathcal{H} )   | Global Hilbert space          |                      |
| ( \mathcal{H}_i ) | Local subsystem Hilbert space |                      |
| (                 | \Psi\rangle )                 | Global quantum state |
| (                 | \psi_i\rangle )               | Local quantum state  |
| ( \rho )          | Density matrix                |                      |
| ( \rho_i )        | Reduced density matrix        |                      |

---

# 2. Information-Theoretic Quantities

## Entropy

Von Neumann entropy:

[
S(\rho)
=======

-\mathrm{Tr}
\left(
\rho \log \rho
\right)
]

| Symbol   | Meaning                |
| -------- | ---------------------- |
| (S)      | Entropy                |
| (S(A))   | Entropy of subsystem A |
| (S(A,B)) | Joint entropy          |

---

## Mutual Information

[
I(A,B)
======

S(A)
+
S(B)
----

S(A,B)
]

| Symbol   | Meaning                                       |
| -------- | --------------------------------------------- |
| (I(A,B)) | Mutual information                            |
| (I_{ij}) | Mutual information between subsystems i and j |

---

# 3. Emergent Geometry

## Distance

Effective distance:

[
d_{ij}
======

-\log
\left(
\frac{I_{ij}}{I_0}
\right)
]

| Symbol   | Meaning                         |
| -------- | ------------------------------- |
| (d_{ij}) | Emergent distance               |
| (I_0)    | Information normalization scale |

---

## Metric

| Symbol       | Meaning                |
| ------------ | ---------------------- |
| (g_{\mu\nu}) | Emergent metric tensor |
| (g^{\mu\nu}) | Inverse metric         |
| (ds^2)       | Line element           |

Metric form:

[
ds^2
====

g_{\mu\nu}
dx^\mu
dx^\nu
]

---

# 4. Curvature

| Symbol                 | Meaning        |
| ---------------------- | -------------- |
| (R)                    | Ricci scalar   |
| (R_{\mu\nu})           | Ricci tensor   |
| (R_{\mu\nu\rho\sigma}) | Riemann tensor |

Entropy-curvature relation (QTC hypothesis):

[
R
\propto
\nabla^2 S
]

---

# 5. Renormalization Group

| Symbol    | Meaning            |
| --------- | ------------------ |
| (\Lambda) | RG scale           |
| (b)       | RG scaling factor  |
| (\xi)     | Correlation length |

Scaling rule:

[
\xi
\rightarrow
b\xi
]

with

[
b>1
]

for coarse-graining.

---

# 6. Cosmology

| Symbol | Meaning          |
| ------ | ---------------- |
| (a(t)) | Scale factor     |
| (H(t)) | Hubble parameter |
| (t)    | Cosmic time      |

Hubble parameter:

[
H
=

\frac{\dot a}{a}
]

---

## FLRW Metric

[
ds^2
====

-dt^2
+
a^2(t)d\Sigma^2
]

where

[
d\Sigma^2
]

denotes the spatial metric.

---

# 7. QTC-Specific Symbols

| Symbol        | Meaning                     |
| ------------- | --------------------------- |
| (Q)           | Quantum information content |
| (E)           | Emergent energy             |
| (M)           | Emergent mass               |
| (\mathcal{R}) | RG flow operator            |
| (\mathcal{G}) | Geometry reconstruction map |
| (\mathcal{C}) | Coarse-graining operator    |

---

# 8. Operators

| Symbol   | Meaning                    |
| -------- | -------------------------- |
| (\hat H) | Hamiltonian                |
| (\hat O) | Observable                 |
| (\hat U) | Unitary evolution operator |

Quantum evolution:

[
|\Psi(t)\rangle
===============

\hat U(t)
|\Psi(0)\rangle
]

---

# 9. Tensor Network Notation

| Symbol | Meaning                                         |
| ------ | ----------------------------------------------- |
| (T)    | Tensor                                          |
| (\chi) | Bond dimension                                  |
| MERA   | Multi-scale Entanglement Renormalization Ansatz |
| TN     | Tensor Network                                  |

---

# 10. Conventions

Indices:

[
\mu,\nu,\rho,\sigma
===================

0,1,2,3
]

denote spacetime coordinates.

Spatial indices:

[
i,j,k
=====

1,2,3
]

Natural units:

[
c = \hbar = k_B = 1
]

unless otherwise specified.

---

# Summary

QTC adopts the principle that:

1. Quantum information is fundamental.
2. Entropy determines geometry.
3. Geometry emerges through RG flow.
4. Cosmological expansion is a large-scale manifestation of information coarse-graining.

All future versions of QTC should remain compatible with this notation whenever possible.
