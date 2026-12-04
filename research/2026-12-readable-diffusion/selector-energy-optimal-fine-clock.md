# The energy cost of resolving a private clock bin

For a translation pointer with momentum variance at most $K^2$, the optimal fine-bin success on a large ring has leading coefficient $K$ times the bin width. This bound allows an arbitrary quantum receiver. It is reached asymptotically by a periodized exponential position amplitude. Compared at the same kinetic energy, the Gaussian benchmark reaches $\sqrt{2/\pi}$ of that coefficient. The sharp shape has infinite fourth momentum moment. If that moment is capped at $QK^4$, the best fine-bin coefficient loses order $1/Q$ for large $Q$.

This extends the [Gaussian fine-bin optimum](selector-optimal-subresolution-clock-decoding.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). It identifies the resource needed to improve private readout, and a regularity cost relevant to the finite-duration detector. The sharp spatial amplitude estimate is the Green-function form of a known Sobolev interpolation argument. The comparison here applies it to all binned quantum measurements, then adds a fourth-moment constraint. [Ilyin and Zelik](https://arxiv.org/abs/1303.0957), [Ilyin, Laptev and Zelik](https://arxiv.org/abs/1407.0675).

## 1. Optimize the pointer and the quantum receiver

Take a uniform latent time on a ring of circumference $L$, with $m=L/\delta$ equal bins of width $\delta$. The given encoding is a pointer translated by $e^{-irP}$, with momentum eigenvalues $\kappa_k=2\pi k/L$. An untouched auxiliary system is allowed. Write $a_k$ for the norm of the component of the pointer purification with momentum $\kappa_k$, so $\sum_k a_k^2=1$. Then $\bar p=\sum_k\kappa_k a_k^2$ and $\sum_k(\kappa_k-\bar p)^2a_k^2\le K^2$. Purification can only improve the receiver's success, so the bound below also covers mixed pointers without access to their purifier.

The [cyclic decoder bound](selector-optimal-subresolution-clock-decoding.md#2-a-bin-center-fourier-measurement), which also holds for momentum eigenspaces of higher multiplicity, gives
$$
 P_\star\le\frac1m\left(\sum_k a_k\right)^2 .
$$
For any $\lambda>0$, weighted Cauchy–Schwarz gives
$$
 \left(\sum_k a_k\right)^2
 \le(\lambda^2+K^2)\sum_k\frac1{\lambda^2+(\kappa_k-\bar p)^2}.
$$
Periodic summation of the Lorentzian expresses the last sum as
$\frac{L}{2\lambda}[1+2\sum_{j\ge1}e^{-jL\lambda}\cos(jL\bar p)]$.
It is largest at an allowed lattice mean. Therefore
$$
 P_\star\le \min\{1,\delta C_L(K)\},\qquad
 C_L(K)=\inf_{\lambda>0}
                \frac{\lambda^2+K^2}{2\lambda}\coth(\lambda L/2).
                                                               \tag{1}
$$
For $K=0$ the coefficient is $1/L$, as expected for a translation that has no effect on the pointer density.

For $K>0$, use the pure pointer with $a_k$ proportional to $(\lambda^2+\kappa_k^2)^{-1}$ and all phases aligned at the origin. Denote $S_j=\sum_k(\lambda^2+\kappa_k^2)^{-j}$. Its variance is $S_1/S_2-\lambda^2$, which equals
$$
 K_\lambda^2=\lambda^2\,
        \frac{\sinh(\lambda L)-\lambda L}{\sinh(\lambda L)+\lambda L}.
                                                               \tag{2}
$$
This follows from $S_1=(L/2\lambda)\coth(\lambda L/2)$ and $S_2=-S_1'/(2\lambda)$. The variance grows strictly from zero to infinity. Indeed, differentiating the expectation of $\kappa^2$ with respect to $\lambda^2$ yields minus twice its covariance with the decreasing function $1/(\lambda^2+\kappa^2)$. Let $\lambda_K$ be the unique value giving $K_\lambda=K$. The spectrum at $\lambda_K$ saturates the weighted inequality at that $\lambda$, so the infimum in (1) is attained there.

In position space this pointer is proportional to $\sum_{j\in\mathbb Z} e^{-\lambda_K|x+jL|}$. Its position density at zero is $C_L(K)$. With a position read followed by binning, the success is the integral of this noise density against the triangular weight $(1-|x|/\delta)_+$ on the ring for $\delta<L/2$. It follows that $P_{\rm pos}/\delta\to C_L(K)$ as $\delta\to0$. Thus (1) is sharp to leading order over both the pointer state and its quantum decoder. An exact finite-bin optimizer is a separate question.

For $KL\gg1$, (2) gives $\lambda_K=K(1+O(KL\,e^{-KL}))$ and $C_L(K)/K\to1$. On the line the normalized pointer amplitude is $\sqrt K e^{-K|x|}$. Its direct fine-bin success is
$$
 P_{\rm pos}=1-\frac{1-e^{-2K\delta}}{2K\delta}
            =K\delta-\tfrac23(K\delta)^2+O((K\delta)^3).
                                                               \tag{3}
$$
For a Gaussian with the same variance $K^2$ the leading coefficient is $\sqrt{2/\pi}K$ by the [optimal Gaussian calculation](selector-optimal-subresolution-clock-decoding.md#3-the-fine-bin-gaussian-coefficient). The possible fine-bin improvement from pointer shaping is therefore at most a factor $\sqrt{\pi/2}$ in the large-ring regime.

## 2. A limit from the pointer momentum needed by the dynamics

The exponential amplitude is in the first Sobolev domain and has finite kinetic form. Its cusp makes $\langle P^4\rangle$ diverge. This matters for the [finite-duration pointer comparison](selector-finite-resolution-exit-pointer.md), which bounds the vector norm of $P^2\phi$ as well as the momentum variance.

Assume $KL\ge8$ and center the momentum mean at zero. Write $Q=\langle P^4\rangle/K^4$. There are constants independent of $K,L,Q$ in this range such that the best fine-bin success coefficient at second moment at most $K^2$ and fourth moment at most $QK^4$ falls below $C_L(K)$ by a relative amount at least $c/(1+Q)$. For sufficiently large $Q$ this rate is attained up to constants.

To see the lower bound on the loss, set $\lambda=\lambda_K$, $b_k=(\lambda^2+\kappa_k^2)^{1/2}a_k$, and use $b_*$ for the positive vector given by the optimal Green function. Then $\|b\|\le\|b_*\|$ and the squared ratio of the overlap $\langle b,b_*\rangle$ to $\|b_*\|^2$ is the ratio of the achievable coefficient bound $(\sum a_k)^2/L$ to $C_L(K)$. By expanding the squared distance of $b$ and $b_*$, this relative coefficient loss is at least
$$
 \frac{\|b-b_*\|^2}{2(\lambda^2+K^2)} .
$$
For a band edge $\Lambda K$ with $\Lambda$ sufficiently large, the squared high-momentum tail norm of $b_*$ is at least $c K^2/\Lambda$. To bound it, sum $1/(\lambda^2+\kappa_k^2)$ on $\Lambda K<|\kappa_k|\le2\Lambda K$, then divide by $S_2\asymp L/K^3$. The corresponding tail of $b$ has squared norm at most $C Q K^2/\Lambda^2$, because $\kappa_k^2$ there can be bounded by $\kappa_k^4/(\Lambda K)^2$. Choose $\Lambda$ a sufficiently large constant times $(1+Q)$. The optimal tail then has at least twice the norm of the actual tail. Their squared difference gives the claimed $c/(1+Q)$ loss. The same argument bounds a mixed pointer by applying it to the momentum component norms of a purification.

For attainability in order, taper the optimal spectrum by an even smooth cutoff equal to one for $|\kappa_k|\le\Lambda K$ and zero for $|\kappa_k|\ge2\Lambda K$, then normalize. Choose the cutoff nonincreasing in $|\kappa_k|$, so the variance remains at most $K^2$. The omitted amplitude sum is at most $O(1/\Lambda)$ of its optimal value, while the fourth moment is $O(\Lambda K^4)$. With direct position readout of this smooth pointer, the fine-bin coefficient tends to its squared peak. Taking $\Lambda$ proportional to $Q$ with a small enough constant gives relative loss $O(1/Q)$ at the required fourth moment. This supplies smooth nearly optimal pointers and quantifies the accompanying growth in the derivative norm used by the physical model.

The [exact two-moment optimization](selector-smooth-pointer-exact-accuracy.md) gives the leading coefficient at every fixed fourth-moment budget and an explicit pointer compatible with the finite transduction.

## 3. Physical interpretation of the resource

For pointer mass $\mu$, the kinetic energy in fluctuations is $E_{\rm fluc}=K^2/(2\mu)$. Thus for large $KL$ a fixed positive success probability at shrinking $\delta$ requires energy of order at least $1/(\mu\delta^2)$. A mean momentum boost uses kinetic energy without increasing this variance. The statement concerns a translation pointer with a uniform prior and applies separately from the [coherent slot and pointer bound](selector-quantum-timing-resolution-bound.md), where the release slot can supply additional time information.

If several pointers are all translated by the same time, the generator is $\sum_i P_i$. The same ring bound applies to its variance, including for an entangled pointer and arbitrary readout. For independent pointers that variance is the sum of the individual variances. In general it is bounded by $(\sum_i\sqrt{\operatorname{Var}P_i})^2\le 2(\sum_i\mu_i)E_{\rm fluc}$, where the energy is now the sum of the individual fluctuation energies. Thus arbitrary correlations obey a bound in terms of the total pointer mass and kinetic fluctuations. This concerns multiple probes of the same tag.

## 4. Independent checks

I solved (2) and integrated the periodized exponential and its derivative in position space. At $KL=0.5,1,2,4,8,16$ the ratios $C_L(K)/K$ were $2.609599$, $1.639732$, $1.193917$, $1.029454$, $1.000657$ and $1.000000225$. The derivative norm and the independently integrated peak agreed with the variance and coefficient formulas to relative precision better than $10^{-10}$ in these cases.

At $L=1$, $K=12$ and $K\delta=0.05,0.025,0.0125,0.00625$, the ratio of the directly integrated position success to $\delta C_L(K)$ was $0.967479$, $0.983537$, $0.991717$ and $0.995846$. With compact quintic spectral tapers at multipliers $\Lambda=4,8,16,32,64$, the relative losses in the peak coefficient were $0.200162$, $0.104410$, $0.053135$, $0.026776$ and $0.013437$. The corresponding $\langle P^4\rangle/K^4$ values were $4.55646$, $11.41379$, $25.47661$, $53.77902$ and $110.47188$. These checks distinguish approaching the best energy-limited accuracy from keeping the higher derivative norm bounded.
