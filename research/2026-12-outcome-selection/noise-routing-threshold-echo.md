# Can changing the detector clock reveal where the outcome was chosen?

14 December 2026 · [Running gravity record](causal-brownian-gravity-record.md) · [Protected-reference test](gravity-record-erasure-test.md)

Route the same independent noise either into a detector's threshold comparator or around it. The two settings can have the same source interaction and exactly the same public readout. They nevertheless change when a confidence threshold fires. An objective projection at that threshold predicts a large difference in an all-trial reversal signal. A coherent threshold write or a source-only event before the routing choice gives no such difference in the matched apparatus.

## The physical comparison

Let the two fixed source paths have projectors \(P_\pm\). The coherent field receiver from the [running readout model](causal-brownian-gravity-record.md) produces a record \(Y_m\) with branch-conditioned law
\[
Y_m=\pm \frac{A}{2}m+\sigma B_m .
\]
Here \(m=\pi t^2/8\) for the constant difference news in the chiral model, and \(B_m\) is standard Brownian motion. The coefficient \(\sigma^2\) is the record variance per unit \(m\) after quantum noise is included. The comparison also applies to an analogous calibrated quantum nondemolition monitor with a different relation between \(m\) and elapsed time.

In both settings prepare independent noise \(\sqrt{\rho}\,\sigma W_m\) with \(\rho>0\), and form \(Z_m=Y_m+\sqrt{\rho}\,\sigma W_m\). Use \(Z\) for every public readout in either setting. In the **bypass** setting the hidden comparator sees \(Y\), and in the **added-noise** setting it sees \(Z\). The flag is computed reversibly without feeding back on the source or changing how long the source and public field are coupled. On a finite grid this uses controlled record writes, an independent noise register, and a reversible arithmetic and comparator circuit. The inversion erases those writes before the protected-reference measurement. An external random seed can specify the noise sequence, provided it is independent of the source and the same distribution is used in both settings. If the clock uses a quantum noise register, include that register in the inverse. The comparator is calibrated to its actual input variance and receives just its routed input for its confidence calculation.

To separate the routing choice from any earlier disturbance of the gravity interaction, the detector can store the record coherently, then select the input route and play the samples into the comparator in time order. The latch hypothesis then says the physical comparator's first flag during playback is what selects the source. An intrinsic source process that already acted before playback is insensitive to which route is later selected. Delayed playback requires coherent storage and is part of the proposed experiment.

The two settings have identical branch-conditioned laws for the whole public \(Z\), including any timestamp computed from \(Z\). In an ideal coherent circuit they can also have identical full input-output evolution after the internal work is uncomputed. Even in the objective model below, every instrument operation preserves source path populations and commutes with reading the public stream. Thus the settings still give the same joint distributions of the public stream and a later source path measurement. Deliberately reading the internal flag on separate calibration runs reveals the different timing. In the numerical echo prediction below, the added noise is prepared as a coherent auxiliary and included in the ready-state test.

## First-flag and Born laws

For a receiver of variance \(v\) per unit \(m\), form the log likelihood ratio \(\ell_m=A\,(\text{record})/v\), using \(v=\sigma^2\) in the bypass route and \(v=(1+\rho)\sigma^2\) in the added-noise route. Under either pure branch,
\[
\ell_m\overset{\rm law}=\pm u+\sqrt2\,B_u,\qquad u=\frac{A^2m}{2v}.
\]
Flag the first crossing of either \(+L\) or \(-L\). The two flags use the same confidence criterion. For equal priors the guessed label has error \(1/(1+e^L)\) at continuous crossing on either route. The noisy route reaches that confidence later, because its \(u\) is smaller at equal \(m\).

The proposed objective rule inserts a sharp path projection when the physical comparator first flags, with probabilities given by the path weights conditional on the comparator history. For likelihood \(e^\ell\) and input weight \(p\), the conditional positive weight is \(p e^\ell/(1-p+p e^\ell)\). The flag supplies a time. The exact projection and conditional probability rule are further dynamical assumptions. The flag sign alone does not select the path perfectly. The conditional path weight is a bounded martingale, so the eventual exact projections have the Born weights when the channel is held open. More explicitly, the survival at a given deadline is the same on the two definite inputs, since changing the branch mirrors the likelihood through zero. Completed exact labels at a finite deadline therefore have the Born proportions for any initial mixture or superposition in this nondemolition model.

Write \(S_L(u)\) for the probability that \(\ell\) has not yet crossed. It is identical for either drift sign. In the continuum it is
\[
S_L(u)=\frac{2\cosh(L/2)}{L}
\sum_{n\ge0}\frac{(-1)^n k_n}{k_n^2+1/4}
e^{-(k_n^2+1/4)u},
\qquad k_n=\frac{(2n+1)\pi}{2L}.
\tag{1}
\]
For positive drift, multiply the absorbing heat kernel on \((-L,L)\) from zero by \(e^{x/2-u/4}\) to obtain the drifted density. Integrating its even cosine modes gives (1). At fixed deadline with \(u_0=A^2m/(2\sigma^2)\), the first-event probabilities are \(1-S_L(u_0)\) and \(1-S_L(u_0/(1+\rho))\). For a sampled receiver use the independently measured discrete survival, which can differ from (1) when crossings between samples are missed.

## An all-trial echo with the same inverse in both models

Prepare a protected reference \(R\) and source \(A_{\rm src}\) in \((|++\rangle+|--\rangle)/\sqrt2\) in the path basis. Use \(|0\rangle_E\) for the initial coherent receiver and comparator state, with pure auxiliary preparations included. Let \(U_j\) be the forward controlled operation on the apparatus for branch \(j\), including the chosen routing. Let \(\Pi_{\rm no}\) be the projector onto histories with no flag by the deadline in that route. Because the monitored record observables and the flag predicates commute, the history can be stored coherently to the resolution of the grid. In the objective model, on the surviving, cross-branch part of the state the two marker vectors become \(\Pi_{\rm no}U_j|0\rangle_E\). Histories with a sharp event contribute no cross term. There is no need to determine which histories had an actual event to perform the test.

