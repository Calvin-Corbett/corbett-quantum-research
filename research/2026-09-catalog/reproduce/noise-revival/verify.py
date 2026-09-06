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
