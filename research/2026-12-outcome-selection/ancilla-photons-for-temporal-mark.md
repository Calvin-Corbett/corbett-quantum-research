# What hardware can produce the exact temporal path mark?

15 December 2026 · [One-switch temporal receiver](one-switch-temporal-exact-mark.md) · [Protected-reference return witness](noise-routing-threshold-echo.md)

The exact temporal mark in the one-switch model needs a joint two-photon measurement. Passive interferometers and photon counters cannot implement it in the two-photon input sector with vacuum inputs or with one additional photon. A prepared pair of auxiliary photons suffices. The construction specifies the detector pattern that releases a path label and the corresponding Born frequencies. Its low success rate sets the scale of a reversal test for whether the click makes the outcome irreversible.

## The mode pattern a conclusive click must detect

Use the four collected modes of the [one-switch detector](one-switch-temporal-exact-mark.md), with one shared reference and three ordered signal windows. The phase takes two discrete values and can switch at most once per exposure. All allowed single-switch positions are supported. Use equal incident mean occupation \(\mu>0\) in each mode. Write \(x=(x_0,x_1,x_2,x_3)\) for the four collected coherent amplitudes, with \(x_0\) the reference. Their common optical phase may be unknown. Put \(c=\cos\delta\), where \(0<\delta<\pi/2\) is the phase excursion. In the sector with two input photons, an amplitude for an exact path report \(j=\pm1\) is proportional to
\[
P_j(x)=x_0^2+2jc\,x_0x_2+x_1x_2+x_2x_3-x_1x_3.
\tag{1}
\]
This is the polynomial of the unique wrong-path null direction in that sector. It vanishes for every one-switch history of the opposite path. The common optical phase multiplies the entire polynomial by one scalar. Neither vacuum nor the one-photon input sector of these four modes can distinguish the path without error.

