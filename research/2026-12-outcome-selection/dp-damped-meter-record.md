# Can a leaking meter create the first exact path record?

18 December 2026 · [White clock and optimal late reversal](dp-white-component-clock.md) · [Late-control record bound](dp-late-control-record-bound.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A damped meter with a vacuum input gives a physical source for the Lorentzian overlap used in the previous calculation. Its internal displacement stores reversible information. Its outgoing field carries a distinct record that can be measured as it arrives. Two displaced counters make the first count an exact path label, with the Born probabilities and a calculable event time. The rate is set by the field that has already escaped. It does not count all interference lost inside the detector as an actual choice.

## Separate the stored displacement from the escaped field

Hold a source in two alternatives \(s=\pm1\), with \(Z|s\rangle=s|s\rangle\). Let \(a\) be a resonant harmonic meter coupled to a vacuum transmission line, with amplitude decay rate \(\Omega>0\). Begin with meter and input in vacuum. In the rotating frame take a calibrated path-dependent drive

\[
H_{\rm int}(t)=i\hbar\lambda\,y(t)\,Z(a^\dagger-a)
\]

with real \(y(t)\) and \(\lambda>0\). This is a quantum nondemolition coupling on the held paths. It can model a driven laboratory detector. The force and the two receiver displacements below need calibrated pumps or phase references. The model does not specify a naturally occurring gravitational drive with this coupling. [Gardiner and Collett, quantum input and output for damped systems](https://doi.org/10.1103/PhysRevA.31.3761).

Let \(\alpha(0)=0\) and \(\dot\alpha=-\Omega\alpha+\lambda y\). At time \(H\), conditional on a path \(s\), the meter is in \(|s\alpha(H)\rangle\) and the past outgoing field is coherent with temporal amplitude \(s\beta(t)\), \(\beta(t)=\sqrt{2\Omega}\alpha(t)\). These coherent states factor between the meter and the already emitted field. Their conditional overlaps show where the lost interference is stored:

\[
D_{\rm stored}=2\alpha(H)^2,\qquad
D_{\rm out}=4\Omega\int_0^H\alpha(t)^2dt,\qquad
D_{\rm all}=D_{\rm stored}+D_{\rm out}.
\tag{1}
\]

For example, differentiating \(D_{\rm all}\) gives \(4\lambda y\alpha\). Inserting the causal solution for \(\alpha\) gives the exact Gaussian phase covariance kernel \((\gamma_c\Omega/2)e^{-\Omega|t-t'|}\), with \(\gamma_c=4\lambda^2/\Omega\). Thus the unread source agrees with the [Lorentzian spectrum](dp-white-component-clock.md) for every real prescribed \(y\) in this model, including histories containing path swaps.

For \(y=1\) up to \(H\), set \(b=1-e^{-\Omega H}\). Then

\[
D_{\rm all}=\gamma_c(H-b/\Omega),\qquad
D_{\rm out}=\gamma_c[H-(b+b^2/2)/\Omega].
\tag{2}
\]

The second exponent equals the optimal late-drive residual of the previous calculation at zero white floor. After time \(H\), a drive on the source and meter can interfere with the stored amplitude. Earlier emitted modes are out of reach of such a drive. The separation into the output and stored mode is a physical input-output realization of that residual.

## Make one actual labeled count in the receiver

Split the outgoing field equally between two counters. In arm \(j=\pm1\) add a coherent displacement \(-j\beta(t)/\sqrt2\). Its amplitude when the path is \(s\) is then \((s-j)\beta(t)/\sqrt2\). Arm \(j\) has ideal vacuum for \(s=j\). A count in that arm eliminates \(j\) and confirms \(-j\). The interaction is the known optical displacement-and-counting measurement for unambiguous discrimination of two coherent states. Here it is applied to the entire real-time output of the meter. [Banaszek, optimal receiver for two coherent states](https://arxiv.org/abs/quant-ph/9901067).

The total count intensity is independent of path, \(h(t)=2|\beta(t)|^2=4\Omega\alpha(t)^2\). It follows that

\[
\Pr(\text{no count by }H)=e^{-D_{\rm out}(H)},\qquad
\Pr(\text{label }s,\text{ first time in }dt)
=p_s h(t)e^{-D_{\rm out}(t)}dt .
\tag{3}
\]

Here the input Born weights \(p_s\) are unchanged on no-count histories. A count operator acts on only one branch. In the quantum measurement description that count leaves a single path and a classical receiver register with the port and time. For a sustained hold the probability of no count tends to zero. The labels have Born proportions even when conditioning on a finite count deadline, since the two paths have the same event-time distribution. These are receiver times, with any channel propagation delay added before record registration.

The protocol is optimal at every deadline \(H\) among balanced exact reports on this output. Its two possible coherent states have overlap \(e^{-D_{\rm out}(H)}\), so the largest balanced exact-report probability is \(1-e^{-D_{\rm out}(H)}\). Equation (3) attains the whole family with one running receiver. In particular the early exact-count probability is \(\gamma_c\Omega^2H^3/3+O(H^4)\). The unread interference loss \(D_{\rm all}\) starts at order \(H^2\). The output must accumulate before a count can make a permanent path record. [Exact reporting at several deadlines](causal-outcome-deadlines.md).

If a fraction \(\eta\) of the escaping field reaches this receiver through path-independent loss, replace \(h\) by \(\eta h\). The unseen fraction can still dephase the source. The exact statement assumes ideal vacuum input, exact nulls and negligible dark counts. Thermal or technical counts in a dark channel make the physical label fallible and must be calibrated on each held path.

## Read the same field in the complementary basis

Entangle the source with the protected reference at preparation. In one arm, do the displaced counting and retain all times and labels. At \(H\) erase the stored meter displacement using a complementary quadrature measurement and the corresponding phase correction on the source. In another arm, keep the emitted field coherent until its measurement basis is chosen. Read the quadrature conjugate to the real displacements of both the captured output and the stored meter. This read gives the same probability distribution on the two paths and a known relative phase. Correcting it gives unit Bell return under full collection. These are different measurements on the same output. [Environment-assisted phase correction](https://arxiv.org/abs/quant-ph/0209025).

With collection efficiency \(\eta\), the phase-read arm leaves fidelity \((1+e^{-(1-\eta)D_{\rm out}})/2\), because the lost modes remain uncorrected. With the stored meter erased in the count arm, the \(e^{-\eta D_{\rm out}}\) no-count fraction has the same lost-mode factor. A count leaves a separable source and reference with \(F=1/2\). The all-trial count-arm return is therefore \((1+e^{-D_{\rm out}})/2\). Both arms use the same source drive up to \(H\). The count record must be copied to a stable classical register for it to stand as a lasting outcome.

At \(\gamma_c/\Omega=1\) and \(\Omega H=1\), the ideal output can report a path in \(15.47\%\) of trials. With \(80\%\) collection it reports in \(12.58\%\) of trials, and the ideal phase arm gives \(F=0.98347\) versus \(F=0.92264\) for the count arm. A candidate that already projected at a rate large enough to explain the full unread loss before the choice of field readout would have \(F\le(1+e^{-D_{\rm all}})/2=0.84610\) even in the phase arm. The recovered entanglement tests whether the displacement itself was already a permanent choice.

An independent white coupling can be modeled by a second outgoing port with conditional amplitude \(s\sqrt{\gamma_w/2}\,y(t)\) and identical counting logic. It contributes the actual count intensity \(\gamma_w y(t)^2\). If only the past output ports are measured, the total write exponent is \(\gamma_w\int_0^H y^2dt+D_{\rm out}\). At a held checkpoint this sits below the [optimal late-control ceiling](dp-white-component-clock.md) for \(\gamma_w>0\). A late drive that cancels stored colored amplitude itself incurs some irreversible white loss in that model.

## What would count as evidence for the physical process

Calibrate the meter transfer function and the recorded vacuum baselines on each prepared path. Measure the two count-time distributions and Bell return with the stored-meter correction, independently injecting known phase shifts and changing the collection efficiency. Select the readout only after the relevant output has left the meter if the apparatus allows it. Account for delay, dark counts, and uncollected or copied environmental records. The [checker](dp_damped_meter_record_check.py) evaluates the oscillator and Gaussian covariance separately, checks the finite-time event law, and calculates the two protected-reference returns. [Numerical output](results/dp-damped-meter-record.txt).

The model accounts for the physical sequence from branch-dependent force to escaping field, then to an exact recorded photon count. It uses the standard quantum measurement instrument for the final photon counter. It therefore gives a concrete detector mechanism and a test of premature selection, while leaving open what makes that final counter outcome actual in a theory of nature. No gravitational oscillator, drive or irreversible event with these properties is measured here.
