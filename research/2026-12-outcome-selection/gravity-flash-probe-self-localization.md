# Can a probe read the flash that selected a mass path?

The [first-flash proposal](gravity-flash-first-choice-test.md) treats the probe as an ideal receiver. A universal mass-dependent flash law must also act on the probe. **With disjoint probe mass profiles, its own first flash destroys the coherence needed for an error-free reading of the source flash.** Even giving the receiver the source event time and an ideal flag for its own survival leaves a quantitative limit. An overlapping-profile receiver can suppress this effect in an explicit smooth-shell model.

## 1. Apply the same law to both masses

Hold source $A$ and receiver $B$ in stationary two-path geometries. Their total masses are $M_A,M_B$ and their compact smeared branch densities are $\mu_a(x),\nu_b(x)$ for $a,b=+,-$. Initially suppose all four density supports are pairwise disjoint. An event at $x$ has jump operator density

$$
J(x)=\sqrt{\frac{\gamma}{m_0}}\,
 \big[U_A(x)\otimes U_B(x)\big]\sqrt{\widehat\mu_A(x)+\widehat\nu_B(x)},\qquad
 \widehat\mu_A(x)=\sum_a\mu_a(x)P_a\otimes I,\quad
 \widehat\nu_B(x)=\sum_b\nu_b(x)I\otimes Q_b .
$$

