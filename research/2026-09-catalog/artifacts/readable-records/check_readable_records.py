"""Checks for the readable-record extension. NumPy only; no priority claim."""
from pathlib import Path
import json
import numpy as np

rng = np.random.default_rng(6052027)
tol = 2e-10

def opnorm(a):
    return float(np.linalg.norm(a, 2))

def entropy(rho):
    e = np.linalg.eigvalsh((rho+rho.conj().T)/2)
    e = e[e>1e-14]
    return float(-sum(e*np.log(e)))

def h(x):
    return float(-x*np.log(x)-(1-x)*np.log1p(-x))

def reflection(m):
    return np.eye(m)-2*np.ones((m,m))/m

def record_index(j, m, count):
    return j*sum(m**a for a in range(count))

def ready_case(m, count):
    H = reflection(m)
    d = m**count
    w = np.zeros((m,d,m), dtype=complex)
    effects = []
    for j in range(m):
        p = np.outer(H[:,j],H[:,j])
        effects.append(p)
        w[:,record_index(j,m,count),:] = p
    flat = w.reshape(m*d,m)
    residual = opnorm(flat.conj().T@flat-np.eye(m))
    q = 4*(m-1)/m**2
    calibration = []
    entropy_errors = []
    for i in [0,m//2,m-1]:
        output = w[:,:,i]
        record_probs = np.sum(abs(output)**2,axis=0)
        calibration.append(float(record_probs[record_index(i,m,count)]))
        rho = output@output.conj().T
        entropy_errors.append(abs(entropy(rho)-(h(q)+q*np.log(m-1))))
        residual = max(residual,abs(calibration[-1]-(1-q)))
    # Verify that the post-record system state repeats its label exactly.
    for i in range(m):
        probabilities = abs(H.T@H[:,i])**2
        residual = max(residual,float(max(abs(probabilities-np.eye(m)[i]))))
    # A coherent half-group input, and the corresponding classical mixture.
    a = np.r_[np.ones(m//2)/np.sqrt(m//2),np.zeros(m//2)]
    output = np.einsum('tds,s->td',w,a)
    distribution = np.sum(abs(output)**2,axis=0)
    actual = np.array([distribution[record_index(j,m,count)] for j in range(m)])
    ideal = abs(a)**2
    group_flip = float(sum(actual[m//2:]))
    l1 = float(sum(abs(actual-ideal)))
    mixture_flip = float(sum(abs(H[m//2:,:m//2]).ravel()**2)/(m//2))
    residual = max(residual,abs(group_flip-1),abs(l1-2),abs(mixture_flip-2/m))
    # Record strings outside (j,j,...,j) have zero probability.
    allowed = np.zeros(d, dtype=bool)
    allowed[[record_index(j,m,count) for j in range(m)]] = True
    disagreement = float(sum(distribution[~allowed]))
    residual = max(residual,disagreement,max(entropy_errors))
    assert residual < tol
    return {'m':m,'record_fragments':count,'label_error':q,
            'correct_calibration_probability':calibration[0],
            'maximum_entropy_nats_formula':h(q)+q*np.log(m-1),
            'coherent_group_flip_probability':group_flip,
            'classical_mixture_group_flip_probability':mixture_flip,
            'readout_distribution_l1_distance':l1,
            'record_disagreement_probability':disagreement,
            'largest_residual':residual}

def environment_case(m, count):
    H = reflection(m)
    d = m**count
    unitary = np.zeros((m*d,m*d),dtype=complex)
    for j in range(m):
        shift = np.roll(np.eye(m),j,axis=0)
        tensor_shift = np.eye(1)
        for _ in range(count):
            tensor_shift = np.kron(tensor_shift,shift)
        unitary += np.kron(np.outer(H[:,j],H[:,j]),tensor_shift)
    w = unitary[:,:d]
    target = np.outer(H[:,0],H[:,0])
    q = 4*(m-1)/m**2
    leakage = w.conj().T@np.kron(np.eye(m)-target,np.eye(d))@w
    residual = opnorm(leakage-q*np.eye(d))
    upper = h(q)+q*np.log(m-1)
    for trial in range(5):
        a = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        sigma = a@a.conj().T
        sigma /= np.trace(sigma)
        joint = (w@sigma@w.conj().T).reshape(m,d,m,d)
        rho = joint.trace(axis1=1,axis2=3)
        diagonal = np.diag(H@rho@H).real
        residual = max(residual,float(max(abs(diagonal-abs(H[:,0])**2))))
        assert entropy(rho) <= upper+tol
    # The ready state attains the entropy bound, independently of random tests.
    ready = w[:,0].reshape(m,d)
    residual = max(residual,abs(entropy(ready@ready.conj().T)-upper))
    assert residual < tol
    return {'m':m,'record_fragments':count,'environment_dimension':d,
            'random_mixed_inputs_checked':5,'largest_residual':residual}

cases = [ready_case(m,n) for m,n in [(4,1),(8,1),(40,1),(80,1),
                                     (4,2),(8,2),(16,2),(4,3),(8,3)]]
env_cases = [environment_case(m,n) for m,n in [(4,1),(8,1),(4,2),(8,2)]]
m = 1000
q = 4*(m-1)/m**2
example = {'m':m,'method':'analytic formula evaluation, not a 1000-state simulation',
           'correct_label_probability':1-q,
           'maximum_entropy_nats':h(q)+q*np.log(m-1),
           'maximum_entropy_bits':(h(q)+q*np.log(m-1))/np.log(2),
           'best_uniform_pure_target_failure':q,
           'coherent_group_flip_probability':1,
           'classical_mixture_group_flip_probability':2/m,
           'readout_channel_diamond_distance':2,
           'record_fragments':'any positive integer; require at least two for redundant records'}
result = {'status':'all checks passed; analytic proof is separate; no independent review',
          'tolerance':tol,'ready_cases':cases,'environment_cases':env_cases,'large_example':example}
folder = Path(__file__).parent
(folder/'readable_records_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'ready_cases':len(cases),
                  'environment_cases':len(env_cases),'largest_residual':
                  max(c['largest_residual'] for c in cases+env_cases),
                  'large_example':example},indent=2))
