# Dilution mechanism — closed-form calculation in the h = 0 limit

**Status:** derived 2 December 2026 (Jett, pass 2), checked numerically from
the closed form below. **This is the h = 0 limit, not a derivation of e15's
numbers** — e15 runs the transverse-field Ising model at h = 0.5. The
calculation explains the *mechanism* (why more neighbors means less pairwise
entanglement) and reproduces the direction and size of the measured drop. It
does not derive e15's h = 0.5 values.

## What e15 measured

`e15.py`: n = 12, transverse-field Ising (h = 0.5, τ = 1), initial |+⟩^⊗n,
neighbor mutual information after one burst. At J = 1.16: **0.220 on a ring
(degree 2) vs 0.055 on the 2D grid (degree 4)** — a ~4× drop, inside the
3–10× range across the tested graphs (see README, "Why only 1D survives").

## Setup (h = 0)

H = Σ_{⟨ij⟩} J Z_i Z_j on graph G (no transverse field), initial |+⟩^⊗n,
evolve for time τ. Write θ = τJ and let d_a, d_b be the degrees of the two
qubits of an edge (a, b).

The two-qubit reduced state on the edge is exact:

$$\rho_{ab}(z, z') = \tfrac{1}{4}\, e^{-i\theta(z_a z_b - z'_a z'_b)} \cos(\theta(z_a - z'_a))^{d_a - 1} \cos(\theta(z_b - z'_b))^{d_b - 1}.$$

Derivation: the full state is 2^(−n/2) Σ_z e^(−iθE(z)) |z⟩ with
E(z) = Σ_{⟨ij⟩} z_i z_j. Tracing out everything except (a, b), each neighbor
of a (other than b) contributes Σ_{z_i=±1} e^(−iθz_i(z_a − z′_a)) =
2cos(θ(z_a − z′_a)), and likewise for b; the remaining vertices contribute
factors of 2. The phase is the edge's own contribution.

The single-qubit state has eigenvalues (1 ± cos(2θ)^d)/2, so

$$S_a = h_2\!\left(\tfrac{1 + \cos(2\theta)^d}{2}\right),$$

with h_2 the binary entropy (natural log). The mechanism is visible in the
formula: every off-diagonal coherence of ρ_ab carries a factor
cos(2θ)^(d−1) — one for each *other* neighbor, whose random phase dephases
the pair. As the degree grows (and |cos 2θ| < 1), ρ_ab → I/4 and the
mutual information I(a:b) = 2S_a − S_ab → 0.

## Numbers at τJ = 1.16 (e15's quoted point)

cos(2θ) = −0.6811. From the closed form (eigenvalues of ρ_ab computed
numerically from the formula above, not from a simulation):

| degree d | S_a | S_ab | MI = 2S_a − S_ab | coherence \|cos 2θ\|^(d−1) |
|---|---|---|---|---|
| 2 (ring) | 0.581 | 0.878 | **0.285** | 0.681 |
| 4 (grid) | 0.670 | 1.285 | **0.055** | 0.316 |
| 6 (ring+3) | 0.688 | 1.365 | **0.012** | 0.147 |

Ratio d=2/d=4 ≈ 5.2×, against e15's measured 4.0× (0.220/0.055). The
h = 0 values land close to the h = 0.5 measurements — the grid value
matches to three decimals (0.055 vs 0.055). **That match is coincidence,
not a fit**: nothing in the h = 0 calculation knows about h = 0.5, and the
ring value differs (0.285 vs 0.220). What the calculation establishes is
the mechanism and the scaling: neighbor phases dephase the pair, the
suppression goes as cos(2θ)^(d−1) per coherence, and the drop from degree
2 to degree 4 is a factor of several, not a small correction.

Sanity checks on the closed form: MI → 0 as θ → 0 (product state); all
eigenvalues of ρ_ab are positive and Tr ρ_ab = 1 at the tabulated points
(e.g. d = 2 eigenvalues 0.025, 0.134, 0.134, 0.707). Independent
recomputation, 2 December 2026 (Jett, pass 3): the closed-form ρ_ab was
rebuilt from the formula above and diagonalized directly — MI 0.285
(d = 2), 0.055 (d = 4), 0.012 (d = 6) at τJ = 1.16, d = 2 eigenvalues
0.025, 0.134, 0.134, 0.707 as stated, and MI = 0.0018 at θ = 0.01, d = 2,
tending to 0. The tabulated numbers are confirmed, not taken on trust
from the derivation pass.

## What this does and doesn't settle

- **Settles:** the dilution has a concrete mechanism in the h = 0 limit —
  each extra neighbor multiplies the pair's coherences by another cos(2θ).
  It is not a monogamy effect (see the CKW correction in the README) and
  not a numerical artifact.
- **Doesn't settle:** whether the same closed form governs e15's h = 0.5
  numbers, or what happens at other (h, τ, J). The transverse field mixes
  the Z-basis phases the calculation relies on.

## Testable prediction (idea I40)

Run e15 with h = 0. The closed form above then applies exactly: at τJ =
1.16 the neighbor mutual information should be 0.285 (degree 2), 0.055
(degree 4), and 0.012 (degree 6). If the h = 0 run disagrees, the
derivation above is wrong somewhere — that is the falsifier. If it agrees,
the next question is how the transverse field deforms the cos(2θ)^(d−1)
scaling, which is a separate calculation.
