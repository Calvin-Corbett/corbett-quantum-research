# When does a late readout still need quantum memory in the detector?

A detector can interact with one probe, hold a memory, and then interact with a second probe. For either of two fixed choices of how to read the memory, an early classical record can reproduce the full specified probe experiment. When the choice comes after the first interaction, a single early classical record can fail to reproduce both settings. The failure has an exact threshold that includes missing and noisy detector reports.

## 1. Make the two settings share the same early interaction

Prepare the first probe \(A\) in an equal superposition of two paths. Couple it to a qubit memory \(M\) so the two paths give memory states \(\sqrt{\lambda_+}|0\rangle\pm\sqrt{\lambda_-}|1\rangle\). Their overlap is \(c=\lambda_+-\lambda_-\) with \(\lambda_\pm=(1\pm c)/2\) and \(0\le c<1\). After the interaction, the joint state in the Schmidt bases is

\[
|\Psi\rangle=\sqrt{\lambda_+}|0,0\rangle+\sqrt{\lambda_-}|1,1\rangle.
\]

The \(A\) basis here is the symmetric and antisymmetric superpositions of the original paths. Store \(A\) outside the detector, with no later interaction from \(M\) or its readout controls except the intended classical report used to sort the data. Choose the memory analyzer after this shared first interaction. Prepare a new probe \(B\) in \(|+\rangle\). A controlled \(O_x\), with \(O_x=X\) or \(Z\) on \(M\) and control on \(B\), followed by \(X_B\) readout measures \(O_x\) on \(M\). The two memory Kraus operators are \((I\pm O_x)/2\). This is a physical two-probe readout with no need to access the memory wire in a separate tomography operation. [Quantum memory witnesses](https://doi.org/10.22331/q-2021-04-26-440), [Conditional states and joint measurement](https://arxiv.org/abs/1507.08633).

For a **fixed** \(x\), replace the memory early by its dephased state in the \(O_x\) basis. The controlled interaction acts as identity or \(Z_B\) conditioned on that basis label, so every surviving term after tracing out \(M\) uses only a diagonal block in that basis. The dephasing can therefore be implemented by an early measurement with a retained classical bit, and it gives the same joint \(A,B\) predictions for this fixed setting. It also gives the same predictions after arbitrary local processing of the two probe outputs. This control answers the fixed-setting question. The two controls use different early measurements, and cannot be substituted into the delayed-choice experiment without checking for a common early classical model.

## 2. An exact boundary for one common classical memory

Use two calibrated, unbiased memory effects with conclusive fractions \(\eta_x,\eta_z\) and conditional contrast parameters \(\mu_x,\mu_z\), and log the null result explicitly:

\[
E_{\pm|i}=\tfrac12\eta_i(I\pm\mu_i O_i),\qquad E_{0|i}=(1-\eta_i)I,
\qquad i=x,z.
\]

The calibration describes the effects including input dependence. A single average detection efficiency does not establish that the null effect is scalar. The subnormalized conditional states on the retained \(A\) are \(\sigma_{b|i}=D E_{b|i}^{\mathsf T}D\), with \(D=\operatorname{diag}(\sqrt{\lambda_+},\sqrt{\lambda_-})\). A common classical memory would specify positive subnormalized states \(\tau_\ell\) of \(A\) and ordinary probabilities \(p(b|i,\ell)\) such that \(\sigma_{b|i}=\sum_\ell p(b|i,\ell)\tau_\ell\). The distribution of \(\ell\) and the ensemble of \(A\) must be fixed before \(i\). Inverting and transposing the map with \(D\) turns such a decomposition into a parent joint POVM for the two effects. Conversely a parent POVM defines exactly such a classical model by applying the same map forward. This is the standard steering-equivalent-observables construction specialized to the state prepared by the marker. [Assemblage and compatibility equivalence](https://arxiv.org/abs/1507.08633), [Loss and noise in joint measurement](https://doi.org/10.1103/PhysRevA.109.022215).

Here the required feasibility calculation has a closed form, including unequal efficiencies and contrasts. Set

\[
r=\max(0,\eta_x+\eta_z-1),\qquad d_i=\eta_i(1-\mu_i).
\]

One common classical memory exists exactly when

\[
[r-d_x]_+^2+[r-d_z]_+^2\le r^2,
\qquad [q]_+=\max(q,0).
\]

To see this, symmetrize a possible parent under the independent sign flips of the two effects, using conjugation by the orthogonal Pauli operators. Averaging the real-basis transpose removes any remaining imaginary component. The four elements with two conclusive outcomes then have the form \(aI+s b X+t d Z\) for signs \(s,t=\pm1\). Positivity gives \(a^2\ge b^2+d^2\). Write \(r'=4a\) for their total scalar weight. The response vector contributed by those elements has norm at most \(r'\). The elements with only one conclusive outcome can contribute up to \(\eta_x-r'\) and \(\eta_z-r'\) along the corresponding axes. The least response needed from the doubly conclusive elements thus has components \([r'-d_i]_+\). All required scalar weights are nonnegative exactly when \(\max(0,\eta_x+\eta_z-1)\le r'\le\min(\eta_x,\eta_z)\). The norm condition suffices by choosing those residual responses and saturating only the needed single-axis contributions. For \(r'>0\), the ratio of each needed response to \(r'\) is nondecreasing in \(r'\). The smallest allowed \(r'\) therefore gives the stated criterion. For \(r=0\), a parent can make the detections for the two settings disjoint.

At perfect conditional contrast, the boundary is \(\eta_x+\eta_z=1\). With no losses, the boundary is \(\mu_x^2+\mu_z^2=1\). At common coverage \(\eta\) and conditional contrast \(\mu\), the boundary reads \(\eta(1-\mu)=(2-\sqrt2)(\eta-1/2)\) for \(\eta>1/2\). Lower contrast admits a common classical ensemble. This is consistent with the established two-setting steering threshold. The experiment here uses a physically stored marker and late programmable probe. [Loss-tolerant steering](https://doi.org/10.1103/PhysRevA.92.022354).

## 3. Bound a fraction of runs that already had only a classical memory

Use the maximally marked case \(c=0\), or condition on a successful filter performed **before** the later choice. A filter on \(A\) proportional to \(D^{-1}\) makes the pure state maximally entangled, with success probability \(2\lambda_-=1-c\). All bounds after that filter refer to the heralded trials. For equal measured coverage \(\eta\) and contrast \(\mu\), the largest fraction \(f\) of the observed assemblage that can come from an early classical memory is

\[
f_{\max}=\min\!\left\{1,\ 2(1-\eta)+\frac{2\eta(1-\mu)}{2-\sqrt2}\right\}.
\]

The bound allows the classical and quantum parts to have different detection efficiencies. Twirl the decomposition by the sign flips and by exchange of the two axes. The marginal of each normalized component becomes \(I/2\). With classical coverage \(\eta_C\) and contrast \(\mu_C\), the same compatibility boundary requires \(\eta_C(1-\mu_C)\ge(2-\sqrt2)[\eta_C-1/2]_+\). Since the remaining component cannot have coverage above one, \(f\eta_C\ge f-(1-\eta)\). The measured loss of signed correlation \(\eta(1-\mu)\) is at least the classical contribution, giving the upper bound. For \(0<f_{\max}<1\), take the remaining component to have full coverage and perfect contrast. Set \(\eta_C=1-(1-\eta)/f_{\max}\) and put its contrast at the compatibility boundary. This attains the bound. When it is one, the compatible parent already supplies the whole channel.

For instance, 80% coverage and 95% contrast in this symmetric model allow at most 53.66% classical-memory trials, including arbitrary differences in the conclusive rates of the two components. A published optical steering experiment reported 61.69% average efficiency and 96.01% average visibility for two settings. Inserting those values as symmetric parameters of the model gives an illustrative bound near 85%. The published experiment used separate optical measurements and calibrated analyzer imperfections. The substitution is a scale comparison, with no claim to have reconstructed its full assemblage or measured a temporal memory fraction. [Two-setting photon steering experiment](https://doi.org/10.1038/ncomms1628).

## 4. Apply the memory test to a proposed sharp choice

For an especially direct test use orthogonal path marks \(|m_0\rangle=|0\rangle\) and \(|m_1\rangle=|1\rangle\). In the physical path basis of \(A\) the state is then \(|\Phi^+\rangle\). A proposed complete path projection on a fraction \(q\) of runs, after writing the marker and before choosing the second readout, leaves the \(Z\) correlation at one and reduces the \(X\) correlation to \(1-q\). At equal coverage \(\eta>1/2\) and otherwise ideal readout, the two late contexts require quantum memory exactly when \(q<2-1/\eta\). At 80% coverage this is \(q<0.75\). An early collapse that leaves a quantum system elsewhere holding the path coherence needs a different model. After the initial coupling, the first probe must remain isolated from any detector feedback. The phase reduction can also come from ordinary dephasing, so matching it does not identify a projection event.

The delayed choice is the operative control. Each fixed context permits an early measured bit, and a test across the two contexts bounds whether a common classical bit or a complete path selection could have replaced the memory in advance. The [previous schedule test](selection-schedule-interventions.md) compared records when the accessible clock selected only an unread operation. Here the jointly accessible conditional probe states give a test of the kind of memory that must survive. This supplies a physical way to exclude a premature irreversible choice under calibrated conditions and does not supply the cause of a single final result. The probe circuit and its fraction estimates are prospective.

Run the [checker](delayed_memory_axes_check.py) with Python, NumPy, CVXPY and Clarabel. It simulates the controlled probe, confirms the exact fixed-setting classical controls and compares the closed-form boundaries and classical fractions against semidefinite optimizations.
