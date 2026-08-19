"""
Test of ONE mapping: "rendered" = "left a record".

SCOPE WARNING. The Rendering Theory document was not supplied; the
placeholder in the request was never filled. Nothing here is extracted
from that document. The single claim tested below is the one stated in
full in the request itself:

    "the past is fixed exactly as far as records reach"

mapped against GP / GP-3. Everything else in the extract-and-classify
task is blocked for want of the source.

WHAT IS BEING TESTED
--------------------
If "fixed" = "recorded", then the boundary of the fixed past should sit
at the record layer: above it facts are determinate, below it they are
not. GP already partitions a selector into three layers. So the mapping
is testable as a question about WHERE the empirical boundary sits and
whether it MOVES.

Access levels, each an exact joint distribution over a two-event comb:
    A1  system only                      (records erased / never granted)
    A2  system + record                  (records held)
    A3  system + record + sub-branch     (below record granularity)

Pairs compared:
    GAUGE PAIR       MP_Z vs MP_Z'  -- same instrument, rotated sub-Kraus
    EMPIRICAL PAIR   MP_Z vs MP_X   -- genuinely different instruments

CONTROLS (this suite is useless without them; seven checks in this
codebase have already been found that could only come out one way):

    C-a  The gauge pair must read 0 at A2 and NONZERO at A3. If it were
         0 at A3 too, the gauge orbit would be trivial and the whole
         comparison would be measuring nothing.
    C-b  The empirical pair must read NONZERO at A2. If it were 0, the
         record layer would carry no empirical content and A2 would be
         vacuous.
    C-c  A1 MUST BE ABLE TO FIRE. A selector with a genuinely different
         average channel must give A1 > 0. Without this, an A1 = 0
         reading proves nothing -- it could mean "indistinguishable" or
         it could mean "A1 is broken". This is the control that the
         objectivity_redteam A1 check was missing.
"""
import numpy as np
from collections import defaultdict

TOL = 1e-12
I2 = np.eye(2, dtype=complex)


def basis_vecs(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return [np.array([c, s], dtype=complex), np.array([-s, c], dtype=complex)]


def mp_decomp(theta, V=None):
    """Measure-and-prepare in the theta basis. Returns {record: [Kraus]}."""
    e = basis_vecs(theta)
    out = {}
    for j in (0, 1):
        Ks = [np.outer(e[i], e[j].conj()) / np.sqrt(2) for i in (0, 1)]
        if V is not None:
            Ks = [sum(V[k, i] * Ks[i] for i in (0, 1)) for k in (0, 1)]
        out[j] = Ks
    return out


def pauli_decomp():
    """Records = which Pauli fired. Same average channel, different records."""
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Z = np.array([[1, 0], [0, -1]], dtype=complex)
    return {p: [P / 2] for p, P in zip("IXYZ", (I2, X, Y, Z))}


def dephase_only():
    """DIFFERENT average channel -- the C-c control selector."""
    Z = np.array([[1, 0], [0, -1]], dtype=complex)
    return {0: [I2 / np.sqrt(2)], 1: [Z / np.sqrt(2)]}


th = np.pi / 3
V = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]], dtype=complex)
MP_Z, MP_X, MP_Zp = mp_decomp(0.0), mp_decomp(np.pi / 2), mp_decomp(0.0, V)
PAULI, DEPH = pauli_decomp(), dephase_only()

c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
RHO0 = np.outer(np.array([c8, s8], dtype=complex),
                np.array([c8, s8], dtype=complex).conj())
MX = [np.outer(v, v.conj()) for v in basis_vecs(np.pi / 2)]
MZ = [np.outer(v, v.conj()) for v in basis_vecs(0.0)]


