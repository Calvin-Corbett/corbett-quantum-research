# Spacetime-from-entanglement toy — December 2026

1 December 2026. Status: exploratory toy models and numerical experiments. No human review, no experiment, no novelty claim. Every ingredient comes from published work (see §2 below). The toy combines those pieces in one place and runs the combination to see where it breaks.

## 1. NOVEL WORK AND IDEAS — Calvin’s own work

### Plain explanation

The session started with a podcast: a Trace Institute interview with Charles Yokoyama about Donald Hoffman’s conscious agent theory ([video](https://www.youtube.com/watch?v=oy6JfsLEiUI); notes in [TRACE_VIDEO_NOTES.md](TRACE_VIDEO_NOTES.md)). From there the conversation moved through decoherence, Bell tests, pilot-wave theory, the idea that space is built out of entanglement, and Calvin’s question about how light speed fits in. That produced a toy picture:

1. **A deterministic world.** Particles always have definite positions, and a wave steers them (pilot-wave / Bohm–Bell).
2. **Space built from entanglement.** Two things are "close" when they are strongly entangled (Cao–Carroll–Michalakis style).
3. **Light speed as a key piece.** On a light ray the spacetime distance is zero (Calvin’s idea, connected to Penrose, Page–Wootters and Price–Wharton).

The question tested numerically: **can entanglement, fed back into the forces that create it, build and keep a space by itself?**

**Answer: only a one-dimensional space, only if one is there to begin with, and only when a speed limit is built in.** Nothing here builds 2D or 3D space or predicts anything new.

### What was run

All runs use 8–12 spin-½ particles (except Q1/e22, which uses a 4-site matter register plus 6 link qubits, not spin-½ particles), exact state vectors, and pairwise mutual information I(i:j) = S_i + S_j − S_ij as the "closeness" between particles. The loop is: couplings J → quantum state → entanglement I → new couplings J → repeat until nothing changes.

| Step | Rule tried | Outcome | Script / result |
|---|---|---|---|
| Run 1 | Ground state, J ← I/I_max | **Shatters into isolated pairs** (9/9 runs) | `toy.py` → `results/toy.txt` |
| Run 2 | Add temperature; soften the map with an exponent | Still pairs or a single link (0/24 connected) | `toy2.py` |
| Run 3 | Force every particle to keep k links | Connected, but random hub tangles, not space-like | `toy3.py` |
| Run 4 | Bell jump process allowed only between entangled neighbors | Instantaneous probability-flow error about 0.7–1.2% at the tested state; the "unless the forces themselves are local" clause is an untested inference, not a measured result | `toy3.py` |
| Run 5 | Order of magnitude for the gravity-entanglement (BMV-type) phase | ~0.3–0.4 rad at 10⁻¹⁴ kg, 200 µm, 2.5 s (standard prediction, not the toy’s) | `toy3.py` |
| A | Other forces: Heisenberg, XY, transverse-field Ising | Heisenberg/XY → pairs; Ising → **blob** (all-to-all) | `e1.py` |
| B | Start from a ring | Heisenberg ring dimerizes (spin-Peierls-like); Ising ring → blob | `e1.py` |
| C | Sharper map (I/I_max)^α | Blob, or collapse to a single link | `e2.py` |
| D, E | Per-particle budget; softmax spreading | Ring is a fixed point at one setting but **unstable** (a 1% kick kills it) | `e3.py`, `e4.py` |
| F | No normalization: J = k·I | Jumps straight from **vacuum** (J→0) to **blob** between k≈0.60 and 0.65; no middle phase | `e5.py`, `e6.py` |
| H | **Short time bursts instead of the ground state** (finite propagation speed) | Far links stay at zero: **the blob is gone.** Still collapses when kicked while normalized | `e7.py`, `e8.py` |
| **I** | **Time burst + J = k·I** | ✅ **The ring survives 30% kicks (6/6 seeds) and holds at n = 12** (h=0.5, τ=1, k=4) | `e9.py`, `e10.py`, `e11.py big` |
| I-2 | Same rule from random starts | ❌ Cannot build a space from scratch | `e11.py scratch` |
| I-3 | Same rule on a 2D 3×4 torus, 36 parameter settings | ❌ 0/36 survive; most peel into four 3-node rings, with vacuum at low τ/k and blob at h=1.5, τ=1.0 | `e12.py` |
| J | Replace entanglement with plain correlation | Worse: even rings die | `e13.py` |
| — | Signal speed on the surviving ring | ≈1.3 links per update time — one data point, not a pattern | `e14.py` |
| — | Same coupling, more neighbors: how much neighbor entanglement is left? | Drops about 3–10× for the grid (2–12× across all tested graphs) from 2 to 4–5 neighbors | `e15.py` |
| M1 | Calvin’s I21/I22 as **memory**: links remember far more of their past (mix 0.05 vs 0.3) | No change: ring survives, grid peels, random starts stay broken. Expected: heavier memory keeps the same fixed points and only changes how fast they’re reached | `e16.py` |
| M2 | Calvin’s I22 as **whole history**: never reset the state; it keeps evolving while links update | **Blob** in 7/9 runs. Without a reset, entanglement keeps spreading past the light cone until everything touches everything | `e16.py` |
| N1 | Calvin’s I10 as **white noise** in the nudges | Worse: extra links, nothing clean | `e16.py`, `e17.py` |
| G1 | **Quantum-graphity add-on** (Konopka–Markopoulou–Severini): reward links that close loops, penalize points with the wrong number of links | Multiplying the terms in (`e18.py`) collapses everything (implementation problem). Added properly (`e19.py`) — additive (not multiplicative) loop and valence terms, integer 4-cycle counts on the strong-link graph, absolute valence penalty: the **2D grid survives** at loop weight 0.5, valence weight 3; without the loop reward it goes to vacuum | `e18.py`, `e19.py` |
| G2 | Same, **with entanglement switched off** | The grid **still survives** a 10% kick. The graph rules alone hold it; at the tested settings entanglement changes the settled link strength slightly but not the outcome (k=4 at 10% was never tested), and at k=8 it breaks the grid. Every version dies at 30% kicks and none forms from random starts | `e20.py` |
| B2 | Speed limit **plus** a per-particle connection budget (J = k·I / √(S_i S_j)), aimed at the dilution | Worse: the grid and even the 1D ring break; random starts give blob or fragments. Judging links against each particle’s own total puts its links back in competition | `e21.py` |
| Q1 | **Quantum links** (Hamma–Markopoulou style): every possible link is a qubit, one matter particle hops only along "on" links; 4 points, 10 qubits (matter register is 4-dim one-hot; Hilbert space 4×64 = 256 = 2^8; 6 points would need ~21 qubits) | Links touching the particle are on about **2× as often** as other links (41% vs 22% at link cost 0.5); matter and links become entangled. Controls (particle free to roam; no hopping) give uniform links. Shows the mechanism only; likely known in that literature, not checked | `e22.py` |
| N2 | Calvin’s I10 as **patterned noise** (smooth in space, slow in time) | Looked promising in one run (clean loops from random starts) but over 8 seeds it equals no noise: 2/8 stable clean loops either way, and never one connected piece | `e16.py`, `e17.py` |

### What it shows

- **Three failure modes keep appearing:** *shatter* (pairs), *blob* (everything adjacent to everything), *vacuum* (no links at all).
- **A speed limit kept space local.** Without a finite propagation time, every version ended in blob or shatter. With one, far links stayed at zero. That is the one constructive result, and it matches Calvin’s instinct that light speed is a key piece. It is a property of these toy dynamics (a Lieb–Robinson-type light cone), not evidence about our universe.
- **Why only 1D survives — a measured effect in this model, not a theorem.** With the same coupling on every link, neighbor mutual information after one time burst drops 3–10× when a particle has 4–5 neighbors instead of 2 (`e15.py` → `results/e15.txt`; e.g. at J=1.16: 0.220 on a ring vs 0.055 on the 2D grid). Since the loop sets each link from its own entanglement, higher-degree links weaken and die. A closed-form calculation of the mechanism in the h = 0 limit is in [DILUTION_DERIVATION.md](DILUTION_DERIVATION.md): each extra neighbor multiplies the pair's coherences by another cos(2τJ), which reproduces the direction and size of the drop — but it is the h = 0 limit, not a derivation of e15's h = 0.5 numbers. An earlier draft attributed this to the Coffman–Kundu–Wootters monogamy theorem; that was wrong. CKW bounds squared concurrence, not mutual information, and imposes no two-neighbor limit; a GHZ state has pairwise mutual information ln 2 with every other qubit at any size (the "blob" outcomes above are exactly this). Whether some other dynamics or glue measure avoids the dilution is untested, so higher-dimensional configurations are not ruled out in general.
- **Locality needed forgetting.** Keeping the whole history (M2) destroyed locality the same way removing the speed limit did. In this toy, space stays local only if each round starts fresh. That’s a property of these rules, not a claim about the universe.
- **The 2D rescue was not entanglement’s doing.** Loop and valence rules keep a grid alive, but they do so with the entanglement term set to zero. That hard-codes the geometry instead of growing it. This closes the "entanglement feedback builds space" line for this toy.
- **Matter thickens space around itself (quantum links, 4 points).** When links are quantum and cost energy, they turn on where matter can use them. This is the only gravity-like behavior seen in any run, at the smallest possible size. Testing dimension this way needs ~21+ qubits for 6 points, past exact simulation here.
- **Reading note on link counts:** several results files report link counts at maxJ≈0.00, because the 0.3×max relative threshold still counts near-zero couplings. The scripts’ SURVIVES tags correctly exclude these (they require m>1e-3), so judge outcomes by the tags, not the raw link counts.

### Where the thread ends

The next fix is to measure entanglement between *regions* (blocks of particles), not single pairs. That is how Cao–Carroll–Michalakis set it up, so it would not be new, and testing it needs roughly 20+ particles: past exact simulation here, so tensor-network methods would be needed. The toy predicts no number that standard physics does not. The only experiment it touches is the gravity-entanglement test, where most quantum-gravity proposals predict the same "yes".

### Reproducing

```bash
pip install numpy scipy
cd code && ./run_all.sh        # writes every printout to ../results/
```

Runs take a few minutes on 2 cores. Outputs in `results/` are from the 1 December 2026 run.

### Other files

- [CALVIN_IDEAS.md](CALVIN_IDEAS.md) — Calvin’s questions and ideas from this session, continuing the I01–I28 numbering
- [DILUTION_DERIVATION.md](DILUTION_DERIVATION.md) — closed-form h = 0 calculation of the neighbor-dilution mechanism behind e15, with its limits stated
- [THEORY_SKETCH.md](THEORY_SKETCH.md) — the equations discussed (pilot-wave, entanglement distance, network jumps, Bell/CHSH), with attribution
- [TRACE_VIDEO_NOTES.md](TRACE_VIDEO_NOTES.md) — assessment of the Trace Institute interview that started the session

## 2. STUFF PEOPLE ALREADY DID — prior work this leans on

- D. Bohm, "A Suggested Interpretation of the Quantum Theory in Terms of ‘Hidden’ Variables. I", Phys. Rev. 85, 166–179 (1952); Part II, 180–193 — pilot-wave guidance.
- J. S. Bell, "Beables for quantum field theory", CERN preprint (1984); in *Quantum Implications*, eds. B. J. Hiley and F. D. Peat (Routledge, 1987), pp. 227–234 — the network jump process used in Run 4.
- C. Cao, S. M. Carroll, S. Michalakis, "Space from Hilbert space: Recovering geometry from bulk entanglement", Phys. Rev. D 95, 024031 (2017), arXiv:1606.08444 — distance from mutual information.
- M. Van Raamsdonk, "Building up spacetime with quantum entanglement", Gen. Relativ. Gravit. 42, 2323–2329 (2010), arXiv:1005.3035; J. Maldacena, L. Susskind, "Cool horizons for entangled black holes", Fortschr. Phys. 61, 781–811 (2013), arXiv:1306.0533 (ER = EPR).
- D. Dürr, S. Goldstein, T. Norsen, W. Struyve, N. Zanghì, "Can Bohmian mechanics be made relativistic?", Proc. R. Soc. A 470, 20130699 (2014), arXiv:1307.1714 — a foliation covariantly determined by the wave function.
- D. N. Page, W. K. Wootters, "Evolution without evolution: Dynamics described by stationary observables", Phys. Rev. D 27, 2885–2892 (1983); E. Moreva et al., "Time from quantum entanglement: an experimental illustration", Phys. Rev. A 89, 052122 (2014), arXiv:1310.4691 — time from entanglement with a clock.
- H. Price, K. Wharton, "Disentangling the Quantum World", Entropy 17, 7752–7767 (2015), arXiv:1508.01140 — retrocausal zigzag via the intersecting past light cones (Costa de Beauregard). The "zero-interval path" link in THEORY_SKETCH §6 is Calvin’s own idea, not theirs.
- A. Valentini, "Inflationary cosmology as a probe of primordial quantum mechanics", Phys. Rev. D 82, 063513 (2010), arXiv:0805.0163 — quantum non-equilibrium relics. Note: the predicted CMB power deficit was fitted to Planck data by Vitenti, Peter and Valentini, Phys. Rev. D 100, 043506 (2019), arXiv:1901.08885, with statistically inconclusive results.
- S. Bose et al., "A spin entanglement witness for quantum gravity", Phys. Rev. Lett. 119, 240401 (2017), arXiv:1707.06050; C. Marletto, V. Vedral, "Gravitationally induced entanglement between two massive particles is sufficient evidence of quantum effects in gravity", Phys. Rev. Lett. 119, 240402 (2017), arXiv:1707.06036 — gravity-induced entanglement tests.
- T. Konopka, F. Markopoulou, S. Severini, "Quantum graphity: a model of emergent locality", Phys. Rev. D 77, 104029 (2008), DOI 10.1103/PhysRevD.77.104029, arXiv:0801.0861 — verified in the Dec 2026 sourcing pass; A. Hamma et al., "A quantum Bose-Hubbard model with evolving graph as toy model for emergent spacetime", Phys. Rev. D 81, 104032 (2010), arXiv:0911.5075 — links as quantum degrees of freedom; S. Wilkinson, A. Greentree, "Energetics of the quantum graphity universe", Phys. Rev. D 90, 124003 (2014), arXiv:1409.2557; Y. Spector, M. Schwartz, "Study of potential Hamiltonians for quantum graphity", arXiv:1808.05632.
- C. A. Trugenberger, "Combinatorial quantum gravity: Geometry from random bits", JHEP 09, 045 (2017), DOI 10.1007/JHEP09(2017)045, arXiv:1610.05934; C. Kelly, C. A. Trugenberger, "Combinatorial quantum gravity: Emergence of geometric space from random graphs", arXiv:1811.12905; M. C. Diamantini, C. A. Trugenberger, "Topological network entanglement as order parameter for the emergence of geometry", arXiv:1710.00221; C. A. Trugenberger, "Combinatorial quantum gravity and emergent 3D quantum behaviour", Universe 9, 499 (2023), DOI 10.3390/universe9120499, arXiv:2311.17526 — geometry from random graphs via short-cycle condensation and Ollivier curvature. Bibliographic details verified against arXiv and journal records in the Dec 2026 sourcing pass; the Universe 2023 review was read at full-text level (abstract and introduction), the other three at abstract/metadata level.
- V. Coffman, J. Kundu, W. K. Wootters, "Distributed entanglement", Phys. Rev. A 61, 052306 (2000), arXiv:quant-ph/9907047 — monogamy of entanglement (for concurrence; it does not by itself explain the 1D result, see above).
- E. H. Lieb, D. W. Robinson, "The finite group velocity of quantum spin systems", Commun. Math. Phys. 28, 251–257 (1972) — finite propagation speed in lattice systems.

Citations above were verified against the papers/abstracts in the Dec 2026 sourcing pass, including Konopka–Markopoulou–Severini 2008 and the Trugenberger papers (see the Trugenberger line above for the reading level of each).

## 3. JUST IDEAS I HAVE — ideas behind this project

Ideas I29–I38 live in [CALVIN_IDEAS.md](CALVIN_IDEAS.md). The ones developed into this project:

- **I10** (noise) → N1 white noise, N2 patterned noise.
- **I21/I22** (memory) → M1 memory, M2 whole history.
- **I35** (light speed / zero-interval link) → the speed-limit thread (H, I) and THEORY_SKETCH §6. The zero-interval link is Calvin’s idea; Price–Wharton is cited only for retrocausality generally (§2 above).
- **I32** (hidden variables) → the CKW correction in "Why only 1D survives" above; retrocausal models belong on the surviving list alongside pilot-wave theory and superdeterminism. Superdeterminism prior art (Palmer's invariant set theory) is now cited in CALVIN_IDEAS.md I32.

The rest of I29–I38 remain untested ideas in CALVIN_IDEAS.md. New ideas continue the numbering there.