Write \(P_j=x^{\mathsf T}Q_j x\), with \(Q_j\) symmetric, multiplying its off-diagonal entries by two when reading monomial coefficients. The determinant of \(Q_j\) is \(-(1-c^2)/4\), so it has rank four. The same rank holds for unequal positive collected occupations, since they rescale the four coordinates by an invertible diagonal matrix. A nonzero conclusive effect in this sector has to project onto this full-rank quadratic amplitude, up to a scalar. The rank here describes the four-mode quadratic form, rather than the rank of the positive detector effect, which is one. [Support criterion](https://arxiv.org/abs/quant-ph/0303071).

## A lower bound on additional photons

Allow passive mixing of optical modes, independent ancillary light of a known photon number, ideal number counters and arbitrary classical feedforward from their records. The four input modes already include the finite optical reference. Consider a fully refined record in which all remaining modes are also counted. For a fixed record, the amplitude against unnormalized coherent input variables is a product of linear forms, one for each counted photon. This follows by propagating the coherent variables through the passive matrices. A count of \(m\) photons contributes its linear form to power \(m\) divided by \(\sqrt{m!}\). A zero count restricts which modes survive. The feedback settings are fixed conditional on the given record and the remaining variables still transform linearly.

With two signal photons and vacuum ancillary inputs the record gives a product of two linear forms in \(x\), of quadratic rank at most two. With one ancillary photon, represent its input mode by variable \(y\). The three-count amplitude is
\[
\prod_{\ell=1}^3 \bigl(L_\ell(x)+d_\ell y\bigr).
\]
The amplitude on a one-photon ancillary input is its coefficient of \(y\). It is a quadratic in the span of at most three linear forms, so has rank at most three. A delocalized one-photon ancilla can be put in one mode by a passive basis change. A mixture of preparations and classical randomization yield sums of positive effects. Coarsening detector records into one declaration also yields a sum of positive effects. If the sum has zero wrong-path probability, every refined effect of nonzero weight must have the same property. Neither the vacuum nor the one-photon ancillary supplies a rank-four exact effect in this sector. The conclusion applies to the four-mode receiver with no other access to the phase process. [Calsamiglia, limits on linear-optical measurements](https://arxiv.org/abs/quant-ph/0108108) · [Scheel et al., conditional photon-counting optics](https://arxiv.org/abs/quant-ph/0305082).

## Two auxiliary photons give an explicit count pattern

Prepare two photons in one additional input mode. For a fixed proposed label \(j\), form the real nonsingular matrix
\[
M=(\mathbf1\mathbf1^{\mathsf T}-I_4)/2.
\]
Choose a complex \(4\times4\) matrix \(L\) satisfying \(L^{\mathsf T}ML=Q_j\). One explicit choice comes from orthogonal spectral decompositions \(M=U\operatorname{diag}(m)U^{\mathsf T}\) and \(Q_j=V\operatorname{diag}(q)V^{\mathsf T}\). Use \(L=U\operatorname{diag}(\sqrt{q_\ell/m_\ell})V^{\mathsf T}\) with complex square roots. The phases of those roots are passive phase shifts.

Use four output rows of a passive interferometer whose block on the five occupied input modes is \(g[L,\ a\mathbf1]\), with \(a>0\). Choose \(g=1/\|[L,\ a\mathbf1]\|\). Any contraction is a submatrix of a larger unitary with vacuum inputs. The corresponding coherent output variables are \(g[(Lx)_\ell+a y]\). Accept only the record of one photon in each of these four outputs and zero in the remaining outputs. Its amplitude on the fixed two-photon ancillary state is \(\sqrt{2}\) times the coefficient of \(y^2\) in the product of the four output variables. The coefficient is \(g^4a^2(Lx)^{\mathsf T}M(Lx)=g^4a^2P_j(x)\). This is the required conclusive effect. Total photon number verifies that the incoming signal and reference furnished exactly two photons. The additional source furnishes the other two. The accepted pattern excludes the opposite source branch independently of the switch time.

On each run choose \(j\) with probability \(1/2\) in a branch-independent control. A phase flip of the three signal modes exchanges the settings, so the two settings have the same \(g\) and \(a\). Conditional on a definite path, the total correct-flag probability is
\[
Q_{\rm pulse}(x)=g^8 a^4 e^{-\|x\|^2}|P_j(x)|^2
\]
for the true path sign \(j\). The factor \(1/2\) from choosing the setting cancels the factor two in the squared amplitude of the ancillary projection. The conditional rate is identical on the two paths at every allowed phase history. Thus the probabilities for the two exact marks are their Born weights times the common acceptance. Store a flag only after all four counts and the zero counts in the unused ports have been checked. This follows the three collection windows. Independent repeated exposures of common success \(Q=\mathbb E Q_{\rm pulse}>0\) give survival \((1-Q)^m\) after \(m\) attempts and an eventual report with the Born weights. Treating the accepted count pattern as an objective irreversible choice remains an additional law. The local optical instrument itself produces the exclusive record.

For the [previous uniform-switch example](one-switch-temporal-exact-mark.md) with \(\delta=\pi/4\) and total incident mean one, the arbitrary two-photon effect accepts on \(0.0177467\) of trials. Choose the spectral pairings in order of ascending eigenvalue, set \(a^2=0.3063714\) and \(g=0.6776882\). The constructed passive receiver accepts \(10g^8a^4=0.0417576\) times that rate, or \(0.00074106\) of trials. This is an attainable rate in the ideal lossless model, without a claim of optimality with two ancillary photons. The required number state and the interferometer are separate apparatus resources. Prepared photon ancillas and postselected counting are established methods for turning passive optical circuits into joint quantum operations. [Knill, Laflamme and Milburn](https://arxiv.org/abs/quant-ph/0006088).

## A reversal comparison with separately checked count loss

For the [protected-reference inverse](noise-routing-threshold-echo.md), keep all flags, ancillary modes and the setting choice under reversible control until the reversal. The ideal direct returned coherence is one. A model that adds a sharp source projection on each accepted four-count pattern and retains just the unresolved record subspace on the other histories gives \((1-Q)^2=0.9985184\) in the example. The small difference sets the scale on which ordinary leakage must be measured. In the two-photon signal sector a vacuum or single-photon auxiliary gives no eligible mark, although other counts can occur. Use definite-path calibrations to check both the predicted herald rate and errors. Bound losses, extra ancillary photons, unresolved time modes and any ordinary copy of the flag separately.

Counting all ports matters. For example if counters have uniform independent efficiency \(\eta\), input signal number \(N>2\) can masquerade as four counts after losses. Even before applying the one-per-port condition, its probability is bounded by \(\binom{N+2}{4}\eta^4(1-\eta)^{N-2}\) for known ancillary number two. Near unit efficiency the leading such contribution averaged over signal number is \(5\Pr(N=3)\eta^4(1-\eta)\). This is an ordinary background to calibrate. Coherent processing of time bins is available experimentally, but the described interferometer, source and full reversal have yet to be tested together. [Bouchard et al., time-bin photonic circuits](https://doi.org/10.1103/PhysRevLett.133.090601).

The [checker](ancilla_photons_for_temporal_mark_check.py) verifies the rank obstruction, the passive contraction and its unitary completion, and the four-count amplitude and example rate.
