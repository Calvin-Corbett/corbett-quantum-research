# The continuum readout law for skewed kick profiles

Skew changes the optimal small-width error even when both kick intervals have the same support and the same second and fourth moments. It contributes through a third-moment correction to the quadratic label mode and through the relative skew of the two label profiles. For perfect readout, only the supports enter.

Normalize the distance between **conditional means** to $1$. The encoded kick for label $j$ is $j+aT_j$, with fixed prior $\pi_j>0$ and $\pi_0+\pi_1=1$. Assume $\mathbb E T_j=0$ and that the law of $T_j$ has full support $[\ell_j,u_j]$. A density is optional. Write the interval of offset differences as
$$
 [\ell_1-u_0,u_1-\ell_0]=[b-L,b+L].
$$
Here $L$ is its half-length and $b$ its midpoint relative to the mean separation. Put
$$
 \begin{gathered}
 r=\pi/2,\quad \kappa_c^2=3r^2,\quad
 m_j=\mathbb E T_j^2,\quad
 \beta_j=\mathbb E T_j^3/m_j,\quad
 s_j=\mathbb E T_j^4-m_j^2-m_j\beta_j^2,\quad
 c=(\beta_1-\beta_0)/2,\\
 \alpha_j=\pi_jm_j,\quad A=\alpha_0+\alpha_1,\quad
 H=\alpha_0\alpha_1/A,\quad D=\pi^2/A+3/H,\quad
 C=3(\pi_0s_0+\pi_1s_1)/r^2 .
 \end{gathered}
$$
For a generator variance cap $\kappa(a)^2=3r^2+\lambda a+o(a)$ the unrestricted optimum obeys
$$
 \boxed{\displaystyle
 \lim_{a\downarrow0} \frac{e_*(a,\kappa(a))}{a^4}
 =\min_{\gamma\ge0}\left\{
 \frac{\big[6L\gamma-\lambda-\frac6r(c(r^3-\gamma)+b\gamma)\big]_+^2}{D}
 + C(r^3-\gamma)^2\right\}.}
 \tag{1}
$$
Here $x_+=\max(x,0)$. This extends the [law for even profiles](selector-gaussian-clock-nonuniform-interval-law.md) in the shift-only clock of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). For even profiles $b=c=0$ in their mean units. The coefficient in (1) first vanishes at $\lambda=6Lr^3-6br^2$. This agrees with the [exact threshold](selector-gaussian-clock-exact-readout-variance-slope.md) after expressing the support interval in units of its midpoint separation $1+ab$.

## The compact witness and the signed tail

Use the pure cyclic orbit $\phi_j(p)=e^{-ijp}$. Symmetrize the centered generator law $\mu_a$ by a coherent direct sum with its reflection, using the original and conjugate receivers on the two summands. The label laws need not be even for this step. For the zeroth and first label modes write
$$
 \begin{aligned}
 v_j&=\phi_j M_j(ap),\qquad M_j(y)=\mathbb E e^{-iyT_j},\\
 w_j&=\phi_j p\,d_j(ap),\qquad
 d_j(y)=\frac{1}{m_j}\mathbb E\left[T_j^2\int_0^1 e^{-iyt T_j}\,dt\right].
 \end{aligned}
$$
The output of the normalized label function $T_j/\sqrt{m_j}$ is $a\sqrt{m_j}\,w_j/i$. Near zero, $M_j(y)=1+O(y^2)$ and $d_j(y)=1-i\beta_j y/2+O(y^2)$. Both are bounded in magnitude by one.

