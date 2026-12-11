# Can the same quantum gate expose a threshold that fixes a detector outcome?

A detector pointer can move away from its starting point, interact with its surroundings and return. A transient displacement, emission into a surrounding mode, and a sharp outcome are distinct physical events. This note gives a matched experiment that changes the peak displacement while holding the gate and modeled ordinary loss fixed. It also rules out a pair-by-pair threshold rule and constructs a threshold detector with a concrete signal to look for.

## 1. Close the oscillator path and account for what escapes

Let \(Q=Z_A+Z_B\) label the branches of two two-level systems, with eigenvalues \(q=-2,0,2\). Use an oscillator of annihilation operator \(a\), driven in its rotating frame by \(H=i\hbar Q(u a^\dagger-u^*a)\). The conditional displacement is \(q\alpha(t)\), with \(\dot\alpha=-\gamma\alpha/2+u\) for Markov amplitude damping at energy-decay rate \(\gamma\). Set \(\alpha(0)=\alpha(T)=0\). Define

\[
\Phi=\operatorname{Im}\int_0^T \alpha^*\dot\alpha\,dt,
\qquad I=\int_0^T |\alpha|^2dt.
\]

Successive conditional displacements contribute the Weyl phase \(q^2\operatorname{Im}(\alpha^*u)dt\). Damping produces no additional imaginary term since \(\operatorname{Im}(\alpha^*\alpha)=0\). Passive damping emits a temporal displacement \(q\sqrt{\gamma}\alpha(t)\). At closure, the overlap of these emitted vacua displaced by two different labels yields

\[
\rho_{qq'}(T)=e^{i\Phi(q^2-q'^2)}
e^{-\tfrac12(2\bar n+1)\gamma(q-q')^2 I}\rho_{qq'}(0).
\]

