"""
ADVERSARIAL TEST of the PR-event witness -- work order item 1.

The witness in pr_event_witness.py and core_note_checks.py is the entire
evidence for Claim 2 (event locality is not derivable from the operational
axioms). Its numbers had never been sabotage-tested. This file does that.

METHOD. For every published number, break the physics that number is
supposed to report on, and confirm the number MOVES. A number that
survives sabotage is not evidence. Seven checks in this codebase have
already been found that could not fail; this file exists to determine
whether the centerpiece is an eighth.

Each test states the baseline, the sabotage, and what must happen. A test
whose sabotage leaves the number unchanged is reported as DEAD, not
explained away.

Exact linear algebra throughout.
"""
import numpy as np

I2 = np.eye(2, dtype=complex)


def ket(bits):
    v = np.array([1], dtype=complex)
    for b in bits:
        e = np.zeros(2, dtype=complex)
        e[b] = 1
        v = np.kron(v, e)
    return v


def box_kraus(P):
    """Kraus operators on AB for the measure-and-prepare box channel."""
    Ks = []
    for x in range(2):
        for y in range(2):
            for a in range(2):
                for b in range(2):
                    p = P(x, y, a, b)
                    if p > 0:
                        Ks.append(np.sqrt(p) * np.outer(ket([a, b]),
                                                        ket([x, y]).conj()))
    return Ks


def apply_k(Ks, rho):
    return sum(K @ rho @ K.conj().T for K in Ks)


def herm(m):
    return (m + m.conj().T) / 2


def tdist(a, b):
    return 0.5 * np.abs(np.linalg.eigvalsh(herm(a - b))).sum()


def ptrace(rho, keep, dims):
    n = len(dims)
    t = rho.reshape(dims + dims)
    ktot = n
    for i in sorted([i for i in range(n) if i not in keep], reverse=True):
        t = np.trace(t, axis1=i, axis2=ktot + i)
        ktot -= 1
    d = int(np.prod([dims[i] for i in keep]))
    return t.reshape(d, d)


def choi(Ks, d=4):
    J = np.zeros((d * d, d * d), dtype=complex)
    for m in range(d):
        for n in range(d):
            E = np.zeros((d, d), dtype=complex)
            E[m, n] = 1
            J += np.kron(E, apply_k(Ks, E))
    return J / d


def tr_out(J, d=4):
    T = np.zeros((d, d), dtype=complex)
    for m in range(d):
        for n in range(d):
            T[m, n] = np.trace(J[m * d:(m + 1) * d, n * d:(n + 1) * d])
    return T


# ------------------------------------------------------------- boxes
def P_PR(x, y, a, b):
    return 0.5 if (a ^ b) == (x & y) else 0.0


def P_CL(x, y, a, b):
    return 1.0 if (a, b) == (0, 0) else 0.0


def P_SIG(x, y, a, b):
    """b = x. Alice's INPUT reaches Bob's OUTPUT: signaling A->B."""
    return 1.0 if (a == 0 and b == x) else 0.0


def P_noisy(eps):
    def f(x, y, a, b):
        return (1 - eps) * P_PR(x, y, a, b) + eps * 0.25
    return f


def chsh_exact(P):
    """Exact CHSH of the box channel: inputs |xy>, Z-measure both outputs."""
    S = 0.0
    for x in range(2):
        for y in range(2):
            E = sum((-1) ** (a + b) * P(x, y, a, b)
                    for a in range(2) for b in range(2))
            S += E if not (x and y) else -E
    return S


HDR = "%-48s %13s %13s   %s"
ROW = "%-48s %13.6f %13.6f   %s"


def report(name, base, sab, moved_ok, note=""):
    verdict = "MOVED  OK" if moved_ok else "UNCHANGED -- DEAD CHECK"
    print(ROW % (name, base, sab, verdict + (("  " + note) if note else "")))
    return moved_ok


