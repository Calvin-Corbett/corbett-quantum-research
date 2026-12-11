# Does a mechanical outcome become definite while phonons are being driven?

A proposed trigger says that an acoustic oscillator rapidly settles on one side of an occupation boundary, either zero or one phonon, or two or more. A two-phonon drive could rebuild the phase after such a choice. The archived drive-duration scan tests how much phase it could rebuild. After 6 µs of drive, the reconstructed vacuum–two-phonon coherence is 0.2556. A Poisson clock producing sharp occupation projections with a mean interval of 1 ns gives a coherence ceiling of 0.00050 under the larger of the drive and heating budgets below. With as much as 15 µs of additional passive loss, the ceiling increases to 0.02573. [Experiment](https://doi.org/10.1038/s41567-024-02545-6), [raw data and figure scripts](https://zenodo.org/records/10838493)

## What the archive measures

Marti et al. drove a 5.023 GHz bulk acoustic mode with an effective two-phonon interaction. The authors' rotation-speed analysis maps the following drive durations to the archived parity grids. Each grid is calibrated by its preceding parity-phase scan. The estimates use a positive density matrix fit with 16 Fock levels and a separate direct parity integral from the same data. [Pulse sequence and squeezing calibration](https://arxiv.org/html/2312.16169), [reconstruction method](mechanical-threshold-readback.md)

| Drive time (µs) | Archive key | Magnitude of fitted ρ₀₂ | Direct parity integral |
|---:|:---|---:|---:|
| 1 | 20230913_231145 | 0.0180 | 0.0198 |
| 3 | 20230913_232248 | 0.1451 | 0.1522 |
| 5 | 20230913_233357 | 0.2223 | 0.2364 |
| 6 | 20230913_234926 | 0.2556 | 0.2663 |
| 9 | 20230914_000047 | 0.2847 | 0.2944 |
| 12 | 20230914_001218 | 0.2521 | 0.2569 |
| 15 | 20230914_002812 | 0.2298 | 0.2340 |

## Bound what the two-phonon interaction can rebuild

Let $P=|0\rangle\langle0|+|1\rangle\langle1|$, $Q=I-P$, and $X=P\rho Q$. A sharp occupation event replaces the ensemble state by $\mathcal P(\rho)=P\rho P+Q\rho Q$ and therefore sets $X=0$. A state-independent Poisson clock with hazard $r(t)$ gives the master-equation term $r(t)(\mathcal P-I)\rho$. This contributes $-r(t)X$ to the off-diagonal block.

Use $H/\hbar=H_{\rm diag}/\hbar+\epsilon(t)a^{\dagger 2}+\epsilon(t)^* a^2$ and one-phonon loss and heating rates $\kappa_\downarrow$ and $\kappa_\uparrow$ multiplying $\mathcal D[a]$ and $\mathcal D[a^\dagger]$. Any additional Hamiltonian or dephasing terms diagonal in number can be included. Let $n(t)=\operatorname{Tr}(a^\dagger a\rho(t))$. Three terms can make $X$ from the diagonal blocks.

- The pair drive supplies $-i(H_{PQ}(Q\rho Q)-(P\rho P)H_{PQ})/\hbar$. Its two cross-boundary matrix elements have absolute magnitudes $\sqrt2|\epsilon|$ and $\sqrt6|\epsilon|$. Since the diagonal blocks are positive with traces summing to one, the source has trace norm at most $\sqrt6|\epsilon|$.
- Write $a=a_P\oplus a_Q+A$ with $A=\sqrt2|1\rangle\langle2|$. Loss supplies $A(Q\rho Q)a_Q^\dagger$. Its trace norm is at most $\sqrt{2p_2(n-p_1-2p_2)}\le n/2$, by factoring the positive $Q\rho Q$ and using the product of Hilbert–Schmidt norms. Here $p_j=\langle j|\rho|j\rangle$.
- Heating supplies $a_P^\dagger(P\rho P)A=\sqrt2\rho_{01}|1\rangle\langle2|$, whose trace norm is at most $1/\sqrt2$.

The remaining linear evolution of $X$ consists of the block-diagonal Hamiltonian and jumps plus damping at the boundary. For loss, the block-diagonal jump is $a_P\oplus a_Q$ and the extra damping is the anticommutator with $-A^\dagger A/2$. For heating the jump is its adjoint and the extra damping uses $-AA^\dagger/2$. These terms generate a completely positive, trace-nonincreasing evolution on the Hermitian extension $X+X^\dagger$, whose trace norm is twice that of $X$. Its norm can only contract. Including the Poisson clock and integrating the sources gives

$$
\|X(T)\|_1
\le e^{-\int_{t_0}^T r(u)\,du}\|X(t_0)\|_1
+\int_{t_0}^T e^{-\int_s^T r(u)\,du}
\left(\sqrt6|\epsilon(s)|+\frac{\kappa_\downarrow n(s)}{2}
+\frac{\kappa_\uparrow}{\sqrt2}\right)ds .
$$

At preparation, $\|X(0)\|_1\le\sqrt{n(0)/2}$ since $Q$ has occupation at least two. After a synchronized complete projection at $t_0$, the initial term vanishes, and setting $r=0$ thereafter bounds the available rebuilding. Both tests use $|\rho_{02}(T)|\le\|X(T)\|_1$.

For the energy budget use $|\langle a^2\rangle|\le\sqrt{n(n+1)}$. When $|\epsilon(t)|\le\epsilon_{\max}$, this gives $\dot n\le 4\epsilon_{\max}\sqrt{n(n+1)}-\kappa_\downarrow n+\kappa_\uparrow(n+1)$. In the cold case, discarding damping gives $n(t)\le\sinh^2(\operatorname{asinh}\sqrt{n(0)}+2\epsilon_{\max}t)$. With nonzero heating, use $\sqrt{n(n+1)}\le n+1/2$ and discard damping to integrate the linear upper bound. Both budgets allow arbitrary drive phase and arbitrary time dependence within the cap.

## Compare the clock with the measured phase

The paper reports a pair-drive fit of $\epsilon/(2\pi)=7.6(3)$ kHz, a bare energy lifetime of 132(4) µs, and a driven fit with effective decay time of 12.8(11) µs. Use the fit value and a larger 15 kHz drive cap as two illustrative budgets. Take $n(0)\le0.05$ and $\kappa_\downarrow\le0.10$ per µs in each row. The third row allows heating at up to $0.01$ per µs. These are model budgets for the comparison. The inferred clock bounds use the measured point estimate. A confidence limit would require independent drive and bath calibration through the pulse edges and uncertainties for the reconstructed phase. [Experiment and model fit](https://arxiv.org/html/2312.16169)

| Drive cap ε/(2π) | Heating cap per µs | Largest constant rate consistent with 6 µs point (per µs) | Minimum rebuild time after one synchronized projection (µs) | Ceiling for mean interval 1 ns |
|---:|---:|---:|---:|---:|
| 7.6 kHz | 0 | 0.5482 | 1.7373 | 0.000156 |
| 15 kHz | 0 | 1.3849 | 0.6880 | 0.000394 |
| 15 kHz | 0.01 | 1.7498 | 0.5426 | 0.000499 |

With the largest budget, a synchronized sharp choice during the last 0.54 µs of the 6 µs preparation leaves too little time to recover the archived estimate. A state-independent 1 ns clock would suppress the phase throughout the drive. The numerical verifier also checks the 9 µs point and finite-basis Lindblad trajectories.

The comparison treats the parity grid as tomography of the final driven state. The actual sequence resets the auxiliary qubit after the pump and uses a 5 µs displacement and a 5.7 µs parity echo. An extra passive delay of up to 15 µs at $T_1=132$ µs can be bounded separately. In the final $\rho_{02}$, the terms originally crossing the boundary are $\rho_{02}$ and $\rho_{13}$ with weights $\eta$ and $\sqrt3\eta(1-\eta)$ for $\eta=e^{-t/T_1}$. Their sum is bounded in magnitude by $\|X(T)\|_1$ using the operator norm of the corresponding coefficient matrix. Contributions initially within $Q$ are at most 0.025228 by the earlier loss-only bound. With the larger budget the fast-clock ceiling becomes 0.025727. This sensitivity test assumes a passive delay with number-diagonal phase evolution and no residual coherent drive. Independent calibration of the qubit reset and the full displacement and echo transfer would be required to bound any phase they could imprint on the reconstructed state. [Loss-only bound](mechanical-threshold-readback.md), [Figure 1 and Supplement IV.3 on the measurement sequence](https://arxiv.org/html/2312.16169)

## What a physical trigger still has to explain

The active-drive scan and the separate 15 µs drive-free measurement both retain phase across the same proposed threshold. A process triggered solely by occupying these two sectors would need to act more slowly in this mode, depend on a different physical variable, or depart from the state-independent clock. The synchronized reset bound also assumes that the same event takes place across the ensemble. A trigger conditioned on the apparatus history requires a test of the history and its record.

There is a further identification limit even for a slower clock. With $S=P-Q$, the channel $\mathcal P(\rho)$ equals $(\rho+S\rho S)/2$. A classical Poisson phase kick $S$ at rate $r(t)/2$ gives exactly the same oscillator generator as the occupation-projection clock. This equality holds with the pump running and for arbitrary oscillator-only controls with the same independent clock. To identify an actual record, couple the proposed record carrier to a calibrated ancilla and measure it jointly with recovered acoustic phase. A reproducible correlation between that carrier and the occupation sector would establish what physical degree of freedom gained the information. Phase loss by itself measures the generator.

For a direct comparison, interleave phase-cycled preparations spanning $|0\rangle,|2\rangle$ and $|2\rangle,|4\rangle$ with a short, independently verified pump blackout. Both coherences accumulate the same random phase from a fluctuation proportional to $a^\dagger a$, while the sharp threshold clock dephases only the first. For each pair $(i,j)$, measure the phase-cycled return coefficient $M_{ij}=\langle i|\mathcal E(|i\rangle\langle j|)|j\rangle$ and divide it by $\sqrt{p_{i\to i}p_{j\to j}}$ from the corresponding number preparations. Loss and heating give a first-order decrease $\lambda_i=\kappa_\downarrow i+\kappa_\uparrow(i+1)$ to each population return and $(\lambda_i+\lambda_j)/2$ to the coherence. They therefore cancel to first order in the normalized coefficient $R_{ij}$. For a short blackout of duration $\tau$, a constant independent clock predicts $|R_{02}|/|R_{24}|=1-r\tau+O(\tau^2)$, because the shared linear frequency jitter cancels in that ratio. This tests for a threshold-sensitive process that persists through the blackout. A nonlinear phase kick can share the threshold signature, so a carrier record or its controlled reversal remains necessary to identify the mechanism.

Download `20230719_squeezing_test.h5` from the [data archive](https://zenodo.org/records/10838493) and run `python marti_active_selection_check.py 20230719_squeezing_test.h5` with NumPy, SciPy and h5py. The script verifies the archive digest, calibrates and reconstructs the seven parity grids, computes the numerical bounds, and checks the norm estimate against a finite-basis master equation.

The [microwave recovery analysis](homodyne-record-recovery.md) tests an actual outgoing field and gives an independent port calibration for a stronger bound on early selection.
