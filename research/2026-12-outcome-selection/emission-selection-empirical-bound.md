# Can photon emission have already selected its source?

The [microscopic seed hypothesis](failed-avalanche-selection-test.md) says a physical release could select an outcome before a public detector records it. Existing single-photon entanglement experiments test a concrete case. **If emission projects onto one definite emitter and permanently destroys the other source amplitude, a later single-photon detection cannot produce the measured entanglement between the two memories.** Published experiments therefore already reject a universal emitter-selecting projection at emission for this class of preparations. They also bound how often such a projection could occur under a specified mixture model.

## 1. The same herald rate can accompany two different event laws

In the ideal single-photon sector of a Cabrillo-type protocol, two initially independent memories are coupled to separate optical input paths. The relevant joint state before the paths are mixed is

$$
|\chi\rangle =
 a|10\rangle_{\rm m}|L\rangle_\gamma+
 b|01\rangle_{\rm m}|R\rangle_\gamma,\qquad |a|^2+|b|^2=1 .
$$

The outcome alternatives are the emitting node and its corresponding memory state. A coherent optical detector that accepts an appropriate superposition of the two paths leaves the memories in a superposition of $|10\rangle$ and $|01\rangle$. For equal accepted amplitudes this is a Bell state, with the sign set by the beam-splitter output. The detection produces a publicly readable herald. [Cabrillo et al., single-photon entanglement proposal](https://doi.org/10.1103/PhysRevA.59.1025). [Hermans et al., experimental single-photon protocol](https://arxiv.org/abs/2208.07449).

Compare a candidate intrinsic event at emission that projects onto $L$ or $R$ with the squared-amplitude probabilities. In each history this actual event selects one emitter and its correlated memory state. The event time and existence are premises. When the emission mark is unavailable, this replaces $|\chi\rangle\langle\chi|$ by the mixture of its two terms. A final optical operation on the photon alone then changes the probabilities for the two product memory states, leaving zero coherence between them. Local phase corrections at the memories cannot create entanglement from this mixture.

This is also a matched timing and heralding comparison. For any accepted optical effect $M$, the count probability in both models is

$$
\Pr(M)=|a|^2\langle L|M|L\rangle+|b|^2\langle R|M|R\rangle.
$$

The reduced photon state was already diagonal because the two memory alternatives are orthogonal. Thus in the ideal one-photon sector a branch-independent random chance of early projection also has the same probability conditional on the herald. This equality includes arbitrary optical loss or time-window selection captured by the same effect $M$. The memory coherence distinguishes the two processes even when the click counts agree.

## 2. Bound the early selection fraction from the accepted states

Let $F$ be the measured fidelity of the heralded memory state to the calibrated Bell target. Suppose a fraction $q_{\rm h}$ of accepted states underwent an emitter-selecting event and are separable at readout. The rest have fidelity at most one. Any separable two-qubit state has Bell fidelity at most $1/2$, from the largest squared Schmidt coefficient and convexity. Therefore

$$
q_{\rm h}\le 2(1-F).
\tag{1}
$$

This is a bound on an event class in the accepted sample. To make a claim about all attempted runs one needs the selection and the herald efficiencies for the relevant sectors. In the ideal one-photon case above the efficiencies are identical. In a real apparatus, multiple emission and dark counts can also produce a herald. If only a fraction $h$ of accepted trials belongs to the relevant single-emission class, a within-class fraction $q$ is bounded by $q h\le 2(1-F)$ when genuine collapsed trials within that class give separable states and acceptance is unbiased within it. A detector-specific rate for *all* emissions cannot be read off from (1) alone.

The source alternatives allow a second bound. Write $P_{\rm odd}=\rho_{10,10}+\rho_{01,01}$ and $C=2|\rho_{10,01}|$. If the early event leaves one of these two product states and later control only fixes its phase, remove the diagonal contribution of the selected histories from $\rho$. Positivity of the remaining odd-sector block implies

$$
q_{\rm h}\le P_{\rm odd}-C.
\tag{2}
$$

This compares the surviving coherence with the weight left to carry it, and is sharp if the unselected odd-sector remainder is a balanced pure state. If only a real coherence quadrature is reported, its absolute value times two is a valid lower bound for $C$. Collapse events that are later moved out of this two-state sector instead require the broader separability bound (1).

## 3. What measured experiments establish

- Slodička et al. reported single-photon heralding between two trapped ions with Bell fidelity $0.64\pm0.02$. Their identified coherence between $|ge\rangle$ and $|eg\rangle$ was about $0.38$ in the doubled real quadrature, and their measured population in those states was $0.89\pm0.03$. These values reconstruct $F\simeq(0.89+0.38)/2=0.635$. At the published central values, (2) allows at most $0.51$ of all kept heralds to have resulted from an early projection that leaves one of those two states. Equivalently, the selected fraction of the odd-state population is at most about $0.57$ under the same assumptions. The paper also changed the relative optical path phase and observed the corresponding change in the memory coherence. [Slodička et al., measured parity and fidelity](https://doi.org/10.1103/PhysRevLett.110.083603).
- Humphreys et al. reported two diamond-spin memories with single-photon heralded fidelity $0.81\pm0.02$ at their high-fidelity setting. Equation (1) bounds the early-projected fraction of kept heralds by $0.38$ at the central value, or $0.46$ if evaluated at $F=0.77$, two quoted error units below the point estimate. This is a sensitivity calculation on the published fidelity, using the quoted error as a scale. [Humphreys et al., single-photon result](https://doi.org/10.1038/s41586-018-0200-5).

Both results reject certain selection of one of the two emitter alternatives before they are interfered, assuming the apparatus prepares the specified alternatives and has no other entangling route producing the measured coherence. An event could still carry emission time or energy while preserving the source superposition. A theory with a definite underlying source and an intact guiding wave is also outside this state-projection test. The data constrain what a proposed event does to the quantum state.

## 4. Use flight time to bound gradual source selection

Consider a rate model in which a run with the two spatially separated optical alternatives undergoes a complete which-emitter projection at constant rate $\Gamma$ before the optical mixer. If the model acts for at least $\tau$ and selection leaves accepted probabilities unchanged, the coherent survival is at most $e^{-\Gamma\tau}$. If accepted components outside this single-photon mechanism are separable and all measured entanglement is carried by that mechanism, then

$$
F\le \tfrac12(1+e^{-\Gamma\tau}),\qquad
\Gamma\le-\tau^{-1}\log(2F-1)\quad(F>1/2).
\tag{3}
$$

This deliberately attributes all excess over $1/2$ to the surviving component and gives it unit fidelity. Ordinary decoherence can only tighten the ideal bound when its independent effect is known.

Stolk et al. used a midpoint on a deployed optical link and reported one-way photon flight times of about $52$ and $73\,\mu{\rm s}$. Their postselected data in Fig. 3 gave $F=0.576\pm0.011$ for one detector output, with calibrated readout corrections. For a constant source-selection process active while both input alternatives propagate in separate arms, $52\,\mu{\rm s}$ is the approximate shorter interval to the mixer. Equation (3) then gives $\Gamma\lesssim3.6\times10^4\,{\rm s}^{-1}$ at the central value, or roughly $4.3\times10^4\,{\rm s}^{-1}$ using the illustrative fidelity $0.554$. These values are postselected, model-conditional estimates from published numbers. The same paper's separate live-heralding experiment reported $0.534\pm0.015$, with a smaller fidelity margin. The calculation leaves interval uncertainty, published readout calibration and possible other entanglement mechanisms as assumptions of the bound. [Stolk et al., deployed link, figures 3 and 4](https://doi.org/10.1126/sciadv.adp6442).

A targeted experiment can vary an equal delay in both input arms, keeping the emission pulse, accepted optical basis and source qubits fixed. Calibrate optical phase drift, detector window and background counts for each delay. Hermans et al. have measured the dependence of the heralded memory phase on detection time for a controlled optical frequency difference. The observed effect shows why a delay-dependent coherence test needs calibrated time and phase corrections. Comparing corrected coherences at multiple delays would test the proposed rate directly. The single-photon results above are existing measurements. This controlled delay comparison is a proposed experiment. [Hermans et al., time-dependent heralded phase, figure 5](https://arxiv.org/html/2208.07449#S6).

**Checks.** Direct calculations with 150 seeded random optical effects and source link amplitudes reproduced equal acceptance and the early-projection scaling of coherence to $1.4\times10^{-17}$. The 2013 fidelity was reconstructed from published population and coherence summaries, and the rate estimates in (3) were evaluated at the stated reported fidelities. The empirical calculation uses the authors' reported summaries.
