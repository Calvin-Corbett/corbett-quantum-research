# Can a detector choose a path without changing its energy?

The [competing-trigger proposal](independent-trigger-law.md) needs a physical event that makes one path actual and leaves a stable label. Consider a candidate that does this by localizing a tunnelling pointer in one of two wells. **A path-preserving latch that distinguishes the wells must excite a pointer prepared in the ground state when the wells are still coherently coupled.** Its minimum excitation is fixed by how distinguishable the record distributions are. This is a test of the proposed event itself, without a calibration of a specific localization length or gravity noise spectrum.

## 1. A microscopic model of the first event

Let $|L\rangle,|R\rangle$ denote localized pointer states and use the effective Hamiltonian

$$
H=\frac{\hbar\Omega}{2}(I-X),\qquad X=|L\rangle\langle R|+|R\rangle\langle L|,\qquad \Omega>0.
$$

The symmetric state $|g\rangle=(|L\rangle+|R\rangle)/\sqrt2$ is the ground state and $|e\rangle=(|L\rangle-|R\rangle)/\sqrt2$ has energy $\hbar\Omega$. A symmetric double well or the persistent-current doublet of a flux qubit gives this structure. The model concerns two levels with negligible leakage to other levels. Persistent-current spectroscopy and measurement-induced energy exchange have already been demonstrated. [Van der Wal et al., superposed persistent currents](https://doi.org/10.1126/science.290.5492.773). [Linpeng et al., measured energy exchange in a noncommuting measurement](https://doi.org/10.1103/PhysRevResearch.6.033045).

For the candidate law set $J_L=\sqrt{\gamma}P_L$ and $J_R=\sqrt{\gamma}P_R$, where $P_L,P_R$ project onto the wells. Posit the first tick of a Poisson process as an actual localization event. The two jumps sum to rate $\gamma I$, so before the first event the normalized state evolves with $H$ and the waiting time is exponential. At a tick, the label is chosen with the squared-amplitude weights at that instant and the state is projected onto that well. An additional physical coupling would put the label into a stable archive. This classical mark, the stochastic selection premise, and the rate are supplied by the model. It claims a localized pointer at the event. Subsequent tunnelling can evolve that pointer again even while an archive preserves the label.

In the commuting limit $\Omega=0$ the first-event labels reproduce the initial Born weights. With $\Omega>0$ let $z=\operatorname{tr}(\rho Z)$ and $y=\operatorname{tr}(\rho Y)$ in the localized basis. The instantaneous path imbalance is $z(t)=z\cos\Omega t-y\sin\Omega t$ before the event. Integrating over the first-event time gives

$$
\Pr(J=L)-\Pr(J=R)=\frac{\gamma^2 z-\gamma\Omega y}{\gamma^2+\Omega^2}.
\tag{1}
$$

The law uses the instantaneous path when it clicks. A fast latch relative to tunnelling approximates a measurement in the localized basis at preparation time.

Start in $|g\rangle$ and test energy after a hold $T$. The unclicked histories remain in the ground state. A click leaves $|L\rangle$ or $|R\rangle$, each with excited-state probability $1/2$. Continuing under $H$ preserves that energy distribution. For an isolated pointer with no post-click energy feedback,

$$
\Pr(e\text{ at }T\mid g\text{ initially})=\frac{1-e^{-\gamma T}}2,\qquad
\Delta\langle H\rangle=\frac{\hbar\Omega}{2}(1-e^{-\gamma T}).
\tag{2}
$$

This distinguishes an energy-neutral first-event claim for this pointer from the proposed projective localization. It concerns the pointer's energy. A physical reservoir, controller, or meter could pay that energy change while conserving the total.

## 2. Measure the minimum excitation from the recorded information

Consider any fixed, complete quantum instrument on the two levels, including all output records $m$ by the chosen deadline. The record may include time bins or an inconclusive symbol. First assume exact preservation of the two localized inputs, so every Kraus operator for record $m$ is diagonal, with entries $a_{m\ell}$ and $d_{m\ell}$. This diagonality follows because any positive contribution from an off-diagonal entry would give a nonzero probability of changing a localized input. Let $p_L(m)$ and $p_R(m)$ be the record probabilities on the two definite path preparations. The summed channel's coherence multiplier is $C=\sum_{m,\ell}a_{m\ell}d_{m\ell}^*$. Its real part is bounded by the classical affinity of the two calibrated distributions by Cauchy–Schwarz within each record. Projecting the output of $|g\rangle$ onto $|e\rangle$ gives

$$
\boxed{\Pr(e\mid g)\ \ge\
\frac12\left(1-\sum_m\sqrt{p_L(m)p_R(m)}\right).}
\tag{3}
$$

For continuous record times the same argument uses densities with respect to a common measure and an integral. Refining the record into time bins can tighten the bound, because grouping outcomes increases the affinity by Cauchy–Schwarz. Equation (3) is sharp: one real positive diagonal Kraus operator $\mathrm{diag}(\sqrt{p_L(m)},\sqrt{p_R(m)})$ per record reaches equality. This result bounds the excitation caused by the calibrated instrument. An energy-neutral ideal instrument cannot leave a discriminating and persistent path record while preserving both localized inputs.

For a symmetric latch that announces a label with probability $b$, mislabels with probability $\epsilon$ conditional on announcing one, and otherwise produces the same inconclusive flag for both paths, the lower bound is

$$
\Pr(e\mid g)\ge \frac{b}{2}\big(1-2\sqrt{\epsilon(1-\epsilon)}\big).
$$

For example, $b=0.80$ and $\epsilon=0.01$ imply at least $32.04\%$ excitation from the ground under exact path preservation. At zero error the excitation probability is bounded below by half the count probability. The physical conclusion uses a nonzero energy gap, as the energy cost vanishes with $\Omega$ at fixed probabilities.

This derivation uses a specified instrument and measured record distributions. It is complementary to the [free-position localization heating bound](spontaneous-localization-heat-bound.md), which used translation of a localization kernel, and to the known restrictions on repeatable measurements under additive conservation. [Ozawa, conservation and measurement limits](https://arxiv.org/abs/quant-ph/0112154). [Donadi et al., momentum disturbance from position collapse](https://doi.org/10.1103/PhysRevLett.130.230202).

## 3. Bound the energy with imperfect path preservation

On separate runs with localized inputs measure both the record and the final path. For input $j$, let $n_{jm}$ be the probability of record $m$ and the original well, and $f_{jm}$ the probability of the same record and the opposite well. For the Kraus operators of any record, treat the four matrix entries across Kraus operators as vectors $a,b,c,d$ in matrix order. Their norms are $\sqrt{n_{Lm}},\sqrt{f_{Rm}},\sqrt{f_{Lm}},\sqrt{n_{Rm}}$, respectively. The ground-to-excited transition for that record has squared norm $\|a+b-c-d\|^2/4$. Two triangle inequalities bound it below. Summing all records gives

$$
\Pr(e\mid g)\ \ge\ \frac14\sum_m
\big(\big|\sqrt{n_{Lm}}-\sqrt{n_{Rm}}\big|-\sqrt{f_{Lm}}-\sqrt{f_{Rm}}\big)_+^2.
\tag{4}
$$

This handles ordinary tunnelling or rotation during the readout window as measured path changes of the full instrument. It also explains why both readout and path preservation must be calibrated for an energy test. A counterexample that drops preservation is to project in the path basis, save the label, and actively reset the pointer to $|g\rangle$. It leaves a perfect label and zero final excitation. Equation (4) is a sufficient lower bound and may be loose when the instrument mixes wells. Measure the energy before any deliberate reset, and apply the same hold and record operation in the localized calibration and ground-state tests.

## 4. A thermal calibration and what it can rule out

In the short-time Markov regime an equilibrium bath at independently calibrated temperature $T_{\rm bath}$ gives upward and downward rates $u,v$ with $u=Bv$, $B=e^{-\hbar\Omega/(k_{\rm B}T_{\rm bath})}$. The symmetric localization of section 1 adds $\gamma/2$ to the initial rate in each energy direction. Calling the independently measured upward and downward slopes $U,D$ then gives

$$
U-BD=\frac{\gamma}{2}(1-B).
\tag{5}
$$

These slopes are estimated after the bath-memory scale and before appreciable population relaxation, in the regime in which the additive Markov model applies. The test needs neither the absolute bath coupling nor identification of individual thermal transitions. It can rule out a proposed symmetric latch rate when the independently calibrated imbalance is too small. For the candidate it is important to exclude preparation errors and energy input from drive or readout pulses, and to bound any nonthermal bath. Ordinary broadband path-phase noise produces the same initial energy slopes. In the isolated hold the elementary channel $\rho\mapsto\sum_jP_j\rho P_j=(\rho+Z\rho Z)/2$ also has a random phase-kick realization. Using that channel at the same independent first-event time reproduces (2) while producing no actual path choice. A path archive would distinguish what the event records, subject to the instrument calibration. [Davies, thermal weak-coupling dynamics](https://doi.org/10.1007/BF01608389). [Jin et al., residual excitation in superconducting qubits](https://doi.org/10.1103/PhysRevLett.114.240501).

A lab implementation would tune the coherent splitting, check the path calibration for each setting, and interleave ground and excited holds with the source-record experiment. An implementation of the conditional latch would still need a physical source of one actual mark. Noncommuting quantum measurements already exchange energy through a conventional meter. Observing that exchange by itself would leave ordinary unitary measurement dynamics viable.

**Checks.** Direct Kraus calculations reached equality in (3) to $1.4\times10^{-16}$ for 150 seeded instruments. Another 300 unrestricted or nearly path-preserving cases satisfied (4). Integrating the first-event path probabilities and final energy test with matrix exponentials matched (1) and (2) to $9.3\times10^{-11}$ over 30 cases. These checks use the stated two-level model. The test of a spontaneous path latch is an experimental proposal.
