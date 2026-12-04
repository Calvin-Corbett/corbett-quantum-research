# A completed-record selector for the autonomous detector

The autonomous detector has a time-continuous selector for its finite tape words if one adds a Bell minimal-current law. In the continuum approximation, the selected completed record stays fixed after release with probability tending to one. The condition controlling this is the integrated current that can still change completed words. Closeness of Born readouts at individual times alone leaves that current uncontrolled.

This advances the frozen-record question of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) for the [autonomous program-clock device](selector-autonomous-program-clock.md). It makes the frozen-record criterion discussed in [PR #15](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/15) quantitative in the presence of clock leakage. It concerns the apparatus tape and record-conditioned emitter. The field configuration and the microscopic route by which a quantum reached the detector are left unselected in this construction. Minimal jump rates and the finite-current existence argument are established machinery. [Dürr, Goldstein, Tumulka and Zanghì](https://arxiv.org/abs/quant-ph/0303056), [Georgii and Tumulka](https://arxiv.org/abs/math/0312294).

## 1. The selected variables and the current rule

Fix the detector resolution $h>0$ on a finite horizon and use the [stored-word apparatus](selector-stored-exit-clock-feedback.md). The configuration comprises the detector words and the stored feedback outcomes whose alphabets have a fixed finite bound. A register that is only an unused purifying ancilla need not be selected. Each detector release also has a read-only in-bin offset. The Hamiltonian is diagonal in the continuous offset coordinates, so sample them once from their prepared Born density and hold them fixed. Conditioned on those coordinates, let $P_\gamma$ be the finite orthogonal projections for the joint tape configuration. They act as the identity on the clock, field and emitter. A recorded bin and its sampled offset determine the report used by the later controls.

For the autonomous Schrödinger state $\Psi_t$, put $\Psi_\gamma=P_\gamma\Psi_t$ and $p_\gamma=\|\Psi_\gamma\|^2$. Choose the Bell rule
$$
 J_{\gamma'\gamma}(t)=2\,{\rm Im}\langle\Psi_{\gamma'},H\Psi_\gamma\rangle,\qquad
 \lambda(\gamma'\mid\gamma;t)=\frac{[J_{\gamma'\gamma}(t)]_+}{p_\gamma(t)}
 \quad(p_\gamma>0).
\tag{1}
$$
The relevant Hamiltonian blocks can also be paired as forms. They arise only from the tape-writing terms. The current is antisymmetric and $\dot p_{\gamma'}=\sum_\gamma J_{\gamma'\gamma}$, so the rates give the Born marginals from a Born initial distribution. The zero-weight sectors have zero outgoing probability flow.

Here are existence bounds for this choice on the entire finite run. The only terms that change total guide number $N$ are the linear source terms, whose one-particle norms are uniformly at most $C h^{-1/2}$ when $\epsilon=h$. For any fixed integer $m\ge2$, the neighboring-number-sector estimate gives
$$
 \left|\frac{d}{dt}\mathbb E(N+1)^m\right|
 \le C_m h^{-1/2}\,\mathbb E(N+1)^{m-1/2}.
$$
The difference of the number weights is $O_m((n+1)^{m-1})$, and the corresponding creation or annihilation block has size $O(h^{-1/2}\sqrt{n+1})$. Cauchy–Schwarz within each adjacent pair and then summation gives the displayed inequality. To justify it with unbounded number, first clip the weight at a finite level, use the same bound on the nonzero differences, and take the monotone limit. Hölder and vacuum input give $(\mathbb E[(N+1)^m])^{1/m}\le C_{m,T} h^{-1}$. This absolute bound is uniform in the clock and guide masses and the sampled offsets. The number-dependent writers and bounded outcome gates have finite integrated absolute current by this moment bound and the finite register alphabets. The finite-state minimal-process construction with integrable current gives a nonexplosive process and equivariance. In particular, the expected number of transitions across any selected set of edges is the integral of the positive currents on those edges.

For a strictly translating program clock, a word that has finished its write stays fixed exactly. Once the reference packet has passed that word's write interval, transitions that could change the word have zero current on its support. The same holds for a completed feedback outcome. Thus all declared prefixes agree with prefixes of the terminal tape, and a copy made after completion commutes with the rest of its allowed use. This conclusion follows from the support of the writer and the rule in (1).

