# Can energy exchange during silence preserve a quantum outcome?

**Result.** Allowing a detector to change the source's energy on a no-click trial does not remove the finite-reference constraint. The silent apparatus carries distinguishable energy information, limiting the entanglement of the source with an isolated reference. This loss survives arbitrary corrections on the source alone. At the optimal exact click probability with a uniform three-level reference, the silent branch is entanglement breaking, even when energy-changing outputs are allowed.

## 1. An energy record of the silent trial without population assumptions

Consider one source qubit with energy eigenstates \(\lvert0\rangle,\lvert1\rangle\) of gap \(\Delta\), and an exact click in its \(\lvert\pm_X\rangle\) basis. The detector starts with a pure reference on the nonnegative energy ladder, with populations \(p_n\) and mean excitation \(\mu=\sum n p_n\). Other apparatus starts in a fixed energy sector; subtract its common energy offset from the bookkeeping. The click or silence flags commute with total energy, and the interaction preserves that total. Apart from these constraints, allow an arbitrary silent output on the source, including transitions between its energy levels. The [earlier sharp flux bound](sharp-reference-energy-flux.md) assumed that the silent branch preserved the source energy populations.

Let \(P>0\) be total exact success probability averaged at equal label priors, and \(\zeta_m\) the unnormalized distribution of total energy on exact success for either input \(\lvert0\rangle\) or \(\lvert1\rangle\). Both inputs produce the same \(\zeta_m\). For each exact label the success amplitude is proportional to that label's projection on the input, so its squared amplitude is the same for those two energy eigenstates in every successful sector. This applies to a destructive exact readout as well as a repeatable one. Equivalently, each successful Kraus operator on the source has support on the corresponding one-dimensional input state. Thus \(\sum_m\zeta_m=P\), \(\zeta_m\le p_m\), and \(\zeta_m=0\) for \(m<1\). The normalization \(1-P\) applies to the silent branch on the two calibrated energy inputs. For the qubit channel analysis below, assume the two exact outcomes have equal strength, so the total failure probability \(1-P\) is input independent. This is the symmetric first-click detector being compared.

On silent trials define the shifted total-energy densities
\[
 t_0(n)=\frac{p_n-\zeta_n}{1-P},\qquad
 t_1(n)=\frac{p_n-\zeta_{n+1}}{1-P}.
\tag{1}
\]
Here the second density reports total energy minus one for the input of energy \(\Delta\). Define \(T_i(k)=\sum_{n\ge k}t_i(n)\) for integer thresholds \(k\ge1\). Then
\[
 T_1(k)-T_0(k)=\frac{\zeta_k}{1-P}.
\tag{2}
\]
The true rest energy after silence is the total energy **minus the output source energy**. For input \(0\), it can only be lower than or equal to the shifted value in (1). For input \(1\), it can only be higher than or equal to the shifted value in (1). This follows by measuring output source energy and total energy jointly in the calculation, with no assumption about their quantum coherence. If \(A_i(k)\) are the true rest-energy tails, we obtain
\[
 A_0(k)\le T_0(k)\le T_1(k)\le A_1(k).
\tag{3}
\]
Silent energy exchanges can therefore make the two rest tails more distinguishable. They cannot undo this ordered difference. A stationary ancillary energy reservoir can absorb the transitions and still obey (3), because its fixed initial energy merely shifts the compiled energy coordinate.

## 2. Bound the recoverable entanglement

Send half of a Bell pair through the silent trial, keeping its other qubit isolated. Let \(C_{\rm f}\) be the concurrence of the resulting two-qubit state, normalized on silence. Purify the silence operation into its rest degrees of freedom. In a rank-one measurement of that rest, a conditional pure source–reference state has concurrence times its probability no larger than the square root of the product of the two corresponding conditional likelihoods under inputs \(0,1\). This follows from the two-component pure-state determinant formula for concurrence. Summing over the rest records and using the mixed-state convex roof gives an upper bound on \(C_{\rm f}\) by their root overlap. Coarsening to any chosen energy-tail threshold increases that overlap. For Bernoulli parameters \(a\le b\), the root overlap \(\sqrt{ab}+\sqrt{(1-a)(1-b)}\) decreases as the parameters separate in the ordered sense. Applying (3) gives
\[
 C_{\rm f}\le
 \min_{k\ge1}\Big[
  \sqrt{T_0(k)T_1(k)}+\sqrt{(1-T_0(k))(1-T_1(k))}
 \Big].
\tag{4}
\]
This is a calibration-only bound, independent of the detector's unknown energy-changing failure amplitudes. It is unchanged by any source-only unitary correction, and further deterministic processing of that source qubit cannot increase its entanglement with the isolated reference. [Wootters on two-qubit concurrence](https://arxiv.org/abs/quant-ph/9703041).

