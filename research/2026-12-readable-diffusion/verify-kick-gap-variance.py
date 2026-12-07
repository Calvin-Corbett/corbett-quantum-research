"""Verify the pointwise witness used for the finite kick-window bound."""

from fractions import Fraction

from mpmath import iv

iv.dps = 40
pi = iv.pi


def interval(a, b):
    def endpoint(q):
        return iv.mpf(q.numerator) / q.denominator

    return iv.mpf([endpoint(a).a, endpoint(b).b])


def witness(u):
    return (
        u**2
        - 3
        + (10 - 2 * u**2) * iv.cos(pi * u / 2) / pi
        + 2 * u * iv.sin(pi * u / 2)
    )


def curvature(u):
    return (
        2
        + (pi * (u**2 - 1) / 2 - 4 / pi) * iv.cos(pi * u / 2)
        + (4 - pi**2 / 2) * u * iv.sin(pi * u / 2)
    )


def verify():
    if not __debug__:
        raise RuntimeError("Run the verifier without Python's -O flag.")

    # For u>=6, this quadratic lower bound is positive and increasing.
    a = 1 - 2 / pi
    assert (36 * a - 12 + 10 / pi - 3).a > 0
    assert (12 * a - 2).a > 0

    # The witness and its first derivative vanish exactly at u=1 and u=3.
    radius = Fraction(1, 10)
    for root in (1, 3):
        assert curvature(interval(root - radius, root + radius)).a > 0

    queue = [
        (Fraction(0), 1 - radius),
        (1 + radius, 3 - radius),
        (3 + radius, Fraction(6)),
    ]
    accepted = 0
    while queue:
        left, right = queue.pop()
        if witness(interval(left, right)).a > 0:
            accepted += 1
            continue
        if right - left < Fraction(1, 2**20):
            raise ArithmeticError(f"Uncertified interval [{left}, {right}]")
        mid = (left + right) / 2
        queue.extend(((left, mid), (mid, right)))
    print(f"Verified positive on {accepted} cells and strictly convex near both roots.")


if __name__ == "__main__":
    verify()
