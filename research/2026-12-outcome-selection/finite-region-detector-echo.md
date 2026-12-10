# Can a detector avalanche make the outcome irreversible at a finite time?

**Result.** A local, reversible detector can spread accurate outcome records while leaving the original entanglement recoverable. If the measured system changes the detector Hamiltonian only near the seed, a coherent correction can recover an isolated reference pair by controlling a region that grows with the time allowed for the disturbance to propagate. The required region is independent of the total size of the detector, even for an initially mixed detector. A physical branch projection before that correction caps the recovered Bell fidelity at \(1/2\) on the projected trials. This gives a test of an avalanche threshold without trying to reverse the entire apparatus.

## 1. The detector process under test

An avalanche or a metastable amplifier can turn a small disturbance into a macroscopic pattern. In the [powered amplifier audit](../2026-09-catalog/artifacts/powered-copy-audit/powered_copy_audit.md) the copying interactions propagate both branches of the quantum state. The [analysis of copied records](copied-record-recovery-test.md) shows that one withheld orthogonal copy can defeat an eraser. We now ask how much of a locally interacting detector must be controlled at a specified time, including when the other degrees of freedom started hot or correlated.

Hepp analyzed the loss of locally observable coherence in an infinite detector. Bell pointed out the special role of taking the time limit and the choice of which observations are available. Work on Curie–Weiss detectors gives explicit models of phase registration and dissipative stabilization. The calculation here applies finite-speed operator propagation to a controlled echo and gives its Bell fidelity at a finite deadline. It does not require modeling a bath as an irreversible process at the outset. [Hepp's model and Bell's analysis](https://doi.org/10.1017/CBO9780511815676.008). [Allahverdyan, Balian and Nieuwenhuizen on dynamical detector models](https://arxiv.org/abs/1107.2138).

Let \(S\) be the measured two-state system and \(Q\) an isolated reference, initially in \((|00\rangle_{QS}+|11\rangle_{QS})/\sqrt2\). Let \(\rho_D\) be any detector state independent of that pair. For a fixed interaction interval \([0,T]\), model its Hamiltonian, with \(\hbar=1\), by
\[
H(t)=|0\rangle\langle0|_S\otimes H_0(t)
     +|1\rangle\langle1|_S\otimes[H_0(t)+V(t)] .
\]
The two logical states are preserved by the interaction. \(H_0\) is the branch-independent detector dynamics and \(V\) is the difference due to the measured system. \(V\) acts in a fixed seed region. A reservoir included in this unitary description can be arbitrarily correlated with the detector, provided the locality assumptions apply to the complete dynamics. Let \(U_0,U_1\) be the two detector propagators over the interval.

Let \(A\) contain the seed. Drop all detector Hamiltonian terms not supported within \(A\) to define \(U_0^A,U_1^A\), with identity action elsewhere. Apply the following controlled correction after the interaction:
\[
\begin{array}{c|c}
S & \text{correction on }A\\
\hline
0&I\\
1&U_0^A(U_1^A)^\dagger
\end{array}
\]
This is a coherent controlled operation. Reading \(S\) to decide whether to apply it would lose the coherence being tested. The region must be isolated during the correction, or the implemented gate must be calibrated with its residual coupling included. In the ideal control, the rest of the detector is untouched. There is no need to restore its original microscopic state. The two branches need only end with the same detector state.

## 2. The reversal bound

Use the relative unitaries \(D=U_1U_0^\dagger\) and \(D_A=U_1^A(U_0^A)^\dagger\). Put \(W=D_A^\dagger D\) and \(\sigma=U_0\rho_D U_0^\dagger\). After correction the two diagonal probabilities of \(QS\) remain \(1/2\), and the recovered coherence is determined by \(\operatorname{tr}(\sigma W)\). The fidelity with the original reference Bell state is exactly
\[
F_A=\frac{1+\operatorname{Re}\operatorname{tr}(\sigma W)}2
=1-\frac14\operatorname{tr}\big[\sigma(I-W)^\dagger(I-W)\big].
\tag{1}
\]
The last identity uses the unitarity of \(W\). Therefore \(F_A\ge 1-\|D-D_A\|^2/4\), with operator norm throughout. This lower bound is state independent. It applies even if the uncorrected overlap \(\operatorname{tr}(\sigma D)\) vanishes, or if \(\rho_D\) has a purification that can never be controlled.

To bound the relative-unitary error, vary the branch drive continuously using \(H_s=H_0+sV\), \(0\le s\le1\). Differentiating its time-dependent propagator gives
\[
\partial_s U_s(T,0)=-i K_s U_s(T,0),\qquad
K_s=\int_0^T U_s(T,u)V(u)U_s(T,u)^\dagger\,du .
\tag{2}
\]
The analogous generator \(K_s^A\) uses the truncated Hamiltonian. Starting at \(s=0\), \(U_s U_0^\dagger\) and \(U_s^A(U_0^A)^\dagger\) each start at identity and differ only in these generators. The unitary variation-of-constants bound is
\[
\|D-D_A\|\le
\int_0^1ds\int_0^Tdu\,
\big\|U_s(T,u)V(u)U_s(T,u)^\dagger
-U_s^A(T,u)V(u)(U_s^A(T,u))^\dagger\big\| .
\tag{3}
\]
The integrand is the spreading of a local operator. A Lieb–Robinson truncation estimate controls it for uniformly bounded local interactions, for example on a finite-range spin chain, including time-dependent couplings. Write one such estimate as \(C\|V(u)\|\exp[-\mu(d-v(T-u))]\), with \(d\) the distance from the seed to the discarded terms and \(C,\mu,v\) chosen uniformly in \(s\) and the total chain length. The estimate applies to this direction of conjugation by considering the time-reversed propagation. With \(g=\sup_u\|V(u)\|\),
\[
\|D-D_A\|\le \min\!\left\{2,\,
\frac{Cg}{\mu v}e^{-\mu d}\big(e^{\mu vT}-1\big)\right\}.
\tag{4}
\]
A convenient sufficient bound is \(CgT e^{-\mu(d-vT)}\). For \(gT>0\) and a target fidelity \(1-\delta\), a sufficient distance is
\[
d\ \ge\ vT+\max\!\left\{0,\frac1\mu\log\!\frac{CgT}{2\sqrt\delta}\right\}.
\tag{5}
\]
At \(gT=0\) the detector acquires no branch dependence in this model and the correction is unnecessary. Equation (3) also permits a device-specific error estimate, independent of the exponential form. The local bound used here is standard. Its use on both branch propagators removes the need to reverse branch-independent detector dynamics outside the control region. [Kliesch, Gogolin and Eisert on time-dependent local propagation](https://arxiv.org/abs/1306.0716).

Thus an infinite number of untouched detector degrees of freedom does not enforce a sharp loss of recoverable coherence at finite \(T\) in this model. For any desired fidelity below one, a finite control region suffices uniformly in the apparatus length. The hypotheses matter. A branch drive with support growing to infinity, an unmodeled escaping mode inside the relevant propagation region, or interactions without the assumed truncation bound require a different calculation. The inequalities themselves are for the stated lattice dynamics.

## 3. Two checks on the size of the region

**Readable records in a sequential chain.** Start all detector bits at zero. The system controls a flip of the first bit and nearest-neighbor controlled gates copy the branch through the next \(n-1\) detector bits. A branch now has either \(n\) zeros or \(n\) ones, with the remaining detector ready in both branches. The detector can be arbitrarily large. Undoing the copying gates within the occupied segment recovers \(F_A=1\) on every trial. Deliberately leaving one of the \(n\) perfect copies inaccessible makes \(F_A=1/2\) even with optimal recovery. This follows from the orthogonality of the two states on that copy. If \(m\) is the number of accessible bits from the seed, the ideal optimal fidelity is
\[
F(m,n)=
\begin{cases}
1 & m\ge n,\\
1/2 & m<n .
\end{cases}
\]
Taking the record propagation time to infinity while holding \(m\) fixed gives \(1/2\), even if \(m\) is increased afterwards. Controlling a growing region at every finite \(n\) gives unity. An apparatus of infinite size has no need to choose a branch when run for a fixed number of steps.

**Continuous propagation of a seed.** As a separate benchmark, use a semi-infinite spin chain with vacuum ready state and nearest-neighbor excitation hopping \(J\). A controlled flip at site 1 puts one excitation into branch 1 while branch 0 stays in the vacuum. The flip is treated as a short ideal pulse, followed by branch-independent hopping for time \(T\). For one excitation, the image solution to the tight-binding equation with a hard wall at site 0 is
\[
u_j(T)=(-i)^{j-1}\big[J_{j-1}(2JT)+J_{j+1}(2JT)\big]
      =(-i)^{j-1}\frac{j}{JT}J_j(2JT),\qquad j\ge1 .
\]
Here \(J_k\) is a Bessel function. The first expression subtracts the image source at site \(-1\) in the infinite-line propagator. Let \(p_m=\sum_{j\le m}|u_j|^2\). The branch coherence after tracing out the complement of the first \(m\) sites is proportional to \(\sqrt{p_m}\). A coherent swap of their vacuum and the normalized retained part of the excitation, controlled by \(S\), attains the optimum \(F(m,T)=(1+\sqrt{p_m})/2\). Tracing out the rest removes the cross term associated with the escaped excitation. The partial-environment bound in the [copied record test](copied-record-recovery-test.md) then gives the matching upper bound for any recovery on \(S\) and the retained sites. The hopping model isolates spatial spreading rather than copying to orthogonal redundant records. [Bessen on Bessel-function representations of continuous-time quantum walks](https://arxiv.org/abs/quant-ph/0609128).

| \(JT\) | \(m=4\) | \(m=8\) | \(m=12\) | \(m=16\) | \(m=20\) | \(m=24\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 0.6279 | 0.9718 | 0.99997 | 1.0000 | 1.0000 | 1.0000 |
| 8 | 0.5566 | 0.6176 | 0.7261 | 0.97650 | 0.99987 | 1.0000 |
| 12 | 0.5215 | 0.5741 | 0.6189 | 0.7022 | 0.7863 | 0.97882 |

Values are Bell fidelities, rounded as displayed. Numerical checks diagonalized 96 seeded, two-segment Hamiltonians on three to five spins. The interpolation generator agreed with an independent matrix-exponential Fréchet derivative within \(2.9\times10^{-13}\) in operator norm. Integrating the generator difference in (3) bounded each measured unitary error. The fidelity identity agreed within \(6.2\times10^{-15}\) across pure, full-rank and maximally mixed detector states. For the hopping check, a separately diagonalized 192-site chain agreed with the image solution within \(7.4\times10^{-15}\) in state norm across 120 times and checked the local swap at 1,080 time/size pairs. The chain-copy check included 132 combinations with exact recovery, a withheld region or inserted branch dephasing. These are model checks, with no experimental echo data inferred from them.

## 4. A test of an avalanche-triggered selection

Prepare the isolated pair, let a detector-like chain encode the outcome, then choose the controlled reversal radius. Use separate calibration runs with definite inputs to measure whether the advertised detector records actually formed, and include every trial in the echo statistic. On the echo trials the records stay quantum-controlled until the inverse. Exporting a classical copy during those runs could itself spoil recovery. Deliberately keep one known copy inaccessible in a control. A second control inserts a calibrated dephasing of \(S\) before the echo. Those controls cover two different routes to lost entanglement. Use a no-amplification run and gate calibration to establish the apparatus fidelity, and vary both the amplification time and the reversal radius. Forward and backward evolutions and the spreading of localized perturbations have already been implemented on superconducting quantum processors. That establishes relevant control techniques rather than a measured outcome for this proposal. [Mi et al., information scrambling in quantum circuits](https://doi.org/10.1126/science.abg5029).

If the proposed physical selection at the avalanche threshold projects onto the two branches, it leaves \(Q\) separable from \(S\) and the apparatus on every projected trajectory. Later operations confined to the detector side cannot re-entangle \(Q\). Those trajectories have Bell fidelity at most \(1/2\). If measured Bell fidelity is \(F\), the fraction \(q\) of such events through the test is bounded by
\[
F\le(1-q)+q/2,\qquad q\le\min\{1,2(1-F)\}.
\tag{6}
\]
A lower confidence bound on \(F\) produces the corresponding upper confidence bound on \(q\). This holds without knowing how well the other trials recover. It is a bound on events that sever entanglement of the isolated pair with the entire controlled side. It does not test an underlying detector event that leaves that entanglement physically intact.

For a stipulated event model, let \(n(t)\) be the number of sufficiently distinct physical records and \(\lambda\) a constant rate once that number reaches \(n_\star\). If the hazard runs over a prescribed dwell segment, its integrated hazard is \(\lambda\Delta t\), where \(\Delta t\) is time above \(n_\star\) on that segment. With perfect coherent correction of all records at the end, the model predicts \(F=(1+e^{-\lambda\Delta t})/2\). The ordinary coherent model predicts \(F=1\) for that same ideal echo. This lets a test vary how long the detector stays in the amplified state while holding ordinary record statistics fixed. For example, a measured lower confidence limit \(F\ge0.95\) after a dwell above threshold would give \(q\le0.10\), or \(\lambda\Delta t\le-\log(0.90)\simeq0.1054\) if that is the event's constant-rate model. These values are prospective thresholds.

Even a low fidelity after the echo can come from an uncontrolled record or an inaccurate correction. The spatial control constrains ordinary propagation in the test device, and a high fidelity rules out sharp selection by the proposed stage. A mechanism in which amplification alone creates a sharp event would have to supply extra dynamics that change these predictions. An event theory that reproduces the coherent echo must give another observable or explain why its actual branch is inaccessible to this intervention.
