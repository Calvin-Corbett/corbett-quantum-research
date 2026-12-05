# The locality cost of following a transported selector label

The [transported Fourier encoder](selector-number-changing-encoder.md) uses the observable carried forward by the bath. A fixed spatial region may no longer contain that observable. For a binary record, exactness of a positive phase pulse forces the coupling to equal the transported projection throughout the pulse, even when one is free to choose any local effect at each time. In a continuous-time quantum walk the resulting obstruction is present for every finite region. The example also separates the error of the classical report from the larger error of the full marked quantum instrument.

## Exact binary encoding forces the transported projection

Let $P$ be the input projection corresponding to label one, and write $U_0(t)$ for the unperturbed bath evolution. Use the Fourier encoder with coupling $\theta\eta(t)K(t)$, where $\eta\ge0$, $\int\eta=1$ and $0\le K(t)\le I$. The effect $K(t)$ can vary during the pulse and need not itself be a projection. In the interaction picture put $B(t)=U_0(t)^*K(t)U_0(t)$.

For the integer readout to be exact on the two sectors of $P$, Fourier uniqueness gives the full conditional propagator $W_\theta(T)=e^{-i\theta P}$, with $W_\theta(T)=U_0(T)^*U_\theta(T)$. Indeed on each eigeninput the angle wavefunction must have only its designated Fourier component, and its value at zero angle fixes that component. Differentiation at zero gives $\int \eta(t)B(t)\,dt=P$. For an input in $\ker P$, nonnegativity implies $B(t)\psi=0$ almost everywhere on the pulse. For an input in $\operatorname{ran}P$, apply the same argument to $I-B(t)$ to get $B(t)\psi=\psi$. Taking a countable dense set of input vectors gives
$$
K(t)=U_0(t)PU_0(t)^*\qquad\text{for almost every active pulse time}.
$$
The argument also works when exactness is required on a separable invariant excitation subspace, with equality of the actions on that subspace. Conversely the transported coupling gives the exact factorization. Thus the spatial support of this projection is a constraint of the encoder itself. An exactly readable global record can require a coupling outside a chosen lab.

