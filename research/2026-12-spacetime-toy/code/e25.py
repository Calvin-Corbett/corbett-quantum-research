"""e25 (LITERATURE_OPEN.md, Q5): does a "matter" defect bend the geometry the spacetime loop settles into?

Loop as e10/e23: H = -sum J_ij Z_i Z_j - sum_i h_i X_i, burst tau=1 from |+>^n, J_new = k*I, mix 0.3.
Background field h=0.5, k=4.  "Matter" = one site (or two) with a different field h_d.  Particles
never share a site (the artifact that killed e24's attraction cannot occur here).

Prior work: Cao-Carroll-Michalakis (arXiv:1606.08444) argue analytically, for FIXED states, that a local
entanglement perturbation changes the emergent curvature (an Einstein-like relation).  Trugenberger's
information mesh (arXiv:1909.05811) lists matter as future work.  No published self-consistent version
was found (abstract-level search, Dec 2026).  Nothing here is claimed as new.

Measured on each settled geometry (ring start, size-fair 10% kick, seeds 100-102):
  * ring-link coupling vs distance from the defect, relative to the no-defect ring;
  * emergent distance = shortest path with length 1/J per link (all pairs, so shortcuts count);
  * FEEDBACK vs ONE-SHOT control: one burst on the settled no-defect ring with the defect switched on.
    If the loop's change equals the one-shot change, the feedback adds nothing;
  * two defects: is the distance between them shorter than the two single-defect changes added up?

    python e25.py 16        main run at 16 particles
    python e25.py 20        size check (fewer settings)
"""
import sys, time, itertools
import numpy as np
import scaled as S
from e23 import ring_start, ring_ok, H0, TAU0, K0, DT

SEEDS = (100, 101, 102)


def say(*a):
    print(*a, flush=True)


def settle(n, hvec, seed):
    J, it, d = S.loop(ring_start(n, 0.1, seed, size_fair=True), n, hvec, TAU0, K0, iters=400, dt=DT)
    return J, it, d


def distances(J, n):
    """All-pairs shortest path with length 1/J per link (Floyd-Warshall)."""
    W = np.full((n, n), np.inf)
    np.fill_diagonal(W, 0.0)
    for (i, j), c in J.items():
        if c > 1e-9:
            W[i, j] = W[j, i] = 1.0 / c
    for k in range(n):
        W = np.minimum(W, W[:, [k]] + W[[k], :])
    return W


def ring_links(J, n):
    return np.array([J[tuple(sorted((i, (i + 1) % n)))] for i in range(n)])


def link_dist(i, n, d0=0):
    """Ring distance from defect site d0 to the nearer end of ring link (i, i+1)."""
    r = lambda a: min((a - d0) % n, (d0 - a) % n)
    return min(r(i), r((i + 1) % n))


def hfield(n, sites, hd):
    h = np.full(n, H0)
    for s in sites:
        h[s] = hd
    return h


def profile(J, J0, n, d0=0, rmax=4):
    """Mean relative change of ring links at each distance r from the defect."""
    R, R0 = ring_links(J, n), ring_links(J0, n)
    out = []
    for r in range(rmax + 1):
        ks = [i for i in range(n) if link_dist(i, n, d0) == r]
        out.append(np.mean((R[ks] - R0[ks]) / R0[ks]))
    return np.array(out)


