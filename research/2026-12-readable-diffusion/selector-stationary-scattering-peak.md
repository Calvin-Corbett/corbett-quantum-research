# The sharp stationary scattering peak at paired resonances

The two resonances used by the [fixed-radius selector](selector-resonant-fixed-radius-deadline.md) attain a sharp peak threshold at a discrete set of momenta. The lower bound allows an arbitrary finite-dimensional Hermitian matrix potential in the detector frame. In particular, the meter coupling can change eigenbasis within the tube and can reflect part of the occupied input. Below the threshold the vacuum and transmitted packet retain a nonzero coherence.

## Local scattering problem

Fix mass $m$, radius $R$ and incoming dimensionless momentum $k=mRq>0$. In the vacuum frame a position-diagonal neutral detector has a Hermitian matrix coefficient $V(z)$ on the occupied sector, with support in $[-1,1]$ and $\|V(z)\|\le\kappa$. The physical multiplier is $V/R$. For this result the relative generator is stationary in the detector frame during the encounter. The scattering equation is
$$
-\psi''(z)+2mR V(z)\psi(z)=k^2\psi(z).
$$
There are two propagation directions, each carrying the meter space. Order the outgoing directions so that the scattering matrix for $V=0$ is the identity. For incidence in one direction the corresponding diagonal block of the unitary scattering matrix $S(V)$ is the transmitted meter map. A post-scattering meter measurement may assign the mark.

For $n=1,2,\ldots$ let
$$
k_n=\frac{\pi}{2}\sqrt{\frac{n^2+(n+1)^2}{2}},\qquad
\kappa_n=\frac{\pi^2(2n+1)}{16mR}.
$$
At $k=k_n$, the infimum of the relative peak coefficient for exact local readout with perfect return is $\kappa_n$. The full-width square slabs attain it in the bounded-coefficient class. Smooth potentials attain the readout at every strictly larger peak, and the infimum for smooth controls is the same. At any strictly smaller peak there is a positive lower bound on full marked error in the local scattering problem, uniform in meter dimension. The result concerns a stationary crossing. With time-dependent modulation, the [driven closed-channel construction](selector-driven-closed-channel-deadline.md) reaches the fixed-radius geometric deadline at every positive peak in the free Schrödinger model.

## Ordering the scattering eigenphases

For a differentiable Hermitian perturbation $V_\lambda$, let $\psi_a$ be the scattering solution with fixed incoming amplitude vector $a$ over the two directions and all meter channels. Use plane waves of amplitude one at the appropriate incoming and outgoing boundaries. The differentiated wave equation gives
$$
\partial_z\bigl(\psi_a^\dagger\partial_z\dot\psi_a
             -(\partial_z\psi_a)^\dagger\dot\psi_a\bigr)
 =2mR\,\psi_a^\dagger\dot V_\lambda\psi_a .
$$
Outside the support, only outgoing amplitudes vary. Evaluating at the two endpoints gives
$$
a^\dagger iS^\dagger\dot S a
 =\frac{mR}{k}\int_{-1}^1\psi_a^\dagger\dot V_\lambda\psi_a\,dz .
