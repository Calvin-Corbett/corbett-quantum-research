# Can a registered photon loss decide the stored quantum value?

Burkhart et al. transferred a superconducting cavity qubit and read out its photon-number parity before tomography. Their odd result flagged a likely photon loss. An odd result occurred for 21.8% of one logical basis input and 10.4% of the other. It carried partial information about the encoded value. Correctly weighting the six reported output fidelities gives a lower bound of 0.804 on the Bell overlap of the normalized odd-result map. The implication is that at least 60.8% of that map's accepted weight must remain outside any branch that has already destroyed the qubit's entanglement with a reference. The number is a central-value witness for the full odd-result instrument and depends on the preparation and tomography assumptions below. [Burkhart et al., Table III and Fig. 3](https://doi.org/10.1103/PRXQuantum.2.030321)

The physical process isolated here is a leak into an outgoing photon mode. The same loss and parity record can arise from two different cavity transitions. The photon wavepacket controls how well an observer can distinguish those transitions. Whether generating a distinguishable wavepacket itself causes an irreversible choice can be tested by changing its spectral separation and checking for phase recovery after the loss.

## What the recorded loss flag establishes

Let $\mathcal E_o$ be the trace-decreasing completely positive map for the odd flag, including the actual preparation circuitry from the input ancilla, transfer and tomography basis convention. Assume the six inputs are prepared as the cardinal directions of one qubit, the reported probabilities apply to the Wigner fidelity dataset, and the six fidelities target the corresponding directions of one fixed two-dimensional odd code. A fixed change of phase or an odd-code isometry can be absorbed in the output convention. Let $J_o=(I\otimes\mathcal E_o)(|\Phi\rangle\langle\Phi|)$ be the unnormalized output on half a Bell pair. Define $P=I\otimes\Pi_o$ for the target output code, $q=\mathrm{Tr}(J_o)$, $r=\mathrm{Tr}(PJ_o)$ and $F=\langle\Phi_o|J_o|\Phi_o\rangle$.

For the six equally attempted inputs, let $p_i$ be the flag probability, and let $f_i$ be the corresponding conditional fidelity to the pure target. The qubit two-design gives

$$
q=\tfrac16\sum_i p_i,\qquad
m=\tfrac16\sum_i p_i f_i=\frac{r+2F}{3}.
$$

For the second equality, average the transposed input projector tensor the target projector. In the target code, their average is $(P+2|\Phi_o\rangle\langle\Phi_o|)/6$. Contracting with $2J_o$ yields the formula. Since $r\le q$, any population outside the target code makes the normalized Bell bound $(3m/q-1)/2$ conservative.

Suppose some hidden event sharply measures the encoded qubit with no coherent copy of that information still available to the decoder. The output of that part of the map is separable across reference and carrier. Its Bell contribution is at most half of its weight, even when the flag rate differs across inputs and the detector chooses different measurement bases in different runs. For the remainder of the map the contribution is at most its full weight. Therefore the fraction $s$ of accepted weight that could come from any such sharp selection satisfies

$$
s \le \min\!\left\{1,\,3(1-m/q)\right\}.
$$

The surviving weight bound $1-s\ge \max(0,3m/q-2)$ follows from linearity and positivity. Mixtures of an identity channel and a projective measurement with re-preparation saturate the witness at fixed state-independent flag probability. The constraint concerns accepted weight for the maximally mixed input. For instance, it does not directly give a rate for one of the two logical basis states.

Table III supplies the six $p_i$ and conditional $f_i$ for the Wigner reconstruction. The calculation gives $q=0.161333$, $m/q=0.869413$ and $F/q\ge0.804120$. It rules out an entirely entanglement-breaking odd-result instrument at the reported central values. It requires at least 0.098129 of the weight of all prepared trials to be both odd-flagged and outside any entanglement-breaking component. The apparatus used an ancilla ground-state preparation check. Allowing each preparation acceptance to vary independently in $[0.97,1]$ and each table entry to vary by its rounding half-unit keeps the surviving fraction above 0.605. Adding an illustrative three-percentage-point downward shift to every fidelity gives 0.515. These sensitivity calculations use boxes of assumed values. Appendix D discusses the systematic error of the odd Wigner reconstruction and does not provide per-state confidence bounds for this inference. [Burkhart et al., Appendix D and Table III](https://doi.org/10.1103/PRXQuantum.2.030321)

If a fraction at most $b$ of accepted flags does not represent exactly one loss in the relevant interval, the compatible sharp-selection fraction among genuine one-loss trials is at most $\min\{1,3(1-m/q)/(1-b)\}$. A hypothesis under which every one-loss trial selects therefore needs at least 60.8% of the central-value flags to be contaminants. The 99% ancilla ground assignment fidelity and the error budget in the paper do not by themselves calibrate $b$. Parity also admits higher odd loss counts, and the original experiment did not count outgoing photons. The earlier resonator calculation used the two phase wells as the alternatives. This archive uses logical codewords supported on different photon-number classes. [Burkhart et al., Appendices D and E](https://doi.org/10.1103/PRXQuantum.2.030321) · [Two phase wells and sign correction](cat-loss-selection.md)

## Put the outgoing photon on the clock

The earlier binomial-cavity pass used a single state's Wigner grids and gave a conservative time-bin contrast bound. Here the six-input witness tests whether the entire recorded instrument could have destroyed the logical qubit, and the binomial follow-up adds the normalized Bell fidelity, the success cost of balancing the alternatives and an explicit multiquanta contamination calculation. [Earlier cavity Wigner analysis](photon-loss-phase.md)

Use the binomial code $|0_L\rangle=(|0\rangle+|4\rangle)/\sqrt2$, $|1_L\rangle=|2\rangle$. A single instantaneous photon loss applies $a$, so $a|0_L\rangle=\sqrt2|3\rangle$ and $a|1_L\rangle=\sqrt2|1\rangle$. The initial loss hazards are equal. In an experiment with a finite gate $T$, exactly-one-loss probabilities differ because of the survival after the loss. For a vacuum output with flat coupling rate $\kappa$, and $\eta=e^{-\kappa T}$, they are

$$
s_0=2(1-\eta)\eta^3,\qquad s_1=2(1-\eta)\eta .
$$

An independently calibrated conditional decoder can attenuate the $|1\rangle$ output amplitude by $\eta$, then decode $|3\rangle$ and $|1\rangle$ to the two logical labels. If the input is half a Bell pair, the decoder's success probability per entrance into the gate is then $s_0$, including the requirement of a single loss and assuming unit collection. The filter balances the branches without measuring which transition occurred. Binomial encoding, odd-manifold recovery and the cavity-drive adjustment of the number-dependent energy are already demonstrated methods. [Ni et al., Fig. 2 and Methods](https://doi.org/10.1038/s41586-023-05784-4)

With a diagonal energy $E_n/\hbar=\omega n+K n(n-1)/2$, the two loss transitions $4\to3$ and $2\to1$ emit at frequencies differing by $\Delta=2K$ in angular units. Number-preserving Stark shifts permit changing the relative transition frequency. The one-jump amplitude density for an initial $|n\rangle$ and final $|n-1\rangle$ is

$$
A_n(t)=\sqrt{n\kappa}\,e^{-\kappa[(n-1)T+t]/2}
       e^{-i[E_{n-1}T+(E_n-E_{n-1})t]/\hbar},\quad 0<t<T .
$$

After removal of deterministic phases, the two normalized temporal photon modes have identical intensity proportional to $e^{-\kappa t}$ and different carrier phases. Consequently, the emitted photon's normalized overlap, using a window of width $w$, is

$$
\gamma_w=\frac{\kappa}{\kappa+i\Delta}
     \frac{1-e^{-(\kappa+i\Delta)w}}{1-e^{-\kappa w}}.
$$

Ignoring the photon gives the balanced logical Bell coherence $|\gamma_T|$, with its deterministic mean phase removed. Optimal discrimination of the two equal-prior modes has success probability $(1+\sqrt{1-|\gamma_T|^2})/2$. The click count and the arrival-time histogram are identical under each logical alternative after balancing. A frequency-sensitive receiver can still discriminate the modes. A broadband receiver that resolves time but erases frequency applies a known relative phase to the surviving code. For equal time bins of width $w$ the conditional overlap differs only by a phase from one bin to the next. Correct that phase from the recorded bin and the pooled contrast becomes $|\gamma_w|$. A sharp measurement of the logical value at emission with probability $p$, at the same rates, instead gives corrected contrast $(1-p)|\gamma_w|$. Fine time readout can undo spectral distinguishability and local phase evolution. It cannot restore entanglement destroyed by that sharp measurement.

For the 578-µs single-photon lifetime and 90-µs gate reported for the binomial device, the flat-bath calculation gives $s_0=0.18076$, $s_1=0.24680$. As a proposed control setting, $K/2\pi=6$ kHz gives $|\gamma_T|=0.07671$ and $|\gamma_{2\,\mu\mathrm{s}}|=0.99905$. With the filter and perfect detection, the phase-aligned Bell fidelities are thus 0.53836 with only the count and 0.99953 using the arrival record. The Kerr value here is a chosen setting. Readout loss, jitter and branch-dependent absorption are outside these ideal fidelities. Run the same experiment with a compensated frequency gap and measure the reference coherence directly on the odd manifold at the same delay. Calibrate the spectral and time response at the cavity's output carrier. A demonstrated 10-GHz counter reached sub-50-ns timing at 10% detection efficiency. It serves as a timing precedent and would need an implementation matched to the source. The count-only and time-corrected cases can be computed from the same time-tagged data. An additional receiver setting that measures frequency instead can be chosen after the field has left the cavity if the line provides sufficient delay. [Binomial cavity and Stark compensation](https://doi.org/10.1038/s41586-023-05784-4) · [Time-resolved itinerant microwave counter](https://doi.org/10.1103/mj91-ntm4)

An odd cavity and one registered photon can still mean three photons left and two were missed. The three-loss probability for $|0_L\rangle$ is $s_3=2(1-\eta)^3\eta$. It vanishes for $|1_L\rangle$. For a number-independent independent detection probability $\zeta$ per emitted photon, no false flags and no dark counts, this yields

$$
b_3=\frac{3(1-\zeta)^2s_3}{s_0+s_1+3(1-\zeta)^2s_3}
$$

for the fraction of three-loss trials among odd, one-count results before amplitude balancing. At $\zeta=0.8$ the ideal contaminant fraction is 0.144%. At $\zeta=0.1$ it is 2.83%, with a genuine one-loss acceptance of 1.81% per entrance to the gate after balancing. Even if every three-loss history were accepted whenever it produced at least one candidate click, the three-loss acceptance probability is bounded by $3\zeta$ when each photon has marginal detection probability at most $\zeta$. This gives an upper bound of 3.48% on three-loss contamination before balancing when the clean one-photon detection probability equals $\zeta$ and the first click is retained. This loose bound includes the case where dead time hides later clicks. Dark counts, frequency-dependent misses, photon gain and parity assignment errors require separate measurements. For the proposed Bell test use all attempts in the herald probabilities, and record the reset, herald and filter outcomes before choosing the logical tomography settings.

The resulting boundary for an outcome law is narrower. Damping and a classical loss flag can coexist with coherent transfer of the stored qubit. The wavepacket overlap says how much information the leak can carry about that qubit. If a gravity or noise model claims to turn the leak into a single irreversible outcome, it must specify which alternatives are selected and predict a residual loss of reference coherence after the time correction. The archived instrument constrains the likely-loss case. The direct photon count with recovered Bell coherence would test the process at the time of emission.

## Reproduce the calculation

[`recorded_loss_coherence_check.py`](recorded_loss_coherence_check.py) verifies the witness on random trace-decreasing maps, including output leakage, as well as the wavepacket, wait-time and count-contaminant calculations. With the author-hosted published PDF as an argument it extracts the six reported probabilities and Wigner fidelities from Table III before running the checks. The archived PDF used here has SHA-256 `bf4fcfd7ccbf4d403a580733e09d342ebfb63078922a593a6e8c86ac44049845`. [Author-hosted published PDF](https://rsl.yale.edu/sites/default/files/2024-08/2021-L%20Burkhart-Error-Detected%20State%20Transfer%20and%20Entanglement-PRXQuantum.2.030321.pdf)
