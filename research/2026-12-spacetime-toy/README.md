# Spacetime-from-entanglement toy — December 2026

1 December 2026. Status: exploratory toy models and numerical experiments. No human review, no experiment, no novelty claim. Every ingredient comes from published work (see *Prior work*). The toy combines those pieces in one place and runs the combination to see where it breaks.

## Plain explanation

The session started with a podcast: a Trace Institute interview with Charles Yokoyama about Donald Hoffman's conscious agent theory ([video](https://www.youtube.com/watch?v=oy6JfsLEiUI); notes in [TRACE_VIDEO_NOTES.md](TRACE_VIDEO_NOTES.md)). From there the conversation moved through decoherence, Bell tests, pilot-wave theory, the idea that space is built out of entanglement, and Calvin's question about how light speed fits in. That produced a toy picture:

1. **A deterministic world.** Particles always have definite positions, and a wave steers them (pilot-wave / Bohm–Bell).
2. **Space built from entanglement.** Two things are "close" when they are strongly entangled (Cao–Carroll–Michalakis style).
3. **Light speed as a key piece.** On a light ray the spacetime distance is zero (Calvin's idea, connected to Penrose, Page–Wootters and Price–Wharton).

The question tested numerically: **can entanglement, fed back into the forces that create it, build and keep a space by itself?**

**Answer: only a one-dimensional space, only if one is there to begin with, and only when a speed limit is built in.** Nothing here builds 2D or 3D space or predicts anything new.

## What was run

All runs use 8–12 spin-½ particles, exact state vectors, and pairwise mutual information I(i:j) = S_i + S_j − S_ij as the "closeness" between particles. The loop is: couplings J → quantum state → entanglement I → new couplings J → repeat until nothing changes.

| Step | Rule tried | Outcome | Script / result |
|---|---|---|---|
| Run 1 | Ground state, J ← I/I_max | **Shatters into isolated pairs** (21/21 runs) | `toy.py` → `results/toy.txt` |
| Run 2 | Add temperature; soften the map with an exponent | Still pairs or a single link (0/24 connected) | `toy2.py` |
| Run 3 | Force every particle to keep k links | Connected, but random hub tangles, not space-like | `toy3.py` |
| Run 4 | Bell jump process allowed only between entangled neighbors | Breaks the quantum odds by about 0.7–1.2% unless the forces themselves are local | `toy3.py` |
| Run 5 | Order of magnitude for the gravity-entanglement (BMV-type) phase | ~0.3–0.4 rad at 10⁻¹⁴ kg, 200 µm, 2.5 s (standard prediction, not the toy's) | `toy3.py` |
| A | Other forces: Heisenberg, XY, transverse-field Ising | Heisenberg/XY → pairs; Ising → **blob** (all-to-all) | `e1.py` |
| B | Start from a ring | Heisenberg ring dimerizes (spin-Peierls-like); Ising ring → blob | `e1.py` |
| C | Sharper map (I/I_max)^α | Blob, or collapse to a single link | `e2.py` |
| D, E | Per-particle budget; softmax spreading | Ring is a fixed point at one setting but **unstable** (a 1% kick kills it) | `e3.py`, `e4.py` |
| F | No normalization: J = k·I | Jumps straight from **vacuum** (J→0) to **blob** between k≈0.60 and 0.65; no middle phase | `e5.py`, `e6.py` |
| H | **Short time bursts instead of the ground state** (finite propagation speed) | Far links stay at zero: **the blob is gone.** Still collapses when kicked while normalized | `e7.py`, `e8.py` |
| **I** | **Time burst + J = k·I** | ✅ **The ring survives 30% kicks (6/6 seeds) and holds at n = 12** (h=0.5, τ=1, k=4) | `e9.py`, `e10.py`, `e11.py big` |
| I-2 | Same rule from random starts | ❌ Cannot build a space from scratch | `e11.py scratch` |
| I-3 | Same rule on a 2D 3×4 torus, 36 parameter settings | ❌ 0/36 survive; the grid peels into separate rings | `e12.py` |
| J | Replace entanglement with plain correlation | Worse: even rings die | `e13.py` |
| — | Signal speed on the surviving ring | ≈1.3 links per update time — one data point, not a pattern | `e14.py` |
| — | Same coupling, more neighbors: how much neighbor entanglement is left? | Drops 3–10× from 2 to 4–5 neighbors | `e15.py` |
| M1 | Calvin's I21/I22 as **memory**: links remember far more of their past (mix 0.05 vs 0.3) | No change: ring survives, grid peels, random starts stay broken. Expected: heavier memory keeps the same fixed points and only changes how fast they're reached | `e16.py` |
| M2 | Calvin's I22 as **whole history**: never reset the state; it keeps evolving while links update | **Blob** in 8/9 runs. Without a reset, entanglement keeps spreading past the light cone until everything touches everything | `e16.py` |
| N1 | Calvin's I10 as **white noise** in the nudges | Worse: extra links, nothing clean | `e16.py`, `e17.py` |
| G1 | **Quantum-graphity add-on** (Konopka–Markopoulou–Severini): reward links that close loops, penalize points with the wrong number of links | Multiplying the terms in (`e18.py`) collapses everything (implementation problem). Added properly (`e19.py`) with true 4-cycles: the **2D grid survives** at loop weight 0.5, valence weight 3; without the loop reward it goes to vacuum | `e18.py`, `e19.py` |
| G2 | Same, **with entanglement switched off** | The grid **still survives** a 10% kick. The graph rules alone hold it; entanglement adds nothing, and at k=8 it breaks the grid. Every version dies at 30% kicks and none forms from random starts | `e20.py` |
| B2 | Speed limit **plus** a per-particle connection budget (J = k·I / √(S_i S_j)), aimed at the dilution | Worse: the grid and even the 1D ring break; random starts give blob or fragments. Judging links against each particle's own total puts its links back in competition | `e21.py` |
| Q1 | **Quantum links** (Hamma–Markopoulou style): every possible link is a qubit, one matter particle hops only along "on" links; 4 points, 10 qubits | Links touching the particle are on about **2× as often** as other links (41% vs 22% at link cost 0.5); matter and links become entangled. Controls (particle free to roam; no hopping) give uniform links. Shows the mechanism only; likely known in that literature, not checked | `e22.py` |
| N2 | Calvin's I10 as **patterned noise** (smooth in space, slow in time) | Looked promising in one run (clean loops from random starts) but over 8 seeds it equals no noise: 2/8 stable clean loops either way, and never one connected piece | `e16.py`, `e17.py` |

## What it shows

- **Three failure modes keep appearing:** *shatter* (pairs), *blob* (everything adjacent to everything), *vacuum* (no links at all).
- **A speed limit kept space local.** Without a finite propagation time, every version ended in blob or shatter. With one, far links stayed at zero. That is the one constructive result, and it matches Calvin's instinct that light speed is a key piece. It is a property of these toy dynamics (a Lieb–Robinson-type light cone), not evidence about our universe.
- **Why only 1D survives — a measured effect in this model, not a theorem.** With the same coupling on every link, neighbor mutual information after one time burst drops 3–10× when a particle has 4–5 neighbors instead of 2 (`e15.py` → `results/e15.txt`; e.g. at J=1.16: 0.220 on a ring vs 0.055 on the 2D grid). Since the loop sets each link from its own entanglement, higher-degree links weaken and die. An earlier draft attributed this to the Coffman–Kundu–Wootters monogamy theorem; that was wrong. CKW bounds squared concurrence, not mutual information, and imposes no two-neighbor limit; a GHZ state has pairwise mutual information ln 2 with every other qubit at any size (the "blob" outcomes above are exactly this). Whether some other dynamics or glue measure avoids the dilution is untested, so higher-dimensional configurations are not ruled out in general.

- **Locality needed forgetting.** Keeping the whole history (M2) destroyed locality the same way removing the speed limit did. In this toy, space stays local only if each round starts fresh. That's a property of these rules, not a claim about the universe.

- **The 2D rescue was not entanglement's doing.** Loop and valence rules keep a grid alive, but they do so with the entanglement term set to zero. That hard-codes the geometry instead of growing it. This closes the "entanglement feedback builds space" line for this toy.

- **Matter thickens space around itself (quantum links, 4 points).** When links are quantum and cost energy, they turn on where matter can use them. This is the only gravity-like behavior seen in any run, at the smallest possible size. Testing dimension this way needs ~21+ qubits for 6 points, past exact simulation here.

## Where the thread ends

The next fix is to measure entanglement between *regions* (blocks of particles), not single pairs. That is how Cao–Carroll–Michalakis set it up, so it would not be new, and testing it needs roughly 20+ particles: past exact simulation here, so tensor-network methods would be needed. The toy predicts no number that standard physics does not. The only experiment it touches is the gravity-entanglement test, where most quantum-gravity proposals predict the same "yes".

## Reproducing

```bash
pip install numpy scipy
cd code && ./run_all.sh        # writes every printout to ../results/
```

Runs take a few minutes on 2 cores. Outputs in `results/` are from the 1 December 2026 run.

## Other files

- [CALVIN_IDEAS.md](CALVIN_IDEAS.md) — Calvin's questions and ideas from this session, continuing the I01–I28 numbering
- [THEORY_SKETCH.md](THEORY_SKETCH.md) — the equations discussed (pilot-wave, entanglement distance, network jumps, Bell/CHSH), with attribution
- [TRACE_VIDEO_NOTES.md](TRACE_VIDEO_NOTES.md) — assessment of the Trace Institute interview that started the session

## Prior work this leans on

- D. Bohm (1952); J. S. Bell, "Beables for quantum field theory" (1984/1986) — pilot-wave guidance and the network jump process used in Run 4.
- C. Cao, S. M. Carroll, S. Michalakis, "Space from Hilbert space" (PRD 95, 024031, 2017) — distance from mutual information.
- M. Van Raamsdonk (2010); J. Maldacena, L. Susskind, "Cool horizons for entangled black holes" (ER = EPR, 2013).
- D. Dürr, S. Goldstein, T. Norsen, W. Struyve, N. Zanghì, "Can Bohmian mechanics be made relativistic?" (Proc. R. Soc. A, 2014) — a preferred foliation chosen by the wave function.
- D. N. Page, W. K. Wootters (1983); E. Moreva et al. (2014) — time from entanglement with a clock.
- H. Price, K. Wharton — retrocausal readings of Bell correlations.
- A. Valentini — quantum non-equilibrium relics.
- S. Bose et al.; C. Marletto, V. Vedral (2017) — gravity-induced entanglement tests.
- T. Konopka, F. Markopoulou, S. Severini, "Quantum graphity: a model of emergent locality" (arXiv:0801.0861, 2008); A. Hamma et al., Bose–Hubbard model with evolving graph (arXiv:0911.5075) — links as quantum degrees of freedom; S. Wilkinson, A. Greentree (arXiv:1409.2557); Y. Spector, M. Schwartz (arXiv:1808.05632).
- C. A. Trugenberger, combinatorial quantum gravity (arXiv:1610.05934; with C. Kelly arXiv:1811.12905; arXiv:1710.00221; arXiv:2311.17526) — geometry from random graphs via short-cycle condensation and Ollivier curvature. Read at abstract level only.
- V. Coffman, J. Kundu, W. K. Wootters (2000) — monogamy of entanglement (for concurrence; it does not by itself explain the 1D result, see above).
- E. H. Lieb, D. W. Robinson (1972) — finite propagation speed in lattice systems.

Citations are from working knowledge and were not re-checked against the papers in this session. Check them before relying on them.
