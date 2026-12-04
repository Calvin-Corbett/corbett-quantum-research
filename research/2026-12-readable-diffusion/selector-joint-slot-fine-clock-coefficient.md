# Fine clock resolution with a coherent release slot

The optimal fine-bin success of the joint pointer-and-slot receiver has a continuum coefficient given by one trace minimization. For a smooth periodic release array this coefficient has a bulk limit, with an explicit finite-block bracket. Slot coherence can strictly increase it. In a two-slot transition example the fine-bin coefficient is $1.5/h$ with coherent access and $1.25/h$ with a classical slot label, and the advantage survives a sufficiently broad Gaussian pointer.

This extends the [pointer-only optimization](selector-smooth-pointer-exact-accuracy.md) and the [pointer-and-slot timing bound](selector-quantum-timing-resolution-bound.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The result evaluates the fine-bin limit of minimum-error discrimination. Finite-ensemble discrimination and its extension through operator-dominance formulations are established. [Yuen, Kennedy and Lax](https://ntrs.nasa.gov/citations/19750041402), [Eldar, Megretski and Verghese](https://arxiv.org/abs/quant-ph/0205178), [Furrer, Åberg and Renner](https://arxiv.org/abs/1004.1386).

## 1. The exact coefficient and a discretization bound

Let $A(r)=p(r)\omega_r$ on a bounded interval $J$, where $p$ is the time density and $\omega_r$ the private receiver state. Assume trace-norm continuity on $J$. For uniform bins $B_b$ of width $\delta$, pad $J$ with zero density as needed. Put
$$
 B_b^{(\delta)}=\delta^{-1}\int_{B_b} A(r)\,dr,\qquad
 \mathcal C(A)=\inf\{\operatorname{tr}Y:\ Y\ge A(r)
                                   \text{ throughout }J\}.
                                                               \tag{1}
$$
The infimum is over positive trace-class operators on the receiver. Every $\delta$ uses the exact cell-average density, with the zero padding understood at the endpoints. The coefficient satisfies
$$
 \frac{P_\star(\delta)}{\delta}
   =\inf\{\operatorname{tr}Y:\ Y\ge B_b^{(\delta)}\text{ for all }b\},
 \qquad
 \lim_{\delta\to0}\frac{P_\star(\delta)}{\delta}=\mathcal C(A).
                                                               \tag{2}
$$
A finite value follows, for example, if $A$ has an integrable trace-norm derivative. Then $A(r_-)+\int_J|A'(s)|\,ds$ dominates the curve, where $r_-$ is its left endpoint.

The first equality is the discrimination dual for the finite ensemble of integrated bin weights. For a separable infinite-dimensional receiver, compress the weights to finite-rank subspaces increasing to the identity. Their trace-norm errors tend to zero, so their optimal discrimination values converge to the full value. The finite-dimensional dual operators extended by zero have bounded trace. Take a weak-* limit in the trace class viewed as the dual of compact operators. Positivity and the finitely many dominance inequalities pass to the limit by rank-one tests. Trace is lower semicontinuous on positive operators in this topology, giving the same dual in the full receiver space.

For the limit in (2), any operator dominating the curve dominates the cell averages. Conversely, take a weak-* limiting operator from an optimizing sequence for the averages at the lower limit of their traces. For each interior $r$, the average of a shrinking bin containing $r$ converges in trace norm to $A(r)$ by continuity. Continuity within $J$ gives the endpoint constraints. This gives the exact coefficient.

For a quantitative bound, suppose there is a positive trace-class operator $D$ such that $-D\le A'(r)\le D$ throughout the interval. Then a cell average plus $\delta D$ dominates the whole curve on that cell. For this rate use full cells on an interval where the zero-extended curve has the stated derivative bound. The result is
$$
 0\le \mathcal C(A)-P_\star(\delta)/\delta\le\delta\,\operatorname{tr}D .
                                                               \tag{3}
$$
An admissible choice for a twice differentiable trace-class curve is $D=|A'(r_-)|+\int_J |A''(s)|\,ds$. This gives certified interval refinement in addition to a limiting expression. For a finite-rank pointer compression $F$, let $R=A-FAF$. Compressing a feasible envelope gives $\mathcal C(FAF)\le\mathcal C(A)$. Adding the positive operator $|R(r_-)|+\int_J|R'(s)|\,ds$ to a compressed envelope gives the reverse bound with error at most $\|R(r_-)\|_1+\int_J\|R'(s)\|_1\,ds$. This error tends to zero for increasing compressions by trace-norm approximation and dominated convergence.

## 2. The coherent slot advantage is possible at fixed prior scale

Take one smooth optical transfer segment, $r\in[0,h]$, with uniform prior and slot state
$$
 |w_r\rangle=\cos(\alpha r/2h)|0\rangle
                  +\sin(\alpha r/2h)|1\rangle,\qquad 0<\alpha<\pi .
$$
This is a position-controlled two-guide rotation. Begin with no extra timing pointer. Put $a=\alpha/2$ and rotate the Bloch coordinates so that the slot states form an arc from angle $-a$ to $a$ about the center direction. The least trace envelope of the unweighted pure states in the arc is
$$
 Y=\tfrac12[(1+\sin a)I+\cos a\, Z].
$$
For every point of the arc the length of the vector part of $Y-|w_r\rangle\langle w_r|$ is at most its scalar part. At the two endpoints equality holds. The binary discrimination value of those endpoints with weight one each is the lower bound $1+\sin a$ on the envelope trace. Thus the coherent fine-bin coefficient is $(1+\sin a)/h$.

After dephasing the slot in its original guide basis, the envelope trace is the sum of the two maximal slot probabilities. This gives the coefficient $(1+\sin^2 a)/h$. At $\alpha=\pi/3$ the coefficients are $1.5/h$ and $1.25/h$. The example depends on the part of the guide transition covered by the prior.

Now give both receivers an additional Gaussian pointer $\phi_r$ of position width $\sigma$. The constant-pointer benchmark has the same coefficient as the slot alone. The difference of the two curves is
$$
 H(r)=h^{-1}|w_r\rangle\langle w_r|\otimes
       (|\phi_r\rangle\langle\phi_r|-|\phi_0\rangle\langle\phi_0|).
$$
It vanishes at zero. The trace of $\int_0^h |H'(s)|\,ds$ is at most $(1+\alpha/2)/\sigma$, using the pure Gaussian translation speed $1/\sigma$ and the slot trace-norm speed $\alpha/h$. Adding that positive operator to an envelope of the constant-pointer curve gives an upper bound. Ignoring the pointer gives the slot-only lower bound. Dephasing the slot contracts the same error estimate. Thus the coherent advantage survives at finite width, for instance at $\alpha=\pi/3$ and $\sigma/h\ge8$. This is a two-guide example. A [complete periodic aperture calculation](selector-periodic-release-slot-coherence-gain.md) finds a strict gain for the quintic release profile at three Gaussian pointer widths.

## 3. A finite-block bracket for the periodic detector

Use the physical [coherent pointer-and-slot encoding](selector-quantum-timing-resolution-bound.md#1-the-accessible-time-encoding) on the flat part of the scalar one-photon source. In the rescaled coordinate $u=r/h$ a bulk activation has weights $w_j(u)=W(u-j)$ with $W$ supported in an aperture of bounded width, and a pointer of fixed dimensionless width $\sigma/h$. Denote the unit-trace receiver states by $\Omega(u)$. Translating $u$ by an integer translates the slot labels and the pointer by a known unitary. The same covariance holds after slot dephasing.

Let $F(N)$ be the least trace of an operator dominating $\Omega(u)$ for $0\le u\le N$, with integer $N\ge1$. Translating and adding two envelopes gives $F(N+M)\le F(N)+F(M)$. The finite derivative norm on every unit interval gives $F(N)\le C(N+1)$. Grouping a long stretch into copies of a fixed block and a bounded remainder proves that $F(N)/N$ converges to $f_\infty=\inf_N F(N)/N$.

Choose a fixed integer guard $g$ larger than the full aperture width. For blocks of length $N$ separated by $g$ empty units, their receiver slot supports are orthogonal. Compress any long-block envelope to each of these subspaces. Each compression must dominate its own block, and their traces sum to at most the total trace. Thus
$$
       \frac{F(N)}{N+g}\ \le\ f_\infty\ \le\ \frac{F(N)}{N}.
                                                               \tag{4}
$$
The bracket width is $O(1/N)$. This works for coherent slots and for classical labels. For the classical case the envelope may be dephased in slot. Every interior slot then has the same separate pointer optimization with density weights $|W(u)|^2$ on its whole aperture. Its single-slot trace is $f_\infty$ in that case, since only a bounded number of end slots have truncated apertures.

For the scalar source on a fixed duration $T$, the normalized one-photon density is $1/(T+O_T(h))$ on the flat interior, with edges of total width $O(h)$. Take a bulk block of integer length $N=T/h+O(1)$ in the scaled coordinate. The finitely many end strips contribute $O_T(1)$ to the unscaled envelope trace using the local derivative bounds. Applying (4) gives
$$
 h\,\mathcal C(A_h)=f_\infty+O_T(h).
$$
Here $A_h$ is the actual joint slot-and-pointer curve weighted by that one-photon density. For smooth aperture weights and a pointer with $\|P^2\phi\|=O(h^{-2})$, its first trace derivative is $O_T(h^{-1})$ and its second is $O_T(h^{-2})$. The source density has these same derivative orders from the finite-width spatial smearing. Thus the margin in (3) has trace $O_T(h^{-2})$. Combining the finite-block and time-cell brackets gives
$$
 P_\star^{\rm latent}(\delta,h)
   = \frac{\delta}{h}\left[f_\infty+O_T(h+\delta/h)\right].
                                                               \tag{5}
$$
The limits keep the dimensionless pointer and aperture profiles fixed. Both the coherent and dephased coefficients can be computed by the same finite-block procedure. The order $\delta/h$ agrees with the previous timing bound. Equation (5) identifies the apparatus-dependent coefficient for the joint receiver.

Under the same high-carrier trajectory assumptions, the [transfer to first crossings](selector-optimal-subresolution-clock-decoding.md#transfer-to-physical-first-crossings) changes the success by at most $C_T(h+h/\sqrt\delta+h^2)$ in the range $h^2\le\delta\le h$. A fixed clock calibration can add a boundary-strip cost $O_T(h^3/\delta)$. All these errors are $o(\delta/h)$ when $h^{4/3}\ll\delta\ll h$. Thus in this intermediate range the optimal physical first-crossing success also has coefficient $f_\infty$, conditional on one count in the scalar experiment. The optical position itself stays reserved for the validation test.

## 4. Independent checks

I solved the finite bin-average discrimination dual for the slot arc with $\alpha=\pi/3$. With $4,16,64$ time cells the coherent coefficients were $1.381591505$, $1.471312603$ and $1.492892694$. The dephased slot gave $1.190795753$, $1.235656302$ and $1.246446347$. Feasible measurements and operators bracketed the numerical estimates within $8.0\times10^{-9}$. Independently, the bin averages are Bloch vectors shortened by the factor $\operatorname{sinc}(\alpha/(2m))$ and have extrema at the first and last bin centers. Applying the endpoint bound to those shortened vectors reproduces the values.

I also checked the joint receiver on a grid of 33 positions with a five-level expansion of the Gaussian pointer. For $\sigma/h=1,2,8$, its sampled coherent envelope coefficients were $1.677591$, $1.551017$ and $1.503373$. Dephasing the slot gave $1.574081$, $1.376337$ and $1.262028$. Feasible finite-dimensional dual and measurement bounds agreed within $4\times10^{-8}$. These are checks for the sampled two-guide example. The continuum advantage for broad pointers follows from the derivative envelope in §2, independently of the discretization.
