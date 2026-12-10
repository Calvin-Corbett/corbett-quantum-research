# When does a position hit have to use the squared-norm probabilities?

**Result.** Given the normalized state change for a Gaussian position hit, preserving the ordinary position probabilities when the hit location is ignored fixes the distribution of that location. This holds for each incoming wavefunction, even if the alternative law is allowed to be nonlinear in the state or to assign probability to individual points. A detector with a band-limited position profile gives a counterexample to extending this conclusion to every profile. It admits two completely positive instruments with the same normalized state at every location and the same unread channel, yet with different location frequencies and different errors in reading a prepared branch.

## 1. What the previous calculation assumed

The [redundant-pointer calculation](redundant-moving-pointer-outcomes.md) specified both where individual hits occurred and how they changed the state. It used the usual squared-norm weighting for a GRW-type hit. Here the time of a hit is given, and free evolution before the hit is absorbed into the normalized incoming state $\psi\in L^2(\mathbb R)$. Let $F_y=f(Q-y)$ for real bounded $f$, with $\int f^2=1$. Write
$$
 m_\psi(y)=\|F_y\psi\|^2,\qquad
 \psi_y=F_y\psi/\sqrt{m_\psi(y)}.
$$
The normalized state $\psi_y$ is stipulated on marks where $m_\psi(y)>0$. Let $q_\psi(dy)$ be an unknown probability law supported on those marks. The ordinary squared-norm law $q_\psi(dy)=m_\psi(y)\,dy$ is a solution to the condition below because the translated profiles satisfy $\int F_y^\dagger F_y\,dy=I$.

