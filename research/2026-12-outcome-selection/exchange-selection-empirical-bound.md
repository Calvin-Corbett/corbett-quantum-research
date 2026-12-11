# Do measured excitation swaps already rule out a first-exchange outcome?

**Result.** Native excitation-exchange tomography already excludes a law in which every completed swap leaves an irreversible record of its direction. A full swap with measured process fidelity \(95.3\%\) limits input-path-destroying events to \(18.6\%\) of balanced one-excitation trials under a linear instrument model. The same fidelity requires at least \(81.4\%\) probability for a swap with no such event in any proposed decomposition. These are bounds from published point estimates. They test a universal exchange trigger, including a trigger that acts before later coherent evolution within the gate.

## 1. Define what would count as a physical outcome

The [signed thermal receiver](thermal-first-exchange.md) gives an exact label if the energy transfer in a collision is read before the input is lost. The physical question is whether that transfer *already* produces a permanent label without that measurement. A pair of resonantly coupled qubits supplies a direct control. Its one-excitation subspace \(L\) has basis \(\lvert A\rangle=\lvert10\rangle,\ \lvert B\rangle=\lvert01\rangle\). An ideal pulse of angle \(\theta\) acts as
\[
U\lvert A\rangle=\cos\theta\lvert A\rangle-i\sin\theta\lvert B\rangle,\qquad
U\lvert B\rangle=\cos\theta\lvert B\rangle-i\sin\theta\lvert A\rangle
\]
up to calibrated local phases. Write \(r=\sin^2\theta\) for the ideal probability of exchanging on a definite input. The half and full pulses have \(r=1/2\) and \(r=1\).

Suppose the observed gate on its input is a preparation-independent trace-preserving quantum channel. Decompose it into completely positive parts for trials with and without an intrinsic event. The event part is assumed to destroy entanglement to an untouched reference initially entangled with the logical input \(L\). For instance, an event that irreversibly records the initial occupied site has this property. In that model the joint reference and gate output is separable on the event runs. Any subsequent evolution within the gate, including a coherent exchange driven after the event, preserves that separability. This is why a reference-based test has more scope than treating final entanglement between the two qubits as proof that no earlier projection occurred. [Choi process fidelity and reference entanglement](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925806)

## 2. Extract a one-excitation bound from full process tomography

Let \(J\) be the trace-one Choi state of the full two-qubit channel. It is obtained by applying the channel to half of a four-dimensional maximally entangled state. Decompose the ideal target vector as \((\lvert\Phi_L\rangle+\lvert\Phi_C\rangle)/\sqrt2\), where \(C\) is the complement of \(L\) on the input-reference side and the two vectors are individually normalized. The reduced Choi blocks each have trace \(1/2\) by trace preservation. Denote by \(F_L,F_C\) the fidelities to their targets after normalizing those blocks. Positivity bounds their cross matrix element by half the geometric mean of the two fidelities, so the measured full process fidelity \(F_4\) obeys
\[
F_4\le\tfrac14(\sqrt{F_L}+\sqrt{F_C})^2\le\tfrac14(1+\sqrt{F_L})^2 .
\]
Thus \(F_L\ge f=[\max(0,2\sqrt{F_4}-1)]^2\). The convention here is overlap with the pure ideal Choi target, with no extra square root.

Let \(q\) be the event probability on the logical Choi input, which equals the equally weighted average probability for the two definite-path calibrations. The target has two equal Schmidt coefficients across the output-reference cut. A separable state has overlap at most \(1/2\) with it. Even allowing the no-event component perfect fidelity, this gives
\[
F_L\le 1-q/2,\qquad q\le\min(1,2(1-f)).
\tag{1}
\]
The bound permits additional records outside the one-excitation sector. If the event is certified to have no support on \(C\), the full Choi state yields the stronger bound
\[
F_4\le \frac q8+\frac{(1+\sqrt{1-q})^2}{4}.
\tag{2}
\]
The first term bounds the contribution of the separable event on \(L\). The second bounds the no-event overlap using the surviving reference-block weights \((1-q)/2\) and \(1/2\). This is tight: take no-event Kraus operator \(U(P_C+\sqrt{1-q}\,P_L)\) and event operators \(\sqrt q\,U\lvert j\rangle\langle j\rvert\) for \(j=A,B\). For high fidelity (2) inverts to \(q\le1-(\sqrt{1+8F_4}-2)^2\). The main bounds below use (1), so excitation leakage or extra channels outside the code need not be assumed absent to use that comparison.

