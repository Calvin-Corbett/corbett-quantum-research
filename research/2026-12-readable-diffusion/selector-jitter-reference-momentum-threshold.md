# A reference pointer for a jittered continuum clock

A reference pointer can track a large unknown common shift well enough to recover fine timing. The limiting width depends on the covariance of the shift seen by the signal and reference and on the total available pointer momentum variance. The bound below applies to arbitrary joint preparations and measurements. A correlated Gaussian pair approaches it, and the actual read can use position measurements and a weighted subtraction. The [finite-aperture comparison](selector-jitter-reference-finite-aperture.md) gives the constrained timing precision and the capture requirement when the shared motion can take the pair outside the reader.

This extends the [unobserved-shift calculation](selector-jittered-pointer-clock-resolution.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Take all positions in the same units as the latent time $r$, with $\hbar=1$. After the slot-dependent calibration is undone, the private pointer state is displaced along a nonzero known vector $d$. The signal-only encoding with one reference has $d=(1,0)^T$. Superimpose an unobserved centered Gaussian displacement of covariance $N\ge0$ across the accessible modes. The shift can be singular, as it is when both pointers move by exactly the same amount. The model gives the receiver all reference modes for one read. Any extra information about the shift drawn from other events would have to be included as further reference data. Additive Gaussian displacements are standard. [Holevo and Werner](https://doi.org/10.1103/PhysRevA.63.032312).

## 1. A sharp width under a total momentum budget

Write $T(q)=\exp(-i q^T P)$ for the translation on the $n$ pointer positions, and suppose the input satisfies $\sum_{j=1}^n {\rm Var}(P_j)\le K^2$, where $K>0$. This is a kinetic variance budget in the carrier frame. An input can be mixed, and the receiver can retain ancillary systems. Define
$$
 \epsilon=\frac{1}{4K^2},\qquad
 V_*=\frac{1}{d^T(N+\epsilon I)^{-1}d}.
                                                               \tag{1}
$$
For every allowed input, the pointer trace distance, in the convention $D=\tfrac12\|\rho-\rho'\|_1$, obeys
$$
 D(\rho_r,\rho_{r'})\le \frac{|r-r'|}{2\sqrt{V_*}}.              \tag{2}
$$
The corresponding infinitesimal fidelity bound is sharp in the limit of correlated Gaussian preparations. The same $V_*$ is the infimum noise variance of an achievable Gaussian position readout under the kinetic budget.

To prove the bound, factor $N=BB^T$ and use a standard Gaussian $g$ over the real noise coordinates $z$. Purify the input to a vector $\psi$ if necessary. For a fixed vector $a$ in the noise coordinates, an output purification has wavefunction
$$
  \Psi_r(z)=\sqrt{g(z-ra)}\,T(r(d-Ba)+Bz)\psi .
$$
Tracing the noise coordinate gives the required translation mixture by changing the integration variable to $z-ra$. Remove the global phase due to $\langle(d-Ba)^T P\rangle$. The squared norm of the derivative is then
$$
 \|\partial_r\Psi_r\|^2
 =\frac{\|a\|^2}{4}+
       {\rm Var}\bigl((d-Ba)^T P\bigr)
 \le \frac{\|a\|^2}{4}+K^2\|d-Ba\|^2 .
$$
The amplitude derivative has a real coefficient. Its cross term with the imaginary translation derivative vanishes. The variance bound uses the positive momentum covariance with trace at most $K^2$. The squared speed is constant in $r$. Minimizing the last expression gives $1/(4V_*)$, since
$$
 \min_a\{\|d-Ba\|^2+\epsilon\|a\|^2\}
       =\epsilon\,d^T(BB^T+\epsilon I)^{-1}d .
$$
The norm distance between the purifications is bounded by the integrated speed, and partial trace cannot increase trace distance. This proves (2), including for singular $N$. The same purification overlaps bound the infinitesimal Bures distance. The noise-coordinate optimization is a displacement version of the variational purification method in quantum metrology. [Escher et al.](https://arxiv.org/abs/1207.3307), [Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042).

For sharpness take the real measurement vector
$$
 w=V_*(N+\epsilon I)^{-1}d,\qquad w^T d=1.
$$
A real pure Gaussian can put $(1-b)K^2$ of its kinetic variance along the unit vector $w/\|w\|$ and share the rest among the perpendicular directions, for $0<b<1$ and $n>1$. Its intrinsic position variance in that direction is $\epsilon/(1-b)$. After the shift, the scalar position read $w^T q$ has mean $r$ and variance
$$
 V_b=w^TNw+\frac{\epsilon\|w\|^2}{1-b}
       \le \frac{V_*}{1-b},\qquad V_b\downarrow V_*
                      \ \text{as } b\downarrow0.              \tag{3}
$$
For one mode the full kinetic budget goes into the sole direction and the optimum is attained. The multimode limiting construction uses broad unused position directions. With a fixed positive $b$ it already gives a uniform constant-factor width using finite input widths.

One can also see the exact fidelity for any such real Gaussian preparation. If $S$ is its positive intrinsic position covariance and $C=S+N$, its output density kernel in the position basis is
$$
 g_C((q+q')/2-rd)
  \exp[-(q-q')^T S^{-1}(q-q')/8],
$$
where $g_C$ is the centered Gaussian density of covariance $C$. Factor out $\sqrt{g_C(q-rd)g_C(q'-rd)}$. The remaining factor is independent of $r$ and is the overlap of normalized vectors $e_q(k)=e^{ik^Tq}$ in the Gaussian measure of covariance $(S^{-1}-C^{-1})/4$. This yields purifications whose overlap is the classical Bhattacharyya coefficient of the position observations. Monotonicity under the position measurement supplies the reverse fidelity bound. The exact root fidelity is therefore
$$
 {\cal F}^{1/2}(\rho_r,\rho_{r'})
       =\exp[-(r-r')^2 d^T C^{-1}d/8].
$$
As $b\downarrow0$ the classical width from (3) and the all-POVM speed bound squeeze the Gaussian's infinitesimal fidelity coefficient to the value in (1). Gaussian displacement estimation with fixed covariance is established. [Jozsa](https://doi.org/10.1080/09500349414552171), [Monras](https://arxiv.org/abs/1303.3682).

## 2. What this means for a continuum bin record

Retain the independent calibrated release slot $|w_{\rm slot}(r)\rangle$, coherent or dephased. On a uniform block of $m\ge2$ bins of width $\Delta$, assume $\Delta\sup_r\|w_{\rm slot}'(r)\|\le1/2$, as occurs for a fixed normalized aperture when $\Delta/h\to0$. The [bin-boundary pairing argument](selector-jittered-pointer-clock-resolution.md#1-the-condition-for-high-fidelity-bins) applies using (2). Pair two points at distances $u\le\min(\Delta,\sqrt{V_*})/4$ from opposite sides of an interior boundary. The pointer and slot contributions to trace distance are each at most $1/4$. The sum of bin errors for the pair is at least $1/2$. Integrating on the disjoint strips gives the all-receiver lower bound
$$
 e_*\ \ge\ \frac{m-1}{8m}\min\{1,\sqrt{V_*}/\Delta\}.
$$
Measuring the Gaussian output in (3) and assigning the scalar position estimate to its bin gives error $\mathbb E\min\{1,\sqrt{V_b}|Z|/\Delta\}$ for standard normal $Z$. Thus, when the preparation can be chosen under this budget, vanishing bin error is possible precisely when $\sqrt{V_*}=o(\Delta)$. The bound concerns the finite-prior bin decision for a single read. [Helstrom](https://ntrs.nasa.gov/citations/19710027625).

At fixed noise covariance as $K\to\infty$, (1) separates two cases. A component of $d$ in the null space of $N$ gives a usable coordinate free of that noise. If $d$ is entirely in the range of $N$, the limiting variance is $(d^T N^+d)^{-1}>0$, with $N^+$ the inverse on the range. This includes the case in which a nominal reference senses the same signal displacement in the same proportion as the jitter. A reference helps when the signal and jitter displacements can be distinguished.

## 3. One reference and incomplete cancellation

Take $d=(1,0)^T$ with equal shift variances $\tau^2$ and shift correlation $\rho$ between signal and reference. With neither shift directly recorded, (1) is the Schur complement
$$
 V_*=\epsilon+\tau^2(1-\rho^2)+
                \frac{\rho^2\tau^2\epsilon}{\tau^2+\epsilon}.
                                                               \tag{4}
$$
Thus a perfectly common shift has $V_*=\epsilon+\tau^2\epsilon/(\tau^2+\epsilon)$ even as $\tau\to\infty$. The optimized read becomes a difference of the two positions. In the large-jitter regime the width approaches $\sqrt{2\epsilon}=1/(\sqrt2 K)$. With imperfect tracking the term $\tau^2(1-\rho^2)$ survives any increase of the momentum budget. The criterion for a vanishing bin error here is exactly $\epsilon=o(\Delta^2)$ and $\tau^2(1-\rho^2)=o(\Delta^2)$, since the last term in (4) is at most $\epsilon$.

Independent preparations give a useful comparison at perfect correlation. With separate momentum variances $K_s^2$ and $K_R^2$, the same purification optimization uses $K_s^2(1-a)^2+K_R^2a^2+a^2/(4\tau^2)$ for a scalar noise-coordinate shift in units of the common physical displacement. The resulting best width squared is
$$
 V_{\rm ind}=\frac{1}{4K_s^2}+
                   \frac{1}{\tau^{-2}+4K_R^2}.
$$
It is attained in the local fidelity comparison by independent minimum-uncertainty Gaussians and achieved as a readout variance by subtracting the conditional mean of the shift given the reference position. At total budget $K_s^2+K_R^2=K^2$, the variance is minimized by putting all the budget in the signal when $\tau^{-2}\ge4K^2$. In that case the reference can be omitted and the variance is $\epsilon+\tau^2$. For $\tau^{-2}<4K^2$ the optimal variance is $4/(4K^2+\tau^{-2})$, with $4K_s^2=(4K^2+\tau^{-2})/2$. In the limit of large common noise this yields width $1/K$, compared with $1/(\sqrt2 K)$ for the correlated preparation and $1/(2K)$ for a clean signal.

## 4. Independent numerical checks

I checked the two quadratic optimizations in (1)–(3) on 405 random noise matrices in dimensions two through seven, including matrices of deficient rank. The largest relative discrepancy was below $5\times10^{-14}$. For a separate check I discretized the two-mode Gaussian output kernel by Gauss–Hermite quadrature and computed the root fidelity by singular values. At separation $0.37$, common and partly correlated shifts gave $0.958715192654$ and $0.971142398797$, both agreeing with the Gaussian formula within $3\times10^{-15}$ across the quadratures tested.

The table uses $K=3$, $\tau=20$, $\Delta=1$, and $b=0.001$ in (3). For each correlation I simulated 350,000 prepared readouts with uniform within-bin times. The sampled error agreed with the corresponding Gaussian bin-error integral within $0.001$. The width column is the sharp bound (4), and the error columns describe the nearly optimal Gaussian position receiver.

| Shift correlation | Width $\sqrt{V_*}$ | Gaussian bin error | Sampled bin error |
|---:|---:|---:|---:|
| 0 | 20.000694 | 0.980058 | 0.980203 |
| 0.99 | 2.831078 | 0.860532 | 0.861129 |
| 0.99999 | 0.252097 | 0.201228 | 0.201163 |
| 1 | 0.235698 | 0.188153 | 0.189074 |
