# Can slow force noise erase the acoustic phase without exciting an empty receiver?

Slowing down a proposed gravity noise can evade the resonant-heating estimate for [white mass-density noise](phonon-gravity-selection.md). A different constraint applies to any state-independent classical force acting linearly on harmonic receivers. The same force history must have a measurable effect on both a vacuum preparation and a two-phonon preparation. A phase and vacuum test gives an exact bound without assigning a spectrum or requiring Gaussian noise. The result also identifies a separate control for fluctuations of the mechanical frequency. The harmonic displacement response is established in oscillator noise spectroscopy. [Milne et al., oscillator noise spectroscopy](https://doi.org/10.1103/PhysRevLett.126.250506)

## Use the same force controls with two input states

Take two decoupled normal modes L,R with fixed harmonic frequencies after preparation. In the interaction picture a classical force linear in their position operators gives a product of displacements $D_L(\alpha_L)D_R(\alpha_R)$ up to a global phase. The amplitudes are time integrals of the applied forces times the appropriate rotating mode factors and controls. The time-ordering phase is a scalar because the commutator of two linear harmonic displacements is a scalar. The complex amplitudes may have any joint distribution. They can be correlated, nonstationary, dominated by rare large kicks or almost static. Use an identical force distribution on both preparations, for example by interleaving the settings without changing the source controls that govern the noise.

Write $x=|\alpha_L|^2$, $y=|\alpha_R|^2$ and $s=x+y$. From a vacuum input the probability of vacuum at the end is $v=\mathbb E[e^{-s}]$. The second input is $(|N,0\rangle+e^{i\phi}|0,N\rangle)/\sqrt2$. Let $z(\phi)$ be the unconditional output matrix element $\langle N,0|\rho_{\mathrm{out}}(\phi)|0,N\rangle$. Use the four input phases $\phi=0,\pi/2,\pi,3\pi/2$ and extract

$$ K_N=2\,\mathrm{avg}_{\phi}\big[e^{i\phi}z(\phi)\big]
      =\mathbb E\!\left[e^{-s}L_N(x)L_N(y)\right]. $$

The phase cycle removes output coherence generated from the two populations and from the conjugate input coherence. This matters for an anisotropic displacement or two correlated forces. The result uses $\langle n|D(\alpha)|n\rangle=e^{-|\alpha|^2/2}L_n(|\alpha|^2)$, with $L_n$ the Laguerre polynomial. Both z quadratures are accessible with the [joint phase analyzer](acoustic-capture-selection.md). The reported K is the transmitted phase component averaged over all preparations. Detector conditioning on a successful final occupation would change the test.

## A bound valid for every force distribution

For all N≥1, the matched vacuum control gives

$$ 1-K_N\ \le\ (N+1)(1-v). $$

To prove this it suffices to show $L_N(x)L_N(y)\ge N+1-N e^s$ at each pair of amplitudes. For $s\ge2/N$, unitarity of the displacement gives $L_N(x)L_N(y)\ge-e^{s/2}$, and $N(e^s-1)\ge1+e^{s/2}$ since $e^{s/2}\ge1+1/N$. For $s\le2/N$, the alternating Laguerre expansion gives $L_N(u)\ge1-Nu$ for $u=x,y$. It also gives $L_N(u)\le1$ for $Nu\le1$. The bounds follow by pairing the decreasing terms from the quadratic term onward for the lower bound and the linear term onward for the upper bound. If $s\le1/N$ both polynomials are nonnegative and their product is at least $1-Ns$. If $1/N<s\le2/N$, at most one polynomial can be negative. If one is negative the other is between zero and one, so the product is still at least $1-Ns$. Since $e^s\ge1+s$, this proves the stated pointwise inequality. Multiplying by $e^{-s}$ and averaging gives the bound. The coefficient N+1 is sharp for weak displacements, because $e^{-s}L_N(x)L_N(y)=1-(N+1)s+O(s^2)$.

## The sharp two-phonon curve

For N=2 and measured vacuum survival $v\ge1/2$, the tight bound over all joint force distributions is

$$ K_2\ \ge\ v\left[1+2\log v+\frac12(\log v)^2\right]. $$

To see the optimum, set $p=xy$. At fixed s,

$$ L_2(x)L_2(y)=1-2s+\tfrac12s^2+(3-s)p+\tfrac14p^2. $$

For $s\le3$ the minimum is at $p=0$, which means the kick is all in one mode. In terms of the individual vacuum survival $g=e^{-s}$, the minimal transfer there is $f(g)=g[1+2\log g+(\log g)^2/2]$. Its second derivative is $(3+\log g)/g\ge0$ on $[e^{-3},1]$. A tangent at any $v\in[1/2,1]$ also lies below the transfer for $g<e^{-3}$. Indeed its slope is positive and its value at $e^{-3}$ is at most the tangent from $v=1/2$, about −0.596. The transfer for $g<e^{-3}$ is at least $-\sqrt g\ge-e^{-3/2}$ by unitarity. The tangent is therefore a lower bound for every displacement pair. Averaging it at fixed mean g proves the curve. A deterministic kick in one mode of squared magnitude $-\log v$ attains it.

If only 1% of vacuum controls exit the vacuum, at most 2.985% of the two-phonon phase can be lost through such forces. Conversely, reducing the transferred phase to 0.1 of its original value requires **at least 37.89%** of the paired vacuum controls to exit the vacuum. These are predictions for matched control runs, not values extracted from the steady-state thermal occupation of an existing experiment. A certified vacuum-exit upper limit and an independently measured phase lower limit or upper limit can be compared directly at each hold duration.

## Close a separate loophole from fluctuating frequency

A stochastic change in oscillator stiffness can produce phase even when the empty receivers stay empty. With arbitrary linear forces and number-diagonal frequency shifts, each realization has the form $D_L(\alpha_L)D_R(\alpha_R)R_L(\theta_L)R_R(\theta_R)$, again up to a global phase. Here $R_j(\theta_j)=\exp(-i\theta_j a_j^\dagger a_j)$. The K integrand acquires $e^{-iN\theta}$ with $\theta=\theta_L-\theta_R$, while the vacuum probability is unchanged. If the rotations alone are measured, $1-\cos(N\theta)\le N^2(1-\cos\theta)$ ties any proposed N-phonon phase loss to an ordinary one-phonon Ramsey phase. It remains true for non-Gaussian frequency noise.

The test can also use the measured one-phonon transfer $K_1$ in the presence of the same forces. Let $F_N=e^{-s}L_N(x)L_N(y)$, which is real and at most one, and $K_N=\mathbb E[F_N e^{-iN\theta}]$. The general force bound gives $|\mathbb E[e^{-i\theta}]-K_1|\le2(1-v)$. Combining the trigonometric inequality with $1-F_N\cos(N\theta)\le (1-F_N)+(1-\cos(N\theta))$ yields

$$
1-\operatorname{Re}K_N
\ \le\ (N+1+2N^2)(1-v)+N^2(1-\operatorname{Re}K_1).
$$

This joint bound allows fluctuations in force and frequency on the same trials. The phases are relative to the same calibrated oscillator clocks. One can remove a common deterministic relative phase if the N-phonon correction is N times the one-phonon correction. At unit vacuum survival the frequency-only inequality is recovered exactly.

Run the vacuum, single-phonon and two-phonon settings in a common hold sequence after [coherent energy deposition](mechanical-deposition-selection.md). Monitor number relaxation separately. For example, calibrated pure loss before a displacement reduces the initial phase by $(\eta_L\eta_R)^{N/2}$ for fixed mode transmissions $\eta_L,\eta_R$, while leaving the vacuum input available for the same force test. The bounds address occupation-independent forces and number-diagonal frequency shifts on harmonic modes. A failure of the bounds after those controls would require a physical process outside that class. Candidate processes would then have to specify an additional interaction or an outcome-generating rule and predict its distinct signal. A noise process that depends on the state being measured, ordinary uncontrolled dissipation, and independent sharp projection all require separate tests.

Run `python colored_force_vacuum_check.py` with NumPy and SciPy. The verifier checks the general bound and its sharp slope, solves the two-phonon optimization over displacement mixtures, and reproduces the phase cycle and combined inequality for correlated non-Gaussian drives.

The [passive propagation and threshold test](passive-phonon-moment-selection.md) allows fluctuating mixing and vacuum loss, and adds an explicit low-occupation reference that bounds a lasting selection flag even for nonlinear channels.
