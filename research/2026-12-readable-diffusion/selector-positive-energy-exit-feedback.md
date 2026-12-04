# A positive-energy lead with an exact-label exit detector

The sharp chiral feedback limit can be realized with a field whose energy is bounded below. A detector uses overlapping smooth apertures and releases each count with its original retarded label. The smooth apertures keep the remaining field within the chosen energy band up to a quantified error. They work with repeated emissions, noncommuting emitter couplings, and arbitrary measurable feedback on the reported label.

This gives a band-restricted version of the [sharp chiral feedback limit](selector-chiral-sharp-feedback-rate.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Earlier constructions treated [one-excitation crossing times](selector-outgoing-crossing-clock.md) or successive smooth emission packets with [calibrated count feedback](selector-delayed-count-feedback.md). Here the source couples continuously to the same lead and the detector stores the actual coordinate from which the time label is obtained. Band projection introduces spatial tails, consistent with the localization restriction for positive energy. [Hegerfeldt](https://arxiv.org/abs/quant-ph/9806036).

## 1. Smooth apertures and the energy band

Keep the one-way vacuum source, smooth profile $f_t(r)=\epsilon^{-1}g((t-r)/\epsilon)$, fixed duration $T$, bounded emitter coefficients and at most $s$ prescribed system-only control times of the sharp-rate construction. At a count, its quantum instrument and new controls can depend measurably on the exact label and the past history. Set the near edge of the detector to $x=\delta\ge\epsilon$. Use detector releases $t_j=jh$ and $r_j=t_j-\delta$, with the final release at or after $T+\delta+2h$. The observer is allowed the detector's classical archive and the terminal emitter with an arbitrary retained reference.

Choose a smooth angle $\theta_j(r)$ supported in $(r_j-3h,r_j)$, equal to $\pi/2$ on $[r_j-2h,r_j-h]$, and obtained by translating and rescaling one fixed profile. Put $\alpha_j=\cos\theta_j$, $\beta_j=\sin\theta_j$. In the unrestricted comparison lead the extraction is the one-particle isometry $f\mapsto(\alpha_j f,\beta_j f)$ into live and detector ports, lifted by bosonic second quantization. In the detector port measure the configuration of the extracted photons. The coordinate $r$ is measured without rounding and the count-triggered instrument uses that coordinate. Within one release apply multiple updates in their order of $r$, and fix the order of any prescribed gate at an equal laboratory time. The port samples laboratory positions $x\in[\delta,\delta+3h]$ at release. A completed register can be copied without disturbing future tests when its use by the official controller is held fixed.

Let $P_K$ restrict the one-particle laboratory detuning momentum to $k\ge -K/2$ and put $Q_K=I-P_K$. These projections are transported into retarded coordinates, which reverse the momentum sign. The physical laboratory dispersion on the live band is $K+k\ge K/2$. Use the carrier phase in the source drive to produce the rotating-frame smearing $P_Kf_t$. At fixed $\epsilon,K$ the linear field generator is bounded in norm by a constant times $(N+1)^{1/2}$ on the corresponding number domain. The free field dominates $(K/2)N$, so the physical source Hamiltonian is bounded below between detector and system gates. There is no upper bound on occupation number.

The physical extraction gate on the band is the second quantization of
$$
 V_{K,j}f=(P_K\alpha_j f,\ \beta_j f,\ Q_K\alpha_j f),\qquad f\in P_K L^2 .
\tag{1}
$$
The three ports are the surviving band, the observed detector and an auxiliary loss port. The norm squares sum to $\|f\|^2$. On band input the last term is $Q_K(\alpha_j-1)f$, so both extracted and rejected components are determined by the aperture, with band projection as indicated. The loss port can be traced out or flagged and needs no negative-energy propagation. Its Hilbert space is a detector auxiliary space even though its coordinates are conveniently identified with $Q_KL^2$. The isometry can be extended to a passive unitary on enlarged ports prepared in vacuum. The protocol uses stroboscopic detector instruments. A strictly compact Hamiltonian implementation of the band-projected aperture is a different requirement. [Related finite-mode bosonic dilations by Caruso et al.](https://arxiv.org/abs/1009.1108).

## 2. An exact tag with a bounded release delay

In the unrestricted lead a photon labeled $r$ has amplitude
$$
 w_j(r)=\beta_j(r)\prod_{\ell<j}\alpha_\ell(r)
$$
to be released at step $j$. This is nonzero only when $t_j\ge r+\delta$. There is a plateau gate for each $r\in[-\epsilon,T]$ by $t_j\le r+\delta+2h$. It follows by telescoping that $\sum_j|w_j(r)|^2=1$, with release delay in $[\delta,\delta+2h]$. The randomness concerns when the detector makes the exact $r$ available.

These weights also apply in the interacting histories. A contracted photon is created and annihilated while inside its source window, before any aperture can act on its coordinate. Each surviving photon picks up the scalar factors from successive apertures until extraction. Thus the complete-record expansion of the sharp-rate construction applies at fixed real labels and release indices with a common prefactor $\prod_i w_{j_i}(r_i)$. Give the point-source comparison the same auxiliary index weights conditional on the exact labels, while applying its official feedback immediately at $r_i$. The windows $[r_i,r_i+\delta+2h]$ now control the order comparison. When all real and contracted labels are separated by more than $\delta+2h$ and their windows avoid the prescribed gates and endpoints, both products have the same operator order. Possible reordering between nearby detector releases is included in the overlapping-window set. The volume bounds and sums over contraction orders are the same with $\delta+2h$ as the window length. The squared prefactors sum to one over the release indices. Consequently the unrestricted aperture instrument has joint output error at most $C_T\min\{1,(s+1)(\delta+2h)\}$ relative to the point-source instrument. This comparison reports the same exact labels in both experiments and imposes no continuity condition on the feedback function.

## 3. The live field stays smooth under the reads

Purify the detector's discrete outcomes and the feedback. Denote the unrestricted state by $\Psi_t$ and let $F_a(t,r)=a_{a,\mathrm{live}}(r)\Psi_t$. The integral formula for this kernel has a simple aperture factor,
$$
 F_a(t,r)=
 \left(\prod_{t_j\le t}\alpha_j(r)\right)
 \int_0^{\min(t,T)}
 f_v(r)\,U(t,v)L_{a,\gamma(v)}\Psi_v\,dv .
\tag{2}
$$
$U(t,v)$ includes all intervening lossless beam splittings and feedback isometries of the unrestricted model. To obtain (2), commute the live annihilator through a source interval using the field commutator. At a split it pulls through with factor $\alpha_j(r)$, and at a feedback instrument it commutes because the measured ports and the control archive are outside the live field. For a nonzero source contribution at time $v$, any earlier split has $\alpha_j(r)=1$: source support requires $r\ge v-\epsilon$ while that split's aperture is strictly below $t_j-\delta$. One may therefore put the whole product outside the integral. The kernel statement follows first for smeared annihilators. The fixed-parameter creation and annihilation estimates, together with isometric detector gates, justify commuting and then taking weak kernels on evolved vacuum inputs.

At each $r$ at most three aperture profiles are nonconstant. The product in (2) and its $m$th derivative are bounded by $C_m h^{-m}$ for $m\ge1$. Its derivatives are controlled independently of how many gates have run. The integrated source profiles obey $\int|\partial_r^m f_v(r)|dv\le\epsilon^{-m}\|g^{(m)}\|_1$. The live-field kernel is supported between the last fully collected label and $\min(t,T)$, a span of length at most $\delta+2h$, including the initial vacuum period. Indeed, at $t_j$ every label from the start of the source up to $r_j-h$ has already passed a plateau. Between consecutive gates the right endpoint advances by at most $h$. Consequently
$$
 \sum_a\|F_a(t,\cdot)\|_{L^2}^2\le C(\delta+2h),\qquad
 \|\partial_r^m F_a(t,\cdot)\|_{L^2}
 \le C_m\sqrt{\delta+2h}\,(\epsilon^{-m}+h^{-m}) .
\tag{3}
$$
The bounds include instants just after an aperture, before or after its feedback update. The coefficient $L_{a,\gamma(v)}$ in (2) is differentiated only through the scalar smearing and aperture product. Thus even discontinuous feedback on a detector's coordinate does not differentiate the surviving field with respect to its own coordinate.

## 4. Simultaneous band and continuum estimates

Extend the physical source to the full comparison field by leaving the complementary modes uncoupled. Similarly extend (1) to all one-particle inputs as an isometry into the full comparison live space, the detector and the loss auxiliary, with the live output in $P_K$. These extensions are used only to compare operations on common input spaces. The physical input and all its live outputs lie in the band.

The source propagators can be compared by applying Duhamel's formula to the unrestricted state. The defect on that state is bounded by $C\|Q_K f_t\|_2\|(N_{\rm live}+1)^{1/2}\Psi_t\|$. The second factor is bounded by (3). The smooth source gives $\|Q_Kf_t\|_2\le C_m\epsilon^{-1/2}(K\epsilon)^{-m}$. Over the horizon this contributes at most $C_{m,T}\epsilon^{-1/2}(K\epsilon)^{-m}$ in vector norm.

At release $j$, apply the unrestricted split to the unrestricted input and let $p_j$ be the probability that its surviving port contains at least one complementary-band photon. On the component with no such photon, the two isometries agree. Otherwise (1) transfers that component into a mutually orthogonal port. The vector difference of the two splits is $\sqrt{2p_j}$. Using the expected complementary number, Parseval in the live-field coordinate and (3) just after the split gives
$$
 p_j\le\sum_a\|Q_K F_a(t_j,\cdot)\|_{L^2}^2
 \le C_m(\delta+2h)\big[(K\epsilon)^{-m}+(Kh)^{-m}\big]^2 .
\tag{4}
$$
The subsequent detector readout and emitter gate are common operations. Contractivity therefore allows telescoping the source and split errors on unrestricted reference states. Summing over the $J$ releases and converting the vector estimates to trace norm gives, for the full classical-quantum output,
$$
\begin{aligned}
 \|\mathcal M_{K,\epsilon,h,\delta}-\mathcal M_0\|_\diamond
 \le{}& C_T\min\{1,(s+1)(\delta+2h)\}\\
 &+ C_{m,T}\left[\epsilon^{-1/2}(K\epsilon)^{-m}
   +J\sqrt{\delta+2h}\big((K\epsilon)^{-m}+(Kh)^{-m}\big)\right].
\end{aligned}
\tag{5}
$$
All terms are uniform over the feedback policy and the input reference. In fixed units choose $h=\epsilon$, $\delta=2\epsilon$, $J=O_T(\epsilon^{-1})$ and $K=\epsilon^{-1-\nu}$ for any fixed $\nu>0$. Then the band overhead is $O_{m,T}(\epsilon^{m\nu-1/2})$. Taking $m\nu\ge3/2$ retains the $O_T((s+1)\epsilon)$ counting-instrument error. This is a sufficient carrier scaling for smooth projected couplings and stroboscopic detection.

## 5. Why a smooth aperture helps

For a scalar constant drive take a steady outgoing front in dimensionless coordinates $r\in[-3,0]$. Let $G$ be the cumulative profile extended by zero and one. Compare retaining $b\,1_{r>-2}G(-r)$ after a hard cut with retaining $b\,G(r+3)G(-r)$ using a smooth left transition. For the hard cut, integration by parts gives a boundary term $be^{2ik}/(ik\sqrt{2\pi})$ in the Fourier transform. Its one-sided squared tail above $K/2$ is asymptotic to $b^2/(\pi K)$. The smooth transition has an ordinary derivative with no jump term.

Using $g(y)=30y^2(1-y)^2$ on $[0,1]$ for a numerical check, the discarded-band weight divided by $b^2/(\pi K)$ was approximately $1.20547,1.01071,0.99913,1.00002$ at $K\epsilon=10,20,40,80$ for the hard cut. With the smooth transition it was $0.16554,0.001200,0.00004882,0.000000468$. I also checked the overlapping-aperture weights on $10{,}003$ label positions. They summed to one within $2.3\times10^{-16}$ and the delays lay between the first allowed release and the last plateau. The polynomial check has finite rather than infinite differentiability. The arbitrary order in (5) uses the smooth compact profiles in the construction.

The approximation uses positive-energy propagation and a number-conserving detector instrument with band-projected spatial couplings. That makes the record available to the controller at the resolution used by its feedback, while bounding the disturbance from the band restriction. A [quadratic-dispersion construction](selector-compact-dispersive-exit-feedback.md) subsequently gives compact source and detector transfer Hamiltonians. An autonomous selector and a Hamiltonian derivation of the final coordinate read remain open.