if __name__ == "__main__":
    print("ADVERSARIAL TEST -- PR-event witness (work order item 1)")
    print("=" * 100)
    results = []

    # ================================================== M1: Choi / CPTP
    print()
    print("M1  channel validity (core_note_checks.py)")
    print(HDR % ("check / sabotage", "baseline", "sabotaged", "verdict"))
    print("-" * 100)

    Ks = box_kraus(P_PR)
    J = choi(Ks)
    base_min = float(np.linalg.eigvalsh(herm(J)).min())
    base_tp = float(np.linalg.norm(tr_out(J) - np.eye(4) / 4))

    Jt = np.zeros((16, 16), dtype=complex)
    for m in range(4):
        for n in range(4):
            E = np.zeros((4, 4), dtype=complex)
            E[m, n] = 1
            Jt += np.kron(E, E.T)
    Jt /= 4
    sab_min = float(np.linalg.eigvalsh(herm(Jt)).min())
    results.append(report("Choi min eigenvalue / replace with transpose map",
                          base_min, sab_min, sab_min < -1e-9,
                          "(negative = correctly flags non-CP)"))

    Ks_drop = Ks[:-1]
    sab_tp = float(np.linalg.norm(tr_out(choi(Ks_drop)) - np.eye(4) / 4))
    results.append(report("TP residual / drop one Kraus operator",
                          base_tp, sab_tp, sab_tp > 1e-9))

    Ks_scale = [1.5 * Ks[0]] + list(Ks[1:])
    sab_tp2 = float(np.linalg.norm(tr_out(choi(Ks_scale)) - np.eye(4) / 4))
    results.append(report("TP residual / rescale one Kraus by 1.5",
                          base_tp, sab_tp2, sab_tp2 > 1e-9))

    # ============================================ V2: exact invariances
    print()
    print("V2  no-signaling / A1 invariances (pr_event_witness.py)")
    print(HDR % ("check / sabotage", "baseline", "sabotaged", "verdict"))
    print("-" * 100)

    c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
    plus = (ket([0]) + ket([1])) / np.sqrt(2)
    bc = c8 * ket([0, 0]) + s8 * ket([1, 1])
    alice_inputs = {"|0>": ket([0]), "|1>": ket([1]), "|+>": plus}

    def v2_dB(P):
        K3 = [np.kron(K, I2) for K in box_kraus(P)]
        out = []
        for va in alice_inputs.values():
            v = np.kron(va, bc)
            rout = apply_k(K3, np.outer(v, v.conj()))
            out.append(tdist(ptrace(rout, [1], [2, 2, 2]), I2 / 2))
        return max(out)

    def v2_dB_spread(P):
        """Setting-INDEPENDENCE of Bob's marginal.

        The original checks distance to I/2, which implies independence
        only because I/2 is a fixed target hit by every input. It would
        not generalize to a box whose marginal is setting-independent but
        not uniform. Both forms are reported.
        """
        K3 = [np.kron(K, I2) for K in box_kraus(P)]
        margs = []
        for va in alice_inputs.values():
            v = np.kron(va, bc)
            rout = apply_k(K3, np.outer(v, v.conj()))
            margs.append(ptrace(rout, [1], [2, 2, 2]))
        return max(tdist(m1, m2) for m1 in margs for m2 in margs)

    def v2_dC(Ks3):
        out = []
        for va in alice_inputs.values():
            v = np.kron(va, bc)
            rin = np.outer(v, v.conj())
            rout = apply_k(Ks3, rin)
            out.append(tdist(ptrace(rout, [2], [2, 2, 2]),
                             ptrace(rin, [2], [2, 2, 2])))
        return max(out)

    b_dB, b_dBs = v2_dB(P_PR), v2_dB_spread(P_PR)
    b_dC = v2_dC([np.kron(K, I2) for K in box_kraus(P_PR)])
    s_dB, s_dBs = v2_dB(P_SIG), v2_dB_spread(P_SIG)
    results.append(report("Bob marginal = I/2 / swap in signaling box b=x",
                          b_dB, s_dB, s_dB > 1e-9))
    results.append(report("Bob marginal SETTING-INDEPENDENT / same sabotage",
                          b_dBs, s_dBs, s_dBs > 1e-9,
                          "(stricter form)"))

    X = np.array([[0, 1], [1, 0]], dtype=complex)
    s_dC = v2_dC([np.kron(K, X) for K in box_kraus(P_PR)])
    results.append(report("rho_C untouched / make the event act on C too",
                          b_dC, s_dC, s_dC > 1e-9))

    # ==================================================== V3: CHSH = 4
    print()
    print("V3  CHSH of the event (pr_event_witness.py)")
    print(HDR % ("check / sabotage", "baseline", "sabotaged", "verdict"))
    print("-" * 100)

    base_chsh = chsh_exact(P_PR)
    for eps in (0.1, 0.25, 0.5, 1.0):
        s = chsh_exact(P_noisy(eps))
        results.append(report("CHSH / mix PR with uniform noise eps=%.2f" % eps,
                              base_chsh, s, abs(s - base_chsh) > 1e-9))
    s_cl = chsh_exact(P_CL)
    results.append(report("CHSH / swap in the classical control box",
                          base_chsh, s_cl, abs(s_cl - base_chsh) > 1e-9,
                          "(realizable control)"))

    # ===================================================== the verdict
    print()
    print("=" * 100)
    dead = [i for i, ok in enumerate(results) if not ok]
    print("sabotages applied: %d    detected: %d    NOT detected: %d"
          % (len(results), sum(results), len(dead)))
    if dead:
        print("RESULT: the witness contains checks that survive sabotage.")
        print("        Claim 2's evidence is NOT established. See rows above.")
    else:
        print("RESULT: every published number moved under targeted sabotage.")
        print("        The PR-event witness discriminates at the level of")
        print("        these checks.")
    print()
    print("SCOPE -- what this does NOT establish:")
    print("  * It shows the CHECKS detect broken physics. It does not")
    print("    re-derive the theorem and cannot tell you the axioms are the")
    print("    right axioms.")
    print("  * V1 and M2 are Monte Carlo against an exact enumerator.")
    print("    Sabotaging the SAMPLER is a separate test, not covered here.")
    print("  * Finite-dimensional, finite-event. Continuum gap untouched.")
    assert not dead, "a published number survived sabotage"
