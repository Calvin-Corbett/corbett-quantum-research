# Can a warm gravity meter give an exact label if both noise records are available?

17 December 2026 · [Static-force eraser](static-force-optimal-eraser.md) · [Thermal reference with a vacuum loss input](thermal-reference-record.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

Keeping a reference for a warm detector's initial state is insufficient when the detector also mixes with a separate warm bath. Keeping a particular coherent combination of the two references can restore an exact label, even if part of that combined reference is lost into vacuum. The label comes from a decoded vacuum mode carrying the force signal. A slightly wrong choice of reference yields ordinary false counts. This gives a controlled way to change whether exact records are available while leaving the force pulse fixed.

## Include both thermal inputs

Use a one-mode thermal attenuator as a model of meter preparation and damping before a short calibrated force pulse. Let \(A,E\) be the meter and its effective bath input. Their occupations are \(n,m>0\), and their separate purifying modes are \(I,J\). Before attenuation each pair is a two-mode squeezed vacuum. For instance \(A=\sqrt{n+1}\,a+\sqrt n\,i^\dagger\) and \(I=\sqrt{n+1}\,i+\sqrt n\,a^\dagger\), where \(a,i\) are independent vacuum modes. Use the analogous definitions with \(m\) and \(e,j\) for \(E,J\). These are deliberately prepared purifications. A warm bath with an unknown history does not supply such a reference automatically.

The retained meter mode is \(A'=\sqrt\eta A+\sqrt{1-\eta}E\) for \(0<\eta<1\). Discard its other output. The held force paths then displace \(A'\) by \(\pm\alpha\). A passive optical network retains one normalized reference \(C=u I+v J\), with real \(u,v\) after phase calibration. Its output is transmitted with efficiency \(f\) through vacuum loss. Earlier work in the repo considers a warm signal and a vacuum loss input. Here the independent thermal bath is also purified. Physical access to its coherent reference is a new resource. [Caruso et al., Gaussian channel dilations](https://arxiv.org/abs/1009.1108).

## Route a reference that tolerates vacuum loss

Choose the reference weights proportional to

\[
\left(\sqrt{\eta(n+1)/n},\sqrt{(1-\eta)(m+1)/m}\right)
\]

and let \(k\) be the inverse norm of this vector. Write \(C_f=\sqrt f\,C+\sqrt{1-f}\,v_0\) for transmission into vacuum \(v_0\). A two-mode squeeze produces the canonical output

\[
d=\frac{C_f-\sqrt f,k,A'^\dagger}{\sqrt{1-fk^2}} .
\]

By construction all coefficients of the vacuum creation operators \(a^\dagger,e^\dagger\) cancel in \(d\). Its centered state is vacuum. The other decoder mode may stay thermal, but a pure marginal factors from it. On the two held paths \(d\) has coherent amplitudes \(\mp\sqrt f\,k\alpha^*/\sqrt{1-fk^2}\). A balanced exact-label receiver that uses only \(d\) can attain

\[
q_d=1-\exp\!left[-\frac{2fk^2|\alpha|^2}{1-fk^2}\right].
\]

This is an achieved fraction. A joint measurement of the remaining mode could improve on it. The two conclusive effects on the held source are \(q_dP_\pm\), so an event law that makes one such mark actual has Born weights on conclusive trials. The purification and decoder supply the exclusive labels. Any additional claim that one label has become irreversible before the inverse operation is a separate dynamical premise. [Clarke et al.](https://arxiv.org/abs/quant-ph/0007063).

## Which reference directions really permit an exact count?

For the two retained modes define \(N=\eta n+(1-\eta)m\), \(M_C=u^2n+v^2m\), and \(\chi=u\sqrt{\eta n(n+1)}+v\sqrt{(1-\eta)m(m+1)}\). The thermal occupations after the reference tap are \(N,fM_C\), and their phase-sensitive correlation is \(\sqrt f\,\chi\). In doubled covariance units, expressing the uncertainty matrix in the circular quadrature basis gives two determinant factors, up to positive constants:

\[
N(1+fM_C)-f|\chi|^2,\qquad (N+1)fM_C-f|\chi|^2.
\]

Cauchy–Schwarz gives \(|\chi|^2\le N(1+M_C)\) and \(|\chi|^2\le(N+1)M_C\). For \(0<f<1\), the first factor is strictly positive. The second can vanish only in the quoted loss-tolerant direction. Any other direction, including either single idler on its own, makes the uncertainty matrix strictly positive. Both symplectic eigenvalues are then strictly above the vacuum value. The displaced states both have full support, so no measurement on the available modes can make a nonzero error-free report. A zero eigenvalue of the uncertainty matrix means a vacuum mode, not a zero-probability event by itself; the force displacement in that mode is also needed. For \(f=1\) there is another permitted direction, proportional to \((\sqrt{\eta n/(n+1)},\sqrt{(1-\eta)m/(m+1)})\), which cancels creation terms in a meter-led mode instead. The two directions coincide for \(n=m\). [Rudolph, Spekkens and Turner](https://arxiv.org/abs/quant-ph/0303071) · [Weedbrook et al., Gaussian states](https://arxiv.org/abs/1110.3234).

## Separate slight misrouting from a real event

Keep the calibrated loss-tolerant decoder fixed. If the passive reference vector \(w=(u,v)\) is routed as \(\widetilde w\) instead, the same decoded mode has thermal occupation

\[
N_d=\frac{f[n|\widetilde u-u|^2+m|\widetilde v-v|^2]}{1-fk^2}.
\]

This follows by squaring the residual vacuum creation coefficients. A one-sided count with the wrong branch displaced to zero then has false-click probability \(N_d/(1+N_d)\). An arbitrarily small but nonzero generic angular error removes the exact guarantee while changing ordinary probabilities continuously. In a calculated example with \(n=1\), \(m=4\), \(\eta=f=0.6\), and \(|\alpha|=0.45\), the decoded exact fraction is **19.82%**. A rotation of the reference network by **0.05 rad** gives **0.702%** false clicks in the nulled test with the same decoder.

For a protected-reference comparison, prepare all thermal loss before the force pulse. In one arm read the decoded register. In the other arm undo its coherent write, undo the decoder and reverse the force displacement. In ordinary quantum dynamics the source returns exactly in this ideal ordering, for either routing, since the branch-dependent unitary and its inverse cancel on any initial meter state. A rule that makes the exact mark actual in the correctly routed arm instead gives all-trial Bell fidelity at most **90.09%** with the stated \(q_d\). This is a test of a projection at the mark. A putative irreversible process upstream of the reference switch would need its own prediction. In a sustained static-force experiment with simultaneous damping, the [meter leakage](static-force-optimal-eraser.md) remains an independent ordinary effect.

Calibrate both thermal inputs, their purifying correlations, the reference mixer and vacuum tap. Inject known reference misrouting and a known source projection in separate controls. The displaced meter and reference preparation can first be implemented with engineered forces; the gravitational force and access to a real bath purification remain unmeasured assumptions for the direct proposal. The [checker](thermal_bath_reference_routing_check.py) verifies the noise cancellation, support changes, and false-click and reversal predictions. [Saved check output](results/thermal-bath-reference-routing.txt).
