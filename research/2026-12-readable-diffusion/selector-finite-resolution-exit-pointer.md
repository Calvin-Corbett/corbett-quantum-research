# A finite-resolution Hamiltonian pointer for the outgoing clock

A finite-duration local coupling can write the outgoing time label into a physical pointer in a detached detector guide. The pointer has finite position width and positive kinetic energy. The joint feedback instrument still converges at the linear continuum rate, even when the controller responds discontinuously to the reported time. The comparison uses the same observed label in the point model. A separate test of the latent crossing coordinate can distinguish the two controllers even as the pointer narrows.

This extends the [dispersive source and detector transfer](selector-compact-dispersive-exit-feedback.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The position-times-pointer-momentum coupling is a standard finite-duration measurement interaction. Here the pointer is attached to each captured quantum and the comparison keeps the exact reported times, channel marks, feedback outcomes and terminal emitter state. [Apel, Curilef and Plastino](https://www.sciencedirect.com/science/article/abs/pii/S0003491615000226), [Silva et al.](https://arxiv.org/abs/1408.2272).

## 1. Local transduction and resource scales

Use the vacuum source of width $\epsilon$, fixed duration $T$, bounded emitter matrices and spatially compact guide transfer pulses of the dispersive construction. The live and auxiliary guides have quadratic spatial dispersion with effective mass $M$. The source is driven at the corresponding carrier for speed one. System-only interventions occur at at most $s$ prescribed times. Feedback may depend measurably on the whole previous detector record.

Let $t_j=jh$, $r_j=t_j-\delta$ and $\delta\ge\epsilon$. Transfer to fresh guide $j$ over a duration $\tau$ as in the preceding construction. Its one-particle space now includes an internal pointer with coordinate $y$ and momentum $p_y=-i\partial_y$. The local transfer rotation couples the live guide to the auxiliary subspace with pointer wavefunction $\phi_\sigma(y)$, initially of position width $\sigma$. This gives a bounded one-particle transfer on each spatial fiber just as for the guide rotation. After transfer disconnect the guide from the live source, and use a second pulse of duration $\kappa$, with $\tau+\kappa<h$, to translate its pointers.

Write $\xi_j(r)=(r-r_j)\chi((r-r_j)/h)$ for a smooth cutoff $\chi$ equal to one on $[-3,0]$ and compactly supported in $(-4,1)$. As before, $r=t-x$. During the second pulse use the one-particle term
$$
 \lambda_j(t)\left[\frac{\kappa}{2m}p_y^2+\xi_j(t-x)p_y\right],
 \qquad \lambda_j\ge0,\quad \int\lambda_j(t)dt=1 ,
\tag{1}
$$
where $m$ is the pointer mass and the envelope is supported in $[t_j+\tau,t_j+\tau+\kappa]$. The interaction is spatially compact. Only the free internal pointer term is present outside that compact coupling region. The two terms in brackets complete a square, with lower bound $-m\xi_j(t-x)^2/(2\kappa)$. A positive gap per guide quantum can dominate the transfer norm and a constant times $m h^2/\kappa^2$. The source form, bounded by a multiple of $(N+1)^{1/2}$ at fixed $\epsilon$, then leaves the full laboratory Hamiltonian semibounded. One can also construct the auxiliary pulse propagator by Fourier transform in $y$. At each pointer momentum it is the spatial Schrödinger propagator with a bounded, time-dependent multiplication term plus a scalar kinetic phase.

At the end of the second pulse, read the pointers of captured quanta in the detector interval $x\in[\delta+\tau+\kappa,\delta+3h+\tau+\kappa]$ without resolving $x$ inside that interval. Report each pointer as $u=r_j+y$, with its channel mark, and apply the feedback in order of $u$ within that release. The discarded guide has no subsequent coupling. This model uses a local Hamiltonian for transduction followed by an ideal read of the internal pointer. The operational report is continuous.

In the chiral comparison with zero spatial curvature, the latent coordinate $r$ of a captured photon is constant throughout the second pulse and lies in $(r_j-3h,r_j)$. Its pointer becomes
$$
 \widetilde\phi_\sigma(y-r+r_j),
 \qquad \widetilde\phi_\sigma=e^{-i\kappa p_y^2/(2m)}\phi_\sigma .
\tag{2}
$$
Thus $u=r+Z$, with $Z$ of density $\nu(z)=|\widetilde\phi_\sigma(z)|^2$. The pointer factor is independent of the source history at fixed latent label. For a real Gaussian amplitude whose position probability has variance $\sigma^2$, the reported jitter has variance
$$
 \sigma_{\rm out}^2=\sigma^2+\frac{\kappa^2}{4m^2\sigma^2},
 \qquad \overline z=\mathbb E|Z|=\sqrt{2/\pi}\,\sigma_{\rm out}.
\tag{3}
$$
The pointer kinetic energy per captured quantum in this reference is $1/(8m\sigma^2)$ and the translation preserves it.

## 2. Exact reports with arbitrary measurable feedback

The unrestricted chiral transfer has amplitude weights $w_j(r)=\beta_j(r)\prod_{\ell<j}\alpha_\ell(r)$, with $\sum_j|w_j(r)|^2=1$ on $[-\epsilon,T]$. Put $d_0=\delta+2h+\tau+\kappa$. A real label $r$ is released by $r+d_0$. The chiral count-resolved expansion at fixed latent labels $r_i$, reports $u_i$, channels and release indices $j_i$ has a common factor
$$
 \prod_i w_{j_i}(r_i)\widetilde\phi_\sigma(u_i-r_i).
\tag{4}
$$
The factor is the same for all chronological assignments of source insertions that yield the fixed output labels. A contracted photon lives only inside its source window, and therefore sees neither transfer nor pointer pulse. The unobserved coordinates $r_i$ can be retained in the purifying output of the measurement. Order the record amplitudes by $u_i$ for integration and attach the associated outcome registers to the individual reports. The actual feedback still runs in release order, with the stated within-release rule.

Lift the immediate point instrument to the same record space by multiplying each point amplitude at $u_i$ by (4), with dummy latent coordinates $r_i$ and release indices. Extend the weights outside the source range by an arbitrary additional slot of unit weight. Integrating the squared factors over $r_i$ and summing release indices gives one for each $u_i$. This lift has the ordinary point instrument as its observed marginal. The comparator uses immediate feedback at the observed $u_i$. It uses the same time arguments and feedback instruments as the physical controller along histories whose event order agrees.

The count expansion can now be compared using windows with unequal radii. At fixed $z_i=u_i-r_i$, the real vertices of both models, including feedback, lie within a radius $d_0+|z_i|$ of the point label $u_i$. A contracted label requires radius at most $d_0$. When these windows are pairwise disjoint and avoid the endpoints and the prescribed intervention times, the operator order agrees in both models. All matrix factors match and only the Hamiltonian durations shift. The difference in a product is bounded by its norm bound times a constant times the sum of the window radii. The integrated masses for real insertions and contracted pairs are still one and one half.

The exceptional volumes can be estimated before averaging over $z_i$. At fixed $z_i$, a real label $u_i$ ranges over $[0,T]\cup[-\epsilon+z_i,T+z_i]$, of total length at most $2T+\epsilon$; this covers either model's support. Failure to be in the interior common support implies proximity to an endpoint within the same window radius. A window of radius $q$ can hit an endpoint or prescribed time only on a set of length at most $2(s+2)q$. For any pair of labels with radii $q_1,q_2$, at fixed first label the overlapping range of the second has length at most $2(q_1+q_2)$. Bound both amplitudes by their absolute Dyson bounds on these exceptional sets and use the ordered-product difference elsewhere. In the integrated trace bound the squared prefactors in (4) sum over releases and give the product of the noise densities. The volume and duration estimates therefore use only the first absolute moments of the radii, at most $d_0+\overline z$ for a real label and $d_0$ for a contracted one. In the sums over real and contracted labels the factors $1/n!$ and $1/p!$ are as in the [sharp count comparison](selector-chiral-sharp-feedback-rate.md). The extra polynomial factors in $n,p$ from the union bounds are summable. This gives the uniform count-instrument estimate
$$
 \|\mathcal M_{\rm chiral,pointer}-\mathcal M_0\|_\diamond
 \le C_T\min\{1,(s+1)(d_0+\overline z)\}.
\tag{5}
$$
In particular, the error concerns the joint record of reports, channel marks, feedback outcomes and terminal quantum state. The latency and the noise enter through allowed changes of event order. No estimate of the form $\|\mathcal F_{u_i}-\mathcal F_{r_i}\|$ is invoked.

## 3. A bound for the dispersive device

Keep the same finite pointer pulses in the physical and zero-curvature models, including the pointer's kinetic term. The difference between the two retarded-frame generators is the spatial dispersion $d\Gamma(k_x^2)/(2M)$ on the live and unread guides. Use the same local readout instruments and detach each guide after its read. The pointer is measured in the internal coordinate, so there is no momentum regularity requirement on the measured guide after this cut.

In the chiral reference the active spatial labels occupy an interval of length at most $D=\delta+3h+\tau+\kappa$. The one- and two-annihilation pull-through identities for the dispersive comparison still hold. The passive transfer coefficient from live to a detector guide is now a vector in $L^2(dy)$. During transduction its $r$ dependence includes a factor $e^{-ib(t)\xi_j(r)p_y}$ with $0\le b(t)\le1$. The kinetic pointer factor is independent of $r$ and commutes with that shift. For the Gaussian pointers, $\|p_y^q\phi_\sigma\|\le C_q\sigma^{-q}$ for $q\le2$. With $\|\xi_j'\|_\infty\le C$ and $\|\xi_j''\|_\infty\le C/h$, the first- and second-derivative bounds on passive coefficients thus acquire at most $\sigma^{-1}$ and $\sigma^{-2}+h^{-1}\sigma^{-1}$, in addition to the aperture derivative bounds. This applies also during a partial pulse. The auxiliary vector norm is taken in $y$, so differentiating $r$ never differentiates an archived report from a previous detector.

Insert these estimates in the one- and two-annihilation moment argument of the [quadratic-dispersion construction](selector-compact-dispersive-exit-feedback.md#3-dispersion-depends-on-the-field-still-in-use). For the second derivative in one spatial coordinate the norm bound has weight $\sqrt D$, and for one derivative in each of two spatial coordinates it has weight $D$. The corresponding momentum moment gives
$$
 \|d\Gamma(k_x^2)\Psi_t\|
 \le C(\sqrt D+D)(\epsilon^{-2}+h^{-2}+\sigma^{-2})
$$
on the ideal reference. Taking Duhamel across the physical and comparison evolutions and using the common instruments at the cuts gives
$$
\begin{aligned}
 \|\mathcal M_{M,\rm pointer}-\mathcal M_0\|_\diamond
 \le{}& C_T\min\{1,(s+1)(d_0+\overline z)\}\\
 &+\frac{C_T}{M}(\sqrt D+D)(\epsilon^{-2}+h^{-2}+\sigma^{-2}).
\end{aligned}
\tag{6}
$$
This bound is uniform in the reference and the feedback choices, under the common coefficient bounds. For $h=\sigma=\epsilon$, $\delta=2\epsilon$, $\tau=\kappa=\epsilon/4$ and $m=\epsilon^{-1}$, the output jitter scale and $D$ are both $O(\epsilon)$. Choosing $M\ge\epsilon^{-5/2}$ retains the $O_T((s+1)\epsilon)$ joint instrument estimate. This is a sufficient scaling. The finite width and positive pointer kinetic energy are both included.

## 4. What a check of the latent coordinate would see

A different test would keep the latent $r$ in both experiments and ask whether feedback acted as if the meter had given $r$ itself. Consider a scalar source of rate $b^2$ with an independent qubit flag. Set the flag upon the first count exactly when $\sin(\pi v/\sigma_{\rm out})>0$, where $v$ is the label available to the controller. Compare $v=r$ with $v=u=r+Z$ for this test, retaining the same latent $r$. With a smooth first-count density the phase of $r/\sigma_{\rm out}$ becomes uniform modulo $2$ as the width tends to zero. For fixed $Z/\sigma_{\rm out}$ the mismatch fraction is its distance to the nearest even integer. With Gaussian noise, the limiting conditional mismatch is
$$
 \frac12\left(1-\frac{8}{\pi^2}
       \sum_{\substack{k\ge1\\ k\ {\rm odd}}}
          \frac{e^{-\pi^2k^2/2}}{k^2}\right)
 \simeq 0.497085 .
$$
This also follows by integrating the distance function against the standard normal density. With $b=0.8$ and $T=1$, a test that keeps the first latent mark and checks the flag has a limiting mismatch probability of about $0.234976$ after including the probability of a count. The noiseless controller has zero mismatch with its latent mark. Bounded rate makes first-count order changes within a vanishing release delay negligible in this scalar check. Uniform access to a distinct latent timestamp therefore needs an additional hypothesis.

For the pulse itself, a direct Fourier propagation of a Gaussian pointer with $\sigma=0.04$, $m=25$, $\kappa=0.023$ and shift $0.071$ gave the translated density with standard deviation $0.0416203$ predicted by (3). Six sampled density values agreed with the analytic formula within $5.1\times10^{-14}$ in the dimensionless check. Independently integrating the phase mismatch against the Gaussian gave $0.49708523949$, consistent with the Fourier series above.

The clock is now written into a finite-resolution physical degree of freedom by the detector Hamiltonian. The [stored-word construction](selector-stored-exit-clock-feedback.md) replaces intermediate pointer measurements with a scheduled Hamiltonian write and coherent controls. A terminal record read, an autonomous outcome law, and access to a hidden crossing beyond the report are separate questions.
