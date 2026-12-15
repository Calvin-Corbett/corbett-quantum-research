# Can a perfectly readable count be the physical collapse trigger?

15 December 2026 · [Two-count receiver](difference-mode-temporal-mark.md) · [Detector clock and protected reversal](noise-routing-threshold-echo.md) · [Gravity-record erasure test](gravity-record-erasure-test.md)

A rule that fires precisely when the actual photon counts exclude the other path has a discontinuity. An arbitrarily small rotation of two output modes makes every finite count record possible on both paths. The raw detector can still be almost perfectly reliable, but the proposed collapse rate drops to zero. This excludes that trigger as a description of finite-time dynamics that vary continuously with the rotation. It also gives a protected-reference test for the discontinuous rule itself.

## Rotate only the light already emitted by the detector

Use the [two-count receiver](difference-mode-temporal-mark.md). The first channel, \(D\), can register a phase switch inside the middle window. Conditional on the switch history and either source path, the two sign modes after the existing interferometer have amplitudes \((\sqrt{L},0)\) or \((0,-\sqrt L)\), where \(L=2M\) and the same unknown common phase multiplies both entries. Use ideal counters. The setup can delay these outgoing sign modes in coherent memory and choose a passive rotation by \(\theta\) after the source interaction. The \(D\) count, source coupling, total sign intensity, and pulse duration are unchanged. Route the sign modes into matched temporal envelopes if count times are also available.

Write \(c=\cos\theta\), \(s=\sin\theta\). The recorded counts \((n_1,n_2)\) have independent Poisson means \(L(c^2,s^2)\) for the positive path and \(L(s^2,c^2)\) for the negative path. Conditional on \(D\) clicking, the likelihood ratio is
\[
\frac{\Pr(n_1,n_2\mid +,D)}{\Pr(n_1,n_2\mid -,D)}
=\left(\frac{c^2}{s^2}\right)^{n_1-n_2}
\qquad (0<\theta\le \pi/4).
\]
The first click has identical statistics on the two paths. Conditional on the common history the sign means have no remaining dependence on it, so the likelihood formula holds after averaging over switch histories. In each rotated mode ideal resolved count times drawn from the shared envelope add no sign information beyond the count. At \(\theta=\pi/4\) all the counts are path-blind. For every interior angle each pair of finite counts has positive probability on both paths. Any report computed only from these classical histories, even using additional independent randomization, has zero error only if it has zero acceptance. A coherent receiver could undo the rotation before counting. That would change which records physically exist, and the result here is about a law triggered by the actual raw counts.

