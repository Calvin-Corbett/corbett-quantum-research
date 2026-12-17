# Can a shared loss channel preserve a gravity-driven detector record?

17 December 2026 · [Tidal mode exchange](tidal-mode-exchange-selector.md) · [Independent-loss limit](tidal-many-phonon-loss-limit.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

One shared vacuum loss channel can be corrected without erasing the gravity-dependent phase. The explicit code below stores one excitation across two mechanical modes and a two-level memory. A second, hidden loss channel makes every nonzero-count history ambiguous in this receiver. Even then, the protected source can recover full coherence under ordinary dynamics in the fast-correction limit. This separates a spoiled detector readout from an actual choice of source path.

## Protect the phase through an ordinary loss

Hold the source in two path subspaces with projectors \(P_s\), where \(s=\pm1\). In the exchange basis \(a,b\), write the path-dependent part of the interaction as \(H_s=s\hbar J(a^\dagger b+b^\dagger a)\). Suppose an engineered shared reservoir damps only \(a\) at number rate \(\kappa_a\). Its coupling must select the correct direction in mode space. In the phase eigenmodes \(c=(a+b)/\sqrt2\) and \(d=(a-b)/\sqrt2\), it removes the same superposition \((c+d)/\sqrt2\) on each loss. A basis change of two independent baths still leaves two loss operators.

Use one excitation and an internal memory \(A\) with degenerate states \(|0_A\rangle,|1_A\rangle\). Let the code isometry be \(W\) and the vacuum syndrome isometry be \(V\).

\[
\begin{aligned}
W|0\rangle&=(|10\rangle+|01\rangle)|0_A\rangle/\sqrt2, &
W|1\rangle&=(|10\rangle-|01\rangle)|1_A\rangle/\sqrt2, \\
V|j\rangle&=|00\rangle|j_A\rangle, &
W^\dagger H_sW&=s\hbar J Z .
\end{aligned}
\]

The Hamiltonian preserves the code. Direct multiplication gives \(aW=V/\sqrt2\), \(W^\dagger a W=0\), and \(W^\dagger a^\dagger a W=I/2\). Repeatedly test for the vacuum syndrome without reading the internal memory. A vacuum event transfers the logical state to \(V\). A fixed recovery maps \(V|j\rangle\) back to \(W|j\rangle\) coherently. It consumes one excitation per recovery. A resonant supply can send its own excitation to the probe through an isometry that preserves total free excitation number on both inputs. Fast, ideal recovery is an explicit assumption, along with a coherent internal memory and a vacuum, Markovian bath. At finite cadence, the no-jump backaction can leave the code at first order in amplitude per cycle. The probability of that leakage is second order per cycle.

In the fast limit the phase evolves as \(e^{-isJTZ}\) from the logical ready state \(|+_L\rangle\), with an ordinary Poisson recovery count of mean \(\kappa_a T/2\) on either held path. At \(T_*=\pi/(4|J|)\), the two states reach opposite logical \(Y\) eigenstates. An analyzer and two registers can coherently map those states to distinct labels. Both detector states share the same total excitation number. The sensing time remains set by \(J\).

With two independent unobserved loss operators of nonzero strength, \(a,b\), their cross products \(a^\dagger b,b^\dagger a\) belong to the Lindblad span. Exact fixed-code correction of both errors then makes the compressed signal scalar. The shared-reservoir construction is a detector-specific application of the established condition for retaining a signal under fast error correction. [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034) · [Zhou et al.](https://arxiv.org/abs/1706.02445).

## A hidden second loss changes which reports can be exact

Give \(b\) an additional independent, unobserved vacuum loss at rate \(\kappa_b\). Both losses lead to the same observed vacuum syndrome. Since \(bW=VZ/\sqrt2\), the same recovery leaves a logical phase flip after a \(b\) loss. The compressed no-jump term is \(-(\kappa_a+\kappa_b)\rho_L/2\); recovered jumps give \(\kappa_a\rho_L/2+\kappa_b Z\rho_LZ/2\). The fast-limit generator on a held path is

\[
\dot\rho_L=-isJ[Z,\rho_L]+\frac{\kappa_b}{2}(Z\rho_L Z-\rho_L).
\]

With no use of the recovery record, the two outputs at \(T_*\) are \((I\pm e^{-\kappa_b T_*}Y)/2\) up to label order. The optimum equal-prior guessing error is \((1-e^{-\kappa_b T_*})/2\). Both states have full support when \(\kappa_b>0\). A positive measurement effect with zero probability on one of these states must itself vanish, so there is no nonzero exact mark using the logical state alone.

Now retain the total number \(k\) and times of recoveries, with channel identity still hidden. Each recovery is a \(b\) loss with conditional probability \(p_b=\kappa_b/(\kappa_a+\kappa_b)\). The rates are constant and the phase flip commutes with the signal, so even the recovery times give no extra information about which loss occurred. The retained state's coherence factor at fixed \(k\) is \((1-2p_b)^k\). If both rates are positive, every \(k\ge1\) gives full support for both signs. Only the zero-count history supports exact labels at \(T_*\), so the optimum all-trial exact fraction there is

\[
q=\exp[-(\kappa_a+\kappa_b)T_*/2].
\]

If \(\kappa_b=0\), every count history gives the same pure opposite labels and \(q=1\). If there is only a \(b\) loss, the recorded count gives its parity and enables a known phase correction. Two individually distinguished channels would furnish a different recovery record and are outside the hidden-channel premise.

For \(\kappa_a/|J|=4\) and \(\kappa_b/|J|=0.02\), the exact fraction is **20.6%** and the optimum logical guessing error with the record ignored is **0.779%**. Thus calibrated high accuracy can coexist with a much smaller exact fraction. Demanding at most 1% guessing error requires \(\kappa_b/|J|\le -(4/\pi)\log(0.98)\). With the [direct tabletop estimate](tidal-mode-exchange-selector.md) \(|J|=2.55\times10^{-14}\,\mathrm{s}^{-1}\), this implies a dark-mode damping lifetime of about **48 million years** even for guessing, alongside the ideal **0.98 million year** hold. These are model benchmarks.

## Distinguish the physical record from making it actual

The code supplies a force-driven record and an explicit point at which a candidate could make it actual. In this model, the candidate would select a single exclusive label when the conclusive analyzer output is copied to a latch. Its two conclusive effects on the source are \(qP_+\) and \(qP_-\). If an event obeys that proposed instrument, it has conditional Born weights on conclusive trials. The common efficiency follows from the equal recovery rates. The stochastic actualization at the latch is supplied by the candidate event rule. Gravity and the loss model supply the pointer dynamics and the probabilities available to the instrument. A recovery count by itself carries no path label.

To test the event rule, prepare source \(S\) and an isolated reference \(R\) in a Bell state. The controlled exchange on the encoded probe is \(U=\exp(-iJT S_z\otimes Z)\) with \(S_z=P_+-P_-\). For each observed count history, the ordinary channel is a mixture of \(U\) and \((I_S\otimes Z)U\), with weights independent of the source. Reverse the unread label copy and analyzer, then apply \(U^\dagger\). The residual phase flip acts on the probe alone, so the original source-reference Bell fidelity is **1** in this limit, even with the loss outputs discarded and conditioned on any retained count history. This conclusion uses the corrected channel's commutation and absence of path information in the syndrome. Ordinary source leakage, noncommuting control errors and imperfect recovery can change it.

If a fraction \(q\) has objectively latched an exact source label, each selected history is separable across the protected reference. Its recovered Bell fidelity is at most \(1/2\). The candidate then predicts an all-trial upper bound \(1-q/2\) at the same setting, or **89.7%** in the two-channel benchmark above. Score all trials and keep a separate readout arm to calibrate \(q\) on definite-path preparations. Calibrate the two mode damping rates and their reservoir directions independently. Use a force-off echo, a reversible injected exchange of both signs, deliberate second-channel loss, and a known intermediate path projection. The injected loss should lower exact-read efficiency while the ideal ordinary echo stays intact. A deliberate source measurement should lower the echo as a positive control. An engineered exchange tests the record and reversal architecture. An actual gravitational source is required for a gravity-specific conclusion.

Repeated error correction has enhanced coherent sensing in a different system, and small classical gravitational forces have been measured. Neither experiment implements this combined receiver or tests the event law. [Unden et al.](https://arxiv.org/abs/1602.07144) · [Westphal et al.](https://arxiv.org/abs/2009.09546).

The [checker](tidal_bright_loss_code_check.py) verifies the code identities, the finite-cadence convergence using the vacuum and one-excitation sectors, the count-conditioned readout bound, and the protected-reference prediction. Run it with [the shell runner](run_all.sh) using Python with NumPy and SciPy. [Saved check output](results/tidal-bright-loss-code.txt).