\tag{1}
$$
Reordering the outgoing directions by a fixed permutation leaves this identity unchanged. This is the usual on-shell potential variation of the scattering matrix. For related scattering derivatives see [Gasparian, Christen and Büttiker](https://arxiv.org/abs/cond-mat/9603135).

If $\dot V_\lambda\preceq0$, (1) makes the continuous eigenphase lifts of $S$ nondecreasing along the path. At a simple phase the derivative is the expectation of $-iS^\dagger\dot S$ in its eigenvector. At a degeneracy the first derivatives are eigenvalues of the compression of that same Hermitian operator. Equivalently one can use ordered eigenvalues of local Hermitian logarithms and continue the phases across branch cuts. A uniform positive lower bound on $-iS^\dagger\dot S$ increases every lifted phase by at least its integrated value.

At $k_n$ the constant square coefficient $+\kappa_n$ has internal wave number $n\pi/2$. The constant coefficient $-\kappa_n$ has internal wave number $(n+1)\pi/2$. Both slabs transmit perfectly, and their scattering matrices are respectively $e^{i\alpha}I$ and $e^{i(\alpha+\pi)}I$, where $\alpha=n\pi-2k_n$. If the constant coefficient is interpolated directly from $+\kappa_n$ to $-\kappa_n$, the determinant phase increases by precisely $2d\pi$, with $d$ the meter dimension. To check the lift, the scalar transmission is
$$
t=\frac{e^{-2ik_n}}{\cos(2k')-i\,\frac{k_n^2+k'^2}{2k_n k'}\sin(2k')}.
$$
As $2k'$ runs from $n\pi$ to $(n+1)\pi$, its lifted phase runs from $\alpha$ to $\alpha+\pi$. For the even slab, the directional eigenvalues are $t+r$ and $t-r$. Their phases differ from the transmission phase by opposite arguments of $1\pm r/t$, which lie between $-\pi/2$ and $\pi/2$ since $r/t$ is purely imaginary. Those arguments vanish at both endpoints. Each meter direction therefore has phase increase $\pi$ on the direct scalar path.

Now interpolate instead through an arbitrary admissible matrix potential,
$$
+\kappa_n I\ \longrightarrow\ V(z)\ \longrightarrow\ -\kappa_n I .
$$
This is a decreasing Hermitian path when $\|V\|\le\kappa_n$. Deforming the middle potential continuously to zero makes this path homotopic to the direct scalar path, with fixed endpoints. Continuity of scattering implies that the determinant phase change stays $2d\pi$. Start all $2d$ eigenphase lifts at $\alpha$. Each ends at $\alpha+\pi+2\pi j$ for some integer $j\ge0$, by monotonicity. The determinant phase change implies that all $j$ are zero. At the middle potential its scattering spectrum is therefore confined to the same closed semicircle $[\alpha,\alpha+\pi]$, even if the matrix coefficients at different positions fail to commute.

## Strict gap and the readout obstruction

For $\kappa<\kappa_n$, each interpolation segment above has $-\dot V_\lambda\succeq(\kappa_n-\kappa)I$ on the whole interval of length two. There is a uniform lower bound
$$
\int_{-1}^1\|\psi_a(z)\|^2\,dz\ \ge\ c_0\|a\|^2>0
$$
with $c_0$ depending only on $k_n,m,R,\kappa_n$, independently of the meter dimension. At the endpoint with the larger incoming norm, the squared norm of $(\psi_a,\partial_z\psi_a/k_n)$ is at least $\|a\|^2$, since the incoming and outgoing amplitudes contribute separately to this sum. On the adjacent unit interval write the solution as its initial linear profile plus the Volterra integral of $(2mR V_\lambda-k_n^2)\psi_a$. The integral has $L^2$ norm at most $(2mR\kappa_n+k_n^2)\|\psi_a\|_2/2$ on that interval. The squared norm of a vector-valued linear profile is bounded below by the smaller eigenvalue of the Gram matrix of $1,z$ on $[0,1]$ times its endpoint data norm. These estimates give the stated uniform lower bound.

Using (1) on both path segments puts the eigenphases in $[\alpha+\eta,\alpha+\pi-\eta]$ for some $\eta>0$ of order $\kappa_n-\kappa$ at fixed parameters. The Hermitian part of $e^{-i(\alpha+\pi/2)}S$ is at least $\sin\eta\,I$. The transmission map $T$ for a given incidence direction is a diagonal block of $S$. For any initial unit meter $\phi$ this proves
$$
|\langle\phi,T\phi\rangle|\ \ge\ \sin\eta .
$$
A retained reference of the meter only tensors the same operator inequality with an identity. On an equal superposition of vacuum and the occupied incoming mode, the coherence between vacuum and the transmitted mode therefore survives with amplitude at least $\sin\eta/2$. The ideal marked instrument kills this term. Ignoring the mark and testing the corresponding off-diagonal bath observable gives a full half-diamond lower bound $\sin\eta/2$. The argument allows reflected amplitude and arbitrary final meter readout.

At $\kappa_n$ the two extremal slabs are exactly the two opposite phases needed for the meter. Taking two fixed meter arms and their equal superposition attains the local ideal at this peak in the bounded class. A smooth profile at the exact peak has a strict potential margin on intervals near the support boundary. Applying the norm estimate there makes both eigenphase inequalities strict for that profile. Thus exact smooth attainment requires a strict peak increase. For the construction choose a common slab width slightly below two at fixed $k_n$. Retune the two heights to their respective resonances, which stay inside any strict peak margin. The [two-parameter smoothing and phase tuning](selector-resonant-fixed-radius-deadline.md#keeping-the-resonances-smooth-and-flat-across-velocity) then gives smooth profiles with the same opposite transmission phases, also flat across a sufficiently narrow velocity band. The semicircle argument applies to the relative generator. In the balanced convention it requires at least $\kappa_n/2$ for each physical generator in a stationary-crossing implementation, and the two-arm construction approaches this coefficient.

## A bound away from the paired momenta

The same comparison can use longer reference slabs. For any $k>0$ take an index $n\ge1$ with $k_n\ge k$ and pad the comparison half-width to $k_n/k$. The original potential is still supported in $[-1,1]$. The two constant comparison profiles on the enlarged interval have consecutive transmission resonances when their peak is
$$
\kappa_{\rm pad}(k,n)=\frac{\pi^2(2n+1)}{16mR}\left(\frac{k}{k_n}\right)^2 .
$$
The same determinant-phase argument gives an obstruction for any $\kappa<\kappa_{\rm pad}(k,n)$. This bound is sharp when $k=k_n$. With the smallest such $n$ its ratio to the ray peak $\pi k/(4mR)$ tends to one at large $k$. At the tuned momenta that ratio is $(n+1/2)/\sqrt{(n+1/2)^2+1/4}$, so the finite-radius reduction is explicit.

Standalone checks compared the scattering derivative from (1) with finite differences on 90 noncommuting matrix layer stacks. The maximum discrepancy was $4.56\times10^{-10}$, and every below-threshold stack satisfied the semicircle bound. A separate check of 240 scalar profiles compared the lifted transmission phase with the mean real Prüfer rotation and verified the ordering between the two constant potentials.
