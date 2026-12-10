# Can a finite energy reference support a continuous first click?

**Result.** A stream of weak energy-conserving detector trials can approach a continuous Born-distributed first click with negligible disturbance during silence. This construction uses successively fresh coherent energy references. With a bounded total supply of fresh reference energy, an energy-population-preserving failure branch instead has a positive coherence cost. Reusing one finite reference gives a separate upper bound on the entire sequence's probability of an exact repeatable result.

## 1. The best silent trial with a specified chance of an exact click

Use one qubit with energy eigenstates \(\lvert0\rangle,\lvert1\rangle\) and gap \(\Delta\). The two reported outcomes are its \(\lvert\pm_X\rangle\) states. Require energy conservation, a readout flag invariant under energy translations, a coherent ladder of width \(d\ge3\), and exact repeatability on the success flags. The failed output must preserve each energy eigenstate's population. Work in the calibrated interaction frame so free energy evolution has been accounted for. The [previous finite-ladder result](energy-conserving-repeatable-selection.md) optimizes success and excludes an exactly neutral failure for positive click probability. Here the objective is the maximum coherence on that failure flag at a fixed success probability \(P\).

Let \(p_n\) be the ladder input energy populations and let \(q_m\) be the **unnormalized** successful distribution of total energy for either pinned energy input of the source. The two distributions coincide since either input has equal modulus of amplitude for both declared outcomes. Then \(\sum_m q_m=P\) and \(q_m=0\) outside \(1,\ldots,d-1\). For repeatability, \(q\) is a convolution of the retained rest population \(s\), supported in \(1,\ldots,d-2\), with \((1/2,1/2)\), so its odd and even masses are both \(P/2\). In the failure branch the two input energy states leave unnormalized rest energy populations \(p_n-q_n\) and \(p_n-q_{n+1}\). Their normalized root overlap bounds the failure coherence:
\[
 V_{\rm f}\le
  \frac{\sum_n\sqrt{(p_n-q_n)(p_n-q_{n+1})}}{1-P} .
\tag{1}
\]
This bound is attainable for any compatible \(p,q\). In each total-energy sector, map the success amplitudes as in the finite-ladder construction, with separate flags for the two labels. In the complement, use failure amplitudes \(\sqrt{p_n-q_n}\) and \(\sqrt{p_n-q_{n+1}}\) in the original source energy states with aligned rest states at each available energy. The success Gram matrix and failure Gram matrix add up to the input Gram matrix in each block, giving an exact energy-preserving isometry with stationary extra flags. Distinct energy levels of the rest need never be explicitly read.

Let \(d_0\) be the largest odd integer at most \(d\), and \(L=d_0-1\). Since the two parity classes of \(q\) each carry half of its weight, \(\max_m q_m\ge P/L\). The total variation of the two normalized failure populations is at least \(\max_m q_m/(1-P)\), using the sum of absolute steps from zero to the peak and back to zero. The usual root-overlap bound in terms of total variation then gives
\[
 V_{\rm f}^{\max}(P)=
     \sqrt{1-\left(\frac{P}{L(1-P)}\right)^2},
 \qquad 0\le P\le \frac{L}{L+1}.
\tag{2}
\]
For equality take \(q_m=P/L\) for \(m=1,\ldots,L\), realized by equal retained rest weights on the alternating levels \(1,3,\ldots,L-1\). Set the interior \(p_n=P/L\), and set the two end populations equal to \([1-(L-1)P/L]/2\); unused higher levels have zero population. The conditional failure densities then live on the two ends only and exchange their masses between the two energy inputs. This saturates the root-overlap inequality. At maximum success \(L/(L+1)\), the two rest end states are disjoint and the failed source coherence is zero.

## 2. An explicit Poisson limit with abundant fresh references

