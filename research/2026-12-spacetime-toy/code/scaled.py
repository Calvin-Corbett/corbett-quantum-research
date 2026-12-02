"""Matrix-free engine for the scaled runs (e23).  Same physics as lib.py + e7/e10/e12:

    H(J) = -sum_{i<j} J_ij Z_i Z_j  -  h sum_i X_i        (lib.build(..., 'ising', h))
    psi(tau) = exp(-i tau H) |+>^n                         (the "time burst")
    I_ij = S_i + S_j - S_ij                                (pairwise mutual information, natural log)
    J_new = k * I,   J <- (1-mix) J + mix J_new            (the loop)

No Hamiltonian matrix is ever built.  The ZZ part is diagonal (a phase per basis state); the X part
is a product of identical single-qubit rotations.  Time evolution uses a 4th-order Suzuki splitting
of these two pieces; the step count is checked by halving dt (see e23.py dtcheck).

Qubit q is bit (n-1-q) of the basis index, exactly as in lib.py, so psi.reshape([2]*n) has axis q.
Runs on the GPU through cupy when available (complex128 throughout), otherwise numpy.
"""
import itertools, math, os
import numpy as np

try:
    if os.environ.get("TOY_CPU"):
        raise ImportError
    import cupy as cp
    cp.cuda.runtime.getDeviceCount()
    xp = cp
    GPU = True
except Exception:  # no cupy / no CUDA device
    cp = None
    xp = np
    GPU = False

if GPU:
    _xrot = cp.ElementwiseKernel(
        "int64 stride, float64 c, float64 s", "raw complex128 psi",
        """
        long long lo = i % stride, hi = i / stride;
        long long a = hi * 2 * stride + lo, b = a + stride;
        complex<double> x = psi[a], y = psi[b];
        psi[a] = complex<double>(c * x.real() - s * y.imag(), c * x.imag() + s * y.real());
        psi[b] = complex<double>(c * y.real() - s * x.imag(), c * y.imag() + s * x.real());
        """,
        "toy_xrot",
    )
    # All pair reduced density matrices in one launch: blockIdx.y = pair.  Each thread walks the
    # basis states with both pair bits zero, loads the 4 amplitudes and accumulates the upper
    # triangle of a a^dagger (4 real diagonal + 6 complex off-diagonal = 16 doubles); blocks reduce
    # in shared memory and write partial sums that are added up afterwards.
    _pair_rdm = cp.RawKernel(
        r"""
        extern "C" __global__
        void pair_rdm(const double2* psi, const int* pb, long long Dq, double* out) {
            const int p = blockIdx.y, bi = pb[2 * p], bj = pb[2 * p + 1];   // bi > bj
            double acc[16];
            for (int k = 0; k < 16; k++) acc[k] = 0.0;
            const long long lj = (1LL << bj) - 1, li = (1LL << bi) - 1;
            for (long long t = blockIdx.x * (long long)blockDim.x + threadIdx.x; t < Dq;
                 t += (long long)gridDim.x * blockDim.x) {
                long long x = ((t & ~lj) << 1) | (t & lj);
                x = ((x & ~li) << 1) | (x & li);
                double2 a[4];
                a[0] = psi[x];
                a[1] = psi[x | (1LL << bj)];
                a[2] = psi[x | (1LL << bi)];
                a[3] = psi[x | (1LL << bi) | (1LL << bj)];
                for (int k = 0; k < 4; k++) acc[k] += a[k].x * a[k].x + a[k].y * a[k].y;
                int o = 4;
                for (int k = 0; k < 4; k++)
                    for (int l = k + 1; l < 4; l++) {      // a_k * conj(a_l)
                        acc[o]     += a[k].x * a[l].x + a[k].y * a[l].y;
                        acc[o + 1] += a[k].y * a[l].x - a[k].x * a[l].y;
                        o += 2;
                    }
            }
            __shared__ double sh[256 * 16];
            for (int k = 0; k < 16; k++) sh[threadIdx.x * 16 + k] = acc[k];
            __syncthreads();
            for (int s = blockDim.x / 2; s > 0; s >>= 1) {
                if (threadIdx.x < s)
                    for (int k = 0; k < 16; k++) sh[threadIdx.x * 16 + k] += sh[(threadIdx.x + s) * 16 + k];
                __syncthreads();
            }
            if (threadIdx.x == 0)
                for (int k = 0; k < 16; k++)
                    out[((long long)p * gridDim.x + blockIdx.x) * 16 + k] = sh[k];
        }
        """,
        "pair_rdm",
    )


