# Direct quantum tagging with a smooth traveling potential

A straight moving detector can read a regular velocity band using a single smoothly calibrated potential and a neutral meter. For position-diagonal controls with no excitation storage, the sharp infimum of the peak coefficient $\kappa=R_L\max_t\|D(t)\|$ is $\pi(b-v_-)/8$ when the vacuum and occupied meter generators may rotate in opposite directions. It is $\pi(b-v_-)/4$ when the vacuum generator is zero. Here $b$ is the detector speed and $v_-$ is the essential lower occupied velocity. The threshold concerns smooth position-diagonal coupling on a straight path, with the operator norm of the entire controlled generator as cost.

[Optimizing the neutral sweep](selector-neutral-sweep-optimization.md) gives the sharp deadline-dependent coefficient when the prescribed detector speed may vary.

Use either the nearest-neighbor lattice bath or the free spatial Schrödinger bath on a line. The detector center is $bt$ and the occupied input is the free evolution of a smooth seed $w$ to age $L$, with velocity support in a compact band $I\subset(0,b)$. Assume the detector deadline has fixed slack after the last ray encounter, and take $R_L=L^\alpha$ with $1/2<\alpha<1$. The meter is neutral. A controlled generator on the occupied sector is multiplication by a Hermitian meter operator $D_1(t,x)$. On vacuum it is $D_0(t)$, and $D_1(t,x)=D_0(t)$ outside the detector tube. These norms are bounded by $\kappa/R_L$, with the first and second spatial derivatives bounded by constants times $R_L^{-2}$ and $R_L^{-3}$. On the lattice take a smooth real-position extension for those derivatives. The class permits position-independent apparatus record operations and finite classical feedback on the control, at the same prescribed straight trajectory.

## A direct ray transport estimate

