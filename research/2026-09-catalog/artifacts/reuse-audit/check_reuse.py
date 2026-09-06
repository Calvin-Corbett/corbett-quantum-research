"""Audit a stipulated telegraph reduction model; no experimental data.

Exact event integration of fresh preparations reusing a persistent field.
Independent histories, rather than correlated trials pooled as independent,
provide the sampling errors. No outcome is drawn from a Born probability.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import betainc

rng = np.random.default_rng(2026090504)


def absorb(initial, signs):
    p = np.full(len(signs), initial, dtype=float)
    s = np.array(signs, copy=True)
    for _ in range(10000):
        idx = np.flatnonzero((p > 0) & (p < 1))
        if len(idx) == 0:
            assert np.all(s == 2*p-1)
            return p, s
        pi, si = p[idx], s[idx]
        hit = np.where(si > 0, -np.log(pi), -np.log1p(-pi))
        flip = rng.exponential(size=len(idx))
        reaches = hit <= flip
        dt = np.minimum(hit, flip)
        value = np.where(si > 0, pi*np.exp(dt), 1-(1-pi)*np.exp(dt))
        value = np.where(reaches, (si+1)/2, value)
        assert value.min() > -1e-12 and value.max() < 1+1e-12
        p[idx] = np.clip(value, 0, 1)
        s[idx[~reaches]] *= -1
    raise AssertionError('Failed to finish event simulation')


def compare(x, prediction):
    mean = float(x.mean())
    se = float(x.std(ddof=1)/np.sqrt(len(x)))
    z = abs(mean-prediction)/max(se, 1e-15)
    assert z < 5, (mean, prediction, se, z)
    return dict(mean=mean, standard_error=se, predicted=float(prediction), z=z)


def main():
    n = 40000
    result = {'status':'checks passed', 'samples_per_protocol':n,
              'meaning':'Checks of invented equations, not evidence about nature.',
              'reuse':[], 'fresh_field_control':[], 'rate_sensitivity':[]}
    for p0 in [.2, .5]:
        d = p0*(1-p0)
        for wait in [0., .5, 2.]:
            c = np.exp(-2*wait)
            signs = rng.choice([-1., 1.], n)
            probability = p0
            trials = []
            previous = None
            for number in range(1, 13):
                outcome, signs = absorb(p0, signs)
                row = {'trial':number, 'frequency':compare(outcome, probability)}
                if number == 2:
                    # Only one transition per independent history: no false
                    # independence assumption about multiple serial records.
                    for y in [0, 1]:
                        row['given_previous_'+str(y)] = compare(
                            outcome[previous == y], p0+(2*y-1)*c*d)
                trials.append(row)
                previous = outcome.copy()
                signs *= np.where(rng.random(n) < (1-c)/2, -1., 1.)
                probability = p0+(2*probability-1)*c*d
            result['reuse'].append({'preparation':p0, 'wait':wait,
                'stationary_prediction':float((p0-c*d)/(1-2*c*d)),
                'trials':trials})
        # Fair independent replacement of the field is an added reset rule.
        for trial in range(1, 5):
            out, _ = absorb(p0, rng.choice([-1., 1.], n))
            result['fresh_field_control'].append({'preparation':p0,
                'trial':trial,'frequency':compare(out,p0)})

    # Exact backward generator identity, including a mismatched-rate control.
    p = np.linspace(.001,.999,501)
    worst = 0.
    for s in [-1, 1]:
        for k, lam in [(1.,1.),(.3,2.),(4.,.2)]:
            q = p+s*p*(1-p)
            q_other = p-s*p*(1-p)
            actual = k*(p-(1-s)/2)*(1+s*(1-2*p))+lam*(q_other-q)
            expected = 2*s*p*(1-p)*(k-lam)
            worst = max(worst,float(np.max(np.abs(actual-expected))))
    assert worst < 1e-12
    result['generator_identity_error'] = worst
    for r in [.99, 1., 1.01]:
        result['rate_sensitivity'].append({'lambda_over_kappa':r,
                                         'upper_probability_at_p_0_2':float(betainc(r,r,.2))})
    tolerance = .001
    d = .2*.8
    result['wait_for_stationary_error_below_0_001_in_memory_times'] = float(
        np.log(d*(abs(2*.2-1)+2*tolerance)/tolerance))
    result['wait_for_conditional_error_below_0_001_in_memory_times'] = float(np.log(d/tolerance))
    Path(__file__).with_name('reuse_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'], 'generator_error':worst,
        'largest_sampling_deviation_z':max(t['frequency']['z'] for protocol in result['reuse'] for t in protocol['trials']),
        'p_0_2_no_wait_first_second_twelfth':[result['reuse'][0]['trials'][i]['frequency'] for i in [0,1,11]],
        'rate_sensitivity':result['rate_sensitivity'],
        'stationary_wait_bound':result['wait_for_stationary_error_below_0_001_in_memory_times'],
        'conditional_wait_bound':result['wait_for_conditional_error_below_0_001_in_memory_times']},indent=2))


if __name__ == '__main__':
    main()
