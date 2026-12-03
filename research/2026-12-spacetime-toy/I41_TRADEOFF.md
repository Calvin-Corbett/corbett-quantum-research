# I41 — the information–disturbance tradeoff, quantified

**Status:** answered quantitatively, 2 December 2026 (Jett, pass 3).
Citations verified; bound endpoints and the small-gain expansion checked
numerically from the formula below. This answers idea I41 in the toy
catalog ([CALVIN_IDEAS.md](CALVIN_IDEAS.md)): for a probe that extracts a
given amount of information about a quantum state, what is the minimum
disturbance it must cause — and does a neutrino probe sit anywhere near
that bound?

## The sources

- C. A. Fuchs and A. Peres, "Quantum-state disturbance versus information
  gain: Uncertainty relations for quantum information", Phys. Rev. A 53,
  2038–2045 (1996), DOI 10.1103/PhysRevA.53.2038, arXiv:quant-ph/9512023.
  The origin of the tradeoff: the optimal detection method, for a given
  tolerated disturbance, in the case of two equiprobable non-orthogonal
  pure states.
- K. Banaszek, "Fidelity balance in quantum operations", Phys. Rev. Lett.
  86, 1366 (2001), DOI 10.1103/PhysRevLett.86.1366, arXiv:quant-ph/0003123.
  The tight bound in mean fidelities for a single copy of an unknown pure
  state of a d-level system. This is the version used below.
- C. A. Fuchs, "Information gain vs. state disturbance in quantum theory",
  Fortschr. Phys. 46(4–5), 535–565 (1998), arXiv:quant-ph/9611010. The
  fuller treatment of the principle.
- For the many-copy version: K. Banaszek and I. Devetak, "Fidelity
  trade-off for finite ensembles of identically prepared qubits",
  arXiv:quant-ph/0104008.

Fuchs–Peres treats a known finite set of states; Banaszek treats a
completely unknown pure state. I41's question — a probe learning about a
state — is Banaszek's frame.

## Banaszek's bound (qubit case)

For a d-level system, with F the mean operation fidelity (F = 1 means no
disturbance) and G the mean estimation fidelity, Banaszek's Eq. (1) is

$$\sqrt{F-\frac{1}{d+1}}\leq\sqrt{G-\frac{1}{d+1}}+\sqrt{(d-1)\left(\frac{2}{d+1}-G\right)}.$$

For a qubit (d = 2):

$$F \leq \tfrac{1}{3} + \left(\sqrt{G-\tfrac{1}{3}} + \sqrt{\tfrac{2}{3}-G}\right)^2.$$

Endpoints, checked numerically from the formula (2 December 2026):

- G = 1/2 — random guessing, no information gained: F ≤ 1. Doing
  nothing is allowed; zero information costs zero disturbance.
- G = 2/3 — optimal estimation of a single unknown qubit (2/(d+1) is the
  best any estimation can do from one copy): F ≤ 2/3. Maximum information
  forces at least 1/3 infidelity.

## The small-gain expansion — the part that answers I41

Write the estimation gain over random guessing as ε = G − 1/2. Then

$$F \leq 1 - 6\varepsilon^2 + O(\varepsilon^4).$$

Checked: ε = 10⁻³ gives F ≤ 0.999994 = 1 − 6×10⁻⁶, exactly as the
expansion says. The forced disturbance is **second order** in the
information gained. A probe that learns almost nothing is permitted to
disturb almost nothing — the tradeoff imposes no linear floor. (The
Fuchs–Peres two-state analysis says the same thing in its own variables:
no disturbance at all forces no information gain, and the tradeoff curve
leaves from that point quadratically.)

## What this means for a neutrino probe

I33's qualitative answer stands, now with a number behind it. A neutrino
probe's information gain per interaction is tiny — weak coupling, and most
neutrinos pass through without interacting at all — so ε ≪ 1 and the
forced infidelity 1 − F ≲ 6ε² is negligible against every other
decoherence scale in the problem. The information–disturbance tradeoff
does not limit neutrino probes in practice: they are limited by their own
interaction strength (they learn little because they barely interact),
not by the bound. If the tradeoff's bound were anywhere near a neutrino
interaction, I33 would reopen quantitatively; it is not.

**Scope — what was not done, now done:** the open step above is closed in [I41_NEUTRINO_EPSILON.md](I41_NEUTRINO_EPSILON.md) (2 December 2026, reality-check pass): a concrete 1 MeV neutrino–electron model gives ε ≲ 4×10⁻²⁴ at the absolute de Broglie limit (realistically ≲ 10⁻²⁹), so the forced infidelity is ≲ 10⁻⁴⁶. The parametric result above stands for *any* probe; the neutrino number now exists in the companion file.
