"""Data generator for mediator_threshold_range.py (mediator-axioms.md section 4c).

Exact Taylor coefficients d_n(gamma), n <= K, of det(rho_AB(t; gamma)^{T_B}) as polynomials in gamma
with rational coefficients, for the qutrit disjoint-transition model.  Each of the 16 conserved
(Z_A, Z_B) sectors is expanded exactly (Gaussian rationals, gamma symbolic); the 4x4 determinant
is expanded as a truncated power series.  Checks: d_0..d_8 = 0 and d_9 = 4 gamma / 135.

Usage: python mediator_threshold_coeffs.py [K]   (K = 80 takes ~9 min; writes data/mediator_threshold_dn_K<K>.json:
a list indexed by n of {gamma power (str): rational "p/q"})."""
from fractions import Fraction as F
import itertools, time, json, sys, os

K = int(sys.argv[1]) if len(sys.argv) > 1 else 80
T0 = time.time()
Z = (F(0), F(0))


def cadd(a, b): return (a[0] + b[0], a[1] + b[1])
def cmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def padd(p, q):
    out = dict(p)
    for k, v in q.items():
        out[k] = cadd(out.get(k, Z), v)
    return {k: v for k, v in out.items() if v != Z}


def pmul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            out[a + b] = cadd(out.get(a + b, Z), cmul(x, y))
    return {k: v for k, v in out.items() if v != Z}


def pscale(p, c):
    out = {}
    for k, v in p.items():
        w = cmul(v, c)
        if w != Z:
            out[k] = w
    return out


def pshift(p): return {k + 1: v for k, v in p.items()}


ONE, I_, MI = (F(1), F(0)), (F(0), F(1)), (F(0), F(-1))
T01 = [[Z, ONE, Z], [ONE, Z, Z], [Z, Z, Z]]
T12 = [[Z, Z, Z], [Z, Z, I_], [Z, MI, Z]]


def H(za, zb):
    return [[cadd(cmul((F(za), F(0)), T01[i][j]), cmul((F(zb), F(0)), T12[i][j])) for j in range(3)] for i in range(3)]


def apply(H1, H2, X):
    out = [[{} for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            s = {}
            for k in range(3):
                if H1[i][k] != Z:
                    s = padd(s, pscale(X[k][j], H1[i][k]))
                if H2[k][j] != Z:
                    s = padd(s, pscale(X[i][k], (-H2[k][j][0], -H2[k][j][1])))
            s = pscale(s, MI)
            if i != j:
                s = padd(s, pscale(pshift(X[i][j]), (F(-1), F(0))))
            out[i][j] = s
    return out


keys = list(itertools.product([1, -1], repeat=4))
series = {}
for key in keys:
    H1, H2 = H(key[0], key[1]), H(key[2], key[3])
    X = [[{0: (F(1, 12), F(0))} for _ in range(3)] for _ in range(3)]
    cs = []
    for n in range(K + 1):
        if n > 0:
            X = apply(H1, H2, X)
            X = [[{k: (v[0] / n, v[1] / n) for k, v in X[i][j].items()} for j in range(3)] for i in range(3)]
        cs.append(padd(padd(X[0][0], X[1][1]), X[2][2]))
    series[key] = cs
print("moments %.1fs" % (time.time() - T0), flush=True)

zval = {0: 1, 1: -1}
PT = [[series[(zval[i // 2], zval[j % 2], zval[j // 2], zval[i % 2])] for j in range(4)] for i in range(4)]


def smul(a, b):
    out = [{} for _ in range(K + 1)]
    for i, x in enumerate(a):
        if not x:
            continue
        for j in range(K + 1 - i):
            y = b[j]
            if y:
                out[i + j] = padd(out[i + j], pmul(x, y))
    return out


def sadd(a, b): return [padd(x, y) for x, y in zip(a, b)]
def sneg(a): return [pscale(x, (F(-1), F(0))) for x in a]


def sdet(M):
    if len(M) == 1:
        return M[0][0]
    tot = [{} for _ in range(K + 1)]
    for j in range(len(M)):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        t_ = smul(M[0][j], sdet(minor))
        tot = sadd(tot, sneg(t_) if j % 2 else t_)
    return tot


d = sdet(PT)
print("det series %.1fs" % (time.time() - T0), flush=True)
assert all(all(v[1] == 0 for v in dn.values()) for dn in d), "det coefficients not real"
d = [{k: v[0] for k, v in dn.items()} for dn in d]
assert all(not dn for dn in d[:9]), [d[n] for n in range(9)]
assert d[9] == {1: F(4, 135)}, d[9]
print("d9 =", d[9], " d10 =", d[10])
json.dump([{str(k): str(v) for k, v in dn.items()} for dn in d], open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "mediator_threshold_dn_K%d.json" % K), "w"))
print("saved; max gamma degree", max(max(dn) for dn in d if dn))
