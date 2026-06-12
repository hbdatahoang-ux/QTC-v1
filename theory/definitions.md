# QTC-v1 Definitions

## Definition 1: Hilbert Space

Let H be a finite-dimensional Hilbert space

H ≅ C^n

equipped with the standard inner product.

All quantum states considered in QTC-v1 are defined on H.

---

# Definition 2: Density State

A density state is an operator

ρ : H → H

such that

ρ ≥ 0

Tr(ρ) = 1

The set of all density states is denoted

D(H).

---

# Definition 3: Coarse-Graining Scale

A coarse-graining scale λ is a nonnegative parameter

λ ≥ 0

which labels the level of effective description.

Larger λ corresponds to stronger coarse-graining.

---

# Definition 4: Kernel Operator

A kernel operator K is a bounded positive semi-definite map

K : D(H) → D(H)

satisfying

K ≥ 0.

The kernel determines how neighboring states contribute to the effective RG evolution.

---

# Definition 5: Kernel Weight Function

Associated with K is a weight function

w(i,j) ≥ 0

which measures the influence of state j on state i during coarse-graining.

The normalization condition is

Σ_j w(i,j) = 1.

---

# Definition 6: RG Transformation

The QTC renormalization operator is

T_K : D(H) → D(H)

defined by

ρ' = T_K(ρ).

The precise functional form of T_K is specified in the model construction.

---

# Definition 7: RG Trajectory

Given an initial state

ρ₀

the sequence

ρ₀,
ρ₁ = T_K(ρ₀),
ρ₂ = T_K²(ρ₀),
...

is called an RG trajectory.

---

# Definition 8: Fixed Point

A density state

ρ*

is a fixed point if

T_K(ρ*) = ρ*.

The set of all fixed points is denoted

Fix(T_K).

---

# Definition 9: Stable Fixed Point

A fixed point ρ* is stable if

lim(n→∞) T_Kⁿ(ρ) = ρ*

for all states ρ in a neighborhood of ρ*.

---

# Definition 10: Information Functional

An information functional is a map

I : D(H) → R

such that

I[T_K(ρ)] ≤ I[ρ].

Examples include:

* von Neumann entropy
* relative entropy
* generalized coarse-grained entropy

---

# Definition 11: Information Distance

For two states ρ₁ and ρ₂ define

d(ρ₁,ρ₂)

as a distinguishability measure satisfying

d ≥ 0

d(ρ₁,ρ₂)=0 iff ρ₁=ρ₂

and symmetry conditions where applicable.

Examples:

* Bures distance
* Quantum Fisher metric
* Relative entropy distance

---

# Definition 12: Emergent Information Geometry

The manifold formed by RG fixed points

M = Fix(T_K)

together with a metric tensor

g_ij

derived from information distance

defines the emergent information geometry of QTC.

---

# Definition 13: QTC Flow

The pair

(K, T_K)

is called a QTC flow if:

1. T_K is CPTP.
2. Fixed points exist.
3. Information monotonicity holds.
4. RG trajectories remain inside D(H).

---

# Minimal Computational Objects

The following objects must exist in code:

DensityState
Kernel
RGFlow
FixedPoint
InformationMetric

These form the core implementation layer of QTC-v1.
