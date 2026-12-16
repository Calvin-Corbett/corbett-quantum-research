# How can a finite-range click make a left-or-right outcome definite?

16 December 2026 · [Analytic gravity obstruction](gravity-exact-record-analytic-bound.md) · [Compact gravitational first choice](gravity-flash-first-choice-test.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A continuous-position selector can make a definite left-or-right choice at a finite random time if its physical mark is strictly unable to come from positions outside a finite window. A single mark then deletes all those positions. This candidate gives the Born probability for each side. It also gives a timing prediction. For an initial position density continuous and positive at the dividing line, the mean wait diverges in the cosine-window example, even though the choice occurs almost surely. Infinitely differentiable compact windows have a slower tail. An isolated reference distinguishes this objective event law from a coherent pointer with the same recorded statistics.

## A physical mark and the update it supplies

Hold a coordinate \(x\) fixed, or use stationary orthogonal paths with held coordinates \(x_j\) and no transfer between them. Let a Poisson clock of rate \(\gamma\) emit a position mark \(b\). At a clock event use the position-diagonal multiplication operator

\[
L_b=f(X-b),\qquad \int_{\mathbb R}|f(z)|^2dz=1.
\tag{1}
\]

Take \(f\) real, symmetric and positive for \(|z|<w\), with exact zero outside that window. Conditional on the state before an event, draw \(b\) with density \(\|L_b\psi\|^2\), update to \(L_b\psi/\|L_b\psi\|\), and write \(b\) into a latch. The clock is input-independent because the integrated effect is the identity. For a held coordinate the mark density is \(|f(x-b)|^2\). Complementary records include preceding marks and times. This is a compact-window version of the GRW localization rule. The stochastic update and actual latch mark are the physical postulates. A device which generates these records through an objective local transfer is a candidate process. Specifying a finite range in (1) does not establish that gravity supplies either the range or the clock. [Ghirardi, Rimini and Weber](https://doi.org/10.1103/PhysRevD.34.470) · [Earlier compact-profile test](spontaneous-localization-heat-bound.md).

The likelihood of any sequence of marks is the integral of \(\prod_k|f(x-b_k)|^2\) against the initial position measure \(\mu(dx)\). This follows by multiplying the commuting jump operators and including the input-independent clock law. Equivalently, to compute record statistics, draw a coordinate from \(\mu\) once and draw independent marks at that held coordinate. The equivalence concerns probabilities in this model. It needs no independently assumed preexisting position. Any record restricts the state to the intersection of the windows \([b_k-w,b_k+w]\).

## When does a continuous left-or-right choice happen?

Fix a boundary \(s\) in advance. For a held \(x<s\), write \(d=s-x\). The first mark with \(b+w<s\) excludes every coordinate to the right. Earlier windows all reaching the boundary cannot jointly exclude the right side of the available window intersection. Thus, for a prior with positive support on both sides around \(s\), the mark is the first geometric certificate that the surviving interval lies strictly to the left. It gives an upper bound on the time to an exact outcome when the prior already excludes extra positions. The rule on the right is the reflection. The conditional probability that one mark is conclusive about the side is

\[
q(d)=\int_{w-\min(d,2w)}^w |f(u)|^2du .
\tag{2}
\]

The event time conditional on \(x\) has survival \(\exp[-\gamma q(|x-s|)T]\) by Poisson thinning. For \(x\ne s\) the rate is positive. With no atom at the boundary, the eventual side probabilities are exactly \(\mu(x<s)\) and \(\mu(x>s)\), the Born weights of the two spatial projectors. At a finite deadline the completed fractions on the two sides can differ if their distance distributions differ. Marks from a source held exactly at the boundary never certify a strict side. A finite number of marks has a positive-width intersection around the held coordinate almost surely, so on a continuum the exact side can be selected while the exact coordinate remains unresolved.

## An exact clock prediction for a specified window

Take \(f(u)=w^{-1/2}\cos(\pi u/2w)\) for \(|u|\le w\) and zero outside. Equation (2) gives, for \(0\le d\le2w\),

\[
q(d)=\frac{d}{2w}-\frac{\sin(\pi d/w)}{2\pi}
=\frac{\pi^2}{12}(d/w)^3+O((d/w)^5).
\tag{3}
\]

The same formula gives the exact-path probability per mark for two held alternatives at separation \(d\), by integrating the part of each record support not shared by the other. For a continuum prior with bounded density \(\rho\) continuous and positive at \(s\), average the conditional survival across positions. Changing variables to \((\pi^2\gamma T/12)^{1/3}|x-s|/w\) gives the late-time behavior

\[
\Pr(\text{no exact side by }T)\sim
\frac{2\rho(s)w\,\Gamma_{mathrm{E}}(4/3)}{(\pi^2\gamma T/12)^{1/3}},
\tag{4}
\]

where \(\Gamma_{\mathrm{E}}\) is the Euler gamma function. Positions bounded away from the split contribute only exponentially small terms. The mean wait is infinite. This is an ensemble effect due to initially allowed locations arbitrarily close to the dividing line. If the preparation leaves a fixed empty gap on each side of the dividing line, the survival is bounded by an exponential instead.

Smooth finite-range profiles preserve the exact exclusion. For example, use a normalized amplitude proportional to \(\exp[-1/(1-u^2/w^2)]\) inside the window, extended by zero. It is infinitely differentiable and still nonanalytic at its endpoints. More generally, for any infinitely differentiable compact profile, flatness at the endpoint makes \(q(d)=O((d/w)^N)\) at small positive \(d\) for every positive integer \(N\). A strip of width proportional to \(T^{-1/N}\) around the split then contributes at least a constant times \(T^{-1/N}\) to the survival when \(\rho(s)>0\). Thus every positive moment of the ensemble wait diverges for these profiles, despite almost-sure finite side selection. The time distribution probes the physical response at the edge of the window.

## Compare the collapse with a reversible probe

For two fixed paths let \(A(d)=\int f(u)f(u+d)du\) be the overlap of the two putative probe states. If marks are unread, the quantum coherence multiplier is \(e^{-\gamma T[1-A(d)]}\), since each pulse contributes \(A(d)\). The compact cosine window has

\[
A(d)=\big(1-d/2w\big)\cos(\pi d/2w)+\pi^{-1}\sin(\pi d/2w)
\quad (0\le d\le2w),
\tag{5}
\]

and \(A(d)=0\) at larger separations. Its decoherence begins quadratically in small separation. The earlier continuum obstruction for sharp Poisson partitions cannot be applied to the individual marks in (1). Each mark can smoothly reweight the surviving positions within the window. The interval support and the finite pulse response are the mechanism here. Equation (5) also gives a nonanalytic overlap at the edge, so it cannot preserve the analytic Gaussian gravitational channel at all separations. [Analytic gravity obstruction](gravity-exact-record-analytic-bound.md).

Prepare a Bell pair with the two held paths, retain an isolated reference, and independently schedule the pulses. A controlled unitary can coherently write a fresh pointer state with wave function \(f(x_j-b)\) for path \(j\). The normal mark read and all first-choice statistics agree with (1). If all unread outputs are retained coherently and every controlled write is inverted before opening them, the ideal Bell fidelity is one.

Under the objective law, assume each mark is already actual and the only available mark-side information is its classical value plus apparatus operations independent of the reference. After a history of such marks the two Bell amplitudes are nonnegative numbers \(a,b\) with \(a^2+b^2=1\), up to removable phases. The best deterministic local recovery on the source and any clean ancillas gives Bell fidelity \((a+b)^2/2\). For a general local recovery its two diagonal Kraus-entry vectors each have norm at most one by trace preservation, so their weighted sum has norm at most \(a+b\). The identity after phase correction attains the bound. Averaging over histories gives the exact maximum fidelity \([1+e^{-\gamma T(1-A(d))}]/2\). This comparison scores every trial and allows no filtering on later successful returns. At \(d=w/2\) and \(\gamma T=10\), the model gives an exact path on **59.69%** of runs and a maximum objective recovery fidelity of **54.33%**. The ideal coherent counterpart recovers **100%** in the unread reversal arm.

Calibrate \(q\) and \(A\) independently on held paths. Vary the gap around the dividing line and keep the whole waiting-time distribution, including runs without a conclusive mark by the deadline. For the gravity version, compare coherent force-pointer reversal with direct reading, deliberate loss of pointer output, and matched force-off holds. Diagnose wrong-side marks, tunnelling, ordinary leakage, and any tails in the coupling that invalidate the support premise. A matter-wave experiment has measured ordinary collisional decoherence. That is evidence that an environmental record can wash out interference. It does not establish this objective clock, exact finite support or its gravitational origin. [Hornberger et al.](https://arxiv.org/abs/quant-ph/0303093).

The [checker](finite_range_click_boundary_wait_check.py) verifies the overlap and exclusive probabilities, tests the boundary survival and gap dependence, and reproduces the reference-recovery benchmark. The proposed gravity experiment remains unrun.
