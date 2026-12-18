# Can a finite noise bandwidth protect the vacuum and still choose one path?

18 December 2026 · [Calibrated spacelike pair floor](dp-spacelike-pair-budget.md) · [Lorentz-invariant scalar noise](dp-lorentz-scalar-noise.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A preferred-frame frequency cutoff can postpone vacuum pair creation to high perturbative order while retaining the static Diósi–Penrose (DP) noise level. It gives no exact vacuum protection at all orders for the ordinary local scalar coupling studied here. It also removes the instantaneous rate of a proposed sharp first event. A clock whose rate grows with time can reproduce the same uninterrupted-hold channel, with Born-distributed labels. Swapping the two paths halfway through distinguishes that clock from ordinary finite-band phase noise.

## Specify the cutoff and check the first possible vacuum process

Use \(c=\hbar=1\), a preferred frame, and stationary real Gaussian noise \(\xi\) with the positive spectral density

\[
S(\omega,\mathbf k)
=S_{\mathrm{DP}}(k)\,\mathbf1_{|\omega|<\Omega}\,\mathbf1_{|\omega|<k},
\qquad
S_{\mathrm{DP}}(k)=B\,e^{-\sigma^2 k^2}/k^2,\quad B>0.
\tag{1}
\]

The bounds on frequency refer to the chosen frame. This is spacelike noise and has the exact smoothed DP static spectrum for every \(k>0\). The volume of the frequency support is at most \(2k\) near \(k=0\), so the spatial \(1/k^2\) is locally integrable in the full spectral measure. The form is an explicit frame-dependent repair of the [invariant scalar ansatz](dp-lorentz-scalar-noise.md). It does not follow from ordinary vacuum gravity. [Pearle on spacelike collapse noise and time ordering](https://arxiv.org/abs/quant-ph/9902046).

Use the [ordinary local test coupling](dp-spacelike-pair-budget.md) \(g\xi:\phi^2:/2\) for a real scalar of mass \(m>0\), with the usual time-ordered perturbative evolution. At order \(n\) in amplitude the noise transfers can supply at most \(n\Omega\) in energy. A final pair needs at least \(2m\), with strictly positive relative phase space above threshold. At order one, spacelike support separately excludes the timelike pair, even if the frequency limit exceeds threshold. The first possible order in amplitude is therefore

\[
n_*=\max\left(2,\left\lfloor\frac{2m}{\Omega}\right\rfloor+1\right).
\tag{2}
\]

This is a stationary statement for a continuous band with no atom at the cutoff. Switching the coupling for a finite measurement can add frequencies from the switching envelope. The energy-counting threshold is analogous to multiphoton pair production, with a different interaction. [Burke et al., measured multiphoton pair production](https://doi.org/10.1103/PhysRevLett.79.1626).

To show the first allowed order is present in (1), pick \(n=n_*\). Choose final momenta \((E,\mathbf p)\) and \((E,-\mathbf p)\) with \(E>m\) close enough to \(m\) that \(2E/n<\Omega\) and \(E(1-2/n)<m\). Use \(n\) transfers with the same energy \(2E/n\), and take their spatial vectors to be the sides from the center to the vertices of a regular polygon, all of magnitude greater than \(2E/n\). For \(n=2\) take an opposite pair. The transfers are individually spacelike and sum to \((2E,\mathbf0)\). After any intermediate subset of \(j\) transfers in an ordering, \(1\le j<n\), a propagator carries time component \(E-2Ej/n\). Its absolute value is at most \(E(1-2/n)<m\), so its inverse propagator is strictly negative whatever its spatial momentum. Every ordered term has the same sign, \((-1)^{n-1}\). This remains true on a sufficiently small open patch of transfers near the polygon.

Thus the connected amplitude has nonzero weight at this order. At the first allowed order, a Wick contraction wholly within one amplitude removes two opposite transfers and would leave less than \(2m\) for the final pair. The cross contractions between an amplitude and its conjugate give the positive integral of the squared symmetrized kernel with weights from (1). This yields a nonzero probability at order \(g^{2n_*}\). Examples are \(g^6\) at \(\Omega/m=0.8\), \(g^8\) at \(0.51\), and \(g^{22}\) at \(0.2\). These are perturbative leading powers, with no claim about an absolute count rate. The suppression relies on a mass gap in the species being tested. [Kinematic and propagator checks](results/dp-finite-band-event-law.txt).

## Derive the hold delay and the constraint on a sharp event

For a calibrated narrow spatial band centered at \(k>\Omega\), let \(\Gamma\) be the nominal white DP rate for the given held paths. The Gaussian noise gives the unread coherence \(e^{-D(H)}\), with

\[
\frac{D(H)}{\Gamma H}
=f(\Omega H),\qquad
f(x)=\frac2\pi\left[
\operatorname{Si}(x)-\frac{1-\cos x}{x}
\right].
\tag{3}
\]

This integrates the rectangular hold filter against the flat spectrum inside the band. For \(k\le\Omega\), replace \(\Omega\) in the filter by \(k\). For a source spread over many wave numbers, the corresponding weighted average is at most \(f(\Omega H)\), since \(f'(x)=2(1-\cos x)/(\pi x^2)\ge0\). The width needed to attain \(90\%\) of the white exponent is \(\Omega H\ge 5.33148\) in the narrow high-\(k\) case. For \(99\%\) it is \(64.62762\). If a candidate uses the cutoff alone to suppress pair creation through amplitude order \(N\ge2\), it must have \(N\Omega\le2m\) in this model. Achieving \(90\%\) dephasing by the same mechanism then requires \(H\ge 5.33148N/(2m)\).

At short times \(D(H)=\Gamma\Omega H^2/\pi+O(H^4)\). An exact first-event model with balanced path-independent success \(\eta(H)\) and the same unread two-path channel must obey

\[
\eta(H)\le 1-e^{-D(H)} .
\tag{4}
\]

Indeed, exact labeled branches contribute \(\eta I\) to the two-path overlap matrix. The remainder must be positive, so \(\eta\) is no larger than the small eigenvalue \(1-e^{-D}\). Equivalently, the exact marks' contributions to the protected-reference state are diagonal, and the residual state must remain positive. This makes a common positive constant hazard at switch-on impossible for exact records in the same channel. It does not require measuring or collecting the responsible environment. [Earlier finite-deadline bound](causal-outcome-deadlines.md).

A candidate that saturates this bound at uninterrupted hold times is an **age-dependent objective clock**. Take age \(t\) since the fixed paths were prepared and a total hazard \(h(t)=D'(t)=(2\Gamma/\pi)\operatorname{Si}(\Omega t)\ge0\). Upon its first event, project to one held path, with hazards \(h(t)p_\pm\), where \(p_\pm\) are the normalized path weights. Until then the weights stay fixed. The event time has survival \(e^{-D(t)}\) and the eventual label has the initial Born proportions. A physical mark must store the time and selected label. This law postulates the clock, register and projection. Matching (3) identifies their required statistics in uninterrupted holds and leaves their dynamical origin open.

## A halfway path swap gives an independent test

Entangle the held paths with an isolated reference. At \(H/2\) exchange their physical locations, then undo the known exchange at recombination. In the ideal Gaussian phase model the relative coupling changes sign for the second half, giving

\[
D_{\rm echo}(H)=4D(H/2)-D(H)
=\frac{\Gamma\Omega^3H^4}{48\pi}+O(H^6).
\tag{5}
\]

The identity follows from the squared Fourier filter of a sign change at the midpoint. A sharp-clock law whose hazard depends on elapsed age and is insensitive to the exchange still has the same event probability \(1-e^{-D(H)}\). The swap does not re-entangle the source and reference after a projection. Counting all trials, the two Bell fidelities are \((1+e^{-D_{\rm echo}})/2\) and \((1+e^{-D})/2\) respectively in these ideal models. At \(\Omega H=1\) and \(\Gamma H=1\) the uninterrupted hold gives \(0.86685\) in both cases. The halfway swap gives \(0.99678\) for the Gaussian phase model, with the age-dependent sharp clock still at \(0.86685\). This test does not need a separate phase record. It does assume the selected clock law's specified response to the midpoint operation. An alternate history-dependent law could respond differently.

Calibrate the sign switch, swap leakage, and ordinary losses using receiver-off data and independently injected finite-band phase noise. Use matched physical ramps and count every accepted preparation in the chosen hold window. For a vacuum analog with a known gap, a complementary test would use individually calibrated spacelike tones with the polygon momenta, record both outgoing particles and compare the lowest nonzero signal against measured above-cutoff leakage. The experiments are prospective. The finite bandwidth supplies a consistent phase-noise control and a measurable early-time constraint. Neither the spectral cutoff nor the vacuum threshold supplies the clock that makes one path actual.
