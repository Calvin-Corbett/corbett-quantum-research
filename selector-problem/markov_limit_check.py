"""
Item 1, step 2: does the discrete Bell-beable representation survive the step -> 0 limit for a
memoryless bath?  (Collision / repeated-interaction model; Attal-Pautrat 2006, Brun 2002.)

System qubit, H_S = (Omega/2) sigma_x, decay L = sqrt(gamma) sigma_-.  Each step dt a FRESH ancilla
qubit in |0> couples by sqrt(gamma/dt) (sigma_- a^dag + h.c.), then is measured:
   Z basis -> click / no click (photon counting);   X basis -> +-1 (homodyne-like, diffusive).
Fresh ancilla = record frozen at birth, so the discrete theorem applies at every dt.

 A  Bell process, per window: integrate Bell's master equation for the current ancilla's pointer,
    given the conditional state; end law must equal the Born law of that window. Matching every
    conditional matches the joint law (chain rule). This is an identity (equivariance); the
    sabotage control (rates halved) shows the check can fail.
 B  Counting record: law of the click number N in [0,T] at step dt  vs  the continuum counting
    statistics of the Lindblad equation (tilted generator, exact). Error must go to 0 like dt.
    Control: a continuum with gamma off by 10% must NOT be approached.
 C  Diffusive record: mean and variance of the integrated signal I = sqrt(dt) * sum x_k.
    Mean vs continuum sqrt(gamma) * int <Q> dt, Q = -i sigma_- + i sigma_+;  variance: successive differences shrink.
"""
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(20261203)
sx = np.array([[0, 1], [1, 0]], complex); sm = np.array([[0, 1], [0, 0]], complex)  # sigma_- |1>->|0>, basis (|0>=ground,|1>=excited)
I2 = np.eye(2, dtype=complex); gamma, Omega, T = 1.0, 1.5, 2.0
HS = 0.5 * Omega * sx
def Hwin(dt, g=gamma):
    return np.kron(HS, I2) + np.sqrt(g / dt) * (np.kron(sm, sm.conj().T) + np.kron(sm.conj().T, sm))
ZB = [np.array([1, 0], complex), np.array([0, 1], complex)]
XB = [np.array([1, 1], complex) / np.sqrt(2), np.array([1, -1], complex) / np.sqrt(2)]
def kraus(dt, basis, g=gamma):
    U = expm(-1j * Hwin(dt, g) * dt).reshape(2, 2, 2, 2)      # (s', a', s, a)
    return [np.einsum('a,sat->st', b.conj(), U[:, :, :, 0]) for b in basis]
psi0 = np.array([0, 1], complex)                              # start excited

# ---------- A: Bell process per window ----------
def bell_window(psi_s, dt, basis, sub=400, sabotage=1.0):
    H = Hwin(dt); P = [np.kron(I2, np.outer(b, b.conj())) for b in basis]
    psi = np.kron(psi_s, ZB[0]); h = dt / sub; Uh = expm(-1j * H * h)
    p = np.array([np.vdot(psi, Pc @ psi).real for Pc in P])
    def G(v):
        pr = np.array([np.vdot(v, Pc @ v).real for Pc in P])
        J10 = 2 * np.imag(np.vdot(v, P[1] @ H @ P[0] @ v))    # current into 1 from 0
        t10 = sabotage * max(J10, 0) / pr[0] if pr[0] > 1e-14 else 0.0
        t01 = sabotage * max(-J10, 0) / pr[1] if pr[1] > 1e-14 else 0.0
        return np.array([[-t10, t01], [t10, -t01]])
    Uhh = expm(-1j * H * h / 2)
    for _ in range(sub):                                      # RK4 with exact state at half steps
        v0 = psi; v1 = Uhh @ psi; v2 = Uh @ psi
        k1 = G(v0) @ p; k2 = G(v1) @ (p + h / 2 * k1); k3 = G(v1) @ (p + h / 2 * k2); k4 = G(v2) @ (p + h * k3)
        p = p + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); psi = v2
    born = np.array([np.vdot(psi, Pc @ psi).real for Pc in P])
    return p, born, psi
def run_A(basis, name, dt=0.05, ntraj=20, sabotage=1.0):
    worst = 0.0; K = int(round(T / dt)); Ks = kraus(dt, basis)
    for _ in range(ntraj):
        s = psi0.copy()
        for _ in range(K):
            p, born, _ = bell_window(s, dt, basis, sabotage=sabotage)
            worst = max(worst, np.abs(p - born).max())
            x = rng.choice(2, p=born / born.sum()); s = Ks[x] @ s; s = s / np.linalg.norm(s)
    return worst
