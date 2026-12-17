# Can monitoring probe loss restore an exact path choice?

16 December 2026 · [Number-state force receiver](fock-force-path-selector.md) · [Returned-mode erasure](returned-idler-threshold-echo.md) · [Protected-reference test](gravity-record-erasure-test.md)

Counting excitations in a vacuum loss channel reveals no source path for equal and opposite force displacements. If every loss output is available, those same counts allow a deterministic reversal of the unread source state. A confirmed vacuum output also supplies a calibrated subset on which an additional signal measurement can give one exact path. At 80% transmission the exact subset can reach 77.09% of all trials in the one-quantum model. These are properties of the measurement instrument. The claim that a path becomes physically actual at the signal record remains a separate event premise.

## Keep the port that carries the loss

Hold two source alternatives \(j=\pm\), with force displacements \(\pm a\) on a probe initially in the one-quantum state \(|1\rangle\). Choose the displacement phase so \(a\) is real. Give the probe a calibrated vacuum loss port of intensity transmission \(\eta\) on the retained signal. Write \(\ell=1-\eta\), \(u=\sqrt\eta a\), and \(v=\sqrt\ell a\). Choose the beam splitter phase so the two joint outputs on definite held paths are

\[
|\Psi_\pm\rangle=D_S(\pm u)D_E(\pm v)
  \left[\sqrt\eta\,|1,0\rangle+\sqrt\ell\,|0,1\rangle\right] , \tag{1}
\]

