# Is the linearity condition an obstruction? Sub-question (b) of the Claim 1 gap

Analysis pass, 2 December 2026 (Jett, pass 7). Companion to OPEN-ITEMS.md
item 2 and to claim1-tw-comparison.md. This file settles sub-question (b)
— the linearity of the record in the hidden variables — in the repo's
proved scope, and states precisely where it remains an obstruction. It does
not close the reverse inclusion: sub-question (a) is untouched, and the
reverse inclusion stays open.

## The question, restated

Tilloy & Wiseman's dictionary (TW 2021, §5.5) says the collapse noise is a
linear functional of the Bohmian hidden variables of the bath:

w_k(x, s) = √2 ∫ dω κ^ℓ_{k,ω} (cos(ωs) x^+_{ℓ,ω} + sin(ωs) x^−_{ℓ,ω}),

and §2 states the noise "can be transformed by a linear map (essentially a
Fourier transform) to the Bohmian variables of the oscillators" — the map
is invertible, so conditioning on the noise is the same as conditioning on
the hidden configuration, and the conditional wavefunction |ψ_x(t)⟩ ∝
⟨x(t)|Ψ(t)⟩ (TW Eq. (2)) is a pure state.

A generic conditioned dilation in this repo conditions on a record r = g(k)
— an arbitrary function of the hidden ancilla's measurement outcome k.
Sub-question (b) asks whether linearity can always be arranged by choice of
bath and coordinates. The answer splits by scope.

## 1. In the repo's proved scope (finite-dimensional, discrete-event): (b) is closed

The statement's mathematics is finite-dimensional linear algebra throughout
(statement §3, "What is ours"), and every theorem is finite-event and
finite-dimensional (statement §4, named gaps). In that scope, the hidden
ancilla at each event has a finite outcome set {1, …, d}, and the record is
a function g of the outcome.

**Lemma (one-hot linearization).** Let a conditioned dilation have ancilla
outcomes k ∈ {1, …, d} and record r = g(k) for arbitrary g. Take the hidden
variables to be the outcome itself, one-hot encoded as y = e_k ∈ ℝ^d. Then
r = ⟨g, y⟩ — a linear functional of the hidden variables — at every event.

*Proof.* e_k is the k-th standard basis vector; ⟨g, e_k⟩ = g(k) by
definition of the inner product. Every function on a finite set is a linear
functional of its one-hot encoding, because the space of functions on a
d-element set is ℝ^d. ∎

The dynamics of these hidden variables is the discrete form TW §6.5 itself
invokes: jump dynamics of discrete hidden variables with transition rates
derived from quantum mechanical transition probabilities — J. S. Bell,
"Beables for quantum field theory", CERN preprint TH.4035/84 (1984),
reprinted in *John S. Bell on the Foundations of Quantum Mechanics* (eds.
M. Bell, K. Gottfried, M. Veltman), World Scientific, 2001; A. Sudbery,
"Objective interpretations of quantum mechanics and the possibility of a
deterministic limit", *J. Phys. A: Math. Gen.* 20(7), 1743 (1987),
DOI 10.1088/0305-4470/20/7/020; J. Gambetta, T. Askerud & H. M. Wiseman,
"Jumplike unravelings for non-Markovian open quantum systems", *Phys. Rev.
A* 69, 052104 (2004), DOI 10.1103/PhysRevA.69.052104 (TW 2021 refs
[53–55]).

So in the discrete case the linearity condition imposes nothing: any record
is linear in the canonical coordinates of the finite configuration set.
Sub-question (b) drops out of the repo's proved scope entirely. What
remains there is (a) alone — whether every ancilla measurement admits jump
rates of the Bell/Gambetta form — and that is a different question from
linearity.

Why the one-hot move is legitimate here and not a cheat: a finite
configuration set has no intrinsic linear structure — there are no
"positions" to add or scale — so the canonical linear coordinates on it are
the function-space coordinates, and every record is linear in them. The
situation is different in the continuous case, where the configuration
space does have intrinsic physical linear structure (positions). See §3.

## 2. In the continuous case: (b) is a genuine obstruction

Take one bath oscillator with position x ∈ ℝ, Bohmian velocity ẋ = v(x, t)
= J/ρ derived from the quantum probability current, and consider the record
r = x² — conditioning on the oscillator's energy-like quadratic, i.e. on
which energy shell, not on the position. Then

ṙ = 2x · v(x, t).

At the two preimages x = ±√r, the record's velocity takes the values
2√r·v(√r, t) and −2√r·v(−√r, t). These agree only when v is odd in x.
Generically they differ, so ṙ is not a function of (r, Ψ) alone: the record
has no closed velocity guidance law derived from the quantum probability
current.

Concrete instance, verified symbolically (sympy, this pass). Harmonic
oscillator, ℏ = m = ω = 1, wavefunction ψ(x, t) = e^{−x²/2}(1 + x e^{−it})
(ground plus first excited state, up to normalization). The Bohmian
velocity is

