# A dispersive lead with compact source and detector couplings

A bosonic lead with positive quadratic dispersion can approximate the sharp chiral feedback instrument with spatially compact couplings. A finite-duration transfer pulse moves outgoing quanta into separate detector guides. Reading the coordinate of an isolated guide supplies the calibrated time label used by the feedback. The comparison controls the exact labels, channel marks, feedback outcomes and terminal emitter state, including an arbitrary reference.

This extends the [positive-energy band construction](selector-positive-energy-exit-feedback.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The physical lead here uses the full quadratic dispersion, and the two transfer guides mix through a compact multiplication operator. Such guide mixing is standard in coupled-mode models. Positive-energy wave packets can spread beyond the interaction and detection regions. The proof bounds the resulting instrument error. [Yariv](https://authors.library.caltech.edu/records/cxyby-d3e87), [Hegerfeldt](https://arxiv.org/abs/quant-ph/9806036).

## 1. A source and detector that are local in space

Use the vacuum source with smooth profile $g_\epsilon(x)=\epsilon^{-1}g(x/\epsilon)$ supported in $(0,\epsilon)$ and bounded, possibly noncommuting matrices $L_{a,\gamma}$ and $H_\gamma$. The source runs on $[0,T]$. Keep the same measurable time-and-history-dependent feedback instruments and $s$ prescribed system intervention times as in the [sharp chiral counting theorem](selector-chiral-sharp-feedback-rate.md). The chiral comparison speed is one.

There is a live guide and a fresh auxiliary guide for each release, with one component per count channel. For release mesh $h$ choose $t_j=jh$, $\delta\ge\epsilon$, $r_j=t_j-\delta$ and $\tau<h$. Use the smooth angle $\theta_j(r)$ supported in $(r_j-3h,r_j)$ with plateau $\pi/2$ on $[r_j-2h,r_j-h]$. Let $\eta_j(t)$ rise smoothly from zero to one over $[t_j,t_j+\tau]$. For each channel the one-particle transfer Hamiltonian is the multiplication operator
$$
 i\,\dot\eta_j(t)\theta_j(t-x)
   \bigl(|j\rangle\langle{\rm live}|-|{\rm live}\rangle\langle j|\bigr).
\tag{1}
$$
Here the guide labels act at the same laboratory position $x$. During every pulse this operator is supported in the fixed detector slab $[\delta,\delta+3h+\tau]$. The many-particle transfer is its number-conserving second quantization. Read guide $j$ at the end of its pulse by the configuration instrument restricted to $x\in[\delta+\tau,\delta+3h+\tau]$. Report $r=t_j+\tau-x$ and the channel. Apply the feedback instruments in order of $r$ within this release. That guide no longer couples to the live guide. Its unobserved modes can be traced out, so the read need access to only the indicated interval. This is an ideal local coordinate read at a prescribed time. The transfer into that guide is generated over a finite duration by (1).

In the physical model each guide has one-particle energy $p^2/(2M)+\Delta$, where $M>0$ is an effective mass. Drive the source at carrier momentum $p_0=M$ and carrier frequency $\omega_0=\Delta+M/2$, using the laboratory smearing $e^{i(p_0x-\omega_0t)}g_\epsilon(x)$ in the creation term and its adjoint for absorption. Removing that carrier and setting $r=t-x$ leaves the source profile $f_t(r)=g_\epsilon(t-r)$ and a residual kinetic energy $k^2/(2M)$ with $k=-i\partial_r$. The carrier phases cancel in (1) and in the coordinate statistics. In the retarded frame the transfer thus rotates the guides pointwise in $r$ in the zero-curvature comparison.

The detector potential in (1) has bounded one-particle norm at each fixed $\tau$ and the pulses are disjoint. Choose $\Delta>1+\sup_t\|V_{\rm transfer}(t)\|$ so the sum of free field and transfer terms dominates $N$. The linear emitter-field interaction is form-bounded by a fixed multiple of $(N+1)^{1/2}$ at each $\epsilon$. This gives a uniform-in-time lower energy bound at fixed parameters, including all history branches. The number-conserving propagator can be constructed from the one-particle Schrödinger equation with smooth bounded multiplication, then second quantized. The linear source has a convergent Dyson expansion on finite-particle inputs in that interaction picture, with the usual $\sqrt{n+1}$ insertion bound. This permits vacuum input with no hard number cutoff and common instruments between the source intervals.

## 2. Finite transfer time in the chiral comparison

With zero residual curvature, the pulse rotates a fixed $r$ by $\theta_j(r)$ into guide $j$. That guide contains precisely the extracted component in the indicated read interval. The live factor is $\alpha_j(r)=\cos\theta_j(r)$ and the detector factor is $\beta_j(r)=\sin\theta_j(r)$. A real photon released by guide $j$ contributes the amplitude $\beta_j(r)\prod_{\ell<j}\alpha_\ell(r)$. The squared weights sum to one for each label $r\in[-\epsilon,T]$, since a plateau collects every label by nominal release $r+\delta+2h$. The count becomes available at most $\delta+2h+\tau$ after its label. A contracted photon cannot see the transfer pulse because its two source insertions take place before its coordinate reaches any detector slab.

The sharp chiral comparison can be applied at fixed release-guide indices as in the [smooth-aperture estimate](selector-positive-energy-exit-feedback.md#2-an-exact-tag-with-a-bounded-release-delay). Supply the point model with the same auxiliary release weights and apply its official feedback at $r$. When real and contracted labels are farther apart than $\ell_{\rm win}=\delta+2h+\tau$ and their windows avoid the prescribed gates and endpoints, the operator products agree in order. The different Hamiltonian durations cost at most a constant times $\ell_{\rm win}$ per shifted time. The bad intervals and label overlaps have total weight of order $(s+1)\ell_{\rm win}$ after the complete-record integrals. Summation over the auxiliary release indices uses the squared-weight identity. The zero-curvature model with finite pulses therefore has joint instrument error at most $C_T\min\{1,(s+1)(\delta+2h+\tau)\}$ relative to immediate point feedback. The feedback policy is evaluated at the same label in both descriptions.

## 3. Dispersion depends on the field still in use

Compare the quadratic model to the chiral model with the same finite pulse and readout schedule. Discard both versions of each read auxiliary guide after archiving its outcome. The remaining free kinetic difference acts on the live and not-yet-read guides only. Write $\Psi_t$ for a purification of the chiral comparison, with completed measurement coordinates and outcomes in separate registers. Its active field includes the live guide and at most one populated unread auxiliary guide. Its possible labels have length at most
$$
 D=\delta+3h+\tau .
$$
In the live guide this follows from the previously completed plateaus and the newest possible emission label $\min(t,T)$. During a pulse, the additional unread guide is populated only in $(r_j-3h,r_j)$, which stays in the same window bound. Future guide inputs are vacuum.

Use the one- and two-annihilation kernels $F_c(t,r)=a_c(r)\Psi_t$ and $F_{ce}(t,r,u)=a_e(u)a_c(r)\Psi_t$ on the active guides. Indices include guide and channel. A backward-propagated annihilator at an unresolved coordinate evolves through a linear rotation at each transfer, and has zero component in each closed guide when pulled through its read time. It therefore commutes at that cut with the instrument and its record-controlled gate. At a source interval its commutator with the source generator is the component of that annihilator in the live guide multiplied by $f_v(r)L_{a,\gamma(v)}$.

For clarity let $W_{ca}(t,v;r)$ be the one-particle coefficient from live channel $a$ at source insertion time $v$ to active output component $c$ at $t$ with the source disabled. It includes projections deleting already read guides. With the full chiral propagator $U(t,v)$, the one-annihilation identity is
$$
 F_c(t,r)=\sum_a\int_0^{\min(t,T)}
 W_{ca}(t,v;r) f_v(r)\,U(t,v)L_{a,\gamma(v)}\Psi_v\,dv .
\tag{2}
$$
Applying the pull-through identity twice gives a sum over the two assignments of $(c,r)$ and $(e,u)$ to source times $v<w$. In the assignment $(c,r)$ first and $(e,u)$ second, the scalar factor is
$$
 W_{ca}(t,v;r) f_v(r)\,W_{eb}(t,w;u) f_w(u)
$$
with system-vector factor $U(t,w)L_{b,\gamma(w)}U(w,v)L_{a,\gamma(v)}\Psi_v$, summed over $a,b$ and integrated in $v,w$. The other assignment interchanges the two output coordinates. These formulas follow by commuting the first output annihilator back to the initial vacuum and then the second back through its inserted system operator. The operators controlled by released records commute with annihilators on unresolved guides. In the two-annihilation identity, evaluating a remaining annihilator at the intermediate source time composes its passive transfer with the subsequent transfer, giving the same $W(t,v)$ on both assignments. Earlier readout isometries can be kept in $U$ when making these commutations. The statement can be obtained with smeared fields first, then passed to weak kernels using the finite-parameter vacuum Dyson bounds.

At a fixed label only a bounded number of the $\theta_j$ profiles can be nonzero. Thus the spatial derivatives of the passive transfer through order two cost at most $C_m h^{-m}$, independent of $\tau$ and the total number of pulses. Because $\int|\partial_r^m f_v(r)|dv\le\epsilon^{-m}\|g^{(m)}\|_1$, (2) yields an $L^2$ second-derivative bound $C\sqrt D\,(\epsilon^{-2}+h^{-2})$ after summing active components. Differentiating the two-coordinate identity once in each variable gives an $L^2(dr\,du)$ bound $C D\,(\epsilon^{-1}+h^{-1})^2$. The area bound is $D^2$, and all contractions and source matrix norms are bounded before integration. These estimates do not take a derivative of a feedback choice as a function of a recorded label.

In the active Fock sectors, expanding the square of $\sum_i k_i^2$ gives the exact identity
$$
 \|d\Gamma(k^2)\Psi_t\|^2
 =\sum_c\|\partial_r^2 F_c\|_{L^2}^2
   +\sum_{c,e}\|\partial_r\partial_u F_{ce}\|_{L^2}^2 .
\tag{3}
$$
The first term counts a fourth moment of one momentum and the second the cross terms of two distinct momenta. In particular, the quantity is bounded in norm by $C(\sqrt D+D)(\epsilon^{-2}+h^{-2})$. Derivatives in (3) never act on a measured coordinate in a detached guide.

## 4. Error bound and checks

Use Duhamel on each interval between readout and system gates, with the chiral state as the reference in the perturbation $d\Gamma(k^2)/(2M)$. The domain control for this comparison is exactly (3). At each readout use the same local configuration instrument, discard the outside of the detached guide, and apply the same feedback rule. These operations are trace-norm contractions and the ideal reference can retain a purification. The resulting vector-norm integral bounds the joint trace error up to a fixed factor. Thus for parameters small at fixed $T$,
$$
\begin{aligned}
 \|\mathcal M_{M,\epsilon,h,\delta,\tau}-\mathcal M_0\|_\diamond
 \le{}& C_T\min\{1,(s+1)(\delta+2h+\tau)\}\\
 &+\frac{C_T}{M}(\sqrt D+D)(\epsilon^{-2}+h^{-2}).
\end{aligned}
\tag{4}
$$
The reference and the choice of measurable feedback are uniform in (4). With $h=\epsilon$, $\delta=2\epsilon$, $\tau=\epsilon/2$ and $M\ge\epsilon^{-5/2}$ in fixed units, the dispersion term is $O_T(\epsilon)$. The coupling, detector slab and pulse duration all shrink while retaining the linear error for any fixed number of prescribed interventions. This gives a sufficient large-carrier scaling. The optimal curvature and the energy cost of the final readout remain open.

**Two-guide pulse.** In dimensionless units I checked a transfer of duration $1/2$ with input width $0.8$ and angle $\theta(r)=(\pi/2)G(r+1.5)G(1.5-r)$, where $G$ is the extended quintic ramp $10y^3-15y^4+6y^5$ on $[0,1]$. A Fourier split-step integration of the coupled quadratic equations gives $M$ times the two-guide vector error $0.65648,0.65783,0.65828,0.65843$ at $M=50,100,200,400$. Halving the time step from $1/256$ to $1/512$ changes these scaled values by less than $1.3\times10^{-6}$. This checks the $1/M$ dispersion dependence for a finite-duration transfer.

**Shrinking coherent envelope.** For a separate free-propagation check, use the coherent amplitude $b\exp(-r^2/(2\epsilon^2))$ with mean $\mu=\sqrt\pi\,b^2\epsilon$. After unit free time its overlap with the undispersed coherent vector is $\exp[\mu((1+i/(2M\epsilon^2))^{-1/2}-1)]$. The norm of $d\Gamma(k^2)$ on the initial coherent vector is $\sqrt{3\mu+\mu^2}/(2\epsilon^2)$, verifying the $\epsilon^{-3/2}$ scale of the perturbation before dividing by $M$. For $b=0.8$ and $M=\epsilon^{-5/2}$ the vector error divided by $\epsilon$ is $0.46388,0.46257,0.46189,0.46154,0.46136$ at $\epsilon=1/16,1/32,1/64,1/128,1/256$. The two checks isolate free dispersion and transfer into one detector guide.

This positive-energy construction uses nonrelativistic dispersion with spatially compact coupling and a local coordinate instrument on each detached guide. The calibrated detector coordinate in the quadratic model approximates the ideal exit clock by (4). A [finite-resolution Hamiltonian pointer](selector-finite-resolution-exit-pointer.md) writes a reported clock into a physical detector degree of freedom. A microscopic crossing law and the emergence of an autonomous classical record remain open.
