# Can the relay have chosen the phase outcome before the detector is read?

**Result.** A recorded arrival can coexist with a quantum state that has never been irreversibly projected onto either phase label. Two correlation measurements put an upper limit on the fraction of successful returns that could contain an early exact phase selection. The limit is sharp for Pauli noise and still applies with general noise and state-dependent acceptance. For example, a location correlation of \(0.99\) on successful returns caps such early phase selections at \(1\%\) of those returns. A perfect location correlation rules them out in the specified model even if phase coherence has been lost.

## 1. Test for destruction of the alternative before the readout

The [flying relay](flying-relay-repeatable-outcome.md) brings the equal-gap code \(\lvert0_L\rangle=\lvert01\rangle,\ \lvert1_L\rangle=\lvert10\rangle\) together at the receiver before a detector records the logical \(X\) sign. In calibration, prepare \(\lvert\Phi\rangle=(\lvert0\rangle_R\lvert0_L\rangle+\lvert1\rangle_R\lvert1_L\rangle)/\sqrt2\) with an isolated reference \(R\). Run the same transfer and record the same arrival flag as on readout trials. After the proposed selection time, choose to read \(X\) or to reverse the interaction and return the code coherently. On the reverse trials, keep the arrival record and any return success flag. A number check must distinguish total occupation without distinguishing the two rails. The quantum degrees of freedom used for the return must be included in the logical system covered by the early-selection hypothesis. A quantum bypass around the hypothesized event would invalidate that hypothesis as a test of logical collapse.

Let \(\mathcal E\) be the completely positive trace-nonincreasing map for the successful reverse trials, including the flags and any fixed decoding. Let \(J=(I_R\otimes\mathcal E)(\lvert\Phi\rangle\langle\Phi\rvert)\) and \(s=\operatorname{tr}J>0\). Measure
\[
 c_i=\frac{\operatorname{tr}[J(\sigma_i^{\mathsf T}\otimes\sigma_i)]}{s},
 \qquad i\in\{Y,Z\}.
\]
Transposition is in the logical location basis, so the \(Y\) correlator includes a sign change on the reference. To use both correlations for one map, fix acceptance independently of this final choice of correlator. Operationally, record success before choosing the basis for the final correlation measurements, or use a registered setting-independent measurement of success. With \(\lvert\Phi\rangle\) as input, the success rate is the average for the two logical location preparations, even if the individual rates differ.

