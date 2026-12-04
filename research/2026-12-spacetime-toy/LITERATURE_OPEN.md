# Emergent space from qubits: what is still open (lit search, Dec 2026)

**How this was checked.** I used web search and read arXiv abstract pages. The scholar-search tool mostly returned unrelated papers. I read abstracts only, never full texts. Ids marked (s) come only from a search snippet; I did not open their abstract pages.

## 1. Cao–Carroll–Michalakis (CCM) follow-ups
- Cao, Carroll, Michalakis, *Space from Hilbert Space*, 2016, 1606.08444. They turn mutual information (MI) into a distance, then use multidimensional scaling (MDS) to find the best-fitting dimension. The test states were built by hand; no Hamiltonian dynamics.
- Cao, Carroll, *Bulk Entanglement Gravity without a Boundary*, 2017, 1712.02803. They derive linearized Einstein equations from "entanglement equilibrium" under stated assumptions. Analytic only.
- Leighton-Trudel, *Emergent Distance and Metricity of MI in 1D Quantum Chains*, 2025, 2507.09749. Uses the distance d = K/√I. It behaves like a true distance (obeys the triangle inequality) when MI falls off as a power law, as at the critical point. It breaks down when MI falls off exponentially, as in gapped phases. Covers 1D ground states only; nothing in 2D and no time evolution.
- Singha Roy, Santalla, Rodríguez-Laguna, Sierra, 2021, 2104.03645 (s). Builds geometry from entanglement in special hand-made states (dimer and rainbow states).

## 2. Quantum graphity
- Konopka, Markopoulou, Severini, 0801.0861 (2008). The model has a low-energy phase that looks ordered and local.
- Caravelli, Markopoulou, 1008.1340 (2010). Mean-field theory at low temperature; average valence acts as the order parameter.
- Chen, Plotkin, 1210.3372 (2012). In graph models, low-energy states come out as almost-triangulated 2D surfaces, and the vertex-to-edge ratio sets the dimension.
- Wilkinson, Greentree, 1409.2557 (2014). Energy as a function of edge count, computed exactly at small N.
- **I found no quantum-graphity paper with new numerics after 2014.** The closest are classical graph-annealing models, e.g. Lamas 2511.13423 (2025), where spectral dimension reaches about 4 at the largest sizes.

## 3. Feedback, co-evolving, and measurement-built geometry
- Nicosia, Machida, Wilson, Hancock, Konno, Latora, Severini, 1302.0887 (2013). A network grows by preferential attachment steered by a quantum walk running on it. The output is a complex network, not a geometry.
- Nagpal, Hassan, 2511.02636 (2025). Transverse-field Ising "agents" whose couplings are set self-consistently, via mean-field, from polarisation, bond correlation, and energy. **Not mutual information, and no emergent geometry.**
- Hillberry et al. 2005.01763 and Jones et al., Nat. Commun. 2022 (2111.00167, s). Quantum cellular automata produce small-world MI networks, also seen on real hardware. The couplings are fixed; nothing feeds back.
- Cowsik, Ippoliti, Qi, 2307.15689. Varying the measurement density in random circuits produces a chosen geometry: entanglement entropy follows hyperbolic or BTZ geodesics. Jeffrey, Gandarias, Schleier-Smith, Swingle, 2601.21065 (2026). Couple qubits on a graph, evolve, then measure the bulk; the boundary entropies approximately follow Ryu–Takayanagi.

## 4. Combinatorial quantum gravity (Trugenberger, Kelly)
- Trugenberger, 1610.05934. Geometric space emerges from random bits through a phase transition driven by Ollivier curvature.
- Kelly, Trugenberger, Biancalana, 1901.09870 (2019). Numerical evidence for a continuous transition and an area law. Kelly, Biancalana, Trugenberger, 2102.02356 (2021–22). On convergence to manifolds.
- Trugenberger, 2008.11779 (2020). Random cubic graphs settle into a 1D circle. Review: 2311.17526 (2023).
- **Open:** the numerics reach a regular 1D geometry, not 2D/3D (as far as these abstracts show). Monte Carlo is classical; the quantum version is not simulated. I found no 2024–26 papers.

## 5. Experiments
- Periwal et al. (Schleier-Smith), Nature 2021, 2106.04070. Atom clouds in an optical cavity with programmable couplings; geometry (a tree, a Möbius strip) read from measured spin correlations. Couplings are set by hand. Theory precursor: Bentsen et al. 1905.11430.
- Richerme et al. 1401.5088 and Jurcevic et al. 1401.5387 (2014, trapped ions). Measured how fast correlations spread with long-range interactions; the light cone deforms or breaks down.
- **Not found:** any experiment that measures an MI distance and fits a dimension to it, and any experiment where couplings feed back on the measured state.

## Does the notebook's loop (J ← k·I after a quench) exist?
**Not that I could find.** Targeted searches turned up nothing that iterates "couplings proportional to pairwise MI after time evolution" to a fixed-point geometry. The closest work:
- Nicosia et al. 2013: graph co-evolves with a quantum walk.
- Nagpal–Hassan 2025: feedback from local observables, solved with mean-field.
- Hebbian qubit networks, quant-ph/0609117: couplings come from stored patterns, not from the state.

Caveat: I searched abstracts, not full texts, and Google Scholar was not available. Someone may have tried this loop inside a longer paper.

