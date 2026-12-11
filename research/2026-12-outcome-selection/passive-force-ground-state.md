# Can a ground-state force reveal the motion behind a click?

The [counted Coulomb detector](coulomb-counted-detector.md) admits different actual position laws with identical public count records. A direct force from the actual position would be a new observable. This note tests that proposal using a stationary ground state and a resonant two-level receiver. A prescribed rotating position drives a nonzero receiver excitation even when the energy available from switching the coupling tends to zero. A passive ground-state source obeys an exact finite-time energy bound that excludes that prediction. A model that reads this motion has to supply energy or change the force history. The test concerns the added physical force rather than the existence of a hidden path in a model with ordinary quantum readout.

The earlier [configuration force test](configuration-force-history.md) used a distant change of measurement basis to expose a no-signalling failure of an undisturbed sourced history. The present test uses one local source, no entangled partner, and the energy actually gained by a receiver. Ground-state passivity and the asymmetry of emission and absorption spectra are established results. The calculation applies them to a full force-driven trajectory and gives a finite-time work bound and a bound on how much a force-only readout must alter the proposal. [Clerk et al., quantum noise and detector response](https://arxiv.org/abs/0810.4729).

## 1. Two actual motions in the same stationary state

Take a mass in a spherical trap with normalized real ground wave \(\psi_0\), with position law \(\rho_0=|\psi_0|^2\) radial. Write \(Q=(Q_x,Q_y,Q_z)\). The usual guidance current is zero in this state and its actual positions are stationary. A second equivariant motion is \(Q_t=\mathcal R_z(\Omega t)Q_0\), a rotation about the \(z\)-axis at angular frequency \(\Omega>0\). Its added current \(\rho_0\Omega\hat z\times Q\) is divergence free. Thus the two motions give the same one-time position distribution. An independent equiprobable sign of \(\Omega\) makes the uncoupled rotation process invariant under time reversal if desired. It gives the same receiver limit below. Rotation is an explicit alternative motion law on this state, with the same solenoidal-current construction as in the counted detector. No apparatus Hamiltonian was used to draw energy from that rotation.

Put the force receiver at \(R\hat z\), with transverse sensitivity along \(x\). As a concrete bounded source coupling use the softened Newton force
\[
F_x(Q)=\frac{GmM Q_x}{(|Q-R\hat z|^2+\epsilon^2)^{3/2}},\qquad
F_*=\frac{2GmM}{3\sqrt3\,\epsilon^2},\qquad f(Q)=F_x(Q)/F_* .
\]
Here \(\epsilon>0\) is a specified smoothing length and \(|f|\le1\). For a rotating trajectory write \(Q_0=(r_\perp\cos\theta,r_\perp\sin\theta,z)\). Then
\[
f(Q_t)=b(r_\perp,z)\cos(\Omega t+\theta),
\quad
b=\frac{3\sqrt3\,\epsilon^2 r_\perp}{2(r_\perp^2+(R-z)^2+\epsilon^2)^{3/2}} .
\]
The geometrical factor \(b\) is strictly positive away from the axis. The ordinary quantum counterpart of the assumed force response is the multiplication operator \(f(\hat Q)\) on the mass. A general real bounded response periodic along the chosen motion can be tested by tuning to a nonzero force harmonic. The single harmonic here makes the closed limiting excitation probability explicit.

## 2. An exact energy budget for a passive force source

Use a receiver with Hamiltonian \(\hbar\omega |e\rangle\langle e|\), initialized in \(|g\rangle\). Let \(w\) be a real nonnegative \(C^1\) pulse on \([0,1]\) that vanishes at the endpoints, with \(W=\int_0^1w(u)\,du>0\) and finite total variation \(\operatorname{TV}(w)\). Schedule the interaction
\[
H_{\rm int}(t)=\frac{\hbar\gamma}{T}w(t/T)B\otimes\sigma_x ,
\qquad 0\le t\le T,\qquad \|B\|\le1 .
\]
The source Hamiltonian includes every reservoir assumed available to supply energy. Initially the source is in its ground state, and this interaction is the only time-dependent term. For the calibrated force \(B=f(\hat Q)\). The mathematical bound also applies to any bounded quantum source operator with the same norm bound. For source and receiver evolution under the combined Hamiltonian, the final energy minus the initial energy equals the control work. This follows by differentiating the mean instantaneous Hamiltonian, since the state evolution commutes inside the trace with that Hamiltonian. In particular
\[
\hbar\omega\,P_e
\le E(T)-E(0)=\int_0^T \operatorname{tr}(\rho_t\partial_t H(t))\,dt
\le \frac{\hbar|\gamma|}{T}\operatorname{TV}(w).
\]
At the endpoints the interaction vanishes, and no decrease of the source energy below its initial ground energy is available to pay for the receiver excitation. The same inequality allows an additional \(E_{\rm avail}\) on the right if the initial source and all other degrees of freedom can supply at most that much energy above their lower bound. A stationary classical force sampled once per run is covered by the direct receiver version of the same argument, with the scalar \(B=f(Q_0)\) constant during the pulse.

This bound concerns the receiver's final excitation probability or mean energy, after the gate is off. Virtual excitation during a pulse, the vacuum fluctuation of a force operator, and switching transients are different observables. No long-time perturbation theory, Markov approximation or resonance approximation enters the energy bound.

## 3. A prescribed rotating actual force beats that budget

Now let \(B=f(Q_t)\) as a prescribed c-number from the rotating actual path, while the source remains in the same state and the chosen motion is unchanged by the receiver. Take \(\omega=\Omega\) and write \(u=t/T\). In the interaction picture the receiver generator in the rescaled time is
\[
\frac{\gamma b}{2}w(u)
\left[
e^{-i\theta}\sigma_+ + e^{i\theta}\sigma_-
+ e^{i(2\omega Tu+\theta)}\sigma_+
+ e^{-i(2\omega Tu+\theta)}\sigma_-
\right].
\]
The first two terms form a fixed spin direction multiplied by the gate. For the last two terms, compare exact and resonant propagators by Duhamel's formula and integrate each exponential by parts. Endpoint terms vanish with \(w\). Derivatives of the two propagators in \(u\) are bounded by constants times \(|\gamma|w(u)\), uniformly in the initial position and \(\theta\). The propagator difference is therefore bounded by \(C(|\gamma|\operatorname{TV}(w)+\gamma^2\int w^2)/(\omega T)\). This gives the exact limiting excitation
\[
P_e^{\rm rotate}(T)\ \longrightarrow\
p_*=\mathbb E_{\rho_0}\left[\sin^2\!\left(\frac{\gamma b W}{2}\right)\right]>0
\]
for \(0<|\gamma|W<2\pi\) and a ground position law with no mass concentrated on the rotation axis. The same calculation for negative signed rotation exchanges the two phase factors of the slow generator. The limiting probability is unchanged. For any fixed such pulse area the ground-state work bound tends to zero as \(1/T\). In the prescribed-drive description the missing energy is in the term proportional to \(w(t/T)\,d f(Q_t)/dt\), which treats the changing force as a source of work even though the law leaves the source state and motion unchanged.

The difference also tests a source with a finite hidden energy reserve. Suppose a source maintains the same rotating history and drives \(n\) initially ground-state identical receivers in successive nonoverlapping windows, with each receiver decoupled afterward. Independently of the entering phase, the leading excitation probability is the same at each window. The expected total receiver energy tends to \(n\hbar\omega p_*\) for fixed \(n\), while the work bound from gate control is \(n\hbar|\gamma|\operatorname{TV}(w)/T\). If the source starts with an available energy reserve independent of \(n\), the unchanged trajectory model eventually exceeds that reserve. An autonomous completion would have to deplete something and lose the unchanged force law, or furnish a source of energy whose work is included in the experiment.

## 4. How much does an energy-conserving force-only readout have to change?

Suppose a completed force model can be coupled to the same initial draw, and along each of its actual histories the receiver still obeys the same two-level Schrödinger equation with a scalar force \(f'_t\), possibly affected by reciprocal interactions. States driven by \(f'_t\) and by the unperturbed template \(f(Q_t)\) satisfy, path by path,
\[
\left\|\,|\psi'(T)\rangle-|\psi_{\rm rotate}(T)\rangle\,\right\|
\le|\gamma|\int_0^1 w(u)|f'_{Tu}-f(Q_{Tu})|\,du .
\]
Both kets here are full two-level receiver states, and the estimate follows by variation of constants with the two unitary propagators. Project onto the excited receiver state and apply the reverse triangle inequality in the space of square-integrable amplitudes over initial draws and any additional randomness. If the completed model obeys the passive energy budget \(P'_e\to0\), then
\[
\liminf_{T\to\infty}
\left(\mathbb E\left[\left(\int_0^1w(u)|f'_{Tu}-f(Q_{Tu})|\,du\right)^2\right]\right)^{1/2}
\ge \frac{\sqrt{p_*}}{|\gamma|}.
\]
This is an accumulated readout constraint even though the instantaneous coupling strength tends to zero. It assumes a classical force acting on the receiver in both descriptions. If the actual receiver couples to a quantum source operator or has additional dynamics, the scalar-force estimate need not apply, and the energy budget still does under the stated preparation and control conditions.

## 5. Comparison and a test protocol

A test prepares the source and receiver in their ground states, measures source and gate work budgets, and measures the receiver only after decoupling. It compares increasing \(T\) at fixed pulse area with the receiver tuned to a candidate source frequency. A detuned or source-absent run and an injected sinusoidal reference calibrate the response. A persistent excitation probability above the independently measured energy budget would require energy outside that budget. A null result would bound the resonant force of the unchanged-source proposal at the tested frequency. It would leave models where the source recoils, transfers finite stored energy, or changes its quantum state during readout to be tested under their own dynamics. The numerical parameters below are dimensionless and do not establish an achievable gravitational signal at a laboratory distance.

Run python passive_force_ground_state_check.py with NumPy and SciPy. The source is an isotropic harmonic mass in its ground state with unit position standard deviation per coordinate. Use softened-force parameters \(R=4\), \(\epsilon=3\) in those units, \(\hbar=\omega=1\), source trap frequency \(1.3\), \(w(u)=\sin^2(\pi u)\), and \(\gamma=4\). Solve the full direct-force receiver equations for rotating and stationary positions, using quadrature over the common initial ground-state distribution. For the quantum comparison, solve the corresponding coupled dynamics with the same force operator in a truncated harmonic basis and verify the work integral against the final energy. The checker also compares four and five levels per source coordinate at \(T=16\).

| \(T\) | Rotating force excitation | Static force excitation | Passive upper bound |
|---:|---:|---:|---:|
| 8 | 0.06315841 | 0.009724 | 1 |
| 32 | 0.06336479 | \(8.225\times10^{-8}\) | 0.25 |
| 128 | 0.06337657 | \(1.627\times10^{-10}\) | 0.0625 |
| 256 | 0.06337716 | \(1.539\times10^{-12}\) | 0.03125 |
| 512 | 0.06337730 | \(4.641\times10^{-14}\) | 0.015625 |

The analytic resonant limit evaluated by quadrature is \(p_*=0.063377353\). The last rotating probability is more than four times the maximum excitation allowed by gate work alone. The force-only accumulated change bound at these settings is approximately \(0.06294\) in normalized force-area units. This constrains a proposed way to turn otherwise hidden motion into a public detector event, with no assertion that a gravitational readout or this rotation exists in nature.