A specific physical claim is that on some runs, at or before the tested time, the input code is irreversibly projected onto \(X=\pm1\), and that the result may influence subsequent apparatus dynamics. After a rank-one event of that kind, all recovered quantum degrees of freedom can depend on the input only through the weights of those two signs. The early-event part of the successful map then takes the form
\[
 \mathcal B(\rho)=\operatorname{tr}(P^X_+\rho)\tau_+
                 +\operatorname{tr}(P^X_-\rho)\tau_-,
 \qquad \tau_\pm\succeq 0,\qquad \mathcal E-\mathcal B\ {\rm completely\ positive}.
\]
The subnormalized \(\tau_\pm\) include the probabilities of the event and of accepting the later return, separately for the two signs. This is the measure-and-prepare form appropriate to the specified projected alternatives. [Horodecki, Shor and Ruskai](https://arxiv.org/abs/quant-ph/0302031).

## 2. What the surviving correlations exclude

The normalized proportion of successful reverse trials with an early \(X\) event is \(f_X=\operatorname{tr}J_{\mathcal B}/s\). For either \(i=Y\) or \(Z\), \(\mathcal B(\sigma_i)=0\) because both \(X\) eigenstates have zero mean \(\sigma_i\). Thus the contribution to \(c_i\) from the early-event submap is zero. The complementary positive Choi operator has trace \(s(1-f_X)\) and an observable with eigenvalues \(\pm1\) cannot contribute more than that in magnitude. Therefore
\[
 \boxed{f_X\le 1-\max(\lvert c_Y\rvert,\lvert c_Z\rvert).}
\]
Only a \(Z\) calibration is needed for \(f_X\le 1-\lvert c_Z\rvert\). For that calibration one can equivalently prepare the two logical locations equally often and read the returned location. The \(\Phi\) definition gives \(c_Z=1-2e_Z\), with \(e_Z\) the observed changed-location fraction among successful returns, including both preparations. For \(e_Z\le1/2\), \(f_X\le2e_Z\). No condition on \(c_X\) is needed. Exact phase selection would make the returned location blind to the initial location on that subensemble. A flip-free return therefore excludes this selection even if ordinary dephasing has made the signal entirely classical in the location basis.

A position- or mass-triggered hypothesis may instead select logical \(Z\). The test for that event uses \(X,Y\), and pure phase noise with coherence factor \(v\) allows up to \(1-v\) early exact \(Z\) events among successful returns. Under the same noise it allows zero early exact \(X\) events. This separates two physical hypotheses about the record selected by the same apparatus. An early fixed axis \(\boldsymbol n\) tilted from \(Z\) obeys \(f_{\boldsymbol n}(1-\lvert n_z\rvert)\le 1-\lvert c_Z\rvert\). Its two reference states have \(Z\) means \(\pm n_z\), so its part can contribute at most \(f_{\boldsymbol n}\lvert n_z\rvert\) to that correlation.

Loss can hide events in the failed trials. Assigning an early event to every failure gives the upper bound \(1-s\max(\lvert c_Y\rvert,\lvert c_Z\rvert)\) on the fraction across all attempts of the reverse setting. At \(s=0.60\) and \(\lvert c_Z\rvert=0.99\), the two bounds are \(1\%\) of successful returns and \(40.6\%\) of all attempts. These numbers illustrate the calculation. In data, replace the absolute correlation by a valid lower confidence bound from the calibration and include uncertainty in \(s\) for the all-attempts result.

## 3. Tightness and the role of the detector process

For the successful map \(s\sum_{k=I,X,Y,Z}p_k\,\sigma_k\rho\sigma_k\), define \(a=\min(p_I,p_X)\) and \(b=\min(p_Y,p_Z)\). The map
\[
 \mathcal B=2s\,a\,\Delta_X+2s\,b\,\mathcal Y\circ\Delta_X,\qquad
 \Delta_X(\rho)=\sum_{\epsilon=\pm}P^X_\epsilon\rho P^X_\epsilon,\quad
 \mathcal Y(\rho)=Y\rho Y
\]
has the required early-event form. Its four Pauli weights divided by \(s\) are \((a,a,b,b)\). Subtract them from \((p_I,p_X,p_Y,p_Z)\) to get a valid positive remainder. Here \(c_Y=(p_I-p_X)+(p_Y-p_Z)\), \(c_Z=(p_I-p_X)-(p_Y-p_Z)\), and the maximum of their absolute values is \(\lvert p_I-p_X\rvert+\lvert p_Y-p_Z\rvert\). Thus \(2(a+b)\) attains the bound. This is a fixed-basis constraint. Allowing arbitrary entanglement-breaking submaps gives the different, established Bell-diagonal best separable approximation. [Akhtarshenas and Jafarizadeh](https://arxiv.org/abs/quant-ph/0207161).

The tight decomposition provides a candidate jump instrument and its unavoidable cost in the complementary signal. Within a fixed total-energy code, an actual sharp jump that records the phase is compatible with the free-energy symmetry, but it cannot be moved before a demonstrated flip-free reversal by making the label inaccessible. The experiment tests that substantive dynamical claim. It does not identify which noise term is a physical collapse when several descriptions give the same instrument, nor does it test a hidden configuration that leaves the full quantum state intact. The proposed timing test has not been run here.

Run `python flying_relay_early_selection_check.py` to verify the bound and saturating submaps on an exact rational grid of Pauli channels, including pure phase noise and flagged loss.