v(x, t) = −sin t / (x² + 2x cos t + 1).

At t = π/4, r = 1: at x = +1, v = −0.2071 and ṙ = −0.4142; at x = −1,
v = −1.2071 and ṙ = +2.4142. Same record value, same wavefunction,
opposite-sign record velocities differing by a factor of ~6 in magnitude.
No velocity field V(r, Ψ) can produce both. The symmetric exception (v odd
in x) is the only escape, and it is non-generic.

There is a second, independent obstruction in the same example. In TW the
noise is an *invertible* linear functional of the hidden variables (a
Fourier-type transform, TW §2), so conditioning on the record is
conditioning on the hidden configuration and the conditional state is pure.
Conditioning on a non-invertible record like r = x² gives a mixture over
the level set,

ρ_r ∝ p(+√r) |ψ_{+√r}⟩⟨ψ_{+√r}| + p(−√r) |ψ_{−√r}⟩⟨ψ_{−√r}|,

which is mixed whenever the two conditional states differ. A dilation with
a coarse-grained record therefore has mixed conditional states, while sharp
TW conditioning always gives pure ones. Such a dilation is at most a
coarse-graining of a TW model, not a TW model itself.

## 3. Objection: adjoin the record as a coordinate

Could one defeat §2 by enlarging the hidden variables to y = (x, g(x)) and
reading the record off as the second coordinate — a linear functional of y?
In the discrete case this is just the one-hot lemma again, and it works. In
the continuous case it does not produce a TW model: y lives on the graph of
g, a measure-zero submanifold of ℝ^{n+1}, and there is no quantum system
whose configuration space is that graph, with a Born-rule distribution on
it and a velocity field derived from a quantum probability current on it.
The velocity field ẏ = (v(x), ∇g·v(x)) is the pullback of the ℝ^n current,
not a current on ℝ^{n+1}. The trick relabels the same configuration space;
it does not linearize the record in physical coordinates. Whether this
reply is decisive turns on what counts as a legitimate choice of bath and
coordinates in TW's framework, which TW do not formalize — the obstruction
is stated in the natural reading (hidden variables are positions of bath
oscillators; the record must be linear in those positions), and the
formalization gap is flagged here, not hidden.

## 4. What this does to item 2

- Sub-question (b) is **closed in the repo's proved scope**: in finite
  dimensions with discrete events, every record is a linear functional of
  the one-hot hidden variables, and the hidden variables jump with rates
  from quantum transition probabilities (Bell [53];
  Gambetta–Askerud–Wiseman [55]). Linearity never blocks the reverse
  inclusion there.
- Sub-question (b) is a **genuine obstruction in the continuous case**,
  with an explicit minimal example (r = x², §2) and a structural reason
  (non-invertible records give mixed conditional states; TW records are
  invertible linear functionals giving pure ones). It lives in item 1's
  territory — the continuum limit, where the repo's theorems do not run.
- Sub-question (a) is **untouched by this pass** and is now the whole of
  the discrete question: whether every ancilla measurement admits jump
  rates of the Bell/Gambetta form, i.e. rates derived from a quantum
  probability current rather than merely Born probabilities for the outcome
  sequence. The reverse inclusion remains open; it is now one question
  ((a)) instead of two, in the discrete scope.

## References

- A. Tilloy & H. M. Wiseman, "Non-Markovian wave-function collapse models
  are Bohmian-like theories in disguise", *Quantum* 5, 594 (2021),
  DOI 10.22331/q-2021-11-29-594, arXiv:2105.06115v3. §2 (invertible linear
  map, Fourier transform), §5.5 (dictionary; noise as linear functional of
  hidden variables), §6.5 (the open question; discrete jump dynamics, refs
  [53–55]).
- J. S. Bell, "Beables for quantum field theory", CERN preprint TH.4035/84
  (1984); reprinted in M. Bell, K. Gottfried & M. Veltman (eds.), *John S.
  Bell on the Foundations of Quantum Mechanics*, World Scientific, 2001.
- A. Sudbery, "Objective interpretations of quantum mechanics and the
  possibility of a deterministic limit", *J. Phys. A: Math. Gen.* 20(7),
  1743 (1987), DOI 10.1088/0305-4470/20/7/020.
- J. Gambetta, T. Askerud & H. M. Wiseman, "Jumplike unravelings for
  non-Markovian open quantum systems", *Phys. Rev. A* 69, 052104 (2004),
  DOI 10.1103/PhysRevA.69.052104.
- J. Gambetta & H. M. Wiseman, "Interpretation of non-Markovian stochastic
  Schrödinger equations as a hidden-variable theory", *Phys. Rev. A* 68,
  062104 (2003), DOI 10.1103/PhysRevA.68.062104 (TW ref. [14]; the
  precursor mapping).
