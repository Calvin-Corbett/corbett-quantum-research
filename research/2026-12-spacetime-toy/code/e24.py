"""e24: quantum links (e22's model) at 6 and 7 points, matrix-free Lanczos ground states.

    python e24.py gate      4 points: must reproduce e22 (U=0.5: links at the particle 0.414, others 0.215)
    python e24.py 6         6 points, 15 link qubits (+ particle); also the two-particle tests
    python e24.py 7         7 points, 21 link qubits (+ particle); one particle only

Model (unchanged from e22).  Points 0..P-1, every pair (i,j) is a link qubit n_ij (1 = on).
    H = -t sum_ij n_ij (hop i<->j)  +  U sum_ij n_ij  -  g sum_ij X_ij  +  sum_particles V |hold><hold|
t=1, g=0.3, V=-2 unless stated.  Particles are distinguishable and do not interact directly, so
any effect of one particle on another goes through the links.

Because every pair of points can be linked, the bare graph is complete: each link either touches
the particle's point (shell 0) or is one step away (shell 1).  "Distance" below is therefore measured
in the EMERGENT graph made of the links that are on in each basis configuration.  Conditioning on
which links are on builds in correlations by itself, so every such number is shown next to the
no-hopping control (t=0), where matter cannot use links at all.
Quantum-link results like these are likely known in the quantum graphity literature (Hamma,
Markopoulou et al., arXiv:0911.5075 and follow-ups); nothing here is claimed as new.
"""
import sys, time, itertools
import numpy as np
import scipy.sparse.linalg as sla


def say(*a):
    print(*a, flush=True)


