# Can smooth gravitational noise make a sudden path choice?

16 December 2026 · [Three-path clock](three-path-selection-clock.md) · [Gravity-record erasure](gravity-record-erasure-test.md) · [Reversal at a confidence threshold](threshold-reversal-event-clock.md)

The Gaussian-smoothed Diósi–Penrose dephasing law leaves zero rate for input-independent, sharp events that separate any fixed pair of held positions on a continuous line, provided the remaining dephasing is an independent physical Markov process. This covers a single event that chooses one path and repeated events that eliminate groups of paths. Four held positions already give a quantitative test. For a span of 0.4 times the Gaussian smoothing length, these events can account for at most 0.0057% of the outer-pair dephasing rate. This is a result for the specified event model and the held-position limit. The four-path experiment is a proposal.

## Specify what makes an outcome definite

Hold the source in orthogonal paths \(|i\rangle\) with fixed mass profiles. Consider independent Poisson processes with nonnegative rates \(w_\pi\). An occurrence of clock \(\pi\) divides the paths into a fixed partition \(\pi\). For a block \(A\) of paths, it selects \(A\) with probability \(\langle\psi|P_A|\psi\rangle\) and updates the state by the normalized projection \(P_A=\sum_{i\in A}|i\rangle\langle i|\). It can write the selected block to a physical latch. When enough commuting events have occurred to leave one consistent path, its label is exact and can be stored. A partition into singletons chooses one label in a single event.

The timing comes from the clocks. The projection and the physical latch are supplied as assumptions. Since all projectors commute, a sequence of block choices has the probability of the intersection of those blocks in the initial state. Equivalently, a label drawn from the initial Born weights generates the same distribution of block histories. If every pair is separated by some positive-rate partition in a finite set of paths, each pair is eventually separated almost surely, and the selected path has its original Born weight.

With the latch unread, an occurrence destroys coherence between paths in different blocks and preserves coherence within a block. Thus the contribution to the pairwise decay rate is

\[
C_{ij}=\sum_\pi w_\pi\,\mathbf 1[\pi(i)\ne\pi(j)] . \tag{1}
\]

The rate matrix \(C\) obeys the ordinary triangle inequality because each event that separates two endpoints must separate at least one adjacent pair through any intermediate position. Immediate full path selection is a special case of (1). Our extension of the [three-path result](three-path-selection-clock.md) uses coarse projective events as well and does not require any partition to resolve all paths on its own. State-dependent jump amplitudes and reversibly stored quantum pointers are outside this candidate law.

## Bound a sharp event from the measured dephasing

