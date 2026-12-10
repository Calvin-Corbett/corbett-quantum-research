# Does subtracting vacuum flashes give valid detector histories?

**Result.** Dynamical vacuum subtraction leaves the vacuum fixed and can give positive individual flash intensities. A complete record of a flash and later silence can still have negative probability. More generally, if the raw vacuum process eventually produces a flash with probability one, any admissible ordinary density operator is silent forever under this subtraction. If the raw measurement has zero probability of eternal silence for every ordinary density operator, that conclusion also holds for every admissible trace-class signed state. The repeated-qubit and continuous quadrature examples below satisfy those conditions.

## The test of the proposed law

Piccione's October 2026 preprint gives a relativistic flash proposal. Auxiliary qubits interact with quantum matter in the past of collapse points. An auxiliary outcome of one is a flash. To remove the outcomes that would arise from the vacuum, the proposal modifies unitary evolution according to its Eq. (19),
\[
\widetilde{\mathcal U}(\rho)=U\rho U^\dagger+\operatorname{tr}(\rho)(\Omega-U\Omega U^\dagger),
\]
where \(\Omega\) denotes the combined vacuum with auxiliary qubits in the zero state. The paper recognizes that this map fails ordinary positivity and imposes a more specific requirement in Eq. (38). Every finite history of flash and no-flash outcomes must have a valid probability. These are the equations tested here. The preprint leaves the physical state space under that requirement open. Its scalar-field discussion already identifies states with negative leading intensities. The examples here instead test exclusive histories when each individual flash intensity is positive. [Piccione, sections III and IV](https://arxiv.org/html/2610.10980v1)

For a fixed initial surface and a sequence of completed auxiliary qubits, let \(R_\rho(h)\) denote the raw unitary probability of a finite record \(h\), evaluated on an initial trace-one state \(\rho\). The corresponding vacuum law is \(R_\Omega\). On the initial undriven vacuum, all completed bits are zero. Thus for each complete prefix \(h\) the prescribed probability is
\[
P_\rho(h)=R_\rho(h)-R_\Omega(h)+{\bf1}_{h=\mathbf0}.
\]
Marginalizing over later bits preserves this formula because completed probes no longer interact. The result uses one subtraction from the initial surface for the entire record, as in the proposal's history rule.

Let \(b_\rho(N)=R_\rho(0^N)\) denote the raw probability of silence through \(N\) probes. If the corrected history probabilities are valid, the probability of any flash by that deadline is a nonnegative and nondecreasing function of \(N\). It equals
\[
P_\rho(\text{a flash by }N)=b_\Omega(N)-b_\rho(N).
\]
For an ordinary positive \(\rho\), this is bounded above by \(b_\Omega(N)\). If the raw vacuum eventually flashes almost surely, this upper bound tends to zero. Therefore every finite deadline must have zero corrected flash probability. Under that condition the entire raw record law of any admissible positive state must agree with the vacuum's raw law. Even when the vacuum has a nonzero raw chance of eternal silence, that chance upper-bounds the eventual corrected flash probability of any ordinary state.

There is an extension to signed states. The raw no-flash effects \(F_{0^N}\) decrease to an effect \(F_\infty\). Let \(b_\rho(N)=\operatorname{tr}(\rho F_{0^N})\) for a trace-class Hermitian \(\rho\) of unit trace; this is allowed to be signed. Bounded convergence against the positive and negative parts gives \(b_\rho(N)\to\operatorname{tr}(\rho F_\infty)\). If \(F_\infty=0\), the same monotonicity argument makes every admissible corrected record silent, even in this enlarged input class.

## A negative probability after a finite number of quiet probes

The auxiliary coupling in the proposal has the form of a matter operator times the auxiliary Pauli \(X\). Take a stationary two-value matter observable and repeat such a rotation with fresh qubits. Prepare one matter value as the vacuum reference. Its raw probability of one on each probe is \(q_0>0\). The other value has raw probability \(q_1>q_0\). Both values remain fixed during the couplings, so the ordinary auxiliary record is conditionally independent. For the prepared bright value, the probability that the first probe flashes and the next \(N-1\) stay quiet is
\[
q_1(1-q_1)^{N-1}-q_0(1-q_0)^{N-1}.
\]
This is negative once \(N-1>\log(q_1/q_0)/\log[(1-q_0)/(1-q_1)]\). With \(q_0=0.02,\ q_1=0.10\) the first such history occurs at \(N=20\), when the signed value is \(-0.00011614\). The marginal flash probability at every location is positive \(0.08\). If the bright value has initial weight \(p\), the negative history scales by \(p\). This is an exact controlled-rotation example of the subtraction prescription. It is not a characterization of the preprint's interacting field.

A physical comparison applies a positive effect \(E_{\rm flash}=(q_1-q_0)|1\rangle\langle1|\) at each probe, with no-flash operation \(\sqrt{I-E_{\rm flash}}\). It agrees on the individual unconditional flash probability in the stationary-pointer model. Its complete histories are nonnegative, and its no-event update changes the conditional branch weights. This is a different law from subtracting the vacuum's whole history, with the null backaction described in the [first-click analysis](no-event-filter-and-relativity.md). This comparison gives a candidate repair within the two-value code. Promoting that effect to a bounded-region operator in ordinary quantum fields must still meet the [vacuum constraint](vacuum-collapse-stability.md).

## A coherent oscillator supplies the same failure

For a single oscillator take the quadrature \(X\), sampled in the interaction picture at the same phase, and weak probe rotations \(e^{-i\theta X\otimes X_{\rm probe}}\). Conditional on quadrature value \(x\), each raw probe has probability \(\sin^2(\theta x)\). The raw vacuum and displaced state yield Gaussian quadrature distributions with variance \(\sigma^2\) and means \(0,\mu\), respectively. The outcome effects are functions of the same \(X\), so this probability representation holds with no assumption about a pre-existing classical quadrature value. State-dependent quadrature displacement couplings have been implemented in oscillator readout. [Flühmann and Home](https://arxiv.org/abs/1907.06478)

In the limit of probes separated by \(\delta t\) with \(\theta^2=\gamma\delta t\), the raw count process conditioned on \(x\) is Poisson with rate \(\gamma x^2\). Set \(s=2\gamma T\sigma^2\) and \(m=\mu^2/\sigma^2\). The raw no-flash probability is
\[
b_\mu(T)=(1+s)^{-1/2}\exp[-ms/(2(1+s))].
\]
The raw probability of exactly one flash is \(-T\,db_\mu/dT\). For this event, the ratio of prepared and vacuum probabilities is
\[
\frac{R_\mu(N_T=1)}{R_0(N_T=1)}
=\exp[-ms/(2(1+s))]\left(1+\frac{m}{1+s}\right).
\]
For \(m>0\) this decreases from \(1+m\) to \(e^{-m/2}\). For \(\mu=\sigma\) it crosses one at \(s=1.70158\). At \(s=3\) the proposed corrected probability of exactly one flash is \(-0.02642\). Every difference of raw coincidence intensities of finite order is positive, because \(\mathbb E_\mu[X^{2k}]>\mathbb E_0[X^{2k}]\) for \(k\ge1\). Those tests therefore miss the negative probability. The corrected probability of at least one flash is \(b_0-b_\mu\), which stays positive and tends back to zero. A probability of ever having flashed by a given time cannot decrease that way.

The indefinite sequence of finite probes also has \(F_\infty=0\). Its no-flash effect \(\cos^{2N}(\theta X)\) tends strongly to the projection onto the values \(x\) with \(\theta x\in\pi\mathbb Z\). An oscillator quadrature has no eigenvectors at those values, so this projection is zero. Allowing signed trace-class states therefore cannot supply a nontrivial, all-horizon flash process for the stationary quadrature monitor.

## What to check in the field proposal

Independence is unnecessary for the all-horizon bound. For example, take spacelike-separated pulsed probes of a free Gaussian field with bounded interaction regions and a common nonzero raw vacuum click probability \(q\). For commuting smeared field observables of variance \(\sigma^2\) and covariance \(C_{ij}\), the raw vacuum click covariance for the rotation above is
\[
\frac14 e^{-4\theta^2\sigma^2}\bigl(\cosh(4\theta^2 C_{ij})-1\bigr).
\]
The formula follows by writing \(\sin^2\) in terms of cosines and using the joint Gaussian characteristic function. If the vacuum correlations between the translated pulse regions decay with separation, the variance of the total number of clicks among \(N\) such probes is \(o(N^2)\). Chebyshev's inequality then bounds the probability of complete silence by \(\operatorname{Var}(N_{\rm clicks})/(Nq)^2\), which tends to zero. This is a sufficient condition on a regulated field probe array. The corresponding long-history limit for the preprint's full Poisson sprinkling and past-cone smearing remains to be established.

An experimental control can prepare the two stationary matter values or two oscillator waveforms, retain the entire auxiliary record with a fixed initial surface, and calibrate the raw likelihood of a single count with all other probes quiet. The independent-qubit and Gaussian calculations predict which histories make the subtraction fail. A proposed fundamental law must either change the history prescription or identify an operational physical input space that excludes these preparations while remaining consistent with known detector preparation and readout.

The [reproduction](dvs_flash_history_check.py) checks 96 exact conditional-qubit controls, 120 Gaussian integrals, 36 finite-qubit approximations, 48 consistent-prefix controls and 48 spatial covariance cases. These are mathematical and numerical checks of the history law. No new physical detector data were taken.
