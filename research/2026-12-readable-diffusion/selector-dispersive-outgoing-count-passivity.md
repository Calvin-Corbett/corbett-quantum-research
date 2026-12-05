# Passive clock copies in the dispersive outgoing field

The private-clock disturbance bound extends to the quadratic-dispersion device while keeping its detached guides and coherent feedback registers available to a terminal receiver. With source and pointer scales $h$, bin width $\Delta$, guide mass $M$ and fixed run duration, a copy of the raw terminal position bins has trace-distance cost bounded by
$$
 C_T\min\!\left\{1,\ \frac{h^{-3/2}}{M}+
                  \frac{h+T_*/(Mh)}{\Delta}\right\}.
                                                               \tag{1}
$$
Here $T_*$ is the terminal time. If the copied observable uses the release coordinates transported forward by the known free guide propagators, the term $T_*/(Mh\Delta)$ drops out. At the previously sufficient curvature scaling $M\ge h^{-5/2}$, both bounds give $O_T(h/\Delta)$ for $h\le\Delta\le 1$ in fixed units.

This extends the [private-tag calculation](selector-many-count-private-clock-records.md) for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The first step controls the joint optical state for the specified device. The second controls literal terminal position after free propagation, which changes the count projections even when both states are propagated identically.

## 1. Keep the detached field in the comparison

Use the [finite-resolution pointer](selector-finite-resolution-exit-pointer.md) and [stored-word feedback](selector-stored-exit-clock-feedback.md) with matched source, release and initial pointer widths $\epsilon=\sigma=h$. Keep the aperture gap, pulse lengths and pointer mass as in the stored-word scaling, so the active spatial aperture has length $O(h)$, the free pointer output width is $O(h)$, and all guides have finished writing by $T_*$. Use the common scheduled coherent gates in the two evolutions, including any source pauses. After its last coupling, guide $j$ decouples from the live field and from the controller. Later controls act on the saved words rather than on the detached guide. Calibrate its private pointer to report its absolute retarded coordinate $q$, for example by centering the inserted pointer state at the known slot offset. This changes no spatial derivative. Keep the raw $q$ factors private. Keep the optical release guides, emitter, accessible feedback registers and input reference. The receiver preserves the total number in the detached optical field.

Compare the physical evolution with an evolution that has zero spatial curvature up to each guide's last coupling, and the **same** curvature as the physical guide thereafter. For a guide archived at time $a_j$, its terminal free propagator in retarded coordinates is
$$
 U_j=\exp[-i(T_*-a_j)P^2/(2M)],\qquad P=-i\partial_r .
$$
After a guide is archived its free propagator commutes with every subsequent gate and source term. It acts trivially on the private tags and accessible registers, and can be moved to the terminal time. Equivalently the terminal comparison vector is $U_A\Psi_{\rm ch}$, where $\Psi_{\rm ch}$ is the fully chiral terminal vector and $U_A$ is the second quantization of the direct sum of the $U_j$ over guide components. Any common post-write evolution acting solely on private tags also factors at the terminal time and drops out of the accessible state. The classical registers need no readout in this comparison.