class Links:
    def __init__(self, P, m):
        self.P, self.m = P, m
        self.edges = list(itertools.combinations(range(P), 2))
        self.nE = len(self.edges)
        self.N = 2 ** self.nE
        self.shape = (P,) * m + (self.N,)
        self.D = int(np.prod(self.shape))
        L = np.arange(self.N, dtype=np.int64)
        self.bits = ((L[:, None] >> np.arange(self.nE)) & 1).astype(np.uint8)   # (N, nE)
        self.pop = self.bits.sum(1).astype(np.float64)

    def operator(self, t, U, g, V, hardcore=False):
        """V: list (one per particle) of length-P potentials.  U: one link cost, or one per link.
        hardcore (two particles): states with both particles on one point are projected out."""
        Uv = np.broadcast_to(np.asarray(U, float), (self.nE,))
        diag = np.broadcast_to(self.bits @ Uv, self.shape).copy()
        self.mask = None
        if hardcore and self.m == 2:
            same = np.eye(self.P, dtype=bool)[:, :, None]
            self.mask = np.broadcast_to(same, self.shape)
        for k, Vk in enumerate(V):
            sh = [1] * (self.m + 1)
            sh[k] = self.P
            diag += np.asarray(Vk, float).reshape(sh)
        P, m, N, edges = self.P, self.m, self.N, self.edges

        def mv(x):
            v = np.asarray(x, dtype=np.float64).reshape(self.shape)
            out = diag * v
            for e, (i, j) in enumerate(edges):
                sh = (P,) * m + (N >> (e + 1), 2, 1 << e)
                vv, oo = v.reshape(sh), out.reshape(sh)
                oo[..., 0, :] -= g * vv[..., 1, :]
                oo[..., 1, :] -= g * vv[..., 0, :]
                if t:
                    von, oon = vv[..., 1, :], oo[..., 1, :]       # configurations with link e on
                    for k in range(m):
                        a = (slice(None),) * k + (i,)
                        b = (slice(None),) * k + (j,)
                        oon[a] -= t * von[b]
                        oon[b] -= t * von[a]
            if mask is not None:
                out[mask] = 0.0
            return out.reshape(-1)

        mask = self.mask
        return sla.LinearOperator((self.D, self.D), matvec=mv, dtype=np.float64)

    def ground(self, t, U, g, V, hardcore=False):
        op = self.operator(t, U, g, V, hardcore)
        v0 = np.ones(self.shape)
        if self.mask is not None:
            v0[self.mask] = 0.0     # stay in the allowed subspace; the projected-out part has H = 0
        w, v = sla.eigsh(op, k=1, which="SA", tol=1e-10, v0=v0.reshape(-1))
        assert self.mask is None or w[0] < -1e-6, "hard-core ground state must lie below the projected-out zeros"
        return float(w[0]), v[:, 0]

    # ---------- analysis ----------
    def occupancy(self, psi):
        p = (psi ** 2).reshape(self.shape)
        pos = [p.sum(axis=tuple(a for a in range(self.m + 1) if a != k)) for k in range(self.m)]
        pL = p.reshape(-1, self.N).sum(0)
        on = pL @ self.bits
        return pos, on, p

    def matter_geometry_entropy(self, psi):
        M = psi.reshape(-1, self.N)
        w = np.linalg.eigvalsh(M @ M.T)
        w = w[w > 1e-12]
        return float(-(w * np.log(w)).sum())

    def shells(self, p1):
        """One particle.  p1: (P, N) probabilities.  Relative to the particle's ACTUAL position s:
        shell 0 = links touching s; shell 1 = the others, split by whether they hang off an on shell-0
        link (P(on | attached) vs P(on | not attached))."""
        P, b = self.P, self.bits.astype(bool)
        col = {e: k for k, e in enumerate(self.edges)}
        s0 = s1 = s1a = s1n = w_a = w_n = 0.0
        for s in range(P):
            ws = p1[s]
            if ws.sum() < 1e-15:
                continue
            t0 = [col[tuple(sorted((s, x)))] for x in range(P) if x != s]
            t1 = [k for k, (i, j) in enumerate(self.edges) if s not in (i, j)]
            s0 += ws @ b[:, t0].mean(1)
            s1 += ws @ b[:, t1].mean(1)
            for k in t1:
                i, j = self.edges[k]
                att = b[:, col[tuple(sorted((s, i)))]] | b[:, col[tuple(sorted((s, j)))]]
                s1a += ws @ (b[:, k] & att)
                w_a += ws @ att
                s1n += ws @ (b[:, k] & ~att)
                w_n += ws @ ~att
        return s0, s1, s1a / max(w_a, 1e-300), s1n / max(w_n, 1e-300)

    def distance_profile(self, p1):
        """Mean on-degree of points at emergent graph distance d from the particle (d=P: unreachable)."""
        P, N = self.P, self.N
        b = self.bits.astype(np.int64)
        adj = np.zeros((P, N), dtype=np.int64)
        for k, (i, j) in enumerate(self.edges):
            adj[i] |= b[:, k] << j
            adj[j] |= b[:, k] << i
        deg = np.array([sum(b[:, k] for k, e in enumerate(self.edges) if x in e) for x in range(P)])
        prof_w = np.zeros(P + 1)
        prof_deg = np.zeros(P + 1)
        for s in range(P):
            ws = p1[s]
            if ws.sum() < 1e-15:
                continue
            dist = np.full((P, N), P, dtype=np.int64)          # P stands for "unreachable"
            dist[s] = 0
            reached = np.full(N, 1 << s, dtype=np.int64)
            for step in range(1, P):
                nxt = reached.copy()
                for v in range(P):
                    nxt |= np.where((reached >> v) & 1, adj[v], 0)
                new = nxt & ~reached
                for u in range(P):
                    dist[u][((new >> u) & 1).astype(bool)] = step
                reached = nxt
            for u in range(P):
                for d in range(P + 1):
                    msk = dist[u] == d
                    prof_w[d] += ws[msk].sum()
                    prof_deg[d] += (ws[msk] * deg[u][msk]).sum()
        return prof_w, prof_deg / np.maximum(prof_w, 1e-300)


def free_links(U, g):
    """No matter: every link is an independent two-level system.  Returns (<n>, energy per link)."""
    r = np.sqrt(U * U + 4 * g * g)
    return 0.5 * (1 - U / r), U / 2 - r / 2


