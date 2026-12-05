# Accumulating weak selector interventions

The [dense-grid construction](selector-stopping-time-grids.md) treats finite sequences of record-triggered interventions. Now let their times increase to a possibly random accumulation time inside the experiment. A sufficient condition for a continuation through that cut is summable coherent change in the reference-outcome component, together with square-summable changes in the orthogonal components. Both are conditions on the actual controlled instruments. They allow infinitely many genuine interventions on almost every run and give convergence in trace distance with the waveform and all intervention outcomes retained.

## One space for all truncations

Use the strongly continuous record and system model from the dense-grid construction, with possibly unbounded memory. At stage $n$ a stopping time $\tau_n$ and a finite-outcome instrument can depend on the accessible original record and the earlier instrument outcomes. On each earlier outcome branch, $\tau_n$ is a stopping time of the original record. Require the sequence to be nondecreasing along each full path and outcome string, with $\tau_n\le T$. For an instrument with several Kraus operators per outcome, temporarily include the Kraus index and forget it at readout. Use coherent Kraus isometries, with later controls diagonal in the recorded earlier outcomes. Only designated outcome labels enter feedback.

Let $\mathcal K_n$ be the new register at stage $n$, with unit background vector $e_n$. Use the incomplete tensor product with these reference vectors. A run truncated after stage $N$ fills every unused register with $e_n$. In the classical readout basis this pads the missing outcomes with independent background draws on one common record space. All comparisons below use that padding. In particular they compare the record and quantum output on one space rather than comparing finite strings of different lengths.

Write $\Psi_n=V_n\Psi_{n-1}$ for the pure history vector after stage $n$, including its fresh register and the unchanged background tail. The isometry $V_n$ acts on the system at the stopped cut and can be controlled by the original record and earlier registers. It acts trivially on registers beyond $n$. Decompose along $e_n$:
$$
B_n=(I\otimes\langle e_n|)V_n,\qquad
C_n=(I\otimes(I-|e_n\rangle\langle e_n|))V_n .
$$
Here $B_n$ maps into the space before the new register is added. Suppose, on the eligible incoming histories,
$$
\|(B_n-I)\xi\|\le b_n\|\xi\|,\qquad
\|C_n\xi\|\le c_n\|\xi\|,
\qquad
\sum_n b_n<\infty,\quad \sum_n c_n^2<\infty. \tag{1}
$$
The estimates may be checked on each adapted block, with the same bounds on all the blocks. Bounds on the actual prefix vectors, summable in the same way, suffice for a fixed experiment. Uniform bounds on an input space give an instrument limit on that space. The chosen coherent realization and its reference vectors are part of this sufficient test.

## The tail estimate and a restart at the accumulation time

In the common Hilbert space,
$$
\Psi_n-\Psi_{n-1}
=(B_n-I)\Psi_{n-1}\otimes e_n+C_n\Psi_{n-1},
$$
with the later background tail implicit. The second term is orthogonal to the corresponding term from any earlier stage. At register $n$ it is perpendicular to $e_n$, while all earlier increments still have $e_n$ there. This statement uses no independence of the system, memory, controls or past outcome register. Consequently, for a normalized input and $M>N$,
$$
\|\Psi_M-\Psi_N\|
\le \sum_{n=N+1}^M b_n+\left(\sum_{n=N+1}^M c_n^2\right)^{1/2}. \tag{2}
$$
The limit is normalized. If only the $b_n$ bound is available, the isometry identity gives $\|C_n\xi\|^2=\|\xi\|^2-\|B_n\xi\|^2\le2b_n\|\xi\|^2$. Separate estimates of $c_n$ can give a better tail bound. In particular, a weak family with $b_n=O(\varepsilon_n^2)$ and $c_n=O(\varepsilon_n)$ is covered by $\sum\varepsilon_n^2<\infty$, even when the individual deviations are not absolutely summable.

The local register readouts define one countably additive projection-valued measure for the sequence of outcomes. For example, its cylinder projections represent the continuous cylinder functions of the product of the finite outcome spaces, so the spectral theorem gives the measure on that compact product. It commutes with the original record projection-valued measure. Reading both and reducing to the terminal system and any untouched reference contracts trace distance. Thus (2) bounds trace distance, with the factor $1/2$ convention, for the entire classical–quantum output as well. With uniform bounds, the finite-prefix isometries converge in operator norm on the common input space, giving a completely positive normalized instrument and the same bound on reference-extended inputs. The limit preserves the causal joint statistics of every finite prefix, since later instruments preserve the projections already born there.

The limit vector is also eligible for a new operation at the accumulation time. Let $\tau_*=\sup_n\tau_n$ on the product of the original path and the full intervention outcome string. The event $\{\tau_*\le q\}$ is measurable with respect to the original record through $q$ together with the outcome string, because it is the intersection of the corresponding events for the finite stops. At and after $\tau_*$ the outcomes in that string have all been generated. For the proof use the earlier stopped-space test with the original reachable spaces $E_q$ tensored with the outcome-register space and with these classes of product events.

For any finite ceiling grid of $\tau_*$, the event for its value $q$ is contained in $\{\tau_n\le q\}$ for every $n$. The latter projection applied to $\Psi_n$ gives a vector in $E_q$ tensored with the registers. In fact, on each earlier outcome branch $\Psi_n$ is in the stopped space for $\tau_n$. A projection onto $\{\tau_n\le q\}$ therefore puts it in $E_q$: use successively finer ceilings of $\tau_n$ and right continuity of $E_q$. Product events involving record data through $q$ and any register outcomes preserve that subspace. Hence projecting $\Psi_n$ onto the ceiling event for $\tau_*$ gives a vector there as well. Pass to $\Psi_\infty$ in norm, then intersect over ceiling grids, to obtain eligibility at $\tau_*$. The stopped construction now permits a finite continuation at or after this cut, with choices depending on the accumulated outcomes and the available original record. This use of the full outcome string starts only once its entire prefix sequence has been emitted.

