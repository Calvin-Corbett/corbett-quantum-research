"""e23: the e9/e10 spacetime loop (time burst + J = k*I) at 16, 20 and 24 particles.

    python e23.py gate        regression gate: matrix-free engine vs the 10/12-particle results
    python e23.py size 16     ring kicks / torus grid / dilution / random starts at 16 (4x4 torus)
    python e23.py size 20     ... 4x5 torus
    python e23.py size 24     ... 4x6 torus  (about 3 hours on an RTX 3080)

Rule (unchanged from e10/e12): H = -sum J_ij Z_i Z_j - h sum X_i, psi = exp(-i tau H)|+>^n,
J_new = k * I (all pairs), J <- 0.7 J + 0.3 J_new.  Engine: scaled.py (matrix-free, GPU).
Every loop run also re-does the burst at its start and end couplings with dt halved and reports
the largest relative change in mutual information (links with I > 1% of the largest).
"""
import sys, time, itertools
import numpy as np
import scaled as S

H0, TAU0, K0 = 0.5, 1.0, 4
DT = 0.1
TORUS = {12: (3, 4), 16: (4, 4), 20: (4, 5), 24: (4, 6), 25: (5, 5)}


def say(*a):
    print(*a, flush=True)


def pairs(n):
    return list(itertools.combinations(range(n), 2))


def dt_change(J, n, h, tau):
    """Largest relative MI change on links with I > 1% of max (and > 1e-6, so a vacuum's
    round-off-level MI is not counted) when dt is halved.  0 if there are no such links."""
    Jm = S.jmatrix(J, n)
    a = S.MI(S.burst(Jm, h, tau, n, DT), n)
    b = S.MI(S.burst(Jm, h, tau, n, DT / 2), n)
    m = max(b.values())
    return max([abs(a[p] - b[p]) / b[p] for p in b if b[p] > max(0.01 * m, 1e-6)], default=0.0)


def run(J0, n, h, tau, k, iters, tol=1e-7):
    t = time.time()
    J, it, d = S.loop(dict(J0), n, h, tau, k, iters=iters, tol=tol, dt=DT)
    chk = max(dt_change(J0, n, h, tau), dt_change(J, n, h, tau))
    return J, it, d, chk, time.time() - t


# ---------- classifiers (same tests as e10 and e12) ----------
def ring_ok(J, n):
    rv = [J[tuple(sorted((i, (i + 1) % n)))] for i in range(n)]
    far = np.mean([J[p] for p in J if S.ring_dist(p, n) >= 2])
    m = np.mean(rv)
    return (m > 1e-3 and min(rv) > 0.5 * max(rv) and far < 0.1 * m), m, min(rv), max(rv), far


def grid_report(J, n, G):
    E, deg, c, m = S.graph(J, n)
    kept = sum(1 for p in E if p in G)
    ok = kept == len(G) and len(E) == len(G) and c == 1
    return ok, len(E), kept, c, deg, m


def ring_start(n, eps, seed, size_fair=False):
    """e10 kick: ring links 1 + eps*normal, every other pair eps*uniform.  The number of other pairs
    per particle grows with n, so the total stray coupling per particle grows too.  size_fair=True
    scales the off-ring part by 7/(n-3) so each particle gets the same stray total as at n=10."""
    rng = np.random.default_rng(seed)
    off = 7.0 / (n - 3) if size_fair else 1.0
    return {p: (1 + eps * rng.normal() if S.ring_dist(p, n) == 1 else off * eps * rng.uniform()) for p in pairs(n)}


def grid_start(n, G, seed, eps=0.1):
    rng = np.random.default_rng(seed)
    return {p: ((1.0 + eps * rng.normal()) if p in G else 0.05 * rng.uniform()) for p in pairs(n)}


def dilution(n, G, Js=(0.7, 1.16, 2.0), h=H0, tau=TAU0):
    R = S.ring_edges(n)
    out = {}
    for J in Js:
        row = {}
        for name, E in (("ring", R), ("grid", G)):
            Jd = {p: (J if p in E else 0.0) for p in pairs(n)}
            I = S.MI(S.burst(S.jmatrix(Jd, n), h, tau, n, DT), n)
            row[name] = float(np.mean([I[p] for p in E]))
        out[J] = row
    return out