def to_host(a):
    return cp.asnumpy(a) if GPU else a


def spins(m):
    """(2^m, m) array of s = 1-2b, qubit 0 = most significant bit."""
    idx = np.arange(2 ** m)
    b = (idx[:, None] >> (m - 1 - np.arange(m))) & 1
    return (1 - 2 * b).astype(np.float64)


def jmatrix(J, n):
    M = np.zeros((n, n))
    for (i, j), c in J.items():
        M[i, j] = M[j, i] = c
    return M


def zz_energy(Jm):
    """Diagonal of -sum_{i<j} J_ij Z_i Z_j as a length-2^n device vector (split-bits trick)."""
    n = Jm.shape[0]
    nh = n // 2
    nl = n - nh
    Sh = xp.asarray(spins(nh))
    Sl = xp.asarray(spins(nl))
    Jg = xp.asarray(Jm)
    Jhh, Jll, Jhl = Jg[:nh, :nh], Jg[nh:, nh:], Jg[:nh, nh:]
    Ehh = -0.5 * xp.sum((Sh @ Jhh) * Sh, axis=1)
    Ell = -0.5 * xp.sum((Sl @ Jll) * Sl, axis=1)
    E = Ehh[:, None] + Ell[None, :] - (Sh @ Jhl) @ Sl.T
    return E.reshape(-1)


