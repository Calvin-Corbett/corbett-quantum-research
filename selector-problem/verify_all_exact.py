"""
Runner for the exact-arithmetic suite.

Executes each exact script as a subprocess, reports pass/fail and wall
time, and prints a status table mapping results to the strength of the
evidence now backing them.

The distinction the table draws, and the reason this runner exists:

  PROVED (symbolic)   an algebraic identity over free symbols, so it holds
                      for every instance of the parameterized family. Not
                      a sample.
  EXACT (rational)    a decided equality or inequality over Q. No
                      tolerance, no seed. A finite set of instances, but
                      each one settled rather than estimated.
  REGRESSION (float)  a floating-point comparison against a tolerance.
                      Evidence, not proof. The pre-existing scripts.

Nothing in this runner promotes a result past what its script actually
establishes. Where a claim is still float-backed the table says so.
"""
import subprocess
import sys
import time

EXACT = [
    ("ns_polytope.py",
     "(2,2,2) NS polytope vertex enumeration",
     "EXACT (rational)",
     "24 vertices enumerated from 16 facets; matches the hard-coded set"),
    ("ns_box_universality_exact.py",
     "CM-1 ordered-box universality",
     "PROVED (symbolic)",
     "S1/S2/S3 identities over the 8-parameter chart; all NS boxes"),
    ("cm2_separability_exact.py",
     "CM-2 separability preservation",
     "PROVED (symbolic)",
     "local channels transport the decomposition; exact PPT + toqito"),
    ("task5_ladder_exact.py",
     "Task-5 ladder 2 / 2sqrt2 / 4",
     "EXACT (rational + Q(sqrt2))",
     "all three CHSH values exact; NS re-checked as setting-independence"),
    ("objectivity_rebuild.py",
     "Objectivity, both directions",
     "WITNESS (controls fire)",
     "A: orthogonality forced w/ two inputs; B: not, w/ manufactured label"),
    ("pr_witness_adversarial.py",
     "PR-event witness, adversarial",
     "WITNESS (13/13 sabotages caught)",
     "Choi, TP, marginals, rho_C, CHSH vs noise, MC sampler"),
    ("foliation_gauge_wide.py",
     "Foliation gauge/empirical, widened",
     "PROVED (symbolic identity)",
     "identical in theta/phi/lam; both-site probes; entangled C"),
    ("order_gauge_check.py",
     "Event order gauge on the NS set",
     "EXACT (rational)",
     "both orders realize every NS box; signaling picks exactly one"),
    ("item9_c4_e4_exact.py",
     "Item 9: C4/E4 exact validation",
     "PROVED (symbolic) + EXACT (rational)",
     "closed form proved symbolically vs direct Kraus path; branch enumerator == closed form on exact grids incl. q=0,1; S3 blind-spot sabotage exhibited"),
    ("mediator_axioms_exact.py",
     "Mediator G with selection events (mediator-axioms.md)",
     "PROVED (symbolic) + WITNESS (controls fire)",
     "rank-1 records interleaved -> separable; block records, late records, "
     "correlated input, direct A-B each entangle; TN step placed (N1-N5); continuum W1-W7"),
    ("mediator_threshold_cert.py",
     "Monitoring threshold lower bound (mediator-axioms.md 4c)",
     "PROVED (exact rational + rigorous tail)",
     "qutrit model entangled at gamma=0.379653 => gamma_c > 0.379653; controls at 0.4 and 0.379654 not certified"),
    ("mediator_threshold_upper.py",
     "Monitoring threshold upper side (mediator-axioms.md 4c)",
     "PROVED (computer-assisted)",
     "qutrit model separable for ALL t at gamma=1; control gamma=3/10 fails near t~0.753"),
    ("mediator_threshold_range.py",
     "Monitoring threshold, whole gamma-range (mediator-axioms.md 4c)",
     "PROVED (computer-assisted)",
     "separable for ALL t and ALL gamma in [9/10,1] (recorded runs: [0.3797,0.381], [0.381,0.4], [2/5,1]); "
     "controls: range containing gamma_c fails, series truncated at K=45 fails"),
]

STILL_FLOAT = [
    ("pr_event_witness.py", "PR-event witness (V1 MC, V3 CHSH MC)"),
    ("core_note_checks.py", "M1 CPTP / M2 comb (M2 is Monte Carlo)"),
    ("correlated_control.py", "A6 correlated control (V1, V2, V2b MC)"),
    ("adaptive_reduction.py", "AD-1 (C1-C3 exact tree, C4 MC; enumerator now exact-validated by item9_c4_e4_exact.py)"),
    ("randomized_adaptive.py", "AD-1' (E1-E3 exact tree, E4 MC; enumerator now exact-validated by item9_c4_e4_exact.py)"),
    ("objectivity_tier.py", "OB-1 / OBJ (O2 samples 20000 isometries)"),
    ("objectivity_redteam.py", "OBJ red team"),
    ("gauge_empirical_split.py", "GP gauge/empirical split"),
    ("access_boundary.py", "GP-3 access relativity"),
    ("le_certification_attack.py", "LE/CM-2 red team (superseded by cm2_*)"),
    ("entanglement_genesis.py", "LE sectors (superseded in part by cm2_*)"),
    ("ns_box_universality.py", "CM-1 v2 (superseded by ns_box_*_exact)"),
    ("task5_ladder.py", "Task-5 v1 (superseded by task5_ladder_exact)"),
]


def run_one(path):
    t0 = time.time()
    p = subprocess.run([sys.executable, path], capture_output=True, text=True)
    return p.returncode == 0, time.time() - t0, p.stdout, p.stderr


def main():
    print("EXACT SUITE")
    print("=" * 78)
    allok = True
    for path, desc, status, note in EXACT:
        ok, dt, out, err = run_one(path)
        allok = allok and ok
        print("%-32s %-8s %6.1fs  %s" % (path, "PASS" if ok else "FAIL", dt, status))
        print("    %s" % desc)
        print("    %s" % note)
        if not ok:
            print("    stderr: %s" % err.strip()[:400])
        print()
    print("=" * 78)
    print("exact suite: %s" % ("ALL PASS" if allok else "FAILURES PRESENT"))
    print()
    print("STILL FLOATING-POINT REGRESSION (not promoted)")
    print("-" * 78)
    for path, desc in STILL_FLOAT:
        print("  %-30s %s" % (path, desc))
    print()
    print("Monte Carlo checks (M2, V1, V2, O2) are validations of an")
    print("enumerator against sampling, not claims of exactness, and are")
    print("correctly recorded as regression evidence. C4 and E4 have been")
    print("promoted: the enumerator they validated is now validated exactly")
    print("(item9_c4_e4_exact.py); their MC lines remain regression evidence.")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())