The generators of the two evolutions differ by $d\Gamma(P^2_{\rm active})/(2M)$. The chiral reference has active labels in a spatial window of length $O(h)$. The one-annihilation pull-through estimate bounds its active second spatial derivative in $L^2$ by $C_T\sqrt h\,h^{-2}$, and the two-annihilation estimate bounds the mixed first derivatives by $C_Th\,h^{-2}$. The smooth spatial mask of the word writer equals one on the chiral release support. Its word and control operations there are independent of the spatial variables, so the estimates persist during writing and subsequent control pulses. The archived part commutes with active annihilators and has no effect on these norms. These are the one- and two-particle moment estimates from the [quadratic-guide construction](selector-compact-dispersive-exit-feedback.md#3-dispersion-depends-on-the-field-still-in-use), including the spatial derivatives of the pointer translation from the finite-resolution pointer calculation.

Using Duhamel with the common coherent gate schedule now gives the full-field vector estimate
$$
 \|\Psi_M-U_A\Psi_{\rm ch}\|
        \le C_T M^{-1}h^{-3/2}.                               \tag{2}
$$
One may apply it in the interaction picture of the common archived propagators, with the domain estimate supplied by the active momentum moment. The bound is uniform in input references and measurable feedback policies with the stated coefficient bounds. This argument uses the actual common optical dilation. The existing classical–quantum instrument comparison reads out and discards those guides.

If $\mathcal D$ is any count pinching, the disturbance $d(\rho,\mathcal D\rho)$, with $d$ the half trace norm, changes by at most $2d(\rho,\rho')$ when the input state changes to $\rho'$. Trace out the private systems and any residual live guide, and restrict to number sectors of the detached field when evaluating future tests. Consequently (2) costs at most $C_T M^{-1}h^{-3/2}$ in the desired disturbance. For the transported release-coordinate copy, the projections are $U_AP_bU_A^\dagger$, with $P_b$ the original release bin-count projections. In the comparison vector its disturbance equals that on $\Psi_{\rm ch}$. The linear $O_T(h/\Delta)$ bound follows from the private-tag result.

## 2. Bound a copy of the raw terminal positions

For the raw position copy use the fixed grid of width $\Delta$ in the terminal retarded coordinates. At fixed private coordinates $\mathbf q$ let $v_{\mathbf q}$ be the unnormalized $n$-particle comparison vector after the free motion $U_A$. The count pattern predicted by binning $\mathbf q$ selects a projection $P(\mathbf q)$. As in the private-tag estimate, the half trace norm of the difference caused by pinching $|v_{\mathbf q}\rangle\langle v_{\mathbf q}|$ is bounded by $2\|v_{\mathbf q}\|\|(1-P(\mathbf q))v_{\mathbf q}\|$. The number sector is represented on the labeled space with the jointly exchange-symmetric optical and pointer wavefunction and measure $d^n\mathbf r/n!$. The count projection and the sum of the individual error bounds respect exchange symmetry.

The complete-history expansion supplies a localized derivative envelope before the free propagation. For $m=0,1,2$, any real label $r_i$ and all fixed absolute tags, channels $\mathbf a$ and slots $\mathbf j$, one has
$$
 \|\partial_{r_i}^m\Psi_{{\rm ch},n}(\mathbf r,\mathbf q,\mathbf j,\mathbf a)\|
 \le C_T B^n h^{-m}
     \prod_k 1_{\{r_k\in I\cap J_{j_k}\}}
         h^{-1/2}\exp[-(q_k-r_k)^2/(C h^2)] .                 \tag{3}
$$
The interval $I=[-h,T]$ contains all chiral emission labels, and $J_j$ is the width-$3h$ aperture of guide $j$. To see (3), hold the release indices and private tags fixed. All chronological control gates are then fixed at their release times and may depend measurably on the tags and past outcomes. In the unordered-label expansion, differentiate the real source factor $g_h(v-r_i)$ at the corresponding insertion time $v$. Its integrated absolute derivatives through order two cost $O(h^{-m})$. The one-variable release weight and translated Gaussian have the same derivative scaling. Derivatives of a chirped pointer Gaussian introduce only polynomials in $(q_i-r_i)/h$, absorbed by enlarging the Gaussian in (3). Virtual pair factors and chronological integration domains are independent of the differentiated real coordinate. That absolute series is bounded as in the [complete-history expansion](selector-chiral-sharp-feedback-rate.md). On their reference support the spatially masked word gates are functions of the tags, channels and slots. Aliased or out-of-range tags can control arbitrary bounded policies without changing (3). Thus no rarity estimate for failed word writes is needed for the optical disturbance result.

For guide $j$ write $s_j=T_*-a_j$. With $R_i$ the multiplication operator by the $i$th position, the exact free identity is
$$
 U_j^\dagger(R_i-q_i)^2 U_j=(R_i-q_i+s_jP_i/M)^2 .
                                                               \tag{4}
$$
The cross term is $(s_j/M)(2(R_i-q_i)P_i-i)$. The operator on the right has two spatial derivatives at most. The identity is consistent with the established free-packet spreading law, including position-momentum covariance. [Robinett, Doncheski and Bassett](https://arxiv.org/abs/quant-ph/0502097).

Let $A(q)=\int_I\nu_{C h}(q-r)\,dr$, where $\nu_{C h}$ is a normalized Gaussian with a sufficiently enlarged constant times $h$ as its standard deviation, and let $\Sigma=h+T_*/(Mh)$. Sum the squares of (3) over slots and channels. Their summation costs at most a constant per real particle, because the aperture supports have uniformly bounded overlap. Apply (3) to the three terms in (4), absorbing powers of $(R_i-q_i)/h$ into the enlarged envelope. This gives
$$
 \|v_{\mathbf q}\|\le C_T B^n
         \left(\frac{\prod_k A(q_k)}{n!}\right)^{1/2},\qquad
 \|(R_i-q_i)^2v_{\mathbf q}\|\le C_T B^n\Sigma^2
         \left(\frac{\prod_k A(q_k)}{n!}\right)^{1/2}.         \tag{5}
$$
The potentially different free times $s_j$ are each at most $T_*$. The reference vector can retain slots in coherent superposition and the bounds still sum over orthogonal slot components.

If a count pattern differs from $P(\mathbf q)$, at least one optical position must have crossed a bin boundary relative to its private tag. Let $d_\Delta(q_i)$ be the distance from that tag to the closest boundary. For each $i$ the norm on such a mismatch is bounded by the smaller of the two bounds obtained from $\|v_{\mathbf q}\|$ and $d_\Delta(q_i)^{-2}\|(R_i-q_i)^2v_{\mathbf q}\|$. Use the first bound on the boundaries themselves. Summing over $i$, multiplying by $\|v_{\mathbf q}\|$ and integrating over the private tags reduces the pinching estimate to a finite exponential series times
$$
 \int_{\mathbb R} A(q)\min(1,\Sigma^2/d_\Delta(q)^2)\,dq
      \le C_T\min(1,\Sigma/\Delta),\qquad 0<\Delta\le1.      \tag{6}
$$
Indeed $\int A=|I|$. On a fixed enlargement of $I$, $A\le1$ and each grid cell integrates the truncated inverse-square tail to at most $4\Sigma$. The Gaussian mass of $A$ outside this enlargement is $O_T(h)$, which is bounded by $C_T\Sigma/\Delta$ in the stated range. For the sum over $n$ the remaining factors are bounded by $C_T B^{2n} n|I|^{n-1}/n!$. Equations (2) and (6) give (1).

In fixed units a sufficient regime for the raw-position disturbance to go to zero is $h/\Delta\to0$, $Mh^{3/2}\to\infty$ and $Mh\Delta\to\infty$. With the transported release observable the last condition is unnecessary. These are sufficient scalings for the stated apparatus. A [scalar-source lower bound](selector-dispersive-raw-bin-lower-bound.md) establishes when the spreading term is necessary for finer grids in the controlled curvature regime. The estimate compares optical tests of terminal output. Extending it to copying a trajectory-dependent first-passage observable would require a quantum instrument for that observable.

## 3. Numerical check of the propagation step

For a packet formed from an aperture bump on $|r|<1.5h$, a fixed Gaussian tag $q=0.35h$ and phase $e^{2ir/h}$, I propagated it by a Fourier multiplier for time $0.8$. I independently evaluated the right side of (4) by spatial multiplication and Fourier derivatives. With $h=0.04$ and $M=80,160,640,2560$, the fourth-moment lengths $\langle (R-q)^4\rangle^{1/4}$ were $0.692992,0.344235,0.086247,0.029980$. With $M=h^{-5/2}$ and $h=0.08,0.04,0.02,0.01$, these lengths divided by $h$ were $0.80625,0.69442,0.64629,0.63591$. On the finer grids the two calculations of $\|(R-q)^2v\|$ agreed within $4.5\times10^{-11}$, and inverse propagation returned the initial packet within $7.1\times10^{-16}$ in norm. Widening the domain and refining the grid changed the reported lengths by less than $6.1\times10^{-9}$. This check isolates the free-guide estimate used to handle raw terminal positions.
