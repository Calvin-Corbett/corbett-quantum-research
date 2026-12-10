# An energy bound on when a detector record becomes readable

A detector whose full dynamics runs under a fixed, lower-bounded Hamiltonian cannot keep a fixed record exactly absent throughout an early time interval and later make it readable. That qualitative statement is an application of Hegerfeldt's theorem. Here a quantitative bound links the probability of an early declaration to the total mean energy above the ground and the width and placement of the early interval. It applies to a detector read out locally even if the rest of the apparatus, including its clock, is inaccessible. A controlled detector with two active levels per branch attains the underlying integrated bound. [Hegerfeldt, energy positivity and instantaneous spreading](https://arxiv.org/abs/quant-ph/9806036).

## 1. Which probabilities are compared?

Let $H$ be the Hamiltonian of the closed detector, including its clock and any bath needed for the autonomous unitary description. It is fixed in time and bounded below. Subtract its spectral lower edge so $H\ge0$. Let $\rho$ be the initial state, with $E=\operatorname{tr}(\rho H)<\infty$, and let $\rho(t)=e^{-iHt/\hbar}\rho e^{iHt/\hbar}$. A reader uses the same accessible positive operator-valued measure at any chosen sampling time. It may be a binary test for whether a usable record is present. Its effects may act only on the record subsystem. In a calibration, one reads once at the chosen time in a fresh run. Sequential interrogation, feedback and postselection can alter the dynamics and are outside this comparison.

The [earlier local Weyl probe construction](../2026-12-readable-diffusion/weyl-record-instrument.md) assigns causal availability after a chosen switch and probe read. This note tests whether such an availability boundary can come entirely from one autonomous Hamiltonian and a fixed reader. Readout times chosen by an external gate do not satisfy this hypothesis merely because the field dynamics is unitary. This is a bound on presence of a specified readable record, rather than on the change of a local probability under alternative remote settings. In particular the result supplies no protocol for superluminal signalling.