## 2. Bounding late changes for the physical clock

Let $W_j$ be the support in program position $Q$ of the only pulse that can write word $j$. A read-only use of that word as a control does not connect different word sectors. Use the analogous write supports for the feedback outcomes. Arrange the write stages with disjoint intervals as in the apparatus. The physical clock may have amplitude in an old write zone. Let the program finish at $S$, let $a$ bound the support width of the initial clock packet and let $\ell$ be the mollifier radius in the clock comparison. Declare a word complete at the deterministic laboratory time $\sup W_j+a+2\ell$. Leave a corresponding idle margin before the terminal test. For any laboratory time $t$, let $W(t)$ be the union of write zones of all words then declared complete. The translating reference is supported outside this union, including the extra mollifier margin.

Denote by $\delta_h$ the uniform-in-time vector error of the physical clock-and-apparatus state relative to the translating chiral reference, with the same seed offsets. The clock proof's Duhamel estimate gives this vector bound before any terminal measurement or trace. Since the reference has no support in $W(t)$,
$$
 \|1_{W(t)}(Q)\Psi_t\|\le\delta_h .
\tag{2}
$$
This is the gate-leakage estimate. To turn it into a path bound one needs the off-diagonal Hamiltonian blocks as well.

For a detector word of dimension $D_j$, the writer in its zone is a sum of positive number weights times self-adjoint logarithms $A_b$ of cyclic shifts, with $\|A_b\|\le\pi$ and a pulse envelope of size $C/\rho_{\rm w}$. This is the [number-controlled write](selector-stored-exit-clock-feedback.md#1-write-a-finite-word). For the entrywise absolute matrix, $\||A_b|\|\le\pi\sqrt{D_j}$ by the row and column sum bounds. Fixing the other tape words and using Cauchy–Schwarz for the positive number weights therefore bounds the sum of the absolute currents changing this word by
$$
 \frac{C\sqrt{D_j}}{\rho_{\rm w}}\,
       \langle\Psi_t,1_{W_j}(Q)N_j\Psi_t\rangle .
\tag{3}
$$
For example, for each bin weight $X_b\ge0$ apply the matrix estimate to the vector of norms $\|X_b^{1/2}\Psi_\gamma\|$ with only the written word varying. Then sum the fixed other words and all bins, using $\sum_b X_b\le N_j$. No factor from the number of earlier tape configurations appears. Optional finite count flags can be included by a fixed multiplier in the local dimension. The feedback write has bounded Hamiltonian of size $C/\rho_{\rm ctl}$ and a fixed finite outcome alphabet. Its corresponding bound is $C\rho_{\rm ctl}^{-1}\|1_{W_j}\Psi_t\|^2$.

At each $t$ the mature write zones are disjoint in the same clock coordinate. Summing (3) over the mature detector words costs at most $\langle 1_{W(t)}(Q)N\rangle$ times the largest inverse pulse width and dimension factor. The bound uses the single norm in (2) for the whole mature union. With the sixth number moment from §1, Hölder gives
$$
 \langle 1_{W(t)}(Q)N\rangle
   \le C_T h^{-1}\delta_h^{5/3}.
$$
Write $D_h=\max_j D_j$. For $\rho_{\rm w}\asymp h$ and $\rho_{\rm ctl}\asymp h^3$, the expected number of late changes, and hence the probability of any late change through the terminal test, are bounded by
$$
 \Pr({\rm any\ late\ change})
 \le C_T\left[\sqrt{D_h}\,h^{-2}\delta_h^{5/3}
                     +h^{-3}\delta_h^2\right].
\tag{4}
$$
The estimate also holds after averaging the offset fibers. Extra symmetric rates added to (1) would require their own bound.

## 3. A readable continuum record at sufficient masses

At the scales of the stored-word construction the clock word has $D_h=O_T(1+\sqrt{\log(T/h)})$ for a fixed number of count channels, using Gaussian pointer padding. The vector bound $\delta_h=O_T(h^2)$ is sufficient for (4) to be $O_T(h)$. In particular the detector-word term is $O_T(h^{4/3}\sqrt{D_h})$.

This precision can be arranged without narrowing the class of feedback policies. In the [clock-mollifier estimate](selector-autonomous-program-clock.md#2-a-clock-estimate-that-uses-first-derivatives-of-the-program), the full chiral field bound is $B_{\rm F}=O_T(h^{-5/2})$ with the detached guides retained. Increase the guide mass to $M=h^{-9/2}$. The carrier frequency is then of order $h^{-9/2}$, so the bound on the first program derivative, including the carrier factor on the source smearing, is $O_T(h^{-5})$ after integrating the short feedback slots. The instantaneous chiral Hamiltonian norm on the reference is also $O_T(h^{-5})$. With initial clock width $a\asymp h^3$, choose mollifier radius $\ell=h^7$ and clock mass $I\ge h^{-16}$. The three clock-and-field terms are then of order $h^2$. These are sufficient powers for this path estimate. The linear instrument error of the underlying recorded process remains $O_T(h)$ for a fixed prescribed schedule.

Couple the selected completed words to the terminal words of the same Bell realization. Outside the event in (4), each word at its declaration and every later completed prefix agree with that terminal word. In particular, all declarations give one compatible history. Coupling with the terminal law changes the full declared-record distribution in total variation by at most (4). The terminal selected tape has the Born law by equivariance, and the offset samples give the reported real times. If a terminal emitter test is included, use its Born conditional density from the terminal tape sector and offset fiber. For this classical-quantum comparison the corresponding trace error is at most twice the exceptional probability. Combining with the optical instrument estimate gives the quantum point-count and feedback law to order $h$. Here the converging times are the reports carried by the selected words. The deterministic times when those words are available to copy are part of the apparatus schedule.

There is also an operational copy check. Insert ordinary controlled copies of completed words at their declaration times and leave the copies unused by the controller. The translating reference past those cuts is supported outside the copied write zones, so the copies can be moved to the end of the reference evolution. The clock mollifier acts only on $Q$ and commutes with each copy. On the enlarged reference states the moment and program-derivative estimates are unchanged because the copied sectors are closed on the reference support plus its mollifier margin. Thus the same Duhamel comparison can be performed between the cuts, across any of these common isometric copies. The endpoint mollifier terms are incurred only at the start and finish. Ignoring the copies changes the physical terminal instrument by at most $O_T(h^2)$ by comparison of both experiments to the same reference. This is an approximate passive record copy for the specified apparatus and controls.

## 4. Why an endpoint check is insufficient

A two-state control makes the distinction explicit. On $0\le t\le1$ let
$$
 \psi_n(t)=\cos\theta_n(t)|0\rangle+\sin\theta_n(t)|1\rangle,
 \quad \theta_n(t)=\pi/4+n^{-1}\sin(2\pi nt),
 \quad H_n(t)=\dot\theta_n(t)\sigma_y .
$$
The Hamiltonian norm is at most $2\pi$, the vector stays within $2\sin(1/(2n))$ of its initial value and every full-cycle endpoint is identical. Under (1), the probability of staying in either initial state for one full cycle is $(1-\sin(2/n))/(1+\sin(2/n))$. This follows by integrating the outgoing hazard $-d\log p_\gamma/dt$ over the portions where the Born weight of that state decreases. Consequently the probability of any jump over the unit interval is
$$
 1-\left(\frac{1-\sin(2/n)}{1+\sin(2/n)}\right)^n
 \ \longrightarrow\ 1-e^{-4}\simeq0.981684 .
$$
The exact values at $n=16,32,64,128$ are $0.981875,0.981732,0.981696,0.981687$. Thus small state error and exact endpoint agreement are compatible with substantial selector motion. The needed extra bound in the autonomous device is on late record-changing current, established in (4) from the writer and the clock support. A law that adds positive symmetric edge traffic can even preserve the Born marginals when the Hamiltonian current vanishes, so equivariance by itself also leaves the path behavior undetermined.

This proves persistence and approximate passive copying for a specified minimal-current selector on completed apparatus words. It uses a chosen record partition, a prepared clock and the quantum pair current. The [position-refined record construction](selector-refined-completed-record-law.md) preserves the completed-word bound at arbitrarily fine finite spatial resolution. A canonical microscopic configuration law and the general continuum Claim 1 remain open.
