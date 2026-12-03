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

**2 December 2026, scaled up (e23, e24): the answer holds, and the thread is closed.** Rerun at 16, 20 and 24 particles on a GPU, the 2D grid still never survives (0/12 settings at each size), so it did not die at 12 only because the system was tiny. Random starts still never build one connected space. The earlier sign that the 1D ring gets *more fragile* with size was an artifact of how the kick was built. The quantum-link "attraction" between two particles was an artifact too: it disappears when the two may not sit on the same point. The one surviving quantum-link effect (links thicken around matter) is already in Hamma, Markopoulou et al. (2009). A "matter" defect inside the loop (e25) leaves only a local dent, and two defects do not attract. What is still open is listed in [LITERATURE_OPEN.md](LITERATURE_OPEN.md).

**Dilution formula check.** The proposed h = 0 closed form for the dilution (I40, [DILUTION_DERIVATION.md](DILUTION_DERIVATION.md)) matches full simulation exactly on the ring and on a triangle-free 4×4 torus, and misses by about 6% on the 3×4 torus used in e12/e15. That torus's short direction wraps into triangles, which the formula assumes away, so the old 2D grid was a slightly special case (`code/check_dilution_h0.py` → `results/check_dilution_h0.txt`).

### What was run

Runs up to e22 use 8–12 spin-½ particles (except Q1/e22, which uses a 4-site matter register plus 6 link qubits, not spin-½ particles); e23 goes to 24 (matrix-free, GPU) and e24 to 7 points (22 qubits). All use exact state vectors and pairwise mutual information I(i:j) = S_i + S_j − S_ij as the "closeness" between particles. The loop is: couplings J → quantum state → entanglement I → new couplings J → repeat until nothing changes.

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
| gate | New matrix-free GPU engine (4th-order Trotter, no Hamiltonian matrix) against the old exact code | ✅ Reproduces e10 (6/6), e12 (0/36; 31/36 identical, the other 5 were unsettled in the old run too), e15 (0.220 / 0.055) and e22 (0.414 / 0.215) exactly. Halving the time step changes MI by < 0.1% in every run | `e23.py gate`, `e24.py gate` |
| S1 | **Spacetime loop at 16, 20, 24 particles**: 2D torus (4×4, 4×5, 4×6), k ∈ {2,4,8}, h ∈ {0.5,1}, 2 seeds | ❌ **0/12 at every size.** The grid peels into 4–15 pieces, as at 12. Size was not the problem | `e23.py size N` |
| S2 | Same, 1D ring, 10% and 30% kicks, 3 seeds | 10%: 3/3 at every size. 30%: 2/3, 2/3, **0/3** at 16/20/24, but see S3 | `e23.py size N` |
| S3 | Ring fragility, 10 seeds, with the **fraction of ring links** kept, and a **size-fair kick** | The 30% deaths each lose one link, and the old kick adds stray coupling to all ~n²/2 pairs, so bigger rings got hit harder. With stray coupling per particle held fixed: 30% kick 10/10, 10/10, 10/10, 9/10, 3/3 at 10/12/16/20/24, ≥ 99.5% of links kept. 50% kick: fraction kept flat (0.78–0.91), no size trend. **"More fragile with size" was an artifact** | `e23.py fragility` |
| S4 | Dilution at equal coupling (J=1.16), ring vs grid | Ring link MI 0.220 at every size; grid link MI 0.055 → 0.040 → 0.038 → 0.038 (12/16/20/24). Ratio grows 4× → 5.8×, then levels off. Expected quench physics, not a finding | `e23.py size N` |
| S5 | Random starts, 3 seeds per size | ❌ Never one connected space: 4–10 separate loops or fragments at 16/20/24 | `e23.py size N`, `e23.py random 24` |
| Q2 | **Quantum links at 6 and 7 points** (15 / 21 link qubits), matrix-free Lanczos | Links at the particle on ≈ 1.8× as often as others (U=0.5 and 1), same as 4 points. Second-shell links next to an on link: 0.238 vs 0.196 (control: equal). Controls (no hold, no hopping) give uniform links. **Known: Hamma, Markopoulou et al. 2009** | `e24.py 6`, `e24.py 7` |
| M5 | **"Matter" defect in the loop** (LITERATURE_OPEN Q5): one site with a different field h_d, ring at 16 and 20 particles, 3 seeds; compared with a single burst (no feedback) | One defect leaves a small, smooth, seed-independent dent that dies out within about 2 links: h_d=0.25 strengthens the links next to it by 7.0% (a single burst gives 1.3%) and shortens nearby distance by 4%. h_d=0.75 or 1.0 weakens them, and the feedback damps the change to about 0.3× the single burst. h_d=1.5 breaks the ring. Identical at 16 and 20 particles. **The feedback reshapes the dent; the sign depends on the kind of defect** | `e25.py 16`, `e25.py 20` |
| M5b | **Two defects**, separation 2–8, 10 seeds each, against the two single-defect effects added up (same seed) | ❌ **No attraction.** Close (separation 2 at h_d=0; separation 5 at h_d=1, 20 particles): strong push, or the ring breaks. Far (separation 8–10): exactly additive, no interaction. In between, each seed lands in one of a few discrete settled states, and the sign varies from seed to seed | `e25.py pairs` |
| Q3 | **Two particles** on quantum links (6 points) | ❌ **The "attraction" is an artifact.** It came from both particles sitting on one point. Forbid that and the interaction energy flips sign (−0.46 → +0.25). A free particle drifts just as much toward links merely *pinned* to the held particle's occupancy, with no second particle present | `e24.py 6`, `e24.py controls` |

### What it shows

