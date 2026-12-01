# Theory sketch — the equations discussed

1 December 2026. Assembled from published pieces; the stitching is a toy, not a theory. Notation: ħ is the reduced Planck constant, m is mass, ψ is the wave function.

## 1. Pilot-wave (de Broglie–Bohm)

Wave evolves by the ordinary Schrödinger equation:

    iħ ∂ψ/∂t = −(ħ²/2m) ∇²ψ + Vψ

Write ψ = R·e^(iS/ħ). The particle has a definite position and moves along the phase gradient:

    dx/dt = ∇S / m

If initial positions are distributed as ρ = |ψ|² ("quantum equilibrium"), they stay so forever (equivariance), which reproduces every quantum statistic. Randomness = ignorance of the starting point.

Two particles share one wave ψ(x₁, x₂, t), so

    dx₁/dt = ∇₁S(x₁, x₂) / m₁

depends on where particle 2 is *now*: the non-local link that reproduces Bell violations. It can't be used to signal, because the starting positions can't be controlled.

**Problem:** "now" across space conflicts with relativity. One proposed fix (Dürr, Goldstein, Norsen, Struyve, Zanghì 2014): let ψ itself pick out the preferred foliation.

## 2. Bell test (CHSH)

Entangled photon pair; each side picks a polarizer angle at the last moment; record pass/block (±1). With correlations E(a,b):

    S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′)

Any local "instruction-card" rule gives |S| ≤ 2. Quantum mechanics predicts and experiments measure up to 2√2 ≈ 2.83 (Clauser 1972; Aspect 1982; loophole-free Hensen et al., Delft 2015; cosmic-setting tests).

Worked example used in conversation (polarization pairs): same angle → always agree; 30° apart → disagree 25%; 60° apart → disagree 75%. Pre-set answers allow at most 25% + 25% = 50%.

## 3. Distance from entanglement (Cao–Carroll–Michalakis 2017)

    I(A:B) = S_A + S_B − S_AB
    d(A,B) = −ℓ · ln( I(A:B) / I_max )

More shared information = closer. Zero shared information = infinitely far.

## 4. Bell's jump process on a network (Bell 1986)

For configurations a, b with Hamiltonian H:

    J_ba = (2/ħ) · Im( ψ_b* H_ba ψ_a )
    rate(a → b) = max(0, J_ba) / |ψ_a|²

The particle hops along the probability current; equivariance holds exactly.

**Toy stitch:** allow hops only between entanglement-near sites (small d). Run 4 in the README shows this breaks equivariance by ~1% unless H itself is local in the entanglement geometry, which forces the self-consistency loop below.

## 5. Self-consistency loop (the part tested numerically)

    J_ij  →  ψ(J)  →  I_ij(ψ)  →  J_ij' = f(I_ij)  →  repeat

Einstein's analogue: matter tells space how to curve, space tells matter how to move. Solved as a fixed point. Variants of ψ(J) (ground state vs. a finite-time burst) and f (normalized, softmax, linear) are listed in the README.

## 6. Light-speed pieces

- Along a light ray the interval ds² = c²dt² − dx² = 0. A detector is zero interval from the source, so a Bell pair's two photons are linked through a zero-interval path (Price–Wharton retrocausal reading).
- Massless things carry no clock; Penrose's conformal cyclic cosmology uses this.
- Page–Wootters (1983): a globally static universe |Ψ⟩ with H|Ψ⟩ = 0 still shows time for subsystems entangled with a clock; tested in a two-photon setup (Moreva et al. 2014).

## 7. The one experiment the toy touches

Bose–Marletto–Vedral type: two masses each in a two-place superposition; gravity alone builds a relative phase

    Δφ ≈ (G m² t / ħ)(1/d − 1/d′)

of order 0.1–0.4 rad for m = 10⁻¹⁴ kg, d ≈ 200 µm, t ≈ 2.5 s (see `results/toy3.txt`; rough geometry). Entanglement appearing says gravity is not a plain classical channel. The toy says it must appear; so do most quantum-gravity proposals, so passing would not single it out. Penrose-type gravitational collapse, which Calvin pre-registered as a falsifier for his earlier rendering theory, would also kill this toy.
