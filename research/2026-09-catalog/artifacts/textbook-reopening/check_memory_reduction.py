"""A stipulated two-outcome reduction law with finite noise memory.

These are mathematical checks and simulated predictions, not physical data.
The drift was designed to match uninterrupted Born outcome frequencies.
The model is not a complete physical theory and has no identified dark-matter
source. Python, NumPy and SciPy. Run directly to write the JSON results.
"""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expit, logit

RNG = np.random.default_rng(509202602)
EPS = 0.6
RATE = 1.0
N = 50000
residuals = []


def d(p, epsilon):
    return epsilon*p*(1-p)


def dprime(p, epsilon):
    return epsilon*(1-2*p)


def velocity(p, s, epsilon, rate):
    return 2*rate*s*d(p, epsilon)/(1+s*dprime(p, epsilon))


def committor(p, s, epsilon):
    return p+s*d(p, epsilon)


def logcosh(x):
    return np.logaddexp(x, -x)-np.log(2.)


def flow_potential(y, s, epsilon):
    return y-2*s*epsilon*logcosh(y/2)


def exact_flow(y, s, duration, epsilon, rate):
    """Invert the analytic between-flip flow; no time discretization."""
    target = flow_potential(y, s, epsilon)+2*rate*epsilon*s*duration
    delta_low = 2*rate*epsilon*duration/(1+epsilon)
    delta_high = 2*rate*epsilon*duration/(1-epsilon)
    lo = y+np.where(s > 0, delta_low, -delta_high)
    hi = y+np.where(s > 0, delta_high, -delta_low)
    candidate = (lo+hi)/2
    for _ in range(40):
        residual = flow_potential(candidate, s, epsilon)-target
        converged = np.abs(residual) < 2e-12
        if np.all(converged):
            break
        lo = np.where(residual < 0, candidate, lo)
        hi = np.where(residual > 0, candidate, hi)
        derivative = 1-s*epsilon*np.tanh(candidate/2)
        newton = candidate-residual/derivative
        proposal = np.where((newton >= lo) & (newton <= hi), newton, (lo+hi)/2)
        candidate = np.where(converged, candidate, proposal)
    residual = float(np.max(np.abs(flow_potential(candidate, s, epsilon)-target)))
    residuals.append(residual)
    assert residual < 2e-9, ('flow inversion', residual)
    return candidate


def evolve(y, s, duration, epsilon=EPS, rate=RATE):
    y, s = np.array(y, copy=True), np.array(s, copy=True)
    remaining = np.full(y.shape, duration, dtype=float)
    while np.any(remaining > 0):
        idx = np.flatnonzero(remaining > 0)
        waiting = RNG.exponential(1/rate, len(idx))
        segment = np.minimum(waiting, remaining[idx])
        y[idx] = exact_flow(y[idx], s[idx], segment, epsilon, rate)
        flip = waiting < remaining[idx]
        s[idx[flip]] *= -1
        remaining[idx] -= segment
    return y, s


def estimate(values):
    values = np.asarray(values, dtype=float)
    return {'mean':float(np.mean(values)),
            'standard_error':float(np.std(values, ddof=1)/np.sqrt(len(values)))}


def mean_check(values, expected, label):
    result = estimate(values)
    discrepancy = abs(result['mean']-expected)
    assert discrepancy <= 5*result['standard_error']+2e-9, (label, result, expected)
    result['expected'] = float(expected)
    result['standard_errors_from_expected'] = discrepancy/max(result['standard_error'], 1e-15)
    return result


# Analytic generator cancellation across strengths and noise signs.
generator_max = 0.
for epsilon in [0.15, 0.6, 0.85]:
    p = np.linspace(0, 1, 1001)
    for s in [-1, 1]:
        q = committor(p, s, epsilon)
        assert np.min(q) >= 0 and np.max(q) <= 1
        gen = velocity(p, s, epsilon, RATE)*(1+s*dprime(p, epsilon))
        gen += RATE*(committor(p, -s, epsilon)-q)
        generator_max = max(generator_max, float(np.max(np.abs(gen))))
assert generator_max < 1e-13

# Independent ODE integration checks the analytic between-flip flow.
ode_max = 0.
for epsilon in [0.2, 0.6, 0.8]:
    for s in [-1., 1.]:
        for p0 in [0.1, 0.45, 0.8]:
            duration = 0.7
            exact_y = exact_flow(np.array([logit(p0)]), np.array([s]),
                                np.array([duration]), epsilon, RATE)[0]
            numerical = solve_ivp(lambda t, p:velocity(p, s, epsilon, RATE),
                                  (0., duration), [p0], rtol=2e-11, atol=2e-13)
            ode_max = max(ode_max, float(abs(expit(exact_y)-numerical.y[0,-1])))