## An adaptive weak family and a grid bound

At stage $n$, let the stopped record and previous outcomes choose any self-adjoint system operator $G_n$ with $\|G_n\|\le1$. The two reported Kraus operators are
$$
K_{n,\pm}=2^{-1/2}\exp(\pm i\varepsilon_n G_n).
$$
With background vector $(|+\rangle+|-\rangle)/\sqrt2$, the background component of the isometry is $\cos(\varepsilon_n G_n)$ and its orthogonal component is $i\sin(\varepsilon_n G_n)$ in the one-dimensional complement. Thus $b_n\le\varepsilon_n^2/2$ and $c_n\le|\varepsilon_n|$. There is no need for the chosen $G_n$ to commute across stages. For example, use alternating Pauli axes selected by earlier signs, with $\varepsilon_n=1/n$ at times $T_*(1-2^{-n})$. Every run has infinitely many weak pulses by $T_*$. The full record and terminal state nevertheless have the limit (2).

If a finite truncation to $N$ stages is rounded to a grid of mesh $h$, the finite-stage result bounds its timing error by $dN\omega(h)$ on the same record space, followed by the same independent tail padding. Combining the estimates gives
$$
D(\mathcal I_\infty,\mathcal I_{N,h})
\le \min\left\{1,\ \sum_{n>N}b_n+\Big(\sum_{n>N}c_n^2\Big)^{1/2}
                      +dN\omega(h)\right\}. \tag{3}
$$
This comparison is for the accumulating stage sequence through a fixed terminal readout. If the policy uses a finite continuation after the accumulation cut, convergence of that continuation also uses the stopped-domain construction above. Equation (3) rounds the same intended prefix rules, as in the finite-stage result. With $\varepsilon_n=1/n$ and a square-root timing modulus $\omega(h)=O(\sqrt h)$, taking $N$ of order $h^{-1/3}$ gives a full-output error of order $h^{1/6}$ for this bound.

## When the endpoint fails in trace distance

An exact control is the commuting qubit family with independent fair signs $\sigma_n=\pm1$, each applying $\exp(i(m_n+\sigma_n\varepsilon_n)Z)$, starting at the positive $X$ eigenstate. Take $m_n,\varepsilon_n\to0$. Truncations are on the same fair sign space. Given a sign string, the trace distance of the two pure final states at stages $N,M$ is $|\sin(S_{N,M})|$, with $S_{N,M}=\sum_{n=N+1}^{M}(m_n+\sigma_n\varepsilon_n)$. In particular,
$$
\mathbb E\sin^2 S_{N,M}
=\tfrac12\left(1-\cos\left(2\sum_{n=N+1}^M m_n\right)
                   \prod_{n=N+1}^M\cos(2\varepsilon_n)\right).
$$
Because $\mathbb E\sin^2 S\le \mathbb E|\sin S|\le\sqrt{\mathbb E\sin^2 S}$, this expression characterizes the Cauchy condition for the full output. For small $\varepsilon$, $-\log\cos(2\varepsilon)$ is comparable to $\varepsilon^2$. If $\sum\varepsilon_n^2$ diverges, for every sufficiently large $N$ the product vanishes as $M\to\infty$, and the joint trace distance is bounded below along such tails by values tending to $1/2$. If the squares sum, the tail products tend uniformly to one, and convergence is equivalent to the drift sums being Cauchy modulo $\pi$. Thus this example also allows conditionally convergent drift. For $m_n\to0$, being Cauchy modulo $\pi$ forces the real sums to be Cauchy: sufficiently small steps and a tail confined to a proper small arc prevent transitions between its lifts.

Two cases give distinct failures. With $m_n=0$ and $\varepsilon_n^2$ nonsummable, the final reduced qubit converges to complete dephasing while the full sign-resolved state fails the Cauchy test. With $m_n=1/n$ and $\varepsilon_n=0$, the centered component vanishes, but the harmonic coherent rotation gives pairs of truncations with distance approaching one. Square-summable pulse strengths alone therefore do not control both errors.

The record alone can also retain the failure. Take scalar Kraus operators $\sqrt{(1\pm\varepsilon_n)/2}\,I$ with $0<\varepsilon_n\to0$, and fair padding. The quantum state is constant. The Hellinger affinity between two truncated record laws is the product over the intervening stages of $(\sqrt{1+\varepsilon_n}+\sqrt{1-\varepsilon_n})/2$. If the squares diverge, that product tends to zero for arbitrarily long tails. Total variation is at least one minus the affinity, so it can approach one. Consistent finite record marginals alone still yield a product law. They do not establish convergence in the full record metric.

## Scope

The criterion concerns one specified sequence of accumulating, possibly adaptive interventions on a common marked process, with a defined background record for truncations. It supplies a normalized limit and a restart for this class. More general limits may depend on cancellation of coherent terms, the choice of dilation or the topology of the record. The [earlier nonaccumulation argument](continuum-memory-rank.md#22-repeated-random-interventions-and-a-nonaccumulation-condition) suppresses the probability of a long sequence. Here convergence can occur even when every run has an infinite sequence.

The reference-vector Hilbert space uses [von Neumann's infinite tensor product](https://www.numdam.org/item/CM_1939__6__1_0/). For weak repeated-interaction scaling and quantum stochastic limits see [Attal and Pautrat](https://arxiv.org/abs/math-ph/0311002). The biased product-record example is the elementary affinity calculation behind [Kakutani's product-measure criterion](https://doi.org/10.2307/1969123). The estimates here concern convergence of one accumulating policy and its complete readable record. No priority claim is made.