where \(S\) is the signal and \(E\) the entire loss mode. Count the excitation number \(k\) in \(E\). The conditional signal vector is \(|\varphi_{\pm,k}\rangle={}_E\langle k|\Psi_\pm\rangle\). This is a standard vacuum attenuation dilation, with no other ordinary loss or heating in the model. Monitoring the thermal or vacuum environment is an established way to recover information missing in a reduced channel. [Ivan, Sabapathy and Simon](https://arxiv.org/abs/1012.4266) · [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025).

The two states in (1) are related by the product of their number parities, up to the global sign of the one-quantum input. Hence \(|\varphi_{-,k}\rangle=(-1)^{k+1}\Pi_S|\varphi_{+,k}\rangle\), with \(\Pi_S=(-1)^{N_S}\). The probabilities \(p(k)=\|\varphi_{\pm,k}\|^2\) are equal **for every count**, even when many excitations are present due to the displacement. Therefore the loss count has no information about the source path. This parity argument also holds for any fixed-number input, with \((-1)^n\) replacing the input's global sign.

Entangle the source path with an isolated reference. After a complete bath count, both branches have the same norm and the joint conditional state is pure. For each count, calibrated unitaries on the signal controlled coherently by the source branch can send the two normalized signal vectors to the same ready mode and correct their relative phase. These unitaries need access to the source control, and they do not measure its path. Every counted bath outcome can then restore the original source entanglement. A loss excitation may have registered as an actual bath event. The model's bath count does not make an original path definite.

## A known empty loss port lets the final signal choose a path

For \(k=0\), evaluation of the displaced vacuum and one-quantum amplitudes gives

\[
|\varphi_{\pm,0}\rangle=e^{-v^2/2}D_S(\pm u)\left(\sqrt\eta|1\rangle\mp\ell a|0\rangle\right),
\qquad h_0=\|\varphi_{\pm,0}\|^2=e^{-\ell a^2}(\eta+\ell^2 a^2).
\tag{2}
\]

In the overlap of the two signal states the intervening displacement is \(D(2u)\). Its matrix on the \(|0\rangle,|1\rangle\) entries has off-diagonal amplitudes of opposite sign. Substitution gives the unnormalized overlap

\[
\langle\varphi_{-,0}|\varphi_{+,0}\rangle=e^{-(1+\eta)a^2}
       \left[\eta-(1+\eta)^2a^2\right] .\tag{3}
\]

Thus for every \(0<\eta\le1\) a tuned input displacement difference \(2a=2\sqrt\eta/(1+\eta)\) makes the two *heralded* signal states orthogonal. At this setting a signal projection distinguishes both paths exactly on vacuum-heralded trials. Its outcome can be stored in a stable binary latch. The physical event, if imposed, occurs at that subsequent signal test. The two label probabilities over all trials are \(h_0 p_+\) and \(h_0 p_-\) for initial path weights \(p_+,p_-\). The common success rate preserves the Born proportions on conclusive trials. With independent, path-preserving repeats, the chance of no conclusive mark after \(n\) attempts is \((1-h_0)^n\).

At \(\eta=0.80\), the tuned difference is **0.993808** and \(h_0=\mathbf{77.09\%}\). At \(\eta=0.50\), the difference is **0.942809** and \(h_0=\mathbf{49.71\%}\). These yields count the non-vacuum bath outcomes as inconclusive for this exact-read procedure. The state discrimination is after the bath count. It makes no claim that a loss event itself chose an original path. [Number-state force sensing in trapped ions](https://arxiv.org/abs/1807.01875).

## Test the two ways a loss observation can fail

Even with full loss access, recording its number is a particular measurement. An exact signal decision at every count would require \(\langle\varphi_{-,k}|\varphi_{+,k}\rangle=0\) for every \(k\) of nonzero probability. Summing over counts gives the original joint overlap \(e^{-2a^2}(1-4a^2)\). Its only zero is at \(2a=1\). For any \(0<\eta<1\), (3) is nonzero at that setting, so this count-first receiver cannot produce deterministic exact labels on all runs. A coherent joint read of both output modes restores the original orthogonal-state distinction at \(2a=1\). This compares two distinct ways of accessing the loss port.

Now monitor only a fraction of the loss. Split the total vacuum coupling into a signal fraction \(\eta\), a counted fraction \(m\), and an inaccessible fraction \(r\), with \(\eta+m+r=1\). Conditional on vacuum in the counted port, the signal and hidden mode, with their known branch displacements stripped, have a vector proportional to

\[
\sqrt\eta\,|1,0\rangle+\sqrt r\,|0,1\rangle\mp ma|0,0\rangle . \tag{4}
\]

If both \(\eta\) and \(r\) are positive, the two signal vectors associated with the two hidden number states are independent. The reduced signal support on each path is its displaced span of \(|0\rangle,|1\rangle\). The displaced vacuum states on the two paths have nonzero overlap. Therefore an imperfect vacuum herald cannot restore deterministic exact readout on that subset, however small the missed fraction. A herald with additional inconclusive outcomes can still allow some zero-error labels in a pure-vacuum-loss model. Nothing here treats a silent inefficient detector as a confirmed vacuum. [Mixed-state support criterion](https://arxiv.org/abs/quant-ph/0303071).

## Compare real outcome selection with a recoverable loss record

Run a completed signal test only after the independently calibrated bath vacuum herald, and compare with a run that uses the bath count for coherent source-controlled recovery while keeping the signal label unread. Include every bath and signal outcome in the probabilities. For an ordinary coherent instrument with complete vacuum-port monitoring, the second protocol can return unit Bell fidelity on all count histories. If the tuned signal had already irreversibly chosen a path on every vacuum-heralded run, the all-trial fidelity would be at most \(1-h_0/2\) with the same fixed herald probability. This is **61.46%** at \(\eta=0.80\). It follows because each such path projection makes the reference separable from the source and its accessible apparatus. If instead the bath count were claimed to be a sharp original-path choice on each run, deterministic local recovery could never exceed one-half Bell fidelity.

Use an engineered weak force to calibrate the coherent amplitudes, the hidden loss fraction and the effect of deliberately missing bath counts. For a gravity implementation keep the protected-reference reversal and independently calibrate ordinary decoherence, no-force runs, and the mechanical response to a held source. Access to the loss mode and stable number readout are additional apparatus assumptions. This calculation does not increase the available Newtonian force or establish a gravitational event. The gravity experiment remains unrun. [Protected-reference erasure](gravity-record-erasure-test.md).

The [checker](monitored_loss_force_selector_check.py) verifies the parity relation, herald overlap and rates, and the support of the partially monitored states using oscillator matrices.
