# Would an atom–waveguide split make an outcome before radiation escapes?

**Result.** A single excitation can be held in a coherent combination of an excited atom and a trapped photon even though the waveguide supports escaping photons at the same energy. A sharp event that makes the excitation definitely atomic or definitely photonic breaks this cancellation. In the ideal model the event releases a calculable photon spectrum, changes the distribution of the full energy, and cannot be made strictly energy preserving by conserving the excitation count alone. Ordinary white detuning noise produces the same spectrum, so the rate test requires an independent calibration of that noise.

## 1. Keep a single excitation in a state with two components

Use angular-frequency units with \(\hbar=1\), one emitter state \(|a\rangle\), and one-photon waveguide states \(|n\rangle\) on the integer chain. In the one-excitation sector subtract the common bare frequency \(\omega_0\), with \(\omega_0>2J\). The remaining Hamiltonian is
\[
 H=-J\sum_n(|n+1\rangle\langle n|+|n\rangle\langle n+1|)
   +g[|a\rangle(\langle0|-\langle4|)+(|0\rangle-|4\rangle)\langle a|],
 \qquad J>0 .
\]
Stay in \(0<\alpha=(g/J)^2<1/2\). At sites 0 and 4 the two paths cancel exactly for
\[
 |B\rangle=\sqrt{Z}\,[|a\rangle+(g/J)(|1\rangle-|3\rangle)],
 \qquad Z=(1+2\alpha)^{-1}.
\]
Direct substitution gives \(H|B\rangle=0\). This is a bound state in the continuum. Its field part occupies the internal sites and its stationary propagation beyond them is exactly zero. The two pieces have occupation probabilities \(Z,1-Z\) if measured. Giant-atom waveguide models have bound states of this kind through interference between spatial coupling points. Experiments with superconducting artificial atoms have demonstrated coupling at multiple points and in-situ switching between protected and emissive configurations. The exact state and loss test below refer to the specified chain. [Zhang, Zhu and Wang, phase-controlled bound states](https://arxiv.org/abs/2406.08841). [Kannan et al., superconducting giant atoms](https://dspace.mit.edu/entities/publication/044bd2f1-235c-4f59-86aa-b2511421a2af).

## 2. Compute what an actual occupation selection would release

Let \(P=|a\rangle\langle a|\) and \(Q=I-P\). Propose one physical selection that leaves the excitation in the atom with weight \(Z\) or in the waveguide with weight \(1-Z\). The Lüders instrument applies \(P,Q\) with the selected result, and preserves the excitation count. For an unread event on \(|B\rangle\), the probability outside the exact bound state is
\[
 1-\langle B|(P|B\rangle\langle B|P+Q|B\rangle\langle B|Q)|B\rangle
 = 2Z(1-Z).
\]
This is a lower bound for any event with the same two outcome weights that leaves the post-event excitation entirely in its reported sector. In each sector the largest possible overlap with \(B\) is the projection of \(B\) into that sector, with squared norm \(Z\) or \(1-Z\). The Lüders event reaches both maxima. After an isolated event, ordinary evolution conserves the bound-state weight and the rest travels out in the scattering continuum. If the normalized event is the atom outcome alone, its eventual escape probability is \(1-Z\).

For the line shape, write \(z=-J(r+r^{-1})\), with the retarded root \(r\) inside the unit disk off the spectrum. The bare chain resolvent between sites separated by \(d\) is \(r^{|d|}/[J(r-r^{-1})]\). The emitter self-energy is therefore \(2\alpha z r^2\), which gives
\[
 G_a(z)=\langle a|(z-H)^{-1}|a\rangle=\frac1{z(1-2\alpha r^2)}.
\]
There are no other bound poles because \(2\alpha<1\); the free chain has no uncoupled square-integrable eigenstates. At \(z=0\) the bound-state residue is \(Z\). The absolutely continuous part of the spectral measure of \(|a\rangle\) has density
\[
 \rho_a(E)=\frac{2\alpha}{\pi J}\,
 \frac{\sqrt{1-(E/2J)^2}}{(1+2\alpha)^2-2\alpha(E/J)^2},
 \qquad -2J<E<2J.
\]
It is zero outside this band and integrates to \(1-Z\). The density describes outgoing frequencies \(\omega_0+E\) summed over both directions. Since \(Q|B\rangle=|B\rangle-P|B\rangle\), the two projected states contribute the same unnormalized continuum spectrum \(Z\rho_a(E)dE\). Thus one actual unread selection releases \(2Z\rho_a(E)dE\). At \(g=J/2\), \(Z=2/3\) and the escape probability is \(4/9\). The spectral broadening preserves the mean frequency by symmetry, while adding \(4Zg^2\) to the frequency variance of the whole post-event state. One way to see the variance is to use \(H|B\rangle=0\) and \(\|H|a\rangle\|^2=2g^2\).

The relevant energy here is the full emitter–waveguide Hamiltonian, including the coupling. A state with an exactly specified full energy must stay in its spectral eigenspace under an instrument that preserves that energy distribution in the unread ensemble. This follows from nonnegative probabilities for the complement in each conditional state. In this one-excitation sector the bound eigenspace is one-dimensional. Every nonzero energy-preserving event on \(B\) must leave the state \(B\) itself, whereas both atomic and photonic alternatives have a positive component outside that eigenspace. A physical selection of either of those occupations would need an exchange with an additional system or dynamics that changes the total energy distribution.

## 3. Turn the calculation into a rate test

For a local candidate that fires only on the atomic occupation, take the jump \(L=\sqrt{\gamma}P\). The phase-coherent bound state initially has jump rate \(\gamma Z\). The vacuum has zero rate. In the unread channel the additional term is \(\gamma\mathcal D[P]\), where \(\mathcal D[P]\rho=P\rho P-\{P,\rho\}/2\). Starting in \(B\), its initial transfer out of the bound state per unit time is \(\gamma Z(1-Z)\). Its injection into a continuum frequency interval \(A\) is
\[
 \frac{d\,\Pr(E\in A)}{dt}\bigg|_{0}=\gamma Z\int_A\rho_a(E)dE.
\]
The null term contributes zero at this order because the initial state is orthogonal to the entire scattering spectrum. The spectrum here is a spectral population given to the propagating states. A remote counter registers it only after propagation. The first-order prediction over a hold of length \(T\) holds with an error of order \((\gamma T)^2\). This follows from the interaction-picture expansion around the exact Hamiltonian and the bounded dissipator. The first-order spectrum also applies to an ensemble of separate experiments interrupted after the same hold, with the escaped excitation accounted for in the readout. A two-outcome event with a state-independent Poisson rate \(\kappa\) doubles the dissipator per unit rate, giving \(2\kappa Z\rho_a(E)\) instead.

Prepare the bound state, hold the closed configuration with the conventional detectors outside the two coupling points, measure the residual overlap with \(B\) by reversing the preparation in separate trials, and collect the frequency spectrum escaping through the two ends. Calibrate imperfect cancellation, preparation loss, transmission loss, and the emitter's frequency fluctuations. A controlled test can inject a measured detuning noise to calibrate the predicted response. For a weak stationary classical detuning \(\epsilon\xi(t)P\) of zero mean with covariance \(C(u)\), perturbation theory at fixed \(T\) predicts the leading continuum population
\[
 \epsilon^2 Z\rho_a(E)\int_{-T}^{T}(T-|u|)C(u)e^{iEu}du\,dE+o(\epsilon^2).
\]
The coefficient comes from the modulus squared of the transition amplitude \(\int_0^T\xi(t)e^{iEt}dt\). When \(C\) is integrable the coefficient per unit time tends to \(Z\rho_a(E)\int_{\mathbb R}C(u)e^{iEu}du\) in the long-time, weak-noise regime. Measuring the spectrum therefore tests whether a residual has the white-noise shape instead of the shape from a calibrated colored background. A rate limit from a frequency window uses the upper limit on excess counts in that window divided by \(TZ\int_A \eta(E)\rho_a(E)dE\), with collection and measurement efficiency \(\eta(E)\) for the sum over the two propagation directions. That inference assumes additive leakage at first order and includes uncertainty in the background.

There is an exact identification limit. Four times \(\mathcal D[P]\) is the superoperator \(\rho\mapsto U\rho U^\dagger-\rho\) for \(U=I-2P\). Independent ordinary phase flips at rate \(\gamma/4\), with an unread flip record, give the same generator as the proposed actual atom-only jump. Even allowing coherent controls on atom and waveguide and observing their outgoing modes cannot distinguish these exact models without additional access to what causes the phase flips. The energy-conservation obstruction and escape prediction exclude or constrain a definite local occupation-selection process. They leave open a process that acts only when an energy-carrying signal reaches and leaves a record in a separate detector.

Run `python bound_radiation_selection_check.py` for the eigenstate, resolvent, rate, and finite-chain spectral checks. The experiment described here has not been run.