def _xrot_all(psi, n, theta):
    """Apply exp(+i theta_q X_q) on every qubit, i.e. exp(-i dt (-h_q X)) with theta_q = h_q dt.
    theta: one number for all qubits, or one per qubit (site-dependent field, used by e25)."""
    thetas = np.broadcast_to(np.asarray(theta, dtype=float), (n,))
    D = psi.size
    for q in range(n):
        c, s = math.cos(thetas[q]), math.sin(thetas[q])
        stride = 1 << (n - 1 - q)
        if GPU:
            _xrot(np.int64(stride), c, s, psi, size=D // 2)
        else:
            v = psi.reshape(-1, 2, stride)
            x = v[:, 0, :].copy()
            v[:, 0, :] = c * x + 1j * s * v[:, 1, :]
            v[:, 1, :] = c * v[:, 1, :] + 1j * s * x


_P4 = 1.0 / (4.0 - 4.0 ** (1.0 / 3.0))
_S4 = [_P4, _P4, 1 - 4 * _P4, _P4, _P4]


def burst(Jm, h, tau, n, dt=0.05):
    """psi = exp(-i tau H) |+>^n with 4th-order Suzuki: S2(x)=e^{-iZ x/2} e^{-iX x} e^{-iZ x/2}."""
    D = 2 ** n
    E = zz_energy(Jm)
    psi = xp.full(D, 1.0 / math.sqrt(D), dtype=xp.complex128)
    steps = max(1, math.ceil(tau / dt - 1e-12))
    d = tau / steps
    half = {w: xp.exp(-0.5j * w * d * E) for w in set(_S4)}   # half-step ZZ phases, reused
    del E
    for _ in range(steps):
        for w in _S4:
            psi *= half[w]
            _xrot_all(psi, n, np.asarray(h, dtype=float) * w * d)
            psi *= half[w]
    return psi


def _ent(w):
    w = w[w > 1e-13]
    return float(-(w * np.log(w)).sum())


def rdm_pairs(psi, n):
    """All single-qubit and pair reduced density matrices, as host arrays."""
    pairs = list(itertools.combinations(range(n), 2))
    R2 = {}
    if GPU:
        nb = int(min(1024, max(1, (psi.size // 4) // 256)))
        pb = cp.asarray(np.array([(n - 1 - i, n - 1 - j) for i, j in pairs], dtype=np.int32).ravel())
        out = cp.zeros((len(pairs), nb, 16), dtype=cp.float64)
        _pair_rdm((nb, len(pairs)), (256,), (psi, pb, np.int64(psi.size // 4), out))
        acc = cp.asnumpy(out.sum(axis=1))
        for (i, j), a in zip(pairs, acc):
            r = np.diag(a[:4]).astype(complex)
            o = 4
            for k in range(4):
                for l in range(k + 1, 4):
                    r[k, l] = a[o] + 1j * a[o + 1]
                    r[l, k] = np.conj(r[k, l])
                    o += 2
            R2[(i, j)] = r
    else:
        t = psi.reshape([2] * n)
        for i, j in pairs:
            m = np.moveaxis(t, (i, j), (0, 1)).reshape(4, -1)
            R2[(i, j)] = m @ m.conj().T
    R1 = []
    for i in range(n):
        j = 1 if i == 0 else 0
        r = R2[(min(i, j), max(i, j))].reshape(2, 2, 2, 2)
        R1.append(np.einsum("abcb->ac", r) if i < j else np.einsum("abac->bc", r))
    return R1, R2


def MI(psi, n):
    R1, R2 = rdm_pairs(psi, n)
    S1 = [_ent(np.linalg.eigvalsh(r)) for r in R1]
    return {p: max(S1[p[0]] + S1[p[1]] - _ent(np.linalg.eigvalsh(r)), 1e-14) for p, r in R2.items()}


def loop(J, n, h, tau, k, iters=400, mix=0.3, tol=1e-7, dt=0.05, log=None):
    """The e10/e12 loop.  Returns (J, iterations, last max change)."""
    pairs = list(itertools.combinations(range(n), 2))
    d = float("inf")
    for it in range(iters):
        I = MI(burst(jmatrix(J, n), h, tau, n, dt), n)
        Jn = {p: k * I[p] for p in pairs}
        d = max(abs(Jn[p] - J[p]) for p in pairs)
        J = {p: (1 - mix) * J[p] + mix * Jn[p] for p in pairs}
        if log and it % 25 == 0:
            log(it, d)
        if d < tol:
            break
    return J, it + 1, d


# ---------- geometry helpers ----------
def ring_edges(n):
    return {tuple(sorted((i, (i + 1) % n))) for i in range(n)}


def torus_edges(R, C):
    E = set()
    for i in range(R * C):
        r, c = divmod(i, C)
        for q in (((r + 1) % R) * C + c, r * C + (c + 1) % C):
            if q != i:
                E.add(tuple(sorted((i, q))))
    return E


def ring_dist(p, n):
    return min(abs(p[0] - p[1]), n - abs(p[0] - p[1]))


def ncomp(E, n):
    A = {i: set() for i in range(n)}
    for a, b in E:
        A[a].add(b)
        A[b].add(a)
    seen, c = set(), 0
    for s in range(n):
        if s in seen:
            continue
        c += 1
        st = [s]
        seen.add(s)
        while st:
            u = st.pop()
            for v in A[u] - seen:
                seen.add(v)
                st.append(v)
    return c


def graph(J, n, th=0.3):
    """Links = couplings above th * max (as e11/e12)."""
    m = max(J.values())
    E = [p for p in J if J[p] > th * m]
    deg = np.bincount(np.array(E).ravel(), minlength=n) if E else np.zeros(n, int)
    return E, deg, ncomp(E, n), m
