# Optimizing irreversible outcome times

A time-by-time average quantum state constrains the probability that a proposed mechanism has already reached an exact outcome. It can permit a best result at each deadline without permitting one causal law that attains all of them. A binary dephasing model has a single exact receiver that is optimal at every deadline. Three outcomes already give a counterexample. This follows the distinction between averaged and conditional dynamics in the [preceding outcome-selection calculation](README.md).

## Exact outcomes at a fixed deadline

Fix pointer alternatives $|i\rangle$ and strictly positive initial weights $p_i$, with $|\psi_0\rangle=\sum_i\sqrt{p_i}|i\rangle$ after choosing phases. There is no Hamiltonian that mixes the alternatives. Suppose unconditioned evolution is pure dephasing,
$$
 \rho_{ij}(t)=\sqrt{p_ip_j}\,C_{ij}(t),\qquad
 C_{ij}(t)=e^{-\gamma_{ij}t},\qquad C_{ii}(t)=1.
$$
The models below have a vacuum output of a real diagonal Markov coupling, so $C_{ij}(t)$ is the overlap of the coherent field histories of branches $i,j$, and the overlaps multiply over disjoint time intervals. This is the usual nondemolition field realization. A bare one-time average alone is enough for the necessary positivity constraint below.

By an **exact settled outcome** mean a declaration of sector $i$ whose actual conditional state is supported there and remains there in this undriven experiment. Let $f_i(t)$ be the probability that this occurred by $t$. Necessarily
$$
 f_i(t)\ge0,\qquad
 X(t):=\rho(t)-\operatorname{diag}f(t)\succeq0,\qquad
 f_i(s)\le f_i(t)\quad(s\le t).
 \tag{1}
$$
Indeed, $X(t)$ is the unnormalized state contributed by histories that remain unsettled. The diagonal constraints $f_i(t)\le p_i$ follow from positivity. The last inequality is the permanence requirement, independent of whether the unresolved branch weights have continuous paths, discontinuities, or extra memory.

At one fixed time the smallest possible unsettled probability is the minimum trace of $X(t)$ under the first two conditions of (1). For the pure coherent output every such positive slack is physically achievable at the fixed time. To see this, let $v_i$ be the weighted environment vectors $\sqrt{p_i}|E_i(t)\rangle$, whose Gram matrix is $\rho(t)$ in this real encoding. Choose vectors $w_i$ with Gram matrix $X(t)$. The two lists
$$
 v_i,\qquad \sqrt{f_i(t)}\,|{\rm declare}\ i\rangle\oplus w_i
