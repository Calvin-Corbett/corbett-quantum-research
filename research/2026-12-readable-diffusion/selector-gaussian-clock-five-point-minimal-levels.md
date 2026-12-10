# Ten generator levels are necessary at the sharp five-point bounds

For the five-point kick grid with offsets $T=-1,-1/2,0,1/2,1$ and labels centered at $0,1$, ten populated generator values are necessary to attain either of the sharp results already established: the [first-order variance slope for exact readout](selector-gaussian-clock-sharp-five-point-variance.md) or the [quartic error coefficient at critical variance](selector-gaussian-clock-five-point-quartic-law.md). The ten-level constructions therefore have minimal level count at those optima. In fact an exact reader with at most nine levels needs variance at least $4\pi^2/a^2$. The lower count applies to asymmetric generator laws and to arbitrary receivers, including joint receivers with an untouched reference.

The reason is spectral concentration at two different scales. Four central values approach $\pm\pi/2,\pm3\pi/2$. The remaining six have magnitudes $y_i/a$ to leading order, with both signs forced for each of the three certified tail contacts $y_i$. Their populations are of order $a^3$. This is a dimension requirement at the optimal variance or error budget in the shift-only model of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Nine or fewer levels require inverse-square variance for exact readout

A direct rank bound gives a stronger penalty for exact readout at any variance. Group the populated momenta by their phase $\xi=\exp(-iap/2)$, and let $M$ count the distinct phases. The five within-label orbit states are consecutive powers of $\xi$, applied to the initial cyclic vector. Their span has dimension $\min(5,M)$ by the Vandermonde matrix of distinct phases. The other label has the same rank since its span is obtained by a unitary shift. Exact binary readout requires orthogonal spans. With at most nine generator values this forces $M\le4$.