def multitime(dec, subbranch=False):
    """Exact P(r1, r2, m).

    NOTE ON PROTOCOL. An earlier version placed a projective X measurement
    BETWEEN the two events. That reset the system state, so every selector
    reached the second event in the same post-measurement state and the
    system-only level A1 read 0.000000 for every pair -- including a pair
    built to have genuinely different average channels. Control C-c caught
    it. With the intermediate measurement removed, A1 is sensitive to the
    average channel, which is what the erasure question requires.
    """
    dist = defaultdict(float)

    def branches(rho):
        for r, Ks in dec.items():
            for idx, K in enumerate(Ks):
                out = K @ rho @ K.conj().T
                p = np.real(np.trace(out))
                if p > TOL:
                    yield ((r, idx) if subbranch else r), p, out / p

    for r1, p1, s1 in branches(RHO0):
        for r2, p2, s2 in branches(s1):
            for m in (0, 1):
                q = np.real(np.trace(MZ[m] @ s2))
                if q > TOL:
                    dist[(r1, r2, m)] += p1 * p2 * q
    return dist


def marg_system_only(d):
    """A1: erase the records, keep only the system readout."""
    o = defaultdict(float)
    for (r1, r2, m), v in d.items():
        o[(m,)] += v
    return o


def tvd(d1, d2):
    ks = set(d1) | set(d2)
    return 0.5 * sum(abs(d1.get(k, 0.0) - d2.get(k, 0.0)) for k in ks)


def levels(decA, decB):
    A = multitime(decA)
    B = multitime(decB)
    a2 = tvd(A, B)
    a1 = tvd(marg_system_only(A), marg_system_only(B))
    a3 = tvd(multitime(decA, True), multitime(decB, True))
    return a1, a2, a3


if __name__ == "__main__":
    print("Mapping test: 'rendered' = 'left a record', against GP / GP-3")
    print("=" * 74)
    print("%-34s %10s %10s %10s" % ("pair", "A1 system", "A2 +record", "A3 +sub"))
    print("-" * 74)

    g1, g2, g3 = levels(MP_Z, MP_Zp)
    print("%-34s %10.6f %10.6f %10.6f" % ("GAUGE  MP_Z vs MP_Z'", g1, g2, g3))
    e1, e2, e3 = levels(MP_Z, MP_X)
    print("%-34s %10.6f %10.6f %10.6f" % ("EMPIRICAL  MP_Z vs MP_X", e1, e2, e3))
    p1, p2, p3 = levels(MP_Z, PAULI)
    print("%-34s %10.6f %10.6f %10.6f" % ("EMPIRICAL  MP_Z vs PAULI", p1, p2, p3))
    d1, d2, d3 = levels(MP_Z, DEPH)
    print("%-34s %10.6f %10.6f %10.6f" % ("C-c CONTROL  MP_Z vs DEPH", d1, d2, d3))

    print()
    print("CONTROLS")
    ca = (g2 < 1e-9) and (g3 > 1e-9)
    cb = (e2 > 1e-9) or (p2 > 1e-9)
    cc = (d1 > 1e-9)
    print("  C-a gauge pair: 0 at A2 and nonzero at A3        %s" % ("PASS" if ca else "FAIL"))
    print("  C-b empirical pair nonzero at A2                 %s" % ("PASS" if cb else "FAIL"))
    print("  C-c A1 CAN fire (different average channel)      %s  A1=%.6f"
          % ("PASS" if cc else "FAIL", d1))
    if not cc:
        print("      -> A1 readings below are UNINTERPRETABLE. Stop here.")
    print()

    print("RESULT")
    print("  Erasing records collapses MP_Z vs MP_X from %.6f to %.6f." % (e2, e1))
    print("  Erasing records collapses MP_Z vs PAULI from %.6f to %.6f." % (p2, p1))
    print("  The same erasure leaves the C-c pair at %.6f, so A1 is live." % d1)
    print()
    print("  So the 'record boundary' is real and computable. But it is the")
    print("  SAME boundary GP already draws between layer 1 (average channel,")
    print("  empirical but coarse) and layer 2 (record-resolved instrument),")
    print("  and GP-3 already states it is relative to the licensed record")
    print("  set. The mapping reproduces GP layer 1 / layer 2 exactly.")
    assert ca and cb and cc, "a control failed; the table above is not interpretable"
