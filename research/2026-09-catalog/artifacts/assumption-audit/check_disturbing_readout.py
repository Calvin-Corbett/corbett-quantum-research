"""Assumption audit: nonlinear records, arbitrary output erasure, and steering.

This is a consistency test of hypothetical response laws, not a physical
implementation or a new no-signalling theorem. Python + NumPy only.
"""
from pathlib import Path
import json
import numpy as np

TOL = 2e-11
RNG = np.random.default_rng(5092026)
I = np.eye(2, dtype=complex)
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]],
                  [[1, 0], [0, -1]]], dtype=complex)
PHI = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
BELL = np.outer(PHI, PHI.conj())
TAU = np.array([[1, 0], [0, 0]], dtype=complex)
residuals = []


def close(actual, expected, context):
    residual = float(np.max(np.abs(np.asarray(actual)-np.asarray(expected))))
    residuals.append(residual)
    assert residual < TOL, (context, residual)


def state(r):
    return (I + np.einsum('a,aij->ij', r, PAULI))/2


def bloch(rho):
    return np.array([np.trace(rho @ s).real for s in PAULI])


def steered_pair(n):
    """Alice measures the conjugate axis to prepare Bob's +/-n ensemble."""
    pairs = []
    for sign in [-1, 1]:
        # Complex conjugation is essential for axes with a y component.
        alice_projector = state(sign*n).T
        operation = np.kron(alice_projector, I)
        joint = operation @ BELL @ operation.conj().T
        unnormalized_bob = joint.reshape(2, 2, 2, 2).trace(axis1=0, axis2=2)
        probability = float(np.trace(unnormalized_bob).real)
        bob = unnormalized_bob/probability
        close(probability, 0.5, 'Bell steering probability')
        close(bob, state(sign*n), 'Bell steering conditional state')
        pairs.append((probability, bob))
    close(sum(w*rho for w, rho in pairs), I/2, 'same reduced state')
    return pairs


def probability_one(rho, alpha, b, c):
    r = bloch(rho)
    value = float(alpha + b @ r + r @ c @ r)
    assert -TOL <= value <= 1+TOL
    return value


def record_and_reset(p):
    # The hypothetical reader keeps its classical bit and erases the qubit.
    return np.kron(np.diag([1-p, p]), TAU)


def record_marginal(cq):
    return cq.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3)


def qubit_marginal(cq):
    return cq.reshape(2, 2, 2, 2).trace(axis1=0, axis2=2)


def cq_for_ensemble(pairs, alpha, b, c):
    return sum(w*record_and_reset(probability_one(rho, alpha, b, c))
               for w, rho in pairs)


def trace_distance(a, b):
    delta = (a-b+(a-b).conj().T)/2
    return float(np.sum(np.abs(np.linalg.eigvalsh(delta)))/2)


def causal_local_ensemble(axis, read_time, event_time=0., distance=1.,
                          force_spacelike_update=False):
    """One remote projective event; c=1; a fresh run for each read time.

    This checks one past-light-cone construction, not a general relativistic
    theory. A forced early update is the deliberate signaling corruption.
    """
    if force_spacelike_update or read_time-event_time >= distance:
        return steered_pair(axis)
    reduced = BELL.reshape(2, 2, 2, 2).trace(axis1=0, axis2=2)
    return [(1., reduced)]


z = np.array([0., 0., 1.])
x = np.array([1., 0., 0.])
ez = steered_pair(z)
ex = steered_pair(x)
visibility_cases = []
for visibility in [0., 0.01, 0.1, 0.25, 0.5, 1.]:
    alpha = (1-visibility)/2
    c = visibility*np.outer(z, z)
    b = np.zeros(3)
    oz = cq_for_ensemble(ez, alpha, b, c)
    ox = cq_for_ensemble(ex, alpha, b, c)
    rz, rx = record_marginal(oz), record_marginal(ox)
    close(rz[1, 1], (1+visibility)/2, 'Z response')
    close(rx[1, 1], (1-visibility)/2, 'X response')
    close(qubit_marginal(oz), TAU, 'Z qubit reset')
    close(qubit_marginal(ox), TAU, 'X qubit reset')
    close(trace_distance(oz, ox), visibility, 'retained record signal')
    # Reconstruct the state from allowed remote events, in separate runs.
    # The positive timelike cases prevent a constant-output check from passing.
    causal_cases = []
    for read_time in [0.25, 0.75, 1.25]:
        local_z = cq_for_ensemble(causal_local_ensemble(z, read_time), alpha, b, c)
        local_x = cq_for_ensemble(causal_local_ensemble(x, read_time), alpha, b, c)
        local_gap = trace_distance(local_z, local_x)
        close(local_gap, visibility if read_time >= 1 else 0., 'causal event inclusion')
        causal_cases.append({'read_time':read_time, 'distance_in_light_time':1.,
                             'record_gap':local_gap})
    corrupted_z = cq_for_ensemble(causal_local_ensemble(z, 0.25, force_spacelike_update=True), alpha, b, c)
    corrupted_x = cq_for_ensemble(causal_local_ensemble(x, 0.25, force_spacelike_update=True), alpha, b, c)
    corrupted_gap = trace_distance(corrupted_z, corrupted_x)
    close(corrupted_gap, visibility, 'early-update corruption')
    if visibility > 0:
        assert corrupted_gap > TOL, 'failed to detect early-update corruption'
    visibility_cases.append({
        'visibility':visibility,
        'record_probability_one_Z':float(rz[1, 1].real),
        'record_probability_one_X':float(rx[1, 1].real),
        'record_total_variation':trace_distance(rz, rx),
        'post_read_qubit_distance':trace_distance(qubit_marginal(oz), qubit_marginal(ox)),
        'causal_cases':causal_cases,
        'forced_spacelike_update_gap':corrupted_gap,
    })