The general fact that unread quantum evolution admits different trajectory descriptions is established. Localization dynamics with the GRW mark probabilities is also established. The question here keeps the normalized state change fixed at the same calibrated location in all candidate models. [Ghirardi, Rimini and Weber](https://doi.org/10.1103/PhysRevD.34.470). [Tumulka, GRW point processes](https://arxiv.org/abs/0711.0035). [Wiseman and Diósi, diffusive quantum trajectories](https://arxiv.org/abs/quant-ph/0012016).

## 2. Gaussian hits uniquely determine the mark law

**Assumptions.** Let $g_s=f^2$ be a centered Gaussian density of variance $s^2>0$. Require only that averaging the conditional post-hit states over the unknown mark law preserve the position distribution of $\psi$:
$$
 |\psi(x)|^2
 \int g_s(x-y)\frac{q_\psi(dy)}{m_\psi(y)}
 =|\psi(x)|^2
 \quad\text{for almost every }x .
 \tag{1}
$$
The ordinary position probabilities are represented by $|\psi(x)|^2$ here. Equation (1) is a position-marginal condition, weaker than specifying the full unread channel. The word preserve refers to the instantaneous hit, with Hamiltonian motion excluded from the comparison. We do not require the unknown law to have a density.

**Derivation.** The function $m_\psi$ is continuous and strictly positive since it is the Gaussian convolution of $|\psi|^2$. Define the locally finite positive measure $\mu(dy)=q_\psi(dy)/m_\psi(y)$. Where $\psi$ is nonzero, (1) gives $\int g_s(x-y)\mu(dy)=1$ almost everywhere. After removing the Gaussian factor in $x$, this is the bilateral Laplace transform equality
$$
 \int e^{t y}e^{-y^2/(2s^2)}\,\mu(dy)
   = \sqrt{2\pi}\,s\,e^{s^2t^2/2},\qquad t=x/s^2 .
 \tag{2}
$$
The set of real $t$ where (2) holds has positive Lebesgue measure. Choose $t_-<t_+$ in that set with a positive-measure subset between them. At both endpoints the integral on the left is finite. On the complex strip $t_-<\operatorname{Re}t<t_+$ it is holomorphic, by domination using the two endpoint exponentials and, for differentiation on compact subsets, the slack to those endpoints. The identity theorem extends (2) to the entire strip because its real equality set has an accumulation point inside.

For $t_0\in(t_-,t_+)$, equality at $t=t_0+iu$ for every real $u$ is equality of the Fourier transforms of the finite measures $e^{t_0y-y^2/(2s^2)}\mu(dy)$ and $e^{t_0y-y^2/(2s^2)}dy$. Fourier uniqueness gives $\mu(dy)=dy$. Thus
$$
 \boxed{q_\psi(dy)=\|f(Q-y)\psi\|^2\,dy.}
$$
The transform argument uses the completeness of Gaussian translates, applied here to a locally finite measure and using only the positions supported by the given input. The usual completeness argument for exponential families is classical. [Lehmann and Scheffé](https://doi.org/10.1007/978-1-4614-1412-4_23).

This implication removes a separately adjustable weighting in the exact Gaussian model after the ray and the position-marginal law are fixed. The hit itself, its Gaussian profile, and its actual record are still assumptions. The result compares models of the conditional state evolution given a mark.

## 3. Two different record laws with exactly the same unread channel

Take $f$ real and even with spatial Fourier transform supported in $[-B,B]$ in angular-wavenumber units. Use a smooth position profile with finite position and derivative norms. One explicit choice in dimensionless position units is $f(x)=\sqrt{3/(2\pi)}(\sin x/x)^2$, with the removable limit at zero and $B=2$. Choose $k>2B$, $0<\epsilon<1$, and $w(y)=1+\epsilon\cos(ky)$. Compare the ordinary and reweighted instruments
$$
 \mathcal J_0(dy)[\rho]=F_y\rho F_y\,dy,\qquad
 \mathcal J_\epsilon(dy)[\rho]=w(y)F_y\rho F_y\,dy .
 \tag{3}
$$
They have the same normalized post-hit state at every $y$ of positive probability. The unread channel of either can be computed on the position kernel. At fixed $x,x'$, the product $f(x-y)f(x'-y)$ as a function of $y$ has Fourier support in $[-2B,2B]$, by the convolution of the translated profile spectra. The $k$ Fourier coefficient therefore vanishes:
$$
 \int \cos(ky)f(x-y)f(x'-y)\,dy=0 .
$$
It follows that $\int\mathcal J_\epsilon=\int\mathcal J_0$ as completely positive, trace-preserving channels. Normalization also follows directly by setting $x=x'$. Both are linear instruments with well-defined extensions to entangled inputs. They have the same correlations accessible to experiments on the unread system, with any reference, when the readout is discarded. Repeating either with the same Poisson hit clock and Hamiltonian gives the same unread master equation and mean heating. The reweighting specifies a spatial phase reference. It does not have full translation covariance for the emitted mark. If full marked translation covariance is also imposed in the state-independent scalar family (3), $w(y+a)=w(y)$ for every translation $a$ almost everywhere, which forces a constant.

The distinction has an explicit detector implementation. Couple a fresh meter coordinate to $Q$ through the standard von Neumann unitary $\exp(-iQ\otimes P_{\rm m}/\hbar)$, preparing the reflected profile $f(-y)$ on the meter. The conditional wavefunction of the meter lies in the band-limited subspace with projector $P_B$ because translating its input does not change Fourier support. The standard meter uses its coordinate measurement. Alternatively apply the isometry $v(y)\mapsto\sqrt{w(y)}v(y)$ on $\operatorname{Ran}P_B$ before that measurement. This is an isometry since $P_B w P_B=P_B$ by the same Fourier separation, also for superpositions. Equivalently, measure the normalized POVM $P_B w(y)E_{\rm m}(dy)P_B$ on that subspace, where $E_{\rm m}$ is the meter coordinate spectral measure. This uses a local meter readout with the extra spatial reference. The record can be copied once read using the ordinary instrument formalism. Like the [earlier Weyl-probe example](../2026-12-readable-diffusion/weyl-record-instrument.md), the apparatus interaction and the readout are both part of the prescription. The present construction matches the conditional state at each record as well as the unread channel. It presupposes a meter read and its ordinary probability rule. [Ozawa, continuous quantum measuring processes](https://doi.org/10.1063/1.526000).

### How to tell them apart with an actual record

Since $m_\psi=f^2*|\psi|^2$ has Fourier support in $[-2B,2B]$, all nonzero integer Fourier coefficients of $kY\bmod 2\pi$ vanish for the ordinary instrument. Its phase on the circle is uniform. Under $\mathcal J_\epsilon$ the phase density is $(1+\epsilon\cos\phi)/(2\pi)$. In particular the mean of the recorded $\cos(kY)$ is $0$ or $\epsilon/2$, and the total variation distance of the full mark laws is exactly $\epsilon/\pi$ for every normalized input. The density ratio depends only on the phase, so this phase test retains the full distance. At repeated hits the same phase law holds conditional on the past and at the given hit time, so the phases alone form an independent sample under either model.

The difference can also affect discrimination of two physical branches. Use equal priors and mark densities $m_0(y)=m(y+a)$ and $m_1(y)=m(y-a)$, for an even and nonconstant $m=f^2*|\psi|^2$. Choose $a>0$ where $m'(a)\ne0$. The optimal assignment of a given record uses the same likelihood ratio in (3) because the multiplier cancels. The average errors differ by
$$
 e_\epsilon-e_0=\frac{\epsilon}{2}\int\cos(ky)\min(m_0(y),m_1(y))\,dy .
 \tag{4}
$$
The minimum is integrable and even, and has a corner at $y=0$ because the two functions there have opposite nonzero derivatives. Its Fourier transform therefore cannot be supported in $[-2B,2B]$, since a function with compact Fourier support would be smooth by Fourier inversion. For at least one $k>2B$ the cosine integral in (4) is nonzero. The same unread system dynamics and normalized state at each hit location thus permit different mean success rates for selecting a branch from the record.

## 4. Near agreement of the unread Gaussian channels is insufficient

Return to the positive Gaussian amplitude and let $q_\psi^\epsilon(dy)=w(y)m_\psi(y)\,dy/Z_\psi$, with $Z_\psi$ the total mass. This change preserves the normalized state at a given mark. It generally gives a nonlinear law on input states, so this section is a stability test of the state-by-state inverse problem, with no claim that the alternative is an exact quantum instrument. Write $\mathcal T_0(\rho)=\int F_y\rho F_y\,dy$, $U_k=e^{ikQ/2}$, and $\alpha=e^{-s^2 k^2/2}$. Completing the square in the product of the two Gaussian amplitudes gives a kernel multiplier $\alpha\cos(k(x+x')/2)$ relative to the ordinary unread channel. The unnormalized output is consequently
$$
 \mathcal T_0(\rho)+\epsilon\alpha\,\frac{U_k\mathcal T_0(\rho)U_k+
                  U_k^\dagger\mathcal T_0(\rho)U_k^\dagger}{2}
$$
for $\rho=|\psi\rangle\langle\psi|$. The norm of the added term in trace norm is at most $\epsilon\alpha$ by unitary invariance of that norm, and $|Z_\psi-1|\le\epsilon\alpha$. The normalized output has trace distance at most $\epsilon\alpha/(1-\epsilon\alpha)$ from the ordinary output. Meanwhile the total variation between the two readable mark laws tends to $\epsilon/\pi$ as $k\to\infty$ at fixed $\epsilon$, since $\int m_\psi(y)|\cos(ky)|\,dy\to2/\pi$ by the Fourier series of the absolute cosine and the Riemann–Lebesgue lemma. Thus exact Gaussian uniqueness does not give a robust bound on record-law error from approximate unread data alone. A record resolving the relevant spatial scale directly tests the difference.

## 5. Independent checks and scope

Direct quadrature in position space used the explicit squared-sinc amplitude in §3 with $B=2$, $k=5$ and $\epsilon=0.6$. At five pairs of positions, refining the window to $[-512,512]$ and spacing to $0.0025$ gave a maximum unread kernel difference below $5.0\times10^{-13}$. An in-band control at $k=1$ gave a maximum difference of $0.43125$. The mark-law check integrated the sinc profile against Gaussian incoming position densities of variance $0.25^2$ with centers $\pm1$, using 48-node Gaussian quadrature for the convolution. The resolved phase means were within $4\times10^{-9}$ of 0 and 0.3, and the full mark-law distance was $0.190986$ to six significant figures. The equal-prior branch errors were about $0.12177$ and $0.13025$ in direct quadrature, an increase of about 0.85 percentage points. The recorded statistics provide an apparatus-level comparison. The examples are synthetic.

A separate Gaussian check directly integrated the tilted Gaussian position kernel at $s=1$ and $k=1,3,6$. The resulting coefficients agreed with $e^{-k^2/2}\cos(0.4k)$ to within $3\times10^{-16}$. At $k=6$ an input Gaussian with position standard deviation $0.8$ had a mark-law distance of $0.190986$ while the exact unread trace-distance bound was below $9.2\times10^{-9}$.

The Gaussian theorem explains how the assumed conditional change and position statistics constrain the random choice of a location. The detector counterexample shows why an outcome mechanism needs a specified readable record, even when the same conditional rays and exact unread dynamics are known. Both detector versions use the standard probability rule for their specified POVM. The remaining measurement question is what physical dynamics makes a single mark actual in the first place and fixes the relevant readout for a concrete apparatus.
