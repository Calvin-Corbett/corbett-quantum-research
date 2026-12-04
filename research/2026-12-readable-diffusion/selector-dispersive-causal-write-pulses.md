# Finite release-write pulses for dispersive feedback

A repeated continuum count read can be made with finite spatial write pulses in the dispersive detector. There are two implementations of the same policy. One controller uses the optical time-bin counts in each released guide. The other uses the time-bin counts from the private pointer coordinates. With source and pointer scale $h$, bin width $\Delta=h^{3/4}$, guide mass $M=h^{-7/4}$ and the same sufficient autonomous clock mass $I\ge h^{-35/4}$ as for terminal refocusing, their joint output trace distance is $O_T(h^{1/4})$. The bound includes the whole saved tape, the emitter, any untouched input reference and the retained guides tested by number-preserving receivers. It is uniform over bounded feedback policies at the prescribed release times.

This extends [causal count reads in the chiral model](selector-causal-count-reads-feedback.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Finite detector response and its effect on quantum feedback are established topics. The result here uses the private pointer to bound the spatial smoothing error of every optical write in the retained quantum output. [Warszawski and Wiseman](https://arxiv.org/abs/quant-ph/0206125), [Guerlin et al.](https://arxiv.org/abs/0707.3880).

## 1. Two finite writers and one release schedule

Use the [compact guide transfer](selector-compact-dispersive-exit-feedback.md), the [calibrated Gaussian pointer](selector-finite-resolution-exit-pointer.md) and the guarded stored-word schedule. The source width, aperture size, launch spacing, input pointer width, output pointer width $\sigma$ and detector pulse durations are all comparable to $h$, except for the short coherent control slots of width $O(h^3)$. The fixed number of extra system interventions and the uniform coefficient bounds are as in the autonomous detector. Each guide $j$ has a prescribed terminal write window of length comparable to $h$ after its pointer pulse. Keep a guard between pointer kinetic operations and the word write. The physical guide is isolated from the controller's spatial couplings after the write. Later gates use its saved tape.

Let $f_b$ be smooth bin functions of width $\Delta$ with transition strip of width $w\le \sigma$ and $w<\Delta/4$, as in the [finite terminal writer](selector-finite-terminal-count-writer.md). Use all bins meeting a fixed margin about the chiral emission interval and an outside code for reports beyond that list. Set $K=\lceil|\log h|\rceil$ and give each slot one counter modulo $K+1$ per bin. With $A_{j,b}$ the commuting, nonnegative increment logarithms of norm at most $2\pi$, use
$$
 \dot\zeta_j(u)\sum_b d\Gamma\!\left[c_j(u-x) f_b(v)P_j\right]
                          \otimes A_{j,b},\qquad
 \int\dot\zeta_j(u)\,du=1.                                  \tag{1}
$$
Here $P_j$ selects the detached guide, $c_j$ is smooth and compact in the retarded position and equals one on its full chiral aperture, and $\dot\zeta_j$ is nonnegative and smooth. The optical writer takes $v=u-x$. The private writer takes $v=q$, the absolute internal pointer coordinate; its laboratory representation uses the calibrated guide offset. Both writers act only after the guide has left the source. In either circuit the controller first uses the word after the entire write pulse has finished. Every gate on previous words or a live emitter control ignores the spatial coordinate of a completed guide. The positive write term is bounded in form by $C h^{-1}N$, independent of the number of counters. It implements the same spatially compact coupling in the static program with $u$ replaced by the clock coordinate.

In the chiral comparison, each group of released particles contributes its whole occupation vector. The analysis need not discard multiple captures, because each counter is incremented once per particle in the matching bin. On $n\le K$ real output particles there is no counter wrap in any release. The high-number weight is superpolynomially small by the $C_T B^n$ history envelope and the $1/n!$ measure. A pointer outside the finite list incurs a Gaussian tail from its fixed margin. Outside those exceptional events the ideal sharp and finite codes can be embedded in one common tape. Extend the same feedback law to any additional code in the ideal comparison using the uniform controller bound.

## 2. Use the private tag when estimating spatial smoothing

Compare the smooth and sharp optical writers first in the chiral model. At fixed optical coordinates, private tags, release slots and channel marks, both complete-history amplitudes have the envelope of the [causal read comparison](selector-causal-count-reads-feedback.md#2-a-linear-bound-in-the-one-way-chiral-detector). They agree when each real optical label avoids all optical boundary strips and there is no finite-code exception. Along such a coordinate history the counter gates have the same matrix and the two controllers see the same tape at every deadline. No earlier record derivative is needed to make this comparison.

For a single label, let $I$ denote its allowed retarded interval, let $\nu_\sigma$ be the tag noise density, and put
$$
 A(y)=\int_I\nu_\sigma(y-r)\,dr,\qquad
 C_w(y)=\int_{I\cap\{\operatorname{dist}(r,\partial{\cal B})\le w\}}
                               \nu_\sigma(y-r)\,dr .
$$
Here $\partial{\cal B}$ is the set of bin boundaries. For a boundary $a$ the contribution to $C_w(y)$ is at most $C(w/\sigma)\exp[-(y-a)^2/(C\sigma^2)]$ when $w\le\sigma$. There are $O_T(1/\Delta)$ relevant boundaries for $\Delta\le1$. Since $A\le1$ and the square root of a sum is at most the sum of square roots,
$$
 \int \sqrt{A(y)C_w(y)}\,dy
       \le C_T\frac{\sqrt{w\sigma}}{\Delta}.                \tag{2}
$$
The conditional norm argument applies with $C_w$ in place of the optical–pointer disagreement function. At fixed private coordinates, the sum of the two squared norms is bounded by the product of the $A$ factors. The squared difference is bounded by a sum with a single $C_w$ factor and all other factors $A$, with sector coefficient $C_TB^{2n}/n!$. Trace out the private coordinates and use the outer-product bound. The sum in $n$ is finite and gives optical smoothing error $O_T(\sqrt{w\sigma}/\Delta)$. Taking the private trace at this step is what permits $w$ comparable to $h$.

For the private writer, the boundary-strip event depends on $q$, so at fixed $q$ it bounds the entire conditional contribution. Here $\int A=L$ and the total variation of $A=\mathbf1_I*\nu_\sigma$ is at most two. The sum of the suprema of $A$ over the cells surrounding the boundaries is at most $L/\Delta+\|A'\|_1$ by cell averaging and variation. Consequently $\int A(y)\mathbf1_{\{\operatorname{dist}(y,\partial{\cal B})\le w\}}\,dy\le C_Tw/\Delta$. The same history envelope and sector sum give the private smoothing error $O_T(w/\Delta)$. The finite alphabet adds at most the square root of its exceptional probability, which is negligible in the stated scales.

Combining these estimates with the linear sharp-read comparison gives
$$
 d(\rho_{\rm opt}^{\rm ch,sm},\rho_{\rm priv}^{\rm ch,sm})
  \le C_T\left(\frac{\sigma+\sqrt{w\sigma}+w}{\Delta}
              +\sqrt{p_{\rm code}}\right),                  \tag{3}
$$
where $p_{\rm code}$ bounds overflow and outside-list probabilities in the comparisons. The distance is in the number sectors of the detached field as appropriate for number-preserving tests. There is no factor equal to the number of writes. For $w$ a sufficiently small fixed multiple of $h$, with $\sigma$ comparable to $h$ and $\Delta\ge h$, the first term is $O_T(h/\Delta)$.

## 3. Dispersion is paid on the still-active guides

In the scheduled comparison keep the physical free quadratic evolution after a guide's last write coupling, and use zero curvature on the live and still-active guides. For either program these common archived propagators can be moved to the terminal time because they commute with later operations. The two programs have the same archival times and common output free propagator. Removing that propagator leaves exactly the two states of (3), with their released positions regarded in the chiral retarded coordinates.

To bound the residual curvature, stop the history expansion at the time of interest. Its absolute bound is uniform in the write schedules. At most a bounded number of release guides are still active, and the total range of their real labels together with the live labels has length $O(h)$. For an active coordinate, spatial derivatives of orders one and two hit the smooth source and transfer factors, the pointer shift and the current smooth write. The source, transfer and shift terms cost the same powers of $h^{-1}$ as before. For the new write at fixed coordinate labels, the current matrix is an exponential of commuting counter logarithms. Its spatial derivative of order $k\le2$ is bounded by $C_k(h^{-k}+w^{-k})$ using the compact mask and the bounded overlap of the bin functions. The private write has no spatial derivative from the bin argument. A current tape is first used after the spatial write is complete, so no derivative of an arbitrary feedback decision enters this active estimate. Controlled gates on previously completed words commute with spatial derivatives on the guides.

For the squared norm of $d\Gamma(k_x^2)$ on the active field, the one-coordinate term uses a second derivative and one label in the $O(h)$ strip. The cross term uses first derivatives in two distinct active coordinates and two label strips. This is the [moment decomposition for the dispersive detector](selector-compact-dispersive-exit-feedback.md#3-dispersion-depends-on-the-field-still-in-use). The complete-history bound makes the factors of $n$ from the strip counts summable. It gives the vector norm estimate
$$
 \|d\Gamma(k_x^2_{\rm act})\Phi_t\|
 \le C_T(\sqrt h+h)(h^{-2}+w^{-2}).                         \tag{4}
$$
With $w$ proportional to $h$, Duhamel on the common full optical preparation costs $C_T/(Mh^{3/2})$. The early spatial curvature is the only omitted field term. Each previously written mode undergoes its full free motion after its last coupling. This gives the dispersive scheduled bound $O_T(h/\Delta+1/(Mh^{3/2}))$ for the two physical implementations, with the negligible code term understood.

## 4. Use the autonomous clock at the same scales

For each implementation use the [hybrid translating-clock comparison](selector-autonomous-terminal-clock-lens.md#2-compare-the-quantum-clock-in-the-full-optical-state) with no terminal lens. After each guide finishes writing, smoothly turn on its curvature over the next interval of length $O(h)$ in the comparison. Only a bounded number of guides are in such ramps. Their free spatial evolution commutes with the momentum estimates, so charging the omitted ramp curvature respects (4). Moving the comparison archive propagators to the endpoint gives identical guide-by-guide free durations in the two experiments, conditional on any common terminal program coordinate.

For $M=h^{-7/4}$, the generator on the comparison state and the integrated program derivative retain the sufficient $O_T(h^{-4})$ bounds. After the smooth write, subsequent feedback on stored words commutes with the archived spatial derivatives. The global first and second spatial momentum norms have orders $h^{-1}$ and $h^{-2}$ by the same factorial history bound, and are preserved by the archive free propagation. In (1), differentiating the physical program coordinate costs at most $C h^{-2}$ times $N$, because the envelopes, aperture and optical mask have the stated $h$ scales. The count mask derivative in the private writer acts on the spatial aperture. The pointer kinetic guard, source carrier derivative and short control envelopes are as in the base clock estimate. In the mollified defect one can place the commutator on the physical program and charge the active curvature difference separately, as in the terminal clock construction.

With initial clock packet width $a=h^3$, mollifier width $\eta=h^{17/4}$ and $I\ge h^{-35/4}$, the extra clock terms $\eta h^{-4}+1/(I\eta^2)$ and the active dispersion term are $O_T(h^{1/4})$. At the terminal laboratory time trace the private tags and the program clock. At each terminal coordinate of the translating reference the archive free evolution is common, so averaging preserves the bound (3). Thus when $\Delta=h^{3/4}$ both physical programs differ by $O_T(h^{1/4})$ in the joint experiment. This statement uses finite pulses and the full tape under real feedback. It compares the two implementations at the same release deadlines, with passive archive isolation and no later feedback coupling to detached optical modes.

## 5. Independent checks

For a flat one-photon packet on $[0,1]$ with a bin cut at $1/2$, I computed the coherent tape and optical density matrices for the two smooth writers using the exact Gaussian pointer-overlap kernel and quadrature of the conditional tape rotation. I set $w=\sigma$. For $\sigma/\Delta=1/4,1/8,1/16,1/32$, half trace distances were $0.276465,0.139000,0.069500,0.034749$. Grid refinement from $144$ to $288$ points changed them by less than $3.6\times10^{-6}$. This check retains tape coherence in both writers.

I separately propagated a smooth optical write with quadratic guide dispersion by Fourier split-step. For a normalized single-guide packet, pulse duration $0.2h$, $M=h^{-7/4}$ and transition width $0.4h$, the vector errors against the frozen-coordinate write at $h=0.08,0.04,0.02,0.01$ were $0.111404,0.068393,0.041178,0.024603$. Dividing by $h^{3/4}$ gave $0.74060,0.76465,0.77427,0.77801$. Halving the time step moved the reported values by less than $2.3\times10^{-8}$. This checks the per-guide motion scale underlying (4).
