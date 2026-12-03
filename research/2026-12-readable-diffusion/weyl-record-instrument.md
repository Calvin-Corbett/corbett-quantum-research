# A readable field record from a local Weyl instrument

## 1. Apply an existing field instrument to the selector test

The [spacelike record-order test](spacelike-record-order.md) used tensor-factor laboratories. A free scalar field gives a positive control in which two local operations act on the **same field algebra**. The construction uses a special case of the established diagonal Weyl instruments in [Causality and realizability of local operations in quantum field theory, Definition 8 and Section V.A](https://arxiv.org/abs/2607.12976). The result here tracks the actual instrument outcomes as online records and combines them with the selector's spacelike-swap and time-grid tests.

Let $W(f)=\exp(i\Phi(f))$ be the bounded Weyl operator for a real smooth compactly supported smearing $f$ in a region $O$. For the field use the Weyl convention $W(f)W(g)=e^{-i\sigma(f,g)/2}W(f+g)$, with $\sigma$ fixed by the causal propagator. The two Kraus operators are

$$K_\pm(f)=\tfrac12(I\pm W(f)).$$

The identity $\sum_\pm K_\pm^\dagger K_\pm=I$ gives an instrument. In a regular representation it acts on an observable $B$ in the Heisenberg picture as $B\mapsto K_\pm^\dagger B K_\pm$. One algebraic dilation prepares a two-state probe in $|+\rangle$, applies the controlled displacement $|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes W(f)$, and measures the probe in the $X$ basis. The observed mark probabilities are $(1\pm\operatorname{Re}\omega(W(f)))/2$ in field state $\omega$. The sum channel is the equal mixture of the identity and conjugation by $W(f)$, so the instrument is diagonal in the cited sense. The block unitary is an algebraic local dilation. The cited probe-field result supplies an asymptotic realization under its hypotheses, and does not turn this block formula alone into an exact compactly supported dynamical interaction.

## 2. Spacelike and timelike controls

If $f$ and $g$ have spacelike separated supports, then $\sigma(f,g)=0$. All $K_\pm(f)$ and their adjoints commute with $K_\pm(g)$ and their adjoints. The two outcome operations commute for every pair of marks, so their compositions agree on all future field observables, with an external reference retained if desired. This uses microcausality and does not require a product state of the two regions or a tensor factorization of the field.

A second check distinguishes averaging from selecting an outcome. For $B$ spacelike to $O$, summing the marks gives $B$ exactly, since $B$ commutes with $W(f)$. With one mark retained, the unnormalized expectation is $\omega(BK_\pm^\dagger K_\pm)$, which need not factor into the two separate expectations in a correlated field state. The remote marginal remains unchanged when the mark is unread, even though conditioning on it can change predictions. This agrees with [Fewster and Verch, Theorems 3.4–3.5](https://arxiv.org/abs/1810.06512).

In a causal configuration permitting nonzero $\sigma(f,g)$, the unconditioned $f$-instrument sends $W(g)$ to $(1+e^{i\sigma(f,g)})W(g)/2$. For a phase away from multiples of $2\pi$ it is not the identity on $W(g)$. A real or imaginary Hermitian part gives a change of expectation in a suitable normal state. Thus the spacelike check does not pass merely because the instrument leaves every field observable unchanged.

## 3. Adapted timing and exactly readable marks

Choose finitely many causally ordered laboratory windows, with designated pairs of windows spacelike disjoint where desired. In each window, draw one continuous start time from an independently prepared clock with support on a compact interval of local proper time. Translate or transport the compact smearing so every possible support lies inside its assigned window. For example, in Minkowski space one can translate a fixed smearing along a prescribed inertial laboratory worldline and choose the time range short enough to retain spacelike separation. Take strongly measurable translated Weyl operators in a regular covariant representation. Marks become available only after their assigned probe interaction and readout. Later controls may use stored marks from earlier windows where the readout is causally available.

For each set of clock values and marks, compose the field operations along an order compatible with the windows. Swapping spacelike windows leaves the outcome operations unchanged and does not change either window's causal input. Integrating the common map against the preparation-independent clock law yields the same joint instrument on exact tagged times and marks. Coarser reporting grids merely push that instrument forward to fewer record coordinates. Copying the committed classical mark, with its original time tag, is an adapted read that preserves all later record and field statistics when the copy is ignored. This gives R1 and R2 for the declared probe outcomes. It assigns a clock tag to an extended coupling and readout, rather than locating a physical collapse at a point within it.

This is a free-field instrument with explicit localized outcome maps and prescribed probes. It leaves open a self-generated field selection process, persistent readability of an endogenous collapse event, and exact finite-coupling implementation of the ideal instrument used here.

## 4. Exact finite coupling for the mark probabilities

There is an exact compact-coupling result for the **observable** behind this example. [Fewster, Measurement and preparation protocols for quantum field theory on curved spacetimes, sections 3–4](https://doi.org/10.1088/1742-6596/3177/1/012138) constructs a compactly cut-off rotation between two identical Klein–Gordon fields. In the protected late region, the quarter-turn maps probe observables back into the corresponding system observables exactly. Use the sign of the turn that gives $\Theta(I\otimes B)=B\otimes I$ on this region. The reverse transfer on the late system algebra is to the probe algebra with the field sign dictated by the same rotation. The rotation on the field generators is also made explicit in [Causality and realizability of local operations in quantum field theory, Eq. (93)](https://arxiv.org/abs/2607.12976).

Let $E_\pm=(I\pm\operatorname{Re}W(f))/2$ for a smearing supported in the protected region and measure the corresponding effects on the outgoing probe. The induced system effects are exactly $E_\pm$. Once this probe outcome is converted into a classical register, the register is an exactly readable output of this finite field coupling. The probabilities match the ideal two-Kraus model in section 1 for every input state.

**A later field test distinguishes the instruments.** For a system observable $A$ in the same protected late algebra, write $\Theta(A\otimes I)=I\otimes A'$ with $A'$ including the probe sign convention. Since $\Theta$ is multiplicative, $\Theta(A\otimes E_\pm)=E_\pm\otimes A'$. With initial product state $\omega\otimes\sigma$ across system and probe, the joint expectation is therefore

$$
(\omega\otimes\sigma)\big(\Theta(A\otimes E_\pm)\big)
=\omega(E_\pm)\,\sigma(A').
$$

Thus, on that algebra, the normalized postselected state is the transferred probe state whenever the outcome has nonzero probability. In particular the ignored-record update of $W(f)$ is independent of the input system state. In the ideal Kraus model the ignored-record update fixes $W(f)$ because it commutes with $K_\pm(f)$. Varying the system preparation with a fixed probe preparation separates the two implementations whenever $W(f)$ is nontrivial. Both emit the same marks in the first round, but a later field test can identify which operation produced them.

The compact quarter-turn therefore supplies a finite-coupling example with exact accessible probe outcomes and one specific conditional update. Realizing the **same** outcome-resolved maps as the controlled displacement requires more than realizing its effects. A possible construction would transfer the relevant mode to the probe, operate on it, then transfer it back. To establish that as a compact scheme one must show that the second localized coupling implements the required inverse on the tested algebra, while accounting for correlations with its complement and probe access between couplings. A formal inverse of the uncut global swap alone does not prove those requirements.
