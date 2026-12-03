# The control-action threshold for a moving selector detector

A moving detector with radius $R_L$ at packet age $L$ needs total coupling action of order at least $\sqrt{L/R_L}$ for any fixed improvement over an input-independent mark. A single carried excitation achieves that order for label readout and for full quantum readout to any fixed tolerance. The full readout construction can use one visit per velocity bin.

Use the [moving detector model](selector-moving-detector-readout.md) with either nearest-neighbor lattice hopping or free Schrödinger evolution on the line, a known normalized seed, $R_L=L^\alpha$ for $1/2<\alpha<1$, and observation time $\gamma L$ with fixed $\gamma$. The local controls preserve excitation number and may select a finite-rank mode inside the detector. The total supported interaction action is the time integral of its operator norm. For feedback the bound $A_L$ holds along each history. As in the previous constructions, the control model has no independent peak cap. The upper bounds below use one charged slot that moves with the detector.

[Peak-limited sweeps](selector-peak-limited-sweep.md) give a finite-duration pulse construction and quantify the effect of residence time when the control also has a peak cap.

## A lower bound for arbitrary classical feedback

First approximate the fixed seed in norm by a normalized seed $v$ whose smooth momentum amplitude is supported in finitely many intervals away from the zeros of $E''(k)$, where $E(k)=2g\cos k$ for the lattice and $E(k)=k^2/(2m)$ for the spatial line. For any observation position $x$ the oscillatory phase is $kx-\tau E(k)$ at age $\tau\ge L$. The [second-derivative oscillatory-integral bound](https://www.math.ucla.edu/~tao/247b.1.07w/notes8.pdf) gives, uniformly in $x$,
$$
|\langle x|U_0(\tau)v\rangle|\le C_v\tau^{-1/2}.
$$
The linear $kx$ term leaves the second derivative unchanged. Summing over the lattice region or integrating over the spatial interval gives overlap in norm with this freely evolving input at most
$$
\eta_L\le C_v\sqrt{(1+R_L)/L}.
$$
This holds simultaneously for all detector paths and branch times. The preliminary approximation avoids relying on a uniform site-packet bound at the velocity extrema.

In the arrival interaction picture compress each controlled generator to leave the single mode $U_0(L)v$ alone, using the same apparatus generator on that mode as on vacuum. The norm of the generator change is at most a constant times $\eta_L$ times its local action density, by the [untouched-mode comparison](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories). The purified overlap estimate for arbitrary classical feedback applies without a count of the histories. In particular the real marked channel on this approximate code is within $O(\sqrt{\eta_L A_L})$ in diamond norm of the compressed marked channel. This statement includes reference inputs. For a prescribed path one can also use the direct Duhamel bound $O(\eta_L A_L)$.

The compressed protocol returns the freely evolved code and marks it independently of the input. The replacement of the known seed by $v$ changes full instrument distances or label probabilities by at most a constant times the seed norm error. Take the large-age limit at fixed approximation, then take the seed norm error to zero. If $A_L=o(\sqrt{L/R_L})$, the limiting equal-prior label error is at least $1/2$, and the limiting full half-diamond error is at least $\mathcal F(1)=1/\sqrt2$ by the [static exterior optimum](selector-ballistic-instrument.md#the-exact-static-optimization). An independent fair mark attains both values with zero action. Equivalently, any fixed improvement requires $\Omega(\sqrt{L/R_L})$ action. The constants for a fixed improvement can depend on the seed and the target error.

## Coherent capture at the threshold scale

For a prescribed sweep take finitely many compact regular velocity windows inside the swept interval. Use the localized bins of the [moving-pulse construction](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses). Write $a_j$ for the known nonnegative input amplitude of normalized bin $j$ in encounter order, choosing the phase of each bin. By further trimming fixed neighborhoods if needed, their weights $a_j^2$ are between fixed multiples of $h_L\asymp R_L/L$. There are $n=O(L/R_L)$ bins. The windows can capture all but an arbitrarily small fixed fraction of the accessible weight.

On the occupied input, capture the first $j-1$ visited bin components in a single charged slot, with amplitude $s_{j-1}=(\sum_{i<j}a_i^2)^{1/2}$. When bin $j$ arrives, rotate its occupied state against the charged slot, sending $(a_j,s_{j-1})$ to $(0,(a_j^2+s_{j-1}^2)^{1/2})$. The rotation angle is $\theta_j=\arctan(a_j/s_{j-1})$ for nonempty slot and $\pi/2$ for the first bin. There is no change to the total vacuum. The comparable bin weights give $\theta_j\le C/\sqrt j$, so
$$
\sum_{j=1}^n\theta_j=O(\sqrt n)=O(\sqrt{L/R_L}) .
$$
Measuring occupation of the slot reads the captured weight with zero vacuum false-positive probability. This gives the [swept-band label optimum](selector-moving-detector-readout.md#moving-region-and-the-accessible-mass) to any fixed tolerance at the threshold action scale.

For each rotation the local gauge pulse costs its generator angle plus a term bounded by a constant times the pulse duration. For the spatial line, each truncated bath mode is smooth and compactly supported, so the gauge correction involving the free kinetic operator is bounded for each pulse. Choose the pulse durations short enough that their total correction is bounded and they fit inside the moving region. The finite-rank gate approximation error is bounded by a constant times its angle times the bin localization error. Even summing the unweighted localization errors over all bins tends to zero by the previous moving-mode estimate.

## Full marked readout in a single sweep

Choose a prefix of regular bins with fixed small total weight $\delta$ up to the vanishing bin granularity. Capture it into the charged slot as above. This leaves a stored amplitude $s=\sqrt\delta$ on the occupied branch and an empty slot on vacuum. In each later bin, the stored amplitude allows a small rotation to change the neutral meter component of the outgoing bath excitation.

In detail, let $\phi_V$ be the meter state on vacuum and $\phi_I$ the target meter state for a visited occupied component, both unit vectors. The two sequential rotations for bin $j$ first gather the input amplitudes $a_j|b_j,\phi_V\rangle+s|\mathrm{vac},S\rangle$ into the charged state $|\mathrm{vac},S\rangle$. They then emit $a_j|b_j,\phi_I\rangle$ and leave the stored amplitude equal to $s$. Both rotations have angle $\arctan(a_j/s)$ and fix the total vacuum. These gates also fix the bath modes that have already left the detector. Thus the action of the later bins is bounded by $2\sum_j a_j/\sqrt\delta\le 2\sqrt{n/\delta}$.

The collected prefix is retained in the apparatus. Compared with the ideal occupied controlled-meter output, the difference of the two dilated outputs has norm at most $\sqrt{2\delta}$, from the missing bath component and its orthogonal charged replacement. Vacuum is unchanged, so the same norm bound on the two-dimensional input isometry gives a full half-diamond error increase of at most $\sqrt{2\delta}$ after measuring the meter and discarding the slot. This retains the reference behavior. The lossless [static optimal meter dilation](selector-ballistic-instrument.md#achieving-the-static-comparison-while-the-bath-moves) can be used for $\phi_V,\phi_I$. Together with trimming, the construction reaches the static swept-band error to any fixed tolerance with $O(\sqrt{L/R_L})$ action, where the coefficient can depend on that tolerance.

If the selected band is visited again in reverse order, an alternative is to capture it all, rotate the neutral meter conditional on slot occupation, then release by reversing the capture gates on the second visit to each mode. The idealized mode operation restores the entire captured bath component. For a fixed set of regular windows its action is twice the capture action up to the constant meter rotation.

## Applying the same action bound to sweep mixtures

The reserve construction also implements the bin outputs of the [band-speed sweep mixture](selector-sharp-band-speed-rate.md#a-matching-mixture-of-sweep-lengths). In general, for a prescribed sequence of localized bins let $a_j$ be the input amplitude and let $w_j$ be the intended vector of outgoing neutral meter amplitudes on bin $j$. The single charged slot in the original plan has squared amplitude after bin $j$ equal to
$$
s_j^2=\sum_{i\le j}(a_i^2-\|w_i\|^2)\ge0 .
$$
On an initial prefix, capture all incoming amplitudes instead of emitting the planned prefix. Choose a prefix whose intended emitted weight is $\delta$ up to bin granularity. For the remaining bins the actual slot has squared amplitude $s_j^2+\delta$ after bin $j$. First gather the incoming amplitude in the slot, then emit $w_j$. The two angles are at most $a_j/\sqrt\delta$ and $\|w_j\|/\sqrt\delta$, respectively, since the slot retains at least the reserve before and after the bin. The sum of these angle bounds is at most $2\sqrt{n/\delta}$ by the norm bounds on the input and output vectors. Only the prefix output and the final slot amplitude differ from the intended dilation, again by at most $\sqrt{2\delta}$ in norm.

The finite sweep mixtures have bounded bin coefficients at fixed $\Gamma$ and on fixed regular windows. Their prefix weight can be chosen to approach any sufficiently small positive $\delta$ as the bins shrink. Applying this construction separately to the prescribed paths gives the same full marked asymptotic upper bounds if $A_L/\sqrt{L/R_L}\to\infty$ at each fixed deadline ratio. For a fixed target tolerance a sufficiently large fixed multiple of $\sqrt{L/R_L}$ suffices. The argument gives a threshold for nontrivial readout and a tolerance-dependent upper bound. [The single-pass accuracy law](selector-one-pass-action-accuracy.md) gives an inverse-square penalty in the action multiple with a reserve that returns the entire excitation. A matching fixed-budget lower bound for the unrestricted moving detector remains open.

Standalone checks verified the gather and relay rotations on up to 4,096 bins, with norm residuals below $3\times10^{-16}$. A separate Fourier check tracked the maximum detector mass of a momentum-trimmed packet through ages up to 16,384. Its mass divided by $R_L/L$ remained bounded on the tested grid.
