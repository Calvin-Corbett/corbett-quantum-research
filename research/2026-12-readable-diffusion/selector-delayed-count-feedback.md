# Continuum feedback from a delayed outgoing count record

A stationary outgoing detector can drive quantum operations on the source while its count record approaches continuous time. For bounded count rates and bounded internal evolution between events, a physical readout delay $d$ changes the joint timed record and final source state by $O_T(h+d)$, where $h$ is the emission-bin width. The feedback operation at each count can be an arbitrary quantum instrument and can depend measurably on the reported time and all earlier outcomes. The comparison uses the same calibrated clock in both processes.

This extends the [repeated outgoing count detector](selector-repeated-outgoing-counts.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Standard continuous quantum measurement feedback is treated by [Wiseman](https://doi.org/10.1103/PhysRevA.49.2133), [Bouten and van Handel](https://arxiv.org/abs/math-ph/0511021) and [Pellegrini](https://arxiv.org/abs/0803.2643). Here the delay is imposed by a propagating output and stationary detector. The estimate compares the full feedback transcript and conditional quantum state, and keeps the semibounded field approximation from the physical count source.

## 1. The feedback interface and the instantaneous comparison

Let $\gamma$ be the history of reported times, count channels and feedback results. Between counts, use fixed coefficients $H_\gamma=H_\gamma^\dagger$ and $L_{a,\gamma}$ chosen from that history. The system is finite dimensional and can include retained memory. Assume uniform bounds on $\|H_\gamma\|$ and $\|C_\gamma\|$, where $C_\gamma=\sum_aL_{a,\gamma}^\dagger L_{a,\gamma}$. At a count of channel $a$ and reported time $u$, apply a finite-outcome quantum instrument $\{\mathcal F^b_{\gamma,a,u}\}_b$ on the system. The sum over $b$ is trace preserving. The outcome $b$ and the count update the history, which chooses the next coefficients. Matrix entries of these choices and the instrument can be measurable functions of the complete history. No modulus of continuity in $u$ is imposed. The experiment may carry an untouched reference.

The target process executes $\mathcal F$ at the continuous count time. Write $J_{a,\gamma}(\rho)=L_{a,\gamma}\rho L_{a,\gamma}^\dagger$ and $\mathcal W_{\gamma,s}$ for conjugation by $W_{\gamma,s}=\exp[s(-iH_\gamma-C_\gamma/2)]$. Given a history at the beginning of a cell, the no-count operation is $\mathcal W_{\gamma,h}$. For exactly one count of channel $a$ at elapsed time $r$, $0<r<h$, with result $b$, the operation density in $dr$ is
$$
\mathcal W_{\gamma',h-r}\circ\mathcal F^b_{\gamma,a,u}
       \circ J_{a,\gamma}\circ\mathcal W_{\gamma,r}.
\tag{1}
$$
Here $u$ is the corresponding absolute time and $\gamma'$ includes this count and result. The probability of two or more counts is $O(h^2)$ by the bounded intensity, even if a count changes the coefficients.

For comparison use the finite outgoing source of the preceding note, with those same current coefficients. A cell produces a vacuum operation $\mathcal M_{0,\gamma}=\mathcal W_{\gamma,h}+O(h^2)$ and single-count operations $\mathcal M_{a,\gamma}=hJ_{a,\gamma}+O(h^2)$ in the completely bounded trace norm. A provisional analysis protocol reads its number outcomes at the end of the emission cell, assigns a uniform timestamp $u$ within the nominal cell when a single count occurs, and executes $\mathcal F$ before the next cell. The uniform timestamp uses the known clock calibration. The operation density is then $h^{-1}\mathcal F^b_{\gamma,a,u}\circ\mathcal M_{a,\gamma}$. Comparing it to (1) costs $O(h)$ per unit time, uniformly in $u$, since each no-count propagator of duration at most $h$ differs from identity by $O(h)$. The bound on the sum over $b$ follows from trace-norm contraction of the full feedback instrument. Both calculations use the same $u$ inside $\mathcal F$, so time irregularity of that map causes no rounding error. Integrating the densities, including the no-count and multiple-count terms, gives a one-cell joint trace error $O(h^2)$.

Composing after each common classical history, with the subsequent conditional protocol a trace-norm contraction, gives $O_T(h)$ for the full record and final system state. This comparison is uniform over the feedback policies just described. It concerns the calibrated count times, channels and feedback outcomes, together with the terminal state. The laboratory execution time of the feedback gate is a separate physical variable.

## 2. The outgoing detector releases the result later

In the actual outgoing apparatus the number result for a cell is available $q$ cells after the emission cell closes, with $q=2$ for the stated detector placement. The corresponding delayed protocol draws the calibrated timestamp and executes the feedback only when the detector result arrives. Previously issued outcomes are visible; unresolved outcomes do not control the source. For the bound write $d=qh$ and allow $q$ to vary with $h$. Lab bins and timestamp labels are related by the known flight offset. At the end of the source horizon the readout can be completed with the emission drive off.

One can analyze this protocol in the two-sided chiral model by placing a virtual occupation read at each emission-cell end. The old packet has left the source slot, and later source pulses use orthogonal fresh packets. The detector and the virtual occupation read are diagonal in the relevant packet occupations because the entire packet traverses the detector plateau. Carrying these occupation labels in the calculation leaves the original delayed experiment unchanged and does not make the labels available to its controller. A parity meter suffices up to the $O_T(h)$ probability of any multiply occupied cell. A number meter with a logarithmic wrap cutoff gives the same order of alias error.

Consider a nonzero label whose feedback is pending. The expected number of nonzero cells is bounded by $C T$. Conditional on any prefix, the probability of a new count in a specified later cell is at most $C h$, since that cell couples to a fresh vacuum mode and uses bounded coefficients. Hence the probability of ever finding another count in the $q$ cells following a still-unresolved count is at most $C_T qh$. Multiple counts in a cell or an unfinished window at the right endpoint have total weight at most $C_T(h+d)$. In the proof, include these outcomes in an exceptional record with their original full trace weights. This exclusion is a comparison of the two laws, and makes no change to the physical source or feedback policy.

On the remaining histories an event starts a block containing that cell and then $q$ no-count cells. Both comparison protocols have the same history up to the event cell. Given $u,a$ and the incoming post-count state, their conditional maps across the next $q$ cells, including the feedback result, are
$$
\begin{aligned}
\text{End-of-cell feedback}\quad&
  \{\mathcal M_{0,\gamma'}^{\,q}\circ\mathcal F^b_{\gamma,a,u}\}_b,\\
\text{Delayed feedback}\quad&
  \{\mathcal F^b_{\gamma,a,u}\circ\mathcal M_{0,\gamma}^{\,q}\}_b .
\end{aligned}
\tag{2}
$$
For $qh$ small, the $q$ no-count maps differ from identity by $O(qh)$ in completely bounded trace norm. Both joint maps in (2) therefore differ from the feedback instrument alone by $O(d)$, including the whole distribution of $b$. This compares two trace-decreasing blocks on the same subnormalized event state, without normalizing the surviving no-count branches.

The remaining non-event cells are identical, and the accepted blocks resume both protocols at the same grid time with the same reported history on each common branch. Telescope over these nonoverlapping blocks. The sum of the incoming event weights is bounded by the expected number of events. Exceptional histories contribute their trace weight. Thus the delayed protocol differs from the analysis protocol by $O_T(h+d)$. With §1 this proves the same error relative to the instantaneous continuum count law, jointly with the final state. A terminal wait to finish the already-issued registers and their feedback changes the estimate only by the stated endpoint term. The bounded rate is the condition that stops discrete waiting windows from changing a finite fraction of all feedback histories.

A feedback CPTP map can also be applied over a finite part of the source-only portion of the cell after the record is released. Its finite-dimensional unitary dilation has a self-adjoint logarithm of norm at most $\pi$, so an interval proportional to $h$ suffices at peak norm of order $h^{-1}$. The outcome can choose the next source-only operation within that reserved part of the cell before the emission pulse begins. These source-only controls leave the spatial band comparison below intact. The readout of a closed record and the classical control choice are ideal operations in this model.

## 3. Feedback with a semibounded propagating field

Use the semibounded energy band and projected spatial couplings of the repeated-emission construction, with $w$ a fixed small multiple of $h$, $K=h^{-1-\nu}$ for $\nu>0$, and a fixed horizon. To use that estimate with feedback, archive every official read and every feedback outcome in an orthogonal classical register. Uniform random timestamp seeds can be specified independently in advance, used only when a count is released, and integrated over afterward. For fixed seeds the source coupling is a direct sum of the bounded $L_{a,\gamma}$ over record histories. The classical read and feedback steps have a common Stinespring description on the system, meters and archive, which commutes with the band projection on the field. All history norms below can be summed on this enlarged Hilbert space.

The unprojected source always uses a fresh spatial mode and still obeys its uniform exponential moment bound. Closed register readout is an occupation test on the completed modes. Its action and the subsequent feedback preserve the span of the smooth outgoing packets in every branch. Partially rotated registers still contribute the pointwise transport rotation of the stationary detector. Derivatives in one photon coordinate cost $O_m(h^{-m}+w^{-m})$ uniformly in a branch, because completed occupation control never changes a packet's spatial shape. Archive orthogonality sums the squared derivative bounds. This recovers the number-weighted off-band estimate $C_{p,m,T}(K w)^{-m}$ for the whole protocol, with constants independent of the feedback choices and seeds.

Between register reads, the Duhamel comparison between the projected ideal state and the band state has source and detector defects bounded respectively by $C h^{-1/2}$ and $Cw^{-1}$ times the corresponding number-weighted band tail. At each read and feedback step, use the same operation on both sides. In the Stinespring description this operation commutes with the band projection, and is isometric. In the joint output description it is trace-norm contractive. Hence no factor proportional to the number of record reads appears in the vector-error sum. The total additional error is
$$
O_{m,T}\!\left[(1+h^{-1/2}+w^{-1})(K w)^{-m}\right].
\tag{3}
$$
Taking $m\nu\ge2$ makes (3) $O_T(h)$. This argument permits arbitrary controls from earlier *released* histories, with the uniform bounds above. It requires neither a hard photon-number cutoff nor access to an in-flight path. The archived copy of a released label commutes with all later uses of that label as a classical control. Thus copying the feedback input is passive when the official feedback policy is held fixed.

## 4. Two limits the theorem distinguishes

**Late switch-off has a first-order cost.** Consider a scalar Poisson source of rate $\lambda$, with a controller that turns off emission upon its first count report. An instantaneous controller produces at most one count. Under a fixed positive feedback delay $d\le T$, the probability of two or more counts by $T$ is
$$
\int_0^T \lambda e^{-\lambda u}
     (1-e^{-\lambda\min(d,T-u)})\,du
 =1-e^{-\lambda d}-\lambda d\,e^{-\lambda T}.
\tag{4}
$$
This is $\lambda(1-e^{-\lambda T})d+O(d^2)$ at fixed $\lambda$ and witnesses a linear lower bound on joint record distance. For a family with $\lambda d$ fixed and $\lambda T$ growing, the gap stays finite. The uniform rate bound in the convergence theorem has an observable role.

**A calibrated report is different from a verified raw timestamp.** Choose symmetric outgoing packets and an untouched auxiliary qubit initialized to zero. The target feedback flips this qubit if the first detected photon crossed in the first half of its true bin. For the scalar source, on a first occupied bin with exactly one photon, the half-bin bit is fair and the source and released bin register carry no information about it. A controller receiving only the bin has mismatch probability at least $1/2$ conditional on this event, even with arbitrary private randomness. First occupied bins with multiple photons have total probability $O_T(h)$. A downstream position test of the actual half-bin label together with the auxiliary qubit therefore witnesses a limiting gap of at least $(1-e^{-\lambda T})/2$. This example uses the original within-bin tag in the joint test. Using the calibrated timestamp as the feedback input in both processes, as in §1, gives a different prescribed comparison.

The physical premise for immediate-feedback statistics is therefore release of the record at the granularity used by the controller, on a timescale short compared with the inverse allowed count rate. Passive copying of a coarse record alone supplies no within-bin timing information.

## 5. Independent checks

For the switch-off control I computed the output of scalar coherent source cells with mean count $1.3h$ and a two-cell feedback delay. Through $T=1$, the probabilities of any additional count at $h=1/16,1/64,1/256,1/512$ were $0.128840,0.035700,0.009157,0.004598$. This includes multiple counts inside the first occupied cell and all counts in its two-cell waiting window.

For a state-changing control I used an initially excited two-level emitter with $L=\sqrt{1.6}\,|g\rangle\langle e|$ and a feedback gate that swaps the ground and excited states after every count. Immediate feedback gives a Poisson process and returns the emitter to the excited state. In the discrete experiment the one-cell emission probability from the excited state was $\sin^2(\sqrt{1.6h})$, and two ground-state cells followed each emission before the reset. A direct recurrence for the counts and final emitter state gave total-variation distances for their joint law of $0.199909,0.056586,0.014646,0.007367$ at the same four spacings. This is a separate control that loses counts during the wait. The two examples test distinct effects of the latency and both resolve the linear scale.
