# Can a definite heat pulse leave the quantum outcome open?

**Result.** An energy-conserving detector can produce the same complete heat history with either no path label or an exact path label carried by a degenerate outgoing excitation. When the excitation retains its tag coherently, a complementary measurement restores source-reference entanglement while the heat pulse remains recorded. Discarding an orthogonal tag instead produces exactly the ready-state echo bound predicted by a first-heat collapse in this model. Calorimetry and that echo alone cannot distinguish the two mechanisms.

## 1. One local thermal collision, two kinds of records

Take a logical source with orthogonal alternatives \(A,B\) of equal energy. The detector pointer has ready state \(\lvert r\rangle\) with energy \(\varepsilon\) and active state \(\lvert a\rangle\) with energy zero. Each fresh bath cell has a unique ground \(\lvert g\rangle\) and a two-dimensional excited space at energy \(\varepsilon\). Its Gibbs state assigns probability \(p_g\) to the ground and \(p_e\) to each excited basis vector, with \(p_e/p_g=e^{-\beta\varepsilon}\). Prepare the pointer in ready and the cells independently of the source. Energy-conserving collisions with thermal cells are a standard model for open quantum dynamics. [Ciccarello et al.](https://arxiv.org/abs/2106.11974)

In branch \(j=A,B\), select a normalized excited tag \(\lvert e_j\rangle\). Rotate the resonant pair \(\lvert r,g\rangle,\lvert a,e_j\rangle\) by angle \(\theta\), with amplitude \(\cos\theta\) to stay and \(-i\sin\theta\) to exchange. Leave its orthogonal complement unchanged. Use this operation coherently controlled by the source projectors. It commutes with the specified sum of source, pointer and cell energies. Let \(\xi=\langle e_B|e_A\rangle\) be real and in \([0,1]\) by a calibrated choice of phase. When \(\xi=1\) both branches send the same tag. When \(\xi=0\) an oriented measurement of the emitted excitation tells them apart without error.

Measure only the bath-cell energy before and after each interaction. Excited-state degeneracy is left unresolved by the energy measurement. The transitions of the pointer are
\[
u=\Pr(r\to a)=p_g\sin^2\theta,\qquad
v=\Pr(a\to r)=p_e\sin^2\theta.
\]
They deliver heat \(+\varepsilon\) and \(-\varepsilon\) to the cell, respectively. At every step both branch calibrations give exactly the same rates and the same distribution of the next heat sign. The complete sequence of signed heat records and their times in the collision model therefore has the same law for every \(\xi\), including for a superposed input. Each branch has the same thermal ratio \(u/v=e^{\beta\varepsilon}\). Two-point energy protocols can record exchanges of this kind. [Jarzynski and Wójcik](https://arxiv.org/abs/cond-mat/0404475) [Solfanelli, Santini and Campisi](https://doi.org/10.1103/PRXQuantum.2.030353)

This also gives a concrete version of the extra branch factor missing from the [one-ready-state thermodynamic model](entropy-first-trigger.md). Ready in the detector is one public energy state. The source alternatives are still present in its quantum description. In a branch calibration, both conditional ready and conditional active probabilities carry the factor \(w_j\), so the common thermal rate ratio does not have to depend on \(w_j\). The first positive exchange has probability \(u(1-u)^{n-1}\) to occur on collision \(n\). For \(\xi=0\), an actual measurement of the outgoing tag gives that event a label with Born probabilities \(w_j\).

## 2. What a return to ready can hide

Define the ordinary pointer population matrix in the order \(r,a\):
\[
P=\begin{pmatrix}1-u&v\\u&1-v\end{pmatrix}.
\]
Start the source in a balanced Bell state with a reference and trace out the cell tags. The source off-diagonal reference block, resolved by pointer energy, evolves by the different matrix
\[
M_\xi=
\begin{pmatrix}
1-u & v\xi\\
u\xi & 1-v-p_e(1-\cos\theta)^2(1-\xi^2)
\end{pmatrix}.
\tag{1}
\]
For a forward exchange the bath vectors have overlap \(\xi\). For a reverse exchange, the Gibbs mixture in the degenerate subspace gives the same factor by tracing the two absorption amplitudes. An active pointer that stays active applies \(I+(\cos\theta-1)\lvert e_j\rangle\langle e_j\rvert\) in that space, which gives the additional quadratic term. Thus even no heat exchange during one step can affect the source coherence without changing the heat law.

For runs that are ready after \(n\) steps, the normalized logical coherence with no access to the bath tags is
\[
V_{\rm ready}=\frac{[M_\xi^n]_{rr}}{[P^n]_{rr}}.
\]
For \(\xi=1\) this equals one. For \(\xi=0\) it equals \((1-u)^n/[P^n]_{rr}\). The numerator in that case is just the probability of making no departure from ready. A hypothesis of actual irreversible selection on the first positive exchange has the same ready echo in this comparison. The unitary model with an ignored orthogonal tag therefore saturates the earlier first-departure echo ceiling without adding a collapse. For \(p_g=1/2,\ p_e=1/4,\ \theta=\pi/4\), after six steps the ready fraction is \(0.37306976\) for both tag settings. The discarded-tag ready coherence is \(0.47706497\) for orthogonal tags and one for identical tags.

In the weak-collision limit \(\sin^2\theta=\gamma\,dt+o(dt)\), the off-diagonal generator becomes
\[
\begin{pmatrix}
-\gamma p_g&\gamma p_e\xi\\
\gamma p_g\xi&-\gamma p_e
\end{pmatrix}.
\]
The coarse pointer at its Gibbs probabilities has zero net heat current. The logical reference still loses coherence for \(\xi<1\) if tags are inaccessible. This is a statement about the coarse thermal current, not about the full entropy production of every part of a coherent experiment. At Gibbs initialization the pointer and cell product state is invariant under either branch operation, since each commutes with their total Hamiltonian. The logical effect can be in correlations with the thermal preparation or its purification and is invisible in the unconditioned energy statistics.

## 3. Keep the heat record and test whether the path was already chosen

Stop on the first confirmed \(+\varepsilon\) exchange, time-stamp it, and retain the outgoing excited cell. Certifying the energy must leave coherence within its excited space available. In circuit QED, a joint excitation-number check that preserves two alternatives with the same excitation number supplies an example of the needed type of measurement. A destructive energy sensor that also loses the tag cannot implement this test. [Hung et al., symmetric excitation readout](https://arxiv.org/abs/2604.16292)

For a balanced logical reference, the state of reference, source and tag conditioned on that heat record is
\[
\frac{\lvert AA\rangle\lvert e_A\rangle+\lvert BB\rangle\lvert e_B\rangle}{\sqrt2}.
\]
Either read the tag in a basis that identifies the path when \(\xi=0\), or read the normalized sum and difference of the tag states and correct the logical phase according to the result. At \(\xi=1\) only the sum can occur. The sum and difference are both in the excited energy space. Their probabilities are \((1\pm\xi)/2\) and are independent of the source populations. After phase correction the reference entanglement is restored on the entire positive-heat cohort in the ideal unitary model. The time stamp and exact energy record remain. An actual projection onto the source path at the transfer would instead leave a separable reference state in each trial, which these tag measurements cannot repair. Polarization quantum erasers provide a physical precedent for retaining a photon while delaying the measurement of the path label it contains. [Kwiat, Steinberg and Chiao](https://doi.org/10.1103/PhysRevA.45.7729) [Ma et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3557028/)

If a fraction \(\eta\) of the tags is collected without an orientation-dependent bias, model the remaining fraction as loss of the whole tag into an unavailable output. For that loss model the maximum average recoverable coherence on the heat-confirmed cohort is \(\eta+(1-\eta)\xi\). Correct the phase on collected tags and use the known phase of the overlap on the missing-tag trials. This supplies a capture calibration before interpreting any loss of recovered coherence as a physical selection event.

The two devices have the same energy and time records. They differ in whether the outgoing excitation carries a path observable. A theory sourced by total heat release alone has no information about that difference. A gravitational proposal could depend on the spatial stress-energy of the tags or on a separate field, which the scalar heat record does not specify. The comparison isolates the microscopic premise that a heat exchange itself picks the path while still allowing the heat measurement to have a definite value.

The [reproduction](heat_marker_eraser_check.py) checks 155 energy-conservation, matched-trajectory, ready-echo and energy-preserving erasure cases. It verifies the collision model and the proposed measurement, with no new experimental data.
