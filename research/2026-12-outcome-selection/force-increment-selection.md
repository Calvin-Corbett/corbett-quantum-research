# Does the force change in a single outcome event?

**Result.** Two opposite force pulses distinguish three mechanisms in a stationary two-path experiment. A force that follows a single projective event gives a fourth-moment signal proportional to the short time between pulses. A force that follows a continuous record with a calibrated information-rate bound gives at most a quadratic signal. A stationary quantum force operator gives exactly zero, even if a separate detector projects the source between the pulses. The competing classical record models can have exactly the same average source interference.

## A force tied to a physical record

Use two fixed mass profiles with a balanced initial path state and label \(\eta=\pm1\). Let \(X_t=\mathbb E[\eta\mid\mathcal F_t]\in[-1,1]\) be the normalized force after the signal reaches a probe. Here \(\mathcal F_t\) is the local physical record and the force values \(\pm1\) are calibrated on settled records. This is the coupling assumed in the [force-clock model](gravitational-force-clock.md). A lab analogue could implement both models with an actual measurement instrument and a classical controller that drives the force from its record using a fixed balanced prior. Extrapolating that calibration to a field that reads the expectation value of an arbitrary realized pure state requires separate physics and encounters the [steering test](gravity-mean-field-first-event.md). Measurement-and-feedback models of semiclassical gravity can also contain noise directly in the force source. [Tilloy and Diósi](https://arxiv.org/abs/1509.08705)

Consider two processes started at \(X_0=0\):

- **Projective event.** A clock with constant rate \(\Gamma\) triggers a path projection, and the force switches from zero to the recorded label. Hence \(X_t=\eta\,\mathbf1_{\{\tau\le t\}}\), with balanced marks and \(\Pr(\tau>t)=e^{-\Gamma t}\). Only surviving runs contribute to the reference coherence.
- **Continuous record.** A local readout has increments \(dR=\eta\sqrt{2\Gamma}\,dt+dW\) in the two fixed eigenstate calibrations. The likelihood ratio gives \(X_t=\tanh(\sqrt{2\Gamma}R_t)\). Under the mixed path law the innovation is Brownian, and \(dX_t=\sqrt{2\Gamma}(1-X_t^2)dW^{\rm inn}_t\). For phase-aligned, perfectly efficient measurement the retained coherence is \(\mathbb E\sqrt{1-X_t^2}=e^{-\Gamma t}\). To see this, set \(a=2\Gamma t\). The law of \(\sqrt{2\Gamma}R_t\) is a centered Gaussian of variance \(a\) multiplied by \(e^{-a/2}\cosh x\). The factor \(\cosh x\) cancels in the integral for the coherence. [Jacobs and Steck](https://arxiv.org/abs/quant-ph/0611067)

Both instruments preserve the path populations and have the same unconditioned dephasing on a stationary source. The force comparison presumes that the probes have calibrated backaction and do not change the record law in the experiment.

## Opposite pulses and a finite-time bound

Prepare four independent phase probes in \(\lvert+\rangle\). Each probe receives the same pair of pulses with opposite signs and matched nonnegative normalized envelopes \(g(s)\), where \(0\le s\le w\). The second pulse starts \(h\) after the first. With compensated propagation delay, the rotation angle of each probe is \(\theta D_{t,h,w}\), where
\[
D_{t,h,w}=\int_0^w g(s)\bigl(X_{t+h+s}-X_{t+s}\bigr)\,ds .
\]
The point-pulse convention is \(D_{t,h,0}=X_{t+h}-X_t\). Reading \(Y\) on each probe gives mean \(\sin(\theta D_{t,h,w})\) conditional on the force history. Products of two or four readings give \(M_k=\mathbb E\sin^k(\theta D_{t,h,w})\) for \(k=2,4\). The four probes all sample the *same* force change. There is no small-angle approximation.

For a continuous posterior martingale with \(d[X]_v\le K\,dv\), let \(Y_u=X_{r+u}-X_r\) at a fixed start \(r\). The conditional second moment is bounded by \(Ku\). Itô's formula then gives
\[
\mathbb E[Y_h^4\mid\mathcal F_r]
=6\,\mathbb E\!\left[\int_0^h Y_u^2\,d[X]_{r+u}\mid\mathcal F_r\right]
\le3K^2h^2 .
\]
Jensen's inequality for the matched envelopes gives the same bound for \(\mathbb E D_{t,h,w}^4\), since every paired sample is separated by \(h\). Thus \(M_4\le3\theta^4 K^2h^2\) even with finite windows. For the continuous example \(K=2\Gamma\). More generally this bound is valid for the [conditional dephasing budget](README.md) with rate \(\Gamma\), which bounds the instantaneous posterior bracket by \(2\Gamma(1-X^2)^2\). Measuring the unconditioned loss \(e^{-\Gamma t}\) alone does not establish that conditional budget.

For the projective event and a balanced start, \(M_k(\theta,h,0)=\sin^k\theta(1-e^{-\Gamma h})\) for even \(k\). For \(t=0\), \(w\le h\) and \(0<\theta\le\pi/4\), the finite-width fourth moment obeys
\[
\sin^4\theta\,(e^{-\Gamma w}-e^{-\Gamma h})
\ \le\ M_4(\theta,h,w)\
\le\ \sin^4\theta\,(1-e^{-\Gamma(h+w)}).
\]
An event between pulses gives the full force difference. Inside a rectangular first pulse it gives a fraction \(\tau/w\), and inside the second it gives \((h+w-\tau)/w\). Outside both pulses and their gap it gives zero. Integrating those fractions through the sine response gives the exact rectangular-pulse prediction. The linear-in-\(h\) signal survives when \(w/h\) is held below one and \(h\) is reduced. Power statistics for detecting jumps in discretely observed processes are established. Here the pulses directly measure a finite-angle power of a retarded force difference and yield a finite-\(h\) bound for a calibrated quantum record. [Aït-Sahalia and Jacod](https://arxiv.org/abs/0903.0226)

## Distinguish a completed outcome from a smaller sudden change

At balanced initialization \(X_0=0\), suppose the force has regular infinitesimal characteristics, with continuous variance rate \(a_0\) and jump-rate measure \(\nu_0(dz)\) on \(0<|z|\le1\). For point pulses set \(A_k=\lim_{h\downarrow0}M_k/h\). The small-time generator applied to \(\sin^k(\theta x)\) yields
\[
A_2=\theta^2 a_0+\int\sin^2(\theta z)\nu_0(dz),
\qquad
A_4=\int\sin^4(\theta z)\nu_0(dz).
\]
The first derivatives vanish at \(x=0\), so a finite compensating drift does not contribute. Consequently
\[
A_4\le \sin^2\theta\,A_2 .
\]
For \(A_4>0\), saturation requires \(a_0=0\) and all nonzero jumps to land at \(X=\pm1\). This checks completion in the tested force model because \(|X|=1\) fixes the label given the record. A positive fourth slope alone also allows partial jumps. These derivative claims take the bandwidth limit with the window width negligible relative to the lag. They concern the balanced start and do not determine the jump law at all later states.

## Exact quantum control and phase noise

For an ordinary stationary quantum force put the centered force operator \(Z_S=P_+-P_-\) in the source-probe Hamiltonian. The pair of pulses gives \(U\) and \(U^\dagger\), with \(U=\exp[-i(\theta/2)Z_S\otimes\sum_j Z_j]\). A source-environment evolution preserving both paths, or an actual projection onto either unchanged path, has operators \(K_r\) commuting with \(Z_S\). For each such operator,
\[
U^\dagger(K_r\otimes I)U=K_r\otimes I .
\]
The pulses cancel for every outcome, including unread outcomes. The probes return to their starting states, with \(M_2=M_4=0\). The control relies on fixed force profiles, matched pulse areas, and operations between pulses that preserve those profiles. Source motion, an ordinary physical impulse from a detector, or unequal pulse areas can produce extra phase and require calibration. A positive signal tests an additional force response to the physical record under these controls. A selection law that leaves the stationary operator as the only force still gives zero.

A common extra phase \(B\) can contaminate a four-probe product even with independent sensor shot noise. If a control with zero source sensitivity reproduces the distribution of that extra phase, the signal and observed fourth roots differ by at most \((\mathbb E\sin^4 B)^{1/4}\). This follows from \(|\sin(a+b)|\le|\sin a|+|\sin b|\), the reverse comparison, and the \(L^4\) triangle inequality. The bound allows correlation between \(B\) and the signal provided the control calibrates the marginal distribution of \(B\).

## Numerical scale and scope

At \(\Gamma h=0.025\), \(w/h=0.1\), and \(\theta=\pi/4\), the projective event gives \(M_4=0.0058279015\) and the calibrated continuous bound is \(0.0028537820\). An ideal threshold halfway between them needs about 4.17 million independent runs for a one-sided Hoeffding error bound of 1% under either model. These parameters illustrate a finite gap in an analogue. The available phase for a coherent gravitational source is unverified. The illustrative force scale in the [force-clock model](gravitational-force-clock.md) gives a phase of order \(10^{-10}\) radians in a microsecond, and the small-angle signal in this readout scales as \(\theta^4\). There is no gravitational measurement here.

The [reproduction](force_increment_selection_check.py) checks 320 pulse-window and angle cases, 36 local mark and variance cases, 52 quantum cancellation and Ramsey product cases, and 20 phase-noise controls. The remaining physical question is whether an independent observable field is driven by a record of the path and what interaction generates that record.
