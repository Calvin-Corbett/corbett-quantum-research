# Can a detector's outcome law survive removal of a fast state?

**Result.** A three-state positive Hamiltonian gives a counterexample to inferring actual detector paths from effective wave dynamics alone. The wave can be exactly stationary at zero energy, while the minimal Bell process makes a continuing cycle through a state whose population tends to zero. After the fast state is eliminated, the effective Hamiltonian is zero. The limiting path derived from the fine model still switches between the two retained labels at a finite rate. A physical readout of those labels gives a different two-time statistic, and a probe looking only for the disappearing state needs a rate that diverges as that state's population vanishes.

## The stationary wave and the moving configuration

Use detector configurations $A,B,X$, where $X$ is the fast state, and let $\lambda>0$ be an angular-frequency scale. Write $K=H/\hbar$. The following rank-one Hamiltonian is nonnegative for every $\epsilon>0$.

$$
 |v\rangle=(\epsilon,\epsilon,1)^T,\qquad
 K_\epsilon=\frac{\lambda}{\epsilon^2}|v\rangle\langle v|,
 \qquad
 |\psi_\epsilon^{\pm}\rangle=
 \frac{(1,\,\pm i,\,-\epsilon(1\pm i))^T}{\sqrt{2(1+\epsilon^2)}} .
$$

Each preparation is orthogonal to $v$, so its quantum state and energy stay fixed. The Born weights are $p_A=p_B=1/[2(1+\epsilon^2)]$ and $p_X=\epsilon^2/(1+\epsilon^2)$. Let $P=|A\rangle\langle A|+|B\rangle\langle B|$. The two contributions to the Schur complement on $P$ are both $\lambda\begin{pmatrix}1&1\\1&1\end{pmatrix}$, giving exactly zero effective Hamiltonian at zero frequency. The bright eigenvalue is $\Omega_\epsilon=\lambda(2+\epsilon^{-2})$. The exact propagator gives the stronger uniform estimate

$$
 \sup_t\|P e^{-itK_\epsilon}P-P\|=\frac{4\epsilon^2}{1+2\epsilon^2}.
$$

Thus even arbitrary preparations and propagator measurements confined to the retained subspace approach the same slow quantum dynamics, for any fixed choice of $\lambda$.

