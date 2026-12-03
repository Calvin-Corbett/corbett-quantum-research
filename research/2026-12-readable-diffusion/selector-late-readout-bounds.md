# Quantitative limits for late local readout

The [late-start obstruction](selector-late-continuum-readout.md) gives a positive error floor at fixed observation length, detector region and total control action. Testing the bath at the midpoint of the observation window makes that floor explicit for every finite observation length. In the continuous-time lattice walk it also gives a matching limit for the best classical label when the detector's radius grows with the packet's age and the observation window is much shorter than that age.

The setting is the same excitation-preserving apparatus model. At arrival the occupied input is $u=e^{-iH_0t_0}w$, prepared by freely propagating $w$ before the detector starts. The apparatus is confined to $S$ and its residual interaction has $\int_0^T\|D(t)\|\,dt\le A$. Write $\epsilon$ for its equal-prior error on vacuum and the occupied input. The projected bath amplitude from that proof is
$$
b=u+\int_0^T e^{iH_0t} f(t)\,dt,\qquad
f(t)=P_S f(t),\qquad \int_0^T\|f(t)\|_2\,dt\le A,\qquad
\epsilon\ge\|b\|^2/4.
$$

## A midpoint witness for every observation length

For a unit vector $h_0$ on the one-excitation bath, test $b$ with $h=e^{iH_0c}h_0$, where $c=T/2$. The original packet in this test has propagated for time $\tau_+=t_0+c$. A source inside the observation window contributes bath propagators over times $t-c$ of absolute length at most $\tau_-=T/2$. Hence
$$
\|b\|\ \ge\
\left[|\langle h_0,e^{-iH_0\tau_+}w\rangle|
      -A\sup_{|s|\le\tau_-}\|P_S e^{-iH_0s}h_0\|\right]_+ .
$$
This is a calculation on the final state and requires no extra physical operation.

On the lattice take $w=|0\rangle$ and $h_0=|n\rangle$ with $n>\max S$. With hopping $g\ne0$ define
$$
B_d(t)=\frac{(|g|t)^d}{d!}
          \exp\left(\frac{(|g|t)^2}{d+1}\right) .