When $M\le4$, the powers of $\xi$ isolate each phase group. Orthogonality is equivalent to a zero conditional average of $e^{-ip}$ within each group. Every one of its momenta therefore has conditional probability at most $1/2$, by the triangle inequality. Distinct momenta in a group differ by at least $4\pi/a$. For independent draws $P,P'$ within the group, $\Pr(P\ne P')\ge1/2$ because the sum of squared conditional probabilities is at most their largest value. The conditional variance satisfies
$
 \tfrac12\mathbb E(P-P')^2\ge \frac{4\pi^2}{a^2}.
$
Averaging the conditional variances gives the same lower bound for the whole probe. Thus ten values are already necessary for an exact grid reader with bounded variance as the kicks become narrow. The inverse-square bound for fewer levels is sharp along $a=4/(2m+1)$, using two equally populated momenta separated by $4\pi/a$. They have one within-grid phase and opposite phases across the two label centers. At $2/a\in\mathbb Z$, each phase group instead has constant $e^{-ip}$, so exact readout with at most nine values is impossible at any variance.

## Equality forces the tail onto the three contacts

Let $\mu_a$ be the original centered generator law, with no symmetry assumption. Purification preserves the generator probability law and grants the receiver extra access, so the argument can use its pure cyclic orbit. Consider either exact readers whose variance slope tends to $S_{\rm grid}=r^3 V_*$ or probes attaining the unrestricted critical error coefficient, with $r=\pi/2$ and $V_*=9.699796805084232\ldots$. For the critical case take equal label probabilities and offset weights $(7,32,12,32,7)/90$ as in the quartic law.

The earlier bounds applied to the symmetric average of $\mu_a$ and its reflection imply
$$
 \int_{|p|>R}p^2\,d\mu_a=O(a)
$$
uniformly for all sufficiently large fixed cutoffs $R$. Symmetrization leaves this second moment unchanged. It can use the two original receivers on the two orthogonal summands, so at the sharp coefficient its risk also has the sharp limit. For any such cutoff let $\Omega_{a,R}$ be the positive measure obtained from $p^2\,d\mu_a/a$ on $|p|>R$ by recording $(y,\zeta)=(ap,e^{ip})$. Use the compactified real line for $y$ and the unit circle for $\zeta$. Along a subsequence the $\Omega_{a,R}$ have weak limits for all sufficiently large integer $R$. As $R$ increases these limiting measures decrease, and any difference between two cutoffs is supported at $y=0$. Write $\Omega_\infty$ for the limit as $R\to\infty$.

Use the [verified five-point certificate](selector-gaussian-clock-sharp-five-point-variance.md#the-exact-contacts-and-their-certificate) with functions $U,Q$ and let
$$
 \mathcal S(y,\zeta)=1-U(y)\operatorname{Im}\zeta-Q(y)\operatorname{Re}\zeta .
$$
The slack is continuous and nonnegative. The verifier proves $U^2+Q^2<1$ except at the signed contacts $\pm y_i$. At positive contacts $U(y_i)=s_i$ and $Q(y_i)=0$, where $(s_1,s_2,s_3)=(1,-1,1)$. At negative contacts $U$ changes sign. Therefore the only zero-slack locations and phases are
$$
 (y,\zeta)=(y_i,i s_i),\quad (-y_i,-i s_i),\qquad i=1,2,3 .
 \tag{1}
$$

For exact readout, keeping the slack term in the [all-phase lower bound](selector-gaussian-clock-sharp-five-point-variance.md#a-lower-bound-that-permits-arbitrary-spectral-phases) gives
$$
 \liminf_{a\downarrow0}\frac{V(a)-3r^2}{a}
 \ \ge\ V_*r^3+\int\mathcal S\,d\Omega_R-O(1/R) .
 \tag{2}
$$
Here $\Omega_R$ denotes the weak limit at cutoff $R$. This is the same tail integration as in that bound, now with the equality $1-(2/\pi)J\operatorname{Re}\zeta=U\operatorname{Im}\zeta+\sum_k v_kG_k\operatorname{Re}\zeta+\mathcal S$. The fixed-cutoff error arises from the lower-order terms of the pointwise witness on $|p|>R$.

For critical error, keep the same term in the [quartic tail bound](selector-gaussian-clock-five-point-quartic-law.md#the-certified-grid-inequality-charges-for-the-cubic-term). The two limiting derivative overlaps $D_1,D_2$ for the symmetric experiment obey
$$
 \pi D_1-\frac{2}{\pi}D_2\ \ge\
 V_*\gamma+\int\mathcal S\,d\Omega_R-O(1/R).
 \tag{3}
$$
The polynomial tail coefficient is $\gamma$, and the slack integrand is invariant under reflection $(y,\zeta)\mapsto(-y,\bar\zeta)$, so its integral is the same for the original law. At the sharp critical coefficient the scalar minimizer is unique:
$$
 \gamma_0=\frac{Cr^3}{C+V_*^2/D}
          =0.2716250930545569\ldots,\qquad
 C=\frac{4}{15r^2},\quad D=3\pi^2+36.
$$
It is positive. Equality in the first-mode quadratic bound requires $\pi D_1-(2/\pi)D_2=V_*\gamma_0$. Any strictly larger value raises the required first-mode cost. Thus (2) and (3) each imply $\int\mathcal S\,d\Omega_\infty=0$. The full remaining scaled tail measure is supported on the six points (1). The slack is positive at zero and infinite scaled momentum as well.

## The original, possibly asymmetric tail has both signs

Let $E_i^+$ and $E_i^-$ be the energy masses of $\Omega_\infty$ at the positive and negative contacts in (1), and put $b_i^\pm=E_i^\pm/y_i^2$. These $b_i^\pm$ are the coefficients of the probabilities on the $a^3$ scale. The phase-weighted tail measure is
$$
 \tau_\infty=\sum_i i s_i(E_i^+\delta_{y_i}-E_i^-\delta_{-y_i}).
$$
For the original probe, use the same [high-mode finite differences](selector-gaussian-clock-five-point-quartic-law.md#the-high-label-modes-force-a-cubic-on-nine-differences), now allowing complex overlaps. This argument needs no symmetry: each wrong high-mode norm still goes to zero after scaling by $a^{-3/2}$. With $h=1/2$, the function
$$
 K(x)=\int \frac{e^{ixy}-1-i(x/h)\sin(hy)}{y^2}\,d\tau_\infty(y)
$$
agrees with a polynomial of degree at most three on the nine difference nodes $-4h,\ldots,4h$. The assertion passes from each fixed cutoff to $\Omega_\infty$ by weak convergence and the continuous bounded integral kernels. The exact-reader case also has vanishing high-mode wrong norms. Because $K(0)=0$ and $K(h)=K(-h)$, the sampled even part is quadratic and the sampled odd part is a multiple of $x^3-h^2x$.

The even part computed at the contacts is
$$
 K_{\rm e}(x)=i\sum_i s_i(b_i^+-b_i^-)[\cos(xy_i)-1].
$$
Eliminate the quadratic by evaluating at $kh$ and subtracting $k^2$ times the value at $h$, for $k=2,3,4$. The resulting cosine matrix has entries $y_i^2 G_k(y_i)$ and is invertible. Its invertibility is certified by the same interval determinant used to construct the cosine component of the exact certificate. Thus $b_i^+=b_i^-$ for each contact. This step uses the complex high-mode constraints of the original law, so it cannot be bypassed by choosing an asymmetric probe.

The odd part is real and equals
$$
 K_{\rm o}(x)=-\sum_i s_i(b_i^++b_i^-)
                 [\sin(xy_i)-(x/h)\sin(hy_i)] .
$$
Its cubic coefficient is $\gamma_0$ at the sharp critical error, since reflection averaging preserves this odd part. At the sharp exact-readout slope it is $r^3$ by the exact odd-difference constraints. For either case write the coefficient as $\gamma$. The invertible [sine interpolation matrix](selector-gaussian-clock-sharp-five-point-variance.md#a-finite-clock-attaining-the-lower-bound) then fixes
$$
 b_i^+=b_i^-=\frac{\gamma w_i}{2},
$$
where all three certified $w_i$ are strictly positive. Each scaled contact therefore must be populated.

## Counting levels and checking the scales

The original core converges weakly to the four atoms with weights $(1,3,3,1)/8$ at $-3r,-r,r,3r$. The pointwise witness fixes the possible support even for the asymmetric law. The limiting complex zeroth, mixed and first-mode cross overlaps vanish, imposing $\int e^{ip}(1,p,p^2)\,d\mu_*=0$. These conditions balance both signs and give the stated weights. The original tail and its symmetric average have the same uniform tail second-moment bound, so all those limits pass through the compact momentum cutoff.

Four disjoint fixed neighborhoods of the core therefore require four generator values. For small $a$ they are disjoint from six fixed scaled neighborhoods of the tail contacts. On each of the latter, the probability divided by $a^3$ tends to $\gamma w_i/2$ by the energy-measure limit and division by $y^2$. Thus every near-optimal sequence in either case requires at least ten populated values for all sufficiently small widths. A sequence limited to nine values must have a strictly larger lower limit of the relevant slope or normalized error. Otherwise an optimizing subsequence would realize the ten disjoint populations. The existing ten-level constructions realize these populations with just one value in each neighborhood.

In the variance crossover, (3) has the additional $+\lambda$ on its left side. The same argument applies whenever the optimizer of the quartic law has positive $\gamma$ and the penalty $V_*\gamma-\lambda$ is positive. At the upper endpoint $\lambda=V_*r^3$ it also applies to sequences with quartic coefficient zero, since then $\gamma=r^3$ and $D_1=D_2=0$.

An independent high-precision calculation gave determinants $-3.9864517127$ for the signed sine interpolation matrix and $-0.0133275137$ for the cosine matrix after dividing each column by $y_i^2$. The per-sign populations divided by $a^3$ are approximately $(1.152838152,\ 0.016714994,\ 0.003250783)$ at critical error and $(16.44970385,\ 0.23850417,\ 0.04638502)$ at the sharp exact-readout slope. The interval certificate gives the strict contact and positivity checks used in the proof. [Helstrom, quantum detection theory](https://ntrs.nasa.gov/citations/19710027625).
