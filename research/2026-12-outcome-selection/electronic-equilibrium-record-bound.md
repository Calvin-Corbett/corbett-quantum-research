# Can an electronic environment supply a definite detector record?

**Result.** A pure electronic bath can form a perfectly distinguishable record in finite time, by rotating an occupied orbital entirely out of the original occupied subspace. A finite amount of excitation spread over arbitrarily many weakly changed orbitals cannot produce an exact zero by itself. A detector that starts in positive-temperature equilibrium is different. A bounded local pulse with finite work cannot give it an error-free record. For a 99%-correct binary record on both branches, the tested equilibrium model requires at least \(4.503\,k_B T_{\rm bath}\) of mean energy deposited by the branch-dependent cycle. A two-mode detector attains that lower bound. Its source interference can be exactly zero even when it holds no path information.

## 1. Which electronic effect is being tested?

A charge on one of two paths can change the potential felt by a nearby electron gas. [Buks et al.](https://doi.org/10.1038/36057) measured the change in interferometer visibility as they varied the sensitivity of a nearby electronic detector. [Neder et al.](https://doi.org/10.1038/nphys627) found deep visibility minima, phase slips, and revivals with a few strongly coupled detector electrons. The [electronic quantum eraser of Weisz et al.](https://doi.org/10.1126/science.1248459) used a second interferometer and joint current correlations to vary the recoverable interference. These experiments ground the Coulomb-coupled record and the complementary readout. Their biased electronic channels are outside the equilibrium work calculation in §3.

There is also an orthogonality catastrophe for a Fermi sea subject to a local change in potential. The equilibrium ground-state overlap can vanish in the large-volume limit. Time-domain impurity experiments [Cetina et al.](https://doi.org/10.1126/science.aaf5134) and calculations [Knap et al.](https://doi.org/10.1103/PhysRevX.2.041020) concern the time evolution of the overlap after a quench. Whether a detector produces an exactly distinguishable branch record at a finite time is a separate criterion. We use a protected reference and distinguish lost fringes from a readable electronic record.

## 2. Finite-time orthogonality from a pure Fermi sea

A noninteracting bath initially occupies a Slater determinant for a one-particle projector \(P\); write \(Q=I-P\). The two held detector histories generate one-particle unitaries \(U_j(t)\). Apply the common inverse \(U_0^\dagger(t)\) to describe what is left after undoing the reference branch, and set \(W=U_0^\dagger U_1,\ K=QWP\). Use dimensionless eigenvalues \(p_\ell=s_\ell(K)^2\), with \(s_\ell\) singular values. The determinant formula on the occupied space gives
\[
B^2=|\langle \Omega_0|\Omega_1\rangle|^2
=\det\nolimits_P(I-K^\dagger K)
=\prod_\ell(1-p_\ell).
\tag{1}
\]
The determinant follows by taking the overlap of exterior products and using \((PWP)^\dagger(PWP)=I_P-K^\dagger K\) on the occupied space. In the principal-angle basis, the rotated occupied orbital \(\ell\) has two orthogonal components with weights \(1-p_\ell\) in \(P\) and \(p_\ell\) in \(Q\); their paired orbitals are mutually orthogonal across \(\ell\). Counting electrons in \(Q\) thus gives the sum of independent Bernoulli variables. For the reference branch there are no electrons in \(Q\). Seeing any such electron is a conclusive mark for the other branch, with probability \(1-B^2\) conditional on that branch. This gives a physical interpretation of the overlap detectable after a known inverse operation. See [Klich on fermionic determinant formulas](https://arxiv.org/abs/cond-mat/0209642).

The relative interaction generator in angular-frequency units is \(V_I(t)=U_0^\dagger(h_1-h_0)U_0/\hbar\). Write
\[
\alpha(t)=\int_0^t\|QV_I P\|_\infty\,ds,\qquad
b(t)=\int_0^t\|QV_I P\|_2\,ds ,
\]
where \(\|\cdot\|_2\) here is the Hilbert–Schmidt norm. A normalized occupied input \(\psi\) has \(r(t)=\|QW(t)\psi\|\) with \(\dot r\le\|QV_I P\|_\infty\sqrt{1-r^2}\) between \(r=0\) and \(r=1\). This follows by differentiating \(r^2\); the diagonal \(QV_IQ\) rotates the state within \(Q\) and does not change \(r\). Integrating the angle gives \(\|K\|\le\sin\alpha\) before \(\alpha=\pi/2\). To bound the total excitation, solve \(\partial_t K=-iQV_IQ\,K-iQV_I P\,(PWP)\) by variation of constants. The homogeneous propagator is unitary on \(Q\), and \(PWP\) is a contraction, so \(\|K\|_2\le b\). Consequently \(\sum p_\ell\le b^2\). Related spectral speed limits for subspace evolution and orthogonality appear in [Albeverio and Motovilov](https://doi.org/10.1088/1751-8121/ac6bcf) and [Fogarty et al.](https://doi.org/10.1103/PhysRevLett.124.110601).

For \(\alpha<\pi/2\), convexity of \(-\log(1-x)\) on \([0,\sin^2\alpha]\) bounds it above by its chord on that interval. Equation (1) gives
\[
B\ge(\cos\alpha)^{\,b^2/\sin^2\alpha}.
\tag{2}
\]
If \(\alpha=0\), there is no excitation. This bound stays positive across volumes with finite \(b\) and \(\alpha\) bounded away from \(\pi/2\). More generally, if \(K\) is Hilbert–Schmidt at a finite time, then \(K^\dagger K\) is trace class and the absolute overlap has the Fredholm product (1). With \(\sum_\ell p_\ell<\infty\), that product is zero exactly when some \(p_\ell=1\): an initially occupied mode has gone fully into \(Q\). This statement is about the pure, quadratic, finite-excitation model and its regular volume limit. It allows singular volume limits in which the Hilbert–Schmidt assumption fails.

For a local single-orbital potential \((h_1-h_0)=v(t)|g\rangle\langle g|\) with normalized \(g\) and a stationary occupied space for branch 0, both norms in the two actions reduce to \(|v(t)|\sqrt{p(1-p)}/\hbar\), with \(p=\langle g|P|g\rangle\). The relative phase integral must have absolute action \(\int|v|dt/\hbar\ge\pi\) before a zero is possible. In a two-mode example with no idle mixing, \(P=|0\rangle\langle0|\), \(g=(|0\rangle+|1\rangle)/\sqrt2\), and phase \(\pi\), the relative unitary maps the occupied \(|0\rangle\) to \(-|1\rangle\). A single electron now holds an exact record, with no divergent bath required. Reversing the rotation can remove that record if no identifying information has escaped. The result specifies how to produce an orthogonal pointer; it presupposes the usual measurement rule to obtain one realized record.

## 3. An equilibrium detector with a finite work input

Consider an initially isolated Gibbs detector \(\rho_\beta=e^{-\beta H_0}/Z\) at \(\beta=1/(k_B T_{\rm bath})\). One branch leaves it undriven. The other applies a detector perturbation \(V(t)\) which returns to zero at the readout deadline, producing \(\rho_1=U_1\rho_\beta U_1^\dagger\). This section allows interacting \(H_0\) and a bounded many-body perturbation. A grand canonical ensemble also works for number-preserving drives because the number term does not change. For cyclic isolated evolution the spectrum and entropy of \(\rho_\beta\) are unchanged, and its Gibbs logarithm gives
\[
D(\rho_1\Vert\rho_\beta)=\beta\,\operatorname{tr}H_0(\rho_1-\rho_\beta)
=\beta W_{\rm ex}.
\tag{3}
\]
Here \(W_{\rm ex}\) is the average excess energy of the driven detector at the deadline. [Quantum entropy production and excess work](https://arxiv.org/abs/1005.4495).

For any event \(E\) in a readout on this detector, let \(p=\Pr(E\mid 1)\) and \(q=\Pr(E\mid 0)\). Quantum relative entropy is monotone under measurements, so the binary statistics satisfy
\[
p\log(p/q)+(1-p)\log[(1-p)/(1-q)]\le\beta W_{\rm ex}.
\tag{4}
\]
In particular \(q\ge \exp[-(\beta W_{\rm ex}+h(p))/p]\) for \(p>0\), with \(h\) the binary entropy in nats. Thus no event can be unique to the driven branch at finite \(\beta W_{\rm ex}\). Apply the same argument with \(U_1^\dagger\) acting on both compared states to treat a possible mark unique to the undriven branch. The relevant reverse comparison starts from equilibrium and applies \(U_1^\dagger\), with its own excess work. In finite volume this also follows from full support of both compared states and the support criterion for [unambiguous mixed-state discrimination](https://arxiv.org/abs/quant-ph/0303071).

The energy bound can hold uniformly even as the number of electrons grows. The average work of a cyclic pulse is \(\int\operatorname{tr}(\rho_t\dot V(t))\,dt\), so \(|W_{\rm ex}|\le\int\|\dot V(t)\|_\infty dt\). The inverse evolution is generated by \(-H_0-V(t_{\rm final}-t)\). Its energy change measured against \(H_0\) has the same absolute bound. A local perturbation \(V(t)=v(t)\hat n_g\) has \(\hat n_g\) eigenvalues 0 and 1, independent of volume, even with interactions elsewhere in the detector. If the nonnegative amplitude rises to \(v_{\max}\) and then falls to zero, the absolute work is at most \(v_{\max}\) in either comparison: each rising and falling contribution has magnitude at most \(v_{\max}\) and they have opposite signs. Piecewise smooth ramps or the limit of instantaneous switches give the same bound. In any volume limit of experiments with such uniform bounds, (4) rules out obtaining a nonzero probability at zero false-positive probability from the driven thermal detector.

Taking \(p\ge0.99,\ q\le0.01\) in (4) requires \(W_{\rm ex}\ge 0.98\,k_BT_{\rm bath}\log 99\), or \(4.503\,k_BT_{\rm bath}\). At \(100\,\mathrm{mK}\) this is \(38.8\,\mu\mathrm{eV}\). These are necessary energies under the specified thermal preparation and cycle. A readout that accesses additional initially pure memories, a purification of the thermal state, or registers driven between those endpoints may create more distinguishability than the detector states in (3). Such resources are outside the comparison. A biased avalanche detector or an injected pure electron is a distinct preparation from the equilibrium bath.

## 4. A detector with the same lost fringes and adjustable readout

The work bound is tight in a two-mode example. In the detector's one-electron subspace set \(H_0=-\varepsilon X/2\). The initial state is \(\rho_\beta=(I+rX)/2\), \(r=\tanh(\beta\varepsilon/2)\). Let the driven branch apply \(Z\) relative to the undriven branch (up to a phase), using a closed control pulse. The final detector is \((I-rX)/2\) in that branch, since \(ZXZ=-X\). Reading the sign of \(X\) tells which branch was present with success \((1+r)/2\) on each branch. The cyclic excess work is \(\varepsilon r\), and the two outcome distributions have binary relative entropy \(r\log[(1+r)/(1-r)] = \beta\varepsilon r\). Equation (4) is saturated. At \(100\,\mathrm{mK}\), a splitting \(\varepsilon=k_BT_{\rm bath}\log99\simeq39.6\,\mu\mathrm{eV}\) gives 99% correct in this ideal model. For finite \(\beta\varepsilon\), both reported signs are possible under each branch.

For the source itself, the off-diagonal contrast is \(|\operatorname{tr}\rho_\beta Z|=0\) for **all** \(r\). At \(r=0\) both final detector states are identical and its best guess is a coin toss. At \(r=1\) the pure detector states are orthogonal and reading \(X\) gives an exact record. The family interpolates without any change of source fringe visibility. Measuring the detector in \(Z\) instead reads the phase kick and allows its correction on the source, including when \(r=0\). This can restore its original entanglement with a protected reference if the branch-preserving interaction is coherent. A physical selection that has already destroyed that entanglement cannot be undone by such a local phase correction.

A test using the two electronic interferometers would hold the conditional phase near \(\pi\), vary the detector's independently measured input coherence, and read its output in the calibrated recombination basis or in the phase-kick basis. Calibrate actual effects on the two prepared source paths, then use joint interference or a protected reference to check which phases can be recovered. Source visibility alone cannot decide whether an electron has left a path record, a recoverable phase noise record, or experienced a proposed physical selection. This comparison isolates a physical requirement for a useful detector: its initial state and subsequent dynamics must support a branch-dependent record. The existence of that record and a law realizing one result are separate claims.

### Checks

In 200 seeded finite-bath calculations with time-dependent quadratic evolution, independent Fock-space occupation enumeration matched the principal-angle counting law to \(2\times10^{-15}\). Checked the overlap bound, total excitation bound, and exact one-orbital zero. In 240 seeded cyclic thermal models, both directions of the relative-entropy calculation agreed with the energy difference to \(8\times10^{-15}\) in dimensionless units. Binary outcomes from the optimal minimum-error readout obeyed (4) and its explicit false-positive bound, and the two-mode saturating example was checked separately. Seed 20261210. The equilibrium energy numbers are model calculations; the cited electronic experiments establish the relevant interference and erasure mechanisms.