def one_particle(P, Us=(0.0, 0.5, 1.0, 2.0), detail=True):
    S = Links(P, 1)
    hold = [-2.0] + [0.0] * (P - 1)
    say(f"P={P} points, {S.nE} link qubits, {S.D:,} basis states; t=1 g=0.3, V=-2 at point 0")
    say("\n(a) U | particle at point 0 | links touching point 0 ON | other links ON | ratio | matter-geometry entanglement | Lanczos time")
    for U in Us:
        t0 = time.time()
        E0, psi = S.ground(1.0, U, 0.3, [hold])
        pos, on, p = S.occupancy(psi)
        near = np.mean([on[k] for k, e in enumerate(S.edges) if 0 in e])
        far = np.mean([on[k] for k, e in enumerate(S.edges) if 0 not in e])
        say(f"U={U:<4}| {pos[0][0]:.3f} | {near:.3f} | {far:.3f} | {near/far:.2f} | "
            f"{S.matter_geometry_entropy(psi):.3f} | {time.time()-t0:.0f}s")
    if not detail:
        return S
    say("\n(c) controls at U=1 (same as e22):")
    _, psi = S.ground(1.0, 1.0, 0.3, [[0.0] * P])
    pos, on, _ = S.occupancy(psi)
    say(f"  no holding dip (V=0): particle {np.round(pos[0], 3)}  links ON min {on.min():.3f} max {on.max():.3f}")
    _, psi = S.ground(0.0, 1.0, 0.3, [hold])
    pos, on, _ = S.occupancy(psi)
    say(f"  no hopping (t=0):     particle {np.round(pos[0], 3)}  links ON min {on.min():.3f} max {on.max():.3f}"
        f"  (free-link value {free_links(1.0, 0.3)[0]:.3f})")

    say("\n(b) how fast does the thickening fall off?  Measured from the particle's actual position.")
    say("    shell 0 = links touching it; shell 1 = the rest, split by whether a shell-0 link next to them is on")
    for U in (0.5, 1.0):
        for name, t in (("hopping t=1", 1.0), ("control t=0", 0.0)):
            _, psi = S.ground(t, U, 0.3, [hold])
            _, _, p = S.occupancy(psi)
            p1 = p.reshape(P, S.N)
            s0, s1, s1a, s1n = S.shells(p1)
            w, dg = S.distance_profile(p1)
            prof = " ".join(f"d={d if d < P else 'inf'}:{dg[d]:.3f}(w{w[d]:.2f})" for d in range(P + 1) if w[d] > 1e-3)
            say(f"  U={U} {name}: shell0 {s0:.4f}  shell1 {s1:.4f}  [shell1 next to an on link {s1a:.4f} | not {s1n:.4f}]")
            say(f"      mean on-degree of points by emergent distance (w = expected number of points there): {prof}")
    return S


def two_particles(P=6, U=0.5):
    g, V = 0.3, -2.0
    S = Links(P, 2)
    S1 = Links(P, 1)
    say(f"\n(d) TWO particles, P={P}, U={U}: A held at point 0, B held at point 1 ({S.D:,} basis states)")
    hA = [V] + [0.0] * (P - 1)
    hB = [0.0, V] + [0.0] * (P - 2)
    nothing = [0.0] * P
    E_AB, psi = S.ground(1.0, U, g, [hA, hB])
    onAB = S.occupancy(psi)[1]
    E_A, pA = S1.ground(1.0, U, g, [hA])
    E_B, pB = S1.ground(1.0, U, g, [hB])
    onA, onB = S1.occupancy(pA)[1], S1.occupancy(pB)[1]
    n0, e0 = free_links(U, g)
    E_0 = S.nE * e0
    col = {e: k for k, e in enumerate(S.edges)}
    between = col[(0, 1)]
    one = [k for k, (i, j) in enumerate(S.edges) if ((i in (0, 1)) != (j in (0, 1)))]
    neither = [k for k, (i, j) in enumerate(S.edges) if i not in (0, 1) and j not in (0, 1)]
    say("  link group             | both present | A only | B only | additive guess (A + B - no matter)")
    for name, ks in (("between them (0-1)", [between]), ("touching one of them", one), ("touching neither", neither)):
        ab, a, b_ = onAB[ks].mean(), onA[ks].mean(), onB[ks].mean()
        say(f"  {name:<22} | {ab:.4f}       | {a:.4f} | {b_:.4f} | {a + b_ - n0:.4f}")
    say(f"  link-mediated interaction energy E_AB - E_A - E_B + E_none = {E_AB - E_A - E_B + E_0:+.5f}"
        "  (negative = lower together; NOT attraction: see `e24.py controls` - it comes from\n"
        "   both particles sitting on one point, and flips sign when that is forbidden)")
    E_ABc, _ = S.ground(0.0, U, g, [hA, hB])
    E_Ac, _ = S1.ground(0.0, U, g, [hA])
    E_Bc, _ = S1.ground(0.0, U, g, [hB])
    say(f"  control (no hopping, t=0): interaction energy {E_ABc - E_Ac - E_Bc + E_0:+.5f}")

    say(f"  B released (no dip for B), A held at point 0: where does B sit?")
    _, ps = S.ground(1.0, U, g, [hA, nothing])
    pb = S.occupancy(ps)[0][1]
    say(f"    with A: P(B at A's point) = {pb[0]:.4f}, each other point {pb[1:].mean():.4f} (uniform 1/{P} = {1/P:.4f})")
    _, ps = S1.ground(1.0, U, g, [nothing])
    pb = S1.occupancy(ps)[0][0]
    say(f"    control, B alone: each point {pb.mean():.4f} (spread {pb.max()-pb.min():.1e})")


def cost_for_occupancy(n, g):
    """Per-link cost that makes a free link (no matter) sit at occupancy n."""
    x = np.clip(1 - 2 * np.asarray(n), -0.999999, 0.999999)
    return 2 * g * x / np.sqrt(1 - x * x)