Previous work rules out exact quiet intervals for positive effects and rules out large-time exponential approach to an extremal positive-effect probability. Miyadera models the clock as part of the measuring apparatus. Point-to-point quantum speed limits also bound distinguishability using mean energy above the ground. The comparison here constrains a whole interval of detector readouts and yields a finite-window error bound. [Hegerfeldt](https://arxiv.org/abs/quant-ph/9806036). [Facchi and Lonigro, positive observables](https://doi.org/10.1088/1751-8121/ad0f48). [Miyadera, quantum timing of measurement](https://arxiv.org/abs/1505.03707). [Margolus and Levitin, mean-energy speed limit](https://arxiv.org/abs/quant-ph/9710043).

## 2. A weighted distinguishability bound for a record

For a fixed target time $t_*$, let $P_*$ and $P_t$ be the reader's outcome distributions at $t_*$ and $t$. For a discrete reader put $A(P_*,P_t)=\sum_j\sqrt{P_*(j)P_t(j)}$, the classical affinity. For a continuous reader use the corresponding integral of the square-root densities against a common dominating measure. Then, for either sign,
$$
 \boxed{\displaystyle
 \int_0^\infty \frac{-\log A(P_*,P_{t_*\pm s})}{s^2}\,ds
 \ \le\ \frac{\pi E}{2\hbar}.}
 \tag{1}
$$
It also holds with the quantum root fidelity between accessible states in place of the affinity. One may restrict the integral to sampling times available in the experiment.

**Derivation.** Purify $\rho$ with an inert reference, denoting the purification at time $t$ by $\Psi(t)$. The overlap of the two purifications is the characteristic function of the energy distribution of $\rho$,
$$
 F(s)=\langle\Psi(t_*)|\Psi(t_*+s)\rangle
     =\operatorname{tr}(\rho e^{-iHs/\hbar}).
$$
Positive energies make $F$ analytic and bounded by one in the lower half-plane. At height $y>0$, $F(-iy)=\operatorname{tr}(\rho e^{-yH/\hbar})>0$ and Jensen's inequality for the energy distribution gives $-\log F(-iy)\le y E/\hbar$. The mean-value inequality for $\log|F|$ on a disk mapped to this half-plane, centered at $-iy$, gives the harmonic-measure bound
$$
 \frac{1}{\pi}\int_{\mathbb R}
      \frac{y[-\log|F(s)|]}{s^2+y^2}\,ds
 \ \le\ -\log F(-iy) .
$$
One can take the disk radii to one by Fatou's lemma because $-\log|F|\ge0$. Divide by $y$, let $y$ decrease to zero by monotone convergence, and use $|F(-s)|=|F(s)|$. This yields
$$
 \int_0^\infty \frac{-\log|F(s)|}{s^2}\,ds\le\frac{\pi E}{2\hbar} .
 \tag{2}
$$
For each discrete effect $M_j$, Cauchy–Schwarz bounds
$|\langle\Psi(t_*)|M_j|\Psi(t)\rangle|\le\sqrt{P_*(j)P_t(j)}$. Sum over the effects to obtain $|F(t-t_*)|\le A(P_*,P_t)$. For general outcome spaces the same result follows by finite partitions and their affinity infimum. Monotonicity of quantum root fidelity under discarding the inaccessible degrees of freedom gives the same comparison before the local measurement. This proves (1). If the spectrum is also bounded above, apply the argument to $H_{\max}I-H$, whose overlap has the same modulus up to time reversal. Then $E$ on the right can be replaced by $\min(E,H_{\max}-E)$ after the ground shift. [Fuchs and Caves, measurement and quantum distinguishability](https://arxiv.org/abs/quant-ph/9604001).

## 3. A floor on how quiet a detector can be before the target

Write $p(t)$ for the probability that the fixed record effect reports a declaration. Suppose $p(t_*)\ge1-\delta$ and $p(t)\le\epsilon$ for all $t$ in a pre-target interval $[a,b]$ with $a<b<t_*$ and $\epsilon+\delta<1$. The binary affinity is at most
$$
 B(\epsilon,\delta)=\sqrt{(1-\delta)\epsilon}+\sqrt{\delta(1-\epsilon)}.
$$
This follows by writing the affinity as the cosine of the difference of the angles $\arcsin\sqrt{p}$ at the two times. The smallest angle separation under the hypotheses occurs at the threshold probabilities. Set
$$
 D=\frac{1}{t_*-b}-\frac{1}{t_*-a}>0.
$$
The earlier-time version of (1) gives
$$
 D[-\log B(\epsilon,\delta)]\le\frac{\pi E}{2\hbar}. \tag{3}
$$
With a certain declaration at $t_*$, this is $\epsilon\ge e^{-\pi E/(\hbar D)}$. Requiring the same error tolerance $\eta<1/2$ on each side instead requires
$$
 \eta\ \ge\ \frac{1-\sqrt{1-e^{-\pi E/(\hbar D)}}}{2}
       \ \ge\ \frac14 e^{-\pi E/(\hbar D)} .
$$
These bounds constrain the maximum early declaration probability over the specified interval. They allow an isolated exactly quiet instant. For a certain target declaration at $T$ and interval $[0,T/3]$, one needs $E\ge\hbar\log(1/\epsilon)/(2\pi T)$. The energy in this bound includes the clock and all other parts of the autonomous calibration.

A separate bound gives strictly positive early leakage even when the late declaration probability $p_*=p(t_*)$ is small. Let $A$ denote the positive effect of a declaration. For $p_*>0$, consider the scalar
$$
 G(z)=\langle\chi|A^{1/2}e^{-iHz/\hbar}\Psi(t_*)\rangle,\qquad
 \chi=A^{1/2}\Psi(t_*)/\sqrt{p_*},
$$
using the lifted operators on the purification. It is bounded in modulus by one on the lower half-plane and satisfies $G(0)=\sqrt{p_*}$. At height $y>0$, the spectral bound $(1-e^{-x})^2\le x$ for $x\ge0$ gives
$$
 |G(-iy)|\ge\sqrt{p_*}-\sqrt{y E/\hbar}.
$$
Write $\omega_y=(1/\pi)\int_a^b y/((t-t_*)^2+y^2)\,dt$ for the harmonic measure of the early interval at that height. On the early interval $|G(t-t_*)|\le\sqrt{\epsilon}$. Elsewhere the modulus is at most one. The same mean-value bound gives $|G(-iy)|\le\epsilon^{\omega_y/2}$. With $E>0$, use $y=\hbar p_*/(4E)$, which yields $\epsilon\ge(p_*/4)^{1/\omega_y}>0$. If $E=0$ the calibration is stationary. Thus the qualitative zero-leakage obstruction has a quantitative counterpart even for an imperfect target. The positive-energy premise matters. The translation clock $H=vP$ on the line carries a packet with compact initial support in $[-\ell,0]$ into the fixed record region $x\ge vT$. It has zero record probability through time $T$ and unit record probability after $T+\ell/v$. Its spectrum extends to arbitrarily negative energies. An externally switched Hamiltonian is a different way to change the premises.

A similar consequence applies to permanence. If a record has zero probability in the ready state, it cannot later have probability one throughout any interval under the same evolution and fixed effect. Apply the record bound in the future direction to the complementary effect $I-A$ with the ready state as the target. A genuinely irreversible stochastic transition or a changed clock and readout prescription calls for a separate dynamical analysis.

## 4. A detector example with sharp integrated behavior

For a system label $j$, give each pointer a ready state $|r\rangle$ and orthogonal record states $|j\rangle$. Take
$$
 |u_j\rangle=(|r\rangle-|j\rangle)/\sqrt2,\qquad
 H=\sum_j |j\rangle\langle j|_{\rm sys}\otimes
           \hbar\omega |u_j\rangle\langle u_j|_{\rm ptr}.
$$
The coupling selects the label basis by construction and is diagonal in it. In a branch calibration, the ready state evolves to
$$
 \frac{1+e^{-i\omega t}}2|r\rangle
   +\frac{1-e^{-i\omega t}}2|j\rangle .
$$
Its click probability is $\sin^2(\omega t/2)$, and its mean energy is $\hbar\omega/2$. Let $T=\pi/\omega$. At the single time $T$, the click is certain for either prepared label. For a superposition $\sum_j c_j|j\rangle_{\rm sys}$ and the same ready pointer, a later measurement of the pointer in the specified basis yields label $j$ with probability $|c_j|^2\sin^2(\omega t/2)$ and exactly that conditional system label when the outcome is $j$. The ready result leaves the system superposition coherent, up to normalization and phase. Unitary evolution creates the entangled record in this example. The step that assigns one actual readout is the ordinary pointer measurement.

At $t_*=T$ the affinity for the binary record test is $|\cos(\omega s/2)|$. This attains (1). More generally, for a two-level spectral distribution with excited weight $q<1/2$, write $F(s)=(1-q)+qe^{-i\omega s}$ and use the final-state projection as the reader. Put $r=q/(1-q)<1$ and expand $\log(1+re^{-i\omega s})$. Because the coefficients decay geometrically, one may integrate term by term using
$$
 \int_0^\infty \frac{1-\cos(n\omega s)}{s^2}\,ds=\frac{\pi n\omega}{2}.
$$
The geometric sum gives $\int_0^\infty -\log|F(s)|\,ds/s^2=\pi\omega q/2$. Monotone convergence as $q$ increases to $1/2$ proves equality for the balanced pointer at $T$. The coefficient in (1) is therefore sharp. This sharpness concerns the integrated inequality.

With $N$ independent copies coupled to the same stable label, the record effect requiring every pointer to click attains the same integrated equality multiplied by $N$. The early probability on $[0,T/3]$ is at most $4^{-N}$. An alternative fixed readout declares the label when a majority of the pointers click. For odd $N$, the per-pointer click probability is at most $1/4$ on $[0,T/3]$ and at least $3/4$ on $[2T/3,4T/3]$. The two errors for this coarse record have the same worst-case binomial tail, bounded by $(\sqrt3/2)^N$ using the binomial Chernoff bound. The energy is $N\hbar\pi/(2T)$. This exhibits exponential improvement in timing accuracy with increasing mean energy on finite windows. These are occupancies tested on separate trials. Persistent certainty and a continuing causal trajectory of individual events do not follow from them.

## 5. Independent checks and implications

For $\omega=1.3$ in units with $\hbar=1$, direct quadrature used the periodicity of the two-level overlap and folded the inverse-square kernel into one period using $\sum_{n\in\mathbb Z}(s+nL)^{-2}=(\pi/L)^2\csc^2(\pi s/L)$. For excited weights $0.15$, $0.33$, $0.50$ and $0.75$ the integrals were $0.30630528373$, $0.67387162420$, $1.02101761242$ and $0.51050880621$, agreeing with the Fourier-series value $\pi\omega\min(q,1-q)/2$. The last case tests the smaller bound measured down from the upper edge. For a mixed four-level calibration and a fixed random rank-two record projection (seed 20261209), the mean of the two directional integrals was $0.0229488048$, below the lower-edge bound $2.9716495687$. Matrix exponentiation of each pointer Hamiltonian independently gave $1/4$ and $1$ at $T/3$ and $T$. Exact binomial summation gave the worst-case majority error $0.00642271048$ for $N=21$ and $3.25801933\times10^{-8}$ for $N=101$ on the stated windows.

The observable prediction is a joint constraint on the energy, early uncertainty and late fidelity of a fixed detector readout. The example achieves sharply improved finite-window reliability under a Hamiltonian that specifies the measured basis. Accounting for a single actual event and a permanent public record still requires a physical model for the readout or record dynamics.
