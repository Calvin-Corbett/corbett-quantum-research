"""Verify the exact variational coefficient for the five-point kick grid."""

from fractions import Fraction
from functools import lru_cache

from mpmath import iv, mp

iv.dps = 55
mp.dps = 65
ORDERS = (2, 3, 4)
SIGNS = (1, -1, 1)
CENTERS = tuple(
    Fraction(s)
    for s in (
        "-9.282418319246388711694395",
        "12.25775429899585320064917",
        "-5.268166128351600060049851",
        "0.9725583642767179502164445",
        "2.942282200661412077980973",
        "5.029066728988260502075361",
    )
)
RADIUS = Fraction(1, 10**20)
COLLAR = Fraction(1, 200)


def number(q):
    q = Fraction(q)
    return iv.mpf(q.numerator) / q.denominator


def interval(left, right):
    return iv.mpf([number(left).a, number(right).b])


def derivatives(y, n, dn, ddn):
    return (
        n / y**2,
        dn / y**2 - 2 * n / y**3,
        ddn / y**2 - 4 * dn / y**3 + 6 * n / y**4,
    )


def sine_jet(k, y):
    x = y / 2
    s, c, sk, ck = iv.sin(x), iv.cos(x), iv.sin(k * x), iv.cos(k * x)
    return derivatives(y, sk - k * s, k * (ck - c) / 2, (k * s - k * k * sk) / 4)


def cosine_jet(k, y):
    x = y / 2
    s, c, sk, ck = iv.sin(x), iv.cos(x), iv.sin(k * x), iv.cos(k * x)
    return derivatives(
        y, ck - 1 - k * k * (c - 1), (k * k * s - k * sk) / 2, k * k * (c - ck) / 4
    )


def j_jet(y):
    x = y / 2
    return derivatives(y, 8 * (1 - iv.cos(x)), 4 * iv.sin(x), 2 * iv.cos(x))


def system(state):
    u, y = state[:3], state[3:]
    f = [None] * 6
    matrix = [[iv.mpf(0) for _ in range(6)] for _ in range(6)]
    for i, location in enumerate(y):
        jets = [sine_jet(k, location) for k in ORDERS]
        value, slope, curvature = (
            sum(w * j[n] for w, j in zip(u, jets)) for n in range(3)
        )
        f[i], f[i + 3] = value - SIGNS[i], slope
        for k, jet in enumerate(jets):
            matrix[i][k] = jet[0]
            matrix[i + 3][k] = jet[1]
        matrix[i][i + 3] = slope
        matrix[i + 3][i + 3] = curvature
    return f, matrix


def root_box():
    center = [number(x) for x in CENTERS]
    box = [interval(x - RADIUS, x + RADIUS) for x in CENTERS]
    radius = number(RADIUS)
    f, jac = system(center)
    _, jac_box = system(box)

    # Approximate an inverse to propose a contraction; verify it using intervals.
    inverse_guess = (
        mp.matrix([[mp.mpf(float(x.mid)) for x in row] for row in jac]) ** -1
    )
    denominator = 10**35
    preconditioner = [
        [
            number(
                Fraction(int(mp.nint(inverse_guess[i, j] * denominator)), denominator)
            )
            for j in range(6)
        ]
        for i in range(6)
    ]
    for i, row in enumerate(preconditioner):
        center_step = abs(sum(w * z for w, z in zip(row, f))).b
        derivative_row = sum(
            abs(int(i == j) - sum(row[k] * jac_box[k][j] for k in range(6))).b
            for j in range(6)
        )
        assert derivative_row.b < 1
        assert (center_step + derivative_row * radius).b < radius.a
    return box


def determinant(a):
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )


def solve3(matrix, rhs):
    det = determinant(matrix)
    assert det.a > 0 or det.b < 0
    return [
        determinant(
            [
                [rhs[i] if j == column else entry for j, entry in enumerate(row)]
                for i, row in enumerate(matrix)
            ]
        )
        / det
        for column in range(3)
    ]


def norm_jet(y, u, v):
    sine = [sine_jet(k, y) for k in ORDERS]
    cosine = [cosine_jet(k, y) for k in ORDERS]
    j = j_jet(y)
    p = [sum(w * f[n] for w, f in zip(u, sine)) for n in range(3)]
    q = [2 * j[n] / iv.pi + sum(w * f[n] for w, f in zip(v, cosine)) for n in range(3)]
    return p[0] ** 2 + q[0] ** 2, 2 * (
        p[1] ** 2 + p[0] * p[2] + q[1] ** 2 + q[0] * q[2]
    )


def global_curvature(u, v):
    p, q = [], []
    for n in range(3):
        h = number(Fraction(1, 2))
        factor = (n + 1) * (n + 2)
        p.append(
            sum(
                abs(w).b * ((k * h) ** (n + 2) + k * h ** (n + 2))
                for k, w in zip(ORDERS, u)
            )
            / factor
        )
        q.append(
            (
                2 * h**n
                + sum(
                    abs(w).b * ((k * h) ** (n + 2) + k * k * h ** (n + 2))
                    for k, w in zip(ORDERS, v)
                )
            )
            / factor
        )
    return 2 * (p[1] ** 2 + p[0] * p[2] + q[1] ** 2 + q[0] * q[2])


def verify():
    if not __debug__:
        raise RuntimeError("Run the verifier without Python's -O flag.")
    u1, u2, u3, y1, y2, y3 = root_box()
    u, locations = (u1, u2, u3), (y1, y2, y3)
    v = solve3(
        [[cosine_jet(k, y)[0] for k in ORDERS] for y in locations],
        [-2 * j_jet(y)[0] / iv.pi for y in locations],
    )
    # At each exact root the norm squared is one and its derivative is zero.
    # Check strict concavity in a collar around each root.
    collars = [(y - COLLAR, y + COLLAR) for y in CENTERS[3:]]
    for left, right in collars:
        for i in range(16):
            a = left + (right - left) * i / 16
            b = left + (right - left) * (i + 1) / 16
            assert norm_jet(interval(a, b), u, v)[1].b < 0
    parts = [Fraction(0), *(edge for pair in collars for edge in pair), Fraction(13, 2)]
    stack = list(zip(parts[::2], parts[1::2]))
    curvature = global_curvature(u, v)

    @lru_cache(maxsize=None)
    def point(x):
        if not x:
            return (2 / iv.pi) ** 2
        return norm_jet(number(x), u, v)[0]

    checked = 0
    while stack:
        a, b = stack.pop()
        if max(point(a).b, point(b).b) + curvature * number(b - a) ** 2 / 8 <= 1:
            checked += 1
            continue
        if b - a < Fraction(1, 2**30):
            raise ArithmeticError(f"Uncertified cell [{a}, {b}]")
        mid = (a + b) / 2
        stack.extend(((a, mid), (mid, b)))

    rhs = [number(Fraction(k - k**3, 8)) for k in ORDERS]
    signed = [s * y for s, y in zip(SIGNS, locations)]
    weights = solve3([[y * y * sine_jet(k, y)[0] for y in signed] for k in ORDERS], rhs)
    assert all(w.a > 0 for w in weights)
    slope = (iv.pi / 2) ** 3 * sum(w * d for w, d in zip(u, rhs))
    print(f"Verified three contacts and {checked} complementary cells.")
    print("Positive tail weights", *weights)
    print("Sharp exact-readout variance slope", slope)


if __name__ == "__main__":
    verify()
