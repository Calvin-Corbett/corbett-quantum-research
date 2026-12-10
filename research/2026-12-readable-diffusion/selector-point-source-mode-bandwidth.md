# How many modes a shrinking selector source needs

The outgoing field of a shrinking source can have a continuum limit for every fixed control and still require a growing collection of modes uniformly over the allowed controls. In a solvable chiral source, a total-variation budget for the control determines both the field error in the point-source limit and the best common one-particle mode approximation. Allow arbitrary bounded switching and the number of modes needed at fixed accuracy grows as the run duration divided by the source width.

The result takes the singular-width step left open in the [unconfined source estimate](selector-unconfined-source-mode-tightness.md), for the continuum question of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). This is a worst-case lower bound on any approximation that includes these scalar drives, as well as a matching mode construction for the scalar family. The time-bandwidth scaling is related to classical concentration theory. Here the estimates concern bounded physical drives, their emitted coherent states, and an arbitrary subspace of Fock space. See [Landau and Pollak](https://doi.org/10.1002/j.1538-7305.1962.tb03279.x) and [Glauber](https://doi.org/10.1103/PhysRev.131.2766).

## 1. The finite source and its point limit

Use a right-moving field, speed one, initially in vacuum. The free one-particle detuning Hamiltonian is $-i\partial_x$. The source profile is $g_\epsilon(x)=\epsilon^{-1}g(x/\epsilon)$, with $g\ge0$, $\int g=1$ and $g$ smooth and supported in $(0,1)$. A scalar control $u(t)$ couples to creation in this packet and its conjugate to annihilation. Extend $u$ by zero outside $[0,T]$. The field after the source pulse, written in retarded time $r=t-x$, is a coherent state of amplitude $-iK_\epsilon u$, where
$$
K_\epsilon u(r)=\int_0^1 g(y)u(r+\epsilon y)\,dy .
\tag{1}
$$
The exact driven evolution follows from Weyl displacement, since the commutator of any two scalar linear drives is a number. The phase has no effect on the final state. The source norm grows as $\epsilon^{-1/2}$ with the chosen integral normalization. The point-source comparison field has amplitude $-iu$.

Write $\mathcal U_{B,m}$ for the controls with $\|u\|_\infty\le B$ and total variation of the zero-extended function at most $2Bm$. Here $m\ge1$ is an integer; the class includes $m$ separate rectangular pulses of height $B$ with independently selected signs. The unrestricted bounded class is denoted by $m=\infty$.

For all finite $m$, Jensen's inequality and the translation estimate for bounded variation give
$$
\begin{aligned}
\|K_\epsilon u-u\|_2^2
&\le\int g(y)\|u(\cdot+\epsilon y)-u\|_2^2\,dy\\
&\le 2B\epsilon\operatorname{Var}(u)\int y g(y)\,dy .
\end{aligned}
$$
Young's inequality gives the alternative bound $4B^2T$. These are sharp in order. Put $b=\min(m,\lfloor T/(4\epsilon)\rfloor)$ pulses of height $B$ and duration $2\epsilon$ into disjoint cells of width $4\epsilon$. On the interval of duration $\epsilon$ immediately before each pulse, the point comparison is zero and (1) has squared integral
$$
B^2\epsilon\int_0^1\left(\int_z^1 g(y)\,dy\right)^2 dz .
$$
Other pulses do not contribute on these intervals. For $T\ge8\epsilon$ this proves
$$
\sup_{u\in\mathcal U_{B,m}}\|K_\epsilon u-u\|_2
 \asymp_g B\sqrt{\min(T,m\epsilon)}.
\tag{2}
$$
For $m=\infty$ the same pulses give the lower bound of order $B\sqrt T$. The coherent-state trace distance in the trace-norm convention is $2\sqrt{1-\exp(-\|\alpha-\beta\|_2^2)}$. Thus at fixed $B,T>0$, a varying switching budget has uniform point-source convergence exactly when $m\epsilon\to0$.

A terminal count can witness failure at the critical switching scale without comparing clock offsets. For a rectangular pulse of duration at least $\epsilon$, averaging translations in (1) loses squared norm $B^2\epsilon c_g$, where
$$
c_g=\int_0^1\int_0^1g(y)g(z)|y-z|\,dy\,dz>0 .
$$
Indeed the norm loss is half the mean squared difference between two shifted profiles, and for one pulse that squared difference is $2B^2\epsilon|y-z|$. For separated pulses the losses add. Write $W$ for the point-source mean count and $D$ for the total loss. The vacuum probabilities of the two coherent outputs differ by $e^{-W}(e^D-1)$. The difference is bounded below by a positive constant along the pulse construction with $m\epsilon$ bounded away from zero, at fixed $B,T$. This compares ordinary count totals, independent of the assignment of finer recorded times.

## 2. Sharp mode ranks before smoothing dominates

Define the optimal one-particle residual
$$
d_n(\epsilon,m)=\inf_{\operatorname{rank}P\le n}
                  \sup_{u\in\mathcal U_{B,m}}\|(I-P)K_\epsilon u\|_2 ,
\qquad n\ge1 .
$$
For $\epsilon n\le T/8$,
$$
d_n(\epsilon,m)\ \asymp\ B\sqrt{T\min(1,m/n)}.
\tag{3}
$$
Here $P$ is an arbitrary one-particle projection, independent of the control. The bounds apply to real or complex controls.

For the upper bound average $u$ on each of $n$ equal bins of $[0,T]$, with averages denoted by $Q_nu$. If $I$ is one bin, the squared error about its mean is the pairwise difference integral divided by $2|I|$. Bounding the squared difference by $2B\operatorname{Var}_I(u)$ gives $\|u-Q_nu\|_2^2\le (BT/n)\operatorname{Var}(u)$. Choose the span of the images under $K_\epsilon$ of the $n$ bin indicators. Contractivity of $K_\epsilon$ bounds its residual by this approximation error, and zero approximation supplies the cap $B\sqrt T$.

For the lower bound use $N=2n$ bins of width $\Delta=T/N$. In each bin start a rectangular pulse $\epsilon$ after the left edge and end it at the right edge. After $K_\epsilon$ the $N$ pulses have disjoint supports and each has squared norm at least $\Delta-2\epsilon\ge\Delta/2$ at unit height. Choose $b=\min(m,N)$ active bins uniformly and put independent signs on their pulses, with height $B$. They all lie in the allowed control class. Cross terms vanish on averaging over signs. Since a rank-$n$ projection can capture total squared norm at most $n$ from $N$ orthonormal directions, the mean squared residual is at least $B^2 b\Delta/4$. This proves (3), including the plateau when $m\ge n$.

For unrestricted controls and any positive fixed $\epsilon$, smoothing supplies an additional upper estimate. The output support has length at most $T+\epsilon$ and $\|\partial_r K_\epsilon u\|_2\le B\sqrt{T}\|g'\|_1/\epsilon$. Averaging the emitted profiles over $n$ equal spatial bins in that support therefore gives $d_n(\epsilon,\infty)\le C_g B\sqrt T\,(T+\epsilon)/(n\epsilon)$. With the lower bound in (3), the number of modes required to attain any fixed relative residual below $1/2$ is of order $T/\epsilon$, as $\epsilon/T\to0$. At finite source width high frequencies are suppressed; there is no fixed mode budget that retains the point-source limit uniformly over arbitrary fast bounded drives.

For a coherent state the probability of occupying modes outside $P$ is $1-\exp(-\|(I-P)K_\epsilon u\|^2)$. Thus the rank statement controls the terminal field weight used by the [record repair compression bound](selector-infinite-environment-record-repair.md). It is also an obstruction to reserving the same finite set of field modes for all allowed controls.

## 3. An exact many-particle dimension test

The one-particle rank lower bound does not itself determine the dimension of a finite quantum state space. An independent-sign source family gives an exact answer for a physically specified set of controls. Choose $N$ equal cells of width $a\epsilon$ with $a>2$ fixed and use all the disjoint guarded pulses above, with independent signs. A final partial cell can be left unused. Every output is a product of coherent displacements $\pm a_N$ in $N$ orthogonal modes with the same magnitude. The loss formula gives the total mean occupation
$$
\mu_N=N a_N^2
       =N B^2\epsilon (a-1-c_g).
$$
It tends to $\mu=B^2T(a-1-c_g)/a>0$. The two-sign mixture in one mode has even and odd coherent superposition eigenvectors with eigenvalues $1-p_N,p_N$, where $p_N=(1-e^{-2a_N^2})/2$. Each sign state's squared overlaps with these two eigenvectors are the same.

Averaging over all signs, the $N$-mode density matrix has eigenvalues
$$
(1-p_N)^{N-k}p_N^k
\quad\text{with multiplicity }\binom Nk,\qquad 0\le k\le N .
\tag{4}
$$
For any fixed Fock subspace of dimension $D$, the average retained weight is at most the sum of the $D$ largest eigenvalues. Conversely, the span of any $D$ highest-eigenvalue products gives this retained weight for **every** sign sequence, since their squared overlaps are the same on those product eigenvectors. Thus for this family the minimum dimension to retain $1-\delta$ of every output is exactly the number of largest eigenvalues needed to sum to $1-\delta$. The subspace may be arbitrary in the whole Fock space.

As $N$ grows, the mass of the eigenvalue layers in (4) tends to that of a $\mathrm{Poisson}(\mu)$ random variable. If
$$
\Pr(\mathrm{Poisson}(\mu)<k)<1-\delta<
      \Pr(\mathrm{Poisson}(\mu)\le k),
$$
then the minimum dimension is of order $N^k$. In fact the retained fraction of layer $k$ tends to a positive number, and the previous layers have only $O(N^{k-1})$ eigenvectors. This bound concerns retaining the actual field state in a common subspace. It does not restrict a simulator that reproduces just one specified coarse observable.

## 4. Semibounded field and scope

The chiral calculation used a rotating frame with a two-sided detuning variable. It has a semibounded comparison: project the smearing to detunings $k\ge -K/2$, put the physical carrier energy at $K$, and rotate the scalar drive accordingly. The projected coherent amplitude is the corresponding Fourier projection of (1), because the band projection commutes with free time translation. For any fixed $q$ the smooth form-factor tail bounds the norm discarded by this projection by $C_q B\sqrt T\,(K\epsilon)^{-q}$, uniformly over all bounded drives. The field now has positive physical energies and a bounded-below forced Hamiltonian at fixed parameters. The smear is band projected, so the compact spatial support used in (1) is an exact property of the unprojected comparison. At $K\epsilon\to\infty$ the lower and upper bounds transfer at fixed error tolerances, with a vanishing additional error. For the arbitrary subspace test at a strict Poisson quantile, a vanishing change of tolerance leaves its power of $N$ unchanged.

The premise made quantitative here is a uniform constraint on the time variation of the allowed source controls relative to the source width. A successful continuum limit for each fixed control does not supply that constraint. The upper bounds characterize this scalar chiral family; interactions and controls that change the quantum source state can require further estimates.

## 5. Independent checks

I used the normalized profile $g(y)=30y^2(1-y)^2$ on $[0,1]$ to test the scalar integrals. It gives $c_g=0.2164502$. With $T=B=1$ and cells of width $4\epsilon$, the separated-pulse family has $\mu=0.6958874$ in the finite-width model and mean $0.75$ in the point comparison. The vacuum-probability gap was $0.0262652$, independent of the number of complete cells. The power-law bounds use smooth compact profiles; this polynomial profile gives an independent check of the finite-transit and projection formulas.

For the same sign family, summing the exact eigenvalue layers gave required dimensions $61,236,931,3704$ to retain $90\%$ at $N=16,32,64,128$. To retain $98\%$ they were $304,2504,20574,167266$. The corresponding Poisson layers are $k=2$ and $k=3$. The check uses the spectrum of the averaged field and the identical per-sign eigenlayer weights, rather than approximating the field by a hard number cutoff.