assert ode_max < 2e-10

# During a pause the coupling is off: p stays fixed while the autonomous
# telegraph noise continues. The number of flips has Poisson(rate*wait) law.
# Sampling flip parity exactly avoids an artificial reset or a frozen field.
p0 = 0.2
y0 = np.full(N, logit(p0))
s0 = RNG.choice([-1., 1.], size=N)
y_t, s_t = evolve(y0, s0, 1.)
p_t = expit(y_t)
q_t = committor(p_t, s_t, EPS)
martingale_before_pause = mean_check(q_t, p0, 'uninterrupted committor')
intermediate = estimate(p_t)
assert intermediate['mean'] < p0-10*intermediate['standard_error']

pause_results = []
late_results = []
common_parity_uniform = RNG.uniform(size=N)
for wait in [0., 0.25, 1., 3.]:
    correlation = np.exp(-2*RATE*wait)
    parity_probability = (1-correlation)/2
    s_after = s_t*np.where(common_parity_uniform < parity_probability, -1, 1)
    q_after = committor(p_t, s_after, EPS)
    # Conditional-on-stage-one prediction, plus the population identity.
    conditional_expected = p_t+correlation*s_t*d(p_t, EPS)
    check = mean_check(q_after-conditional_expected, 0., 'noise memory during pause')
    predicted = p0+(1-correlation)*(intermediate['mean']-p0)
    pause_results.append({
        'wait':wait,
        'remaining_noise_correlation':float(correlation),
        'predicted_final_probability_using_initial_Born_match':float(predicted),
        'post_pause_committor':estimate(q_after),
        'conditional_parity_check':check,
    })
    if wait in [0., 3.]:
        count = 20000
        y_late, s_late = evolve(y_t[:count], s_after[:count], 40.)
        p_late = expit(y_late)
        q_late = committor(p_late, s_late, EPS)
        late_results.append({
            'wait':wait,
            'samples':count,
            'additional_active_time':40.,
            'terminal_branch_weight':estimate(p_late),
            'terminal_committor':estimate(q_late),
            'paired_martingale_check':mean_check(q_late-q_after[:count], 0.,
                                                 'resumed long trajectory'),
            'fraction_outside_endpoint_tolerance_1e_minus_3':float(np.mean((p_late>1e-3)&(p_late<1-1e-3))),
            'mean_distance_to_nearest_endpoint':float(np.mean(np.minimum(p_late, 1-p_late))),
        })

# Other initial preparations test outcome matching away from this one example.
outcome_checks = []
for initial in [0.5, 0.8]:
    count = 20000
    yy, ss = evolve(np.full(count, logit(initial)),
                    RNG.choice([-1.,1.], size=count), 40.)
    pp = expit(yy)
    outcome_checks.append({
        'initial_weight':initial,
        'samples':count,
        'terminal_branch_weight':estimate(pp),
        'terminal_committor':mean_check(committor(pp,ss,EPS), initial, 'other preparation'),
        'fraction_outside_endpoint_tolerance_1e_minus_3':float(np.mean((pp>1e-3)&(pp<1-1e-3))),
    })

# Deliberate wrong drift: remove feedback and check that the target committor
# is no longer harmonic. This detects a mere random walk substituted for law.
wrong_generator = 2*RATE*d(p_t, EPS)*dprime(p_t, EPS)
assert np.max(np.abs(wrong_generator)) > 1e-3

result = {
    'status':'all checks passed; simulated predictions only',
    'model_status':'unreviewed, reverse-engineered two-outcome law; no novelty or dark-matter claim',
    'epsilon':EPS,
    'flip_rate':RATE,
    'noise_correlation_time':1/(2*RATE),
    'initial_weight':p0,
    'initial_noise':'stationary symmetric and independent of the preparation',
    'stage_one_active_time':1.,
    'samples_stage_one':N,
    'generator_residual':generator_max,
    'analytic_flow_vs_ODE_error':ode_max,
    'maximum_analytic_flow_inversion_residual':max(residuals),
    'intermediate_branch_weight':intermediate,
    'uninterrupted_committor_check':martingale_before_pause,
    'pause_protocol':pause_results,
    'late_trajectory_checks':late_results,
    'other_preparations':outcome_checks,
    'wrong_drift_detected':True,
    'limitations':['No microscopic origin for the added physical noise or drift.',
                   'Almost-sure collapse is an infinite-time statement; finite runs retain tails.',
                   'No complete entangled, spatial, energy-conserving, or relativistic theory.',
                   'No fit to experimental data or experimental exclusion derived here.'],
}
Path(__file__).with_name('memory_reduction_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result, indent=2))
