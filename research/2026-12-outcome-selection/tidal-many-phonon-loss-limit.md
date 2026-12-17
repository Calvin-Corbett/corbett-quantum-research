# Can more excitations make a gravity-driven path choice fast enough?

17 December 2026 · [Tidal mode exchange](tidal-mode-exchange-selector.md) · [Energy-conserving path records](energy-preserving-delay-selector.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

Putting more excitations into a coherent two-mode probe shortens its ideal path-discrimination time. In the specified detector with independent unobserved vacuum loss during the hold, it does not improve the best probability of an exact path report per attempt. Correcting both single-excitation losses exactly at every step would also cancel the signal inside a fixed sensing code. These results constrain an explicit amplification route for the gravity detector. They do not require a theory that an emitted excitation itself makes a path definite.

## Accumulate a larger phase at fixed total excitation number

Use the resonant [tidal exchange](tidal-mode-exchange-selector.md) with the original source alternatives held at labels \(s=\pm1\). In the eigenmodes \(c,d\) of the exchange, its Hamiltonian is \(s\hbar J(N_c-N_d)\), where the overall sign is a label convention. Prepare the probe with exactly \(N\) excitations in the balanced superposition \((|N,0\rangle+|0,N\rangle)/\sqrt2\) in those modes. The two possible probe outputs without loss at time \(T\) are

\[
|\psi_s(T)\rangle=\frac{e^{-isNJT}|N,0\rangle+e^{isNJT}|0,N\rangle}{\sqrt2} . \tag{1}
\]

This record uses coherence between two distributions of the same energy. A calibrated analyzer acting in that fixed total-excitation sector can read an exact label at their first orthogonality, \(T=\pi/(4N|J|)\). An actual detector law would select a branch at the conclusive analyzer output and copy its label to a stable register. Equation (1) derives the two candidate pointer states. Whether one output becomes actual is the additional event premise. The use and loss sensitivity of these fixed-number superpositions is established in quantum interferometry. [Demkowicz-Dobrzański, Kołodyński and Guţă](https://arxiv.org/abs/1201.3940) · [Kacprowicz et al., lossy phase experiment](https://www.nature.com/articles/nphoton.2010.39).

## Include loss while the phase builds up

Give both modes the same number-damping rate \(\kappa\) into independent vacuum outputs that the label analyzer cannot access. The linear loss with survival \(\eta=e^{-\kappa T}\) acts on the two-mode state. For the optical or mechanical channel model here, one-mode pure loss is phase covariant, so the phase rotation during the hold and the reduced loss map commute. No-loss weight is \(\eta^N=e^{-\kappa NT}\), independent of \(s\). If any excitation is lost, the two initial probe components leave orthogonal states in the discarded modes, distinguished by which mode emitted. Their coherence in the retained detector vanishes. The remaining number populations are independent of \(s\). Thus the reduced probe has an informative pure state only in its sector where all \(N\) excitations arrive. The comparison uses fresh, uncorrelated vacuum environments and assumes the source paths stay held. [Vacuum attenuation dilation](https://arxiv.org/abs/1012.4266).

In the no-loss sector the two pure states have overlap magnitude \(|\cos(2NJT)|\). Their optimal equal-prior unambiguous discrimination probability is one minus this overlap. This follows because the overlap must appear entirely in the two inconclusive output states, with equal failure weights attaining that minimum. A detector can first check the total excitation count coherently and then use the corresponding analyzer. The lower sectors can never give exact evidence about \(s\) using the retained probe alone, even with an arbitrary readout and additional ancillas. The best balanced all-trial probability is therefore exactly

\[
q_N(T)=e^{-\kappa NT}\big[1-|\cos(2NJT)|\big]. \tag{2}
\]

Since the probabilities are equal on the held paths, a conclusive mark has label weights given by the Born rule. With independent, fresh held-path attempts the first conclusive mark occurs with survival \((1-q_N)^k\) through \(k\) attempts. The actual-choice candidate makes an exclusive mark physical at that time. Loss of a probe excitation alone does not supply this label in the stated receiver.

At the ideal orthogonality time, the readout probability is \(\exp[-\pi\kappa/(4|J|)]\), independent of \(N\). More generally (2) depends on \(N,T\) only through their product. With \(x=|J|NT\) and \(r=\kappa/|J|\), a later interference fringe cannot beat the first one because the exponential envelope decays. On the rising side of the first fringe, stationarity gives \(\cot x=r/2\). This yields

\[
x_{\max}=\begin{cases}\pi/4,&r\le2,\\ \arctan(2/r),&r>2,\end{cases}
\qquad q_{\max}=e^{-r x_{\max}}[1-\cos(2x_{\max})] . \tag{3}
\]

For strong loss this becomes \(q_{\max}\sim8e^{-2}(|J|/\kappa)^2\). For example \(r=4\) gives **6.26%** exact marks at \(x=0.46365\). Using the direct tabletop coupling \(|J|=2.54685\times10^{-14}\,\mathrm{s}^{-1}\) from the preceding note and an illustrative occupation lifetime of \(1000\,\mathrm s\), it gives about **\(7.0\times10^{-22}\)** per attempt even at the best hold. The lifetime is an assumed benchmark. This result bounds the probability per attempt for this probe family. It leaves preparation, reset and readout times out of the calculation and does not supply a universal rate bound for all probe states.

## Why exact correction of both losses removes this signal

Let \(P\) be a fixed code projector, including any noiseless ancillas. Suppose an ideal error-correction step protects every state in that code against each loss operator \(c,d\) and the no-error operator. The diagonal Knill–Laflamme conditions require \(Pc^\dagger cP=\lambda_cP\) and \(Pd^\dagger dP=\lambda_dP\). Thus

\[
P(N_c-N_d)P=(\lambda_c-\lambda_d)P . \tag{4}
\]

Fast exact return to this code leaves only a common phase inside it. The initial logical states cannot accumulate the needed relative phase from the compressed Hamiltonian. This is the detector's instance of the established Hamiltonian-in-noise-span criterion. It constrains exact fixed-code loss correction, while monitored outputs, approximate correction, or differently correlated noise can change the setting. [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034) · [Zhou et al., signal and loss in quantum metrology](https://arxiv.org/abs/1706.02445).

## Keep the selection check separate from the loss check

Use a calibrated exchange with reversible sign and independent loss controls. Verify (2) at the same product \(NT\) with different occupations and holds. Record every input, including low-number outputs, and inject a known path projection as a positive control. Compare the completed exact read with a protected-reference reversal that captures the ordinary loss outputs or independently bounds their coherence effect. If a fraction \(q_N\) had already become definite at the proposed mark, all-trial Bell fidelity could be at most \(1-q_N/2\) in the ideal reverse. A unitary closed receiver can recover the original entanglement with its environment included. A low recovered fidelity with unknown ordinary loss would leave the cause unresolved. The direct gravity experiment remains unrun. [Protected-reference control](gravity-record-erasure-test.md).

The [checker](tidal_many_phonon_loss_limit_check.py) reconstructs the loss sectors from the beam-splitter dilation, checks the exact report formula and optimum, and tests the code condition in an explicit correctable example.
