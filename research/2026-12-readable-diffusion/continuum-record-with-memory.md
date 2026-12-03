# A compatible continuum instrument with persistent quantum memory

## 1. Common record law under refinement

The [bath-memory study in PR #15](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/15) raises the step-to-zero question for readable records. Here the detector output is an actual continuous measurement current and the system can retain a separate quantum memory. There is a single CP path instrument underneath the reporting grids. This is an application of the reference-probability construction of [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741) and [Barchielli and Gregoratti on non-Markovian evolution and feedback](https://arxiv.org/abs/1111.6840), not a derivation from the selector axioms.

On a finite-dimensional joint space $S\otimes M$ take a bounded Hamiltonian $H_t$ and bounded self-adjoint monitoring operator $L_t$. They need not commute with each other, and the Hamiltonian may couple the system $S$ to the memory $M$. For bounded predictable coefficients on a reference Wiener path $Y$, the linear Itô evolution is

$$
dK_t=\left(-iH_t-\tfrac12L_t^2\right)K_t\,dt+L_tK_t\,dY_t,\qquad K_0=I .
$$

For events $B$ in the output history through $t$ the unnormalized path instrument is $J_t(B)(\rho)=\mathbb E_0[1_B K_t\rho K_t^\dagger]$. Complete positivity follows from the integrand. The Itô drift of $K_t^\dagger K_t$ vanishes and bounded coefficients give finite fourth moments on bounded horizons, so this is a true matrix martingale. The full-space map is trace preserving, and the density $\operatorname{tr}(K_t\rho K_t^\dagger)$ gives the physical path law. Its martingale property ensures that later choices do not alter the probabilities already recorded. In particular a later deterministic control with its outcomes ignored cannot change the prefix distribution. At finitely many declared times one can compose these instruments with ordinary CP outcome maps, including controls conditioned measurably on earlier accessible records. For each fixed protocol, omission of a scheduled control slot means insertion of the identity. Returning only some recorded coordinates just marginalizes the common instrument. A probability law on $Y$ and a quantum state on $S\otimes M$ are both retained when checking these claims.

## 2. A CP-preserving time-grid convergence check

For an explicit convergence control, first take deterministic bounded, piecewise Lipschitz $H_t,L_t$ and grids containing their break points. At a step $h$ starting at $t_k$, use the frozen operators and the same reference Wiener increment $\Delta Y_k$ as in the continuous comparison. Set

$$
G_k=e^{-iH_{t_k}h}\exp(L_{t_k}\Delta Y_k-L_{t_k}^2h).
$$

Each timestep is a CP instrument. The Gaussian expectation of $G_k^\dagger G_k$ is exactly $I$, even when $H_{t_k}$ and $L_{t_k}$ do not commute. For fixed $L$ this is the exact Gaussian increment instrument. To see convergence with both operators present, compare it to the Euler update $I+(-iH_{t_k}-L_{t_k}^2/2)h+L_{t_k}\Delta Y_k$. Taylor expansion under the Gaussian law gives the centered leading difference $L_{t_k}^2((\Delta Y_k)^2-h)/2$. The full difference has conditional mean $O(h^2)$ and conditional mean-square norm $O(h^2)$, uniformly for bounded coefficients. The mean bound follows directly from the Gaussian moment generating function. The norm bound follows from the Gaussian moments with the bounded matrix exponentials.

For clarity, use the Hilbert–Schmidt norm for matrices in the error recursion. The conditional second moment of each multiplicative step is bounded by $1+Ch$ as an operator on the squared matrix norm. This bound is exact for $G_k$ in expectation and follows by expansion for Euler. The accumulated Euler-versus-split squared error satisfies a recursion of the form $e_{k+1}\le(1+Ch)e_k+Ch^2$. In the cross term, the conditional expectation of the step difference times the step matrix is $O(h^{3/2})$ or smaller: pair the $O(\sqrt h)$ random part of the step with the $O(h)$ root-mean-square difference, and use the $O(h^2)$ mean for its deterministic part. Young's inequality then absorbs the cross term at cost $Ch e_k+Ch^2$. With $e_0=0$ this gives $e_k=O(h)$ on a fixed bounded interval. Combine it with mean-square Euler convergence for bounded piecewise Lipschitz time coefficients. One gets convergence of the split Kraus product $K^h_T$ to $K_T$ in mean square at the horizon. This is a stochastic splitting check, not a general proof for arbitrary feedback discretizations.

The bound upgrades to an instrument test. Extend the discrete reference law by filling in Wiener bridges between its samples. Under this extension $K^h_T$ only depends on the observed increments, and marginalizing every bridge recovers the original grid instrument. For any common measurable path event $B$ and input with a retained reference, the difference of the two unnormalized outputs in trace norm is at most

$$
\|\rho\|_1\,\mathbb E_0[(\|K^h_T\|+\|K_T\|)\|K^h_T-K_T\|].
$$

The right side is independent of $B$ and tends to zero by Cauchy–Schwarz and the uniform second-moment bound. Thus the interpolation converges uniformly on common record tests without discarding the conditioned quantum output. The bridges are a comparison on a common sample space, not observable extra data on the physical discrete grid.

## 3. Quantum memory and a passive reader coexist

Store an arbitrary qubit input of $S$ in a memory qubit $M$ with a SWAP, reprepare $S$ by the same fixed causal break for all inputs, then SWAP the memory back. Both SWAP gates can be realized by smooth bounded Hamiltonian pulses on finite intervals with monitoring disabled during the gates. Afterwards monitor $Z_S$ over an interval of length $\tau$ with $L=aZ_S/2$ for $a>0$. The two choices of earlier $Z$ eigenstates produce final currents with means $+a\tau$ and $-a\tau$ and variance $\tau$, despite the same intermediate causal break. The SWAP also preserves arbitrary superpositions and entanglement with a reference, so the memory slot is quantum, even though the witness only needs two input states. The observed current is a separate classical output and is never coherently recombined with the memory.

Reading that current through any past time means copying a function of the already emitted path. On each path the copy leaves the conditioned system and memory state intact. Ignoring the copy therefore preserves all later joint path and quantum tester statistics for the same policy. This supplies R1 at the granularity of the actual output path and R2 for its passive reader, while the reduced process on $S$ has memory. The construction does not read out hidden bath variables or establish that a selector with an endogenous collapse must furnish such a current.