## 3. Test the claim that every completed swap selects

On the logical Choi output define the swap projector \(P_\times\) onto \(\lvert A\rangle_R\lvert B\rangle\) and \(\lvert B\rangle_R\lvert A\rangle\). Its probability is the mean of the measured swaps on two definite inputs. Let \(p_0\) be the contribution to that probability from the no-event subchannel, with denominator all logical input trials. This definition uses preparation and readout probabilities and places no extra trajectory interpretation on the word swap.

The no-event logical Choi state has trace \(1-q\). Its weights inside and outside \(P_\times\) are \(p_0\) and \(1-q-p_0\). The ideal target has the corresponding weights \(r\) and \(1-r\). Cauchy–Schwarz across these two output subspaces gives the joint bound
\[
F_L\le q/2+\left[\sqrt{r\,p_0}+\sqrt{(1-r)(1-q-p_0)}\right]^2 .
\tag{3}
\]
If every completed swap has a qualifying event, \(p_0=0\). For both a half-swap and a full swap (3) then gives \(F_L\le1/2\), or \(F_4\le(1+1/\sqrt2)^2/4\approx0.72855\). The test uses the measured gate's fidelity. It does not equate its actual transfer probability with the ideal value \(r\).

For the full swap (3) and \(q+p_0\le1\) give \(p_0\ge\max(0,2f-1)\). For the half-swap, (3) gives \(f\le1/2+\sqrt{p_0(1-p_0)}\), hence \(p_0\ge1/2-\sqrt{f(1-f)}\) when \(f\ge1/2\). These are forced probabilities for completed swaps in the no-event part of *any* model with the stated reference-breaking event decomposition.

A specific comparison is the exact exchange instrument with the three Kraus operators \(\operatorname{diag}(1,\cos\theta,\cos\theta,1)\), \(-i\sin\theta\lvert A\rangle\langle B\rvert\), and \(-i\sin\theta\lvert B\rangle\langle A\rvert\), in computational input order. It reads the two signed swaps and separates them from silence. Its full process fidelity to the coherent pulse is \(1-r+3r^2/8\), namely \(0.59375\) for the half-swap and \(0.375\) for the full swap. Equation (3) allows a wider class of subsequent dynamics and imperfections than this specific instrument.

## 4. Existing measured native gates

Salathé et al. used the resonant exchange coupling of two transmons through a shared cavity bus. Their physical pulse was characterized by process tomography on 16 input states. Their Appendix D, Fig. 8 of the published paper, reports process fidelities \(0.978\) and \(0.953\) for the half and full exchange. Dewes et al. independently report \(0.900\) for a half-exchange at a capacitive resonance. These are native physical exchange interactions. A swap compiled into unrelated gates would test the resulting operation without necessarily testing the same microscopic proposal. [Salathé et al., Appendix D and Fig. 8](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.5.021027) [Dewes et al., Fig. 4](https://arxiv.org/pdf/1109.6735)

| Gate | Reported \(F_4\) | Lower \(F_L\) | Upper event probability \(q\) | Lower no-event swap probability \(p_0\) |
|---|---:|---:|---:|---:|
| Salathé half-swap | 0.978 | 95.62% | 8.76% | 29.54% |
| Salathé full swap | 0.953 | 90.71% | 18.58% | 81.42% |
| Dewes half-swap | 0.900 | 80.52% | 38.95% | 10.40% |

With the additional support assumption of (2), the first two point limits on \(q\) become \(5.81\%\) and \(12.27\%\). No raw shots or confidence intervals for these converted limits were reconstructed. They use the published tomography and its calibration as reported. The general ceiling \(0.72855\) for compulsory irreversible labeling is well below all three point estimates. Its scope is the native exchange controls. A detector-specific mechanism requiring a dissipative latch, an extra field, or an escaping physical record can avoid this control and needs its own comparison with data. A direct extension is a logical Bell-reference test with the same calibrated exchange on both arms followed, in one setting, by a detector latch. Comparing the logical fidelity before and after that stage locates additional loss in the coupling to the latch.

The [reproduction](exchange_selection_empirical_check.py) checks 216 channel and saturation cases and evaluates the three published process estimates.