Apply the inverse of the same controlled apparatus circuit used in that route. Read the signed witness
\[
\mathcal W=\left\langle\frac{X_RX_{A_{\rm src}}-Y_RY_{A_{\rm src}}}{2}
\otimes |0\rangle\langle0|_E\right\rangle .
\tag{2}
\]
The Pauli axes are defined relative to the prepared path basis. Evaluate it across all trials, assigning zero to a failed return to \(|0\rangle_E\) and combining the two phase settings with the indicated signs. A fresh source prepared after the inverse cannot recreate this reference correlation. The return probability alone serves as a separate diagnostic and should not be used as a denominator.

For the coherent model \(\mathcal W=1\). For the objective comparator model, on branch \(j\) the ready-state return amplitude from the no-flag part is \(\langle0|U_j^\dagger\Pi_{\rm no}U_j|0\rangle=S_j\). Multiplying the two cross amplitudes gives \(\mathcal W=S_+S_-\). They coincide in this model, so the two routes predict
\[
\mathcal W_{\rm bypass}=S_L(u_0)^2,\qquad
\mathcal W_{\rm added}=S_L\!\left(\frac{u_0}{1+\rho}\right)^2 .
\tag{3}
\]
This is a prediction for the direct inverse and an independently checked ready return. It does not require a different optimal recovery operation for the two hypotheses.

For 99% threshold confidence, \(\rho=1\) and \(u_0=3.80\), the predictions are **0.2434** for bypass and **0.7615** with added noise. The public readout law is identical in the two settings. If an upstream source-only event instead acts before the routing choice, it can lower \(\mathcal W\) in both settings by the same amount. Ordinary recoverable threshold computation gives unity in both ideal settings. When using a classical external seed \(\zeta\), perform the echo conditional on that seed and average \(S_+(\zeta)S_-(\zeta)\). The product of the separately averaged survivals in (3) applies to the coherent ready-state echo and can differ from this classical-seed average.

## A spacelike limitation on immediate source projection

The comparator law can be tested as a local or causally delayed rule. Extending it to instantly project a remote source when the comparator flags would fail a no-signalling test for a concrete receiver. Write \(|e_j\rangle=U_j|0\rangle\) for the forward markers before releasing the comparator record. If every flagged history immediately projects the source and the no-flag map is the one above, the unread source cross coefficient is \(C_r=\langle e_-|\Pi_{{\rm no},r}|e_+\rangle\). No-signalling requires this to be independent of a routing setting \(r\) spacelike to a source phase measurement. In ordinary quantum dynamics applying any trace-preserving operation to the remote marker leaves the source marginal unchanged. [Earlier conditional click and no-event constraint](no-event-filter-and-relativity.md).

For an explicit counterexample take a Gaussian pointer register with real positive branch wavefunctions \(\sqrt{p_\pm(y,w)}\) for the signal and independent noise increments. Ordinary controlled translations of initially real Gaussian wave packets give this implementation on each grid. Their product is the zero-drift Gaussian density times the complete signal overlap \(s=\exp(-u_0/4)\). Thus \(C_r=sS_L^0(u_r)\), where \(S_L^0\) is the survival with no likelihood drift, the same diffusion coefficient and the corresponding routed clock \(u_r\). It is obtained by integrating the absorbing heat kernel,
\[
S_L^0(u)=\frac{2}{L}\sum_{n\ge0}\frac{(-1)^n}{k_n}e^{-k_n^2u}.
\]
For the example above, the source fringe coefficient would be \(0.3128\) or \(0.3725\) depending on the remote routing. This would let one infer the remote setting from many source-only phase measurements. The obstruction applies to an immediate source projection with the specified survivor map. A causal candidate needs a source update confined to the causal future of the flag, or another intervention-level law that preserves the spacelike source marginal. The round-trip echo uses operations inside a common causal future and does not by itself require an instantaneous update.

## Control the apparatus before interpreting the difference

Interleave the two routes on branch-prepared trials to check the full public noise covariance. Check the hidden comparator's survival law separately, and use the same noise samples and identical source-field waveforms in both routes. Test the inverse with a branch-sensitive phase reference and route-matched sham comparator operations to constrain ordinary leakage into a latch, clock, memory or cable. If uncollected branch records multiply the cross block by one common independently calibrated real factor \(b\), (3) is multiplied by \(b\) and the predicted contrast is \(b[S_L(u_0/(1+\rho))^2-S_L(u_0)^2]\). Outcome-dependent or route-dependent leakage can imitate the contrast and needs its own bound. A real electronic comparator that broadcasts its result would be an ordinary source of such leakage. For a rule with a specified propagation delay, hold the source paths fixed through that delay and allow its last possible projected history to reach the source before reversal.

Real-time monitoring followed by interruption and recovery has been demonstrated in superconducting systems. This illustrates component capabilities. It does not test this route-matched objective threshold or the gravitational version. A first circuit experiment can replace the weak gravity signal with a known coherent transduction and calibrate the return witness before attempting coherent capture of a gravitational mode. [Minev et al., monitored jump interruption](https://doi.org/10.1038/s41586-019-1287-z) · [de Lange et al., reversal of measurement-induced dephasing](https://arxiv.org/abs/1311.5472).

The [checker](noise_routing_threshold_echo_check.py) compares the two survival series with independent absorbing diffusion calculations and evaluates the full circuit witness on coherent, comparator-projected and upstream-projected states. These are predictions for an experiment that has yet to be run.