The thermal factor assumes the same Gaussian occupation \(\bar n\) in the initial oscillator and a flat input bath. Under passive mixing their common covariance is preserved, so the factor is the thermal characteristic function of the relative emitted displacement. At zero temperature the minimum equal-prior error for guessing between the emitted states is \((1-\sqrt{1-e^{-\gamma(q-q')^2 I}})/2\), from their squared overlap. The oscillator has reset, and the output can still carry path information. Reversing the loop changes the sign of \(\Phi\) and preserves \(I\). For \(\Phi=\pi/8\), the gate is \(e^{i\pi Z_A Z_B/4}\) up to a global phase.

Closed motional paths are implemented in trapped ions. I replayed both 21-point three-ion parity traces in Katz et al., Fig. 3b. Weighted fitting of a constant and sine and cosine terms at the first and third harmonics gives third-harmonic amplitudes \(0.9320\pm0.0045\) and \(0.9268\pm0.0048\). These fit errors use the deposited pointwise errors. The paper uses a different uncertainty for its reported contrast. With calibrated equatorial rotations the third harmonic measures \(2|\rho_{000,111}|\), which shows that coherence between the end branches is measurable. These runs used the paper's squeezing protocol and did not perform the matched test below. [Trapped-ion experiment and Fig. 3](https://www.nature.com/articles/s41567-023-02102-7), [Fig. 3 source workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02102-7/MediaObjects/41567_2023_2102_MOESM3_ESM.xlsx).

## 2. Match the gate and the ordinary loss while changing the peak

Divide the gate into two intervals of length \(\Delta=T/2\), each with the local path \(\beta(t)=e^{2\pi it/\Delta}-1\). Apply loop amplitudes \((b,b)\) in one run and \((\sqrt2 b,0)\) in the other, where \(b^2=1/32\). The phase and exposure of each interval scale as the square of its amplitude. Both runs have \(\Phi=\pi/8\) and \(I=T/16\). They also have the same \(\int |u|^2 dt\) because

\[
\int_0^T |u|^2dt = \int_0^T|\dot\alpha|^2dt+\frac{\gamma^2}{4}I
\]

and the first term scales by the same squared amplitudes. A shared smooth time parametrization on both intervals preserves the equalities and removes jumps in drive at the joins. Take the spins initially in a superposition of \(q=0\) and \(q=2\) to read their relative coherence, and calibrate the entangling gate phase in separate shots. With constant angular speed, \(T=300\,\mu\mathrm{s}\), \(\gamma=150\,\mathrm{s}^{-1}\), and vacuum input, the ordinary visibility factor is 0.994391 in both runs. The largest \(2|\alpha|\) is 0.707107 and 1.000000 in oscillator coherent-amplitude units.

The emitted time traces differ. Matching the integrated attenuation in this model does not match colored loss, heating, drive nonlinearities or loss from unmodeled modes. Check the motional closure, conditional phase and emitted spectra for each drive and count all trials. A deliberate, unread measurement of \(Q\) during the loop should suppress the final cross-branch coherence and serves as an analyzer control. The \(Q\)-preserving gate cannot restore coherence erased by a complete \(Q\) projection.

## 3. A threshold on pairs fails. A threshold that opens a detector channel works.

A tempting rule is to erase coherence at an extra rate \(\lambda\) whenever branches are farther apart than a threshold \(d\). At an instant when \(2|\alpha|<d<4|\alpha|\), this would add a rate only between \(-2\) and \(+2\). A physical channel that fixes populations and multiplies each coherence by \(M_{ij}\) needs a positive semidefinite matrix \(M\). Otherwise applying the channel to the equally weighted pure superposition produces a nonpositive state \(M/3\).

Write \(M_{ij}=1-R_{ij}\,dt+O(dt^2)\). The ordinary bath gives rates \(R_{-2,0}=R_{0,2}=g\) and \(R_{-2,2}=4g\). With the extra pairwise rate, the vector \(v=(1,-2,1)^\mathsf{T}\) has \(v^\mathsf{T} Mv=-2\lambda\,dt+O(dt^2)\). Any positive \(\lambda\) violates positivity for sufficiently small \(dt\). The contradiction applies to a universal time-local rule with the same ordinary quadratic dephasing. A continuum model with that pairwise rate has the same obstruction on a three-label restriction.

An explicit alternative is a sign-sensitive counting transducer. Use the pointer displacement relative to the calibrated origin. When \(2|\alpha|\ge d\), the positive and negative pointer states open separate output channels with jump operators \(\sqrt{2\lambda}\,\Pi_+\) and \(\sqrt{2\lambda}\,\Pi_-\). Here \(\Pi_\pm\) project onto \(q=\pm2\), and the \(q=0\) state is dark. Both coupling operators are zero below threshold. During a cumulative open time \(\tau\), the first signed click projects the spin state to the corresponding bright sector. If there is no click, the bright amplitudes contract by \(\eta=e^{-\lambda\tau}\), as is seen from the three measurement operators

\[
K_{\varnothing}=\Pi_0+\eta(\Pi_++\Pi_-),
\qquad K_\pm=\sqrt{1-\eta^2}\,\Pi_\pm.
\]

Their squared sum is the identity. If the outcomes are unread, the added coherence factors are \(\eta\) for a bright-dark pair and \(\eta^2\) between the two bright branches. A signed count has probability \((1-\eta^2)\operatorname{Tr}(\Pi_\pm\rho)\). In the long exposure limit the detected signs and persistent dark result occur with the three Born weights. At finite exposure a null count can occur for an initially bright state, and cannot certify the dark result. In a continuum a finite-resolution version can use spectral projectors for pointer response regions, or diagonal response functions in place of projectors. The pairwise decay then comes from squared distances between the response amplitudes of a common set of output channels. This adds a physical coupling and a record instrument to a continuum selection rule.

For an illustrative test of that transducer, choose \(d=0.85\) and \(\lambda=5000\,\mathrm{s}^{-1}\). The two modest loops never open the channel. The single larger loop opens it for \(\Delta[1-2\arcsin(0.85)/\pi]\), or \(52.98\,\mu\mathrm{s}\), giving bright-dark retention 0.767281 on top of the same ordinary attenuation. It also predicts a 0.411281 click probability conditional on a bright initial state. Measure the rate and both adjacent and extreme coherences. An excess loss alone is consistent with an unobserved environment. An extra, recoverable phase also differs from this prediction. The model specifies what a threshold detector would do and gives a diagnostic for a proposed hidden record. It leaves the natural carrier and the status of a single outcome unspecified.

## 4. Leakage floor in a finite Fourier drive model

For a gate-interval expansion \(\alpha(t)=\sum_{n=-N}^N c_ne^{2\pi int/T}\), closure gives \(\sum_n c_n=0\). Then \(\Phi=2\pi\sum_n n|c_n|^2\) and \(I=T\sum_n|c_n|^2\). The maximum Rayleigh quotient of the diagonal frequency matrix on the closure subspace is \(\nu_N\), the root in \((N-1,N)\) of

\[
\sum_{n=-N}^N\frac{1}{n-\nu_N}=0.
\]

The constrained eigenvector is proportional to \(1/(n-\nu_N)\). The quotient lies strictly below \(N\) since the pure highest-frequency vector does not close. A vector supported on \(N\) and \(N-1\) gives a quotient above \(N-1\), and the displayed sum increases from negative to positive infinity on that interval. Frequency reversal gives the negative extremum. Thus \(I\ge |\Phi| T/(2\pi\nu_N)\), with equality in the stated Fourier class. For \(N=1,2,4,8\) the leakage exposures at equality are 0.8660, 0.6081, 0.5406 and 0.5166 times those of a shifted circle at the highest harmonic with the same area. This is a bound for the specified gate-interval model. Finite pulse support and maximum drive are separate physical constraints.

Gravity can in principle shift the frequency of a quantum mechanical oscillator and change its geometric phase. That effect alone specifies no signed output channel and can occur with a classical curvature providing the frequency shift. Applying the detector test to gravity requires a measurable gravitational parameter controlling the proposed coupling, calibrated ordinary loss at each setting, and a prediction for the emitted signal or the added coherence factors. The [matched isotope comparison](matched-isotope-gravity-record.md) gives one way to vary a proposed mass-density coupling while controlling common acceleration. [Khan et al., curvature-controlled oscillator gate proposal](https://arxiv.org/abs/2608.30075).

The [checker](closed_mediator_record_check.py) replays the [Fig. 3 workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02102-7/MediaObjects/41567_2023_2102_MOESM3_ESM.xlsx), checks the Fourier bound and simulates the damping output with successive displacements and vacuum beam splitters. It also checks positivity failure for the pair rule and normalization of the counting instrument. Run it with Python, NumPy, SciPy and openpyxl, passing the workbook as its argument.