For a quantitative timing test, fix one normalized input in each number sector. Let $D_t$ be the trace distance between their transported states reduced to the accessible region at time $t$. The instantaneous sum of their false-positive and missed-report weights for any local effect is at least $1-D_t$. Averaging along the positive pulse shows that, for one of the inputs $\psi$ with label $j=0,1$,
$$
\left|\langle\psi,(\bar B-jI)\psi\rangle\right|
\ge (1-\int\eta(t)D_t\,dt)/2,\qquad \bar B=\int\eta B .
$$
The [bounded Fourier error estimate](selector-number-changing-encoder.md#an-error-bound-for-a-bounded-encoder) applies with $L=1$. This certifies positive error for an encoder restricted to a region which has an integrated distinguishability deficit, even if it applies a time-varying effect there.

## A transported projection with tails at every positive time

Consider a spin chain in the vacuum and single-excitation subspace, with a nearest-neighbor hopping Hamiltonian $g\sum_j(|j+1\rangle\langle j|+|j\rangle\langle j+1|)$ on the latter, and with the vacuum stationary. The initial label is occupation of site zero. On this subspace the transported label-one projection is $|u_t\rangle\langle u_t|$, where
$$
u_t(j)=(-i)^j J_j(2gt).
$$
This follows by Fourier transforming the lattice propagator with dispersion $2g\cos k$. For $g\ne0$ and any fixed $t>0$, the Bessel series has nonzero terms at arbitrarily distant sites. For example, for $j$ sufficiently large the successive absolute terms of the alternating positive-argument series strictly decrease, so the leading term cannot cancel. Any finite region therefore misses a positive part of the transported vector at any active positive time. Exact finite-support encoding in this model fails even when the missing weight is very small.

At a cut, write $p$ for the weight within the accessible region and $q=1-p$ for the weight outside. Write $|u\rangle=\sqrt p\,|i\rangle+\sqrt q\,|o\rangle$, with normalized inside and outside excitation vectors. They are product configurations across the cut, $|i\rangle=|a\rangle_L|\mathrm{vac}\rangle_R$ and $|o\rangle=|\mathrm{vac}\rangle_L|e\rangle_R$. Let $|\mathrm{vac}\rangle$ be the full vacuum.

There is an exact distance from the transported projection to a local effect, measured in operator norm after compression to the vacuum and full one-excitation space:
$$
\inf_{0\le K_L\le I}\left\|
 |u\rangle\langle u|-\operatorname{comp}(K_L\otimes I_R)
\right\|=
\begin{cases}
\sqrt{pq},&p\ge1/2,\\
1/2,&p\le1/2.
\end{cases}
$$
To see this, average the effect over the vacuum/excitation phase, which leaves the target invariant and cannot increase the norm. The inside–outside cross term of any local effect is zero. Set $a=\langle a|K_L|a\rangle$ and $c=\langle\mathrm{vac}|K_L|\mathrm{vac}\rangle$, with each local vector in the appropriate local space. The error has a two-dimensional block with diagonal entries $p-a$ and $q-c$ and off-diagonal entry $\sqrt{pq}$. The full vacuum contributes the error $c$. These blocks suffice for the lower bound and can be realized with zero error on the other inside modes. For given $c$, make the two diagonal errors opposite by taking $a=1-c$. This minimizes the block norm, which becomes $\sqrt{(q-c)^2+pq}$. The remaining minimization is over $\max(c,\sqrt{(q-c)^2+pq})$, attaining the stated value at $c=q$ when $p\ge1/2$ and at $c=1/2$ otherwise. The limiting cases of a fully inside or fully outside vector follow directly.

For a radius-$R$ block the missed weight is $q_R(t)=2\sum_{j>R}|J_j(2gt)|^2$. For the vacuum and the transported site-zero excitation the local trace distance is $1-q_R(t)$, so the pulse deficit above is the positive average of $q_R(t)$. At small positive times it has leading term $2(|g|t)^{2(R+1)}/((R+1)!)^2$. The necessary coherent correction is of square-root order in that missed weight. The exact obstruction concerns strict support. It is consistent with a rapidly decaying tail outside the effective propagation region.

## Classical report versus the full marked state

Hold the transported cut fixed for this comparison. Restrict the inputs to the logical span of $|\mathrm{vac}\rangle$ and $|u\rangle$. The ideal instrument measures the occupation projection and preserves each of its branches. An arbitrary accessible-region instrument can use any local apparatus and produce its binary mark, while the outside modes are untouched. Compare both outputs on the same bath and test reference, with the mark retained.

For the two equally likely basis inputs, the best local **report alone** has error $q/2$: the local reductions are vacuum and the mixture of its excitation with weight $p$ and vacuum with weight $q$. Declaring one precisely on local excitation attains the optimum. With the worst-case rather than equal-prior criterion the label-only error is $q/(1+q)$, obtained by randomizing on local vacuum to balance the two errors.

For the full output let $\Delta$ be the worst-case trace distance, allowing reference-extended logical inputs, with the factor $1/2$ convention. The optimal full marked instrument error has the sharp small-tail behavior
$$
\inf_{\text{local instruments}}\Delta
=\frac{1+\sqrt2}{2}\sqrt q+o(\sqrt q),\qquad q\downarrow0 .
$$
Here is a lower bound that also allows arbitrary quantum updates by the local reader. Let $a$ be the probability of reporting one on local vacuum and $\gamma_0$ the weight that the zero-report branch leaves in local vacuum when fed that vacuum. The full vacuum test requires $a\le\Delta$ and $\gamma_0\ge1-\Delta$. Use the pure input
$$
|\Psi\rangle=\sqrt{1-v}\,|\mathrm{vac}\rangle|0_{\rm ref}\rangle+
                   \sqrt v\,|u\rangle|1_{\rm ref}\rangle
$$
for any $0\le v\le1$. In the zero-mark block the actual output has a matrix element $\sqrt{qv(1-v)}\,\gamma_0$ between $|\mathrm{vac},0_{\rm ref}\rangle$ and $|o,1_{\rm ref}\rangle$. The ideal zero-mark block lacks that matrix element. It comes from a coherence whose two local inputs are both vacuum, so a local Kraus operation cannot classify it by the outside excitation.

In the one-mark block the target has an inside–outside matrix element $v\sqrt{pq}$ between $|i,1_{\rm ref}\rangle$ and $|o,1_{\rm ref}\rangle$. The magnitude the local reader can retain is at most $v\sqrt{pq}\sqrt a$, by Cauchy–Schwarz on the one-report Kraus matrix elements for the two local input states. A unit-norm off-diagonal witness in each mark block adds the two trace-distance costs. Hence
$$
\Delta\ge \sqrt{qv(1-v)}(1-\Delta)+v\sqrt{pq}(1-\sqrt\Delta).
$$
This bound uses the reference to isolate the two coherences, so a local change of the conditional system state cannot remove the test.

For an upper bound, perform the local projective excitation test. On any pure logical input with arbitrary reference, let $v$ be its weight on $|u\rangle$. The exact joint trace distance for this test is
$$
\frac12\left(\sqrt{q^2v^2+4qv(1-v)}+
                  v\sqrt{q^2+4pq}\right).
$$
The first norm is the error in the zero-mark branch, where the outside excitation remains coherent with vacuum. The second is the error in the one-mark branch, where the outside component is absent. The formula follows from the two-dimensional trace norms in these branches and remains valid when the two reference coefficients are nonorthogonal, since the corresponding bath states are orthogonal. Mixed inputs follow by convexity. Dividing both bounds by $\sqrt q$ gives the same leading maximum $\max_{0\le v\le1}(\sqrt{v(1-v)}+v)=(1+\sqrt2)/2$. Arbitrary local meter strength and recovery within that region do not remove the leading loss of coherence.

## Consequence for the selector

Formal access to the globally transported observable is enough for exact encoding in the preceding construction. A spatially local selector needs the additional physical premise that the observable is accessible within its allowed coupling region at the times it is used, or that an implemented broader reader recovers it. The continuous walk isolates the problem in the vacuum-plus-one-excitation subspace of a local Hamiltonian. It also shows why matching classical records alone is a weaker check than preserving the marked controlled process. The Fourier pulse theorem is for the specified positive binary encoder, while the frozen-cut marked-output bound covers any instrument confined to the accessible region.

For the continuous walk on the line see [Gottlieb](https://arxiv.org/abs/quant-ph/0409042). For binary detection see [Helstrom](https://ntrs.nasa.gov/citations/19710027625). The distinction between information in a readout and retained coherence has a related formulation in [Englert](https://doi.org/10.1103/PhysRevLett.77.2154). The locality calculation here concerns the transported selector observable and the complete number-mark instrument. No priority claim is made.
