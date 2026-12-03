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

Any local "instruction-card" rule gives |S| ≤ 2. Quantum mechanics predicts and experiments measure up to 2√2 ≈ 2.83 (Freedman & Clauser 1972; Aspect, Dalibard & Roger 1982; loophole-free Hensen et al., Delft 2015).

Worked example used in conversation (polarization pairs): same angle → always agree; 30° apart → disagree 25%; 60° apart → disagree 75%. Pre-set answers allow at most 25% + 25% = 50%.

## 3. Distance from entanglement (Cao–Carroll–Michalakis 2017)

    I(A:B) = S_A + S_B − S_AB
    d(A,B) = −ℓ · ln( I(A:B) / I_max )

More shared information = closer. Zero shared information = infinitely far.

## 4. Bell's jump process on a network (Bell 1984/1987)

For configurations a, b with Hamiltonian H:

    J_ba = (2/ħ) · Im( ψ_b* H_ba ψ_a )
    rate(a → b) = max(0, J_ba) / |ψ_a|²

The particle hops along the probability current; equivariance holds exactly.

**Toy stitch:** allow hops only between entanglement-near sites (small d). Run 4 in the README measures an error of ~0.7–1.2% in the instantaneous probability flow dρ/dt at one state under that restriction. Whether H being local in the entanglement geometry would remove the error was not tested; the self-consistency loop below is the toy's proposed response, not a demonstrated fix.

## 5. Self-consistency loop (the part tested numerically)

    J_ij  →  ψ(J)  →  I_ij(ψ)  →  J_ij' = f(I_ij)  →  repeat

Wheeler's summary (Misner, Thorne & Wheeler, *Gravitation*, 1973, p. 5): "Space tells matter how to move; matter tells space how to curve." Solved as a fixed point. Variants of ψ(J) (ground state vs. a finite-time burst) and f (normalized, softmax, linear) are listed in the README.

## 6. Light-speed pieces

- Along a light ray the interval ds² = c²dt² − dx² = 0. A detector is zero interval from the source, and a Bell pair's two photons are each zero interval from their common source. Calvin's idea is to read that as a link through a zero-interval path. Price & Wharton (2015) propose something different — a retrocausal zigzag through the intersecting past light cones, not a zero-interval path — so the zero-interval reading is Calvin's, not theirs.
- Massless things carry no clock; Penrose's conformal cyclic cosmology uses this.
- Page–Wootters (1983): a globally static universe |Ψ⟩ with H|Ψ⟩ = 0 still shows time for subsystems entangled with a clock; tested in a two-photon setup (Moreva et al. 2014).

## 7. The one experiment the toy touches

Bose–Marletto–Vedral type (Bose et al., *Phys. Rev. Lett.* 119, 240401 (2017); Marletto & Vedral, *Phys. Rev. Lett.* 119, 240402 (2017)): two masses each in a two-place superposition; gravity alone builds a relative phase

    Δφ ≈ (G m² t / ħ)(1/d − 1/d′)

of order 0.1–0.4 rad for m = 10⁻¹⁴ kg, d ≈ 200 µm, t ≈ 2.5 s (see `results/toy3.txt`; rough geometry). Entanglement appearing says gravity is not a plain classical channel. The toy says it must appear; so do most quantum-gravity proposals, so passing would not single it out. Penrose-type gravitational collapse (Diósi, *Phys. Rev. A* 40, 1165 (1989); Penrose, *Gen. Relativ. Gravit.* 28, 581 (1996)), which Calvin pre-registered as a falsifier for his earlier rendering theory, would also kill this toy. One honesty note: the simplest parameter-free version of that collapse model is falsified — an underground test (Donadi et al., *Nature Physics* 17, 74 (2021), DOI 10.1038/s41567-020-1008-4) sets R₀ ≳ 0.54×10⁻¹⁰ m, ruling out Penrose's parameter-free value — so the falsifier stands only for the parameter-free form; versions with a larger R₀ survive.

