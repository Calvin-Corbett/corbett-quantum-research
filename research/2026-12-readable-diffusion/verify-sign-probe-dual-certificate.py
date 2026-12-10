"""Verify the rational bound on the optimum hidden-kick sign error."""

import json
from fractions import Fraction
from functools import lru_cache
from math import prod
from pathlib import Path

from mpmath import iv

iv.dps = 65


def verify(data):
    if not __debug__:
        raise RuntimeError("Run the verifier without Python's -O flag.")
    scale = data["denominator"]
    L = data["L"]
    n = data["n"]
    beta = Fraction(data["beta"], scale)
    alpha = Fraction(data["alpha"], scale)

    def symmetric(raw):
        out = [[0] * n for _ in range(n)]
        i = 0
        for j in range(n):
            for k in range(j, n):
                out[j][k] = out[k][j] = raw[i]
                i += 1
        assert i == len(raw)
        return out

    A = symmetric(data["A"])
    B = symmetric(data["B"])
    M = [
        [
            (
                (A if i < n else B)[i % n][j % n]
                if (i < n) == (j < n)
                else (scale if i % n == j % n else 0)
            )
            for j in range(2 * n)
        ]
        for i in range(2 * n)
    ]
    # Fraction-free elimination tests the leading principal minors exactly.
    last = 1
    for k in range(2 * n):
        d = M[k][k]
        assert d > 0, ("nonpositive pivot", k)
        for j in range(k + 1, 2 * n):
            for i in range(j, 2 * n):
                value, rem = divmod(d * M[i][j] - M[i][k] * M[k][j], last)
                assert rem == 0
                M[i][j] = M[j][i] = value
        last = d
    # From this point on the matrices represent A-I and B-I.
    for i in range(n):
        A[i][i] -= scale
        B[i][i] -= scale
    rho = max(sum(abs(e) for e in row) for row in A + B)
    rho = Fraction(rho, scale)
    assert beta > 0
    pmax = 1
    while 2 * L * (1 + rho) - beta * pmax * pmax > alpha:
        pmax += 1

    def val(x):
        x = Fraction(x)
        return iv.mpf(x.numerator) / x.denominator

    beta_i, alpha_i = val(beta), val(alpha)
    M2 = val(2 * L * rho * (2 * L) ** 2 + 2 * beta)
    M4 = val(2 * L * rho * (2 * L) ** 4)
    root = [iv.sqrt(L * (2 * j + 1)) for j in range(n)]
    aa = [
        [
            (j, k, val(Fraction((1 if j == k else 2) * A[j][k], scale)))
            for j in range(n)
            for k in range(j, n)
        ],
        [
            (j, k, val(Fraction((1 if j == k else 2) * B[j][k], scale)))
            for j in range(n)
            for k in range(j, n)
        ],
    ]

    def quad(x, y, a):
        return sum(
            w * x[j] * y[k] if j == k else w * (x[j] * y[k] + x[k] * y[j]) / 2
            for j, k, w in a
        )

    @lru_cache(None)
    def state(p):
        k0 = p * L / 2
        k = val(k0)
        cos_k, sin_k = iv.cos(k), iv.sin(k)
        if k0 == 0:
            b = [iv.mpf(1)] + [iv.mpf(0)] * (n - 1)
            db = [iv.mpf(0), iv.mpf(1) / 3] + [iv.mpf(0)] * (n - 2)
        else:
            if k0 < 1:
                # The first omitted term bounds the alternating series tail.
                b = []
                for j in range(n):
                    term = iv.mpf(1)
                    out = term
                    for m in range(1, 25):
                        term = -term * k * k / (2 * m * (2 * j + 2 * m + 1))
                        out += term
                    error = abs(term * k * k / (50 * (2 * j + 51)))
                    b.append(
                        k**j
                        / prod(range(1, 2 * j + 2, 2))
                        * (out + iv.mpf([-1, 1]) * error)
                    )
            else:
                b = [sin_k / k, (sin_k / k - cos_k) / k]
                for j in range(1, n - 1):
                    b.append((2 * j + 1) / k * b[-1] - b[-2])
            db = [-b[1]] + [b[j - 1] - (j + 1) * b[j] / k for j in range(1, n)]
        x = [[], []]
        y = [[], []]
        for j in range(n):
            co, si = [
                (cos_k, sin_k),
                (-sin_k, cos_k),
                (-cos_k, -sin_k),
                (sin_k, -cos_k),
            ][j % 4]
            x[0].append(root[j] * b[j] * co)
            x[1].append(root[j] * b[j] * si)
            y[0].append(L * root[j] * (db[j] * co - b[j] * si) / 2)
            y[1].append(L * root[j] * (db[j] * si + b[j] * co) / 2)
        return (
            2 * L
            + 2 * sum(quad(x[i], x[i], aa[i]) for i in range(2))
            - beta_i * val(p * p),
            4 * sum(quad(x[i], y[i], aa[i]) for i in range(2)) - 2 * beta_i * val(p),
        )

    def up(*x):
        return max(t.b for t in x)

    stack = [(Fraction(0), Fraction(pmax))]
    pieces = 0
    tight = 0
    while stack:
        a, b = stack.pop()
        fa, ga = state(a)
        fb, gb = state(b)
        h = val(b - a)
        if up(fa, fb) + M2 * h * h / 8 <= alpha_i.a:
            pieces += 1
            continue
        # A cubic stays below its largest Bernstein coefficient.
        if up(fa, fa + h * ga / 3, fb - h * gb / 3, fb) + M4 * h**4 / 384 <= alpha_i.a:
            pieces += 1
            tight += 1
            continue
        assert up(fa, fb) <= alpha_i.a, ("certificate failed at endpoint", a, b, fa, fb)
        assert b - a > Fraction(1, 2**21), ("excessive subdivision", a, b)
        m = (a + b) / 2
        stack.extend(((a, m), (m, b)))
    print("PSD proved by integer elimination. Momentum tail cutoff", pmax)
    print(
        "Interval certificate:",
        pieces,
        "accepted cells,",
        tight,
        "using cubic error bounds,",
        state.cache_info().currsize,
        "point evaluations",
    )
    print("global lower bound", (L - (alpha_i + beta_i) / 2) / iv.sqrt(2 * iv.pi))


if __name__ == "__main__":
    certificate = Path(__file__).with_name(
        "selector-gaussian-clock-sign-probe-dual-certificate.json"
    )
    verify(json.loads(certificate.read_text(encoding="utf-8")))