# ---------- regression gate ----------
def gate():
    say(f"REGRESSION GATE  engine=scaled.py  GPU={S.GPU}  dt={DT} (4th-order Suzuki)")
    say("\n[e10] n=10 ring, h=0.5 tau=1 k=4, kicks 0.1/0.3, the 6 e10 seeds (100..105), 400 iterations")
    n = 10
    for eps in (0.1, 0.3):
        res = []
        for s in range(6):
            J, it, d, chk, _ = run(ring_start(n, eps, 100 + s), n, H0, TAU0, K0, 400)
            ok = ring_ok(J, n)[0]
            res.append(("Y" if ok else "n") + ("" if d < 1e-6 else "~"))
        say(f"  kick={eps}: {' '.join(res)}   expected: Y Y Y Y Y Y   (dt-halving change {chk:.1e})")

    say("\n[e12] n=12 3x4 torus, 36 settings, kick 0.1 seed 3, 150 iterations, tol 1e-6")
    n = 12
    G = S.torus_edges(3, 4)
    old = {}
    for line in open("../results/e12.txt"):
        key = tuple(line.split(":")[0].split())
        old[key] = line.split("pieces=")[1].split()[0], line.split("links=")[1].split()[0]
    surv = 0
    agree = 0
    for h in (0.2, 0.5, 1.0, 1.5):
        for tau in (0.3, 0.6, 1.0):
            for k in (2, 4, 8):
                J, it, d, chk, _ = run(grid_start(n, G, 3), n, h, tau, k, 150, tol=1e-6)
                ok, L, kept, c, deg, m = grid_report(J, n, G)
                surv += ok
                o = old[(f"h={h}", f"tau={tau}", f"k={k}")]
                same = (o == (str(c), str(L)))
                agree += same
                say(f"  h={h} tau={tau} k={k}: links={L} grid-kept={kept}/24 pieces={c} "
                    f"(old: links={o[1]} pieces={o[0]}) {'same' if same else 'DIFFERENT'}"
                    f"{'  SURVIVES' if ok else ''}  dt-chk {chk:.1e}")
    say(f"  -> grid survives {surv}/36 (expected 0/36); same link count and pieces as old run in {agree}/36")

    say("\n[e15] n=12, same J on every link, h=0.5 tau=1: neighbor MI")
    for J, row in dilution(12, G).items():
        say(f"  J={J}: ring {row['ring']:.3f}  grid {row['grid']:.3f}")
    say("  expected at J=1.16: ring 0.220, grid 0.055")


# ---------- one size ----------
def size(n):
    R_, C_ = TORUS[n]
    G = S.torus_edges(R_, C_)
    say(f"e23  n={n}  ring and {R_}x{C_} torus ({len(G)} grid links)  GPU={S.GPU}  dt={DT}")
    say("Rule: time burst tau, H=-sum J ZZ - h sum X from |+>^n, J_new = k*I on all pairs, mix 0.3")
    say("dt-chk = largest relative MI change (links with I > 1% of max) when dt is halved, at the "
        "start and final couplings of that run; must be < 1e-2")

    say(f"\n(a) 1D RING survives kicks? h={H0} tau={TAU0} k={K0}, seeds 100-102, 400 iterations")
    for eps in (0.1, 0.3):
        for s in range(3):
            J, it, d, chk, sec = run(ring_start(n, eps, 100 + s), n, H0, TAU0, K0, 400)
            ok, m, lo, hi, far = ring_ok(J, n)
            say(f"  kick={eps} seed={100+s}: {'RING SURVIVES' if ok else 'ring dies'}  ring J={m:.3f} "
                f"[{lo:.3f}-{hi:.3f}] off-ring={far:.4f}  iters={it} settled={d<1e-6} "
                f"dt-chk={chk:.1e} ({sec:.0f}s)")

    say(f"\n(b) 2D TORUS {R_}x{C_} survives? tau={TAU0}, 10% kick, seeds 3 and 4, 300 iterations")
    for h in (0.5, 1.0):
        for k in (2, 4, 8):
            for seed in (3, 4):
                J, it, d, chk, sec = run(grid_start(n, G, seed), n, h, TAU0, k, 300, tol=1e-6)
                ok, L, kept, c, deg, m = grid_report(J, n, G)
                say(f"  h={h} k={k} seed={seed}: {'GRID SURVIVES' if ok else 'grid fails'}  links={L} "
                    f"grid-kept={kept}/{len(G)} pieces={c} deg={deg.tolist()} maxJ={m:.2f} "
                    f"iters={it} settled={d<1e-6} dt-chk={chk:.1e} ({sec:.0f}s)")

    say(f"\n(c) DILUTION: same J on every link, h={H0} tau={TAU0}: mean neighbor MI, ring (deg 2) vs grid (deg 4)")
    for J, row in dilution(n, G).items():
        say(f"  J={J}: ring {row['ring']:.4f}  grid {row['grid']:.4f}  ratio {row['ring']/row['grid']:.1f}x")

    random_starts(n, range(3))


