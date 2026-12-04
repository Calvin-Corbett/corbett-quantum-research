# A guide-mass lower bound for raw terminal clock bins

A scalar source already makes the spreading term in the [dispersive passivity bound](selector-dispersive-outgoing-count-passivity.md) necessary. Let $h$ be the release and pointer scale, $M$ the guide mass, and $\Delta$ the width of the raw terminal position bins. In fixed units, suppose
$$
 h\ll\Delta\ll\sqrt h,\qquad Mh^{3/2}\longrightarrow\infty.
$$
For this source the disturbance of an ideal copy of the raw terminal bin counts tends to zero exactly when $Mh\Delta\to\infty$. In the far-field part of this regime, where $Mh^2\to0$, its order is $\min(1,1/(Mh\Delta))$. The witness acts on the outgoing guides and preserves photon number.

This answers part of the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). It concerns the actual terminal position observable, measured after the guides have been allowed a fixed time of free propagation. For the transported release-coordinate observable, the prior upper bound gives passivity as soon as $Mh^{3/2}\to\infty$ in this grid range.

## 1. The one-photon block of a scalar source

Use the matched-scale quadratic apparatus with one optical channel and constant scalar drive $b>0$ on $[0,T]$. Use the translated compact transfer apertures of the [dispersive lead construction](selector-compact-dispersive-exit-feedback.md) and the Gaussian pointers of initial position variance $h^2$. The source does not respond to the record. A stored word may be written on the pointer coordinate as in the upper bound. Trace out the pointers and the words in the receiving test. Take the terminal time $T_*$ late enough that all interior guides considered below spend at least $s_0>0$ propagating freely after their last coupling, with $s_0$ independent of $h$. For example, hold the output for one fixed time unit after all writes have finished.

