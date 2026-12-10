# How much fresh energy does a clean continuous click require?

**Result.** For an energy-conserving qubit detector that uses and discards fresh coherent references, the silent coherence cost has a sharp high-supply scaling. At exact click rate \(\gamma\) and incoming mean reference energy \(\Delta F\) per unit time, the silent decay rate is at least \(\gamma^3/(4F^2)\). A sequence of flat success profiles attains that leading coefficient as \(F/\gamma\) grows. There is also an exact minimum supply \(F=3\gamma/2\) for any repeatable click at the chosen rate. At that minimum the silent decay rate is \(\gamma/4\).

## 1. A stronger bound for one energy-conserving trial

Use the [repeatable weak-click detector](continuous-click-reference-budget.md), a qubit of gap \(\Delta\), and an initially pure coherent reference on the nonnegative ladder of energies \(n\Delta\). The detector measures the \(X\) basis, preserves the reported source state on accepted trials, and conserves total additive energy. The inconclusive flag preserves the populations of the qubit's two energy eigenstates. Let \(P>0\) be success probability and \(p_n\) the input populations of the reference, with \(\mu=\sum n p_n\). Let \(q_n\) be the unnormalized successful total-energy distribution, which is identical for the two energy inputs. It is supported at \(n\ge1\), has mass \(P\), and for repeatable success \(q_n=(s_n+s_{n-1})/2\) for rest weights supported at energies \(n\ge1\).

The two unnormalized failure densities after accounting for the energy of the source are \(p_n-q_n\) and \(p_n-q_{n+1}\). Write \(Q=\sum n q_n\), set \(y_n=p_n-(q_n+q_{n+1})/2\), and \(\delta_n=q_n-q_{n+1}\). Feasibility gives \(y_n\ge|\delta_n|/2\). By the root overlap of the failure densities, the coherence \(V_{\rm f}\) common to that flag obeys
\[
 (1-P)(1-V_{\rm f})\ \ge\
 \sum_n \left(y_n-\sqrt{y_n^2-\delta_n^2/4}\right)
 \ \ge\ \tfrac18\sum_{n\ge1}\frac{\delta_n^2}{y_n}.
\tag{1}
\]
Zero terms with \(y_n=0\) contribute zero. This uses the exact overlap from the energy-resolved rest, and the elementary concavity bound on the square root. Only the last inequality drops the nonnegative loss at \(n=0\).

The stronger estimate comes from weighting the variation by the square root of the energy:
\[
 W=\sum_{n\ge1}\sqrt n|\delta_n|,\qquad
 W\ \ge\ \frac{P^{3/2}}{\sqrt{\,2Q-P\,}} .
\tag{2}
\]
For each level \(u>0\), let \(k(u)\) be the number of occupied sites in the superlevel set \(\{n:q_n>u\}\). Such a level set has a last occupied site of index at least \(k(u)\), so its weighted variation is at least \(\sqrt{k(u)}\). Its sum of indices is at least \(k(u)(k(u)+1)/2\). Integrating levels therefore gives \(W\ge\int\sqrt{k}\), \(\int k=P\), and \(\int k^2\le2Q-P\). Hölder gives \(P\le(\int\sqrt{k})^{2/3}(\int k^2)^{1/3}\), yielding (2). All sums extend to finite-mean references by nonnegative convergence.

