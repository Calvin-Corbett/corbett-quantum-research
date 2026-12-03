# What uneven velocity coverage costs the quantum selector

A set of velocities missed by every path imposes a static quantum error even with feedback. At the maximum lattice group speed, two randomly chosen mirror sweeps with a carried excitation slot improve the large-deadline error from order $\Gamma^{-1/8}$ for a single prescribed path to at most order $\Gamma^{-1/6}$. In the limiting velocity-diagonal model, controls that preserve the occupied velocity have the $\Gamma^{-1/8}$ lower bound even with feedback. Here $\Gamma=1+\gamma$, with $\gamma$ the observation duration divided by packet age.

## A tail protected on all paths

Use the [speed-limited geometry](selector-speed-limited-detector.md) and the [feedback model and action allowance](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories). Write $E_L(b,\Gamma)$ for the optimal full marked-instrument half-diamond error at packet age $L$. The longest single-direction path reaches speed coordinate $b(1-\Gamma^{-1})$, and the union of all reachable velocities is the interval with these two opposite endpoints. Put
$$
q_{\rm union}=\mu\big\{|v|>b(1-\Gamma^{-1})\big\},
$$
where $\mu$ is the velocity law of the packet. If $q_*$ is the smallest missed weight on a single path, then
$$
\mathcal F(q_{\rm union})
\ \le\ \liminf_{L\to\infty}E_L(b,\Gamma)
\ \le\ \limsup_{L\to\infty}E_L(b,\Gamma)
\ \le\ \mathcal F(q_*).
$$
Here $\mathcal F$ is the [static two-mode optimum](selector-ballistic-instrument.md#the-exact-static-optimization). The upper bound uses a prescribed maximizing path.

For the lower bound, truncate the common exterior to compact velocity windows with a positive gap from the entire reachable interval. Normalize that component of the occupied input to a single protected mode. The [action-weighted comparison](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories) compresses every branch to leave this same mode untouched, with vanishing comparison error. The resulting apparatus operations and record-dependent controls act only on the complement of the protected mode. Even an arbitrary marked operation on that complement is subject to the static optimization. As the windows exhaust the common exterior, the protected mass tends to $q_{\rm union}$ and continuity gives the bound.

For the lattice at fixed speed cap $b<V$, both $q_{\rm union}$ and $q_*$ tend to $q_\infty=\mu\{|v|>b\}$ as $\Gamma$ grows. For $q_*$, the balanced one-turn path already has endpoints tending to $-b$ and $b$. Thus the lower and upper age limits both tend to exactly $\mathcal F(q_\infty)$ at large deadline. The [moment bound](selector-adaptive-instrument-optimum.md#a-finite-lower-bound-sdp) $\mathcal G(q_*)$ can be strictly weaker even at finite deadlines. For $q\le1/2$, a feasible moment choice is $a_0=1$, $b_1=1-2q$, $z_0=q/(1-q)$, $z_1=q(1-2q)/(1-q)$, with other moments zero. It has error $2q$. Since $\mathcal F(q)\sim(1+\sqrt2)\sqrt q/2$, choose a fixed sub-band cap with sufficiently small $q_\infty>0$. Then $\mathcal F(q_\infty)>2q_\infty$, and all sufficiently large finite $\Gamma$ give $\mathcal F(q_{\rm union})>\mathcal G(q_*)$. The arrangement of the missed modes matters in addition to their total mass.

## Two sweeps that redistribute an excitation

Now set $b=V$ and use the [site-origin arcsine law](https://arxiv.org/abs/quant-ph/0408140). Choose opposite paths with accessed intervals $[-Vx,Vy]$ and $[-Vy,Vx]$, with $x\le y$ on the reachable frontier. Both paths first visit the smaller endpoint and then traverse the common region before reaching their respective wings. Only the second leg uses pulses.

In the arrival interaction picture split the occupied codeword into four orthogonal components $u=c+i_++i_-+o$. The core $c$ is shared, the two wings $i_\pm$ are reached by just one path each, and the exterior $o$ is missed by both. Write $C=\|c\|^2$, $w=\|i_\pm\|^2$, and $q_0=\|o\|^2$, with $C+2w+q_0=1$. Suppose $4w\le C$ and put $\lambda=\sqrt{1-4w/C}$. The path visiting $i_\pm$ implements the following maps, with one neutral meter state for each output mark,
$$
\begin{array}{c|cc}
 &\text{vacuum input}&\text{occupied input}\\
\hline
0&\mathrm{vac}&o+i_\mp-i_\pm\\
1&0&\lambda c+2i_\pm .
\end{array}
$$
The stored excitation is emptied before the mark is read. The negative amplitude on the visited wing cancels its coherent contribution with the vacuum when the path label is discarded. The doubled wing in mark one compensates for the other path missing that wing. Reducing the core amplitude provides exactly the required excitation weight.

To realize these maps, use the velocity bins and [local gauge pulses](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses) on the second leg. In addition to the neutral meter carry a single charged storage slot initialized empty. When the occupied input reaches a core bin of amplitude $c_j$, the input pair consists of $c_j$ in that bin with meter zero and the existing stored amplitude $s$. Rotate to the output amplitudes $\lambda c_j$ in the bin with meter one and $\sqrt{|s|^2+(1-\lambda^2)|c_j|^2}$ in the slot. A two-dimensional unitary exists because the squared norms agree. Extend it on the local one-excitation sector and use the identity on the total vacuum. At the end of the core the stored amplitude has squared norm $4w$. In each visited wing bin of amplitude $i_j$, phase-flip its meter-zero state and rotate the slot against the bath bin with meter one, emitting amplitude $2i_j$. The phase flip and the slot rotation act on orthogonal states. Each pulse leaves already emitted bath modes and still unvisited modes alone. The last wing bin empties the slot. The rotations are determined from the known input mode in advance.

At finite age one uses the recovered core and wing bin weights in the rotation angles. Cut away small margins, and then take the age large before shrinking those margins. The coefficients converge to the displayed ones. Each gate on the neutral meter and charged slot preserves excitation number and can be localized by approximating its selected bath mode as in the moving-pulse proof. Replacing the selected mode changes the finite-rank gate by at most four times the change of its isometric embedding. Thus the same sum of norm errors vanishes, and the total action is $O(L/R_L)$ with detector radius $R_L$. This implementation uses coherent transport of an excitation in the apparatus between distinct bath modes.

## Error of the two-path instrument

Choose the two paths fairly and discard the choice. Put $d=i_+-i_-$ and $t=\lambda c+i_++i_-$. On the occupied input the mark-zero output is $|o\rangle\langle o|+|d\rangle\langle d|$, and the mark-one output is $|t\rangle\langle t|+|d\rangle\langle d|$. The only vacuum-to-occupied output coherence is in mark zero and equals $|\mathrm{vac}\rangle\langle o|$. In particular $d$ is orthogonal to both $t$ and $u$.

Number-phase covariance lets one take orthogonal reference vectors, as in the static optimization. For an occupied input weight $r$, the mark-zero difference splits into a two-by-two block with trace norm $\sqrt{r^2q_0^2+4r(1-r)q_0}$ and an orthogonal block of weight $2wr$. Mark one has trace norm $r(D+2w)$, where
$$
D=\big\||t\rangle\langle t|-|u\rangle\langle u|\big\|_1
 =\sqrt{(1+\|t\|^2)^2-4|\langle t,u\rangle|^2}.
$$
The full error of the mixture is therefore exactly
$$
\frac12\max_{0\le r\le1}
 \left[\sqrt{r^2q_0^2+4r(1-r)q_0}+r(D+4w)\right].
$$
Since $D\le(1+\|t\|)\|t-u\|$, $\|t\|\le1$ and $(1-\lambda)\sqrt C\le4w/\sqrt C$, this is $O(w+\sqrt{q_0})$ for $C$ near one.

Take
$$
 x=1-\frac{2}{1+\Gamma^{1/3}},\qquad y=1-\Gamma^{-2/3}.
$$
These endpoints satisfy the reachable-frontier equation. The arcsine law gives $q_0\sim (2\sqrt2/\pi)\Gamma^{-1/3}$ and $w\sim(2/\pi)\Gamma^{-1/6}$. Thus the mixture achieves an $O(\Gamma^{-1/6})$ error, improving on the best prescribed-path order $\Gamma^{-1/8}$. The common-tail lower bound is $\Omega(\Gamma^{-1/4})$ at $b=V$, since $q_{\rm union}\sim(2\sqrt2/\pi)\Gamma^{-1/2}$. The [sharp band-speed rate](selector-sharp-band-speed-rate.md) is $\Gamma^{-1/4}\log\Gamma$, obtained by combining multiple sweep lengths and using pairs of opposite bands for the lower bound. These statements take the packet age large at each deadline ratio before sending the ratio to infinity.

## A lower bound when operations leave the occupied velocity unchanged

In the ideal velocity-diagonal model the controls preserve the velocity of every surviving bath excitation. They act on the apparatus as on vacuum for an excitation in an unvisited interval, and they cannot refill a velocity subspace from outside it. This model permits classical feedback and arbitrary coherent meter states. The following argument is for this limiting control class.

Choose the two opposite edge intervals $T_\pm$ beyond velocity magnitude $V(1-\Gamma^{-1/2})$. Each has mass $m\asymp\Gamma^{-1/4}$. The reachability formula rules out any path visiting both, since the deadline for equal endpoint magnitudes $1-\Gamma^{-1/2}$ is $\Gamma(2-\Gamma^{-1/2})>\Gamma$. Under vacuum at least one edge $T$ has probability at most $1/2$ of entry. On the normalized packet component supported in $T$, the probability of ever entering $T$ is the same as on vacuum, because all control and measurement statistics agree up to first entry. The same agreement holds for the joint event of no entry and a one mark. Thus on that component the one-mark probability is at most $1/2+a$, where $a$ is the vacuum false-positive probability. For the full occupied input, the returned mark-one density has weight at most $m(1/2+a)$ in $T$, by velocity diagonality.

Let $v$ and $v^\perp$ be the normalized components of $u$ in $T$ and its complement. The norm-one observable $|v\rangle\langle v^\perp|+|v^\perp\rangle\langle v|$ has expectation $2\sqrt{m(1-m)}$ on the ideal one-mark output. Positivity bounds its magnitude on the actual one-mark output by $2\sqrt{m(1/2+a)}$. If the full half-diamond error is $\Delta$, then $a\le\Delta$ and
$$
\Delta\ \ge\ \sqrt{m}\left(\sqrt{1-m}-\sqrt{1/2+\Delta}\right).
$$
For small $\Delta$ and large $\Gamma$ the parenthesis is bounded below by a positive constant. This gives $\Omega(\Gamma^{-1/8})$ even with feedback in the velocity-diagonal model. Moving an excitation between velocities is therefore essential for achieving the faster decay within this comparison.

Standalone numerical checks reproduced the bin transfers on 300 random core and wing decompositions and compared the trace-norm formula against direct Choi blocks on 3,600 reference weights. The largest absolute discrepancy in either check was below $6\times10^{-16}$.
