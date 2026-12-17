# Can one field measurement erase the warm detector's apparent path choice?

17 December 2026 · [Warm-meter double echo](warm-meter-double-echo.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

After a static-force meter returns to zero, its outgoing field can still reduce the source's coherence. A measurement of the field quadrature conjugate to the force displacement can read the phase needed to undo that loss. This works even when the meter started warm. For incomplete collection, I derive the correct temporal filter and an independent prediction for the remaining loss. A path projection at the detector mark cannot be undone by this field readout.

## Read the phase carried by the outgoing meter field

Use the closed meter trajectory \(\alpha(T)=0\) from the [warm-meter calculation](warm-meter-double-echo.md). Use a real rotating-frame drive, so the two held source paths displace the output field by \(\pm\beta(t)\), with \(\beta(t)=\sqrt\kappa\,\alpha(t)\). The centered field and the final meter are otherwise the same in the two branches. They may be thermally occupied or correlated with discarded degrees of freedom. Any deterministic source phase is calibrated. The relevant field is the ordinary meter output, with no graviton detection assumed.

Let \(P(t)=[b_{\rm out}(t)-b_{\rm out}^\dagger(t)]/(i\sqrt2)\) be the momentum quadrature of the common outgoing field. Its vacuum variance is \(1/2\) per normalized temporal mode. The branch displacements on the field are \(D(\pm\beta)=e^{\mp iX}\), where

\[
X=\int_0^T w(t)P(t)\,dt,\qquad w(t)=\sqrt{2\kappa}\,\alpha(t) .
\]

With the source initially Bell-entangled with an isolated reference, the field operators on the two source paths add opposite phases. Measuring \(P\) changes neither path probability: the displacement is in the other quadrature. For a given \(X\), the joint source/reference state gets the phase \(e^{-2iX}\) in its off-diagonal element. Apply the opposite source phase conditioned on that reading. The initial Bell state returns exactly at full access, even if the outgoing field was mixed. The proof uses the phases of the displacement operators on the measured quadrature eigenstates, so it does not require a purification of the meter's heat. This is a finite-pulse application of conjugate-quadrature measurements with phase feedback. [Szigeti et al.](https://arxiv.org/abs/1401.4493) · [de Lange et al., feedback experiment](https://doi.org/10.1103/PhysRevLett.112.080501).

## Account for collection loss in a warm, nonstationary field

Assume now the meter starts thermal at occupation \(n_0\) and is passively damped into a white thermal bath of occupation \(n_b\). Write \(\nu_j=n_j+1/2\). Input–output evolution maps the initial meter quadrature into the outgoing envelope \(h(t)=\sqrt\kappa e^{-\kappa t/2}\) up to a fixed sign, and maps the otherwise equal-temperature quadrature covariance to itself. The resulting covariance operator of \(P\) on the output window is

\[
C=\nu_b I+(\nu_0-\nu_b)|h\rangle\langle h|,\qquad
H=\langle h,h\rangle=1-e^{-\kappa T}.
\]

Thus the meter's initial thermal fluctuations change a single temporal mode of the otherwise white field. This covariance can be calibrated by the same homodyne receiver on held paths. [Gardiner and Collett](https://doi.org/10.1103/PhysRevA.31.3761).

For a mode-independent efficiency \(\eta\), a vacuum tap gives observed data \(Y=\sqrt\eta P+\sqrt{1-\eta}P_v\). The relevant quadratures commute and have a joint Gaussian distribution. The optimal phase correction from those data uses \(\widehat X=\mathbb E[X\mid Y]\). The conditional variance of \(X\) is independent of the measured value and equals

\[
\operatorname{Var}(X\mid Y)=\langle w,C_{\rm rem}w\rangle,qquad
C_{\rm rem}=C-\eta C[\eta C+(1-\eta)I/2]^{-1}C.
\]

A single shaped temporal read suffices: weigh the homodyne record by \(z=\sqrt\eta[\eta C+(1-\eta)I/2]^{-1}Cw\). The resulting scalar gives the conditional mean. It can be obtained by processing the calibrated record or using the corresponding temporal detection mode. If \(w=w_\parallel+w_\perp\) along and perpendicular to \(h\), let \(r_\eta(\nu)=\nu(1-\eta)/(1-\eta+2\eta\nu)\). Then

\[
\operatorname{Var}(X\mid Y)=
\|w_\perp\|^2r_\eta(\nu_b)+
\|w_\parallel\|^2r_\eta\big(\nu_b+(\nu_0-\nu_b)H\big).
\]

Ordinary recovery gives Bell fidelity \([1+e^{-2\operatorname{Var}(X\mid Y)}]/2\). The Gaussian expression reduces to the previous discarded-field result at \(\eta=0\): \(\|w\|^2=2\kappa J\) and \(\|w_\parallel\|^2=2|a_0|^2/H\) for a closed meter loop. Using a fixed vacuum temporal filter proportional to \(w\) can leave excess phase variance if the thermal mode is only partly aligned with \(w\). It treats both components as if they had the same covariance.

## Compare an actual event at the same detector mark

Keep the same conclusive-label interaction at the mark, undone coherently in the reversal arm. In the read arm the decoder can write a conclusive source label with probability \(q\) and effects \(qP_s\). The label weights follow Born's rule. Suppose instead the source path becomes actual at one of those marks, before the reversal of the register. That fraction is then separable across the protected reference, and any source-side field measurement and phase feedback gives all-trial Bell fidelity at most \(1-q/2\). The assumed projection supplies the choice. A record of the conjugate field quadrature has the same path probabilities and cannot supply an exact source label.

For the [same-sign warm double loop](warm-meter-double-echo.md) with \(n_0=20\), a vacuum bath and the earlier force schedule, ignoring the field gives **53.64%** Bell fidelity. With \(60\%\) collection, the calibrated quadrature filter gives **93.48%**. At the same efficiency, the ordinary filter aligned only to \(w\) gives **92.93%**. Perfect collection gives unity. The candidate acting at every conclusive mark keeps the earlier **50.43%** ceiling at every collection efficiency. These are model predictions with exact control of the final meter displacement.

Use a calibrated detector drive first. Measure the centered quadrature covariance, the vacuum collection efficiency and the force waveform on independent inputs. Interleave trials with a force-off control and different calibrated taps, and inject a known projection at the mark. Do not feed a report of the path into the phase correction. Score all trials and include unobserved output modes or imperfect loop closure in the ordinary model. Real-time dephasing cancellation has been demonstrated in circuit QED. The warm-force experiment with a protected source and its gravity version remain proposals. [de Lange et al.](https://arxiv.org/abs/1311.5472).

The [checker](warm_meter_field_eraser_check.py) compares a discretized physical input–output network and its Gaussian conditional covariance with the analytic filter and its limiting cases. [Saved check output](results/warm-meter-field-eraser.txt).
