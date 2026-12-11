# Can an interrupted detector reveal when its first selection happened?

A detector can have the same calibrated one-window and two-window interference statistics under two different schedules for a proposed selection. The schedules can disagree about whether anything happened at all before the final deadline. A multi-window probe can identify the schedule within a specified projection-clock model. Even all possible interventions on the detector cannot distinguish that unread clock from a second model with ordinary hidden phase changes and no path projection, unless extra physical information about the event is available.

## 1. State the timing assumption on the apparatus

Divide a hold into \(m\) specified windows. At the returned path wire in window \(i\) use either the identity or a complete unread path projection \(\Delta_i(\rho)=\sum_jP_{ij}\rho P_{ij}\). These maps act trivially on any memory or reference. A classical subset \(S\) of windows specifies where projection occurs. Its law \(p(S)\) can correlate different times but is independent of the prepared state and chosen interventions. All other detector operations follow the same quantum process, with no hidden feedback from the selected labels. The detector may have arbitrary ordinary quantum memory. This is a bundled timing hypothesis with falsifiable premises. A general state-dependent event law need not have this form. It extends the [independent projections at tested ports](selection-with-detector-memory.md) to correlated schedules. [Quantum networks](https://arxiv.org/abs/0904.4483), [Operational tests for memory](https://arxiv.org/abs/1801.09811).

For any set of probed windows \(A\), write \(v(A)=\Pr(S\cap A=\varnothing)\). If a calibrated route permits a fresh \(|+\rangle\) path probe at each chosen window, store each probe after that window and measure the product of their \(X\) signs. In the ideal reference apparatus, the mean product is 1 when no projection occurred in \(A\), and 0 if at least one of its probes was projected in the calibrated \(Z\) basis. Thus the observed mean is \(v(A)\). When the reference apparatus attenuates the same product by a known nonzero factor independent of the schedule, divide by that factor. Treat probe routing and additional memory disturbance as part of the calibration. Phase multipliers, reference write quality and correlations between windows have to be tested. The protocol requires all sign reports, including explicitly handled nulls when measuring a real apparatus.

## 2. Recover the schedule, and see what lower-order tests miss

The full set of avoidance probabilities determines the distribution exactly. For a possible hit set \(S\subseteq[m]\), inclusion and exclusion gives

\[
p(S)=\sum_{B\subseteq S}(-1)^{|B|}v(([m]\setminus S)\cup B).
\]

The conditions \(v(\varnothing)=1\) and nonnegativity of these recovered weights are sufficient as well as necessary. The first-nonempty-window law is simpler. If \(F\) is the first hit index, with \(F=\infty\) for no hit, then

\[
\Pr(F>k)=v(\{1,\ldots,k\}),\qquad
\Pr(F=k)=v(\{1,\ldots,k-1\})-v(\{1,\ldots,k\}).
\]

For three windows take two uniform clocks. One admits just the even-cardinality subsets of hit windows, the other just the odd-cardinality subsets. Each possible set in a clock has weight \(1/4\). Both give \(v(\{i\})=1/2\) and \(v(\{i,j\})=1/4\). The even clock gives \(v(\{1,2,3\})=1/4\) and zero probability of a first hit in window 3. The odd clock gives \(v(\{1,2,3\})=0\) and a probability of \(1/4\) for the first hit in window 3. Tests in the independent-probe route restricted to one or two windows see identical distributions, even if the hit indicators within the tested windows are read directly. This restriction excludes indirect information that detector memory could transmit from the other windows in a different apparatus. A path population result alone is also unchanged by a path projection when the subsequent dynamics are diagonal in that basis. The three-probe phase product separates the clocks.

This construction is optimal for the missing statistic in its exact setting. If two clock laws have the same avoidance probabilities on all proper subsets, their difference at hit set \(S\) is \((-1)^{|S|}\) times the difference in \(v([m])\), by the inversion above. Its total variation is \(2^{m-1}|\Delta v([m])|\), at most one. Uniform parity clocks attain the maximum possible deadline-survival difference \(2^{1-m}\). Equivalently each pair of clocks with matching proper-subset data differs only along one signed direction. This is a finite interventional identifiability result, conditional on the same schedule law in each test. It does not assume a collapse occurrence probability has been measured directly.

## 3. Check a correlated schedule even when the ordinary detector is unknown

Write \(W\) for the measured deterministic process operator, in the quantum comb convention with the laboratory's returned wires as inputs. Separately on every returned wire introduce the commuting linear projections \(\Delta_i\) and \(I-\Delta_i\). The index \(A\) refers to the component \(W_A\) obtained by applying \(I-\Delta_i\) on wires in \(A\) and \(\Delta_i\) on the rest. For an underlying ordinary process \(W_0\), precomposing with the proposed schedule gives \(W_A=v(A)(W_0)_A\). It follows that, if every \(v(A)>0\), there is exactly one possible underlying process for that proposed schedule:

\[
W_0=\sum_{A\subseteq[m]}\frac{W_A}{v(A)}.
\]

The inverse preserves all deterministic comb normalizations. Each product of pinches on the returned wires preserves them by locality, trace preservation and unitality. Expanding the inverse as a linear combination of these products yields coefficients summing to one, since the fully pinched component is fixed by \(v(\varnothing)=1\). Positivity of the reconstructed \(W_0\) is thus necessary and sufficient. If a factor \(v(A)\) is zero, the corresponding observed component must be zero. Its underlying component is then unknown and fixed-schedule feasibility is a semidefinite constraint on \(W_0\). This test applies to a specified joint schedule, regardless of its memory correlations. [Causal normalization of quantum combs](https://arxiv.org/abs/0904.4483).

For example a detector accepts and stores two probe wires, then returns a binary event from effects \((I\pm H)/2\) with measured \(H=0.1X_1+0.1X_2+0.3X_1X_2\). For a proposed clock with \(v_1,v_2,v_{12}\), positivity after removal requires

\[
0.1/v_1+0.1/v_2+0.3/v_{12}\le1.
\]

This condition is exact because the three terms commute and have a common eigenstate of maximum eigenvalue. Given independently calibrated \(v_1=v_2=0.60\), the compatible \(v_{12}\) must be at least 0.45. The usual probability constraints also require \(v_{12}\le0.60\) and \(v_{12}\ge0.20\). An independent clock would give 0.36 and is excluded by positivity in this synthetic example. A correlated clock with \(v_{12}=0.45\), first-only and second-only probabilities both 0.15, and both-hit probability 0.25, is attainable. With two probes a matched random simultaneous \(Z_1Z_2\) phase in 20% of trials would instead give \(v_1=v_2=0.60\), \(v_{12}=1\). That is a valid quantum noise source but violates the clock's probability inequality \(v_{12}\le v_i\) in the ideal calibrated route. A phase product can therefore rule out some proposed projection schedules even when the single-window contrasts agree.

## 4. Refining the windows can recover event times under a finite-rate assumption

In a continuum version consider all the dyadic partitions of a fixed time interval. The inferred cell occupancies must be mutually consistent across refinements. In particular a parent cell's hit flag equals the logical OR of its two children's flags, with the entire joint law transformed accordingly. Compatible finite-level laws can be coupled into one probability space by the extension theorem for consistent finite distributions. An independently calibrated bound such as \(\Pr(\text{hit in }I)\le K|I|\), for some finite \(K\) and all dyadic cells \(I\), suffices for an almost surely finite set of resolved event times. The number of occupied cells grows monotonically under refinement and has expectation at most \(KT\) for duration \(T\), hence has a finite limit almost surely. Each surviving nested chain of occupied cells then converges to a time. An endpoint cannot acquire spurious weight from a chain approaching it from outside its half-open cell, since the probability of a hit among the adjacent shrinking cells tends to zero. There are only countably many dyadic endpoints. Occupancies determine the distinct hit times but cannot count simultaneous multiplicities.

This recovers a point process only after imposing consistency across changes of temporal interrogation and sufficient regularity. Without the former, probability laws measured at different resolutions need not describe the same clock. Without finite-rate control, the refinement need not have a locally finite limit. The construction supplies neither a physical selection dynamics nor a limit of actual quantum configurations.

## 5. A clock of phase disturbances gives the same complete process

For two paths, on each scheduled window replace the unread projection by an independent fair choice of identity or a \(Z\) phase operation. On states entangled with any memory the local CP maps are exactly equal:

\[
\sum_j(P_j\otimes I)\rho(P_j\otimes I)
=\tfrac12[\rho+(Z\otimes I)\rho(Z\otimes I)].
\]

Conditioned on any particular schedule, every CP operation in the sequence is unchanged. Therefore all multitime probabilities agree, including adaptive controls, postselected intermediate outcomes and experiments with a reference. Averaging over a correlated schedule leaves the equality intact. With a locally finite refined schedule one can also assign an independent phase coin at each distinct time. The result identifies an equivalence of two physical process descriptions within the stated access. It does not assert an equivalence once new record channels are accessible.

Reporting only which windows were active still fails to distinguish the two controls. Reporting *which path* was selected adds a different operation. In a standard coherent realization, a two-state marker bit copies the path at an active window. Reading it in its path basis supplies a path report, while reading it in a complementary basis supplies the random phase bit and allows feedback correction. These are alternative physical instruments on the same marker. If the proposed law asserts a stable earlier path record that survives a setting choice or coherent inverse, its reading and preservation have to be independently calibrated. [Quantum erasure and reversal of dephasing](https://arxiv.org/abs/quant-ph/0504195), [Context-compatible earlier records](realized-event-marker-contexts.md), [Spacelike record audit](steered-early-record-readout.md).

The interruption test determines which correlated disturbances can fit the detector and how much their first-hit times could differ. What would make one path actual is additional structure to specify and test. The peer [realized-event handoff follow-up](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/2313ee9beb/research/2026-12-11-gravitational-selector/event-extension.md) addresses a different condition, whether an earlier label permits a single ordinary conditional state across multiple readout settings.

Run the [checker](selection_schedule_check.py) with Python and NumPy. It verifies the incidence inversion and parity examples, checks clock removal in a two-window circuit, and compares the two processes in a synthetic circuit with memory coupling and an intermediate selected outcome. No experimental data for this particular multi-window test were used.