- **Three failure modes keep appearing:** *shatter* (pairs), *blob* (everything adjacent to everything), *vacuum* (no links at all).
- **A speed limit kept space local.** Without a finite propagation time, every version ended in blob or shatter. With one, far links stayed at zero. That is the one constructive result, and it matches Calvin’s instinct that light speed is a key piece. It is a property of these toy dynamics (a Lieb–Robinson-type light cone), not evidence about our universe.
- **Why only 1D survives — a measured effect in this model, not a theorem.** With the same coupling on every link, neighbor mutual information after one time burst drops 3–10× when a particle has 4–5 neighbors instead of 2 (`e15.py` → `results/e15.txt`; e.g. at J=1.16: 0.220 on a ring vs 0.055 on the 2D grid). Since the loop sets each link from its own entanglement, higher-degree links weaken and die. A closed-form calculation of the mechanism in the h = 0 limit is in [DILUTION_DERIVATION.md](DILUTION_DERIVATION.md): each extra neighbor multiplies the pair's coherences by another cos(2τJ), which reproduces the direction and size of the drop — but it is the h = 0 limit, not a derivation of e15's h = 0.5 numbers. Checked against full simulation at h = 0 (`code/check_dilution_h0.py`): exact on graphs without triangles, about 6% off on the 3×4 torus, whose short direction wraps into triangles. An earlier draft attributed this to the Coffman–Kundu–Wootters monogamy theorem; that was wrong. CKW bounds squared concurrence, not mutual information, and imposes no two-neighbor limit; a GHZ state has pairwise mutual information ln 2 with every other qubit at any size (the "blob" outcomes above are exactly this). Whether some other dynamics or glue measure avoids the dilution is untested, so higher-dimensional configurations are not ruled out in general.
- **Locality needed forgetting.** Keeping the whole history (M2) destroyed locality the same way removing the speed limit did. In this toy, space stays local only if each round starts fresh. That’s a property of these rules, not a claim about the universe.
- **The 2D rescue was not entanglement’s doing.** Loop and valence rules keep a grid alive, but they do so with the entanglement term set to zero. That hard-codes the geometry instead of growing it. This closes the "entanglement feedback builds space" line for this toy.
- **Matter thickens space around itself (quantum links, 4–7 points).** When links are quantum and cost energy, they turn on where matter can use them: about 1.8× more often next to the particle, at 4, 6 and 7 points alike. The effect falls off within one step: links one step away are only slightly thicker when the link joining them to the particle is on. This is the setting of Hamma, Markopoulou et al. (arXiv:0911.5075), which already reports matter–geometry entanglement, so it is a reproduction, not a finding.
- **No attraction between two particles.** Two particles on quantum links looked as if they pulled together, but the effect came from letting both sit on the same point. With that forbidden, the interaction reverses sign. A free particle also drifts toward thick links with no second particle present. "Matter goes where space is thick" survives only as a one-particle effect in a fixed background.
- **Size did not rescue 2D (16–24 particles).** The grid fails at every size tried, and the per-link entanglement gap between ring and grid widens from 12 to 16 particles, then levels off. The 1D ring settles to exactly the same couplings (J = 1.157) at every size: the rule acts locally, so a ring's stability does not depend on its length. Checked at the level of single links, and with a kick that is fair across sizes, it is no more fragile at 24 particles than at 10.
- **Matter dents the loop's geometry, but two pieces of matter do not attract (e25).** A site with a different field leaves a local dent that the feedback reshapes relative to a single burst: amplified for one kind of defect, damped for another. That goes a step past Cao–Carroll–Michalakis, who argued only for fixed states, but the dent dies out within about 2 links, and its sign depends on the defect. Two defects do not pull together: close ones push or break the ring, far ones ignore each other, and in between the loop has several settled states. Nothing gravity-like here.
- **Reading note on link counts:** several results files report link counts at maxJ≈0.00, because the 0.3×max relative threshold still counts near-zero couplings. The scripts’ SURVIVES tags correctly exclude these (they require m>1e-3), so judge outcomes by the tags, not the raw link counts.

### Where the thread ends

**Closed (2 December 2026).** Scaling to 24 particles confirmed every negative result and removed the one sign of a size trend. The obvious next step would be entanglement between *blocks* of particles (as Cao–Carroll–Michalakis set it up), but at 24 qubits that leaves only 6–12 blocks, too few for a convincing dimension. A literature search ([LITERATURE_OPEN.md](LITERATURE_OPEN.md), abstracts only) found no published version of this feedback loop. It lists open questions. The cheapest directly gravity-like one, whether a "matter" defect bends the geometry the loop settles into (Q5 there), was run as e25: a local dent, no attraction. Per the repo's [working rules](../../CLAUDE.md), check the literature again before starting any of the others. The toy predicts no number that standard physics does not.

### Reproducing

```bash
pip install numpy scipy
cd code && ./run_all.sh        # writes every printout to ../results/
```

Runs up to e22 take a few minutes on 2 cores; outputs are from the 1 December 2026 run. e23 needs an NVIDIA GPU and cupy (`pip install "cupy-cuda12x[ctk]"`); the 24-particle set takes about 4 hours on an RTX 3080. e24 runs on the CPU (7 points: about 20 minutes, 4 GB RAM). e23/e24 outputs are from 2 December 2026. The first 24-particle run died silently during random start 2 of 3 (no traceback; likely a GPU memory clash with other programs), so seeds 1 and 2 were rerun: `results/e23_n24_random_rerun.txt`.

### Other files

- [LITERATURE_OPEN.md](LITERATURE_OPEN.md) — what the literature leaves open, and what overlaps this folder (December 2026 search)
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