The path overlap of the two full detector states before count records are discarded is unchanged by the rotation, as is the ordinary source dephasing from tracing out the receiver. With the sign photons stored, an objective process that already acted on the source before the rotation has no opportunity to depend on the later choice. These controls distinguish a downstream readout hypothesis from an intrinsic upstream one. Detector-dependent trajectories and controlled erasure have been studied previously. Here the question is whether the strict count-support rule in this specific receiver could be a continuous physical law. [Wiseman and Gambetta, detector-dependent jumps](https://doi.org/10.1103/PhysRevLett.108.220402) · [Ma et al., experimental quantum erasure](https://doi.org/10.1073/pnas.1213201110).

## Obstruction for a continuous law

Consider a fixed observation time at the end of a pulse and one register with a fixed event flag. Suppose the probability of this flag is continuous in \(\theta\). This is implied by trace-norm continuity of the output states on the source, apparatus and flag for the same initial state. For example a bounded finite-dimensional time-local generator with a continuous coupling satisfies this premise on a fixed finite interval. If \(\Phi_\theta\) is its channel and \(\mathcal L_\theta(t)\) is its generator on those registers, variation of constants and trace-preserving channel contraction give
\[
\|\Phi_\theta-\Phi_0\|_\diamond
\le \int_0^T\|\mathcal L_\theta(t)-\mathcal L_0(t)\|_\diamond\,dt .
\]
The event flag is read the same way at every setting. If an event is forbidden whenever the available count can occur on both paths, its probability is zero for every \(\theta>0\) in the sweep. By continuity it must also be zero at \(\theta=0\). The literal rule instead accepts at \(\theta=0\) with positive probability \(Q=Q_D(1-e^{-L})\). Thus a continuous finite-time law with a positive trigger rate must use some input beyond strict exclusivity of these records. Taking an infinite observation limit first, using a genuinely singular response, or positing an additional physical variable changes the premises.

The claim concerns whether an objective event is physically allowed to occur in finite time. A classical decision rule is free to declare nearly all records unusable when a dark port is misaligned. Electronic dark counts or random background remove exact exclusivity even at nominal alignment if they put positive probability on every count. A physical exact-support model must explain which environmental degrees of freedom it consults, or specify a singular idealization.

## A reproducible echo comparison

Keep the switch register coherent and return it to its initial state together with the optical modes and all other registers as in the [direct protected-reference witness](noise-routing-threshold-echo.md). Use a common ready-state test after reversing the setting-dependent circuit and retain all trials. One explicit candidate dynamics at the fixed pulse deadline uses the Kraus operators \(I\otimes(I-F)\), \(P_+\otimes F\) and \(P_-\otimes F\). Here \(P_\pm\) project the source paths and \(F\) projects the specified trigger on the coherent count registers. These orthogonal projectors form a complete instrument. Its interpretation as one actual event, and the physical action of the source projection, are postulates. If repeated on the same nondemolition source, the branch-symmetric trigger weight \(q\) gives probability \(1-(1-q)^m\) of a first event within \(m\) independent pulses. Positive \(q\) gives eventual Born-distributed sharp events. On accepted histories a candidate physical event register can carry the projected path. The optical port is a separate record whose agreement with that path can be calibrated.

The ideal return-weighted interference witness is \(1\) in ordinary unitary evolution. It is \((1-q)^2\) for this objective instrument. Only the no-event sector contributes cross-path coherence, and its amplitude to return to the ready state equals \(1-q\) on each path. With a classically fixed switch time per trial the same statement uses the per-setting \(q\) and averages the squared survivals. Predictions for the coherent switch preparation are:

| Candidate | Aligned \(\theta=0\) | Any small positive \(\theta\) |
|---|---|---|
| Complete coherent evolution | \(1\) | \(1\) |
| Exact raw-count trigger and sharp path projection | \((1-Q)^2\) | \(1\) |
| Sharp path projection on \(D\) alone | \((1-Q_D)^2\) | \((1-Q_D)^2\) |
| Sharp path projection on \(D\) and one occupied sign port at the deadline | \((1-Q)^2\) | \((1-q_{\rm one}(\theta))^2\) |

The last row is a smooth comparison. It uses either sign port if exactly one port has any count, including one or more photons. With either definite path, the correct and wrong sign-only probabilities conditional on \(D\) are
\[
a=e^{-Ls^2}(1-e^{-Lc^2}),\qquad b=e^{-Lc^2}(1-e^{-Ls^2}).
\]
Thus \(q_{\rm one}=Q_D(a+b)\) and the raw accepted label error with equal priors is \(b/(a+b)\). The sharp projection in that comparison obeys the Born rule because the trigger is equally probable on both branches. Its definite branch must come from the additional source projection. The raw sign label itself can be wrong. Presenting that noisy label as the event would change the probabilities for unbalanced inputs. For \(\theta\to0\) the error is \(L\theta^2/(e^L-1)+O(\theta^4)\) and \(q_{\rm one}\to Q\).

For the same \(\mu=R=1/4\), \(\delta=\pi/4\) example as the two-count receiver, take a uniform switch over the three windows. Here \(Q_D=0.01338318736\), \(L=0.5\) and \(Q=0.00526587390\). A \(1\) mrad rotation gives an accepted sign error of about \(7.7\times10^{-7}\) in the one-occupied-port protocol. Despite the tiny change in ordinary count accuracy, the strict exact-trigger model predicts a change from \(0.989496\) to \(1\) in returned interference. The smooth one-occupied-port rule remains near \(0.989496\), and projection on the switch count alone gives about \(0.973413\) in both settings. The strict model's jump in this bounded witness also violates continuity of the tested physical channel, even if a putative objective event flag is hidden. The matched inverse varies continuously in the same rotation.

## What to check experimentally

Interleave rotation settings after the writing interaction and keep the inverse matched to each setting. Use branch-prepared pulses to measure port leakage, total count statistics and \(D\) acceptance. Use bypass trials with the same routing to bound phase drift and ordinary record leakage, and test the branch phase against the protected reference. A model that requires mathematical zero leakage cannot establish that setting from a finite number of calibration trials. To claim sensitivity to the discontinuous model, specify which physical symmetry or idealization gives its aligned prediction. The readout comparison can be tested optically. Applying it to gravity requires coherent access to the relevant radiative modes and independent limits on uncollected records. The existing erasure experiments demonstrate basis-sensitive marker readout. The optical echo here and its gravitational counterpart remain proposed experiments. [Ma et al., experimental quantum erasure](https://doi.org/10.1073/pnas.1213201110).

The [checker](exact_record_trigger_stability_check.py) uses a truncated Fock basis and explicit no-event projectors to verify the count distributions, invariance of the optical overlap, Born acceptance and echo predictions.