In the joint reference of the upper bound, each guide is chiral until its last coupling and thereafter has the physical free propagator. Before guide-specific free propagation, the scalar creation and absorption terms displace the vacuum into a coherent state. The transfer and per-particle pointer dynamics preserve number and act by one-particle unitaries. The standard coherent-state one-photon component is $e^{-\mu_h/2}$ times the one-particle displacement vector of squared norm $\mu_h$. In this reference $\mu_h=b^2T+O(h)$. In fact the chiral scalar amplitude is constant with modulus $b$ for retarded label $r\in[0,T-h]$, bounded at the ends, and apportioned by release weights whose squared sum is one. [Glauber](https://doi.org/10.1103/PhysRev.131.2766).

Write $r_j$ for the upper edge of the capture aperture of guide $j$, with successive $r_j$ spaced by $h$. In any fixed closed subinterval of $(0,T)$ away from the endpoints, the slots have identical scaled release weight $W(x)\ge0$ at $x=(r-r_j)/h$. Its support lies in $[-3,0]$. The translated transfer angle gives
$$
 W(x)=\sin\vartheta(x)\prod_{k\ge1}\cos\vartheta(x+k),
$$
where only finitely many factors differ from one. A nonzero portion of each capture window is collected, so $\|W\|_2>0$. Hence the unconditional weight of the global one-photon sector with that photon in guide $j$ is
$$
 p_j=e^{-\mu_h} b^2 h\|W\|_2^2 .
                                                               \tag{1}
$$
In the scaled release coordinates the normalized optical density in this block is
$$
 K_0(x,x')=\frac{W(x)W(x')}{\|W\|_2^2}\,
                         e^{-(x-x')^2/8}.                    \tag{2}
$$
The Gaussian factor is the overlap of the two translated private pointer states. Their common pointer free evolution leaves the overlap unchanged. If a word is written, its chiral spatial mask equals one throughout the support of $W$. At a fixed pointer coordinate it applies the same word-unitary to both spatial arguments. Tracing the private coordinate and the word therefore gives (2) again. Equation (1) is likewise preserved by the word gate, which preserves the number in each guide.

## 2. Interference across a bin boundary

For guide $j$ let $s_j\ge s_0$ be its free propagation time after its last coupling, and define
$$
 \theta_j=\frac{s_j}{M h^2},\qquad
 \ell_j=h\theta_j=\frac{s_j}{M h},\qquad \ell_0=\frac{s_0}{Mh}.
$$
In the scaled terminal coordinate $k=(r-r_j)/\ell_j$, the free kernel splits into Fourier transformation and multiplication by quadratic phases. The outgoing phase depending only on $k$ commutes with position-bin projections and can be included in the receiver's tested modes. After removing it from the formula, the normalized density kernel is
$$
 K_{\theta_j}(k,k')=\frac1{2\pi}\int dx\,dx'\,K_0(x,x')
 e^{i(x^2-x'^2)/(2\theta_j)-ikx+ik'x'}.                        \tag{3}
$$
This is the exact finite-time Fresnel formula. The interior quadratic phase is the same free-flight correction used in time-of-flight analysis. [Gerbier et al.](https://arxiv.org/abs/0808.2212).

Put $c_0=(2\pi)^{-1}\int K_0(x,x')\,dx\,dx'>0$. For $\theta_j\ge16$ and $|k|,|k'|\le1/12$, the absolute phase inside (3) is at most $6/12+9/32<\pi/3$, since both $x,x'$ lie in $[-3,0]$. As $K_0$ is nonnegative, throughout this square
$$
 \operatorname{Re}K_{\theta_j}(k,k')\ge c_0/2.               \tag{4}
$$
No large-time approximation to the kernel is needed for this bound.

Take a raw bin boundary $B$ within distance $\frac1{24}\min(\ell_0,\Delta)$ of the aperture edge $r_j$. Its scaled position is $k_B=(B-r_j)/\ell_j$, with $|k_B|\le1/24$. On each side of $k_B$ choose the normalized constant mode on the interval of length $\eta=1/24$, and include the outgoing quadratic phase in both modes. Write $\phi_-$, $\phi_+$ for these modes in the original terminal coordinate, including the unitary rescaling. Between the two modes the real matrix element of the normalized state is at least $\eta c_0/2$ by (4). A raw bin copy erases the entire matrix element because the two supports lie on opposite sides of $B$. This remains true if either support meets more than one bin on its own side. The local witness
$$
 A_j=|\phi_+\rangle\langle\phi_-|+|\phi_-\rangle\langle\phi_+|
$$
has norm one. Use it only in the global one-photon block of guide $j$.

For any grid origin, the number of boundaries in a fixed interior part of the source interval is bounded below by $c_T/\Delta$ when $\Delta$ is sufficiently small. Around each boundary the selected guide aperture edges fill an interval of length $\frac1{12}\min(\ell_0,\Delta)$. These intervals are disjoint. If $h$ is at most a sufficiently small constant times $\min(\ell_0,\Delta)$, the lattice of $r_j$ gives
$$
 h\,\#\{j\ {\rm selected}\}\ \ge\ c_T\min(1,\ell_0/\Delta).
$$
The witnesses $A_j$ are on orthogonal guide blocks. Their direct sum still has norm at most one, and half the identity plus half this sum is a valid two-outcome effect. Its probability difference between the copied and uncopied reference states is at least the sum of $p_j\eta c_0/2$ over the selected guides. Thus the reference disturbance obeys
$$
 D_{\rm ref}\ \ge\ c_T\min(1,\ell_0/\Delta).
                                                               \tag{5}
$$
Each guide need carry only probability of order $h$. The nonzero total lower bound comes from combining the tests over all selected guides. The bound is uniform in the position of the bin grid.

## 3. Sharpness for the physical dispersion model

The [common-propagation vector estimate](selector-dispersive-outgoing-count-passivity.md#1-keep-the-detached-field-in-the-comparison) compares the physical output with this reference at trace-distance cost at most $C_T/(Mh^{3/2})$. Tracing the registers, or applying the raw count pinching, is contractive. Consequently, under the conditions of (5), the physical disturbance obeys
$$
 D_M \ \ge\ c_T\min(1,1/(Mh\Delta))-C_T/(Mh^{3/2}) .          \tag{6}
$$
Compare this with the upper bound
$$
 D_M \ \le\ C_T\min\left(1,\frac1{Mh^{3/2}}+
                        \frac{h+T_*/(Mh)}{\Delta}\right).
                                                               \tag{7}
$$

To see the sharp regime, take $h/\Delta\to0$, $\Delta/\sqrt h\to0$ and $Mh^{3/2}\to\infty$. If $Mh^2\to0$ too, then $\ell_0/h\to\infty$, so the guide-count and phase conditions in (5) hold. When the lower bound is unsaturated, the physical comparison error divided by $1/(Mh\Delta)$ is of order $\Delta/\sqrt h$. When saturated, the comparison error itself tends to zero. In (7), $h/\Delta$ is smaller than $1/(Mh\Delta)$ whenever the latter is unsaturated, because $Mh^2\to0$. These comparisons give the stated order. For example, $\Delta=h^{3/4}$ and $M=a h^{-7/4}$ with fixed $a>0$ give a nonvanishing raw-bin disturbance, while the transported-release upper bound tends to zero.

The criterion $Mh\Delta\to\infty$ for raw passivity in this range holds without assuming $Mh^2\to0$ along the whole sequence. Sufficiency follows directly from (7). If $Mh\Delta$ fails to diverge, it has a bounded subsequence. Along that subsequence $Mh^2=(Mh\Delta)(h/\Delta)\to0$, so the lower bound applies and stays positive. The example uses a fixed delay after writing, Gaussian private tags and access to arbitrary number-preserving terminal optical tests. It leaves open lower bounds outside the controlled active-curvature regime and for receivers with restricted interference range.

A [compact positive lens](selector-compact-terminal-clock-lens.md) subsequently gives passivity at the same mass and bin scales by changing the post-write guide dynamics.

## 4. Numerical checks

I evaluated (3) with a smooth bump transfer angle and the translated aperture weights. For this shape $c_0=0.20546640$, so the analytic strip witness floor $\eta c_0/2$ is $0.00428055$ per normalized selected guide. The minima over 61 sampled boundaries in $[-1/24,1/24]$ were $0.00854026$, $0.00854617$ and $0.00854833$ for $\theta_j=16,32,64$. Direct integration over the two Fourier intervals and the separate integral with the explicit Fourier transforms of the constant modes agreed within $9\times10^{-18}$ at the checked boundary. Doubling the release-coordinate quadrature resolution changed the reported witness values by less than $10^{-9}$.

I separately counted the selected aperture edges with $h=2^{-20}$, $\Delta=2^{-10}$ and grid offset $\Delta/7$. At $\ell_0/\Delta=1/8,1/4,1/2,1,2$, the selected fractions in the interior were $0.010742$, $0.020508$, $0.041992$, $0.083008$ and $0.083008$. The geometric window fraction is $\min(1,\ell_0/\Delta)/12$. The computation checks the local optical signal and the accumulation over guide slots.