For example, the uniform three-level reference \(p=(1,1,1)/3\) supports optimum repeatable success \(P=2/3\) with \(\zeta_1=\zeta_2=1/3\). For either threshold separating the two extreme residual energies, (4) is zero. In fact it is zero for any uniform odd-width reference at its optimum \(P=1-1/d\) with the flat successful profile from the [finite-width construction](continuous-click-reference-budget.md). Thus a correctly calibrated detector can report exact outcomes at that optimum and have an entanglement-breaking silent branch, even if its source energy is redistributed.

## 3. A budget bound that survives energy-changing failures

Since \(T_1(k)\le \mu/[k(1-P)]\), the squared Hellinger distance of the two Bernoulli tails gives
\[
 1-C_{\rm f}\ \ge\ 
 \frac{(T_1(k)-T_0(k))^2}{8T_1(k)}
 \ \ge\ \frac{k\,\zeta_k^2}{8\mu(1-P)} .
\tag{5}
\]
Use a threshold with \(\zeta_k>0\). The first inequality follows from half the squared difference of the square roots of the upper-tail probabilities alone. To eliminate the detailed spectrum, take \(N=\lfloor3\mu/P\rfloor\). Since \(\sum k\zeta_k\le\mu\), at least \(2P/3\) of the successful weight lies among the first \(N\) energies. Since \(\sum_{k=1}^{N}1/\sqrt{k}\le2\sqrt N\), this implies \(\max_k\sqrt{k}\,\zeta_k\ge P^{3/2}/(3\sqrt{3\mu})\). Hence
\[
 1-C_{\rm f}\ \ge\ \frac{P^3}{216(1-P)\mu^2}.
\tag{6}
\]
This coefficient is a universal lower bound in the specified model. The earlier population-preserving construction gives an inverse-square upper scaling on the optimal disturbance at high reference energy, so dropping the population assumption still leaves the same order of resource cost. The coefficient in this more general bound need not be optimal.

For fresh independent references applied to the same output qubit and discarded on each silence, the one-sided qubit-channel concurrence contraction bounds the total by the product of the individual Bell-input concurrences. The factorization holds for pure two-qubit inputs and supplies an inequality for mixed inputs by their convex roof. It permits arbitrary known local unitaries between trials. With cumulative incoming mean excitation \(B=\sum_i\mu_i\) and click probabilities \(P_i\), Hölder and (6) give
\[
 C_{\rm silent}^{\rm total}\ \le\
       \exp\!\left[-\frac{(\sum_i P_i)^3}{216 B^2}\right].
\tag{7}
\]
For a weak continuum with constant hazard \(\gamma\) and fixed mean excitation flux \(F=B/T\), this is \(e^{-\gamma^3T/(216F^2)}\). The statement uses a single qubit between trials and no access to the old references or their records. A protocol that routes the protected information into an outside quantum memory, or coherently restores the rest states, requires a separate resource analysis. [Konrad et al. on concurrence under one-sided channels](https://arxiv.org/abs/0708.0180).

The experiment can calibrate the visible click rate and its energy distribution, then check the isolated-reference entanglement of the silent branch even while allowing arbitrary calibrated energy exchanges and source-only corrections. This identifies an unavoidable physical record of a modeled detector's silence. It does not by itself make that record a universal physical process for selecting an outcome.

The [coherent apparatus eraser](silent-energy-record-eraser.md) gives exact recovery limits when the rest of the apparatus is retained and an additional energy reference is supplied.

Run [the numerical check](silent_energy_exchange_check.py) with Python and NumPy. It verifies 508 cases for energy-tail ordering, arbitrary energy-conserving rotations in the silent branch, and concurrence reduction.