The fine process uses the minimal Bell rate $[J_{q'\leftarrow q}]_+/p_q$, where $J_{q'\leftarrow q}=2\operatorname{Im}(\psi_{q'}^* K_{q'q}\psi_q)$. In the $+$ preparation the nonzero positive currents form a directed cycle, all with size $\lambda/(1+\epsilon^2)$.

$$
 A\ \xrightarrow{2\lambda}\ X\ \xrightarrow{\lambda/\epsilon^2}\ B\ \xrightarrow{2\lambda}\ A .
$$

The conjugate preparation reverses the arrows with the same Born weights. In the $+$ case, give each interval spent at $X$ the last displayed label $A$. Starting at $A$, the waiting time to display $B$ is the sum of independent exponentials with rates $2\lambda$ and $\lambda/\epsilon^2$. The return from $B$ to $A$ takes an exponential time of rate $2\lambda$. The display process therefore converges to a two-state continuous-time Markov chain switching at rate $2\lambda$. A direct proof couples the exponential waiting times for all $\epsilon$, so finitely many switch times on any bounded interval converge almost surely. It gives Skorokhod $J_1$ convergence for the last-visible two-label path. Starting the fine process in the stationary Born ensemble changes the initial argument only on the $O(\epsilon^2)$ event of being in $X$ initially. The short intervals in $X$ are removed by construction before taking the two-label path limit.

Applying the minimal Bell rule directly to the effective Hamiltonian instead freezes both labels. At fixed $\lambda$ the discrepancy persists as the fast gap grows without bound. Varying $\lambda$ gives a family of different limiting switch rates for the same effective wave dynamics. Zero net current between the two retained labels can hide nonzero traffic in each direction. The difference comes from taking the positive part of the microscopic currents before eliminating the fast state. This construction uses the known minimal Bell law and supplies a singular elimination example for the repo's continuum selector. The existing continuum proofs with fixed microscopic dynamics use different hypotheses. [Dürr et al., Quantum Hamiltonians and Stochastic Jumps](https://arxiv.org/abs/quant-ph/0303056) [Counted-detector continuum](counted-detector-continuum.md)

## Two reads test whether that motion is available as a record

If a readout could copy the actual label at time zero without affecting the fine process, then among runs with first report $A$ a later report of $B$ would tend to

$$
 \Pr(B_T\mid A_0)=\frac{1-e^{-4\lambda T}}2.
$$

For a physical projective snapshot that records $A$, the conditional state starts the second interval at $|A\rangle$. Its exact transition probability to $B$ is

$$
 \Pr_{\rm snap}(B_T\mid A_0)
 =\left|\frac{\epsilon^2}{1+2\epsilon^2}(e^{-i\Omega_\epsilon T}-1)\right|^2
 \ \le\ \frac{4\epsilon^4}{(1+2\epsilon^2)^2}.
$$

At $T=1/(2\lambda)$ the passive-copy prediction tends to 43.23%. At $\epsilon=0.05$ the exact fine process gives 43.09%, while the physical two-snapshot probability is bounded by $2.48\times10^{-5}$. Changing the first interaction changes the current that governs subsequent actual jumps. The example therefore rules out a passive, accurate copy of these stationary microscopic labels that also obeys the ordinary two-snapshot statistics. It leaves the hidden process itself compatible with those statistics when the readout changes the state.

## Counting the fast state requires a singular physical probe

Couple an ideal counter only to the occupation of $X$, with jump operator $\sqrt{\gamma_\epsilon}|X\rangle\langle X|$. Its no-click state evolves with generator $-iK_\epsilon-\gamma_\epsilon |X\rangle\langle X|/2$. Set $s=\lim\gamma_\epsilon\epsilon^2$. For finite $s$ the antisymmetric superposition of $A$ and $B$ remains dark. On the symmetric superposition, elimination of $X$ gives the amplitude generator

$$
 -2i\lambda-\frac{2\lambda^2}{i\lambda+s/2}.
$$

For a direct limit proof, in the symmetric and $X$ basis the diagonal entries are $-2i\lambda$ and $-(i\lambda+\gamma_\epsilon\epsilon^2/2)/\epsilon^2$. The off-diagonal entries are both $-i\sqrt2\lambda/\epsilon$. The quadratic eigenvalue equation gives one eigenvalue equal to the displayed generator plus an error tending to zero and a fast eigenvalue with leading term $-(i\lambda+s/2)/\epsilon^2$. The initial $X$ amplitude is $O(\epsilon)$. The fast component in the symmetric coordinate is $O(\epsilon^2)$ and the fast component in $X$ is $O(\epsilon)$. Dissipativity bounds both on fixed time windows. Half the initial norm tends to the unchanged antisymmetric sector. It follows that the limiting probability of at least one count by $T$ is

$$
 P_{\rm count}(T)=\frac12\left[1-
 \exp\left(-\frac{2\lambda^2 s}{\lambda^2+s^2/4}T\right)\right].
$$

A bounded rate has $s=0$ and a vanishing count probability, even though the fine configuration enters $X$ at a finite frequency. Reaching a nonzero limiting count probability requires $\gamma_\epsilon$ of order $\epsilon^{-2}$. At finite $s$ the scaled probe modifies the retained dynamics. The limiting count is largest at $s=2\lambda$. For a sequence with $\gamma_\epsilon\epsilon^2\to\infty$, the no-count amplitude at $X$ satisfies

$$
 |x(t)|\le |x(0)|e^{-\gamma_\epsilon t/2}
       +\frac{2\sqrt2\lambda}{\gamma_\epsilon\epsilon},
 \qquad
 P_{\rm count}(T)=\gamma_\epsilon\int_0^T|x(t)|^2dt
 \ \le\ 2|x(0)|^2+\frac{16\lambda^2T}{\gamma_\epsilon\epsilon^2}.
$$

Both terms vanish in that limit. A passive classical tag applied to an unchanged microscopic visit, which has duration exponential of rate $\lambda/\epsilon^2$, would register that visit with probability $s/(s+\lambda)$ and become increasingly accurate with larger $s$. The physical counting curve has a different strong-probe limit because the probe modifies the amplitudes that produce the visits. [Monitored quantum trajectories](https://academic.oup.com/ptep/article/2026/5/052A01/8530537)

## The energy cost depends on how the record is made

Consider a label-preserving pointer interaction $|q\rangle|0\rangle\mapsto|q\rangle|r_q\rangle$ that reliably distinguishes $A$ and $B$, so $\langle r_A|r_B\rangle=0$. It acts with the same calibration on both conjugate preparations. Immediately after that interaction the mean energy added to the system, divided by $\hbar$, is

$$
 \Delta_\pm=\frac{\lambda}{2(1+\epsilon^2)}
 \big\| (r_A-r_X)\pm i(r_B-r_X)\big\|^2.
$$

For a fixed known preparation the unit-norm choice $r_X=(r_A\pm i r_B)/(1\pm i)$ costs zero energy. For a common reader the two signs must use the same $r_X$. Averaging cancels the cross terms and minimizing the result over unit vectors gives

$$
 \max(\Delta_+,\Delta_-)\ge\frac{\Delta_++\Delta_-}2
 \ge\frac{\lambda(2-\sqrt2)}{1+\epsilon^2}.
$$

Equality holds for $r_X=(r_A+r_B)/\sqrt2$, which gives the same cost for both signs. The cost remains finite as the auxiliary occupation vanishes, although it is carried by a diminishing probability of entering the high-energy bright state. This is a bound on the system energy after a specified diagonal write. It concerns a common reader of two preparations.

## Experimental distinction

Prepare the two conjugate dark states of a three-mode apparatus and calibrate its high bright gap and dark subspace by spectroscopy. Dark manifolds of optical tripod systems have already been prepared and read out. The asymmetric rank-one couplings and record sequence here specify a prospective test. On separate runs measure the final label alone, two projective label reads, or the count rate of the auxiliary probe. At fixed $\lambda$ and $T$, reduce $\epsilon$ while checking the calibrated coupling and gap. The two-read and scaled-count formulas distinguish a detector claimed to copy unperturbed microscopic events from a detector whose physical coupling changes the process. An energy check can also compare different pointer preparations while keeping the $A/B$ discrimination exact. [Cold-strontium dark-state control](https://doi.org/10.1038/s41467-018-05865-3)

The [verification script](fast_sector_jump_check.py) checks the exact currents, two-read formula and energy result in 500 seeded examples, and compares the finite auxiliary counting curves with their analytic limit. The earlier [fluxon route calculation](fluxon-route-monitor.md) uses a measured circuit with direct and virtual routes that reinforce each other. The cancellation here is a controlled construction. It isolates what a physical event law must supply beyond effective spectra and one-time probabilities: the microscopic configurations and the coupling by which a detector can actually record them.
