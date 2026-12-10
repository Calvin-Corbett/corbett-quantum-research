# Can a positive click certify interference between two measurement orders?

**Result.** A click in the minus port of a coherently controlled sequence of two qubit measurements can herald an exact unitary on an unknown source, even when each measurement in an ordinary fixed order is projective. The qubit information travels through the combined source and order control. A physical record distinguishing which order occurred degrades this heralded gate. Below is a sharp acceptance-versus-Bell-fidelity curve for two unbiased binary Lüders measurements with partially distinguishable orders. It shows how to tune the axes and choose which pairs of local outcomes to keep. The curve is attained with projective measurements and a specified acceptance rule.

The [silent-order experiment](silent-filter-rotation.md) used separate, reversed lists of filters. Here a control coherently routes the two orders, and a positive readout of the control heralds the accepted state. Optical switches have measured commutators of unitary gates and have implemented measurement operations within a coherent control of order. The commutator readout formula and its use for measurement incompatibility are established. The calculation here uses imperfect order visibility and optimizes the yield at a target output fidelity. [Procopio et al., coherent control of gate order](https://doi.org/10.1038/ncomms8913) · [Rubino et al., measurement in a quantum switch](https://doi.org/10.1126/sciadv.1602589) · [Gao et al., measuring incompatibility with the switch](https://doi.org/10.1103/PhysRevLett.130.170201).

## What the click does to the source

Write the two calibrated instruments as
\[
 A_s=a_A I+s b_A\,\mathbf n\cdot\boldsymbol{\sigma},\qquad
 B_t=a_B I+t b_B\,\mathbf m\cdot\boldsymbol{\sigma},\qquad s,t=\pm1,
\]
with \(a_j\ge b_j\ge0\) and \(a_j^2+b_j^2=1/2\). The operators are positive and complete. The projective limit is \(a_j=b_j=1/2\). Let \(c=\mathbf n\cdot\mathbf m\). Prepare the order control in \(|+\rangle\). For fixed outcomes \(s,t\), the two controlled orders give products \(A_sB_t\) and \(B_tA_s\). Reading \(|-\rangle\) on the control gives
\[
 D_{st}=\frac{A_s B_t-B_t A_s}{2}
     =i st b_A b_B\,(\mathbf n\times\mathbf m)\cdot\boldsymbol{\sigma}.
\]
This is a scalar times a known unitary for nonparallel axes and nonzero strengths. The phase \(st\) does not affect the source density matrix. An ideal source–reference Bell pair is recovered from every such click by inverting that known unitary. Keeping all four local outcome pairs gives a probability \(4b_A^2b_B^2(1-c^2)\), with ideal maximum \(1/4\). For sharp local measurements, each product \(A_sB_t\) separately has rank one. Their coherent difference can have full rank.

A physical implementation uses one control register and a separate target qubit or an auxiliary meter that reads out the control without absorbing the target. When path and target are two degrees of freedom of a single photon, a destructive camera or photodiode can support joint tomography of the two degrees of freedom. A reusable output target needs a separate control readout. The physical experiment must preserve the coherence of the two controlled orders in the surviving mode. The records of \(s,t\) may be retained by device identity. If the apparatus writes their distinct arrival times to inaccessible states, those time tags identify the order and reduce the interference.

## What changes if the order has already been recorded

Suppose the two histories have ancillary marker states of overlap \(\gamma\in[0,1]\), real after a calibrated phase correction, independent of the target and of \(s,t\). The parameter can capture ordinary timing leakage as well as the specified class of prior order projections. Put \(S_{st}=(A_sB_t+B_tA_s)/2\). At the minus port, after taking the marker out of the accessible output, the accepted map for \(s,t\) is
\[
 \mathcal E_{st}(\rho)=
 \frac{1+\gamma}{2}D_{st}\rho D_{st}^\dagger
 +\frac{1-\gamma}{2}S_{st}\rho S_{st}^\dagger .
\]
The two operators are Hilbert–Schmidt orthogonal. Define \(q_0=\tfrac12\operatorname{tr}D_{st}^\dagger D_{st}=b_A^2b_B^2(1-c^2)\), and \(R_{st}=\operatorname{tr}S_{st}^\dagger S_{st}/(2q_0)\). Accept a pair with a preassigned probability \(\mu_{st}\). With Bell input, set
\[
 Q=q_0\sum_{s,t}\mu_{st},\qquad
 \bar R=\frac{\sum_{s,t}\mu_{st}R_{st}}{\sum_{s,t}\mu_{st}}.
\]
The ideal commutator yield \(Q\) differs from the total noisy acceptance \(\Pi_-\). The recovered conditional Bell fidelity is
\[
 \Pi_-=\frac{Q}{2}\big[(1+\gamma)+(1-\gamma)\bar R\big],\qquad
 F_-=\frac{1+\gamma}{(1+\gamma)+(1-\gamma)\bar R}.
\]
These are probabilities for a maximally mixed target input, equivalently the target half of the reference pair. At \(\gamma=1\) any input has the same accepted probability \(Q\). At \(\gamma=0\) one can still get clicks even though the orders do not interfere. Recording the physical order in each trial and keeping the same arm calibrations turns the output of two sharp measurements into a measure-and-prepare mixture. The mere presence of a minus-port click cannot certify preserved coherence.

Interleaving phases zero and \(\pi\) at the order readout reverses the sign of the interference in \(\Pi_-\). The full phase scan estimates the marker overlap, independent of the Bell reconstruction, provided the calibrated arm maps and detection efficiencies are unchanged. For example, Gaussian time markers with RMS probability width \(\sigma_t\) and a relative shift \(\Delta t\) have overlap \(e^{-\Delta t^2/(8\sigma_t^2)}\). Two independent markers that both shift by that amount multiply the overlaps. A deliberate timing tag can calibrate this loss.

## Sharp yield and fidelity

For any retained pair put \(C=stc\), \(x=b_A/a_A,\ y=b_B/a_B,\ w=xy\). Pauli multiplication gives
\[
 R_{st}=\frac{1+x^2+y^2+4wC+w^2 C^2}{w^2(1-C^2)} .
\]
For fixed \(C,w\), use \(x^2+y^2\ge2w\). In the resulting lower bound the numerator after dividing by \(w^2\) is \(v^2+(2+4C)v+C^2\), where \(v=1/w\ge1\). It increases with \(v\) for \(|C|<1\). Thus every pair has \(R_{st}\ge(3+C)/(1-C)\), with equality for projective measurements. Projective instruments have the same or greater \(q_0\) at the same angle. Their pair acceptances can be reduced by a common factor to match the \(Q\) of any partial-instrument design and decrease its \(\bar R\). This makes the projective construction optimal over the stated unbiased binary instrument class.

For projective instruments put \(u=|c|\). Each local outcome pair contributes \(d=(1-u^2)/16\) to the ideal yield before acceptance. There are two favorable pairs of ratio \(R_{\rm low}=(3-u)/(1+u)\) and two of ratio \(R_{\rm high}=(3+u)/(1-u)\). For fixed \(Q\) and \(u\), retain favorable pairs first. If \(Q\le2d\), the minimum ratio is \(R_{\rm low}\). If \(Q>2d\), retain both favorable pairs and a sufficient fraction of the other two, giving
\[
 \bar R=R_{\rm high}-\frac{u}{Q}.
\]
When favorable pairs suffice, the best angle maximizes \(u\) subject to \(Q\le2d\). When both classes are needed, the ratio is convex in \(u\) and has a stationary minimum at \(u=1-2\sqrt Q\). Comparing the boundary and interior minima gives the optimum
\[
 R_{\rm opt}(Q)=
 \begin{cases}
 \dfrac{3-\sqrt{1-8Q}}{1+\sqrt{1-8Q}},&0<Q\le1/9,\\[4pt]
 \dfrac4{\sqrt Q}-1-\dfrac1Q,&1/9\le Q\le1/4.
 \end{cases}
\]
The two branches meet at \(R_{\rm opt}=2\). Substituting into \(F_-\) gives the maximum Bell overlap for that ideal commutator yield and fixed \(\gamma\). Ordinary asymmetric instruments or a different channel for recovery are outside this optimization. The matched lower and upper circuits implement the same fixed Pauli correction.

For example, at \(\gamma=0.90\), keeping all pairs with orthogonal axes gives \(\Pi_-=27.5\%\) and \(F_-=86.36\%\). To require \(F_-\ge90\%\), the optimum is \(Q=0.11547\), \(u=0.32038\) and \(\Pi_-=12.19\%\). Choose axes about \(71.3^\circ\) apart in Bloch space, keep both low-ratio pairs, and keep \(2.94\%\) of each of the other two pairs. These are model predictions for ideal component calibrations.

## Separate a click from an earlier irreversible assignment

Independently calibrate each ordered arm, both readout phases and ordinary interference loss. In a positive-control run, copy a timing tag for the order to an orthogonal record and keep every outcome. In the test run match the apparatus timing modes so that the two orders do not leave distinguishable records. Measure the control's positive minus result jointly with the local flags and with the source–reference Bell test. The rates above predict which combination of positive clicks and surviving coherence is possible. A model that sharply records the order on a fraction \(f\) before recombination removes that fraction's cross term, giving \(|\gamma|\le1-f\) when branch transmissions, calibrated marker maps and the mixture weights are matched. Source projection hypotheses need a separate test that accounts for quantum information in the control. A projection that destroys entanglement with the reference across the full accessible target-plus-control system gives a Bell overlap at most \(1/2\) on those trials after any port-conditioned local recovery.

The mechanism tested here is interference of the two ordered amplitudes at the meter. It can generate a positive record while the target still carries unknown quantum information. The law assigning an individual port result remains open.

## Reproduction

Run `python research/2026-12-outcome-selection/verify_order_interference_click.py`. The checker builds the conditional maps from explicit marker amplitudes, checks reference overlap and count predictions, and verifies the analytic frontier against independent numerical angle searches and constructive acceptances.
