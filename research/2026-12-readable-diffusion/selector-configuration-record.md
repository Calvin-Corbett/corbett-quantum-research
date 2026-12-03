# When a readable selector is a bath-configuration record

[PR #16](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/16) constructs a Tilloy–Wiseman representation in a scope with an equivariant probability-current flow. This leaves a separate question for a specified dilation and a specified configuration: which original measurement records are functions of that flow? An exactly readable, conserved oscillator energy label gives a counterexample for the oscillator's position configuration. A concrete pointer coupling then supplies a regular configuration encoding, including for coherent superpositions with a quantum reference.

## From one-time equivariance to a joint record

Fix the quantum dilation and a regular configuration process $Q_t$ with one-time laws $|\Psi_t|^2$. A sufficient structure for realizing the original record is that each born record projection is multiplication by a configuration event and that its value is carried along the current after birth. For fixed cuts this gives a direct proof of the full joint record law. Take a time after the last report and test. On almost every trajectory every earlier record event can be read at that final time. The joint event is then an intersection of configuration events at one time, so equivariance gives its Born probability. This is the joint prediction of the original dilation whenever those projections are its persistent output record. System tests implemented by compatible frozen apparatus registers are included in the same intersection. Agreement on finite reports determines a countably generated path record once both sides are given on that record space.

Persistence is a condition on the actual current, beyond constancy of a marginal. For example, for a countable minimal Bell process and a fixed label function $f$ on configurations, the expected number of label-changing jumps over an interval is
$$
\int_s^T\sum_{q<q':\,f(q)\ne f(q')} |J_t(q,q')|\,dt ,
$$
when this sum is integrable. The positive parts of the antisymmetric current give the directed event fluxes. Vanishing of the integral is exactly the absence of such jumps almost surely. A small integral bounds the probability of a change anywhere in the interval. Zero net probability flux can coexist with nonzero crossings. For a deterministic current flow the corresponding sufficient test for a smooth moving read coordinate $f(t,q)$ is $(\partial_t+v_t\cdot\nabla)f=0$ along the occupied trajectories. More generally the expected absolute change is bounded by $\int_s^T\int |\partial_t f+v_t\cdot\nabla f|\,|\Psi_t|^2\,dq\,dt$ when the derivative is integrable. These tests refer to the reported coordinate. They allow unused bath degrees of freedom to keep moving.

## An exactly readable label missing from the position history

In dimensionless position $x$, the two lowest oscillator levels have densities
$$
p_0(x)=\pi^{-1/2}e^{-x^2},\qquad
p_1(x)=2x^2p_0(x).
$$
Choose the preparation label $n=0,1$ with equal probabilities and prepare that eigenstate of the number operator $N$. The bath then evolves freely under $\omega N$. The label can be read exactly by a number measurement at any later time. It commutes with free evolution, and with all tests acting on an independent system or reference. A number read leaves each prepared number eigenstate unchanged.

In the usual position guidance for either real eigenfunction, the only time dependence of the wavefunction is a global phase. The probability current is zero and the position path is the constant $x_0$ almost surely. Thus the optimal error of any reader of the **entire original position path** is the classical overlap error. The two densities cross at $|x|=1/\sqrt2$, giving
$$
P_{\rm err}
=\tfrac12\int_{\mathbb R}\min(p_0,p_1)\,dx
=\tfrac12-\frac{e^{-1/2}}{\sqrt{2\pi}}
\approx 0.25803.
$$
The inequality concerns recovering the original preparation label, which can be checked by a later energy read. Providing a new fair bit with the same marginal would leave that joint check unresolved. The example uses a regular, equivariant flow. Its obstruction is the choice of configuration algebra. The exact number projection is a quantum observable but is not multiplication by a position event on this oscillator.

## An explicit pointer with a regular current

Add a position pointer $y$ with smooth real nonnegative initial wavefunction $g$ supported on $[-L,L]$, positive in its interior, normalized and unimodal. Use $p_y=-i\partial_y$ and the bounded smooth switch $\eta(t)\ge0$ with finite support. Set
$$
H(t)=\omega N+\eta(t)Np_y,\qquad
A_t=\int_0^t\eta(u)\,du,\qquad \omega>0.
$$
Take $A_T>2L$ at the readout time. The number and pointer momentum strongly commute, so the unitary is explicitly the free number phase followed by translation of the pointer by $nA_t$ in number sector $n$. On the sector $n=0,1$ allow arbitrary finite system–reference coefficients $a_0,a_1$, including nonorthogonal ones, with $\|a_0\|^2+\|a_1\|^2=1$. Writing $\phi_n$ for the real oscillator eigenfunctions, the exact wavefunction is
$$
\Psi(t,x,y)=
a_0\phi_0(x)g(y)+e^{-i\omega t}a_1\phi_1(x)g(y-A_t).
$$
At $T$ the two supports in $y$ are disjoint. Reading the pointer gives precisely the two-outcome projective number instrument, with its free-motion phase on each branch. Conditional on a pointer sector, the system–reference vector is proportional to $a_n$. After the switch ends the pointer is decoupled and its position is preserved. All subsequent allowed tests on the system and reference can use the copied mark.

The pointer coupling is of mixed differential order, so using an existence theorem for ordinary position Hamiltonians without checking its hypotheses would leave a gap. A current for this explicit Hamiltonian, writing $\rho=\Psi^*\Psi$, is
$$
\begin{aligned}
j_y&=\eta\,\operatorname{Re}(\Psi^*N\Psi),\\
j_x&=\omega\,\operatorname{Im}(\Psi^*\partial_x\Psi)
-\tfrac{\eta}{2}\operatorname{Re}\!\left(
\Psi^*\partial_x\partial_y\Psi-(\partial_x\Psi)^*\partial_y\Psi
\right).
\end{aligned}
$$
Here inner products sum the system–reference components. Substitution of $N=\tfrac12(-\partial_x^2+x^2-1)$ verifies $\partial_t\rho+\partial_xj_x+\partial_yj_y=0$. When $a_0,a_1$ are orthogonal, $x$ is stationary and the conditional pointer law for fixed $x$ is a mixture of two translated $|g|^2$ densities. Its conserved quantile gives a simple current trajectory. The more general case needs control of configurations near nodes.

To establish almost-sure existence on a finite time interval, it suffices here to show
$$
\int_0^T\int_{\mathbb R^2}\left(|j|+|\partial_t\rho|+|j\cdot\nabla\log\rho|\right)\,dx\,dy\,dt<\infty,
$$
with the log term taken on $\rho>0$. Indeed the local flow of $v=j/\rho$ is smooth there. Transport of its surviving initial mass has density bounded by $\rho_t$, by the continuity equation and the local flow Jacobian. The integral bounds the expected path length and the expected total variation of $\log\rho(t,Q_t)$ up to the maximal time of a trajectory. A finite-time exit would then have a finite limiting position and a positive limiting density, for almost every initial sample. Local existence at that limit rules out the exit. Normalization gives equivariance for the resulting flow. This is the current-integrability argument of [Teufel and Tumulka](https://doi.org/10.1007/s00220-005-1302-0) applied to the explicit current.

The first two integrals are finite by the Gaussian $x$ dependence and compact pointer support on finite intervals. The $j_y$ and ordinary Schrödinger $j_x$ contributions to the log term are finite using $|\partial_j\log\rho|\le2\|\partial_j\Psi\|/\|\Psi\|$ and the factor $\|\Psi\|$ in those currents. For the remaining term put $g_0=g(y)$, $g_1=g(y-A_t)$ and $\theta=\omega t-\arg(a_0^*a_1)$ on the interfering part. The mixed current in $x$ is bounded by a constant times
$$
|\eta|\,\phi_0(x)^2\,|g_0g_1'-g_0'g_1|.
$$
It vanishes where either bump is zero. In the overlap put $\alpha=\|a_0\|g_0$, $\beta=\sqrt{2}\|a_1\|g_1$, and $\kappa=|a_0^*a_1|/(\|a_0\|\|a_1\|)$. Then
$$
\rho=\phi_0^2\beta^2\big((x+x_0)^2+\delta^2\big),\qquad
x_0=\alpha\kappa\cos\theta/\beta,\qquad
\delta=(\alpha/\beta)\sqrt{1-\kappa^2\cos^2\theta}.
$$
Thus the only potentially singular part of $\partial_x\log\rho$ is $2(x+x_0)/((x+x_0)^2+\delta^2)$. Its absolute integral against $\phi_0^2$ is bounded uniformly in $x_0$ by a constant times $1+\log_+(1/\delta)$, splitting at $|x+x_0|=1$. Since $\delta\ge(\alpha/\beta)|\sin\theta|$, the bound involves at most $\log_+(1/g_0)$ and $\log_+(1/|\sin\theta|)$ plus a fixed constant. The time logarithm is integrable because $\omega>0$. For the space logarithm use
$$
|g_0g_1'-g_0'g_1|\le \|g'\|_\infty g_0+\|g\|_\infty|g_0'|
$$
and $\int |g'|\log_+(1/g)<\infty$, by monotonicity on either side of the bump. This verifies the remaining integral even when parallel $a_0,a_1$ create nodes at isolated destructive-interference phases. If either component vanishes or the coefficients are orthogonal the mixed term vanishes. The augmented model therefore has an almost-sure current flow which produces the actual pointer mark on the complete two-level subspace, with arbitrary finite reference coefficients.

## Consequence for the selector

A regular bath flow supplies configuration marginals. Recovering the original record from it additionally requires an encoding in the chosen configuration history. A sufficient verified encoding is a multiplication record whose born values are persistent under the current and the allowed subsequent tests. The original oscillator position in this example fails the encoding condition despite exact operational readability. The added pointer succeeds, and its coupled guidance law is proved explicitly. Positive marked Choi data and strong continuity of a unitary reconstruction by themselves leave this encoding to be established. The example does not settle the existence of such configurations and currents for general interacting fields.

[Tilloy and Wiseman](https://doi.org/10.22331/q-2021-11-29-594) discuss the use of quantum currents for beable laws in §6.5. [Dürr, Goldstein and Zanghì](https://arxiv.org/abs/quant-ph/0308038) distinguish the measured operator from the apparatus configuration that reports the outcome. The countable current test above uses the minimal rates of [Dürr et al.](https://arxiv.org/abs/quant-ph/0303056). The oscillator here gives a quantified mismatch for a fixed original configuration and an explicit regular pointer repair. No priority claim is made.
