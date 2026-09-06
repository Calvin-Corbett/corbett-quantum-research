#!/usr/bin/env python3
"""Exact structural checks and independent quantum-readout checks.

Companion to flagged_semigroup_note.pdf. New project extension, not a
claim of literature novelty. Standard library + NumPy. No SciPy/SymPy.
Run: python verify_flagged_semigroup.py

Exact Fraction arithmetic proves the affine family's algebraic identities.
Full matrix-unit tests include coherences. NumPy independently evaluates
the Bell experiment on a shared entangled ancilla after the actual channel.
Sabotages must fail the relevant checks. No Monte Carlo is used.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import math
import platform
import sys
import numpy as np

ROOT = Path(__file__).resolve().parent
DL, D = 6, 36
# A local basis is (input x in {0,1}, pointer r in {blank,0,1}).
# Integer pointer values 0,1,2 denote blank, bit 0, bit 1.
BASIS = list(product(range(2), range(3), range(2), range(3)))
INDEX = {z: i for i, z in enumerate(BASIS)}
ZERO = F(0)
CHECKS = []


def check(name, condition, evidence, kind="exact"):
    condition = bool(condition)
    CHECKS.append(dict(name=name, passed=condition, kind=kind, evidence=evidence))
    print(f"{'PASS' if condition else 'FAIL'} | {name} | {evidence}")
    return condition


def matrix():
    return [[ZERO for _ in range(D)] for _ in range(D)]


def event_matrix(v, mode="correct"):
    """Columns are input populations, rows output populations.
    Associated CP channel kills all off-diagonal input matrix units.
    Each nonzero entry is the weight of a rank-one Kraus operator.
    """
    v = F(v)
    M = matrix()
    for i, (x, r, y, s) in enumerate(BASIS):
        for a, b in product(range(2), repeat=2):
            if mode == "signalling":
                prob = F(int(a == y and b == 0))
            else:
                parity = (x ^ y) if mode == "local_parity" else (x & y)
                prob = (1 + v * (-1) ** (a + b + parity)) / 4
            xo, yo = (a, b) if mode == "overwrite_inputs" else (x, y)
            M[INDEX[xo, a + 1, yo, b + 1]][i] += prob
    return M


def mm(A, B):
    C = matrix()
    for i in range(D):
        for k, a in enumerate(A[i]):
            if a:
                for j, b in enumerate(B[k]):
                    if b:
                        C[i][j] += a * b
    return C


def tp(M):
    return all(sum(M[j][i] for j in range(D)) == 1 for i in range(D))


def cp(M):
    # The Choi matrix of this measure/prepare channel is diagonal.
    # Its diagonal is exactly the list M[j][i], including all zero entries.
    return all(p >= 0 for row in M for p in row)


def clean(d):
    return {k: v for k, v in d.items() if v}


def unit_output(M, i, j, q=F(0)):
    out = {(i, j): q} if q else {}
    if i == j:
        for k in range(D):
            if M[k][i]:
                out[k, k] = out.get((k, k), ZERO) + (1 - q) * M[k][i]
    return clean(out)


def partial_trace(entries, keep):
    out = {}
    for (i, j), z in entries.items():
        ai, bi = divmod(i, DL)
        aj, bj = divmod(j, DL)
        if (bi == bj) if keep == "A" else (ai == aj):
            key = (ai, aj) if keep == "A" else (bi, bj)
            out[key] = out.get(key, ZERO) + z
    return clean(out)


def local_unit(i, j, q):
    out = {(i, j): q} if q else {}
    if i == j:
        x = i // 3
        for a in range(2):
            k = 3 * x + a + 1
            out[k, k] = out.get((k, k), ZERO) + (1 - q) / 2
    return clean(out)


def nonsignalling_residual_count(M, q=F(0)):
    failures = 0
    for i, j in product(range(D), repeat=2):
        out = unit_output(M, i, j, q)
        ai, bi = divmod(i, DL)
        aj, bj = divmod(j, DL)
        for keep in ["A", "B"]:
            rhs = (local_unit(ai, aj, q) if bi == bj else {}) if keep == "A" else (
                local_unit(bi, bj, q) if ai == aj else {})
            failures += partial_trace(out, keep) != rhs
    return failures


def semigroup_on_units(M, qs, qt):
    for i, j in product(range(D), repeat=2):
        composed = {}
        for (k, l), coefficient in unit_output(M, i, j, qt).items():
            for key, z in unit_output(M, k, l, qs).items():
                composed[key] = composed.get(key, ZERO) + coefficient * z
        if clean(composed) != unit_output(M, i, j, qs * qt):
            return False
    return True


def apply_with_ancilla(M, rho, q):
    """Apply (q id + (1-q) E) tensor id_C, with dim(C)=4.
    Retains off-diagonal coherences of the arbitrary ancilla.
    """
    tensor = rho.reshape(D, 4, D, 4)
    out = q * tensor.copy()
    for i in range(D):
        for j in range(D):
            if M[j][i]:
                out[j, :, j, :] += (1 - q) * float(M[j][i]) * tensor[i, :, i, :]
    return out.reshape(D * 4, D * 4)


I = np.eye(2)
Z = np.diag([1., -1.])
X = np.array([[0., 1.], [1., 0.]])
AS = [Z, X]
BS = [(Z + X) / math.sqrt(2), (Z - X) / math.sqrt(2)]
phi = np.array([1., 0., 0., 1.]) / math.sqrt(2)
PHI = np.outer(phi, phi)


def experiment(M, q, fallback="bell"):
    distributions = {}
    for x, y in product(range(2), repeat=2):
        ab = np.zeros(D)
        ab[INDEX[x, 0, y, 0]] = 1
        rho = np.kron(np.outer(ab, ab), PHI)
        output = apply_with_ancilla(M, rho, q).reshape(D, 4, D, 4)
        probs = np.zeros((2, 2))
        for j, (_, r, _, s) in enumerate(BASIS):
            OA = (AS[x] if fallback == "bell" else I) if r == 0 else (-1) ** (r - 1) * I
            OB = (BS[y] if fallback == "bell" else I) if s == 0 else (-1) ** (s - 1) * I
            for a, b in product(range(2), repeat=2):
                PA = (I + (-1) ** a * OA) / 2
                PB = (I + (-1) ** b * OB) / 2
                probs[a, b] += np.trace(output[j, :, j, :] @ np.kron(PA, PB)).real
        distributions[x, y] = probs
    S = sum((-1) ** (x * y + a + b) * distributions[x, y][a, b]
            for x, y, a, b in product(range(2), repeat=4))
    norm_error = max(abs(p.sum() - 1) for p in distributions.values())
    # Setting independence, not mere uniformity.
    ns = max(max(np.max(abs(distributions[x, 0].sum(axis=1) - distributions[x, 1].sum(axis=1))) for x in range(2)),
             max(np.max(abs(distributions[0, y].sum(axis=0) - distributions[1, y].sum(axis=0))) for y in range(2)))
    return S, norm_error, ns


def main():
    M0, M1 = event_matrix(0), event_matrix(1)
    check("CPTP for the entire affine v-family", cp(M0) and cp(M1) and tp(M0) and tp(M1),
          "Endpoint Choi diagonals nonnegative; all 36 Kraus completeness sums equal 1. Convexity covers 0<=v<=1.")
    check("Exact idempotence for every v", all(mm(A, B) == A for A in [M0, M1] for B in [M0, M1]),
          "E_i E_j=E_i for all i,j in {0,1}; expansion proves E_v^2=E_v for all v.")
    ns_counts = [nonsignalling_residual_count(M) for M in [M0, M1]]
    check("Complete two-way no-signalling", ns_counts == [0, 0],
          f"Each endpoint: 1296 matrix units, both partial-trace channel identities; failures={ns_counts}.")
    check("Identity endpoint also no-signalling", nonsignalling_residual_count(M1, F(1)) == 0,
          "Affine combination then proves the channel identity for all q,v, including coherent inputs.")
    check("Semigroup on all matrix units", semigroup_on_units(event_matrix(F(3, 4)), F(2, 3), F(3, 5)),
          "Exact q_s=2/3, q_t=3/5 check including coherences; all-time proof separately follows from idempotence.")
    check("Jump records are nondemolition at write time", all(
        i == j and BASIS[i][1] != 0 and BASIS[i][3] != 0
        for k in range(D) for (i, j) in unit_output(M1, k, k)),
        "Every post-jump system block has definite X and nonblank pointer values; copying these values changes no block.")

    # Arbitrary ancilla sanity check, independent of the special Bell inputs.
    rng = np.random.default_rng(20260904)
    z = rng.normal(size=D * 4) + 1j * rng.normal(size=D * 4)
    z /= np.linalg.norm(z)
    rho = np.outer(z, z.conj())
    result = apply_with_ancilla(event_matrix(F(3, 4)), rho, .37)
    before = np.einsum('iaib->ab', rho.reshape(D, 4, D, 4))
    after = np.einsum('iaib->ab', result.reshape(D, 4, D, 4))
    check("Entangled spectator preserved", np.max(abs(before - after)) < 2e-13,
          f"Random entangled input on dimension 144; spectator residual={np.max(abs(before-after)):.3g}.", "numeric")

    data = []
    for v in [F(0), F(1, 2), F(3, 4), F(1)]:
        for q in [0., .3, .999, 1.]:
            S, norm, ns = experiment(event_matrix(v), q)
            expected = q * 2 * math.sqrt(2) + (1 - q) * 4 * float(v)
            data.append(dict(v=str(v), no_event_probability=q, S=S, expected=expected,
                             residual=abs(S-expected), normalization_error=norm, nonsignalling_error=ns))
    check("Bell score from actual channel and local POVMs", max(d['residual'] for d in data) < 2e-12,
          f"16 tests on channel+Bell ancilla; maximum score residual={max(d['residual'] for d in data):.3g}.", "numeric")
    check("All runs normalized and no-signalling", max(max(d['normalization_error'], d['nonsignalling_error']) for d in data) < 2e-12,
          "All four setting-pairs retained in every test; no filtering or conditional renormalization.", "numeric")
    Sweak, _, _ = experiment(M1, .999)
    check("Weak event probability still exceeds quantum ceiling", Sweak > 2 * math.sqrt(2) + .001,
          f"p=0.001: S={Sweak:.12f}, gap={Sweak-2*math.sqrt(2):.12f}.", "numeric")
    Sboundary, _, _ = experiment(event_matrix(F(1)), 1.)
    check("No-event boundary saturates, does not exceed", abs(Sboundary - 2 * math.sqrt(2)) < 2e-12,
          "At t=0 the same readout returns the Bell-pair quantum optimum.", "numeric")

    # Verify the constructive localizable side from actual Bell measurements.
    max_error = 0.
    for v in [0., .3, .5, 1/math.sqrt(2)]:
        weight = v * math.sqrt(2)
        for x, y, a, b in product(range(2), repeat=4):
            bell = np.trace(PHI @ np.kron((I + (-1)**a * AS[x])/2, (I + (-1)**b * BS[y])/2)).real
            implemented = weight * bell + (1-weight)/4
            target = (1 + v * (-1)**(a+b+x*y))/4
            max_error = max(max_error, abs(implemented-target))
    check("Local implementation below and at threshold", max_error < 2e-13,
          f"Actual Bell POVMs mixed with white noise; probability residual={max_error:.3g}.", "numeric")

    # A joint channel-discrimination input with initially blank pointers gives
    # orthogonal identity and event outputs: exact trace distance from identity=p.
    i = INDEX[0, 0, 0, 0]
    q = F(7, 10)
    dist = sum(abs(q * int(j == i) + (1-q)*M1[j][i] - int(j == i)) for j in range(D))/2
    check("Exact distance-to-identity witness", dist == 1-q,
          "Blank-pointer input yields disjoint branch supports; combined with the channel norm upper bound D_diamond=p.")

    bad_tp = [row[:] for row in M1]
    bad_tp[INDEX[0, 1, 0, 1]][INDEX[0, 0, 0, 0]] += F(1, 10)
    check("Sabotage: missing normalization detected", not tp(bad_tp),
          "A single input column gains 1/10 probability.", "negative control")
    check("Sabotage: non-CP channel detected", tp(event_matrix(F(6, 5))) and not cp(event_matrix(F(6, 5))),
          "v=6/5 is trace preserving but has negative Choi diagonal entries.", "negative control")
    bad_ns = event_matrix(1, "signalling")
    count = nonsignalling_residual_count(bad_ns)
    check("Sabotage: signalling detected", cp(bad_ns) and tp(bad_ns) and count > 0,
          f"CPTP variant a=y,b=0; failed basis identities={count}.", "negative control")
    overwritten = event_matrix(1, "overwrite_inputs")
    check("Sabotage: lost idempotence detected", mm(overwritten, overwritten) != overwritten,
          "Overwriting the setting registers breaks E^2=E and invalidates the simple exponential.", "negative control")
    local = event_matrix(1, "local_parity")
    Sloc, _, _ = experiment(local, .1)
    check("Sabotage: nonlocality witness rejects local parity", cp(local) and tp(local) and nonsignalling_residual_count(local) == 0 and Sloc < 2*math.sqrt(2),
          f"Replace xy with x XOR y: CPTP/no-signalling survive, claimed excess disappears (S={Sloc:.9f}).", "negative control")
    Sclassical, _, _ = experiment(M1, .999, fallback="constant")
    check("Control: Bell fallback is essential at weak probability", Sclassical < 2*math.sqrt(2) and abs(Sclassical-2.002) < 2e-12,
          f"Constant no-event output gives S={Sclassical:.9f}; the all-time witness is not just a printed PR constant.", "negative control")

    report = dict(status="PASS" if all(c['passed'] for c in CHECKS) else "FAIL",
                  scope="Exact finite channel identities plus independent finite numerical Bell readout; not a machine-checked theorem or physical validation.",
                  python=platform.python_version(), numpy=np.__version__, checks=CHECKS, bell_data=data)
    (ROOT / 'verification_results.json').write_text(json.dumps(report, indent=2) + '\n')
    print(f"\n{sum(c['passed'] for c in CHECKS)}/{len(CHECKS)} checks passed")
    sys.exit(0 if report['status'] == 'PASS' else 1)


if __name__ == '__main__':
    main()
