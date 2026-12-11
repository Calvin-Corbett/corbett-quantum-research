# Can a late phase test expose a hidden spin choice?

In the [diamond parity sequence](nuclear-parity-record-timing.md), a complete individual spin choice in the middle can leave the four ordinary records unchanged. The earlier bound from independent tomography needs a calibrated continuation of the spin dynamics. This alternative asks the spins to carry a random phase selected only after the suspected choice. The future detector can be noisy, can use its earlier records, and can even regenerate coherence. It still cannot recover a phase that was absent from the state it received.

## Encode the test phase only after the suspected choice

At the snapshot of interest keep all displayed records \(h\) and allow an arbitrary quantum memory \(M\) inside the apparatus. The spins and memory need not be independent. Assume a completed sharp choice of a computational spin at any one site means the spin–memory state on that subensemble is block diagonal in that site's \(Z\) basis. The particular site can vary across runs and depend on the past. The event must precede the intervention below. This is a test of physical selection that removes the corresponding global coherence. A hidden trajectory that retains it is a different model.

Draw independent fair bits \(z_1,\ldots,z_n\) and physically apply \(Z_i\) to spin \(i\) when \(z_i=1\). Use \(B=\bigoplus_i z_i\) in the analysis only. The later apparatus has access to the encoded spins, its memory and the earlier records. The private actuation settings reach that apparatus solely through the specified spin operations, except for separately bounded leakage. Ask the later device for any signed result \(r\in[-1,1]\). A natural result in the published setup is a repeat of \(P_2=YXY\), with sign \(r\), after its original reported sign \(s_2\). Define the score \(s_2(-1)^B r\). Trials with no terminal result can be scored zero so that the reported mean refers to all attempted trials.

For fixed past \(h\), write the pre-actuation joint state in spin computational blocks as \(\rho_{xy}\), with operators on \(M\) as entries. Averaging over masks of fixed parity \(B\), the block \(xy\) is multiplied by
\[
\mathbb E_{z\mid B}(-1)^{z\cdot(x\oplus y)}
=
\begin{cases}
1 & x=y,\\
(-1)^B & y=\bar x,\\
0 & \text{otherwise.}
\end{cases}
\]
Thus changing \(B\) changes only coherences between fully complementary strings. If one site \(i\) was already definite in the tested basis, every complementary block vanishes, even with memory attached. The even and odd phase preparations are then exactly the same joint density matrix. No later operation can distinguish them. The argument also works directly by pairing each mask with the mask obtained by flipping \(z_i\). On a state diagonal at \(i\), those two masks produce the same joint state and opposite scores. Mixtures over different selected sites preserve the zero expectation.

For arbitrary input the greatest possible signed correlation of the hidden phase with a decoder is the trace distance between the even and odd states. It is
\[
D_{\rm phase}=2\sum_{\{x,\bar x\}}\|\rho_{x,\bar x}\|_1 .
\]
This follows by diagonalizing each two-string block of their difference. It is the quantity the test can isolate, even with a quantum memory correlated with the past. It does not require modeling the downstream state change. If the measured all-trial score is \(C>0\) and the fraction with an early sharp single-site choice is \(q\), then
\[
q\le1-C.
\]
In the ideal diamond sequence the state conditional on \(s_2\) is a \(P_2\) eigenstate. An odd mask flips its eigenvalue. Repeating the same \(P_2\) gives \(r=s_2(-1)^B\), hence score one. A mixture of that preparation with weight \(1-q\) and a fully dephased preparation with weight \(q\) attains the bound. The witness uses an independent intervention at the time being tested. It does not require the actual repeat to be an ideal parity measurement to reject the null.

The test can also retain the old third read. After the phase intervention, measure \(P_3=YYX\) and measure \(Q=IZZ=P_2P_3\), a commuting two-site agreement check. The product of those later signs replaces \(r\), because the ideal product measures \(P_2\). Simply using the original four-parity product would still miss the test: an odd mask multiplies both later all-site parity signs by \(-1\), which cancels in their product.

## How much actuation leakage can fake the score?

Suppose on selected runs the two possible values of \(B\) produce states of the *full accessible apparatus* whose trace distance is at most \(\varepsilon\). This includes control signals outside the modeled spins. Then \(|C_{\rm sel}|\le\varepsilon\) for any downstream decoder, and
\[
 q\le\frac{1-C}{1-\varepsilon}.
\]
A lower confidence bound on \(C\) and an upper one on \(\varepsilon\) can be used directly. No guarantee follows when the full phase bit is accessible to the detector by another route.

There is a sharper calibration for independent actuation leakage. Suppose setting \(z_i\) releases a local side state \(\sigma_i^{z_i}\), independent of the source and other side states except through the chosen mask. Let \(d_i=\tfrac12\|\sigma_i^0-\sigma_i^1\|_1\). On a run with a known set \(S\) of sites already dephased, the two-setting difference factors over those sites. Each selected site contributes \((\sigma_i^0-\sigma_i^1)/2\). The other sites, their side signals and the preexisting memory contribute an average of signed density matrices with trace norm at most one. This bounds the fake score on that run by \(\prod_{i\in S}d_i\). The product can be attained if the unselected spins each reveal their own mask bit perfectly and the selected sites' side channels are read optimally. Thus if the model selects at least one unknown site, \(\varepsilon=\max_i d_i\) suffices *under the independent-leakage premise*. Checking each pulse in isolation is insufficient for correlated leakage. Two individually uniform classical outputs can carry \(B\) in their joint parity.

The phase operation is a physical spin intervention whose bit information is kept out of the later readout controls. A software frame update used by those same controls can convey the answer directly. Methods for physical spin rotations include a local detuning pulse or two equatorial rotations with chosen relative phase. The relevant calibration must track fields and memory seen by the later decoder, with deliberate diagonal inputs as a control. [Virtual versus physical phase gates](https://doi.org/10.1103/PhysRevA.96.022330) · [Microwave control review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8335598/).

Purely longitudinal local phase-angle errors do not create a false signal on a definite site when its actuation state stays private. For surviving ideal \(P_2\) coherence, a concrete phase-error control uses either \(+(\pi+\delta_i)\) or \(-(\pi+\delta_i)\), equally often, whenever \(z_i=1\). The mean score is reduced by \(\prod_i\cos^2(\delta_i/2)\) if these errors are fixed and independent of the later measurement. This follows by averaging the complementary-block phase at each site. For three sites each off by \(5^\circ\), the factor is about \(0.994\). Bit-dependent transverse rotations, spillover to other sites and leakage through control electronics are different error terms.

## Relation to the actual diamond data

The [published nuclear-spin experiment](https://doi.org/10.1103/PhysRevLett.123.050401) supplies the actual readout schedule and the previously reconstructed \(s_2P_2\) correlation of about \(0.6833\) after the third parity operation. If that score carried over to the proposed run and the full actuation leakage on selected inputs were bounded by \(0.05\), the corresponding central upper bound would be \(0.3334\). That value is a forecast for the proposed late phase protocol. The new test constrains the blind interval with fewer premises about what happens after the suspected choice. It still leaves open the mechanism that selects a reported collective parity.

**Verification.** Run `python late_nuclear_phase_check.py` with NumPy. It tests the parity average with entangled memory, the exact decoder distance, the independent-leakage limit, and the proposed diamond sequences.
