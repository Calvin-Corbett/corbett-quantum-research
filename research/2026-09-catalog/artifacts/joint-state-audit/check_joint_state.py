"""Audit a stipulated binary full-state collapse law; no physical validation.

Run: python3 check_joint_state.py
Dependencies: NumPy, SciPy. Output is written beside this script.
"""
import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.stats import poisson

RNG = np.random.default_rng(20260905)


def density(psi):
    return np.outer(psi, psi.conj())


def jump(psi, projector, sign):
    """Projectors fixed; sign is an independent fair draw, not a Born draw."""
    b1 = projector @ psi
    b0 = psi - b1
    n0, n1 = np.vdot(b0, b0).real, np.vdot(b1, b1).real
    if n0 < 1e-28 or n1 < 1e-28:
        return psi.copy()  # numerical endpoint tolerance only
    p = n1 / (n0 + n1)
    target = np.clip(p + sign * min(p, 1-p), 0, 1)
    return np.sqrt((1-target)/n0)*b0 + np.sqrt(target/n1)*b1


def averaged_jump(psi, projector):
    return sum(density(jump(psi, projector, s)) for s in [-1, 1])/2


def ensemble_density(ensemble):
    return sum(w*density(psi) for w, psi in ensemble)


def ensemble_jump(ensemble, projector):
    return sum(w*averaged_jump(psi, projector) for w, psi in ensemble)