## Sources

- Bohm, *Phys. Rev.* 85, 166–179 (Part I) and 180–193 (Part II) (1952), DOI 10.1103/PhysRev.85.166 / 10.1103/PhysRev.85.180 — the pilot-wave formulation.
- Dürr, Goldstein, Norsen, Struyve & Zanghì, "Can Bohmian mechanics be made relativistic?", *Proc. R. Soc. A* 470, 20130699 (2014), DOI 10.1098/rspa.2013.0699, arXiv:1307.1714 — the foliation covariantly determined by the wave function.
- Bell, "On the Einstein Podolsky Rosen paradox", *Physics* 1, 195–200 (1964); Clauser, Horne, Shimony & Holt, *Phys. Rev. Lett.* 23, 880–884 (1969) — the CHSH inequality.
- Freedman & Clauser, *Phys. Rev. Lett.* 28, 938–941 (1972); Aspect, Dalibard & Roger, *Phys. Rev. Lett.* 49, 1804–1807 (1982); Hensen et al., *Nature* 526, 682–686 (2015) — the Bell-test experiments; the Tsirelson bound 2√2 is Cirel'son, *Lett. Math. Phys.* 4, 93–100 (1980).
- Cao, Carroll & Michalakis, "Space from Hilbert space: recovering geometry from bulk entanglement", *Phys. Rev. D* 95, 024031 (2017), DOI 10.1103/PhysRevD.95.024031, arXiv:1606.08444 — mutual information defines distance; the toy's d = −ℓ·ln(I/I_max) follows it.
- Bell, "Beables for quantum field theory", CERN preprint (1984); published in *Quantum Implications*, eds. Hiley & Peat (Routledge, 1987), pp. 227–234 — the jump process. (The 1986 date used in an earlier draft of this sketch was wrong.)
- Misner, Thorne & Wheeler, *Gravitation* (W. H. Freeman, 1973), p. 5 — "Space tells matter how to move; matter tells space how to curve" is Wheeler's phrasing, not Einstein's.
- Price & Wharton, "Disentangling the quantum world", *Entropy* 17, 7752–7767 (2015), arXiv:1508.01140 — retrocausality via a zigzag through the intersecting past light cones. Cited here only for retrocausality generally; the zero-interval reading in §6 is Calvin's own idea.
- Penrose, *Cycles of Time* (Bodley Head, 2010) — conformal cyclic cosmology; speculative, not accepted, with no generally accepted observational evidence.
- Page & Wootters, *Phys. Rev. D* 27, 2885–2892 (1983), DOI 10.1103/PhysRevD.27.2885; Moreva et al., *Phys. Rev. A* 89, 052122 (2014), DOI 10.1103/PhysRevA.89.052122, arXiv:1310.4691 — time from entanglement with a clock, and its two-photon test.
- Bose et al., *Phys. Rev. Lett.* 119, 240401 (2017), DOI 10.1103/PhysRevLett.119.240401, arXiv:1707.06050; Marletto & Vedral, *Phys. Rev. Lett.* 119, 240402 (2017), DOI 10.1103/PhysRevLett.119.240402, arXiv:1707.06036 — the gravity-mediated entanglement (BMV) proposals behind §7.
- Diósi, *Phys. Rev. A* 40, 1165–1174 (1989), DOI 10.1103/PhysRevA.40.1165; Penrose, *Gen. Relativ. Gravit.* 28, 581–600 (1996), DOI 10.1007/BF02105068 — the Diósi–Penrose collapse model (τ ≈ ħ/E_G).
- Donadi et al., "Underground test of gravity-related wave function collapse", *Nature Physics* 17, 74–78 (2021), DOI 10.1038/s41567-020-1008-4, arXiv:2111.13490 — Gran Sasso experiment; sets R₀ ≥ 0.54×10⁻¹⁰ m, ruling out the natural parameter-free version of the Diósi–Penrose model.