Let $\tau=L+t$, let $X$ be position, and let $V$ be the free group-velocity operator. For the free packet $u(t)=U_0(\tau)w$,
$$
(V-X/\tau)u(t)=-U_0(\tau)Xw/\tau .
$$
This follows in momentum space by differentiating the free phase, for both the lattice and spatial dispersions. It also gives the usual [ballistic velocity law](https://arxiv.org/abs/quant-ph/0409042).

Transport a meter isometry $F(t,x)$ along the straight free rays $x=\tau v$ by the occupied generator. In a coherent interval it satisfies
$$
i(\partial_t+(x/\tau)\partial_x)F(t,x)=D_1(t,x)F(t,x),
\qquad F(0,x)=I.
$$
Record operations are inserted as common isometries on the apparatus, independently of $x$, and records may be retained in orthogonal sectors. Define $F_0(t)$ by the corresponding vacuum evolution. A ray that ever meets the tube within the observation horizon has velocity bounded strictly below $b$, since the largest detector ray at fixed scaled deadline is strictly below $b$. The total contact time along any ray is $O(R_L)$. Differentiating the transport equation and integrating along a ray gives $\|\partial_x F\|_\infty=O(R_L^{-1})$ and $\|\partial_x^2 F\|_\infty=O(R_L^{-2})$. The first estimate integrates a derivative of the generator through contact. The second integrates the second derivative and a term with the product of the first derivatives of the generator and of $F$. Common record isometries preserve these bounds. They are therefore independent of the size of the finite feedback tree.

Use $F(t,X)u(t)$ as a candidate for the occupied evolution, with the initial meter state understood. For smooth multiplication by $F$, the free commutator obeys
$$
[H_0,F(X)]=-iF'(X)V+O(R_L^{-2}).
$$
On the lattice this is Taylor expansion of the two nearest-neighbor differences in operator norm. On the line the remainder is the bounded multiplication operator $-F''/(2m)$ for bath mass $m$. Inserting the candidate in the controlled Schrödinger equation cancels the transport term. The remaining first-derivative term is proportional to $F'(X)(V-X/\tau)u(t)$. Thus the residual integrates over the whole observation to
$$
O\bigl(R_L^{-1}\|Xw\|+L/R_L^2\bigr).
$$
Duhamel's bound applies between common record isometries. The final candidate and actual dilations have this same order of difference on the code, including reference inputs. This estimate treats the bath as evolving throughout the smooth pulse.

## A sharp peak coefficient for direct position-diagonal controls

On a ray of velocity $v<b$ the support width $2R_L$ is crossed in time $2R_L/(b-v)$. The projective distance of its final meter state from the vacuum meter is bounded by the integral of $\|D_1-D_0\|$ along the ray. Common record isometries preserve the distance. Thus the angle is at most
$$
\frac{4\kappa}{b-v}
$$
in the balanced convention, and at most $2\kappa/(b-v)$ if $D_0=0$.

If $\kappa<\pi(b-v_-)/8$, a fixed part of the occupied spectrum has angle bounded strictly below $\pi/2$. On that part its meter retains an overlap bounded below with the vacuum state. If an apparatus measurement has vacuum false-positive probability $a$, then for an occupied ray meter $\phi_v$ and vacuum meter $\phi_0$,
$$
|\langle\phi_v,\phi_0\rangle|
 \le \sqrt{\Pr(0\mid v)}+\sqrt a
$$
by splitting the inner product into its two measurement outcomes. Tracing the bath from the transport candidate gives the mixture of ray meters against the free position distribution in $x/\tau$. The positive spectral weight of the underrotated part therefore gives a nonvanishing label error. The transport estimate transfers this result to the physical state. If $D_0=0$, the same argument instead gives the lower coefficient $\pi(b-v_-)/4$.

To attain the balanced coefficient, let $Y$ be a Pauli meter generator, with initial meter state satisfying $\langle Y\rangle=0$. Choose a smooth cutoff $\chi$ supported in $[-1,1]$ with $0\le\chi\le1$, and use the controlled generator
$$
D(t)=\frac{\kappa}{R_L}A(t/L)
       \bigl(2\chi((X-bt)/R_L)-I\bigr)\otimes Y .
$$
The position multiplier is zero on bath vacuum before forming $2\chi-I$. Thus the vacuum rotation is the common negative term and the occupied relative generator is $2\kappa A\chi Y/R_L$. The norm cap holds when $0\le A\le1$.

The time envelope can make the final ray angle exactly uniform at finite $L$. Put $\epsilon=R_L/L$ and choose
$$
A(s)=\min\{1,A_0/(1+s)\},\qquad
A_0=\frac{\pi}{4\kappa}
       \left(\int_{-1}^{1}\frac{\chi(z)}{b-\epsilon z}\,dz\right)^{-1}.
$$
On a complete encounter with no saturation, substitute $z=[Lv-(b-v)t]/R_L$. Then $1+t/L=(b-\epsilon z)/(b-v)$, so the relative accumulated angle is
$$
\frac{2\kappa A_0}{b-v}
 \int_{-1}^{1}\chi(z)\frac{b-v}{b-\epsilon z}\,dz
 =\frac{\pi}{2}.
$$
If $\kappa>\pi(b-v_-)/8$, choose $\int\chi$ close enough to two so the envelope stays below one through the encounters on a fixed neighborhood of the occupied band at large $L$. The strict timing and initial-band margins ensure complete encounters on that neighborhood. For the zero-vacuum convention omit the identity term and the factor two in the potential. The calibration constant doubles, so the same argument gives the stated threshold. Diagonal profile sequences approaching a flat box give the limiting coefficient at equality if sharpening the taper with age is allowed.

After uniform rotation the two meter states are orthogonal and the occupied packet is returned. For a fixed smooth profile at a strict peak margin, the ray calibration contributes only the packet weight outside the enlarged band in $x/\tau$. Its norm is $O(1/L)$ for the chosen smooth seed. For example, a smooth velocity cutoff and the free identity $U_0(\tau)^* X U_0(\tau)=X+\tau V$ give this bound by Fourier functional calculus and Duhamel's formula on $w$. Thus the full marked error is $O(L/R_L^2+1/R_L+1/L)$. At radius $L^{2/3}$ this is $O(L^{-1/3})$ without a bin taper. The direct potential uses no charged reservoir. A sharp peak constant for general spatial controls that can store and release excitation is a separate question.

A standalone lattice split-step check compared the calibrated potential with the transport candidate at ages 128 through 1,024. The occupied state residual against the ideally tagged free packet decreased from about $0.0775$ to $0.0144$ with the same control profile.
