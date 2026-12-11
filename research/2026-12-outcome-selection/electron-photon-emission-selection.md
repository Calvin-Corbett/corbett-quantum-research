# Did emitting a photon irreversibly select the electron's path?

Henke, Jeng, Sivis and Ropers measured a free electron that generated a photon while passing a nanostructure in a two-path interferometer. The photon polarization carried information about the electron's path, yet the accepted electron–photon pairs retained path coherence. Reanalyzing the archived joint tomography gives two different bounds on an extra irreversible path declaration at emission. A declaration with a fixed probability, of the kind supplied by the [calibrated independent-trigger clock](independent-trigger-law.md), is limited to **4.23%** of accepted pairs at the reconstructed mean state. Without that fixed-probability premise, the largest path-sharp subensemble compatible with the same state is **45.66%**. A click in any photon polarization analyzer could indicate the electron's left path with at most **85.91%** confidence at that point estimate. This tests sharp path projection at radiation release and tells us how much path information is available to the photon detector. [Published experiment](https://doi.org/10.1038/s41567-026-03508-9). [Archived data, CC BY 4.0](https://doi.org/10.5281/zenodo.22145272).

## 1. What the timed coincidences resolve

The split electron beam passes opposite sides of a nanostructure. Its emitted photon has path-dependent polarization. The experiment filters electrons by energy loss, discriminates photon polarization with wave plates and two detectors, and forms electron–photon coincidences. The outgoing electron beams are recombined for the path-coherence measurement. The authors reconstructed the joint state in electron path and photon polarization using this interference data and single-path polarization calibrations. Their reported Bell fidelity for the as-prepared state is \(0.543(0.008)\). [Methods and Figs. 2–4](https://doi.org/10.1038/s41567-026-03508-9).

Write the pre-analyzer state in electron path blocks,
\[
\rho=\begin{pmatrix}A&C\\ C^\dagger&B\end{pmatrix}.
\]
Each block is \(2\times2\) in photon polarization. The path-sharp map is \(\Delta(\rho)=\operatorname{diag}(A,B)\). An early declaration means that a process at emission projects the full physical state onto exactly one electron path and removes amplitudes in the other. We assume that subsequent evolution through the loss selection and up to the calibrated electron analyzer preserves the two path subspaces, allowing local changes into the two calibrated analyzer inputs. Post-emission path mixing that could re-create coherence before those inputs is a different model. The path-preserving premise allows quantum changes of the photon, losses or external modes. The final recombination is the measurement of \(C\). A definite trajectory that leaves the other amplitude available does not make a \(\Delta\) contribution.

The bounds apply to the reconstructed accepted pair ensemble, with the experiment's polarization, energy and coincidence selection and background correction. They do not bound the declaration rate on lost pairs or on trials where no photon was retained. There is no claim about the ordering of the two final public detector clicks within a coincidence bin.

## 2. A calibrated clock with a fixed probability of declaring a path

A fixed-probability sharp declaration at emission, averaged over its path label, is the channel
\[
\mathcal D_p(X)=(1-p)X+p\Delta(X).
\]
The [independent trigger model](independent-trigger-law.md) predicts this form by a checkpoint if the total integrated hazard \(H\) is the same across incoming path weights, the event applies an irreversible sharp projection, and \(p=1-e^{-H}\). Any subsequent path-preserving quantum acceptance map commutes with \(\Delta\), including if its trace depends on the path. Its accepted trace is the same before and after application of \(\mathcal D_p\), because only the diagonal blocks contribute. Thus after normalization the accepted state has the form \(\rho=\mathcal D_p(\rho_*)\) for a positive latent state \(\rho_*\) with the same blocks \(A,B\), and with cross block \(C/(1-p)\).

For positive definite \(A,B\), conjugate this block matrix by \(\operatorname{diag}(A^{-1/2},B^{-1/2})\). A block matrix with identity diagonal blocks and cross block \(K\) is positive semidefinite exactly when \(\|K\|_\infty\le1\), by the Schur complement. For singular blocks the same statement applies on their supports. Therefore the exact largest \(p\) in this model is
\[
p_{\max}=1-\big\|A^{-1/2}CB^{-1/2}\big\|_\infty .
\]
The inequality is sufficient too, since it supplies a positive \(\rho_*\). It tests whether the required coherence *before* a candidate trigger is physically possible, even if the ideal coherent emission state is unknown. The largest singular value for the archived mean state is \(0.95769437\). This gives \(p_{\max}=0.04230563\), or \(H\le0.04323\) at the point estimate. The cumulative probability can change with input, emitted frequency, or detector module under another law. Such correlations need the more general test below unless they preserve the stated block channel.

## 3. An arbitrary subensemble in which a path was declared

Without the fixed \(p\) premise, suppose an arbitrary positive part of the retained ensemble has become path-sharp. Its matrix \(D=\operatorname{diag}(D_L,D_R)\) has positive blocks, and \(D\preceq\rho\) since the rest of the ensemble is also positive. The exact largest compatible fraction is
\[
f_{\max}(\rho)=\max_{\substack{D_L,D_R\succeq0\\
                         \operatorname{diag}(D_L,D_R)\preceq\rho}}
     \operatorname{tr}(D_L)+\operatorname{tr}(D_R).
\]
This fraction imposes no independence, equal path odds or common timing. For any feasible \(D\), the remaining state has the same cross block \(C\). Its trace is at least \(2\|C\|_1\), seen by testing it against the Hermitian unit-norm matrix with off-diagonal block the polar unitary of \(C\) and zero diagonal. It follows that \(f_{\max}\le1-2\|C\|_1\). Using the full matrix instead of only \(C\) improves the bound.

A dual witness \(Y\succeq0\) with both diagonal blocks at least the identity gives \(f_{\max}\le\operatorname{tr}(Y\rho)\). Numerically optimizing the primal and dual and shifting them to satisfy their eigenvalue constraints brackets the mean-state optimum in \([0.456648269,0.456648377]\). The simpler cross-block bound is \(0.46933851\). This decomposition test permits a branch-dependent trigger and arbitrary variation in the photon state on declared runs. It does not identify any such subensemble in the data.

## 4. What a photon polarization click can reveal

Let \(E\) be any nonzero positive polarization measurement effect for one photon result with nonzero probability. With \(S=A+B\), the posterior probability of the left electron path under a path measurement is
\[
P(L\mid E)=\frac{\operatorname{tr}(EA)}{\operatorname{tr}(ES)} .
\]
This lies between the smallest and largest eigenvalues of \(S^{-1/2} A S^{-1/2}\), because the numerator is the expectation of that matrix in the positive weight \(S^{1/2}ES^{1/2}\). Each endpoint can be reached by choosing a suitable rank-one effect. The largest right probability is one minus the left minimum. At the reconstructed mean state, the two maxima are \(0.85913449\) for left and \(0.70253546\) for right. Both \(A\) and \(B\) are full rank. Even postselecting a single polarization outcome cannot unambiguously determine the path from this two-dimensional photon state. Extra degrees of freedom beyond the accepted polarization model need a separate measurement.

In this apparatus the photon emission generated a path-dependent marker and the subsequent choice of photon analyzer determines how much of that path information its record reveals. The rejected universal rule would make radiation release itself pick one electron path and destroy the other amplitude, irrespective of the analyzer. The results preserve a narrower role for the first emission event and constrain an added early projection law. The public click probabilities and this tomography still leave open what physical mechanism makes the final individual outcomes actual.

## 5. Reproduction and posterior uncertainty

The checker reads the authors' Fig. 4 posterior mean without applying their hypothetical perfect-source coherence correction. It also reads the same first Bayesian chain used in the authors' Fig. 4 and supplementary coherence analysis, discards the first 100,000 draws, and uses the remaining 900,000 draws. It applies the archived photon basis rotation, checks the reconstructed mean and the partial-transpose eigenvalues against the archive, and reports percentiles. For the general sharp fraction the posterior calculation uses the smaller of the trace-norm bound and the feasible dual witness from the mean-state optimization, each valid for every posterior draw. It gives a conservative upper bound without re-solving the semidefinite program for each state. Quantiles characterize bounds computed from the authors' tomography posterior, rather than a posterior for the actual physical fraction or a frequentist confidence interval.

| Bound or attainable confidence | Mean-state value | Posterior 5th percentile | Median | 95th percentile |
|---|---:|---:|---:|---:|
| Fixed-probability sharp projection ceiling | 4.2306% | 0.0120% | 2.2263% | 9.9618% |
| Arbitrary sharp subensemble, upper bound | 45.6648% | 43.2789% | 45.5506% | 47.8563% |
| Maximum left confidence from photon polarization | 85.9134% | 82.9076% | 86.0836% | 88.8816% |
| Maximum right confidence from photon polarization | 70.2535% | 66.9276% | 70.4007% | 73.7053% |

The rotated mean reproduced the published state to a maximum matrix-entry discrepancy of \(2.3\times10^{-8}\) and gave Bell fidelity \(0.543203493\). The distribution of a nonlinear upper bound generally differs from the bound evaluated on the posterior mean. Under the authors' state model at least 95% of the draws put the common-clock bound below 9.962%.

Download the archive from the linked [Zenodo record](https://doi.org/10.5281/zenodo.22145272) and run the following with NumPy, SciPy, h5py and CVXPY with CLARABEL. The checker verifies the archive hash and uses temporary storage for the authors' posterior chain. To reuse an extracted chain, pass its MAT file with the optional chain-file argument.

    python electron_photon_emission_selection_check.py Dataset_Henke_Entanglement.zip
