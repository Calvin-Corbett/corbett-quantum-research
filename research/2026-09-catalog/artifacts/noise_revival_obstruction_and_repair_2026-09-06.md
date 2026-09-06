# A finite-memory noise mechanism: obstruction, repair, and stopping point

6 September 2026. Calvin Corbett directed the question and the instruction to pursue the branch through its failures. The assistant performed the source checks, calculations and verification. **Unreviewed research note. No physical discovery, solution of measurement, or established priority is claimed.**

## Plain-language result

I pursued a concrete version of our idea: a particle has an actual position and is continually driven by noise that remembers its recent past. The strongest version tries to generate quantum behavior from that motion, rather than supplying the quantum wavefunction first.

That simple version fails a basic test. An ideal quantum oscillator returns to its original position distribution after one cycle. The proposed noise-driven particle acquires an additional spread that remains large when the noise memory becomes short. I derived an exact bound showing that ordinary correlations in its initial hidden variables cannot remove the fresh noise responsible for the discrepancy.

I then investigated repairs. A feedback force can preserve the desired quantum distribution exactly in a declared regular setting. However, the feedback uses the wavefunction's probability density as an input. The same construction can preserve other chosen probability densities, so its success does not identify quantum physics as the answer. It also does not force arbitrary initial populations in disconnected regions to acquire the correct relative weights.

The simple autonomous-noise derivation is rejected in the scope below. The repaired model survives as a mathematical representation on its stated domain, but is not a source-derived theory. The useful result is a concrete rejection test and a precise account of what the successful-looking repair assumes.

## 1. Research decisions and prior work

