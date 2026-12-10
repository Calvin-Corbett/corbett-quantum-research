# Has an outcome already been chosen when the detector goes quiet?

**Result.** In the drive-off part of Minev et al.'s shelving experiment, a long absence of detector clicks changes the relative weights of two atomic states and preserves substantial coherence between them. The published fit gives about \(0.61\) transverse coherence in one accepted cohort. If an earlier sharp choice leaves either energy state and the subsequent drive-off hold cannot recreate coherence, at most about \(39\%\) of that cohort could already have made such a choice. A two-hold test with a protected reference can check the same claim even if ordinary control pulses can prepare a new superposition of the atom.

## 1. What physically happens while the detector is quiet?

[Minev et al., Nature 570, 200–204 (2019)](https://doi.org/10.1038/s41586-019-1287-z) monitored a superconducting artificial atom with three levels. A drive couples the ground state \(G\) to a bright state \(B\). An amplified microwave readout detects the bright cycle. A much weaker drive couples \(G\) to a protected dark state \(D\), which by design has very little effect on the readout. After a bright click, they wait for the detector to stay quiet. In the Fig. 3c setting, they switch off the \(G\)-\(D\) drive at catch time \(t_{\mathrm{on}}=2\,\mu\mathrm{s}\), while continuing to monitor the bright cycle. The phase relation between \(G\) and \(D\) is still visible later in the on-time plus off-time catches.

For the idealized two-state description during the drive-off hold, let \(p_0,p_1\) be the respective probabilities that the apparatus stays silent for that hold, with \(0\) denoting \(G\) and \(1\) denoting \(D\). Ordinarily \(p_0<p_1\). An ideal monitor with no inaccessible modes implements an unnormalized silent operation with diagonal amplitudes \(\sqrt{p_0}\) and \(\sqrt{p_1}\), up to phases. Thus silence multiplies the ratio of the *amplitudes* of \(D\) and \(G\) by \(\sqrt{p_1/p_0}\). A dark state grows in the normalized conditional state because a quiet record is more likely from \(D\). With exponential waiting in the ideal bright cycle, \(p_0\simeq e^{-\Gamma\tau}\) and \(p_1\simeq 1\) for a hold \(\tau\). This is the drive-off filtering mechanism in the paper's [Supplement II.1.3](https://arxiv.org/html/1803.00545#as1_S2.SS1.SSS3). A bright count in the ideal reduced instrument identifies the bright-coupled sector. At finite silence with both \(p_j>0\), the ideal quiet operation has full rank and preserves the phase of both surviving components.

This mechanism explains how an impending change can be detected and reversed while two alternatives still contribute. It gives an instrument conditioned on counts. A physical theory of unique outcomes also has to say why one realized detector record occurs.

## 2. Bound on prior sharp selection in the published drive-off cohort

Use the subensemble with uninterrupted silence to the chosen catch time, normalized within the measured \(G,D\) manifold. Suppose the candidate sharp event picks \(G\) or \(D\) during the drive-off interval, and subsequent accepted dynamics in the tested sector leave that part of the subensemble diagonal. This includes diagonal no-click filtering and incoherent \(G/D\) flips. It excludes any process that rebuilds \(G/D\) coherence after selection, such as a residual resonant drive. Let \(q\) be the fraction of this accepted cohort on which such an event has happened by the catch. In the physical mixture write the normalized density matrix as \(D_{\mathrm{selected}}+U\), with \(D_{\mathrm{selected}}\) diagonal of trace \(q\), and \(U\ge0\). If \(C=\sqrt{X^2+Y^2}\) is transverse coherence, \(C\le\mathrm{tr}\,U=1-q\).

A sharper bound uses the population imbalance. With \(m=(1-|Z|)/2\) the smaller population and \(c=C/2\), the least feasible unselected weight is

\[
u_{\min}=\begin{cases}
0,&c=0,\\
2c,&0<c\le m,\\
m+c^2/m,&c>m>0 .
\end{cases}
\]

Indeed, the diagonal entries of \(U\) in smaller-then-larger order can be at most \(m,1-m\). Positivity requires the product of the two entries to be at least \(c^2\). Minimizing their sum gives equality and entries \(c,c\) when possible, or \(m,c^2/m\) otherwise. Both choices are attainable as density-matrix decompositions; the complementary diagonal part is positive. This proves \(q\le1-u_{\min}\) with no assumptions about the event's waiting-time distribution. If an independent control instead bounds the transverse coherence of the accepted selected part by \(\epsilon\), the triangle inequality gives the weaker \(q\le(1-C)/(1-\epsilon)\) for \(\epsilon<1\).

The experimental fit in [Supplementary Table S3(b)](https://arxiv.org/html/1803.00545#as1_S3.T3) has \(X(t)=0.61\,\mathrm{sech}(t/1.98-1.97)\) and \(Z(t)=-0.11+0.92\tanh(t/2.17-1.96)\), with \(t\) in microseconds from the initial click. The transverse fit peaks at \(t=3.9006\,\mu\mathrm{s}\), \(1.9006\,\mu\mathrm{s}\) after the \(G\)-\(D\) drive is switched off. At this catch \(X=0.61\), \(Z\simeq-0.258\), so \(c\le m\) and \(q\le0.39\) from the central fit. This uses the printed off-drive fit amplitude, with quoted error \(0.005\), and the published tomography calibration. It is a cohort bound at the fitted catch, with no claim about the unconditional frequency of sharp events or a new confidence interval. The source article makes raw data available on reasonable request.

There is a separate restriction on a homogeneous Poisson selector that is independent of the bright measurement and whose sharp conditioning preserves the two sectors. Pinching at each event commutes with the branch-preserving hold and the acceptance probability. During \(\tau=t-t_{\mathrm{on}}\) it multiplies the ordinary off-diagonal by \(e^{-\lambda\tau}\) and leaves the normalized populations unchanged. Positivity of the ordinary accepted density matrix gives

\[
C\le \sqrt{1-Z^2}\,e^{-\lambda\tau}.
\]

At the example catch time \(t=5.5\,\mu\mathrm{s}\), the off-drive fits give \(C\simeq0.454\) and \(Z\simeq0.367\). The model gives \(\lambda\lesssim 0.205\,\mu\mathrm{s}^{-1}\) using central values. Moving each printed fit coefficient by one quoted error in both directions gives upper limits of \(0.170\)–\(0.241\,\mu\mathrm{s}^{-1}\) at the 128 corners. This is a sensitivity calculation using the table, with no fit covariance or confidence claim. This rate calculation requires the selector and the ordinary evolution to obey the commutation and independence assumptions on the accepted sector. It does not estimate how much of the measured loss is due to a sharp event. The authors model multiple ordinary sources of lost contrast.

## 3. Reverse the silent filter while keeping an untouched reference

A local preparation could create a new superposition after erasure. To test whether the original alternatives survive, entangle the logical \(G/D\) input with an isolated reference \(R\) in the state \((|0_R G\rangle+|1_R D\rangle)/\sqrt2\). During the test hold keep the direct \(G/D\) drive off. Carry out two identical shelving holds separated by a calibrated logical swap \(X\), and apply a final \(X\) before joint tomography. Herald on silence in both holds, at a fixed deadline decided before the trial. Reset the bright readout memory between holds without leaking logical information, or quantify its effects with a direct echo control. Each pulse or readout operation acts on the atom and its local equipment until the final reference measurement.

In a branch-preserving single silent hold, allow an arbitrary number of diagonal Kraus operators, with complex entries \(k_{j,\alpha}\). Let \(p_j=\sum_\alpha |k_{j,\alpha}|^2\) and \(\kappa=\sum_\alpha k_{0,\alpha}k_{1,\alpha}^*\). The hold maps populations to \(p_j\) times their inputs and multiplies the \(G/D\) off-diagonal by \(\kappa\). Cauchy-Schwarz gives \(|\kappa|\le\sqrt{p_0p_1}\). With identical, memoryless holds, the exchange makes each branch experience both likelihoods. The two-silence herald probability is \(p_0p_1\) on every logical input; the off-diagonal is multiplied by \(|\kappa|^2\) before normalization. The Bell fidelity of the accepted echo is

\[
F_{\mathrm{silent,silent}}=\frac12\left(1+\frac{|\kappa|^2}{p_0p_1}\right).
\]

For an ideal monitor \(|\kappa|^2=p_0p_1\), so this echo restores the Bell pair, including a phase unknown to the apparatus. For a rank-one logical selection in either hold, the state on that trajectory is separable across \(R\) and the accessible laboratory, as long as the projection killed a whole correlated alternative and no recoverable degrees of freedom retain a backup of the entanglement. A swap could store the logical state in a local memory, for example. A rank-one projection on the emptied atom could then occur without selecting the original logical alternatives, and undoing the swap would recover entanglement. This is one reason to define the tested event on the encoded branches and calibrate the logical controls.

Measurement reversal by exchanging the two silent filters was demonstrated in a different partial tunnelling experiment by [Katz et al.](https://doi.org/10.1103/PhysRevLett.101.200401). The protected-reference version above uses the shelving apparatus and compares the survival of existing entanglement with what would follow from a whole-branch selection. Minev's experiment did not perform this reference test.

The reference gives a simple bound even if pulses rebuild local coherence or populations mix after a whole-branch selection. If fraction \(q_H\) of the accepted herald \(H\) contains such a selection, that part has Bell fidelity at most \(1/2\), since it is separable. The other part has fidelity at most one. Thus \(q_H\le\min(1,2[1-F_H])\). The all-trial upper bound from the silent herald alone is \(1-P(H)\max(0,2F_H-1)\). It would be incorrect to apply the conditional bound to runs that had a bright report. For any additional disjoint record classes with tomography, add their certified unselected fractions \(P(H_i)\max(0,2F_{H_i}-1)\). This uses actual herald frequencies and does not assume that selection is independent of which run is kept.

## 4. Distinguish elapsed time from the information in the quiet record

A timed collapse and ordinary discarded phase noise can give the same echo channel. For the homogeneous sharp rate in §2, the ideal two-hold echo has \(2F-1=e^{-2\lambda\tau}\). Ordinary memoryless dephasing with the same factor predicts identical accepted probabilities, Bell states, and tomography. To test a particular physical trigger, vary the hold time while adjusting the bright cycling rate so the herald probability is matched. Independently calibrate ordinary dephasing and pulse-induced leakage at both settings. A timed selector predicts loss that grows with the duration even at matched herald probability. The memoryless ideal silent filter shows no loss after reversal.

As an illustrative calibration, take \(\Gamma\tau=2\), \(p_1\simeq1\), and ideal readout apart from a hypothesized \(\lambda=0.1\,\mu\mathrm{s}^{-1}\). Holds of \(2\) and \(4\,\mu\mathrm{s}\) at respective bright rates of \(1\) and \(0.5\,\mu\mathrm{s}^{-1}\) both accept about \(13.5\%\) of trials. They predict Bell fidelities of \(0.835\) and \(0.725\). The faster bright rate is of the order of that measured by Minev et al. Measure the actual branch-conditioned silence probabilities rather than using the exponential approximation to set the apparatus. This comparison can test whether a proposed timing law is compatible with controlled coherence. Identification of a new physical process would require an independent contribution, such as a correlated signal of the kind sought in [the gravity record test](gravity-record-erasure-test.md).

### Checks

Direct density-matrix evaluation of the echo used 500 seeded instruments with complex diagonal Kraus coefficients, including an extra pinching probability per hold. Both echo expressions agreed to a matrix norm below \(4\times10^{-16}\). The minimum unselected weight matched constrained scalar minimization on 900 seeded physical states to \(2\times10^{-16}\), with positive matrices in the saturating split. Numerical checks used seed 20261210. The empirical numbers use the experimental fit rows of Supplementary Table S3(b). The echo numbers are predictions.
