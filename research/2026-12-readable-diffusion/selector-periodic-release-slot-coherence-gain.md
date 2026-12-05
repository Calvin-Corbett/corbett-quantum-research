# Does slot coherence help in the periodic exit detector?

For an explicit smooth-profile periodic release detector, a coherent measurement of the release slot and its Gaussian pointer improves fine-bin decoding. At equal pointer and release scales, the bulk success coefficient is between $1.2466$ and $1.2505$ with coherent slots. With classical slots it is between $1.2187$ and $1.2217$. Thus the gain in this profile is about two percent. The coefficient multiplies $\delta/h$ when the target width $\delta$ is small relative to the release spacing $h$.

This evaluates the [bulk coefficient of the joint receiver](selector-joint-slot-fine-clock-coefficient.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The prior two-guide example used only part of a transition. Here the comparison covers repeated complete periods and includes the continuous pointer. The finite-state optimizations use the weighted square-root measurement and positive discrimination duals. [Nakahira, Kato and Usuda](https://doi.org/10.1103/PhysRevA.91.012318), [Ježek, Řeháček and Fiurášek](https://arxiv.org/abs/quant-ph/0201109).

## 1. The two slots in a complete release period

Use the [compact transfer aperture](selector-compact-dispersive-exit-feedback.md) with plateau $\pi/2$ on $[-2,-1]$ in dimensionless retarded coordinates and trailing angle $\frac{\pi}{2}(1-G(x+1))$ on $[-1,0]$, where $G(t)=10t^3-15t^4+6t^5$. The leading ramp can use the matching translated quintic. A plateau in the preceding guide leaves no live amplitude on the part of the next aperture in $[-3,-2]$. Thus the effective weights $W(x)$ are supported in $[-2,0]$. For a time $u=k+t$, $0\le t\le1$, the two product-of-survival weights in slots $k+1$ and $k+2$ are $\cos\vartheta(t)$ and $\sin\vartheta(t)$, with $\vartheta(t)=\pi G(t)/2$.

Let $s=\sigma/h$ be the dimensionless Gaussian width. A common free pointer unitary can be undone in the receiver. First translate the pointer in each slot to its nominal slot center. The two private components at time $t$ are then
$$
 a(t)=\cos\vartheta(t)\,\phi_t,\qquad
 b(t)=\sin\vartheta(t)\,\phi_{t-1},
                                                               \tag{1}
$$
where $\phi_x$ is the Gaussian displaced by $x$ from zero. These translations are unitary on the coherent receiver and conditional on the slot for the classical receiver. On the full slot lattice the Fourier representative of one cell is $v(t,\theta)=a(t)+e^{i\theta}b(t)$, with measure $d\theta/(2\pi)$. A lattice shift multiplies it by $e^{ik\theta}$.

After slot dephasing, the single-slot trace envelope is the exact bulk coefficient. Its state vectors in a single pointer space are $\cos\vartheta(|x|)\phi_x$ for $-1\le x\le1$. The symmetry $G(1-t)=1-G(t)$ gives this profile from the two adjacent portions of (1).

## 2. Bounds on the infinite periodic array

Compress each local pointer to its first $p$ Hermite modes, keeping the projected vectors subnormalized. To bound the coherent coefficient from above, choose a positive matrix symbol $Y(\theta)$ on these modes. In the full slot lattice it acts by multiplication in Fourier space. This operator dominates a rank-one time state exactly when
$$
 \int_{0}^{2\pi} v(t,\theta)^\dagger
                   Y(\theta)^{-1}v(t,\theta)\,\frac{d\theta}{2\pi}
 \le1.
                                                               \tag{2}
$$
This follows by conjugating the rank-one inequality with the inverse square root of the symbol. Translation covariance then gives dominance in every slot. Compressing a feasible symbol to the finitely many slots occupied by any long block gives a trace equal to the slot count times the mean symbol trace. The long-block limit therefore bounds the coefficient by that mean trace.

For the lower bound, take seed vectors $r_i(\theta)$ for selected times $t_i$ in one period, with $\sum_i r_i(\theta)r_i(\theta)^\dagger\le I$ at almost every angle. Parseval's identity shows that the effects for all integer translates of these seeds have sum at most identity. Their success per cell is $\sum_i|\langle v(t_i),r_i\rangle|^2$, with the Fourier-space inner product. Applying those effects to any long-block trace envelope gives the same lower bound on its asymptotic trace per slot. These certificates avoid having to infer an infinite-volume value from an uncorrected short block.

For a numerical construction, partition the angle circle into $n_\theta$ equal cells centered at $\theta_k$. With nonnegative weights $w_i$ summing to one, form
$$
 S_k=10^{-10}I+\sum_i w_i v(t_i,\theta_k)v(t_i,\theta_k)^\dagger .
$$
Use the piecewise constant seed $r_i=\sqrt{w_i}S_k^{-1/2}v(t_i,\theta_k)$ on cell $k$. The positive ridge directly ensures the seed inequality. For the upper bound, take $Y_k=S_k^{1/2}$ and multiply all the $Y_k$ by the largest left side of (2) on the selected times. The angular integrations in both certificates are exact for the piecewise constant matrices. Only the first harmonic occurs in (1), so the cell mean of that harmonic is $e^{i\theta_k}\operatorname{sinc}(\pi/n_\theta)$. The dephased case uses the same formulas without the angle variable. I chose weights by starting uniformly and multiplying them by the square of their current inverse-square-root scores, renormalizing at each iteration. Neither certificate assumes the iteration has reached an optimum.

## 3. Correct for the time grid and pointer truncation

The time-grid correction applies in operator order. If $|\langle x,A''(t)x\rangle|\le C\|x\|^2$ for $A(t)=|v(t)\rangle\langle v(t)|$, the difference between $A(t)$ and its linear interpolation at neighboring samples of spacing $d$ is bounded above by $Cd^2 I/8$. Here the identity need only act on the two local slots in a period. On summing the translated corrections the upper trace per slot increases by at most $2pCd^2/8$. For the dephased single-slot envelope it increases by at most $pCd^2/8$.

In (1) let $A_0=1/(2s)$, $a_1=15\pi/16$ and $a_2=5\pi/\sqrt3$. The last two bound $|\vartheta'|$ and $|\vartheta''|$. The Gaussian derivative norms are $A_0$ and $\sqrt3 A_0^2$. Thus the following common bound is sufficient:
$$
 C=2(a_2+a_1^2+2a_1 A_0+\sqrt3 A_0^2)+2(a_1+A_0)^2 .
                                                               \tag{3}
$$
Projection to Hermite modes does not increase these norms. The derivative bound also holds on the symmetric classical aperture. The matched quintic joins are twice continuously differentiable.

For the omitted pointer modes, the coefficients at displacement $x$ are $e^{-z^2/2}z^n/\sqrt{n!}$ with $z=x/(2s)$ and $|z|\le A_0$. Bound the omitted norm by $T_0=(\sum_{n\ge p}A_0^{2n}/n!)^{1/2}$. Its derivative in $z$ is bounded by
$$
 T_1=A_0 T_0+\left(\sum_{n\ge p} n A_0^{2n-2}/(n-1)!\right)^{1/2}.
$$
The squared sums can be bounded by their first term times a geometric factor. For the omitted two-slot vector $z(t)$, this gives $\|z(t)\|\le T_0$ and $\|z'(t)\|\le a_1T_0+A_0T_1$. An envelope of the omitted densities is their value at the left endpoint plus the integral of their absolute trace-class derivative. Its trace per cell is at most
$$
       t_{\rm tail}=T_0^2+2T_0(a_1T_0+A_0T_1).
$$
Use twice the derivative contribution for the classical interval of length two. If the interpolated upper coefficient of the compressed problem is $U$, then the upper coefficient of the full pointer is at most $(\sqrt U+\sqrt{t_{\rm tail}})^2$. This is the optimization of the two weights in the positive-operator bound on the sum of the kept and omitted amplitudes. The compressed lower certificate is valid on the full space by extending its effects by zero.

## 4. Numerical brackets and scope

The following are rounded outward from the positive measurement and domination certificates with the analytic grid and tail corrections above. The evaluations used double precision. I checked the largest eigenvalue of each seed frame and scaled the lower certificate down if needed.

| $\sigma/h$ | Coherent slots | Classical slots |
| ---: | ---: | ---: |
| 0.5 | $[1.5388,\,1.5508]$ | $[1.4857,\,1.4919]$ |
| 1 | $[1.2466,\,1.2505]$ | $[1.2187,\,1.2217]$ |
| 2 | $[1.1094,\,1.1151]$ | $[1.0952,\,1.0982]$ |

For widths $0.5,1,2$ I used respectively $13,10,9$ Hermite modes, $64$ angular cells, $192$ time subdivisions per period and $280$ weight updates. For width one I additionally used $128$ angular cells, $256$ time subdivisions and $340$ updates. The refined coherent grid certificate before the analytic corrections was $[1.2467031192,1.2478132968]$. The interpolation and omitted-pointer allowances gave a full upper value $1.2503364165$. For the classical width-one upper bound the coarser optimization happened to give the slightly stronger valid value $1.2215458025$. The orthogonal-slot and coherent comparisons use the same aperture and pointer shape. Their brackets are disjoint in all three cases.

These coefficients concern the stated quintic aperture. To transfer strict separation to a continuously smooth ramp with the same flat endpoints, approximate the ramp in $C^1$ while preserving monotonicity and the reflection symmetry. A change $R(t)$ of the state curve shifts either coefficient by at most $\|R(0)\|_1+\int_0^1\|R'(t)\|_1dt$, by adding its positive variation envelope and translating it across periods. Thus the separation persists for sufficiently close smooth profiles. The coefficient governs the high-carrier scalar first-crossing comparison in the window $h^{4/3}\ll\delta\ll h$ proved in the [bulk limit](selector-joint-slot-fine-clock-coefficient.md#3-a-finite-block-bracket-for-the-periodic-detector).

The [broad-pointer asymptotic](selector-broad-pointer-slot-scaling.md) gives matching analytic coefficients as the pointer grows wide relative to the release spacing.
