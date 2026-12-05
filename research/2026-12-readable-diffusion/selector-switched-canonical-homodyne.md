# Position and momentum readout under fast switching

A single modulated homodyne output can recover the simultaneous position and momentum instrument of an oscillator. The bound below holds on the full, infinite-dimensional oscillator space and allows a reference and feedback at cycle boundaries. The same apparatus gives independent vacuum data to a reader of unsigned cycle totals. In this unbounded system, arbitrarily small leakage into that nominally blind readout is operationally detectable if the input displacement can be arbitrarily large. At bounded input energy its error instead scales linearly with the leakage amplitude.

This extends the [two-Pauli example](selector-switched-noncommuting-homodyne.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Simultaneous continuous position and momentum measurement is established. The comparison here concerns phase-dependent records from one switched field and their uniform operational limits. Background on the simultaneous instrument is given by [Scott and Milburn](https://arxiv.org/abs/quant-ph/0008108) and [Jackson and Caves](https://arxiv.org/abs/2306.06167).

## 1. Two unbounded observables and one switched field

Use dimensionless canonical quadratures $Q,P$ in the oscillator representation, with $[Q,P]=iI$ and both vacuum variances $1/2$. Set $A=g_q Q$, $B=g_p P$, and $\gamma=g_qg_p$ with real strengths. Work in the interaction picture with no additional Hamiltonian during the probes. The four quarters of a cycle of duration $h$ use single-field couplings $\sqrt{2}A,-\sqrt{2}A,\sqrt{2}B,-\sqrt{2}B$. In each half-cycle the signed temporal mode is constant in magnitude and switches sign halfway through. The emitted homodyne quadrature of each complete signed half is a passive record.

A field with a self-adjoint coupling $C$ generates the system unitary $e^{-iCw}$ for a sample $w$ of the conjugate input quadrature. The vacuum spectral representation of these conjugate quadratures uses Wiener measure. These input spectral coordinates are used to compare two joint unitaries. The actual homodyne output is the other quadrature. See [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741) for the vacuum field and homodyne representation.

As in the qubit example, sign correction and time stretching of each half-cycle split the raw field into two channels on a common clock of length $h$ per cell. This is a real isometry of temporal modes, so it transforms both field quadratures and sends vacuum to vacuum. It identifies the full raw homodyne report with two demodulated paths and can release them by the end of each cycle. Let $W^A,W^B$ denote independent Wiener coordinates of the conjugate inputs on this common space. The switched joint unitary is multiplication by
$$
D(W_h^A,W_h^B),\qquad D(a,b)=e^{-iBb}e^{-iAa}.
$$
These are bounded unitaries for every finite pair $a,b$. The oscillator Weyl relation gives exactly
$$
D(a_2,b_2)D(a_1,b_1)
=e^{-i\gamma a_2b_1}D(a_1+a_2,b_1+b_2).
\tag{1}
$$

For simultaneous coupling to the two fields, compose infinitesimal two-channel steps on the same space. By (1), the time-ordered product along a partition has the same net displacement and a scalar phase whose exponent is $-i\gamma$ times the left Riemann sum for $\int_0^h W^B_t\,dW^A_t$. The sums converge in $L^2(\nu)$. Bounded convergence in probability of the phase multipliers gives strong convergence of the unitaries on the field-oscillator Hilbert space. In the limit the simultaneous unitary is
$$
U_{\mathrm{sim}}
=e^{-i\gamma\int_0^h W^B_t\,dW^A_t}\,D(W^A_h,W^B_h).
\tag{2}
$$
The construction factors into independent fresh-field intervals in time. Both versions have the same formal infinitesimal unitary coupling on the oscillator Schwartz core in the refined limit, with coefficients $-iA,-iB$ for the two conjugate quadratures and drift $-(A^2+B^2)/2$. Equation (2) defines the limit by bounded Weyl unitaries on the whole system space.

## 2. The exact overlap and the feedback bound

Let $V_{\mathrm{switch}}$ and $V_{\mathrm{sim}}$ inject a vacuum field for one cycle and act by the preceding unitaries. The system factors cancel in their overlap. On the full oscillator space,
$$
V_{\mathrm{switch}}^\dagger V_{\mathrm{sim}}=c(h)I,\qquad
c(h)=\mathbb E\exp\!\left(-i\gamma\int_0^h W^B_t\,dW^A_t\right)
=\cosh(|\gamma|h)^{-1/2}.
\tag{3}
$$
Conditionally on $W^B$, the integral is centered Gaussian of variance $\int_0^h(W^B_t)^2dt$. The last equality is the harmonic Brownian functional from [Kac's Wiener-functional method](https://doi.org/10.1090/S0002-9947-1949-0027960-X). In this normalization its Laplace transform is the value at $x=0$ of the bounded solution of $\partial_t u=\partial_x^2u/2-\gamma^2 x^2u/2$, $u(0,x)=1$. Substituting a Gaussian in $x$ gives $u(t,x)=\cosh(|\gamma|t)^{-1/2}\exp[-|\gamma|x^2\tanh(|\gamma|t)/2]$.

Use the same output quadrature measurement in both experiments on the pair of demodulated paths. The path measurement can be applied in each cycle in a common spectral representation. A control at a cycle boundary may be a common normal quantum channel chosen as a function of the completed record. Purify the input including any reference and dilate these controls by isometries. At a fixed common record the same isometry acts on both alternatives and preserves their inner product. Applying (3) on each fresh field multiplies the averaged overlap by $c(h)$. The two final purified vectors have unit norm and overlap $c(h)^n$ after $n=T/h$ cycles. Measuring the commuting record and tracing unreported systems can only decrease trace distance. Thus, for the joint final system and record, with arbitrary input reference and the stated feedback,
$$
d_{\mathrm{op}}\leq\sqrt{1-\cosh(|\gamma|h)^{-n}}
=|\gamma|\sqrt{Th/2}+O(h^{3/2})\quad(\gamma\ne0).
\tag{4}
$$
Here $d_{\mathrm{op}}$ is half the trace norm of the classical-quantum output difference maximized over input states with reference. The bound holds without an input energy ceiling because the mismatch in (2) is a field phase and the Weyl displacement is identical. If $\gamma=0$, the two instruments agree. The allowed feedback uses completed cycles and the proof applies to the fixed, synchronized switching schedule.

## 3. An unsigned reader and its calibration

In the absence of feedback the raw constant mode on each half-cycle is orthogonal to the coupled signed mode. The constant modes stay in vacuum and give independent standard Gaussian samples when normalized. Their report is independent of the output oscillator and any reference. The same is true of whole-period totals. At all completed cycles the unconditional oscillator channel is identical to that of the simultaneous instrument. In (2) tracing the field removes the phase. The remaining channel is an average of Weyl displacements with independent position and momentum kick variances $g_p^2T$ and $g_q^2T$.

For equal strengths $g_p^2=g_q^2=\kappa$ on a vacuum input, the unconditional output is thermal with average occupation $\kappa T$. The circular Gaussian coherent-state mixture gives Fock weights $(\kappa T)^m/(1+\kappa T)^{m+1}$. An observer of the full demodulated homodyne path has a pure conditional oscillator state on that input, since the joint state is pure and the full commuting quadrature representation is scalar on the field. Testing the projector onto that state, chosen using the report, distinguishes exact readout from independent vacuum with advantage at least $1-1/(1+\kappa T)$. This applies at every completed-cycle resolution and to the simultaneous instrument.

Now let an imperfect coarse reader report the quadrature of $\sqrt{1-\mu^2}f_0+\mu f_s$ in each half-cycle, with $f_0$ its unit constant mode, $f_s$ its unit signed mode, and $|\mu|\le 1$. This is the same as a field beam splitter followed by reading the original constant mode. For $\mu\ne0$ and $g_q\ne0$, already the first position half produces a normal report with mean $2\mu g_q\sqrt h\,q_0$ on a coherent input of position mean $q_0$. Its variance is $1+2\mu^2g_q^2h$, independent of $q_0$. Letting $|q_0|$ grow makes that report asymptotically disjoint from vacuum. The supremum of the operational distance over all states is therefore one for every nonzero leakage, however small.

There is a uniform estimate at finite energy. Let $N_s$ count photons in all coupled signed output modes and let $\eta=\sqrt{1-\mu^2}$. The untouched constant modes are vacuum and the overlap of the true and ideally read joint pure states before quadrature measurement is $\mathbb E[\eta^{N_s}]$. Indeed a beam splitter with vacuum on the constant port has amplitude $\eta^m$ to leave that port in vacuum on the $m$-photon component of the signed mode. Multiply the amplitudes across slots. Since $1-\eta^m\le m(1-\eta)$, the leakage error for an input with finite second moments is at most
$$
\min\left\{1,\sqrt{2(1-\sqrt{1-\mu^2})\,\mathbb E N_s}\right\},
\qquad
\mathbb E N_s
=T\big(g_q^2\langle Q^2\rangle+g_p^2\langle P^2\rangle\big)
+g_q^2g_p^2 T^2 .
\tag{5}
$$
This comparison includes the output oscillator and any input reference. For the number identity, each signed mode is displaced by the measured operator times $\sqrt h$, so it carries $g_q^2h\langle Q^2\rangle$ or $g_p^2h\langle P^2\rangle$ immediately before that half. The conjugate system second moment grows by $g_q^2h$ or $g_p^2h$ after that half. Before the position half of cycle $k$ with $k$ starting at zero the accumulated growth of $\langle Q^2\rangle$ is $k h g_p^2$. Before the momentum half the accumulated growth of $\langle P^2\rangle$ is $(k+1)h g_q^2$. Adding these contributions gives (5). Thus a uniform bound on input oscillator energy makes the leakage error $O(|\mu|)$ uniformly in $h$.

The linear order is attained at finite energy if a displaced coherent input is allowed. To see it with a coefficient independent of $h$, sum the $n$ imperfect position reports divided by $\sqrt n$. All position readouts in this sum are linear combinations of the initial $Q$, the untouched conjugate field quadratures that kick $Q$ in earlier momentum slots, and independent readout vacuum coordinates. These variables commute. For a coherent displacement $q_0\ne0$ the sum is Gaussian of mean $2\mu g_q\sqrt T\,q_0$ and variance
$$
1+4\mu^2g_q^2T\,\operatorname{Var}(Q)
+\frac{4\mu^2\gamma^2h^2}{n}\sum_{\ell=1}^{n-1}\ell^2.
$$
The last term is bounded by $4\mu^2\gamma^2T^2/3$. Under the ideal coarse reader the sum is standard normal. A test of its sign gives a linear-in-$|\mu|$ probability gap as $\mu\to0$, uniformly in $h$. This quantifies the separate assumptions of synchronized readout for (4) and exact orthogonality or bounded input energy for approximate blindness.

## 4. Checks of the overlap and energy formulas

I checked the Weyl phase by acting on a position wavefunction with $e^{-iBb}e^{-iAa}$ and comparing the component phases under composition. For (3), the Gaussian covariance determinant of a discretized left sum, and integration over its increments in reverse order, agreed on 32 checks. Refining the latter calculation to 32,768 subdivisions gave overlaps within $7.7\times10^{-6}$ of (3) at eight values of $|\gamma|h$ from $0.1$ to $5$.

With $g_q=0.7$, $g_p=1.1$, $T=1.6$, and initial second moments $0.9,1.3$, the successive photon sums gave $4.740224$ at five different cycle lengths. At $h=0.4,0.2,0.1,0.05,0.025$, the right side of (4) divided by $\sqrt h$ was $0.65267,0.67143,0.68029,0.68456,0.68665$, approaching $0.68871$.
