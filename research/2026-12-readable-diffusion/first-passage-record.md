# A readable selection event triggered by the continuous record

## 1. An online event, not a hidden timestamp

Take the [compatible diffusive instrument](continuum-record-with-memory.md) with a time-independent bounded self-adjoint $L$ and no Hamiltonian before the trigger. On the reference Wiener space its Kraus process is $K_t=\exp(LY_t-L^2t)$. Declare an event at the first crossing of a level $b>0$ by the observed current, $\tau=\inf\{t:Y_t\ge b\}$. Use a finite horizon $T$, with a separate no-hit outcome. At the declared event stop the monitor and apply a prescribed unitary $V(\tau)$, continuous in its time argument and fixed before the run. The same construction works when $L$ and $V$ act on a joint system and quantum memory. First-passage statistics of monitored currents are established in [First Passage Times for Continuous Quantum Measurement Currents](https://arxiv.org/abs/2308.07810). The calculation here retains the outcome-resolved state and asks how the stopping record behaves under refinement.

The hit branch at a measurable set of times $D\subset(0,T]$ has CP map

$$
J_{\rm hit}(D)(\rho)=
\mathbb E_0[1_{\{\tau\in D\}}\,V(\tau)K_\tau\rho K_\tau^\dagger V(\tau)^\dagger].
$$

The no-hit branch uses $1_{\{\tau>T\}}K_T\rho K_T^\dagger$. Their sum is trace preserving by optional sampling of the positive matrix martingale $K_t^\dagger K_t$ at $\tau\wedge T$, since the hit correction is unitary. The same construction with an extra indicator retains any desired path event up to the stopping time. The stopped likelihood also defines a law on the full reference extension through $T$, if one keeps the unmonitored Wiener tail as a mathematical comparison variable.

Continuity gives $Y_\tau=b$ on a hit. The reference Brownian first-passage density is $p_b(t)= b\,e^{-b^2/(2t)}/\sqrt{2\pi t^3}$ for $t>0$, by reflection. Hence the operator-valued hit map has density $p_b(t)\,V(t)e^{bL-tL^2}\rho e^{bL-tL^2}V(t)^\dagger$. For an eigenstate with $L$ eigenvalue $\ell$, the hit-time density is $p_b(t)\exp(2b\ell-2t\ell^2)$, the classical first-passage density of Brownian motion with drift $2\ell$. This is a normalization and sign control. The zero-coupling case recovers the reference distribution and a state-independent trigger. No-hit trials remain part of the instrument.

For the stated ideal continuum monitor the event indicator and actual event time are functions of the path seen by the detector at the event. Reading them means copying the committed record. It does not insert a second monitor or apply $V$ twice. Ignoring the extra copy preserves all subsequent tester statistics under the original policy. This is R1 and R2 for the declared first-passage event. It makes no claim about a spontaneous event not defined by the accessible path.

## 2. Discrete detection converges, but exact timestamp laws stay singular

On a sequence of refined dyadic grids containing $T$, let $\tau_h$ be the first sampled time with $Y_{t_k}\ge b$, with the same no-hit outcome. Run the exact Gaussian increment instrument until $\tau_h$ and apply $V(\tau_h)$ on a hit. Then every grid is an exactly normalized CP experiment by conditional completeness at each step, or by the same martingale argument at $\tau_h\wedge T$.

Under the common reference Wiener construction, the hit indicator agrees eventually almost surely and $\tau_h\to\tau$ on hits. The strong Markov property gives strictly above-threshold excursions arbitrarily soon after a hit before $T$, and continuity then gives a nonempty interval where a sufficiently fine grid samples one. Before the first crossing no grid sample can detect a hit. The exceptional event $\tau=T$ has probability zero. This setup does not provide a universal finite-grid error rate. For the sensitivity of discrete boundary crossing in more general diffusions see [Gobet, Weak approximation of killed diffusion using Euler schemes](https://doi.org/10.1016/S0304-4149(99)00109-X).

The stopped Kraus operators, with their hit corrections, therefore converge almost surely. Their norms at all stops up to $T$ are dominated by $\exp(\|L\|\sup_{t\le T}|Y_t|)$ under the reference law, which has finite moments of every finite order. Dominated convergence gives mean-square Kraus convergence and thus uniform trace-norm convergence of CP outputs on common path events, with arbitrary input and retained reference. It also gives convergence on fixed timestamp bins whose boundaries have zero probability under the continuous law, since the reported bin and hit indicators then converge almost surely. Continuous test functions of the timestamp converge in the same way.

That does **not** give total-variation convergence on the space of exact reported timestamps. Take the countable set of all dyadic grid times from the sequence, excluding the no-hit symbol. The continuum assigns that set probability zero, since its hit law has a density. On each grid the event has the full grid hit probability, which tends to the generally positive continuum hit probability. The distinction is between agreement on common underlying path tests or fixed resolution reports, and agreement on every measurable query of the reported timestamp. A continuum selector should identify the tested record resolution explicitly when using discrete convergence to justify readable event times.
