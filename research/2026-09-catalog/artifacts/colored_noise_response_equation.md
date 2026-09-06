# An explicit colored-noise response equation

2026-09-05. Working derivation; no human review. Status: specialization of established non-Markovian collapse mathematics, not a claimed discovery. No experiment or trajectory simulation performed.

## Result and scope

A finite-memory, two-outcome equation can be written with state-dependent noise response. It avoids the independent-noise and frozen-preparation defects identified in the preceding audit. Its averaged evolution is a local quantum channel; its state weights concentrate at the two endpoints with Born weights for sustained coupling.

This does not derive a new physical force, a microscopic measuring device, or a general solution to the measurement problem. Interpreting its stochastic state as physically actual is an additional theoretical commitment. The construction reuses existing work rather than opening a new simulation campaign.

## Literature gate

[Diósi, Gisin and Strunz, Physical Review A 58, 1699 (1998)](https://arxiv.org/pdf/quant-ph/9803062), section 3.1, Eq. 19, already treat measurement-like two-state dynamics with a state-history response. Their figure 1 uses exponential bath correlations. This is direct prior art for the proposed ingredient, not merely a similar keyword. Consensus located the paper and its full record was fetched; the primary text was inspected.

For the real-noise convention used below, [Tilloy and Wiseman, Quantum 5, 594 (2021)](https://arxiv.org/pdf/2105.06115), Eqs. 4 and 12–15, supply the linear equation and the causal transformation of the reference noise history. Their section 5 gives an auxiliary-oscillator/Bohmian representation. That representation does not identify an actual new force. The exact bath Hamiltonian there also has a lower-bound caveat in footnote 4; it should not be advertised as a completed microscopic physical model.

## 1. Variables and assumptions

Set hbar = 1. The collapse operator is A = sigma_z, with eigenvalues +1 and -1. There is no Hamiltonian mixing except externally specified ideal flips, represented below in a toggling frame. The operator may act on A's subsystem of an arbitrary joint input with a distant B.

- p is the weight of the + branch; z = 2p-1.
- gamma > 0 sets the coupling strength.
- tau > 0 is a finite reference-noise correlation time.
- v > 0 is the reference-noise variance.
- y(t) is a predetermined piecewise-constant control taking values +1, -1, or 0. A sign change represents a local ideal X pulse in the toggling frame; zero represents coupling switched off.
- F is a deterministic memory variable for this control history.
- xi is the state-responsive noise variable. It is not an autonomous stationary OU process after coupling begins.

Initially p = p0, F = 0, and xi is sampled from N(0,v), independently of p0. W is a reference Wiener process. This remains an effective stochastic prescription; its white innovations do not supply a microscopic origin for the noise.

## 2. Closed equations

\[
\boxed{\begin{aligned}
dp_t &=4p_t(1-p_t)y_t\big[\sqrt\gamma\,\xi_t+2\gamma F_t(2p_t-1)\big]dt,\\
d\xi_t &=\left[-\frac{\xi_t}{\tau}+2\sqrt\gamma\,v\,y_t(2p_t-1)\right]dt
+\sqrt{\frac{2v}{\tau}}\,dW_t,\\
dF_t &=\left[v y_t-\frac{F_t}{\tau}\right]dt.
\end{aligned}}
\]

The corresponding normalized state equation, between pulses and in the toggling frame, is

\[
\frac{d|\psi_t\rangle}{dt}
=y_t\big[\sqrt\gamma\,\xi_t+2\gamma F_t z_t\big]
(A-z_t)|\psi_t\rangle.
\]

The norm derivative vanishes because the expectation of A-z is zero. For interior initial p, log odds evolve with a finite drift on every finite interval, so p remains inside (0,1). Endpoints are absorbing under this restricted coupling.

The xi equation supplies the missing response to the state. The F equation supplies the response to control history. Neither variable is freshly sampled when a pulse occurs. These are explicit mathematical feedback terms, not instructions for an experimenter to measure a hidden state and feed it back.

## 3. Derivation from the known history construction

Let the reference OU process w have covariance

\[
D(t,s)=v e^{-|t-s|/\tau},\qquad
dw_t=-w_tdt/\tau+\sqrt{2v/\tau}\,dW_t.
\]

Define

\[
I_y(t)=\int_0^t y_s w_s\,ds,\quad
V_y(t)=\int_0^t\!\int_0^t y_uD(u,s)y_s\,du\,ds,
\quad F_t=\int_0^tD(t,s)y_s\,ds.
\]

Then V_y is a nonnegative variance and its derivative is 2y_t F_t. The commuting linear state equation has solution

\[
|\phi_w(t)\rangle=\exp\!\big[\sqrt\gamma A I_y(t)-\gamma V_y(t)\big]|\psi_0\rangle.
\]

Normalizing this vector at each time while retaining the untransformed noise law would be incorrect. Use the published causal noise-history transformation specialized to y(t)A:

\[
w^{[t]}(s)=w_s+2\sqrt\gamma\int_0^t D(u,s)y_u z_u\,du.
\]

The actual candidate state is the normalized phi evaluated on this transformed history. Its log odds satisfy

\[
\ell_t=\ell_0+4\sqrt\gamma\int_0^t y_s w^{[t]}(s)\,ds.
\]

Differentiation must include the changing history inside that integral. Writing

\[
R_t=\int_0^tD(t,u)y_u z_u\,du,\qquad \xi_t=w_t+2\sqrt\gamma R_t
\]

gives

\[
\dot\ell_t=4y_t[\sqrt\gamma\xi_t+2\gamma F_tz_t],
\quad \dot R_t=v y_tz_t-R_t/\tau.
\]

Together with dp = p(1-p)dell, these give the boxed system. This finite-dimensional closure relies on the exponential kernel and commuting/toggled operator. It is not a formula for arbitrary rotations or arbitrary noncommuting dynamics.

## 4. Analytic checks

### Average probabilities and locality

Gaussian integration under the reference law, combined with the history transformation, gives unchanged diagonal blocks and off-diagonal blocks multiplied by

\[
c_y(t)=e^{-2\gamma V_y(t)}.
\]

For any joint input rho_AB, the averaged state in the toggling frame is therefore

\[
\rho_{AB}(t)=\frac{1+c_y}{2}\rho_{AB}(0)
+\frac{1-c_y}{2}(A\otimes I_B)\rho_{AB}(0)(A\otimes I_B).
\]

Both coefficients are nonnegative and sum to one. Taking the partial trace over A gives exactly rho_B(0). Transforming back from the toggling frame adds only a local unitary on A and does not change this conclusion. Thus every predetermined pulse sequence within this control class preserves Bob's unconditioned statistics, including the previously troublesome flip. This is an all-time channel calculation, not merely cancellation of the initial derivative.

The result does not claim that conditioning on inaccessible noise records is operationally allowed, or that the displayed scalar equations cover arbitrary adaptive measurements and re-preparations. A full extension to those operations requires the larger model and its record rules.

### Outcome concentration

For sustained coupling y = 1,

\[
F_t=v\tau(1-e^{-t/\tau}),\qquad
V(t)=2v\tau\big[t-\tau(1-e^{-t/\tau})\big].
\]

In the physical trajectory distribution,

\[
\mathbb E p_t=p_0,\qquad
\mathbb E\sqrt{p_t(1-p_t)}=\sqrt{p_0(1-p_0)}e^{-2\gamma V(t)}.
\]

Hence for 0 < epsilon < 1/2,

\[
\Pr\{\epsilon\le p_t\le1-\epsilon\}
\le \frac{\sqrt{p_0(1-p_0)}}{\sqrt{\epsilon(1-\epsilon)}}e^{-2\gamma V(t)}\to0.
\]

The one-time distribution converges to weights p0 at p=1 and 1-p0 at p=0. This establishes asymptotic concentration with Born weights. It does not establish exact finite-time extinction, an almost-sure permanent outcome theorem for every path, or the physical reality of this trajectory choice.

### Why the old initial obstruction is absent

Here F_0 = 0 and E xi_0 = 0. The deterministic state response begins at zero instead of starting with a fixed nonzero J. At later times, the state, xi, and memory become correlated through the same equations. Replacing xi with independent OU noise, replacing F with its late-time value immediately, or resetting the history at a flip would change the model and discard the guarantees just derived.

## 5. Physical interpretation and decision

In the published realization, coupling the system operator to auxiliary oscillator variables creates a conditional wave function with the required history dependence; the extra variables are given an actual trajectory in the Bohmian representation. A system-plus-bath quantum state by itself still does not select one physical outcome without an interpretation or additional ontology.

The requested response equation is now concrete and analytically checked within a restricted setting. It is available through established mathematics. We have not constructed the symmetry-breaking device that derives this noise law, justified its parameters or energy budget, or obtained a prediction outside the published family.

Research decision: reuse these equations as a reference construction. Do not claim them, a pulse check, or generic noise feedback as novel. The unresolved physical task is to derive a specific mechanism with an independently testable consequence, rather than adding further adjustable terms to this example.