The feedback unitaries are diagonal in the two path bases. The linear mass-rate rule of gravitational Poissonian spontaneous localization gives two independent Poisson clocks, $\lambda_A=\gamma M_A/m_0$ and $\lambda_B=\gamma M_B/m_0$. To see the independence in this reduction, integrate $J(x)^\dagger J(x)$ over the respective bodies' supports. The two total rate operators are proportional to the identity, irrespective of the state or previous marks. The region of the first mark of a body selects its path. For product inputs each body's winner has its own initial Born weights. For entangled inputs the pair of eventual labels has the joint Born law for $P_a\otimes Q_b$. The model supplies one actual location per event and its norm-squared intensity as physical postulates. [Piccione and Bassi, mass marks and Newtonian feedback](https://doi.org/10.1088/1361-6382/ae1540).

In the simultaneous Newtonian version, ignoring deterministic branch phases, each density-matrix entry satisfies

$$
\frac{\dot\rho_{ab,a'b'}}{\rho_{ab,a'b'}}=
 -\lambda_A-\lambda_B
 +\mathbf1_{a=a'}\lambda_A u^{B|a}_{bb'}
 +\mathbf1_{b=b'}\lambda_B u^{A|b}_{aa'} .
\tag{1}
$$

Here $u^{B|a}_{bb'}$ is the average phase factor imparted on receiver coherence $b,b'$ by one source event with location drawn from $\mu_a/M_A$. The other factor interchanges the bodies. Equation (1) is an entrywise generator, which also applies to an entry initially equal to zero. An event contributes to an off-diagonal entry only if the emitting body has the same path on both sides of the entry. Thus a fixed-source probe fringe acquires a factor $e^{-\lambda_B t}$ in addition to the earlier impulse statistics. A source fringe with the probe present also receives the probe's random impulses. Use an isolated-source or independently calibrated probe contribution when estimating $\lambda_A$ from source contrast.

Both opposite-corner coherences, such as $\rho_{++,--}$, decay at $\lambda_A+\lambda_B$ independently of the feedback phase. An ideal coherent interaction proportional to $Z_AZ_B$ preserves these coherences because their two configurations have the same interaction energy. Hence a joint two-body coherence, with ordinary noise independently accounted for, tests the proposed two clocks without resolving individual pulse sizes. It checks selection dynamics separately from whether the field provides a usable event record.

## 2. A bound on reading one source event

Prepare a balanced equatorial receiver. Suppose its first eligible source event arrives after a fixed propagation delay $\delta$ and produces phase $+\theta$ or $-\theta$, depending on the source path. Take pointlike or sufficiently narrow source profiles in a symmetric geometry. Give the receiver the time of this first source event without revealing its location or path, and read immediately after its arrival. This is an optimistic timing assumption for assessing an interferometric receiver. The calculation uses independent clocks in a fixed geometry and a constant transit delay.

The source's first event has waiting time $\operatorname{Exp}(\lambda_A)$. The probability of no receiver event up to arrival is

$$
s=e^{-\lambda_B\delta}\frac{\lambda_A}{\lambda_A+\lambda_B}.
\tag{2}
$$

A receiver flash before readout projects it into one of its two paths. The two outcomes are equiprobable for the balanced preparation, and later phase kicks change neither path population. Let $|e_\pm\rangle$ be the probe's pure states after the two possible source kicks when its own coherence survives. Without a receiver-survival flag, the accessible probe states are

$$
\rho_\pm=s|e_\pm\rangle\langle e_\pm|+(1-s)I/2 .
$$

For positive mass and finite source rate, $s<1$, so both states have the same full support. If the event time is kept as side information, the same argument holds for every strictly positive wait, with $s$ replaced by the corresponding conditional survival probability. Therefore any effect that is impossible under one source path vanishes on both. The best zero-error receiver must always abstain even with ideal source-event timing. The optimal equal-prior discrimination success is $(1+s|\sin\theta|)/2$, from the trace distance. This is a limit on a particular readout of an already actual source event. [Rudolph et al., the support criterion for unambiguous discrimination](https://doi.org/10.1103/PhysRevA.68.010301).

If the receiver is also handed an ideal survival flag that leaves its state intact, it can use the three-port conclusive receiver on the surviving trials. The ideal average probability per source event of an error-free label becomes $s(1-|\cos\theta|)$. Any surviving wrong-path-independent loss can only reduce it. An actual readout must supply flags, or accept and calibrate errors. [Clarke et al., optical implementation of unambiguous discrimination](https://doi.org/10.1103/PhysRevA.63.040305).

A simple geometric scaling makes the limit quantitative. In the point-mass impulse approximation, at fixed source location and probe path geometry let $|\theta|=\alpha M_B$, with $\alpha>0$ fixed by the potential difference and $\gamma$. Define $k=\alpha M_A$. Even at $\delta=0$, the best flagged conclusive probability over receiver masses is

$$
\boxed{\max_{M_B>0}
 \frac{M_A}{M_A+M_B}(1-|\cos(\alpha M_B)|)
 =\frac{k}{k+\pi/2}.}
\tag{3}
$$

Every angle above $\pi/2$ has numerator at most one and a larger denominator than $\pi/2$. Below $\pi/2$, the derivative of $(1-\cos\theta)/(k+\theta)$ is positive since $1-\cos\theta=\int_0^\theta\sin v\,dv<\theta\sin\theta$. The optimum is the first orthogonality point. Without the flag, the trace distance instead obeys $s|\sin\theta|\le k$, using $|\sin\theta|\le|\theta|$ and the mass factor in (2). A propagation delay reduces both bounds.

For illustration, set $M_A=10^{-14}$ kg, take the two bodies' transverse path positions to be at $\pm125\,\mu$m with a lateral separation of $450\,\mu$m, and choose $\gamma=10^{-9}\,\mathrm{s}^{-1}$ with $m_0$ the proton mass. Then

$$
\alpha=\frac{Gm_0}{\hbar\gamma}
 \left(\frac1{450\,\mu{\rm m}}-\frac1{\sqrt{(450\,\mu{\rm m})^2+(250\,\mu{\rm m})^2}}\right).
$$

This gives $k\simeq2.96\times10^{-6}$, equal-mass trace distance about $1.48\times10^{-6}$ and the best ideal flagged probability about $1.88\times10^{-6}$. This benchmark uses the fixed geometry and rate as illustrative inputs. An actual apparatus would require separately constrained profiles, rate, phase noise and pulse readout. An optical analog can check the discrimination protocol and known loss. The gravitational signal in the example is calculated.

## 3. Preserve the receiver by making its two mass profiles overlap

The mass penalty in (3) assumes disjoint receiver supports. It is possible to keep the source branches disjoint and use overlapping receiver responses. In a smooth impulse model, a receiver can gain a phase from a distant source event while the receiver's own events extract little information about its path.

For an explicit benchmark, let the normalized receiver density be $f(y\mp d\hat n/2)^2$ on the two paths, where $f$ is real, nonnegative, smooth, compactly supported and $\|f\|_2=1$. The receiver's event overlap factor is

$$
q_d=\int f(y-d\hat n/2)f(y+d\hat n/2)\,d^3y
=1-\frac{d^2}{2}\|\partial_{\hat n}f\|_2^2+o(d^2).
$$

The expansion follows by writing $1-q_d$ as half the squared distance of the translated amplitudes. The own-event contribution to coherence loss is $\lambda_B(1-q_d)$ provided the receiver's own flash supplies no differential phase. For that condition, choose a spherical hollow feedback smearing, with its inner radius larger than the diameter of the union of receiver supports. Newton's shell theorem then gives a constant feedback potential throughout that union for any flash occurring inside it. This preserves the coherence through the feedback step, while the mass update still reduces it by the overlap. If all receiver positions are beyond the outer shell radius from each source flash, those flashes exert the usual exterior field and can produce a differential phase. Hollow feedback profiles for suppressing self-backaction are related to profiles considered in published energy calculations. [Piccione, bounds and optimization of gravitational smearing](https://doi.org/10.1088/1361-6382/ae92e5).

For a fixed remote geometry with nonzero smooth phase gradient, the incoming phase difference is $\theta=\beta M_B d+o(M_B d)$, with $\beta$ a known nonzero coupling coefficient. Choose $d\propto1/M_B$ in the static fixed-shape model. The incoming phase stays finite and the self-localization rate $\lambda_B(1-q_d)$ then scales as $1/M_B$. This is a way to improve an *approximate* gravitational readout in the model. It requires control of receiver density, overlap, the feedback kernel, the incoming phase spread, and ordinary coherence. The ideal scaling leaves rigidity, finite mass densities and laboratory implementation for separate checks. The overlapping receiver avoids the disjoint-path bound without changing the source's exact first-event law.

**Checks.** For 100 seeded parameter sets, direct quantum-channel exponentiation matched (1) to $7.9\times10^{-17}$. Direct timing quadrature and receiver trace distances checked (2) and the readout predictions within $2.7\times10^{-12}$ and $1.2\times10^{-16}$, respectively. Numerical mass optimization matched (3) within $2.3\times10^{-8}$. Independent translated-profile integrals confirmed the small-displacement scaling using the compact cosine profile from the [heating analysis](spontaneous-localization-heat-bound.md). These are model tests. The absolute first-event and receiver signals remain proposed measurements.
