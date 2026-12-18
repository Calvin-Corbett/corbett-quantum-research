# Does a gravity-noise band that fits static holds keep the vacuum quiet?

18 December 2026 · [Scalar light-cone obstruction](dp-lorentz-scalar-noise.md) · [Positive metric covariance](dp-spacelike-tensor-noise.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

Restricting the noise to spacelike momenta blocks first-order vacuum pair creation in an ordinary local scalar model. It leaves a two-transfer process. A single calibrated static noise band implies a positive lower bound on this process at second order in the amplitude. The bound uses only the noise strength inside that band, so removing every other part of the spectrum leaves the contribution. This adds a quantitative vacuum test to finite-band variants that avoid the scalar light-cone divergence.

## Specify the proposed physical source

Use units \(c=\hbar=1\) and signature \((+---)\). Let \(\phi\) be a real Klein–Gordon field of mass \(m>0\). Let a real stationary classical Gaussian field \(\xi(x)\) modulate its local mass term by the normally ordered interaction density \(g\xi(x):\phi^2(x):/2\). Evolve with the ordinary time-ordered Hamiltonian. For the stationary calculation the noise density is \(S(-q^2)\) on spacelike \(q\) and zero elsewhere. Assume it is regular enough on the finite band used below. This defines an externally driven quantum field model. It does not assume that all matter couples in this manner. A static matching calculation would calibrate \(g^2 S(s)\) through the same source coupling, with \(s=|\mathbf k|^2\) at zero frequency.

The first-order amplitude for a pair of future on-shell momenta \(p,p'\) is proportional to \(\widetilde\xi(P)\) with \(P=p+p'\). The sum is timelike, so a stationary spacelike noise density carries no weight there. This use of spacelike support and its failure at higher order in ordinary time-ordered collapse models are already discussed by Pearle. His different construction changes the time ordering. The result below keeps ordinary time ordering and bounds the contribution from just the invariant band a static-hold experiment would need. [Pearle, especially sections VI–VIII](https://arxiv.org/abs/quant-ph/9902046).

## Obtain a positive pair-production floor from a static band

At second order a connected term has two noise transfers \(q\) and \(P-q\) and one internal scalar propagator. In the pair rest frame write \(P=(2E,\mathbf 0)\) and \(p=(E,\mathbf p)\), \(p'=(E,-\mathbf p)\), with \(|\mathbf p|^2=E^2-m^2\). Define the two positive spacelike invariants

\[
s_1=|\mathbf q|^2-(q^0)^2,\qquad
s_2=|\mathbf q|^2-(2E-q^0)^2 .
\]

Writing \(r=|\mathbf q|\), the change of variables gives

\[
q^0=E+\frac{s_2-s_1}{4E},\qquad r^2=(q^0)^2+s_1,\qquad
d^4q=\frac{r}{8E}\,ds_1\,ds_2\,d\Omega_{\mathbf q}.
\tag{1}
\]

Every positive pair \(s_1,s_2\) is thus available at any \(E\ge m\), including pairs drawn entirely from a calibrated static band with \(s_2,s_1\ll m^2\). Lorentz invariance permits large time and space components even when the spacelike invariant is small.

Let \(z\) be the cosine of the angle between \(\mathbf p\) and \(\mathbf q\), \(A=2E^2+(s_1+s_2)/2\), and \(B=2|\mathbf p|r\). The two internal denominators are \(-A+Bz\) and \(-A-Bz\). They stay strictly negative, since

\[
A^2-B^2=4m^2E^2+2m^2(s_1+s_2)+s_1s_2+
\frac{m^2(s_1-s_2)^2}{4E^2}>0 .
\]

Because the two factors of \(\widetilde\xi\) are interchangeable, take the half-sum of the two propagators as the amplitude kernel. Its squared magnitude is

\[
|M|^2=\frac{A^2}{(A^2-B^2z^2)^2}\ge \frac1{A^2}.
\tag{2}
\]

There is no cancellation between the two permutations on this region. Wick averaging the squared amplitude gives a positive integral proportional to \(g^4 S(s_1)S(s_2)|M|^2\). The two exchange pairings give equal contributions after symmetrizing \(M\). A self-pairing inside one amplitude carries \(P=0\) and has no contribution at the future timelike \(P\) of the final pair. Overall Fourier, identical-particle and phase-space factors are positive. To track the bound independently of these conventions, define the stripped integral \(\mathcal I=\int d^4q\,S(s_1)S(s_2)|M|^2\) with both invariants restricted to the band \([a,b]\), \(0<a<b\). This is the band's contribution to the connected pair kernel, before the final two-particle phase space. Pair creation is of order \(g^4\) in probability and kinematically open for \(E>m\).

On the band \(r/E\ge1\) and \(A\le 2E^2+b\). Equations (1)–(2) therefore give

\[
\boxed{\displaystyle
\mathcal I\ge\frac{\pi}{2(2E^2+b)^2}
\left(\int_a^b S(s)\,ds\right)^2 .}
\tag{3}
\]

If the static observable calibrates \(g^2 S\), multiply both sides by \(g^4\). The right-hand side then depends on the measured strength in the same band. This lower bound does not depend on a continuation of the spectrum into \(s<a\) or \(s>b\), and applies if the proposed noise fits DP only on a finite static band. For numerical comparison, the exact angular integral in the stripped kernel is \(2\pi[A^{-2}]\{(1-\beta^2)^{-1}+\operatorname{atanh}(\beta)/\beta\}\) with \(\beta=B/A\) and the continuous value at \(\beta=0\). At \(m=1\), \(E=1.2\), and \(S=e^{-s}/s\) in \([0.01,0.04]\), the integral is \(0.443846\) and the guaranteed floor is \(0.339078\). These are normalized kernel values, not particle count rates. [Independent angular integration and numerical output](results/dp-spacelike-pair-budget.txt).

## Check the stationary boost integral separately

For the stated model the inclusive pair kernel is Lorentz invariant. It is positive at every \(P^2=4E^2\) on a compact interval above threshold, by (3) and the positive two-particle phase space. A stationary inclusive calculation over all \(P\) then integrates, at each such invariant mass \(M=\sqrt{P^2}\), the boost measure \(d^3P/(2\sqrt{M^2+|\mathbf P|^2})\). Its cutoff version in a chosen frame is

\[
\int_{|\mathbf P|<\Lambda}\frac{d^3P}{2\sqrt{M^2+|\mathbf P|^2}}
=\pi\left[\Lambda\sqrt{\Lambda^2+M^2}
-M^2\operatorname{asinh}(\Lambda/M)\right].
\tag{4}
\]

It grows as \(\pi\Lambda^2\). A cutoff depending only on the invariants of the transfers or the pair leaves this boost volume. This statement concerns a stationary, perturbative inclusive rate of the chosen external-noise model. A finite observation or a driven analog supplies a noninvariant time or momentum restriction, and its individual fixed-band rate need not diverge. Related boost integrals occur in other proposed vacuum instabilities, with different dynamics and different premises. [Cline, Jeon and Moore](https://arxiv.org/abs/hep-ph/0311312).

## Distinguish heating from the event that picks a result

For an engineered check, use two narrow calibrated transfers centered at \((E,\mathbf q)\) and \((E,-\mathbf q)\) with \(|\mathbf q|^2-E^2\in[a,b]\). Choose \(E>m\). Either transfer alone is outside the one-insertion pair channel. Together they can open the pair channel near total energy \(2E\) and zero total spatial momentum at second order. Compare each drive alone, both together, and the no-drive vacuum with the same timing and detection bands. Independently measure any direct timelike leakage from the drive envelopes. A joint signal in this check would be an ordinary energy-absorption process. It would calibrate the two-transfer kernel rather than demonstrate objective path selection.

On held matter paths the classical field would impose reversible conditional phases if the phase record can be read. Compare that return with the protected-reference test of an independent sharp selection. The mass-term perturbation has neither a path-selecting instrument nor a rule tying the pair-creation mark to the candidate path probabilities. The result constrains a proposed physical origin of the noise from its vacuum cost. A different relativistic collapse law with a different evolution prescription requires its own vacuum and readout calculation. No gravitational pair production or outcome record is measured here. The [checker](dp_spacelike_pair_budget_check.py) validates the change of variables, the band bound and the boost measure.