print("A  Bell pointer process per window vs Born law (dt=0.05, 20 trajectories x 40 windows)")
for basis, name in ((ZB, "counting (Z)"), (XB, "diffusive (X)")):
    print(f"   {name:14s}: max |Bell - Born| = {run_A(basis, name):.1e}    CONTROL rates halved: {run_A(basis, name, ntraj=3, sabotage=0.5):.3f} (must be > 0)")

# ---------- B: counting statistics vs continuum ----------
def lind_super(g, chi=0.0):
    L = np.sqrt(g) * sm; LdL = L.conj().T @ L
    S = -1j * (np.kron(HS, I2) - np.kron(I2, HS.T)) + np.exp(1j * chi) * np.kron(L, L.conj()) \
        - 0.5 * (np.kron(LdL, I2) + np.kron(I2, LdL.T))
    return S
def continuum_PN(g, M=128):
    rho0 = np.outer(psi0, psi0.conj()).reshape(-1); Z = []
    for m in range(M):
        r = expm(lind_super(g, 2 * np.pi * m / M) * T) @ rho0; Z.append(r[0] + r[3])
    return np.fft.fft(np.array(Z)).real / M                    # P(N=n), n = 0..M-1
def discrete_PN(dt, M=128):
    K0, K1 = kraus(dt, ZB); K = int(round(T / dt)); rho = np.zeros((M, 2, 2), complex); rho[0] = np.outer(psi0, psi0.conj())
    for _ in range(K):
        new = np.einsum('ab,nbc,dc->nad', K0, rho, K0.conj()); new[1:] += np.einsum('ab,nbc,dc->nad', K1, rho[:-1], K1.conj()); rho = new
    return np.einsum('naa->n', rho).real
Pc = continuum_PN(gamma); Pbad = continuum_PN(1.1 * gamma)
print("\nB  Click-number law at step dt vs continuum counting statistics (total variation distance)")
print(f"   continuum: P(N=0..4) = {np.round(Pc[:5], 5)}, sum = {Pc.sum():.6f}")
prev = None
for dt in (0.2, 0.1, 0.05, 0.025, 0.0125):
    Pd = discrete_PN(dt); tv = 0.5 * np.abs(Pd - Pc).sum(); tvb = 0.5 * np.abs(Pd - Pbad).sum()
    print(f"   dt={dt:<7}: TV to continuum = {tv:.5f}" + (f"  (ratio to previous {prev / tv:.2f})" if prev else "") + f"   CONTROL TV to gamma*1.1 continuum = {tvb:.5f}")
    prev = tv

# ---------- C: diffusive record moments ----------
def moments(dt):
    Ks = kraus(dt, XB); xs = (1.0, -1.0); c = np.sqrt(dt); K = int(round(T / dt))
    rho = np.outer(psi0, psi0.conj()); A = np.zeros((2, 2), complex); B = np.zeros((2, 2), complex)
    for _ in range(K):
        nr = sum(k @ rho @ k.conj().T for k in Ks)
        nA = sum(k @ A @ k.conj().T + c * x * k @ rho @ k.conj().T for k, x in zip(Ks, xs))
        nB = sum(k @ B @ k.conj().T + 2 * c * x * k @ A @ k.conj().T + c * c * k @ rho @ k.conj().T for k, x in zip(Ks, xs))
        rho, A, B = nr, nA, nB
    m1 = np.trace(A).real; return m1, np.trace(B).real - m1 ** 2
S0 = lind_super(gamma); rho0 = np.outer(psi0, psi0.conj()).reshape(-1); ts = np.linspace(0, T, 4001)
# The ancilla picks up amplitude -i*sqrt(gamma*dt)*sigma_-, so an X-basis reading measures the
# quadrature Q = -i*sigma_- + i*sigma_+ (fixed: the first version used sigma_x, the wrong quadrature).
Q = -1j * sm + 1j * sm.conj().T
ex = [np.real(np.trace(Q @ (expm(S0 * t) @ rho0).reshape(2, 2))) for t in ts[::10]]
mean_c = np.sqrt(gamma) * np.trapezoid(ex, ts[::10])
print(f"\nC  Integrated diffusive signal I over [0,T]; continuum mean sqrt(gamma)*int<Q>dt = {mean_c:.5f}")
pm = None
for dt in (0.2, 0.1, 0.05, 0.025, 0.0125):
    m, v = moments(dt)
    print(f"   dt={dt:<7}: mean = {m:+.5f} (|diff| {abs(m - mean_c):.5f})   variance = {v:.5f}" + (f"   change from previous dt = {abs(v - pm):.5f}" if pm is not None else ""))
    pm = v
