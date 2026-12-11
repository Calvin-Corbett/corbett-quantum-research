# Can detector amplification make a pointer-field choice fast?

**Result.** In a spatial pointer-field model, multiplying the number of accurate detector records can amplify the field signal or cancel it. Two arrangements can have the same number of cells storing the same bit and the same single-cell calibration. For a controlled array, the uniform arrangement can produce an exact field count with a large collective rate. The alternating arrangement has at most a single-cell rate even with the optimal field measurement, and its direct exact counts come only from the two edges.

## Copy the same bit into two spatial arrangements

Use the [coherent spacetime pointer writer](pointer-matter-excitation.md) in a fixed detector rest frame. Each active cell has two spatial locations available for its record. Represent the two choices by two parallel rails separated enough that their pointer modes have disjoint transverse support. The logical bit controls which rail each cell writes to. The total number of written cells is the same in either branch. Each cell is individually readable in both arrangements.

In the uniform arrangement, branch 0 writes every active cell to rail A and branch 1 writes them to rail B. In the alternating arrangement branch 0 writes even sites to A and odd sites to B, with branch 1 reversing the routing. The receiver of a local classical readout can recover the original bit in either arrangement by knowing the wiring of each cell. The hypothetical shared field receives a spatial pattern of amplitudes.

Let \(u_j\) be the normalized spatial packet along one rail from the cell at position \(j a\), with Gram matrix \(C_{ij}=\langle u_i,u_j\rangle\). Let \(u_j^A,u_j^B\) be its copies in the two rails and \(\gamma_1\) the calibrated squared amplitude per unit time of one cell writing to one rail. Thus one isolated rail-switched cell has coherent field overlap \(e^{-\gamma_1 T}\) after a hold time \(T\). If \(s_j=\pm1\) gives the routing and \(b_j(u)\) is the amplitude already delivered to the field at retarded time \(u\), the two branch amplitudes differ by \(\sqrt{\gamma_1}\sum_j s_j b_j(u)(u_j^A-u_j^B)\). The exponent of the overlap of the field accessible by deadline \(T\) is
\[
D(T)=\tfrac12\|\alpha_0-\alpha_1\|^2
=\gamma_1\int_0^T b(u)^{\mathsf T}SCSb(u)\,du,\qquad
S=\operatorname{diag}(s_j).
\]
For equal priors, the maximum exact-label probability from these pure coherent fields is \(1-e^{-D(T)}\). Attainment may require a joint receiver. The expression is an upper bound even when local count ports are the only permitted readout. The use of a spatial form factor for collective amplification has precedent in collapse models. Here the variable is the sign of a detector's local routing, with the individual record calibration held fixed. [Adler, Bassi and Carlesso, lattice geometry in CSL](https://arxiv.org/abs/1907.11598)

The writer can only start a cell after the triggering disturbance reaches it. Write \(a_j(u)={\bf1}_{u\ge t_j}\) for activation at \(t_j\). For a real nonnegative temporal kernel \(f\) with integral one, \(b_j=f*a_j\). Take a common causal delay if needed to fit the written packet in the future of its writer. The calculation counts only cells delivered by the deadline. Positivity of \(C\) and Jensen's inequality give
\[
D(T)\le\gamma_1\int_0^T a(u)^{\mathsf T}SCSa(u)\,du.
\]
Indeed the squared norm after convolution is at most the average of the earlier squared norms, with weights \(f\). Integrating to \(T\) collects at most the ideal step contribution because all delays are nonnegative. A narrow kernel with the known common delay included in the activation times approaches equality. This applies to the alternating arrangement as well as the uniform one.

## An exact spatial calculation

For an analytic control take \(u_j\) to be constant inside an interval of width \(ma\) about \(ja\) and zero outside, with normalized squared integral. Use even \(m\ge2\). Then \(C_{ij}=(1-|i-j|/m)_+\). Activate \(n\) consecutive sites in pairs, so \(n\) is even. The instantaneous overlap-exponent rate is \(\gamma_1 G\), with the dimensionless geometry factors
\[
G_{\rm uniform}(n)=
\begin{cases}
n^2-\dfrac{n(n^2-1)}{3m}, & n\le m,\\
mn-\dfrac{m^2-1}{3}, & n\ge m ,
\end{cases}
\qquad
G_{\rm alt}(n)=\min(n/m,1).
\]
The first factor follows by summing \(n+2\sum_{d=1}^{n-1}(n-d)(1-d/m)_+\). The alternating version adds \((-1)^d\) inside the sum. For \(n\le m\), the alternating signs have zero total and their alternating prefix sums give \(\sum_{ij}s_i s_j|i-j|=-n\). For \(n\ge m\), the bulk alternating sum of the triangular kernel is zero and the boundary term gives one. Smoothing a rectangular packet by compact convolution preserves the bulk cancellation when the rectangular window covers an integer number of alternating periods. The exact numerical boundary factors above are for the rectangular packet.