def attraction_controls(P, U, g=0.3, V=-2.0):
    S1, S2 = Links(P, 1), Links(P, 2)
    hA = [V] + [0.0] * (P - 1)
    hB = [0.0, V] + [0.0] * (P - 2)
    free = [0.0] * P
    n0, e0 = free_links(U, g)
    E0 = S1.nE * e0
    say(f"\n=== P={P}, U={U}, t=1, g={g}, V={V} ===")
    E_A, psiA = S1.ground(1.0, U, g, [hA])
    E_B, _ = S1.ground(1.0, U, g, [hB])
    E_f, psif = S1.ground(1.0, U, g, [free])
    deloc = E_f - E0
    say(f"  (c) one free particle, alone: energy saved by spreading out (vs not hopping) = {deloc:+.5f}")

    say("  (a) held pair, A at point 0, B at point 1:")
    for hc in (False, True):
        E_AB, psi = S2.ground(1.0, U, g, [hA, hB], hardcore=hc)
        onAB = S2.occupancy(psi)[1]
        Eint = E_AB - E_A - E_B + E0
        between = onAB[S2.edges.index((0, 1))]
        add = S1.occupancy(psiA)[1][S1.edges.index((0, 1))] * 2 - n0
        say(f"      {'HARD-CORE (no sharing)' if hc else 'sharing allowed      '}: interaction energy {Eint:+.5f} "
            f"({abs(Eint / deloc):.2f} x the free spreading energy)   link 0-1 on {between:.4f} vs additive guess {add:.4f}")

    say("  (a) B released (no dip for B), A held at point 0:")
    for hc in (False, True):
        E_Ab, psi = S2.ground(1.0, U, g, [hA, free], hardcore=hc)
        pb = S2.occupancy(psi)[0][1]
        Eint = E_Ab - E_A - E_f + E0
        say(f"      {'HARD-CORE (no sharing)' if hc else 'sharing allowed      '}: P(B at A's point 0) = {pb[0]:.4f}, "
            f"other points {pb[1:].min():.4f}-{pb[1:].max():.4f} (uniform 1/{P} = {1/P:.4f}); "
            f"interaction energy {Eint:+.5f} ({abs(Eint / deloc):.2f} x free spreading energy)")

    onA = S1.occupancy(psiA)[1]
    say("  (b) no A at all; links pinned to the occupancy A produced:")
    Ue = cost_for_occupancy(onA, g)
    _, psi = S1.ground(0.0, Ue, g, [free])
    chk = np.abs(S1.occupancy(psi)[1] - onA).max()
    _, psi = S1.ground(1.0, Ue, g, [free])
    pb = S1.occupancy(psi)[0][0]
    say(f"      quantum links with per-link costs tuned to A's occupancy (match {chk:.1e}): "
        f"P(B at point 0) = {pb[0]:.4f}, others {pb[1:].mean():.4f}")
    T = np.zeros((P, P))
    for k, (i, j) in enumerate(S1.edges):
        T[i, j] = T[j, i] = -onA[k]
    w, v = np.linalg.eigh(T)
    say(f"      frozen classical links (hop amplitude t x occupancy): P(B at point 0) = {v[0, 0]**2:.4f}, "
        f"others {np.mean(v[1:, 0]**2):.4f}")


if __name__ == "__main__":
    t0 = time.time()
    arg = sys.argv[1]
    if arg == "controls":
        say("TWO-PARTICLE ATTRACTION CONTROLS (particles distinguishable, no direct interaction)")
        say("In e24 as first run, two particles COULD sit on the same point (no on-site term).")
        for P in (4, 5, 6):
            for U in (0.5, 1.0):
                attraction_controls(P, U)
        say(f"\n[total {time.time()-t0:.0f}s]")
        sys.exit()
    if arg == "gate":
        say("REGRESSION GATE: matrix-free Lanczos at P=4 vs e22 (exact dense)")
        S = one_particle(4, Us=(0.0, 0.5, 1.0, 2.0, 4.0), detail=False)
        say("expected U=0.5: touching point 0 0.414, other links 0.215 (e22)")
        _, psi = S.ground(1.0, 1.0, 0.3, [[0.0] * 4])
        say("control V=0:", np.round(S.occupancy(psi)[1], 3), "expected all 0.211")
        _, psi = S.ground(0.0, 1.0, 0.3, [[-2.0, 0, 0, 0]])
        say("control t=0:", np.round(S.occupancy(psi)[1], 3), "expected all 0.071")
    else:
        P = int(arg)
        one_particle(P)
        if P <= 6:
            two_particles(P, 0.5)
            two_particles(P, 1.0)
    say(f"\n[total {time.time()-t0:.0f}s]")