$$
have the same Gram matrix. The correspondence therefore is an isometry on the span of the input states, and measurement of the orthogonal declaration slots gives the desired exact labels with an inconclusive remainder. This acts only on emitted light. It preserves the unconditioned system evolution, and the emitted declaration can be copied without feeding back into the system. This fixed-time optimization is the established problem of unambiguous discrimination of pure states. The additional question is whether its solutions can be nested in time. [Jaeger and Shimony, unequal-prior binary discrimination](https://doi.org/10.1016/0375-9601(94)00919-G). [Peres and Terno, three-state discrimination](https://arxiv.org/abs/quant-ph/9804031). [Eldar, the semidefinite formulation](https://arxiv.org/abs/quant-ph/0206093).

There is a converse on any finite list of deadlines. If vectors $f(t_j)$ obey (1) and start from zero declarations, the full list is reachable by a single causal receiver with retained quantum memory. At time $s$ keep a weighted unresolved field-memory vector for each branch with Gram matrix $X(s)$. The next field interval multiplies its overlaps by $C(t-s)$, including diagonal factor one. The resulting Gram matrix is
$$
 X(s)\circ C(t-s)=\rho(t)-\operatorname{diag}f(s).
$$
Here $\circ$ denotes entrywise multiplication. Its difference from $X(t)$ is exactly the nonnegative diagonal increment of $f$ between $s$ and $t$. Use the same isometry on the unresolved memory and the new field to declare just those increments and keep the residual. By induction this realizes the whole finite schedule. This construction applies on a finite list of deadlines. The [continuous receiver](continuous-record-receiver.md) gives a bounded input–output realization on smooth constant-rank intervals and a uniform cumulative approximation across rank changes. An [adapted continuous measurement law](exact-causal-record.md) also exists for arbitrary right-continuous feasible schedules. Exact bounded control with all unresolved information in memory has a separate rank-growth obstruction.

## Binary case: one causal receiver is optimal at every time

Let the less probable sector have weight $p\in(0,1/2]$, the other $1-p$, and write $\Gamma=\gamma_{12}$. At time $t$, the off-diagonal magnitude is $c(t)=\sqrt{p(1-p)}e^{-\Gamma t}$. If the unresolved diagonal weights are $x_1,x_2$, positivity gives $x_1x_2\ge c(t)^2$ with $x_1\le p$ and $x_2\le1-p$. The minimum unresolved probability is
$$
 S_*(t)=
 \begin{cases}
 p+(1-p)e^{-2\Gamma t}, & 0\le t\le t_*,\\
 2\sqrt{p(1-p)}\,e^{-\Gamma t}, & t\ge t_*,
 \end{cases}
 \qquad t_*=\frac{1}{2\Gamma}\log\frac{1-p}{p}.
 \tag{2}
$$
When $c(t)>p$, the minimizer keeps the first diagonal at $p$ and takes $x_2=c(t)^2/p$. Once $c(t)\le p$, equal unresolved weights $x_1=x_2=c(t)$ minimize the trace. This is the known binary unambiguous-discrimination curve applied to the time-growing coherent output.

For an explicit continuous receiver, use the real diagonal optical coupling $\sqrt{\Gamma/2}\,Z$, with $Z$ the sign observable. Until $t_*$ displace the field to null the less probable sector. A photon click certifies the more probable sector; an undecided run has the two unnormalized weights $p$ and $(1-p)e^{-2\Gamma t}$. At $t_*$ they are equal. Then split the light equally and displace one arm to null each sector. The active arm has click rate $\Gamma$ and certifies its label. A no-click continuation keeps the weights balanced. This prescription uses the same receiver for every requested deadline. A click corresponds to an exact projection into the pointer sector. With further evolution of the same nondemolition coupling that sector persists. The probability of eventual declaration of each sector equals its initial weight because the trajectories have a trace-preserving average with unchanged diagonals and $S_*(t)\to0$.

Integrating the survival curve gives the least mean time to an exact declaration under this averaged law and prior,
$$
 \mathbb E[T]_{\min}
   =\frac{1+2p+p\log[(1-p)/p]}{2\Gamma}.
 \tag{3}
$$
For a balanced preparation this is $1/\Gamma$, the average time for a projective Poisson read. This construction uses the physical pointer basis and the standard quantum law for photon counts. It supplies an actual conditional jump mechanism once those measurement outcomes are stipulated. [Banaszek, displaced photon-counting receiver for two coherent states](https://arxiv.org/abs/quant-ph/9901067). [Katz, Samorodnitsky and Kochman, continuous coherent-state receivers](https://arxiv.org/abs/2311.02366).

## Three outcomes: optimal deadlines can be incompatible

Take a real diagonal field coupling with amplitudes $(0,\sqrt2,-\sqrt2)$ and weights
$$
 p_1=p=\frac{25}{43},\qquad p_2=p_3=q=\frac{9}{43}.
$$
The squared amplitude differences divided by two give $\gamma_{12}=\gamma_{13}=1$ and $\gamma_{23}=4$. With $u=e^{-t}$ set
$$
 b(t)=\sqrt{pq}\,u=q\frac53 u,\qquad c(t)=q u^4.
$$
The two center-to-outer coherences are $b$, and the coherence between the outer alternatives is $c$. Consider the two deadlines
$$
 u_1=\frac{33}{40},\qquad u_2=\frac34,\qquad t_i=-\log u_i .
$$
At each deadline the unique fixed-time optimizer in (1) has unresolved weights
$$
 x_1^*(t)=2b(t),\qquad x_2^*(t)=x_3^*(t)=b(t)-c(t).
 \tag{4}
$$
For the proof, use $y=(1,-1,-1)^T$. For any positive $X$ with the stipulated off-diagonal entries, $y^TXy\ge0$ gives $\operatorname{tr}X\ge4b-2c$. Equality forces $Xy=0$, which fixes all three diagonal entries as in (4). The candidate eigenvalues are $0$, $3b$ and $b-2c$. At the two specified deadlines $b>2c$, $2b<p$, and $b-c<q$, all by substitution of the rational $u_i$. So (4) is feasible and uniquely optimal.

On the entire interval from $t_1$ to $t_2$, the unresolved outer weight $b-c$ increases because $4u^3>5/3$. In particular
$$
 x_2^*(t_2)-x_2^*(t_1)=0.004572029433\ldots>0.
$$
Thus the optimal declared probability for outcome 2 drops from $0.0184710120$ at $t_1$ to $0.0138989826$ at $t_2$, even though the best total declaration probability increases. The same happens to outcome 3. An irreversible history cannot realize both optimal snapshots. This contradiction follows already from nonnegative probabilities and monotonicity of the declarations; it also applies to a trajectory mechanism with arbitrary hidden dynamics consistent with this mean state.

### An attainable two-deadline compromise

One can quantify the incompatibility by minimizing the larger survival excess above the two fixed-time optima. By symmetry, average over exchange of sectors 2 and 3. At a deadline with off-diagonal entries $b,c$ and common unresolved outer weight $x$, positivity requires $x\ge c$ and center weight $a\ge2b^2/(x+c)$. The smallest possible survival at that $x$ is
$$
 F_t(x)=\frac{2b^2}{x+c}+2x,\qquad
 F_t(x)-F_t(x_2^*)=\frac{2(x-x_2^*)^2}{x+c}.
 \tag{5}
$$
A causal pair has $x(t_1)\ge x(t_2)$. For a lower bound ignore the monotonicity constraint on $a$ and optimize (5) subject to the order on the outer weights. A best pair can use a common $x\in[x_2^*(t_1),x_2^*(t_2)]$. If the two weights bracket part of that interval, choosing a common point in the intersection moves both toward their respective minima. If both weights lie on the same side, moving them to the nearest endpoint of the interval improves both. For any common $x$ in this interval, $a(t)=2b(t)^2/(x+c(t))$ is nonincreasing between the deadlines, since its logarithmic derivative is $2(c(t)-x)/(x+c(t))\le0$. The ignored order on $a$ therefore holds for the best pair, as do the upper bounds $a\le p$ and $x\le q$.

The two excesses in (5) are equal at the unique minimax point. It gives $x=0.193181304032\ldots$ and a minimum unavoidable maximum survival excess of $3.80674294\times10^{-5}$. The two-deadline isometry construction attains that compromise. The positive separation is more general than this numerical value: for any two unique optima with nonmonotone declarations, compactness already enforces a strictly positive compromise.

### Independent checks and scope

Exact rational substitution verified all feasibility and derivative inequalities at the two specified deadlines. Numerical eigenvalues of the two candidate matrices independently gave $(0,0.0938719295,0.8633720935)$ and $(0,0.128957779,0.784883721)$. A direct constrained numerical optimization over separate diagonal weights for both deadlines returned the same two-time excess $3.80674294\times10^{-5}$ as the scalar minimax solution. The binary integral in (3) was independently checked by quadrature for $p=0.1$, $0.25$ and $0.5$, giving $\Gamma\mathbb E[T]=0.7098612289$, $0.8873265361$ and $1$, respectively.

The model specifies stable sectors and the averaged pointer dynamics, and analyzes when exact outcome records can be released. The obstruction concerns **irreversible declarations across time**. Established fixed-time discrimination gives the separate optima in this comparison. A fundamental mechanism that makes one outcome actual remains open. An objective candidate needs a coherent temporal law for declarations in addition to fitting the averaged channel or a collection of separately optimized endpoint experiments.
