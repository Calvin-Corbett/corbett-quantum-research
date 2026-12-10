# Continuous readout when a bath counter loses the jump directions

A bath counter can report every transition time while forgetting which channel fired. A reported click still reverses a binary pointer, so the receiver can track the parity of all registered flips. The initial label is distinguishable through either the homodyne signal after correcting for this parity or the differences between the two click waiting times. Missed flips eventually change the relation between the registered parity and the initial label.

For the binary Markov pointer specified below, let $h_+,h_-$ be the rates of unregistered flips out of the two states, let $j_+,j_-$ be the registered flip rates, and let $b$ be the homodyne drift magnitude in unit-noise coordinates. Define
$$
 H_{\rm hid}=h_++h_-,\qquad
 I=b^2+(\sqrt{j_+}-\sqrt{j_-})^2 .
$$
For positive $H_{\rm hid}$, vanishing all-history assignment error along a sequence of experiments is equivalent to $I/H_{\rm hid}\to\infty$. At $H_{\rm hid}=0$, finite positive $I$ gives exact discrimination from the infinite record. In the degenerate case $H_{\rm hid}=I=0$ the error is $1/2$. These statements assume equal preparation probabilities and genuine flips at every registered click, with no false positives.

## The experiment after the direction is erased

Let $S_t=\pm1$ be the pointer label. A flip out of $S_t=z$ is registered at rate $j_z$ and missed at rate $h_z$. The reader sees the registered count process $N_t$ and the diffusion $dY_t=bS_t\,dt+dW_t$, where $W$ is independent of the transition clocks. The quantum implementation takes independent Lindblad channels for $\sigma_-=|-\rangle\langle+|$ and $\sigma_+=|+\rangle\langle-|$. Forgetting which of their counters reported a click sums the two reset maps. The unnormalized click update is $\rho\mapsto j_+\sigma_-\rho\sigma_++j_-\sigma_+\rho\sigma_-$, using the same time unit as the rates. When the Hamiltonian is diagonal in $Z$ and the preparations are its eigenstates, the density stays diagonal and the classical model is exact. [Rouchon, coarse-graining of Kraus outcomes, §2.4](https://arxiv.org/abs/2208.07416). [Ng and Tsang, Gaussian and counting likelihoods](https://arxiv.org/abs/1405.7262).

Define the observed parity $P_t=(-1)^{N_t}$ and the corrected label $U_t=P_tS_t$. Registered events reverse both $S$ and $P$, leaving $U$ unchanged. Only a hidden flip changes $U$. Multiplying the homodyne increments by $P_{t-}$ gives an equivalent record $\widetilde Y_t=\int_0^t P_{v-}\,dY_v$, with drift $bU_t$ and unit Brownian noise. The transformation is invertible given $N$. Conditional on a prescribed deterministic path for $U$ in the likelihood calculation, the count intensity is $j_{P_{t-}U_{t-}}$, and the corrected Brownian noise can be taken independent of that count process.

For two prescribed corrected labels with opposite signs through time $v$, the geometric mean of their count likelihoods on that interval has a simple form. At every jump the factor is $\sqrt{j_+j_-}$. The average of the compensator rates is $(j_++j_-)/2$ regardless of the realized parity. Likewise the geometric mean of the Gaussian drift likelihoods contributes $e^{-b^2v/2}$ times the Wiener law. It follows that their Hellinger affinity on this prefix is exactly
$$
 \int\sqrt{dP^{(+)}dP^{(-)}}=e^{-Iv/2}.
 \tag{1}
$$
After dividing the geometric-mean measure by its mass, its count process on the prefix has constant rate $\sqrt{j_+j_-}$. Its even-parity probability at $v$ is at least one half. These statements also cover a zero registered rate, when the geometric-mean prefix has no count. If two prescribed paths agree after $v$, their continuation kernels given the prefix coincide. The full-record affinity and its even-parity contribution at $v$ then equal the corresponding prefix quantities. The likelihood construction uses the usual Gaussian drift and counting-intensity formulas. [Ng and Tsang, §§III–IV](https://arxiv.org/abs/1405.7262).

## Bounds for the best all-history error

Let $e_\infty$ be the infimum of error over observation durations and decisions. Removing hidden transitions gives the frozen-$U$ experiment, in which (1) bounds the cutoff error by $\tfrac12 e^{-IT/2}$. The two experiments can be coupled through their common Brownian and registered clocks up to the first hidden flip. Its probability by $T$ is at most $H_{\rm hid} T$ under either label. Therefore
$$
 e_\infty\le \inf_{T>0}\left[H_{\rm hid}T+\tfrac12e^{-IT/2}\right].
 \tag{2}
$$

For a lower bound, give the receiver the record up to a cutoff $T$ and the terminal $U_T$. Since the observed parity specifies $S_T$ from $U_T$, this is enough to generate any later record using fresh increments. Its error bounds the optimal all-history error from below.

Assume $H_{\rm hid}>0$ and choose $z$ with $h_z=\max(h_+,h_-)$. Compare two subexperiments with the same terminal label $U_T=-z$: start at $z$ and have exactly one hidden flip at $v$ on even registered parity, or start at $-z$ and have no hidden flip. For the two prescribed $U$ paths, let the corresponding record densities be $f_v$ and $f_0$. On the one-flip subexperiment the conditional hidden-jump hazard is $h_z$ on the even-parity event $A_v$, and survival contributes at least $e^{-H_{\rm hid}T}$. The no-flip density is also bounded below by $e^{-H_{\rm hid}T} f_0$. For $H_{\rm hid}T\le1$, concavity of the minimum therefore gives a common mass of at least
$$
 e^{-H_{\rm hid}T}h_z\int_0^T
              \left[\int_{A_v}\min(f_v,f_0)\right]\,dv .
$$
Indeed the total mixture weight $h_zT$ is at most one, and any remaining weight can be put on the zero density. The prescribed paths are opposite through $v$ and agree afterwards. By (1) and even parity in the geometric-mean law, the restricted affinity is at least $\tfrac12 e^{-Iv/2}$. Cauchy–Schwarz applied to the square roots of the minimum and maximum densities bounds the restricted overlap below by $e^{-Iv}/8$, since the integrated maximum is at most two.

Choose $T=(H_{\rm hid}+I)^{-1}$ and include the equal-prior factor $1/2$. This gives
$$
 \boxed{\displaystyle
 e_\infty \ge \frac{1}{32e}\frac{H_{\rm hid}}{H_{\rm hid}+I}.}
 \tag{3}
$$
Equations (2) and (3) give the threshold. For $I/H_{\rm hid}>1$ the upper bound is at most $(H_{\rm hid}/I)[2\log(I/H_{\rm hid})+1/2]$. With $H_{\rm hid}=0$, the exact affinity gives zero infinite-history error for $I>0$. When both quantities are zero, both labels give the same Brownian and count laws.

## An exact symmetric comparison

If $j_+=j_-=j$ and $h_+=h_-=h>0$, the registered process is an independent constant-rate Poisson clock. The corrected label flips at rate $h$, and the corrected observation has drift magnitude $b$. The Poisson clock is independent of this corrected telegraph experiment, so it can be discarded after correcting the sign. Rescaling time gives the exact error $e_*(b/\sqrt h)$ from the [symmetric homodyne calculation](selector-driven-pointer-efficiency-threshold.md#the-limiting-error).

In this case $I=b^2$ and $H_{\rm hid}=2h$. For $I/H_{\rm hid}\to\infty$, the large-signal expansion of that error gives
$$
 e_\infty\sim \frac{H_{\rm hid}}{4I}\log(I/H_{\rm hid}).
$$
Thus the logarithm in (2) is necessary for a uniform upper order over the model class. Conversely, with perfect registration and symmetric rates, even an arbitrarily small positive $b$ eventually suffices: the corrected observation then has a permanent drift $bS_0$. At $b=0$ the symmetric count clock carries no evidence. This provides an exact diagonal quantum example in which the record laws converge on every fixed time interval as $b\to0$, while the all-time optimum is discontinuous.

## Extension to the driven strong-dephasing limit

In the driven model of the [marked-count calculation](selector-driven-pointer-counted-bath-jumps.md), first keep the count marks in the comparison. That construction bounds the $Z$-eigenstate experiment through the next count or a deterministic cutoff, with $O(\lambda^{-1})$ total variation for the record and the terminal $Z$ label on the no-count branch. The constants are uniform over remaining durations up to a fixed horizon $T$. On a successful comparison through a count, the two post-count states are the same eigenstate specified by the mark. Continue from that state with the same remaining horizon. By sequential maximal coupling, the probability of any mismatch is bounded by the single-segment bound times the expected number of segments in the classical experiment, at most $1+(j_++j_-)T$. Erasing the marks on the resulting record preserves the upper bound by data processing. This yields convergence for the full unmarked record with the terminal $Z$ label. The same iteration compares the record with the terminal qubit in trace distance at order $O_T(\lambda^{-1/2})$, by using the retained-qubit estimate on the final no-count segment. One may implement the iteration as a telescoping replacement of the next-segment channels, whose errors are weighted by the probabilities of reaching them.

For fixed limiting hidden rates in both directions, the cutoff approximation determines the all-history error too. Between registered counts the two population filters, initialized under the two hypotheses, have hidden off-diagonal rates $h_+,h_-$ and common Gaussian likelihood factors. Writing their log odds as $\ell_1,\ell_2$, the observation and diagonal drift terms cancel in their difference. The remaining scalar drift is $h_-e^{-\ell}-h_+e^\ell$. Thus for $D=|\ell_1-\ell_2|$,
$$
 D'\le -4\sqrt{h_+h_-}\sinh(D/2).
$$
At a count with $j_+,j_->0$, the update is $\ell\mapsto-\ell+\log(j_-/j_+)$, an isometry of the log-odds difference. If only one registered channel is present, its count resets both filters to the same state wherever both likelihoods are positive. The scalar form of the Wonham contraction therefore bounds the terminal posterior total variation at time $T$, between the two initializations, by $\tanh(D/4)\le e^{-2\sqrt{h_+h_-}T}$. Positive hidden rates give interior probabilities between clicks, and the bound applies from pure initializations by taking a limit. [Cohen and Fausti, pathwise Hilbert contraction, Theorem 2.2](https://arxiv.org/html/2305.02256).

Conditional on the observed record, let $p$ be the posterior initial plus probability and $q_\pm$ the two terminal-label laws conditioned on the initial hypothesis. The improvement in the conditional decision error from also seeing the terminal label is at most $\min(p,1-p)\operatorname{TV}(q_+,q_-)$. Apply the contraction bound and then average. Hence the classical record-only and record-plus-terminal cutoff errors have the same long-time limit. As with marked counts, the quantum record-plus-qubit at a fixed cutoff simulates all future data, while its record-only error gives an upper bound. Fixed-cutoff convergence followed by $T\to\infty$ squeezes the quantum all-history optimum to the classical one whenever both limiting hidden rates are positive. With zero limiting hidden rates and positive limiting $I$, the fixed-cutoff upper bound alone gives vanishing quantum error. The joint small-$H_{\rm hid}$, small-$I$ threshold (2)–(3) applies directly to the classical model and the exact diagonal quantum realization. Fixed-horizon convergence alone does not make that comparison uniform when the required observation horizon diverges on the strong-dephasing scale.

For the continuum selector, the direction label is dispensable in this model if the accessible waiting-time or corrected homodyne signal can resolve the phase of the registered flips before hidden flips erase it. Even perfectly readable timestamps fail to encode the initial label for an exactly symmetric counter with zero homodyne signal. [Continuum selector question, PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Independent checks

A direct parity-space matrix exponential reproduced the total affinity and its even-parity share in (1) for equal, unequal, and zero registered rates. At $(j_+,j_-,b,T)=(3,0.5,0.7,1.3)$ the total and even-parity affinities were $0.367389874$ and $0.191300955$. Iterating classical population matrices with Gaussian likelihood multipliers and unmarked jump updates checked the contraction bound, including the one-channel reset. In an independent symmetric trajectory simulation with hidden rate one and registered rate $2.5$, the parity-corrected errors at $b=1,2$ were $0.320331\pm0.000373$ and $0.205362\pm0.000454$ at time eight. The errors from the exact formula were $0.320184$ and $0.205476$, respectively. The displayed simulation uncertainties are one sampling standard error.