def random_joint_checks():
    errors = dict(norm=0., mean_branch_weight=0., branch_direction=0.,
                  mean_diagonal_blocks=0.)
    for dimension in [4, 8, 16]:
        for _ in range(40):
            q, _ = np.linalg.qr(RNG.normal(size=(dimension, dimension)) +
                                1j*RNG.normal(size=(dimension, dimension)))
            p1 = q[:, :dimension//2] @ q[:, :dimension//2].conj().T
            p0 = np.eye(dimension)-p1
            psi = RNG.normal(size=dimension)+1j*RNG.normal(size=dimension)
            psi /= np.linalg.norm(psi)
            outputs = [jump(psi, p1, s) for s in [-1, 1]]
            errors['norm'] = max(errors['norm'], *(abs(np.vdot(v,v).real-1) for v in outputs))
            errors['mean_branch_weight'] = max(errors['mean_branch_weight'],
                abs(sum(np.vdot(v,p1@v).real for v in outputs)/2-np.vdot(psi,p1@psi).real))
            rho_out = sum(map(density, outputs))/2
            for projector in [p0,p1]:
                base = projector@psi
                for v in outputs:
                    branch = projector@v
                    if np.linalg.norm(branch)>1e-10:
                        errors['branch_direction'] = max(errors['branch_direction'],
                            np.linalg.norm(branch/np.linalg.norm(branch)-base/np.linalg.norm(base)))
                errors['mean_diagonal_blocks'] = max(errors['mean_diagonal_blocks'],
                    np.linalg.norm(projector@(rho_out-density(psi))@projector))
    assert max(errors.values()) < 1e-11, errors
    return dict(states_checked=120, maximum_errors=errors)


def absorption_checks():
    records = []
    for initial in [.1, .2, .25, .5, .7, .9]:
        count = 100000
        p = np.full(count, initial)
        steps = np.zeros(count, dtype=int)
        for _ in range(100):
            alive = (p>0)&(p<1)
            if not alive.any():
                break
            signs = RNG.choice([-1,1], size=alive.sum())
            old = p[alive]
            p[alive] = np.clip(old+signs*np.minimum(old,1-old),0,1)
            steps[alive] += 1
        assert ((p==0)|(p==1)).all()
        z = (p.mean()-initial)/np.sqrt(initial*(1-initial)/count)
        assert abs(z)<5, z
        # Dyadic starts finish faster than the geometric upper bound.
        expected_mean = 1 if initial==.5 else 1.5 if initial==.25 else 2
        assert abs(steps.mean()-expected_mean)<.025
        records.append(dict(initial_weight=initial, trials=count,
            upper_frequency=float(p.mean()), binomial_z=float(z),
            mean_steps=float(steps.mean()), expected_mean_steps=expected_mean,
            longest_run=int(steps.max())))
    return records


def ensemble_checks():
    p1 = np.diag([0.,1.])
    plus = np.array([1.,1.])/np.sqrt(2)
    minus = np.array([1.,-1.])/np.sqrt(2)
    a = [(0.5,np.sqrt([.9,.1])), (0.5,np.sqrt([.1,.9]))]
    b = [(.8,plus),(.2,minus)]
    ra, rb = ensemble_density(a),ensemble_density(b)
    oa, ob = ensemble_jump(a,p1),ensemble_jump(b,p1)
    assert np.allclose(ra,rb,atol=1e-14)
    assert np.allclose(oa,[[.5,.2],[.2,.5]],atol=1e-14)
    assert np.allclose(ob,np.eye(2)/2,atol=1e-14)
    for rho in [ra,rb,oa,ob]:
        assert np.linalg.eigvalsh(rho).min()>-1e-14
        assert abs(np.trace(rho)-1)<1e-14
    # Unobserved Poisson events: exact rational surviving orbit + Poisson sum.
    # At every step only one sign survives, with probability 1/2.
    x_after_n = []
    p = Fraction(1,10)
    for n in range(81):
        x_after_n.append(2.**(1-n)*np.sqrt(float(p*(1-p))))
        p = 2*p if p<Fraction(1,2) else 2*p-1
    timed = []
    for tau in [.1,.5,1.,2.,5.]:
        xa = float(np.dot(poisson.pmf(np.arange(81),tau), x_after_n))
        xb = .6*np.exp(-tau)
        error_bound = float(poisson.sf(80,tau))
        assert error_bound<1e-14
        timed.append(dict(dimensionless_time_rate_times_t=tau,
            A_plus_X=(1+xa)/2, B_plus_X=(1+xb)/2,
            probability_difference=(xa-xb)/2,
            omitted_probability_upper_bound=error_bound))
    return dict(input_density=ra.tolist(),
        A_one_jump_density=oa.tolist(),B_one_jump_density=ob.tolist(),
        A_one_jump_plus_X=float(plus@oa@plus),
        B_one_jump_plus_X=float(plus@ob@plus),
        unheralded_poisson_predictions=timed,
        initial_probability_difference_slope_per_rate=.2)


def reversal_checks():
    records = []
    for qubits in [2,3,5]:
        dimension = 2**qubits
        # U copies system MSB into every lower record bit. U is its own inverse.
        permutation = np.arange(dimension)
        for index in range(dimension):
            if index & (dimension//2):
                permutation[index] = index ^ (dimension//2-1)
        u = np.eye(dimension)[:,permutation]
        for p, phase in [(.5,0),(.5,np.pi),(.2,.7)]:
            initial = np.zeros(dimension,dtype=complex)
            initial[0] = np.sqrt(1-p)
            initial[dimension//2] = np.sqrt(p)*np.exp(1j*phase)
            copied = u@initial
            p1 = np.diag([0.]*(dimension//2)+[1.]*(dimension//2))
            # Eventual ensemble from proven endpoint probabilities.
            b1,b0 = p1@copied,(np.eye(dimension)-p1)@copied
            completed = density(b0)+density(b1)
            reversible = float(abs(np.vdot(initial,u@copied))**2)
            fidelity = float(np.vdot(initial,u@completed@u.conj().T@initial).real)
            assert abs(reversible-1)<1e-12
            assert abs(fidelity-((1-p)**2+p*p))<1e-12
            records.append(dict(qubits=qubits,p=p,phase=phase,
                unitary_reversal_fidelity=reversible,
                completed_collapse_reversal_fidelity=fidelity))
    return records


if __name__ == '__main__':
    results = dict(status='all checks passed', seed=20260905,
        scope='Mathematical audit of a postulated law; no experimental validation or novelty claim.',
        random_joint_states=random_joint_checks(),
        absorption=absorption_checks(), ensembles=ensemble_checks(),
        reversal=reversal_checks())
    path = Path(__file__).with_name('joint_state_checks.json')
    path.write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))
