"""Finite-time two-outcome amplifier driven by a real telegraph variable.

Stipulated dynamics, not an experiment or a complete quantum theory. Noise
flip rate equals amplification gain for exact uninterrupted Born statistics.
Absorbing endpoints are part of the proposed physical law. Outcome selection
is obtained by integrating to a boundary, not by drawing a Born-distributed bit.
"""
from pathlib import Path
import json
import numpy as np
from scipy.special import betainc, xlogy

RNG = np.random.default_rng(509202603)


def run(p, s, gain=1., rate=1., horizon=np.inf):
    p = np.array(p, dtype=float, copy=True)
    s = np.array(s, dtype=float, copy=True)
    elapsed = np.zeros(p.shape)
    cycles = 0
    while True:
        active = (p>0)&(p<1)&(elapsed<horizon)
        idx = np.flatnonzero(active)
        if not len(idx):
            break
        pi, si = p[idx], s[idx]
        to_hit = np.where(si>0, -np.log(pi), -np.log1p(-pi))/gain
        to_flip = RNG.exponential(1/rate, len(idx))
        time_left = horizon-elapsed[idx]
        dt = np.minimum(np.minimum(to_hit,to_flip),time_left)
        will_hit = (to_hit<=to_flip)&(to_hit<=time_left)
        will_flip = (to_flip<to_hit)&(to_flip<time_left)
        factor = np.exp(gain*dt)
        new = np.where(si>0, pi*factor, 1-(1-pi)*factor)
        new = np.where(will_hit, (si+1)/2, new)
        # Clipping removes only rounding at an analytically computed endpoint.
        assert np.min(new)>-2e-12 and np.max(new)<1+2e-12
        p[idx] = np.clip(new,0,1)
        s[idx[will_flip]] *= -1
        elapsed[idx] += dt
        cycles += 1
        assert cycles<10000, 'unexpected failure to absorb'
    return p,s,elapsed


def stats(values):
    values=np.asarray(values)
    return {'mean':float(np.mean(values)),
            'standard_error':float(np.std(values,ddof=1)/np.sqrt(len(values)))}


def check_mean(values,expected,label):
    result=stats(values)
    result['predicted']=float(expected)
    result['standard_errors_from_prediction']=abs(result['mean']-expected)/max(result['standard_error'],1e-15)
    assert abs(result['mean']-expected)<5*result['standard_error']+1e-10,(label,result)
    return result


def q(p,s):
    return p+s*p*(1-p)


# Generator checks for outcome probability and expected time to absorption.
pgrid=np.linspace(0.0001,0.9999,1001)
generator_residual=0.
time_generator_residual=0.
entropy=-xlogy(pgrid,pgrid)-xlogy(1-pgrid,1-pgrid)
logratio=np.log1p(-pgrid)-np.log(pgrid)
mean_time=entropy+0.5
time_difference=pgrid*(1-pgrid)*logratio-pgrid+0.5
for sign in [-1.,1.]:
    velocity=pgrid-(1-sign)/2
    qprime=1+sign*(1-2*pgrid)
    generator=velocity*qprime+q(pgrid,-sign)-q(pgrid,sign)
    generator_residual=max(generator_residual,float(np.max(np.abs(generator))))
    tprime=logratio+sign*((1-2*pgrid)*logratio-2)
    lt=velocity*tprime-2*sign*time_difference
    time_generator_residual=max(time_generator_residual,float(np.max(np.abs(lt+1))))
assert generator_residual<1e-12
assert time_generator_residual<1e-12

# Perturbing the noise/gain ratio changes the frequencies according to an
# analytically derived beta CDF. This is a positive sensitivity control.
ratio_checks=[]
for ratio in [0.5,1.,2.]:
    for initial in [0.1,0.2,0.5,0.8,0.9]:
        n=40000
        out,_,duration=run(np.full(n,initial),RNG.choice([-1.,1.],size=n),rate=ratio)
        assert np.all((out==0)|(out==1))
        prediction=betainc(ratio,ratio,initial)
        row={'flip_rate_over_gain':ratio,'initial_weight':initial,'samples':n,
             'outcome_frequency':check_mean(out,prediction,'beta law'),
             'mean_active_completion_time':stats(duration)}
        if ratio==1.:
            expected_time=-initial*np.log(initial)-(1-initial)*np.log1p(-initial)+0.5
            row['completion_time_check']=check_mean(duration,expected_time,'mean first passage')
        ratio_checks.append(row)

# A short first stage chosen so that no trajectory has reached a boundary.
initial=0.2
stage=0.2
assert stage<min(-np.log(initial),-np.log1p(-initial))
n=100000
pt,st,_=run(np.full(n,initial),RNG.choice([-1.,1.],size=n),horizon=stage)
assert np.all((pt>0)&(pt<1))
expected_intermediate=0.5+(initial-0.5)*np.exp(stage)
intermediate_check=check_mean(pt,expected_intermediate,'exact intermediate mean')
q_check=check_mean(q(pt,st),initial,'uninterrupted committor')

pause_checks=[]
parity_uniform=RNG.uniform(size=n)
for wait in [0.,0.25,0.5,1.,3.]:
    memory=np.exp(-2*wait)
    safter=st*np.where(parity_uniform<(1-memory)/2,-1.,1.)
    prediction=initial+(1-memory)*(expected_intermediate-initial)
    out,_,_ =run(pt,safter)
    assert np.all((out==0)|(out==1))
    pause_checks.append({'pause_time':wait,'remaining_noise_correlation':float(memory),
                         'outcome_frequency':check_mean(out,prediction,'pause outcome'),
                         'change_from_uninterrupted_prediction':float(prediction-initial)})

# During a pause p is held fixed; the independently specified field evolves.
# Noise frozen as well as coupling off is a different intervention and must
# preserve the uninterrupted distribution. Biasing initial noise must matter.
frozen_out,_,_=run(pt,st)
frozen_check=check_mean(frozen_out,initial,'frozen field control')
biased_out,_,_=run(np.full(n,initial),np.ones(n))
biased_check=check_mean(biased_out,2*initial-initial**2,'known initial plus field')

result={
    'status':'all checks passed; simulated predictions, not experimental data',
    'model_status':'finite-time absorbing toy law; no microscopic derivation or novelty claim',
    'generator_residual':generator_residual,
    'mean_time_generator_residual':time_generator_residual,
    'ratio_checks':ratio_checks,
    'pause_setup':{'gain':1.,'flip_rate':1.,'noise_correlation_time':0.5,
                   'initial_weight':initial,'first_active_duration':stage,'samples':n},
    'intermediate_weight':intermediate_check,
    'intermediate_committor':q_check,
    'pause_results':pause_checks,
    'frozen_noise_control':frozen_check,
    'biased_initial_noise_control':biased_check,
    'limitations':['Absorption at 0 or 1 is a new postulate, not derived detector physics.',
                   'Matching the noise rate and gain is required for the Born match.',
                   'A two-outcome fixed-basis model is not a complete measurement theory.',
                   'No dark-matter source is specified or established.',
                   'No fit to experimental data has been performed.'],
}
Path(__file__).with_name('finite_reduction_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