## Open questions a ≤24–25-qubit simulation could answer

**Q1. Is any feedback rule f(I) able to hold a 2D lattice without graphity penalties?**
- *Why open:* the notebook found that per-link MI thins out as each site gets more neighbors. That is expected, because entanglement can only be split so many ways ("monogamy" is known physics), and no paper asks which f(I) could compensate.
- *Simulate:* per-site normalization J_ij = k·I_ij / Σ_j I_ij; a top-z sparsifier; conditional MI instead of pairwise MI. Run on 4×4, 4×5, 4×6 and 5×5 tori.
- *Interesting result:* some parameter-free rule makes the 2D torus a stable fixed point.
- *Uninteresting result:* it only works if the degree is fixed by hand. That would just bring back the graphity valence penalty.
- *Feasibility:* easy.

**Q2. Treat the loop as a dynamical system and map its stability.**
- *Why open:* the loop is unpublished as far as I found, so its fixed points, their stability, and how they change with k and quench time t have not been mapped.
- *Simulate:* compute the Jacobian of J → kI(J) numerically by finite differences around the ring, ladder and torus, then trace bifurcations in (k, t).
- *Interesting result:* the 2D torus is stable in some window of (k, t), or a ring changes into a ladder at a sharp threshold.
- *Uninteresting result:* only the ring is stable everywhere. Still a clean negative result worth writing up.
- *Feasibility:* 12–20 qubits.
- *Status (3 December 2026): run as e26 at one setting.* The result is the uninteresting kind, with a mechanism attached. See the README's run table (L1) and `results/e26_*.txt`.

**Q3. Is the MI distance a real distance in 2D, and can its dimension be read out, both after a quench and in the ground state?**
- *Why open:* Leighton-Trudel tested 1D ground states only, and CCM used hand-built states.
- *Simulate:* 2D transverse-field Ising on 4×5 and 5×5 sites, ground states (Lanczos) and quenches. Measure the triangle-inequality defect and the MDS dimension against field strength and time.
- *Interesting result:* d ≈ 2 is recovered in a time window set by the correlation light cone, or only at the critical point.
- *Uninteresting result:* finite-size noise hides everything.
- *Flag:* probably partly done in condensed-matter work on MI networks; I could not check.
- *Feasibility:* 24–25 qubits.

**Q4. Does using MI between blocks (CCM-style regions) instead of between single qubits rescue 2D?**
- *Simulate:* group 24 qubits into 12 pairs or 6 groups of four, then run the loop on the block graph.
- *Interesting result:* 2D survives once each node is a block.
- *Caveat:* graphs of 6–12 nodes are small, so the dimension estimate will be weak.

**Q5. Does matter curve the self-consistent geometry?**
- *Why open:* Hamma et al. 0911.5075 put matter on the links, and Cao–Carroll's treatment is analytic.
- *Simulate:* in the feedback loop, give single sites a different transverse field as a stand-in for matter, keeping them on separate sites to avoid the shared-site artifact. Measure the MI-graph distance around one defect and between two.
- *Interesting result:* distance shrinks with the defect's strength, and two defects pull together over the iterations.
- *Uninteresting result:* only local link thickening, which the notebook already found.
- *Feasibility:* 16–20 qubits.

The Periwal et al. platform could run one step of Q1/Q2 in principle (set J, measure correlations, reset J). That is the experimental angle.

## Reviewer notes (added when filing this in the repo)

- This search read abstracts only. "Not found" is not "not published": no novelty is claimed for the
  feedback loop.
- Q1 overlaps run B2 in this folder (`e21.py`): a per-particle budget, J = k*I/sqrt(S_i S_j), made things
  worse, not better. A site-total normalization is a close cousin, so Q1 is low value unless the rule is
  genuinely different. Keeping only each site's strongest few links fixes the valence by hand, which is
  the graphity penalty again.
- Q3 probably overlaps mutual-information complex-network studies of the transverse-field Ising model
  (from memory: Valdez, Jaschke, Vargas, Carr, PRL 2017, "Quantifying complexity in quantum phase
  transitions via mutual information complex networks"). Check that line of work before running Q3.
- Q4 (blocks instead of single qubits) is the step this folder's README already names as next.
- Q5 (matter defects bending the loop's geometry) is the cheapest question that is directly
  gravity-like, and it avoids the two-particles-on-one-point artifact found in e24.

## Status

- **Q5 was run as `e25.py` (2 December 2026).** One defect leaves a local dent (about 2 links wide) that the
  feedback reshapes relative to a single burst; identical at 16 and 20 particles (seed-independent except at
  h_d=0.0, where seeds disagree). Two defects: corrected December 2026 (pass 16, Codex review of PR #6) — the
  original "no attraction / exactly additive" headline was wrong. At h_d=0.25 the typical seed shows a small
  pull (median excess −0.01 at separations 2 and 8; pull in 9/10 and 8/10 seeds) and nothing is exactly
  additive; at h_d=0.0 close separation is a genuine strong push in all 10 seeds while far separation is
  scattered. The main-run two-defect numbers for h_d=0.0 used a seed-100-only additive baseline, and no run
  recorded whether it converged, so the outlier seeds cannot be distinguished from unconverged runs on the
  committed record. `e25.py` now reports residuals and uses per-seed baselines; a re-run is pending.
  See the README table rows M5 and M5b.