spectral_cases = []
for index in range(16):
    raw = RNG.normal(size=(3, 3))
    c = (raw+raw.T)/2
    c *= 0.2/np.linalg.norm(c, 2)
    b = RNG.normal(size=3)
    b *= 0.1/np.linalg.norm(b)
    alpha = 0.5  # Uniform probability bounds: 0.2 <= f <= 0.8.
    eigenvalues, eigenvectors = np.linalg.eigh(c)
    low = steered_pair(eigenvectors[:, 0])
    high = steered_pair(eigenvectors[:, -1])
    lo = cq_for_ensemble(low, alpha, b, c)
    hi = cq_for_ensemble(high, alpha, b, c)
    gap = eigenvalues[-1]-eigenvalues[0]
    close(trace_distance(lo, hi), gap, 'spectral steering bound attained')
    for trial in range(8):
        n = RNG.normal(size=3)
        n /= np.linalg.norm(n)
        pairs = steered_pair(n)
        output = cq_for_ensemble(pairs, alpha, b, c)
        response = float(record_marginal(output)[1, 1].real)
        close(response, alpha+n @ c @ n, 'linear term cancels')
        assert alpha+eigenvalues[0]-TOL <= response <= alpha+eigenvalues[-1]+TOL
    spectral_cases.append({'index':index, 'spectral_spread':float(gap),
                           'observed_gap':trace_distance(lo, hi)})

# A genuine quantum reader can substantially disturb the state while its
# record remains independent of the remote basis. Conditional probabilities
# depend on the individual state, so this is not a constant-output control.
b = np.array([0.1, -0.2, 0.15])
effect = 0.5*I + np.einsum('a,aij->ij', b, PAULI)
assert np.min(np.linalg.eigvalsh(effect)) > 0
assert np.max(np.linalg.eigvalsh(effect)) < 1
affine_conditional = []
for axis in [x, z, np.array([1., 2., 3.])/np.sqrt(14)]:
    pairs = steered_pair(axis)
    probs = [float(np.trace(effect @ rho).real) for _, rho in pairs]
    affine_conditional.extend(probs)
    close(sum(w*p for (w, _), p in zip(pairs, probs)), 0.5, 'ordinary quantum reader')
assert max(affine_conditional)-min(affine_conditional) > 0.2

# A nonzero but isotropic quadratic term is constant on pure states.
# Its consistent ordinary quantum extension absorbs the constant into alpha.
c = 0.1*np.eye(3)
isotropic_outputs = [cq_for_ensemble(steered_pair(axis), 0.4, b, c)
                     for axis in [x, z, np.array([1., 2., 3.])/np.sqrt(14)]]
for output in isotropic_outputs:
    close(record_marginal(output), I/2, 'isotropic negative control')

# A separate, single-laboratory composition test. These are actual classical
# preparation ensembles, not an assignment of a remote steered ensemble.
# Keeping all first and second Bloch moments supports an immediate quadratic
# reader but need not support that reader after an ordinary quantum filter.
octa = [(1/6, state(sign*axis)) for axis in np.eye(3) for sign in [-1, 1]]
tetra_vectors = np.array([[1, 1, 1], [1, -1, -1],
                          [-1, 1, -1], [-1, -1, 1]])/np.sqrt(3)
tetra = [(1/4, state(r)) for r in tetra_vectors]


def moments(ensemble):
    first = sum(w*bloch(rho) for w, rho in ensemble)
    second = sum(w*np.outer(bloch(rho), bloch(rho)) for w, rho in ensemble)
    return first, second


