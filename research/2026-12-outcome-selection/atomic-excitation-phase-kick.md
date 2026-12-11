# Does temporary photon absorption select an outcome?

Angulo et al. sent resonant light through cold rubidium and measured the weak phase shift of a second beam. They compared shots with and without a later transmission click. For a narrow pulse, the inferred excitation response was negative even though the atomic excitation number is positive. This rules out reading the weak phase as the average of pre-existing, nonnegative excitation times with an undisturbing calibration. A short phase pulse on the atoms gives a separate test using only transmission counts. [Published experiment](https://doi.org/10.1103/gjfq-k9dv) [Theory](https://arxiv.org/abs/2310.00432).

## Where the candidate outcome would occur

In the single-excitation description, the incoming photon can be stored temporarily as an excited atom and then re-emitted into the same forward mode. The alternative in which the atoms carry no excitation at a given instant can contribute to the very same output. If an environmental process makes a complete, unread record of whether an atom is excited at that instant, it removes the interference between these alternatives. Examples within this hypothesis include a classical record in a material bath or a proposed reduced-state gravitational measurement that resolves the excitation. The record must distinguish excitation sectors at the time being tested. Static noise or the presence of a field alone imposes no such consequence.

Let \(P\) project onto the atomic-excitation sector and \(Q=I-P\) onto its complement. The state \(\rho\) is taken immediately before the probe time \(t\). The effect \(F\) is the eventual transmission event propagated back to that time. They may include extra system modes and inaccessible environments. Define

\[
a=\operatorname{Tr}(F P\rho P),\qquad
b=\operatorname{Tr}(F Q\rho Q),\qquad
c=\operatorname{Re}\operatorname{Tr}(F P\rho Q).
\]

The incoherent contributions \(a,b\) are nonnegative and \(|c|\le\sqrt{ab}\) by the Hilbert–Schmidt Cauchy–Schwarz inequality. A complete unread record retains \(a,b\) and sets \(c=0\) when its other degrees of freedom remain inaccessible to the later readout. With surviving sector coherence \(s\in[0,1]\) relative to the calibrated starting model, the transmission probability and weak excitation mean obey

\[
p_s=a+b+2sc,\qquad p_s w_s=a+sc .
\]

This follows from the real part of \(\operatorname{Tr}(FP\rho_s)\). A negative response requires \(sc<-a\). A genuine complete record at the probed instant gives \(w_s\ge0\) wherever the transmission probability is nonzero. This statement tests a specific instrument. Contextual models or a detector with correlated disturbance need their own constraints. [Anomalous weak values and disturbance](https://doi.org/10.1103/PhysRevLett.113.200401).

## A test that reads only the final photon counter

Apply a local atomic phase pulse \(e^{i\pi P}=Q-P\) at time \(t\). It preserves the excitation probabilities in both sectors and reverses their interference. Write \(p^0_s\) and \(p^\pi_s\) for transmission probabilities without and with this pulse. Then

\[
p^\pi_s-p^0_s=-4sc=4(a-p^0_s w_s).
\]

The transmission difference is therefore at least \(-4p^0_s w_s\) where the excitation response is negative. The identity also holds for a finite Gaussian pointer to \(P\). If its unshifted coordinate has variance \(\sigma^2\) and the excited-sector pointer moves by \(g\), the two pointer states overlap by \(\gamma=e^{-g^2/(8\sigma^2)}\). The cross term in the first moment is \(g\gamma/2\) times the cross term in the probability before pointer overlap. Use \(s\gamma\) in both formulas and \(\mathbb{E}[z\mid F]/g\) in place of \(w_s\). A separate run with the same pointer strength calibrates the finite response. Weak pointer noise alone can spread individual readings to either side of zero. A negative calibrated mean depends on the interference contribution.

For a pulse-time sweep, randomize whether the phase pulse is applied at each time. Use the same input and transmission readout on every trial. The no-kick probability \(p_T\) is constant across those times. In the weak limit, integrating over the same window \(W\) as the reported phase response gives

\[
\frac{1}{4p_T}\int_W [p^\pi(t)-p^0(t)]\,dt
=\frac{1}{p_T}\int_W a(t)\,dt-\tau_T(W)\ge -\tau_T(W).
\]

Thus a negative excitation-time integral predicts a **positive minimum area under the transmission change**. The intervention can be implemented in principle by a short calibrated AC Stark pulse giving the same phase to every state in the probed excitation sector. Verify the phase and its uniformity, extra scattering, and any reshaping of the incoming or outgoing light. Use tagged time bins fine enough to resolve the transient and account for the electronic transfer function in matching the integration window. The kick sweep has yet to be performed.

## Check against the reported experiment

I digitized the seven centers and standard errors in the vector Fig. 3 of the authors' open manuscript. The 36 ns pulse, optical depth 3.1, gives a ratio of about \(-0.82\pm0.31\), matching the published abstract. The 27 ns pulse at optical depth 1.8 gives about \(-1.14\pm0.22\). The authors flag the 27 ns points as more negative than their theory curves. For the central 36 ns result, a matched test in the single-photon regime predicts

\[
\int_W [p^\pi(t)-p^0(t)]\,dt \ \gtrsim \ 3.28\,p_T\,\tau_0(W).
\]

Here \(\tau_0(W)\) is the unconditioned excitation normalization in the same integration window, with the experimental response accounted for. The factor \(3.28\) is four times the magnitude of the published central ratio. The published ratio contributes an uncertainty of about \(1.24\) to this factor. It is a bound for a proposed measurement with matched excitation dynamics, rather than an observed transmission change. The physical input was weakly saturating coherent-state pulses with postselection by a heavily attenuated threshold counter. The authors infer the single-photon response from click-minus-no-click probe traces. The roughly 0.2 counter firing probability is an apparatus setting, so it cannot serve as \(p_T\) in this prediction. A heralded single-photon source or an independently calibrated linear-regime translation is needed. [Open manuscript, Figs. 2–3 and Methods](https://arxiv.org/abs/2409.03680).

## What remains of the noise hypothesis

A fully randomized relative phase and a fully unread projection have the same effect on these two sectors. Archived phase kicks can be undone with their recorded values. An inaccessible orthogonal record gives no such phase correction on the atoms alone. To identify an actual local record, calibrate its output distributions separately for prepared excitation and no excitation, and test phase recovery on a superposition. The transmission sweep checks whether interference survived at the tested time. A phase recovery or a readable branch-dependent signal is needed to distinguish what produced any observed coherence loss.

The sharp uniform coherence bound for a single timed pulse follows by using \(|c|\le\sqrt{ab}\) in the two equations above. For \(w_s=-m<0\),

\[
s\ge\frac{(1+m)a+mb}{(1+2m)\sqrt{ab}}
\ge\sqrt{1-\frac{1}{(1+2m)^2}}.
\]

The last inequality is AM–GM. A rank-one preparation and postselection of matched amplitudes can attain equality for \(0<s<1\). With a branch-independent chance \(q\) of an exact unread record at the tagged instant, the model gives \(s=1-q\) before other sources of coherence loss. The same bound holds on a randomized-time ensemble if the same \(s\) applies and one sums the unnormalized probabilities and pointer moments before taking their ratio. Using the published integrated ratio \(\tau_T/\tau_0\) here would require converting it to the mean excitation fraction over a specified window.

The atomic interaction is a physical candidate that the signed response can test. When the interfering histories survive the interaction, a complete selection of the local excitation has yet to occur at that probed stage. Determining what produces a final detector outcome needs a further observation at the detector.

Run `python atomic_excitation_phase_kick_check.py ARXIV_PDF` with PyMuPDF and NumPy to verify the plot extraction and the finite-pointer calculation.