Set \(P=\gamma\,dt\) in the attaining construction, use a fresh independently prepared reference for each trial, and stop on the first exact label. The two success maps are \(P\,P_\pm\rho P_\pm\) with \(P_\pm=\lvert\pm_X\rangle\langle\pm_X\rvert\). Their total acceptance probability is \(P\) for any source state. Conditioned on no label, the energy populations are preserved and their off-diagonal is multiplied by (2). Thus
\[
 \Pr(\text{no label by }T)=(1-P)^{T/dt}\longrightarrow e^{-\gamma T},
 \qquad V_{\rm f}^{\,T/dt}\longrightarrow1 .
\tag{3}
\]
The second limit uses \(1-V_{\rm f}=P^2/(2L^2)+O(P^3)\). At leading order the no-event update is a scalar, and for a stationary input in the specified frame the first exact label is Born distributed. This gives an explicit conserving **discrete** family approaching a continuous first-click instrument. Continuous limits of repeated fresh interactions are established; here the relevant limit uses an exact repeatable label from each collision. [Attal and Pautrat on repeated interactions](https://arxiv.org/abs/math-ph/0311002).

The references in this attaining family have symmetric populations of mean energy \(L\Delta/2\) per incoming packet. The supplied mean reference energy per unit time therefore diverges as \(dt\) goes to zero in this particular construction. They transfer phase coherence as well as arriving with energy. The statement concerns the gross incoming reference energy before recycling. It is not a bound on net work or heat. This limit neither assumes nor demonstrates that an isolated physical detector has access to such a stream.

## 3. Bounded gross reference energy leaves silent dephasing

A bound independent of the ladder width follows for fresh pure references with mean excitation \(\mu=\sum_n n p_n\), under the same calibrated failure condition. The squared Hellinger difference for the two unnormalized failure densities gives
\[
 1-V_{\rm f}\ge
 \frac{1}{8(1-P)}\sum_n\frac{(q_n-q_{n+1})^2}{p_n}.
\tag{4}
\]
Indeed, \((\sqrt{p_n-q_n}+\sqrt{p_n-q_{n+1}})^2\le4p_n\). Terms with \(p_n=0\) have zero numerator and contribute zero. The variation over \(n\ge1\) is at least \(M=\max q_n\), since the profile eventually falls to zero. Cauchy–Schwarz and \(\sum_{n\ge1}p_n\le\mu\) then lower bound the sum in (4) by \(M^2/\mu\).

The pinned ground-state energy input also gives \(q_n\le p_n\), hence \(\sum_n n q_n\le\mu\). Interpret \(q_n\) as a constant density on the unit interval \([n-1,n]\) for \(n\ge1\). At fixed area \(P\) and height cap \(M\), its first moment is minimized by filling from zero at height \(M\), giving \(P^2/(2M)\). Thus \(\mu-P/2\ge P^2/(2M)\), and (4) implies
\[
 1-V_{\rm f}\ge
 \frac{P^4}{8(1-P)\mu(2\mu-P)^2}
 \ge\frac{P^4}{32\mu^3}.
\tag{5}
\]
For a sequence of fresh references with fixed scheduled calibrations and discarded rest systems, iterating population-preserving failure maps multiplies their energy coherences. If the cumulative incoming mean excitation is \(B=\sum_i\mu_i\), Hölder's inequality gives
\[
 V_{\rm silent}^{\rm total}\le
       \exp\!\left[-\frac{(\sum_i P_i)^4}{32B^3}\right] .
\tag{6}
\]
A constant-hazard limit with \(P_i=\gamma\,dt\) and fixed total incoming budget \(B\) during time \(T\) cannot have exactly neutral silence within this class. This result does not cover restoring coherence with access to old references, extra phase drives, or protocols that deliberately change source energy populations. Population changes are separately measurable as backaction.

For a concrete bounded-supply limit with three levels, set \(P=\gamma dt\), \(q_1=q_2=P/2\), and choose
\[
 (p_0,p_1,p_2)=(1-(\gamma/2+f)dt,\ \gamma dt/2,\ fdt),\quad f\ge\gamma/2.
\]
This is an admissible pure reference with mean excitation flux \(\gamma/2+2f\). Direct expansion of the attainable overlap (1) gives \(V_{\rm f}=1-\kappa dt+O(dt^2)\), where
\[
 \kappa=f-\gamma/4-\sqrt{f(f-\gamma/2)}>0 .
\]
The first-click waiting law remains exponential, but the silent source loses energy coherence at rate \(\kappa\). On an initial \(X=+1\) eigenstate with no other evolution, its eventual exact click gives the original label with probability \(\frac12(1+\gamma/(\gamma+\kappa))\). Each accepted operation still measures the state at the time of the click. At \(f=\gamma/2\), the earlier silence changes the eventual original-label probability to \(90\%\). This separates a Born law at the event from the stronger requirement of a Born law for the original preparation.

The [sharp reference-flux calculation](sharp-reference-energy-flux.md) strengthens (5)–(6) to inverse-square scaling and supplies an attaining high-flux family.

## 4. A reused clock is constrained by the whole experiment

If a detector reuses only one finite \(d\)-level reference, collect all its time-resolved exact repeatable outputs up to a deadline into two final accepted flags. Any sequence of invariant operations and stationary fresh apparatus is still an energy-conserving flagged instrument with the same initial coherent reference. Its total success cannot exceed \(1-1/d_0\) by the finite-reference bound. Thus reproducing exact labels with the entire distribution \(1-e^{-\gamma T}\) under such a resource cap would require \(T\le\log(d_0)/\gamma\). This argument permits arbitrary coherent recovery using the original reference between trials but no extra coherence resource from outside the model. A fresh clock, or an external drive hidden in the reset, changes the resource. [Lostaglio and Müller on limits to broadcasting reference-frame coherence](https://doi.org/10.1103/PhysRevLett.123.020403).

A laboratory test can vary the weak click probability and the incoming coherent reference supply, then compare survival, the label distribution, and energy-basis Ramsey interference conditioned on silence. The conserving construction makes specific time and coherence predictions. It requires a physical reference resource and registered readout, and leaves the source of a universal single-outcome event unresolved.

Run [the numerical check](continuous_click_reference_check.py) with Python and NumPy. It verifies 429 cases for the exact silence tradeoff, finite-energy bound, and the weak-trial limits.