$$
The [Bessel series](https://dlmf.nist.gov/10.2.E2) bounds the walk kernel between sites separated by $d$ by $B_d(t)$ for times of absolute length at most $t$. This gives
$$
\epsilon\ \ge\ \frac14
 \left[|J_n(2g\tau_+)|-A
          \left(\sum_{x\in S} B_{n-x}(\tau_-)^2\right)^{1/2}\right]_+^2 .
$$
For fixed $t_0>0$, finite $T>0$, finite $S$ and finite $A$, this is positive at a sufficiently large $n$. By the [large-order asymptotic](https://dlmf.nist.gov/10.19.E1), the target at site $n$ is asymptotic in magnitude to $(|g|\tau_+)^n/n!$. The ratio of each source bound to that target decays as $(\tau_-/\tau_+)^n$ times a fixed power of $n$. The midpoint shift ensures $\tau_+>\tau_-$ for any $t_0>0$. For $g=1$, $t_0=1$, $T=2$, $S=\{0\}$ and $A=1/2$, site $n=3$ gives $\epsilon\ge0.0261096$.

The same estimate constrains the effect of large action at fixed region and times. With $S\subset[-R,R]$ and $\rho=\tau_+/\tau_->1$, one may take $n$ to be the ceiling of $(\log A+(R+2)\log\log(A+e))/\log\rho$ as $A\to\infty$. The source term is then $o(1)$ relative to the target. Stirling's formula gives
$$
\log\!\frac1{\epsilon_*(A)}
 \ \le\ \left(\frac{2}{\log\rho}+o(1)\right)\log A\,\log\log A
$$
for the infimum $\epsilon_*(A)$ over allowed detectors. The logarithms are natural. This is a lower bound on the attainable error as a function of action, with the other parameters held fixed.

## A matching lattice limit for detector radius

Let $S=\{-R,\ldots,R\}$ and $F=\{j:|j|>R+L\}$ for an integer $L\ge1$. For this estimate retain the whole neutral apparatus, before projecting onto its vacuum-input state $\eta$. In the bath interaction picture the correction is an integral of sources in $S$ with total norm bounded by $A$. After advancing that picture by $c=T/2$ for the test, the component in $F$ differs from $P_F e^{-iH_0\tau_+}w\otimes\eta$ by at most
$$
\zeta=A\sup_{|s|\le T/2}\|P_F e^{-iH_0s}P_S\|
 \ \le\ \sqrt2 A\,e^{-\nu L+|g|T\sinh\nu}\qquad(\nu>0).
$$
For the last inequality, conjugate the walk by the one-sided exponential weight $e^{\nu X}$, where $X|j\rangle=j|j\rangle$. On finite-support vectors the transformed evolution has generator $g(e^\nu S_++e^{-\nu}S_-)$ with shift operators $S_\pm$. Its Fourier multiplier gives norm at most $e^{2|g||s|\sinh\nu}$. Unweighting on the distant half-line yields the first tail bound. The opposite exponential weight gives the other tail and the two projections are orthogonal.

Put $q_F=\|P_F e^{-iH_0\tau_+}w\|^2$. If the vacuum false-positive probability is $\alpha$, the neutral apparatus $\eta$ passes the zero-mark effect with probability $1-\alpha$. Project the occupied final state onto $F$ and apply the square root of the same effect. Its norm gives
$$
\beta\ge [\sqrt{q_F(1-\alpha)}-\zeta]_+^2
\quad\Longrightarrow\quad
\epsilon\ge q_F/2-\zeta\sqrt{q_F}.
$$
This bound tests the portion of the excitation whose apparatus state cannot differ appreciably from its state on vacuum.

An upper bound uses a local projection at the detector's arrival. Choose the normalized restriction of $u=e^{-iH_0t_0}|0\rangle$ to $\{-R+1,\ldots,R-1\}$, and take $P$ to be its projector. Insert $P$ in the [local phase-control identity](selector-late-continuum-readout.md#exact-encoding-at-an-addressable-initial-cut), with the bath continuing to hop. Conjugating by the phase on $P$ affects only the supporting sites and their nearest neighbors, all within $S$. Over a pulse of duration $\tau$ the change from the free Hamiltonian has total action at most $\pi/2+4|g|\tau$, since $\|H_0\|=2|g|$ and the phase can be monotone. The pulse realizes measurement of $P$ at arrival followed by free evolution. On vacuum it gives zero, and on the occupied input it misses precisely the probability outside the inner region. Thus the equal-prior error is half that missing weight. This upper bound uses a freely chosen positive pulse duration $\tau\le T$ and a total action allowance $A>\pi/2$. It permits finite peak strengths that grow if the available pulse window shrinks.

Let $t_0\to\infty$ with $R/t_0\to v\ge0$, $T/t_0\to0$ and $\log(1+A)/t_0\to0$, with positive observation windows and $A>\pi/2$. In the lower bound take a guard length $L=o(t_0)$ large enough for $\zeta\to0$, for example by using $\nu=1$ and $L=\lceil |g|T\sinh1+2\log(1+A)+\sqrt{t_0}\rceil$. The two radii in the lower and upper bounds differ by $o(t_0)$. The rescaled walk from a site obeys the [Konno weak limit law](https://arxiv.org/abs/quant-ph/0408140), with the arcsine density on velocities $[-2|g|,2|g|]$ for the hopping convention here. Therefore the infimum equal-prior error has the limit
$$
\lim_{t_0\to\infty}\epsilon_*=
\begin{cases}
 \displaystyle \frac12-\frac{1}{\pi}\arcsin\!\frac{v}{2|g|},
       & 0\le v\le2|g|,\\[4pt]
 0,    & v\ge2|g|.
\end{cases}
$$
At $v=0$ an input-independent guess supplies the upper bound. An asymptotic error budget $e\in(0,1/2)$ with a sublinear observation window therefore requires $v\ge2|g|\cos(\pi e)$. For $T/t_0\to\gamma>0$ and subexponential action, the same lower-bound argument gives a limit inferior of at least half the arcsine tail at velocity $(v+|g|\gamma)/(1+\gamma/2)$. To see this, take $L$ slightly larger than $|g|T$ using small $\nu$, then let the velocity slack go to zero. No matching upper limit is claimed for those longer windows.

## An explicit spatial-continuum bound for Gaussian input

For the free Hamiltonian $-\partial_x^2/(2m)$, let $w_a$ be the normalized centered real Gaussian whose position variance is $a^2$. Suppose $S\subset[-R,R]$ has positive finite length $|S|$. In the midpoint witness use $h_0=w_b(\cdot-y)$, with $y\ge R$ and $b>0$. Set
$$
B=a^2+b^2,\qquad
V_o=B+\frac{\tau_+^2}{4m^2B},\qquad
V_d=b^2+\frac{T^2}{16m^2b^2},\qquad
C_o=\frac{\sqrt{2ab}}{(B^2+\tau_+^2/(4m^2))^{1/4}},\qquad
C_d=\sqrt{|S|}(2\pi b^2)^{-1/4}.
$$
The target overlap is $C_o e^{-y^2/(4V_o)}$, by the Fourier Gaussian integral. For the source test, the freely propagated $w_b(\cdot-y)$ has position variance $b^2+s^2/(4m^2b^2)$ at time $s$. On $|s|\le T/2$ its norm over $S$ is bounded by $C_d e^{-(y-R)^2/(4V_d)}$. For free Gaussian propagation see [Robinett, Doncheski and Bassett](https://arxiv.org/abs/quant-ph/0502097). Thus
$$
\epsilon\ \ge\ \frac14
\left[C_o e^{-y^2/(4V_o)}-A C_d e^{-(y-R)^2/(4V_d)}\right]_+^2.
$$
Taking $b^2\ge T/(4m)$ makes $V_o>V_d$ even if $t_0=0$, and the target then decays more slowly in $y$. For $A>0$, one explicit choice is
$$
d=\frac1{4V_d}-\frac1{4V_o},\qquad k=\frac R{2V_d},\qquad
D=\max\{0,\log(2A C_d/C_o)\},\qquad
y=\max\left\{R,\frac{k+\sqrt{k^2+4dD}}{2d}\right\}.
$$
This ensures $\epsilon\ge C_o^2 e^{-y^2/(2V_o)}/16$. At fixed packet, detector region and times, it gives $\log(1/\epsilon_*(A))\le (2V_d/(V_o-V_d))\log A+O(\sqrt{\log A})$ as $A$ grows. This is an explicit control-action bound for a spatial continuum, including when the detector has no earlier copy of the mark.

Standalone numerical checks evaluated the midpoint witness at $T\ge t_0$, compared the lattice upper and lower bounds for packet ages up to 8,192, and reproduced the Gaussian overlap by quadrature with maximum error below $1.2\times10^{-12}$. The expressions bound the classical mark. Preserving or returning a designated conditional bath state imposes the additional constraints studied in the [marked-instrument comparison](selector-transported-label-locality.md#classical-report-versus-the-full-marked-state).

The [full marked-instrument limit](selector-ballistic-instrument.md) gives the corresponding exact static optimization and the sharper radius law when the conditional bath state and its reference correlations are included.

The [outgoing-mode comparison](selector-outgoing-mode-bound.md) removes the short-window restriction from the sharp label limit under the same subexponential action allowance. It also gives the full marked-instrument limit.