The uniform case has a rate proportional to \(n^2\) when the active region is small and to \(mn\) once it spans more than a correlation width. For a one-dimensional front moving at speed \(v\) and reaching approximately \(vt/a\) cells, the integrated exponent crosses from growth proportional to \(T^3\) to growth proportional to \(T^2\), when the continuum estimate for cell count is appropriate. The alternating rate reaches \(\gamma_1\) and stays there. This boundary-limited behavior follows from the physical routing of the source profiles, even though the number of accurate local memories keeps growing.

## Which counts can finish the record

Suppose the auxiliary field is counted in its spatial and temporal cells. A count makes an exact choice only in a cell where one branch amplitude is zero. On the two separate rails, the uniform arrangement has disjoint branch support, so its first count is already an exact label with instantaneous rate \(\gamma_1 G_{\rm uniform}\) in the step limit.

In the alternating arrangement, after at least one pair is active both branches have nonzero intensity in the common interior of each rail. On each branch there are just two exclusive strips across the rails, each of width \(a\). The normalized packet intensity on those strips is \(1/(ma)\), so the direct conclusive rate is \(2\gamma_1/m\), independent of \(n\). If the front is arriving gradually under the common temporal filter, the squared amplitude factors of the first and last occupied cells multiply the two strip intensities. The rate can only decrease. Given either branch, the raw coherent counts on the exclusive cells form a Poisson process, so the chance of an exact count by a deadline is one minus the exponential of minus their integrated rate. Counts in the common interior supply partial evidence and cannot announce a label with zero error at finite count number. A common background in both branches leaves \(D\) unchanged while it can fill the exclusive strips. The direct exact-count formulas assume those strips start in the pointer vacuum.

Using the [illustrative single-cell rate calibration](pointer-matter-excitation.md), take \(\gamma_1\simeq27.6\,\mathrm{s}^{-1}\), \(m=64\), and start one pair every \(200\,\mathrm{ps}\) after the common light delay. Use the same sequence of pair activation times and total display bits in both arrangements. The step-limit results at \(1\,\mu\mathrm{s}\) are

| Arrangement | Overlap exponent \(D\) | Best exact-label probability | Direct exact-count probability |
|---|---:|---:|---:|
| Uniform | \(8.7944\) | \(0.999848\) | \(0.999848\) |
| Alternating | \(2.7514\times10^{-5}\) | \(2.7514\times10^{-5}\) | \(8.6250\times10^{-7}\) |

This illustrative array calculation takes the single-cell number at the calibrated bound for scale. In an actual superconducting detector, the developing normal domain and readout are separately measurable stages. [Natarajan, Tanner and Hadfield, nanowire detection](https://doi.org/10.1088/0953-2048/25/6/063001)

## A control for gain mismatch and an experiment

If each cell's amplitude changes from its target by a relative amount \(|\delta_j|\le\epsilon\), the Gram norm of the error vector is at most \(\epsilon\sqrt{G_{\rm uniform}}\), because every \(C_{ij}\) is nonnegative. Thus for the alternating layout \(\sqrt{G_{\rm actual}}\le\sqrt{G_{\rm alt}}+\epsilon\sqrt{G_{\rm uniform}}\). The analogous inequality holds for the square root of the integrated exponent. For the illustrative timing and geometry, keeping the worst-case amplitude leakage below the predicted alternating contribution requires \(\epsilon\lesssim0.18\%\). This sets a calibration target and also identifies a test control: add a known alternating amplitude bias and track the recovery of the bulk signal.

Prepare a protected reference entangled with the input bit. Record definite-input trials to confirm that every active cell reports the intended bit after decoding its wiring. Use the same timing and per-cell write strength in both arrays. In separate trials vary \(n\), measure the time to the first conclusive count with all no-count trials included, and test coherence after reversing the accessible local records. If the array truly chooses a branch through this auxiliary field, it must follow the measured spatial covariance and the support of the exclusive ports. A rule that chooses the branch solely when a fixed number of local copies exists gives a different prediction. Field coherence and access to joint readout still matter even when each local memory is reliable.

The [reproduction](collective_pointer_amplification_check.py) checks 128 covariance sums, 96 direct spatial and mismatch controls and 72 causal-front controls. These calculations give a collective mechanism and a measurable contrast. The comparison experiment and the physical auxiliary field remain unverified.