Let \(\Gamma\) be the total symmetric matrix of dephasing rates in the held basis. Write \(\Gamma=C+R\), with \(R\) the real decay rate of the independent remaining path-preserving, completely positive time-local evolution. Deterministic phases may be removed. For any real vector \(v\) with \(\sum_i v_i=0\), \(-v^T Rv\ge0\). This follows by expanding the positive correlation matrix of the remaining channel about zero elapsed time and evaluating it on \(v\). It remains true if the channel has phases, since their antisymmetric contribution vanishes on real \(v\). The rates \(R_{ij}\) are also nonnegative from the two-path restriction. These are standard multilevel pure-dephasing constraints. [Schirmer and Solomon](https://doi.org/10.1103/PhysRevA.70.022107).

For one partition \(\pi\), let \(C^\pi_{ij}=\mathbf 1[\pi(i)\ne\pi(j)]\). Then

\[
-v^T C^\pi v=\sum_{A\in\pi}\left(\sum_{i\in A}v_i\right)^2 . \tag{2}
\]

For three ordered positions, take \(v=(1,-2,1)\). Whenever the endpoints are separated, both their blocks have a nonzero odd sum and (2) is at least two. For four positions take \(v=(1,-3,3,-1)\). Whenever the endpoints are separated, their blocks have sums congruent to \(1\) and \(-1\) modulo three, so again (2) is at least two. Nonseparating partitions contribute nonnegatively. Summing with the nonnegative rates in (1) and adding the remaining generator gives

\[
C_{\rm endpoints}\le -\tfrac12 v^T\Gamma v . \tag{3}
\]

For uniformly spaced sites at distance \(d\) and rates depending only on separation, let \(\Gamma_d=\Gamma(d)\). The three- and four-position bounds are respectively

\[
C_{02}\le 4\Gamma_d-\Gamma_{2d},\qquad
C_{03}\le 15\Gamma_d-6\Gamma_{2d}+\Gamma_{3d}. \tag{4}
\]

The second combination cancels both the quadratic and quartic terms of a smooth even rate law. It bounds the rate of *any* partition that separates the endpoints, including a complete path projection. The same witness acts on the total rate even with other independent completely positive dephasing. An unidentified ordinary process can raise the measured bound, so a positive bound does not measure actual choices.

## Apply the bound to Newton-kernel dephasing

In the held-shape, nonrelativistic Diósi–Penrose example, the two branch densities differ by a rigid translation and each density is a spherical Gaussian of total mass \(M\) and effective width \(R_0\). Use the convention in which the rate is the difference of the translated and coincident Newton interaction energies divided by \(\hbar\). Neglect center-of-mass motion, density changes, and path transfer over the hold. The following is the rate from equations (19)–(21). [Bahrami, Smirne and Bassi](https://arxiv.org/pdf/1408.6460).

\[
\Gamma(D)=\frac{GM^2}{\hbar}\left[\frac{1}{\sqrt\pi R_0}-\frac{\operatorname{erf}(D/2R_0)}{D}\right],\qquad \Gamma(0)=0 . \tag{5}
\]

This rates-only model is a physical dephasing generator. In particular it is half the squared distance between the corresponding smeared mass densities in the positive Newton-kernel inner product scaled by \(G/\hbar\). Correlated real random phases with that covariance give the same dephasing on the source without a path choice. A smooth localization model can give different individual trajectories with those same rates. The rate alone does not determine those trajectories.

At fixed endpoint separation \(D=0.4R_0\), the three-position bound limits endpoint-separating events to **0.9001%** of the outer-pair rate. The four-position bound limits them to **0.005643%**. The outer coherence itself has nonzero rate \(0.01317485\, GM^2/(\sqrt\pi\hbar R_0)\). A model that assigns this entire rate to sharp events on the outer pair fails once the intermediate paths are included in the same setup.

In the continuum, assume the same partition processes are defined across all held positions and that the same channel describes any restriction to a subset. Place \(n-1\) equally spaced intermediate positions between two fixed endpoints. By (1), \(C(D)\le\sum_{k=1}^n C(x_{k-1},x_k)\le n\Gamma(D/n)\). The second inequality uses \(R_{ij}\ge0\). Equation (5) is quadratic at small separation, so this upper bound tends to zero. The proof only needs an upper bound \(\Gamma(x,x+h)\le K h^2\) along the line segment. It rules out a positive sharp separation rate for every specified pair at a common calibrated setting. A position cutoff that forbids arbitrarily close alternatives removes the continuum step and leaves the finite bounds. The same is true if changing the set of prepared paths changes the physical clock. A different short-distance law or a non-Markovian mechanism would need its own test.

On a finite grid, chain \(m\) four-position segments of length \(D/m\), each with three equal steps. The triangle inequality and the four-position bound give \(C(D)\le m[15\Gamma(D/3m)-6\Gamma(2D/3m)+\Gamma(D/m)]\). For (5) the bracket is of order \(m^{-6}\), so the bound decreases as \(m^{-5}\) while the outer-pair rate stays fixed. This stronger scaling assumes a smooth rate across the grid and enough resolution to measure the small combinations.

## Measure the four-position witness with a protected reference

Use a source whose orthogonal labels hold fixed mass profiles during the interaction. Internal labels may distinguish branches whose mass profiles overlap. Prepare \(|\Phi_4\rangle=\frac12\sum_{i=0}^3 |i\rangle|i\rangle_R\), keep the reference isolated, and stop the coupling at several short, independently chosen delays. Reverse the known source preparation dynamics and coherently erase the accessible force probe, retaining every trial. Fix the phase frame using held paths and a no-hold calibration. On the returned source and reference measure the projector on

\[
|\chi\rangle=\frac{|00\rangle-3|11\rangle+3|22\rangle-|33\rangle}{\sqrt{20}} .
\]

At the ideal anchor its probability is zero. For a short path-preserving interval with total rate \(\Gamma\), its initial slope is \(-v^T\Gamma v/80\). Hence \(40\) times that slope bounds the rate of a sharp event separating the endpoints. This measures the small rate combination directly. Finite-delay curvature and an imperfect anchor need separate calibration. Pairwise Ramsey measurements give an independent cross-check of (4). The comparison assumes a shared intervening channel and preserved path populations. [Protected-reference erasure](gravity-record-erasure-test.md) · [Finite coupling after a flag](flag-local-record-speed-limit.md).

Use a calibrated rank-one or coarse projective readout as a positive control for the witness. Deliberately discard a measured fraction of the force probe as an ordinary leakage control, and interleave force-off holds with matched mechanical and electromagnetic conditions. These controls distinguish the proposed sharp process from accessible probe entanglement when the ordinary contributions are independently bounded. A dark-port signal alone can also be produced by uncontrolled ordinary loss. The cited underground radiation experiment constrained specific versions of Diósi–Penrose dynamics. It did not measure an individual branch choice or this four-position effect. [Donadi et al.](https://arxiv.org/abs/2111.13490).

The [checker](gravity_sharp_event_spatial_bound_check.py) enumerates partitions through four paths, tests the inequalities for mixtures of partitions and ordinary random phases, and checks the Gaussian benchmarks against direct integration.
