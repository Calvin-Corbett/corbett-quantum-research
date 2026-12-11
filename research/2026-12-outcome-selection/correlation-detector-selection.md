# Can local detector clicks choose a result stored in correlations?

**Result.** A detector can produce arbitrarily many amplified local clicks before its readout carries any information about the source outcome. In a phase-encoded detector, a single change to the last readout either completes an exact measurement or lets the source recover its original entanglement while every earlier click stays on record. The two cases use the same local clock calibration. A gravitational or other environmental coupling diagonal in the detector's configuration basis cannot read the encoded source bit, even if the coupling perfectly records the detector configuration itself.

## 1. Write a source bit into a detector that has no local copy of it

Let the source \(S\) and an isolated reference \(R\) start in \((|00\rangle+|11\rangle)_{RS}/\sqrt{2}\). Encode source value \(j\in\{0,1\}\) nondestructively into \(N\ge2\) detector cells as
\[
 |\chi_j\rangle=\frac{|0^N\rangle+(-1)^j|1^N\rangle}{\sqrt2},\qquad
 |\Psi\rangle=\frac{|00\rangle_{RS}|\chi_0\rangle+
                         |11\rangle_{RS}|\chi_1\rangle}{\sqrt2}.
\tag{1}
\]
A prepared detector cat state and a single controlled phase at one cell implement this write. Here “outcome” means the source value \(j\), and a “local click” is a physical readout of one detector cell. Sharing a bit by means of GHZ correlations is established. The proposed test leaves the source entangled with a reference, makes the detector readouts at separate times, and asks whether the earlier amplified records have already selected \(j\). [Hillery, Bužek and Berthiaume on GHZ secret sharing](https://doi.org/10.1103/PhysRevA.59.1829). [Ristè et al. on physical parity measurement](https://arxiv.org/abs/1306.4002).

For any proper subset \(A\), tracing out one cell kills the relative phase term in \(|\chi_j\rangle\langle\chi_j|\), so the reduced detector state is the same for both source values. Consequently any record effect supported on \(A\) has identical conditional probabilities, even if its readout improves over time or is computed from adaptive operations and any number of prior clicks on \(A\). The effect for a complete history may be taken as supported on \(A\) when the full interaction that produced it acts only on \(A\) and apparatus initially independent of the encoded state. The Born posterior for the source value remains its prior throughout that history.

There is a stronger reversibility statement. For each untouched cell \(k\), \(|\chi_1\rangle=Z_k|\chi_0\rangle\). Every interaction on \(A\), including a unitary dilation of an irreversible amplifier with an unread environment, commutes with \(Z_k\). A controlled \(Z_k\) from \(S\) therefore restores the \(RS\) Bell state and decouples it from the detector, the earlier readout records, and the amplifier environment. The detector does not have to be reset. This argument also applies to adaptive histories with different untouched cells if the control can be chosen from the saved history, and if the conditioned total dynamics on each history satisfy the support assumption. It cannot justify recovery from disturbances on the source or from uncontrolled operators that fail to commute with the corrective \(Z_k\).

## 2. Change the last readout and keep the earlier clicks

For locally measured \(X_i\) eigenvalues \(x_i=\pm1\),
\[
 \Pr(\boldsymbol x\mid j)=2^{-N}\left[1+(-1)^j\prod_{i=1}^N x_i\right].
\tag{2}
\]
Every proper subset of signs is uniform, while the full product is exactly \((-1)^j\). One physical implementation uses independent local first-arrival clocks with rates \(\Gamma_i\) and chooses each registered sign projectively at its arrival. The readout instruments at distinct cells commute. The marks have (2), independent of the clock times in this ideal model, and at least one cell is untouched until the last arrival. The probability of having an exact outcome by deadline \(T\) is
\[
 \Pr(\tau_{\rm last}\le T)=\prod_i(1-e^{-\Gamma_i T}).
\tag{3}
\]
This is a laboratory-frame readout schedule. The parity becomes available to any single user only when all required messages can be brought together.

For the control, record \(N-1\) signs in \(X\) as before and choose a \(Z\) readout at the remaining cell \(k\). The full visible sign record is uniform for both source alternatives. Given its \(Z_k\) sign \(z_k\), the two detector branch amplitudes differ only by the known factor \(z_k\). A conditional phase on \(S\) recovers the Bell pair while preserving all \(N\) recorded signs. The matched arms can use the same physical local readout after a choice of one-cell basis rotation, and can calibrate their full waiting laws on both logical input states. In the \(X\) arm every complete history measures the source, and conditional \(RS\) has lost the original entanglement. In the \(Z\) arm every complete history admits the phase recovery. Both arms produce one amplified local bit at each station.

An irreversible selection of \(j\) on a fraction \(p\) before choosing the last basis makes the reference and everything under the experimenter's control separable on those selected trials. A recovery that does not act jointly on \(R\) and the detector cannot create Bell entanglement on that component. On the full tested ensemble the recovered Bell fidelity therefore obeys \(F\le1-p/2\). The limit requires a representative or explicitly weighted retention rule, and the reference requires protection from direct readout and feedback. The control should be interleaved with exact parity calibration, ordinary dephasing calibration, and clock calibration. It tests irreversible source selection during the previously recorded local clicks. It leaves open accounts that preserve the observed coherence and accounts that select only after the full readout can distinguish the source values.

## 3. Replace the ideal clocks by continuously accumulating noisy marks

For an independent, nondemolition \(X_i\) readout, let \(g_{i,+}(r_i),g_{i,-}(r_i)\) denote its calibration densities under fixed local signs \(+,-\). Each \(r_i\) may be a whole trajectory. Put \(m_i=(g_{i,+}+g_{i,-})/2\) and \(u_i=(g_{i,+}-g_{i,-})/(g_{i,+}+g_{i,-})\) on their common support, with the usual one-sided values when only one density is nonzero. Silence of an unused channel is represented by \(u_i=0\). The joint record has density
\[
 p_j(\boldsymbol r)=\prod_i m_i(r_i)
           \left[1+(-1)^j U(\boldsymbol r)\right],
 \qquad U(\boldsymbol r)=\prod_i u_i(r_i).
\tag{4}
\]
Indeed each local effect is \(m_i(I+u_iX_i)\). In their tensor product only the identity and the full product of \(X_i\) have nonzero diagonal matrix elements in (1). For equal source priors, the record implies weights \((1\pm U)/2\). If any one local record is uninformative, the joint posterior is unchanged. A sharp conclusion requires \(|U|=1\), hence perfectly discriminating records at every cell. Thus a finite time with absolute continuity between the two local sign laws cannot finish this measurement exactly.

For ideal recovery with access to the conditional apparatus and no inaccessible branch leakage, the attainable average interference is the root overlap of the two history laws. This follows by conditionally aligning the two normalized detector outputs by a source-controlled unitary, as in the [controlled-basis record test](controlled-basis-record.md). Under \(M(\boldsymbol r)=\prod_i m_i(r_i)\),
\[
 V(T)=\operatorname E_M\sqrt{1-U^2},\qquad
 \frac12\prod_i \operatorname E_{m_i}(u_i^2)
     \le 1-V(T)\le \prod_i\operatorname E_{m_i}(u_i^2).
\tag{5}
\]
The inequalities follow from \(x/2\le 1-\sqrt{1-x}\le x\) for \(0\le x\le1\). For \(dY_i=\mu_i x_i\,dt+dW_i\), with independent standard Wiener noises, \(u_i=\tanh(\mu_iY_i(T))\), and the local expectation is \(\mu_i^2T+O((\mu_i^2T)^2)\) at small strength. For four identical readers and \(\mu_i^2T=0.1\), (5) bounds the ideal visibility loss between \(3.48\times10^{-5}\) and \(6.96\times10^{-5}\). An extra branch-selecting instrument can remove coherence even when the local records leave this little information about the source. Uncontrolled apparatus leakage also lowers measured visibility and needs an independent calibration.

## 4. What a mass record could select in this detector

Suppose the source bit has no direct gravitational signature, and the detector's mass-density interaction is diagonal in the configuration states \(|0^N\rangle,|1^N\rangle\) during the tested hold. In the fixed-configuration approximation the joint evolution has the form
\[
 U_{DE}=\sum_{\boldsymbol b}|\boldsymbol b\rangle\langle\boldsymbol b|_D
                          \otimes U_{\boldsymbol b}.
\tag{6}
\]
The environment marginal is \((U_{0^N}\rho_E U_{0^N}^{\dagger}+U_{1^N}\rho_E U_{1^N}^{\dagger})/2\) for either source value, even for orthogonal records of the two configurations. All the \(Z_k\) commute with (6). During this hold the corrective controlled phase of section 1 can restore the source Bell pair even when the environmental configuration records remain inaccessible. The same result follows for a diagonal instrument or for random phases diagonal in this basis. Such a coupling can erase the phase needed to extract \(j\) with the parity reader. It still cannot turn its own configuration record into a declaration of \(j\). For example, conditioning on an exact \(|0^N\rangle\) or \(|1^N\rangle\) gravity record leaves \(RS\) maximally entangled, with the record determining only a relative phase. This is an encoded-source control for the difference between [gravity dephasing and exact outcome selection](gravity-noise-and-one-outcome.md).

Operators mixing detector configurations, readout of the source itself, or later couplings after converting the parity to an ordinary pointer bit all require separate analysis. A proposed outcome law needs to specify the interaction that acquires the source information. Amplification of records in a basis blind to it supplies no such interaction.

Run [the numerical check](correlation_detector_check.py) with Python, NumPy, and SciPy. It verifies 534 parity, recovery, timing and weak-readout cases.