Adding actual particle positions while retaining the wavefunction enters established hidden-variable territory. Merely choosing different trajectories is not an original mechanism: [Deotto and Ghirardi, Bohmian Mechanics Revisited](https://arxiv.org/abs/quant-ph/9704021), construct alternatives with the same relation to quantum predictions. I did not simulate such alternatives as a novelty claim.

I instead examined a proposed physical origin for the trajectories. [Gökler, A local phase space stochastic quantization? (2022)](https://arxiv.org/html/2204.03567v1), Eq. (2.26), proposes position and velocity variables driven by Ornstein–Uhlenbeck noise. Conjectures 1 and 2 ask whether its position process approaches quantum stochastic processes as the noise correlation time shrinks. This is direct prior overlap with our noise idea. The oscillator calculation below tests those equations with the same specified harmonic potential. The preprint leaves its approximation norm unspecified; our conclusion explicitly concerns approximation of position distributions at ordinary fixed times.

Searches made before numerical verification included the paper's identifier and title with “counterexample,” “criticism,” “harmonic oscillator,” and “revival,” and broader searches for colored-noise stochastic mechanics. No directly matching published oscillator-return counterexample was located. That does not establish novelty. No author was contacted and no public repository was changed.

The feedback and relaxation repairs were also checked against stochastic-mechanics and Langevin literature. Their general mechanisms are known; their exact specialization here has not received an independent priority review. Ordinary classical noise degrading a quantum revival is also known. Our target is stronger: a noise law proposed to generate the nominally isolated quantum dynamics itself.

## 2. The autonomous-noise candidate

Let omega, beta and epsilon be positive. Consider

\[
dX=(V+\epsilon A)\,dt,\qquad
dV=-\omega^2X\,dt,\qquad
dA=-\beta A\,dt+\beta\,dW.
\tag{1}
\]

Here X is actual position, V is the model's additional mechanical variable, and A is the noise. V must not silently be identified with the full derivative of X, which is V+epsilon A. The calculations below use position distributions, not a contested identification of hidden velocity with measured momentum.

W is standard Brownian motion with increments of variance dt. Stationary A has

\[
\operatorname{Var}(A)=\beta/2,\qquad
\mathbb E[A(t)A(s)]=(\beta/2)e^{-\beta|t-s|}.
\tag{2}
\]

These follow directly from the SDE and fix the normalization. The correlation time is 1/beta. For comparison with the proposed quantum limit, epsilon squared is hbar/m and remains fixed as beta increases. Choosing instead a fixed OU variance would give a different limit.

Allow an arbitrary joint law of (X0,V0,A0), and arbitrary additional information in the initial past. Require only that the future Brownian increments are independent of that initial information. This permits correlations with earlier noise but excludes knowing or imposing the future innovations in advance.

## 3. Exact finite-time obstruction

The noiseless oscillator's period is T=2 pi/omega. Solving the linear X,V equations gives

\[
X(T)=X_0+\epsilon\int_0^T\cos[\omega(T-s)]A(s)\,ds.
\tag{3}
\]

Solving A and interchanging the integrals gives the sharper decomposition

\[
X(T)=X_0+c_\beta A_0+Z_\beta,
\qquad
c_\beta=\frac{\epsilon\beta(1-e^{-\beta T})}{\beta^2+\omega^2},
\tag{4}
\]

where Z_beta is a centered Gaussian independent of all the initial information. With r=T-u its stochastic-integral kernel is

\[
K_\beta(r)=\frac{\epsilon\beta}{\beta^2+\omega^2}
\left[\beta\cos(\omega r)+\omega\sin(\omega r)-\beta e^{-\beta r}\right],
\quad
Q_\beta=\operatorname{Var}(Z_\beta)=\int_0^T K_\beta(r)^2\,dr.
\tag{5}
\]

The kernel is not identically zero: near zero it equals epsilon beta r plus higher-order terms. Thus Q_beta is strictly positive for all positive finite parameters. A useful closed form is

\[
Q_\beta=\epsilon^2\left[
\frac{\beta^2T}{2(\beta^2+\omega^2)}
-\frac{\beta^3}{(\beta^2+\omega^2)^2}
\left(z+\frac{z^2}{2}\right)\right],\quad z=1-e^{-\beta T}.
\tag{6}
\]

In particular,

\[
\lim_{\beta\to\infty}Q_\beta=\epsilon^2T/2.
\tag{7}
\]

**The error does not vanish in the proposed short-memory limit.** This result follows from the exact finite-beta equations; no interchange of stochastic-acceleration limits is used.

### Quantum comparison

For the usual isolated harmonic oscillator, En=hbar omega(n+1/2). Consequently evolution through T multiplies every energy eigenstate by -1, so every initial quantum position distribution returns to itself. This includes mixed states. It does not mean an unobserved individual stochastic trajectory must return to its initial position.

The ground-state position law is centered Gaussian with variance

\[
s_0^2=\frac{\hbar}{2m\omega}.
\tag{8}
\]

For stationary A independent of the initial mechanical state, the full added variance in (3) is

\[
R_\beta=\epsilon^2\left[
\frac{\beta^2T}{2(\beta^2+\omega^2)}
-\frac{\beta^3(1-e^{-\beta T})}{(\beta^2+\omega^2)^2}
\right].
\tag{9}
\]

It also follows by integrating covariance (2) twice against the cosine. For an initially ground-state position distribution and epsilon squared=hbar/m,

\[
\frac{\operatorname{Var}X(T)}{s_0^2}
\longrightarrow 1+2\pi\simeq7.2832.
\tag{10}
\]

This is a variance ratio, not a standard-deviation ratio or experimental measurement.

### Stronger bound: initial correlations cannot repair the ground state

Equation (4) says the final position law is a mixture of Gaussians of identical variance Q_beta, whatever the initial law is. A Gaussian with that variance puts the largest possible mass in [-s0,s0] when centered at zero. Averaging over other centers cannot increase that maximum. Therefore

\[
\Pr(|X(T)|\le s_0)\le
\operatorname{erf}\left(\frac{s_0}{\sqrt{2Q_\beta}}\right).
\tag{11}
\]

The quantum ground-state probability for the same interval is erf(1/sqrt(2)), approximately 0.682689. In the short-memory limit the candidate's upper bound is approximately 0.310064. The disagreement in this one finite-width interval is **at least 0.372625**, or 37.26 percentage points.

This bound needs neither Gaussian initial conditions nor finite initial moments. It survives arbitrary initial correlations so long as future Brownian innovations remain independent of the past. It is also a lower bound on total-variation distance from the target quantum ground-state position law. No early position measurement is inserted; the comparison uses separate, identically prepared ensembles measured at the chosen final time. Thus it does not confuse unmeasured trajectory correlations with sequential measurement statistics.

### Numerical values

Units here are hbar=m=omega=1, so s0 squared=1/2.

| beta/omega | Variance ratio, independent stationary noise | Minimum interval-probability discrepancy, arbitrary initial correlations |
|---:|---:|---:|
| 0.1 | 1.0613 | Bound not informative |
| 0.5 | 2.1036 | 0.00723 |
| 1 | 3.6425 | 0.20072 |
| 3 | 6.1149 | 0.33229 |
| 10 | 7.0249 | 0.36394 |
| 100 | 7.2626 | 0.37191 |
| Short-memory limit | 7.2832 | 0.37263 |

The two columns have different premises, as their labels state. A noninformative lower bound at long memory is not evidence the model then reproduces quantum mechanics.

**Scoped conclusion:** (1) cannot approximate the fixed harmonic-oscillator ground-state position law at T in total variation, or in any weak-convergence sense that preserves probabilities of this continuity interval, as beta tends to infinity. It therefore cannot supply the proposed universal approximation to quantum position processes under the same potential. This is a candidate obstruction for those explicit equations and those physically meaningful approximation requirements; it is not a no-go theorem for all noise-based physics.

## 4. Repair attempts carried further

### A. Change the initial hidden correlations

Already covered by (11). Correlations with the past can change the distribution of X0+c_beta A0, but cannot remove the independent Gaussian convolution Z_beta. Letting initial variables depend on future innovations would change a stated assumption and the path law; it is not an ordinary choice of initial correlations.

### B. Reverse, delay, or reshape external stationary noise

For any centered stationary external noise independent of the initial mechanical state, with integrable covariance C and spectral density S, the added variance is

\[
R=\frac{\epsilon^2}{2\pi}\int_{\mathbb R}S(\Omega)
\left|\int_0^T\cos(\omega s)e^{i\Omega s}ds\right|^2d\Omega.
\tag{12}
\]

The finite-time filter is a nonzero analytic function with isolated real zeros. A nonzero integrable spectral density cannot put all its weight on those zeros. Hence R>0. This rules out restoring an exact return through nonzero stationary broadband external noise in this additive model. A nonzero delayed or sign-reversed combination with such a spectrum remains subject to the same test.

Discrete spectral lines or noise specially conditioned over the experimental interval fall outside this statement. Very small noise can make a small discrepancy, but shrinking the amplitude abandons the fixed nonzero diffusion scale of the proposed quantum limit. None of this excludes classical noise causing partial revivals of already-quantum open systems; that is a different claim.

### C. Impose a whole-history cancellation

There is a real mathematical escape. Let J be the noise integral in (3), omitting epsilon. For a Gaussian A with covariance C, set

\[
A^{\rm bridge}(t)=A(t)-\frac{\operatorname{Cov}(A(t),J)}{\operatorname{Var}J}\,J.
\tag{13}
\]

Then its corresponding integral is exactly zero, and its covariance is the positive-semidefinite conditional covariance

\[
C^{\rm bridge}(s,t)=C(s,t)-
\frac{\operatorname{Cov}(A(s),J)\operatorname{Cov}(A(t),J)}{\operatorname{Var}J}.
\tag{14}
\]

This restores the return by explicitly building that return into the noise law. Gaussian bridges under linear constraints are established mathematics; see [Görgens (2013)](https://arxiv.org/abs/1302.4186). A bridge may also be generated with a forward, time-dependent conditioned drift when its target is prescribed; an all-at-once formula is not automatically retrocausation.

The construction gives no law selecting the constraints needed for arbitrary potentials, preparations and detector interactions, nor the correct intermediate quantum distributions. It is an engineered return condition, not an independent derivation of quantum dynamics or the Born rule.

### D. Add ordinary linear damping

A stable, controllable linear Langevin system with additive Gaussian innovations has a unique Gaussian stationary distribution. One can tune its parameters to match a ground-state width, but one fixed such law cannot also preserve the non-Gaussian position distributions of excited stationary states. This is a failure of that linear-Gaussian repair, not a prohibition on nonlinear or state-dependent physics.

### E. Let the fluctuations respond to the quantum state

This repair works at the probability-equation level. Let rho(x,t)>0 and u(x,t) be a smooth prescribed density and velocity satisfying

\[
\partial_t\rho=-\partial_x(\rho u).
\tag{15}
\]

For quantum input, choose rho=|psi| squared and u=j/rho. Define vA=beta/2 and

\[
dX=[u(X,t)+\epsilon A]dt,
\qquad
dA=\left[-\beta A+\epsilon v_A\partial_x\log\rho(X,t)\right]dt+\beta dW.
\tag{16}
\]

This is a new stipulated equation relative to (1), not a derivation of (1). Its auxiliary fluctuation is no longer autonomous OU noise and does not generally retain a pure OU temporal autocorrelation. X remains driven through a continuous auxiliary variable; memory is carried in that variable.

Let pi(a) be the centered Gaussian of variance vA. Direct substitution in the joint Fokker–Planck equation proves

\[
f(x,a,t)=\rho(x,t)\pi(a)
\tag{17}
\]

is a solution: ordinary u transports rho; OU damping and diffusion preserve pi; and the remaining two terms cancel,

\[
-\epsilon a\,\partial_x\rho\,\pi
-\epsilon v_A\,\partial_x\rho\,\partial_a\pi=0.
\tag{18}
\]

With well-posed dynamics and this initial joint distribution, the X marginal stays exactly rho. This is stronger than an oscillator-width fit: the identity holds for every smooth positive rho,u satisfying (15). The usual multidimensional version follows by summing these cancellations over coordinates with independent auxiliary Gaussians and their corresponding coefficients. It is generally a configuration-space law, not a proof of local mediation in physical space for entangled particles.

For a stationary Gaussian ground state, u=0 and the score is -x/s0 squared. Equation (16) is a stable linear system with stationary covariance diag(s0 squared,beta/2). The covariance identity and a time-dependent free-Gaussian case were checked independently below.

The short-memory elimination formally gives

\[
dX=\left[u+\frac{\epsilon^2}{2}\partial_x\log\rho\right]dt+\epsilon dW,
\tag{19}
\]

the familiar Nelson-type drift when epsilon squared=hbar/m. This limit is identified formally here, not proved for arbitrary singular wavefunctions.

**What the repair does not derive:** the wavefunction, its evolution, the choice rho=|psi| squared, the physical origin of W, or a universal detector interaction. Inverse construction of stochastic dynamics for target distributions is established methodology; related time-dependent Langevin analysis appears in [Feng, Zuo and Li](https://arxiv.org/abs/2402.01036). The particular formula (16) is checked here but is not presented as an established original research result.

The identity also reveals why probability preservation alone cannot identify nature's law: (16) can be built for non-quantum target densities too. It becomes a physical proposal only after its density-dependent force is independently justified or explicitly adopted as a new fundamental postulate.

## 5. Does the repaired noise automatically produce the Born distribution?

Not for all initial states. This must be distinguished from preserving the Born distribution once present.

Take the first excited oscillator in units hbar=m=omega=1:

\[
\rho_1(x)=\frac{2}{\sqrt\pi}x^2e^{-x^2},\qquad
u=0,\qquad \partial_x\log\rho_1=2/x-2x.
\tag{20}
\]

The node x=0 is a singular boundary for (16). On either half-line the effective potential -log rho1 diverges at the node and at infinity. To show that a continuous trajectory cannot cross the node, use

\[
\mathcal H(x,a)=\frac{a^2}{2v_A}-\log\rho_1(x)+C\ge0,
\tag{21}
\]

with a constant C making it nonnegative. Itô's formula cancels the position-force terms and gives

\[
d\mathcal H=
\left[-\frac{\beta a^2}{v_A}+\frac{\beta^2}{2v_A}\right]dt
+\frac{\beta a}{v_A}dW.
\tag{22}
\]

Stopping when H reaches a large level n bounds that hitting probability up to time t by (H0+beta t)/n. Taking n to infinity excludes finite-time access to the infinite barrier, for finite-energy initial points; integration gives the corresponding statement for appropriate initial laws. This supplies a stationary-nodal example, not a theorem on all moving quantum nodes.

For every w between zero and one,

\[
f_w(x,a)=
\begin{cases}
2w\rho_1(x)\pi(a),&x<0,\\
2(1-w)\rho_1(x)\pi(a),&x>0,
\end{cases}
\tag{23}
\]

is stationary on the two invariant half-line components. Multiplying density by a constant within a component leaves its logarithmic derivative unchanged. The left population stays w; quantum equilibrium requires w=1/2. Noise and finite auxiliary memory do not change the weight of a component they cannot leave.

**Therefore (16) is not a universal mechanism for attracting arbitrary initial distributions to Born weights.** A suitable earlier preparation or mixing stage could establish those weights before the components become separated; the calculation does not exclude that possibility. It shows the preparation question remains physical work to do.

This general problem is already recognized for Nelson dynamics. [Hardel, Hervieux and Manfredi (2023), discussion around Figs. 9–10](https://arxiv.org/pdf/2305.04084), analyze the first excited oscillator's nodal barrier and warn that finite-step numerics can spuriously cross it. I therefore did not use a trajectory simulation to claim mixing across this node. Our extension above checks the same obstruction for the declared finite-memory kinetic repair, not a newly discovered general nodal phenomenon.

## 6. Measurement and evidence boundaries

An actual position supplies a candidate definite variable, but this note does not construct an entire measuring apparatus or establish a universal relativistic theory. Extending (16) formally to a joint configuration is not by itself a proof of global existence through arbitrary moving nodes, all measurement continuations, or no-signaling for every possible new reader.

The successful probability identity is not evidence that its auxiliary variable can be observed without disturbance. The multi-time measurement issue must be treated with explicit apparatus dynamics; [Derakhshani and Bacciagaluppi](https://arxiv.org/abs/2208.14189) discuss this distinction in stochastic mechanics. We do not interpret an unmeasured trajectory correlation as a new measurable prediction.

The primary obstruction (11), however, is already a one-time position-distribution disagreement. A proposed derivation of standard quantum position measurements must address it, or explicitly replace the position-readout interface too.

This comparison does not make quantum mechanics an untouchable axiom. A replacement theory may predict deviations. The calculation rejects the stated claim of recovering the same isolated-oscillator quantum dynamics; it does not independently establish experimental exclusion of an entire alternative theory. No apparatus model, laboratory data fit, or experimental uncertainty analysis was performed here. Treating these equations as a deliberately different physical theory would require that additional work, including a justified noise scale and readout rule.

## 7. Verdict and precise stopping point

| Attempt | Result | Research decision |
|---|---|---|
| Classical phase-space motion plus autonomous OU noise | Finite-time position-distribution obstruction; discrepancy survives short memory | Reject as a universal derivation in the stated scope |
| Arbitrary correlations with initial hidden variables | Independent future innovations still give the finite-window bound | Does not repair the ground-state test |
| Stationary broadband reversed/delayed noise | Nonzero filtered variance remains | No exact return in the stated additive independent-noise class |
| Whole-history bridge | Can impose a desired return | Prescribes the property to be explained; no universal physical law supplied |
| Fixed linear damping | Can fit one Gaussian stationary law | Does not recover all quantum stationary states |
| Wavefunction-dependent finite-memory feedback | Exact density-preservation identity in a regular domain | Viable mathematical repair; physical source and universal completion unestablished |
| Noise as a universal Born-weight attractor | Explicit invariant nodal-sector counterexamples | No universal attraction from arbitrary initial distributions |

**The next missing item is a physical interaction law that produces the required state dependence and preparation statistics, without choosing them only to fit the target.** Neither a longer noise record, a higher-order correlation function, nor the formal existence of a probability-preserving drift determines that law.

At this point further parameter scans of these equations would not resolve the missing mechanism. I cannot derive or select it from the supplied evidence. The branch has reached a defensible stopping point: an exact obstacle, a checked repair, and an explicit demonstration of why that repair is insufficient as an independent derivation. The oscillator obstruction is a candidate result worth specialist scrutiny; its novelty and interpretation have not been independently established.

## 8. Verification record

No laboratory experiment or trajectory Monte Carlo was run. Verification compared closed-form variances, stochastic-kernel quadrature, covariance ODEs, matrix-exponential transfer coefficients and an independent covariance double integral. It also checked non-unit parameter choices, correlated initial covariance examples, zero-noise behavior, stationary and time-dependent feedback identities, and deliberately omitted, inverted and mis-scaled feedback terms.

The numerical checks support the algebra; they do not establish research priority or physical truth. The invariant-node statement rests on the displayed stopped-energy proof, not on numerical crossings or the normalization checks in the script.

The complete executable verification code and its output follow. Copy the Python block into a file and run it with NumPy and SciPy installed. This is sufficient to reproduce the reported numerical values.

## Reproduction code

```python
"""Deterministic checks of the equations in the accompanying research note.

Requires NumPy and SciPy. No experimental data and no trajectory Monte Carlo.
Units in reported examples: hbar = m = omega = 1.
"""
import json
import math
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from scipy.special import erf


def formulas(beta, omega=1.0, eps=1.0):
    T = 2 * math.pi / omega
    d = beta * beta + omega * omega
    z = -math.expm1(-beta * T)
    c = eps * beta * z / d
    stationary = eps**2 * (beta**2*T/(2*d) - beta**3*z/d**2)
    innovation = stationary - c*c*beta/2
    return T, c, stationary, innovation


def covariance_ode(beta, omega=1.0, eps=1.0):
    M = np.array([[0., 1., eps], [-omega**2, 0., 0.], [0., 0., -beta]])
    B = np.array([0., 0., beta])
    T = 2 * math.pi / omega
    def rhs(t, flat):
        S = flat.reshape(3, 3)
        return (M @ S + S @ M.T + np.outer(B, B)).ravel()
    sol = solve_ivp(rhs, [0., T], np.zeros(9), method='Radau',
                    rtol=2e-10, atol=2e-12)
    assert sol.success
    return M, sol.y[:, -1].reshape(3, 3)


def innovation_quadrature(beta, omega=1.0, eps=1.0):
    T = 2 * math.pi / omega
    d = beta*beta + omega*omega
    def kernel(r):
        return eps*beta*(beta*math.cos(omega*r) + omega*math.sin(omega*r)
                         - beta*math.exp(-beta*r))/d
    points = [p for p in [1/beta, 10/beta] if p < T]
    return quad(lambda r: kernel(r)**2, 0, T, points=points,
                epsabs=2e-12, epsrel=2e-12)[0]


def main():
    rng = np.random.default_rng(20260906)
    rows = []
    residuals = []
    s02 = .5
    quantum_window = float(erf(1/math.sqrt(2)))
    for beta in [.1, .5, 1., 3., 10., 100., 1000.]:
        T, c, Vstat, Vnew = formulas(beta)
        quadrature = innovation_quadrature(beta)
        M, Q = covariance_ode(beta)
        transfer = expm(M*T)[0]
        residuals += [abs(quadrature-Vnew), abs(Q[0, 0]-Vnew),
                      float(np.max(np.abs(transfer-np.array([1., 0., c]))))]
        assert np.allclose(Q, Q.T, atol=2e-10)
        assert np.linalg.eigvalsh(Q).min() > -2e-9
        assert abs(quadrature-Vnew) < 2e-9
        assert abs(Q[0, 0]-Vnew) < 2e-8
        assert np.allclose(transfer, [1, 0, c], atol=2e-10)
        model_window_cap = float(erf(math.sqrt(s02/(2*Vnew))))
        rows.append(dict(beta_over_omega=beta,
                         stationary_added_variance=Vstat,
                         fresh_innovation_variance=Vnew,
                         independent_ground_variance_ratio=(s02+Vstat)/s02,
                         window_probability_gap_bound=max(0., quantum_window-model_window_cap)))

    # Check the formulas away from the dimensionless omega=epsilon=1 examples.
    for beta, omega, eps in [(.4, 2.3, .7), (7., .6, 1.9), (2., 1.7, .2)]:
        T, c, Vs, Vn = formulas(beta, omega, eps)
        M, Q = covariance_ode(beta, omega, eps)
        Vq = innovation_quadrature(beta, omega, eps)
        assert abs(Q[0, 0]-Vn) < 2e-8
        assert abs(Vq-Vn) < 2e-9
        assert np.allclose(expm(M*T)[0], [1., 0., c], atol=2e-10)
        residuals.extend([abs(Q[0, 0]-Vn), abs(Vq-Vn)])

    # Arbitrary initial Gaussian correlations cannot cancel fresh innovations.
    beta = 10.
    T, c, _, Vnew = formulas(beta)
    M, Q = covariance_ode(beta)
    E = expm(M*T)
    lower_bound_slacks = []
    for _ in range(40):
        R = rng.normal(size=(3, 3))
        S = R @ R.T
        S *= s02/S[0, 0]
        final = E @ S @ E.T + Q
        slack = final[0, 0] - Vnew
        assert slack >= -2e-9
        lower_bound_slacks.append(float(slack))

    # Genuine negative control: suppressing noise removes the obstruction.
    _, Qzero = covariance_ode(3., eps=0.)
    assert abs(Qzero[0, 0]) < 1e-14

    # Independent stationary OU covariance double-integral reduction.
    for beta in [.5, 3., 10.]:
        T, _, Vstat, _ = formulas(beta)
        def outer(t):
            inner = quad(lambda s: math.exp(-beta*(t-s))*math.cos(s),
                         0, t, epsabs=1e-11)[0]
            return beta * math.cos(t) * inner
        direct = quad(outer, 0, T, epsabs=2e-10)[0]
        assert abs(direct-Vstat) < 2e-9
        residuals.append(abs(direct-Vstat))

    # The feedback repair has exactly the intended stationary covariance.
    repair_residuals = []
    sabotage_residuals = []
    for beta in [.1, 1., 10., 100.]:
        S = np.diag([s02, beta/2])
        B = np.array([0., beta])
        for factor in [1., 0., -1., .9]:
            M = np.array([[0., 1.], [-factor*beta/(2*s02), -beta]])
            residual = np.max(np.abs(M@S + S@M.T + np.outer(B, B)))
            if factor == 1.:
                repair_residuals.append(float(residual))
                assert residual < 1e-12
                assert np.linalg.eigvals(M).real.max() < 0
            else:
                sabotage_residuals.append(float(residual))
                assert residual > 1e-4

    # Test the full time-dependent Fokker-Planck identity, not only equilibrium.
    # A freely spreading Gaussian wavepacket: mean .37*t, variance (1+t*t)/2.
    fp_residuals, broken_fp = [], []
    for _ in range(200):
        t = rng.uniform(.01, 2.)
        x, a = rng.normal(size=2)
        beta = rng.uniform(.2, 5.)
        V = beta/2
        s2 = (1+t*t)/2
        q = x-.37*t
        score = -q/s2
        u = .37+t*q/(2*s2)
        ux = t/(2*s2)
        lhs = -t/(2*s2)+q*.37/s2+q*q*t/(2*s2*s2)
        def relative_rhs(factor):
            f = -beta*a + factor*V*score
            return (-ux-(u+a)*score+beta + f*a/V
                    + .5*beta*beta*(a*a/(V*V)-1/V))
        fp_residuals.append(abs(relative_rhs(1.)-lhs))
        broken_fp.append(abs(relative_rhs(0.)-lhs))
    assert max(fp_residuals) < 2e-12
    assert max(broken_fp) > .1

    # The n=1 oscillator density and any independently weighted nodal sectors
    # have the same score 2/x-2*x away from zero. Their sector masses differ.
    rho1 = lambda x: 2*x*x*math.exp(-x*x)/math.sqrt(math.pi)
    norm = quad(rho1, -np.inf, np.inf)[0]
    left = quad(rho1, -np.inf, 0)[0]
    assert abs(norm-1.) < 1e-12 and abs(left-.5) < 1e-12
    nodal_cases = []
    for w in [.1, .5, .9]:
        weighted_norm = 2*w*left + 2*(1-w)*(norm-left)
        assert abs(weighted_norm-1.) < 1e-12
        nodal_cases.append(dict(left_sector_mass=w,
                                born_left_sector_mass=.5,
                                integrated_normalization=weighted_norm))

    out = dict(status='all checks passed; numerical verification, not experiment',
               units=dict(hbar=1, mass=1, omega=1),
               cases=rows, maximum_cross_method_residual=max(residuals),
               minimum_correlated_initial_variance_slack=min(lower_bound_slacks),
               maximum_repair_stationary_residual=max(repair_residuals),
               maximum_repair_time_dependent_residual=max(fp_residuals),
               minimum_detected_feedback_sabotage=min(sabotage_residuals),
               missing_feedback_maximum_fp_residual=max(broken_fp),
               nodal_sector_stationary_examples=nodal_cases,
               white_limit=dict(fresh_variance=math.pi,
                  independent_ground_variance_ratio=1+2*math.pi,
                  quantum_window_probability=quantum_window,
                  model_window_probability_cap=float(erf(1/math.sqrt(4*math.pi))),
                  window_gap=quantum_window-float(erf(1/math.sqrt(4*math.pi)))))
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
```

## Recorded verification output

```json
{
  "status": "all checks passed; numerical verification, not experiment",
  "units": {
    "hbar": 1,
    "mass": 1,
    "omega": 1
  },
  "cases": [
    {
      "beta_over_omega": 0.1,
      "stationary_added_variance": 0.030647557977010114,
      "fresh_innovation_variance": 0.030540885414930993,
      "independent_ground_variance_ratio": 1.0612951159540203,
      "window_probability_gap_bound": 0.0
    },
    {
      "beta_over_omega": 0.5,
      "stationary_added_variance": 0.5517756441790604,
      "fresh_innovation_variance": 0.5151580599308939,
      "independent_ground_variance_ratio": 2.103551288358121,
      "window_probability_gap_bound": 0.00722608410606973
    },
    {
      "beta_over_omega": 1.0,
      "stationary_added_variance": 1.3212631874778236,
      "fresh_innovation_variance": 1.196729612242956,
      "independent_ground_variance_ratio": 3.642526374955647,
      "window_probability_gap_bound": 0.20072367481686215
    },
    {
      "beta_over_omega": 3.0,
      "stationary_added_variance": 2.557433389989165,
      "fresh_innovation_variance": 2.4224333917475165,
      "independent_ground_variance_ratio": 6.11486677997833,
      "window_probability_gap_bound": 0.3322901048141549
    },
    {
      "beta_over_omega": 10.0,
      "stationary_added_variance": 3.0124581708907865,
      "fresh_innovation_variance": 2.9634433684204406,
      "independent_ground_variance_ratio": 7.024916341781573,
      "window_probability_gap_bound": 0.3639390305156155
    },
    {
      "beta_over_omega": 100.0,
      "stationary_added_variance": 3.1312805254372593,
      "fresh_innovation_variance": 3.1262815252872795,
      "independent_ground_variance_ratio": 7.262561050874519,
      "window_probability_gap_bound": 0.3719064006128596
    },
    {
      "beta_over_omega": 1000.0,
      "stationary_added_variance": 3.140589514000278,
      "fresh_innovation_variance": 3.1400895150002768,
      "independent_ground_variance_ratio": 7.281179028000556,
      "window_probability_gap_bound": 0.37255487786536406
    }
  ],
  "maximum_cross_method_residual": 9.663381206337363e-13,
  "minimum_correlated_initial_variance_slack": 0.3490779591406379,
  "maximum_repair_stationary_residual": 0.0,
  "maximum_repair_time_dependent_residual": 1.887379141862766e-15,
  "minimum_detected_feedback_sabotage": 0.0049999999999999975,
  "missing_feedback_maximum_fp_residual": 4.803425666540079,
  "nodal_sector_stationary_examples": [
    {
      "left_sector_mass": 0.1,
      "born_left_sector_mass": 0.5,
      "integrated_normalization": 1.0000000000000018
    },
    {
      "left_sector_mass": 0.5,
      "born_left_sector_mass": 0.5,
      "integrated_normalization": 1.0000000000000022
    },
    {
      "left_sector_mass": 0.9,
      "born_left_sector_mass": 0.5,
      "integrated_normalization": 1.0000000000000027
    }
  ],
  "white_limit": {
    "fresh_variance": 3.141592653589793,
    "independent_ground_variance_ratio": 7.283185307179586,
    "quantum_window_probability": 0.6826894921370859,
    "model_window_probability_cap": 0.3100642654488372,
    "window_gap": 0.37262522668824866
  }
}
```