def main(n, strengths, seps):
    t0 = time.time()
    say(f"e25  n={n} ring, background h={H0}, tau={TAU0}, k={K0}; defect field h_d at site 0; seeds {SEEDS}")
    say("profile = relative change of ring couplings at distance r=0,1,2,3,4 links from the defect, vs no defect")
    say("d(-2,+2) = emergent distance between the two sites 2 steps either side of the defect (relative change)\n")

    base = {}
    for s in SEEDS:
        J, it, d = settle(n, H0, s)
        assert ring_ok(J, n)[0], "no-defect ring must survive"
        base[s] = J
    Jb = base[SEEDS[0]]
    Db = distances(Jb, n)
    say(f"no defect: ring J = {ring_links(Jb, n).mean():.4f} (all seeds settle to the same ring: "
        f"max spread {max(np.abs(ring_links(base[s], n) - ring_links(Jb, n)).max() for s in SEEDS):.1e})")

    say("\n(1) ONE DEFECT: settled loop vs one-shot response")
    single = {}
    for hd in strengths:
        h = hfield(n, [0], hd)
        profs, dd, alive = [], [], 0
        for s in SEEDS:
            J, it, d = settle(n, h, s)
            alive += ring_ok(J, n)[0]
            profs.append(profile(J, base[s], n))
            D = distances(J, n)
            dd.append((D[n - 2, 2] - Db[n - 2, 2]) / Db[n - 2, 2])
            single.setdefault(hd, J)
        I1 = S.MI(S.burst(S.jmatrix(Jb, n), h, TAU0, n, DT), n)
        J1 = {p: K0 * I1[p] for p in Jb}
        p1 = profile(J1, Jb, n)
        D1 = distances(J1, n)
        dd1 = (D1[n - 2, 2] - Db[n - 2, 2]) / Db[n - 2, 2]
        P = np.array(profs)
        say(f"  h_d={hd:<5} ring alive {alive}/{len(SEEDS)} | loop profile {np.round(P.mean(0), 4)} "
            f"(seed spread {P.std(0).max():.1e}) | d(-2,+2) {np.mean(dd):+.4f}")
        say(f"  {'':10} one-shot profile {np.round(p1, 4)} | d(-2,+2) {dd1:+.4f} | "
            f"loop/one-shot at r=0: {P.mean(0)[0] / p1[0] if abs(p1[0]) > 1e-9 else float('nan'):.2f}")

    say("\n(2) TWO DEFECTS at sites 0 and s: distance between them, vs no defect and vs the two single effects added")
    for hd in [x for x in strengths if x != H0][:2]:
        Js = single[hd]
        Ds = distances(Js, n)
        for sep in seps:
            # single defect at 0 changes d(0,sep) by a; by mirror symmetry, a defect at sep changes it by the same a
            a = Ds[0, sep] - Db[0, sep]
            vals, direct, alive = [], [], 0
            for s in SEEDS:
                J, it, d = settle(n, hfield(n, [0, sep], hd), s)
                alive += ring_ok(J, n)[0]
                D = distances(J, n)
                vals.append(D[0, sep] - Db[0, sep])
                direct.append(J[(0, sep)])
            say(f"  h_d={hd} sep={sep}: ring alive {alive}/{len(SEEDS)} | change in d(0,{sep}) {np.mean(vals):+.4f} "
                f"vs additive {2 * a:+.4f} (excess {np.mean(vals) - 2 * a:+.4f}, seed spread {np.std(vals):.1e}) | "
                f"direct link J(0,{sep}) {np.mean(direct):.4f} vs no defect {Jb[(0, sep)]:.4f}")
    say(f"\n[total {time.time() - t0:.0f}s]")


def pair_scan(n, hd, seps, seeds):
    """Two-defect interaction vs separation, with seeds.  For each seed: excess = change in d(0,s) with both
    defects  -  [change with only the defect at 0  +  change with only the defect at s]  (same seed each)."""
    say(f"e25 PAIR SCAN  n={n}, h_d={hd}, background h={H0}, {len(seeds)} seeds {seeds[0]}-{seeds[-1]}")
    say("excess < 0: the two defects end up closer than their separate effects add up to (pull); > 0: push")
    base, one = {}, {}
    for s in seeds:
        base[s] = distances(settle(n, H0, s)[0], n)
        one[s] = distances(settle(n, hfield(n, [0], hd), s)[0], n)
    for sep in seps:
        ex = []
        for s in seeds:
            # defect at sep alone = defect at 0 alone, rotated by sep; its change to d(0,sep) equals the
            # change the defect at 0 makes to d(-sep, 0) = d(n-sep, 0) (same seed, rotation of the ring)
            Jt, _, _ = settle(n, hfield(n, [0, sep], hd), s)
            Dt = distances(Jt, n)
            a0 = one[s][0, sep] - base[s][0, sep]
            a1 = one[s][n - sep, 0] - base[s][n - sep, 0]
            ex.append((Dt[0, sep] - base[s][0, sep]) - (a0 + a1))
        ex = np.array(ex)
        say(f"  sep={sep}: excess {ex.mean():+.4f} +- {ex.std(ddof=1) / np.sqrt(len(ex)):.4f} (std err)  "
            f"pull in {np.sum(ex < -1e-6)}/{len(ex)} seeds | per seed {np.round(ex, 3).tolist()}")


if __name__ == "__main__":
    if sys.argv[1] == "pairs":           # pairs <n> <h_d> <seps comma> <seeds>
        n, hd = int(sys.argv[2]), float(sys.argv[3])
        t0 = time.time()
        pair_scan(n, hd, [int(x) for x in sys.argv[4].split(",")], list(range(100, 100 + int(sys.argv[5]))))
        say(f"\n[total {time.time() - t0:.0f}s]")
        sys.exit()
    n = int(sys.argv[1])
    if n <= 16:
        main(n, (0.0, 0.25, 0.75, 1.0, 1.5), (4, 8))
    else:
        main(n, (0.0, 1.0), (5, 10))