In the [filtered variance witness](selector-gaussian-clock-kick-interval-error-rates.md#a-lower-bound-for-arbitrary-receivers), use the filtered cross overlaps with kernels $e^{ip}\overline{M_1}M_0$, $e^{ip}p^2\overline{d_1}d_0$ and $e^{ip}p\overline{M_1}d_0$. The first two enter by their real parts and the last by its imaginary part. Explicitly the witness is
$$
 F_a(p)=p^2-\kappa_c^2+\frac{5\pi}{2}\operatorname{Re}(e^{ip}\overline{M_1}M_0)
 -\frac{2}{\pi}p^2\operatorname{Re}(e^{ip}\overline{d_1}d_0)
 +\pi p\operatorname{Im}(e^{ip}\overline{M_1}d_0)
$$
with all filters evaluated at $ap$. The positive quadratic tail bound is unchanged. On compact sets $F_a$ now differs by $O(a)$ from the unfiltered nonnegative witness. Thus for sequences with error $O(a^4)$, the integrated witness gives the same tail estimate $\int_{|p|>R}p^2\,d\mu_a=O(a)$ at any sufficiently large fixed $R$, uniformly in $R$. On compact sets its strict positivity away from $\pm r,\pm3r$ still forces weak concentration. Vanishing complex cross overlaps imply that the limiting law has the four weights $(1,3,3,1)/8$ at those core values.

Along subsequences set $D_1=\lim\operatorname{Im}\langle v_1,w_0\rangle/a$ and $D_2=\lim\operatorname{Re}\langle w_1,w_0\rangle/a$. The mixed overlap $\operatorname{Im}\langle w_1,v_0\rangle/a$ has the same limit. The difference of the two mixed filters on compact sets has linear term $-i(\beta_0+\beta_1)ap/2$, whose contribution divided by $a$ is proportional to the limiting core moment $\int p^2\cos p\,d\mu_*=0$. The tail difference is bounded by a constant times $a\int_{|p|>R}p^2\,d\mu_a=O(a^2)$. Integrating $F_a$ and dividing by $a$ gives an upper bound $\lambda+\pi D_1-(2/\pi)D_2+o(1)$.

For a fixed large cutoff $R$ use the signed scaled tail $\tau_a$ obtained by pushing $p^2e^{ip}\,d\mu_a/a$ from $|p|>R$ to $y=ap$. Its weak limit against continuous functions vanishing at infinity again has an affine transform
$$
 \widehat\tau(x)=A_0+B_0 x,\qquad b-L\le x\le b+L.
$$
Indeed for label tests orthogonal to $1,t$, the normalized high-mode outputs have bounded norms and vanishing wrong-effect norms. Their cross overlaps give the same distributional second-derivative condition as in the [full-support argument](selector-gaussian-clock-nonuniform-interval-law.md#concentration-and-the-signed-spectral-tail). The test function approximations there work on each actual support interior, giving the whole open difference interval. Continuity supplies both endpoints. Write $\gamma=-B_0/6$. Mass moved between fixed cutoffs collapses to $y=0$ in the scaled limit and can only change $A_0$.

There are two first-order changes to the witness from skew. On the core,
$$
 \overline{d_1(ap)}d_0(ap)=1+i c a p+O(a^2p^2).
$$
Thus the compact integral of $F_a$ divided by $a$ is bounded below by $-(2/\pi)6cr^3+o(1)$, using the limiting sine moment $\int p^3\sin p\,d\mu_*=-6r^3$. The mixed term has zero first-order core correction because $\int p^2\cos p\,d\mu_*=0$. For the tail, the product $\overline{d_1(y)}d_0(y)$ is the Fourier transform of a probability law on the difference interval, with mean $c$. This follows directly from the averaging on the segments between zero and $T_j$ in the definition of $d_j$. Hence its integral against $\tau$ is $A_0+B_0c$. If $E$ is the limiting scaled tail variance, the tail witness contributes $E-(2/\pi)(A_0+B_0c)$ up to a cutoff error $O(1/R)$. Evaluating the affine transform at both endpoints gives $E\ge |A_0+B_0 b|+L|B_0|$. Combining the two contributions and sending $R$ to infinity yields
$$
 \pi D_1-(2/\pi)D_2
 \ \ge\
 6L|\gamma|-\lambda-\frac6r[c(r^3-\gamma)+b\gamma].
 \tag{2}
$$

## Receiver costs with skew

The normalized constant and derivative vectors of each label approach orthogonal vectors with norms one and $\kappa_c$, respectively, since their compact Gram limit is that of $\mu_*$. The first-mode costs from opposite constant and first modes therefore again give $A D_1^2+H D_2^2/\kappa_c^2$. The weights $H$ result from splitting the first–first overlap between the two effects as in the [weighted receiver bound](selector-gaussian-clock-nonuniform-interval-law.md#lower-bound-from-three-receiver-errors).

The second normalized label polynomial is $(t^2-\beta_j t-m_j)/\sqrt{s_j}$. Subtracting both lower modes explains the squared skew correction $m_j\beta_j^2$ in its norm. Its output is $z_j=\phi_j q_j(ap)$ with $q_j(y)=-\sqrt{s_j}\,y^2/2+O(y^3)$. The compact part of $\langle w_1,z_0/a^2\rangle$ tends to $3i\sqrt{s_0}r^3$. Its tail kernel $\overline{d_1}q_0/y$ is a Fourier transform on the difference interval by writing the quotient of $e^{-iyt}-1$ as a segment integral. It has value zero at the origin and derivative $-\sqrt{s_0}/2$. Hence the affine tail adds $iB_0\sqrt{s_0}/2$. The conjugated calculation for the other label has the same magnitude with $s_1$. The resulting quadratic cost is $C(r^3-\gamma)^2$ by the wrong-effect bound and Parseval. No parity of the label distributions is needed. [NIST DLMF §18.2, orthogonal polynomials](https://dlmf.nist.gov/18.2).

Minimizing the two first-mode costs subject to (2) gives the first term in (1), initially with $|\gamma|$. The mean $c$ of the segment-difference distribution lies in $[b-L,b+L]$, so $|c-b|\le L$. For $\gamma<0$ the required overlap in (2) grows as $\gamma$ decreases, since $r>1$; the quadratic-mode cost grows too. Thus a minimum can be taken at $\gamma\ge0$.

## A phase-shifted tail and detuned core attain the bound

Use the [positive cubic tail](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-least-expensive-cubic-tail) scaled to difference half-width $L$, with masses $R_n$ at signed positions $y_n$, total second moment $6L$ and sine transform $3L^2x-x^3$ on $[-L,L]$. Use mass $\gamma a^3 R_n/2$ at each of $p_n,-p_n$. Choose $p_n$ within $\pi$ of $y_n/a$, with phase
$$
 e^{ip_n}=i e^{-ib y_n}.
$$
This phase shift moves the tail polynomial to the actual difference interval. The ideal cross kernel is $-\gamma a^3[3L^2(x-b)-(x-b)^3]$. Rounding changes it by $O(a^4)$ uniformly, and changes the scaled second moment from $6L$ by $O(a)$.

Let $K=6[c(r^3-\gamma)+b\gamma]$ and use variance $3r^2+s a+o(a)$ with $s=\min\{\lambda,6L\gamma-K/r\}$, choosing the actual cap if necessary. Take the two positive core frequencies $r+u a$ and $3r+3u a+O(a^2)$ with reflections. Choose their populations and the second frequency by the variance equation and $\chi_a(1)=0$, as in the [detuned core](selector-gaussian-clock-sharp-quartic-law.md#tuning-the-central-generator-values). The new tail contributes $O(a^3)$ to the center overlap, so the same implicit derivative $1/4$ gives the solution. In this family the mixed slope is $(6L\gamma-s)/(2r)+3u$, and the first–first slope is $6r^2u+K$. In the latter, $6cr^3$ comes from the skewed core filter and $6\gamma(b-c)$ comes from the shifted tail transform. Hence varying $u$ realizes the whole boundary line of (2) when its right side is positive. With the chosen variance, the line passes through the origin whenever the penalty in (1) is zero.

The constant lines of the two-label receiver still have overlap $O(a^3)$ because the offsets are centered. Within each label the first mode has only $O(a^2)$ overlap with its own constant line. Removing these lines and sharing the first–first overlap in the proportions for $\alpha_0,\alpha_1$ gives the same optimal weighted low-mode cost as before. The ideal shifted tail has a cubic cross kernel on the full difference interval and is orthogonal between the two high-mode spaces. The estimates for rounding and rotating away from the four low lines use only bounded support and the first two canceled label moments, so the remaining error is $O(a^5)$. Thus the weighted receiver attains (1). [Helstrom, weighted binary discrimination](https://ntrs.nasa.gov/citations/19710027625).

## Opposite skews and a shifted-support check

For common support $[-1,1]$, take densities $(1-P_3(t))/2$ for label $0$ and $(1+P_3(t))/2$ for label $1$, where $P_3(t)=(5t^3-3t)/2$. Both means are zero, the second and fourth moments are $1/3$ and $1/5$, and the third moments are $-2/35,+2/35$. With equal priors, (1) gives critical coefficient $1.2497070661\ldots$. Reversing the two profiles gives $1.5427418772\ldots$. The reversed case minimizes at $\gamma=0$ and can use a detuned four-level probe. The first orientation improves on that class using the large-momentum tail. Direct weighted Helstrom calculations at decreasing aligned widths agreed with both limits.

An independent check with off-center supports used densities $(1+0.6t)/2$ and $(1-0.6t)/2$ on $[-1,1]$, then centered each offset at its own mean. This gives $b=0.4$ and $c=0.2181818182\ldots$. The predicted critical coefficient is $1.1750022025\ldots$. Direct diagonalization with the rounded, phase-shifted tail gave about $1.1740$ and $1.1764$ at $a=0.004$ and $a=0.002$. These finite-width calculations check the use of the support midpoint and its phase correction. The limit follows from the bounds above.