def filter_ensemble(ensemble, kraus):
    unnormalized = [(w, kraus @ rho @ kraus.conj().T) for w, rho in ensemble]
    success = sum(w*np.trace(rho).real for w, rho in unnormalized)
    posterior = [(w*np.trace(rho).real/success, rho/np.trace(rho).real)
                 for w, rho in unnormalized if np.trace(rho).real > TOL]
    close(sum(w for w, _ in posterior), 1., 'posterior normalization')
    return float(success), posterior


for ensemble in [octa, tetra]:
    first, second = moments(ensemble)
    close(first, np.zeros(3), 'matched first moments')
    close(second, np.eye(3)/3, 'matched all second moments')
    for _, rho in ensemble:
        close(np.trace(rho @ rho), 1., 'pure preparation components')

filter_k = np.diag([1., 1/np.sqrt(3)])
filter_fail = np.diag([0., np.sqrt(2/3)])
close(filter_k.conj().T @ filter_k + filter_fail.conj().T @ filter_fail,
      I, 'ordinary filter instrument completeness')
success_o, posterior_o = filter_ensemble(octa, filter_k)
success_t, posterior_t = filter_ensemble(tetra, filter_k)
close(success_o, 2/3, 'octahedral filter success')
close(success_t, 2/3, 'tetrahedral filter success')
for posterior in [posterior_o, posterior_t]:
    close(sum(w*rho for w, rho in posterior), state(0.5*z),
          'identical ordinary conditional state')
q_o = float(moments(posterior_o)[1][2, 2])
q_t = float(moments(posterior_t)[1][2, 2])
close(q_o, 1/2, 'octahedral post-filter squared-z response')
close(q_t, 5/11, 'tetrahedral post-filter squared-z response')
close(q_o-q_t, 1/22, 'second-moment closure counterexample')
assert q_o-q_t > 0.04

# Directly compose actual Kraus updates with the destructive reader. Keeping
# success as an accessible flag avoids mistaking postselection for a free step.
joint_success_click = []
for ensemble, conditional in [(octa, q_o), (tetra, q_t)]:
    success, posterior = filter_ensemble(ensemble, filter_k)
    cq = cq_for_ensemble(posterior, 0., np.zeros(3), np.outer(z, z))
    click = float(record_marginal(cq)[1, 1].real)
    close(click, conditional, 'composed filter and reader')
    close(qubit_marginal(cq), TAU, 'composed final qubit reset')
    joint_success_click.append(success*click)
close(joint_success_click, [1/3, 10/33], 'unconditional joint event rates')

# Controls: no filtering preserves equality, and an ordinary affine reader
# after the same filter still cannot distinguish the ensembles.
identity_filtered = [filter_ensemble(e, I)[1] for e in [octa, tetra]]
close([moments(e)[1][2, 2] for e in identity_filtered], [1/3, 1/3],
      'identity-filter negative control')
affine_after = [sum(w*np.trace(effect @ rho).real for w, rho in e)
                for e in [posterior_o, posterior_t]]
close(affine_after, [0.575, 0.575], 'ordinary-reader negative control')

result = {
    'status':'all checks passed; these hypothetical models are not experimental data',
    'scope':'standard Bell steering plus explicitly declared nonlinear readout; no novelty claim',
    'tolerance':TOL,
    'largest_residual':max(residuals),
    'visibility_cases':visibility_cases,
    'spectral_cases':spectral_cases,
    'composition_counterexample':{
        'scope':'single-site classical preparations; no claim of relativistic completion',
        'preparations':'uniform octahedral and tetrahedral pure Bloch vectors',
        'initial_first_moment':[0., 0., 0.],
        'initial_second_moment':(np.eye(3)/3).tolist(),
        'filter_success_probability':success_o,
        'post_filter_reader_probability_octahedral':q_o,
        'post_filter_reader_probability_tetrahedral':q_t,
        'conditional_reader_gap':q_o-q_t,
        'joint_success_and_click_probabilities':joint_success_click,
        'ordinary_reader_probabilities_after_filter':affine_after,
        'conclusion':'all first and second moments do not close under this composition',
    },
    'controls':{
        'zero_visibility_has_no_signal':True,
        'positive_visibility_detected_despite_identical_final_qubits':True,
        'ordinary_affine_reader_has_no_signal':True,
        'ordinary_reader_conditional_probabilities':affine_conditional,
        'isotropic_quadratic_reader_has_no_signal':True,
        'causal_local_state_control_has_no_spacelike_signal_in_this_setup':True,
    },
}
target = Path(__file__).with_name('disturbing_readout_checks.json')
target.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({'status':result['status'], 'visibility_cases':len(visibility_cases),
                  'spectral_cases':len(spectral_cases),
                  'largest_residual':result['largest_residual'],
                  'composition_counterexample':result['composition_counterexample'],
                  'controls':result['controls']}, indent=2))
