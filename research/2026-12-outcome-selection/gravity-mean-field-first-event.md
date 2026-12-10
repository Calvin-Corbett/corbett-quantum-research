# Can gravitational self-attraction select an outcome before a collapse?

A candidate for the [first-event law](independent-trigger-law.md) is that the gravity sourced by the current quantum state changes the phase before a random path projection. A collapse could then make one path actual and archive its label. **A gravitational field sourced by the expectation value in each realized pure state fails the no-signalling test in this model. Adding sharp clicks of any finite rate leaves a detectable difference between two decompositions of the same local state.** The witness survives ordinary phase noise and even short-time correlations between continuous noise and the click clock, under the conditions below.

## 1. An explicit mean-field and click model

Let two spatially separated rigid mass profiles $\mu_0,\mu_1$ define a stationary path qubit. In the fixed-shape, nonoverlapping approximation the expectation-value source for a normalized state with path weights $w_0,w_1$ is $w_0\mu_0+w_1\mu_1$. Take equal self-interaction matrix entries $V_s$ and mutual entry $V_d$, with

$$
V_{ij}=-G\iint\frac{\mu_i(r)\mu_j(r')}{|r-r'|}\,d^3r\,d^3r'.
$$

The difference between the two path potentials in the resulting Schrödinger–Newton one-particle equation is $(V_s-V_d)(w_0-w_1)$. After removing the common phase, write

$$
H_{\rm mf}(\psi)=\frac{\hbar\chi}{2}zZ,\qquad
Z=P_0-P_1,\quad z=w_0-w_1,\quad \chi=(V_s-V_d)/\hbar.
$$

Here $V_s-V_d$ is minus the Newtonian quadratic norm of $\mu_0-\mu_1$ with the convention $G/2$. The approximation holds the packet shapes fixed and ignores motion and overlap. Schrödinger–Newton evolution in this use as a fundamental single-particle law is the hypothesis under test. Its known problems under the usual ensemble interpretation motivate checking whether a physical event could repair it. [Bahrami et al., Schrödinger–Newton foundations](https://doi.org/10.1088/1367-2630/16/11/115007). [Gisin, nonlinear evolution and signalling](https://doi.org/10.1016/0375-9601%2890%2990786-N). [Simon et al., no signalling and quantum dynamics](https://doi.org/10.1103/PhysRevLett.87.170405).

The state keeps its path weights under the mean-field evolution. Posit an actual first click with survival law $S_z(t)$, followed by projection onto one path and a stable record of the label. For constant rate $\gamma_z$, $S_z(t)=e^{-\gamma_z t}$. The label is sampled with weights $w_0,w_1$. If survival tends to zero, every history eventually chooses and the label frequencies are Born weights for a fixed pure preparation. The mean field supplies a relative phase. The event clock, projection law and physical archive are additional premises. Deriving these premises from a physical interaction remains a separate step.

Two conditions connect the candidate to standard operational tests. A distant measurement on a purifying reference can prepare either pure-state ensemble of the same local density matrix. The candidate uses the resulting pure-state expectation in each realized run even when the reference outcome is never sent to the local detector. After a first path event the detector has no off-diagonal path coherence during the test hold. These conditions apply to the postulated combination of pure-state sourcing and actual projections. A prescription sourcing a field from the unconditioned reduced state irrespective of the distant result would be a different extension.

## 2. Test the model without reading the event archive

Start with a Bell pair of the path qubit and a distant reference. The reference can prepare either the localized ensemble $(|0\rangle,|1\rangle)$ or an equally weighted ensemble of antipodal Bloch vectors $(x,0,z)$ and $(-x,0,-z)$, with $x=\sqrt{1-z^2}$ and $0<z<1$. Ordinary local quantum mechanics gives $I/2$ in either case even after any local physical operation, up to the same channel applied to both inputs. The selection proposal applies the pure-state law to each remotely prepared member and averages.

For a nonselective hold, the off-diagonal element of an initially pure local state is multiplied by

$$
S_z(t)\,e^{-i\chi z t}C(t),
$$

where $C(t)$ is an ordinary state-independent phase-noise factor, assumed independent of the click clock in this section. Histories with a click contribute zero off-diagonal. Any known common phase in $C(t)$ can be removed by the same choice of local readout axes. The localized ensemble keeps zero coherence. For the tilted ensemble its resulting off-diagonal is

$$
\frac{x|C(t)|}{4}
  \left[S_z(t)e^{-i\chi zt}-S_{-z}(t)e^{i\chi zt}\right].
$$

The two survival factors enter the imaginary quadrature with the same sign. In particular, the predicted difference in the local $Y$ expectation is

$$
\boxed{
\Delta\langle Y\rangle
  =\frac{x|C(t)|}{2}\big[S_z(t)+S_{-z}(t)\big]\sin(\chi zt).
}
\tag{1}
$$

Unequal nonnegative rates for the two tilted states cannot cancel (1). At finite survival and finite coherence there is always a small time with a difference if $\chi\ne0$. This violates preparation equivalence and, with spacelike choice and readout, would allow signalling under the stated reference premise. The witness uses every run and reads only the final local quadrature. For a model illustration with $\gamma_z=\gamma_{-z}=|\chi|$ and no ordinary phase noise, take $t=1/|\chi|$ and $z=1/\sqrt2$. The magnitude of the difference is $0.16899$ in $\langle Y\rangle$, or $0.08450$ in the probability of the $+1$ readout. These numbers are predictions for the proposed mixed dynamics.

A protected-reference experiment can measure this by randomizing the reference basis and discarding the individual reference outcomes. The local hold, phase correction and readout are identical across the reference settings. Interleave a zero-coupling reference run and independently characterize ordinary phase drift and loss, using the [coherence calibration](gravity-erasure-leakage-controls.md) where the probe is retained. A preparation-equivalence experiment can also use separately prepared classical ensembles with matched hardware and no side record available to the tested apparatus. Only the spacelike arrangement tests operational signalling. Both versions are proposed gravitational tests.

## 3. Continuous noise correlated with the clock

Let $\xi_t$ be a real accumulated classical phase with the same marginal distribution for all source inputs. Allow the event by $t$, $A_z(t)$, to depend on the noise. Suppose $\Pr(A_z(t))=O(t)$ and $\mathbb E|\xi_t|^4=O(t^2)$ as $t\downarrow0$. Bounded rates and Brownian-scale phases satisfy these hypotheses, even with correlations. The surviving coherence factor for input imbalance $z$ is now

$$
e^{-i\chi zt}
\left[\mathbb E(e^{-i\xi_t})-\Pr(A_z(t))-\delta_z(t)\right],\qquad
\delta_z(t)=\mathbb E[(e^{-i\xi_t}-1)\mathbf1_{A_z(t)}].
$$

Hölder's inequality and $|e^{-i\xi}-1|\le|\xi|$ give

$$
|\delta_z(t)|\le(\mathbb E|\xi_t|^4)^{1/4}\Pr(A_z(t))^{3/4}=O(t^{5/4}).
$$

The direct survival loss is real at first order. The common mean phase factor tends to one. Therefore the same test yields

$$
\Delta\langle Y\rangle=x\chi zt+o(t).
\tag{2}
$$

This covers regular phase noise correlated with a finite-rate projection, without assuming independent clocks. Rare finite phase kicks tied to the projections, state-dependent phase feedback, or faster removal of coherence are outside these assumptions. Equation (2) identifies the first-order phase that any proposed repair needs to cancel.

## 4. A physical change that removes this obstruction

A state-dependent *conditional mean* for a physical signal can arise without sourcing the field by the pure-state expectation deterministically. As a benchmark, weakly monitor $Z$ with a Gaussian record $r$ of variance $\sigma^2$ on either pure path, with means $+1$ and $-1$. Use the Kraus factors and the feedback rotation

$$
M_r=(2\pi\sigma^2)^{-1/4}e^{-(r-Z)^2/(4\sigma^2)},\qquad
U_r=e^{-i\alpha rZ/2}.
$$

For any input, $\mathbb E(r)=z$, so the mean applied phase is $\alpha z$. The same recorded $r$ updates the amplitudes through $M_r$. Averaging the linear operators $U_rM_r$ over $r$ gives a preparation-independent channel. In fact the coherence multiplier is

$$
e^{-1/(2\sigma^2)}e^{-\alpha^2\sigma^2/2}.
$$

The first factor comes from the overlap of the two likelihood amplitudes, the second from the noisy feedback. For a time step $dt$, choose $\alpha=\chi\,dt$ and $\sigma^2=v/dt$. The resulting dephasing rate is $(1/v+\chi^2v)/2\ge|\chi|$, with equality at $v=1/|\chi|$ for $\chi\ne0$. This is the scalar Gaussian measurement-feedback benchmark, using the known balance between information backaction and noisy feedback. The rate bound applies to this Gaussian model. [Wiseman and Milburn, feedback from a measurement current](https://doi.org/10.1103/PhysRevLett.70.548). [Kafri et al., a gravitational classical channel](https://doi.org/10.1088/1367-2630/16/6/065020). [Tilloy and Diósi, stochastic sourcing](https://doi.org/10.1103/PhysRevD.93.024026).

If every $r$ is taken as actual and available, this benchmark supplies a continuous readout with positive conditional weights at every finite time. Both Gaussian likelihoods are strictly positive. In the limit the integrated signal over time $t$ has drift $\pm t$ for the two fixed paths and variance $vt$. The log likelihood ratio from that signal is finite for finite $t$ and diverges with the appropriate sign as $t\to\infty$. The record law is the mixture of the two drift laws with the initial Born weights, obtained by multiplying the diagonal likelihoods. Replacing the state-dependent phase by a physical signal and its associated backaction repairs the local ensemble problem. The actuality of a physical gravitational record and any exact first selection still require a mechanism beyond this feedback calculation.

**Checks.** Direct density-matrix calculations for 140 seeded parameter sets checked the witness and the operational distance of the two outputs to $2.5\times10^{-16}$ absolute discrepancy. Thirty independent numerical integrals checked the feedback coherence to $3.5\times10^{-15}$. A correlated Gaussian-tail click control verified the remainder estimate and its vanishing ratio to $t$. These are model checks. The gravitational first-event and protected-reference comparisons are experimental proposals.