def random_starts(n, seeds):
    say(f"\n(d) RANDOM START (J uniform 0..1 on all pairs), h={H0} tau={TAU0} k={K0}, seeds {list(seeds)}, 300 iterations")
    for s in seeds:
        rng = np.random.default_rng(s)
        J0 = {p: rng.uniform() for p in pairs(n)}
        J, it, d, chk, sec = run(J0, n, H0, TAU0, K0, 300, tol=1e-6)
        E, deg, c, m = S.graph(J, n)
        cyc = c == 1 and all(x == 2 for x in deg)
        spacey = c == 1 and deg.min() >= 2 and deg.max() <= 4
        tag = "ONE CLOSED LOOP" if cyc else ("connected, low degree" if spacey else "not space-like")
        say(f"  seed={s}: links={len(E)} pieces={c} deg={deg.tolist()} maxJ={m:.2f} -> {tag}  "
            f"iters={it} settled={d<1e-6} dt-chk={chk:.1e} ({sec:.0f}s)")


def ring_fraction(J, n, th=0.3):
    """Fraction of the n ring links still counted as links (J > th * max J, as graph()).
    0 if the whole thing went to vacuum.  Also the number of non-ring links that appeared."""
    m = max(J.values())
    if m < 1e-3:
        return 0.0, 0
    ring = [J[tuple(sorted((i, (i + 1) % n)))] > th * m for i in range(n)]
    extra = sum(1 for p in J if S.ring_dist(p, n) >= 2 and J[p] > th * m)
    return sum(ring) / n, extra


def fragility(sizes=(10, 12, 16), seeds=range(100, 110), kicks=(0.1, 0.3, 0.5), size_fair=False):
    say(f"RING FRAGILITY vs SIZE: h=0.5 tau=1 k=4, {len(seeds)} seeds ({seeds[0]}-{seeds[-1]}), 400 iterations")
    if size_fair:
        say("SIZE-FAIR KICK: off-ring noise scaled by 7/(n-3), so stray coupling per particle equals the n=10 kick")
    say("whole = e10 test (all ring links similar, off-ring < 10%); frac = fraction of ring links above 0.3 x max J;")
    say("extra = non-ring links above that threshold.  ~ = not settled after 400 iterations")
    summary = []
    for n in sizes:
        for eps in kicks:
            wh, fr, cells = 0, [], []
            for s in seeds:
                J, it, d, chk, sec = run(ring_start(n, eps, s, size_fair), n, H0, TAU0, K0, 400)
                ok = ring_ok(J, n)[0]
                f, extra = ring_fraction(J, n)
                wh += ok
                fr.append(f)
                cells.append(f"{'Y' if ok else 'n'}{f:.2f}{'+'+str(extra) if extra else ''}{'' if d < 1e-6 else '~'}")
            say(f"  n={n} kick={eps}: whole {wh}/{len(seeds)}  mean frac {np.mean(fr):.3f} (min {min(fr):.2f})  | {' '.join(cells)}")
            summary.append((n, eps, wh, np.mean(fr)))
    say("\nsummary (whole-ring survivals / mean fraction of ring links kept):")
    for eps in kicks:
        say(f"  kick={eps}: " + "  ".join(f"n={n}: {w}/{len(seeds)}, {f:.3f}" for n, e, w, f in summary if e == eps))


if __name__ == "__main__":
    t0 = time.time()
    if sys.argv[1] == "gate":
        gate()
    elif sys.argv[1] == "fragility":
        # optional: fragility <sizes comma> <kicks comma> <number of seeds> [fair]
        if len(sys.argv) > 2:
            fragility(tuple(int(x) for x in sys.argv[2].split(",")),
                      range(100, 100 + int(sys.argv[4])),
                      tuple(float(x) for x in sys.argv[3].split(",")),
                      size_fair=len(sys.argv) > 5 and sys.argv[5] == "fair")
        else:
            fragility()
    elif sys.argv[1] == "size":
        size(int(sys.argv[2]))
    elif sys.argv[1] == "random":          # random <n> <seed> [<seed> ...]
        random_starts(int(sys.argv[2]), [int(x) for x in sys.argv[3:]])
    say(f"\n[total {time.time()-t0:.0f}s]")