Now apply Cauchy–Schwarz to \(W\) using the weights \(n y_n\), whose sum is \(\mu-Q+P/2\). Let \(z=Q-P/2\). Equations (1)–(2) yield the dimension-independent bound
\[
 (1-P)(1-V_{\rm f}) \ \ge\
 \frac{P^3}{16z(\mu-z)}
 \ \ge\ \frac{P^3}{4\mu^2}.
\tag{3}
\]
In the last step \(z(\mu-z)\le\mu^2/4\). For a nonzero success profile the denominator is positive. The result improves the earlier inverse-cube estimate while keeping the same population-preserving failure calibration. It concerns incoming mean excitation over the reference ground, not heat exchanged in the event. Energy limitations on measurement generally have a broader literature. [Navascués and Popescu on energy and achievable measurements](https://arxiv.org/abs/1211.2101).

## 2. Pass to a fixed gross energy supply

For repeated independent conserving trials with exact click probabilities \(P_i\) and incoming mean excitations \(\mu_i\), multiply the coherence factors on the all-silent branch. Hölder's inequality gives
\[
 V_{\rm silent}^{\rm total}\le
    \exp\!\left[-\frac{(\sum_i P_i)^3}{4(\sum_i\mu_i)^2}\right].
\tag{4}
\]
It suffices to apply (3), drop the factor \(1-P_i\) from its denominator, then use \((\sum P_i)^3\le(\sum P_i^3/\mu_i^2)(\sum\mu_i)^2\). With constant hazard \(\gamma\) and mean incoming flux \(F\) measured in energy quanta per unit time, the bound reads \(V_{\rm silent}^{\rm total}(T)\le e^{-\gamma^3T/(4F^2)}\). This remains true if the gross supply is spread unevenly across scheduled weak trials. It uses fresh independent preparations and discards the rest after each failure; coherent recovery using previously spent references is a distinct resource model. If the failure can move populations between energies, the energy-population test detects another form of disturbance and the simple population-preserving coherence model no longer applies.

For a fixed finite ladder, there is also an exact convex program for the limiting rate. Write \(P=\gamma dt\), \(p_n=r_n dt\) for \(n\ge1\), \(p_0=1-dt\sum_{n\ge1}r_n\), and \(q_n=w_n dt\). The feasible set has
\[
 w_n=(t_n+t_{n-1})/2,\quad t_n\ge0,\quad \sum_n t_n=\gamma,\quad
 r_n\ge\max(w_n,w_{n+1}),\quad \sum_{n\ge1}n r_n\le F ,
\tag{5}
\]
with the retained rest rates \(t_n\) supported at the allowed energies \(1,\ldots,d-2\) for a \(d\)-level input. Its smallest possible silent decay is the minimum of
\[
 \kappa=\frac12\sum_{n\ge1}
        \left(\sqrt{r_n-w_n}-\sqrt{r_n-w_{n+1}}\right)^2 .
\tag{6}
\]
This is exactly the leading failure overlap loss with the optimal energy-preserving rest amplitudes. The ground-state term in that loss is \(O(dt^2)\) for fixed finite \(F\); all positive-energy terms scale linearly with \(dt\). Since their common support is finite, bounded rate sequences have convergent subsequences within the feasible set, and every feasible rate profile gives an explicit trial family for sufficiently small \(dt\). The objective is convex because the geometric mean of two nonnegative affine quantities is concave. Second-order cone constraints can implement it without selecting an assumed shape of the output distribution.

The minimum feasible flux is \(3\gamma/2\), because \(\sum n r_n\ge\sum n w_n=\sum (n+1/2)t_n\ge3\gamma/2\). At equality all rest weight lies at energy one, \(w_1=w_2=\gamma/2\) and \(r_1=r_2=\gamma/2\), with other entries zero. Equation (6) gives \(\kappa=\gamma/4\). This is the exact lower-flux endpoint for any width supporting three levels.

[The energy-exchange extension](silent-energy-exchange-recovery.md) removes the requirement of population preservation for the inverse-square scaling and uses recoverable source–reference entanglement as the witness. Its general bound has a separate coefficient.

## 3. A construction matches the upper-supply constant

Use even \(L\) at least two, retain equal rest rates on odd sites \(1,3,\ldots,L-1\), and obtain a flat success profile \(w_n=\gamma/L\) for \(n=1,\ldots,L\). Choose \(r_n=\gamma/L\) on \(1,\ldots,L-1\) and spend the remaining flux on
\[
 r_L=\frac{F-\gamma(L-1)/2}{L}.
\]
This is feasible if \(F\ge\gamma(L+1)/2\). Only the last positive-energy site contributes to (6), with \(\kappa_{\rm flat}=(\sqrt{r_L}-\sqrt{r_L-\gamma/L})^2/2\). As \(F/\gamma\to\infty\), choose even \(L=F/\gamma+O(1)\). Then \(r_L\to\gamma/2\) at fixed \(\gamma\) and
\[
 \kappa_{\rm flat}\sim\frac{\gamma^3}{4F^2}.
\tag{7}
\]
Thus (3) is sharp at leading order when the width can grow with the supply. The coefficient does not depend on attributing a universal heat rate to the detector. The construction calibrates an energy-conserving processing of a coherent reference stream.

At constant rates the altered preparation-label probability is a measurable consequence. If the source was initially \(X=+1\), the first exact click gives the opposite label with probability \(\kappa/[2(\gamma+\kappa)]\) when the only silent dynamics is this energy dephasing. This follows by integrating \(\gamma e^{-\gamma t}(1-e^{-\kappa t})/2\) over time. At the minimum reference flux it equals \(10\%\). More generally a target of at most \(1\%\) preparation-label error requires \(F/\gamma\ge3.5\) by the bound, though finite width can make the actual requirement higher. The lab discriminator is the simultaneous change of the silent Ramsey echo and the click labels under independently calibrated reference supply. These results constrain a reference-powered first-click mechanism. They do not establish a universal source for this coherent resource or explain the actuality of a registered result.

Run [the numerical check](sharp_reference_flux_check.py) with Python, NumPy, CVXPY, and Clarabel. It verifies 527 cases for weighted variation, the convex rate problem, and the attaining high-flux scaling.
