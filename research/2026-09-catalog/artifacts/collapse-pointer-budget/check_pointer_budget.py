"""Conditional white-noise CSL benchmark; no experimental data or novelty claim.

Run with Python containing NumPy and SciPy. Writes pointer_budget_results.json.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import expit
from scipy.stats import norm


def dominant_fraction(tau, epsilon=0.01):
    """Equal starting weights; occupancy at a deadline, not first passage."""
    if tau == 0:
        return 0.0
    threshold = math.log((1 - epsilon) / epsilon)
    sd = math.sqrt(8 * tau)
    return float(norm.sf((threshold - 4*tau)/sd)
                 + norm.cdf((-threshold - 4*tau)/sd))


def exact_average(p0, tau, observable):
    """Quadrature over exact physical-measure log-odds distribution."""
    ell0 = math.log(p0 / (1 - p0))
    sd = math.sqrt(8 * tau)
    total = 0.0
    for weight, sign in [(p0, 1), (1-p0, -1)]:
        mu = ell0 + sign * 4*tau
        total += weight * quad(
            lambda z: norm.pdf(z)*observable(mu + sd*z),
            -12, 12, epsabs=1e-12, epsrel=1e-12)[0]
    return total


def rate(positions, signed_masses, r=1.0):
    """lambda=m0=1; point mass difference between two branches."""
    x = np.asarray(positions)
    q = np.asarray(signed_masses)
    kernel = np.exp(-((x[:, None]-x[None, :])**2)/(4*r*r))
    return float(q @ kernel @ q / 2)


root = brentq(lambda tau: dominant_fraction(tau)-.99, .01, 20)
moment_errors = []
for p0 in [.2, .5, .8]:
    for tau in [.1, 1, 5]:
        n = exact_average(p0, tau, lambda ell: 1.)
        p = exact_average(p0, tau, expit)
        # sqrt(p(1-p)), evaluated stably from log odds.
        c = exact_average(p0, tau, lambda ell: math.exp(
            -.5*(np.logaddexp(0., ell)+np.logaddexp(0., -ell))))
        moment_errors.append(max(abs(n-1), abs(p-p0),
            abs(c-math.sqrt(p0*(1-p0))*math.exp(-tau))))
assert max(moment_errors) < 1e-10

single = rate([0, 10], [1, -1])
compact = rate([0, 10], [1000, -1000])
assert abs(compact/single - 1e6) < 1e-8
assert rate([0, 10, 25], [1, -1, 0]) == single
assert rate([0, 10], [0, 0]) == 0
ramp_exposure = quad(lambda u: root*u*u, 0, 1)[0]
assert abs(ramp_exposure-root/3) < 1e-12

results = {
    'status': 'Conditional mathematical benchmark; no data; no novelty established',
    'assumptions': ['white-noise mass-proportional CSL trajectory law',
        'two narrow branches; no branch mixing',
        'deterministic branch mass profiles', 'p0=0.5 for deadline results'],
    'tau_definition': 'integral gamma(t) dt; ensemble coherence ratio = exp(-tau)',
    'epsilon_branch_weight': .01,
    'target_fraction_at_deadline': .99,
    'required_tau': root,
    'visibility_at_required_tau': math.exp(-root),
    'fraction_at_tau_one': dominant_fraction(1),
    'ramp_at_same_final_rate_and_deadline': {
        'tau': ramp_exposure,
        'fraction_dominant': dominant_fraction(ramp_exposure),
        'required_final_gamma_times_T': 3*root},
    'compact_1000_mass_units_rate_ratio': compact/single,
    'max_quadrature_moment_error': max(moment_errors),
    'moment_cases': len(moment_errors),
    'warning': 'Finite-time dominance is not exact extinction or permanent absorption.'
}
Path(__file__).with_name('pointer_budget_results.json').write_text(
    json.dumps(results, indent=2)+'\n')
print(json.dumps(results, indent=2))
