# How long a point-density reader can wait before release

An increasingly sharp density count leaves a narrow matter mode. During any delay before feedback it spreads. On the unit torus a controller confined to a fixed aperture can recover the full first-count state if the delay $\tau_\epsilon$ is $o(\epsilon)$ and the controller tracks the evolved mode. At delay of order $\epsilon$, only a calculable fraction remains recoverable. A pulse matched to the original, undrifted mode needs the shorter scale $o(\epsilon^2)$.

This gives a response-time condition for the [particle-number-preserving point reader](selector-point-reader-number-preserving-release.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The wave-packet spreading regimes on a torus are established. The calculation relates them to an optimal aperture recovery, including an interacting first-count state. See [Trushechkin and Volovich](https://arxiv.org/abs/1304.2332) and [Trushechkin](https://arxiv.org/abs/1607.07572) for the free torus regimes.

## 1. Fraction of the clicked mode inside the control aperture

Use the unit three-torus, $\hbar=1$, particle mass $m_0$, momentum $P=-i\nabla$, and $U_1(t)=e^{-itP^2/(2m_0)}$. Let the normalized count mode be $\varphi_{\epsilon,u}(x)=\epsilon^{-3/2}\varphi((x-u)/\epsilon)$, periodized, with a fixed smooth compactly supported shape $\varphi$ supported in the unit ball. This is the normalized reflected shape of the density probe. Upon the first count, turn off the probes, wait for deterministic latency $\tau_\epsilon\to0$, then allow a number-preserving operation supported inside $B_R(u)$, with $0<R<1/4$ fixed. Outside that aperture it acts trivially. The click time and location $u$ are reported exactly. The delay is uncontrolled evolution, followed by an ideal control operation.

Let $f_{\epsilon,u}=U_1(\tau_\epsilon)\varphi_{\epsilon,u}$, $P_{R,u}$ the one-particle aperture projection, and $p_\epsilon=\|P_{R,u} f_{\epsilon,u}\|^2$. Translational invariance makes $p_\epsilon$ independent of $u$. Write $\lambda=\lim\tau_\epsilon/\epsilon$ when the limit exists in $[0,\infty]$. Then
$$
p_\epsilon\longrightarrow p_R(\lambda)=
\begin{cases}
1, & \lambda=0,\\[2pt]
\displaystyle\int_{\mathbb R^3}
\mathbf 1_{B_R(0)}\big((\lambda/m_0)k\bmod\mathbb Z^3\big)|\widehat\varphi(k)|^2\,dk,
&0<\lambda<\infty,\\[4pt]
|B_R(0)|,&\lambda=\infty .
\end{cases}
\tag{1}
$$
The Fourier transform is unitary and $k$ is the momentum variable of the rescaled shape.

For the proof use $M_\ell=e^{2\pi i\ell\cdot x}$, $k_\ell=2\pi\ell$, and translation $T_a\psi(x)=\psi(x+a)$. The free Fourier propagator gives exactly
$$
U_1(\tau)^\dagger M_\ell U_1(\tau)
=e^{i\tau |k_\ell|^2/(2m_0)}M_\ell T_{\tau k_\ell/m_0}.
$$
At finite $\lambda$, scale positions about $u$ by $\epsilon$. After removing the phase $e^{ik_\ell\cdot u}$, the Fourier moment tends to $\int\overline{\varphi(y)}\varphi(y+\lambda k_\ell/m_0)\,dy$. This is the moment of the wrapped momentum law in (1), including the point limit at $\lambda=0$. At infinite $\lambda$ each fixed nonzero Fourier moment eventually vanishes exactly, because its translation is small on the torus but larger than the probe diameter. The limit is uniform measure on the torus. These are weak limits on the torus, and the aperture boundaries have zero probability in each limit. For finite positive $\lambda$, both the aperture and its complement have positive limiting probability, as the Fourier transform of a nonzero compactly supported smooth function cannot vanish on an open set. Thus $p_R(\lambda)=1$ occurs only at $\lambda=0$.

For one particle, a local unitary can rotate the normalized aperture component of $f_{\epsilon,u}$ into a fixed smooth packet inside the aperture. The exterior component is unchanged. Its weak limit is zero, since $\varphi_{\epsilon,u}$ tends weakly to zero and $\tau_\epsilon\to0$. Compact tests see only the recovered fraction $p_R(\lambda)$. The fixed-aperture probability is exactly invariant under the local operation. On the conditional pure state, the best squared overlap with any specified normalized packet supported inside the aperture is $p_\epsilon$. This also gives the optimal half-trace-norm distance $\sqrt{1-p_\epsilon}$ to that packet.

## 2. Coulomb spectators do not change the recoverable fraction

Use the fixed $n$-particle Coulomb sector and its form bound from the [density instrument](selector-coulomb-density-point-limit.md). At a click at $u$ and time $t$, the unnormalized matter vector is $L_\epsilon(u)K_\epsilon(t)\psi$. By the no-click comparison in the [count-and-removal note](selector-point-density-count-and-removal.md#1-the-first-count-of-the-density-monitor) and the narrow-mode approximation in the [release note](selector-point-reader-number-preserving-release.md#2-identification-of-the-point-jump-and-the-full-process), it can be replaced, in $L^2(dt\,du)$, by
$$
\sqrt{s}\,e^{-nst/2}a^\dagger(\varphi_{\epsilon,u})\,a(u)e^{-itH_n}\psi .
\tag{2}
$$
Here $S_\epsilon\to s>0$ and the initial form energy is finite. Its integrated error is $O(\epsilon\sqrt{E}+|S_\epsilon-s|)$ for a normalized system and reference input of form energy $E$.

During the uncontrolled delay, evolution of the fast carrier separates from the spectator Coulomb evolution in the following norm estimate:
$$
\| e^{-i\tau H_n} a^\dagger(\varphi_{\epsilon,u})\eta
-a^\dagger(f_{\epsilon,u})e^{-i\tau H_{n-1}}\eta\|
\le C_n\tau\,\|(H_{n-1}+c_{n-1})^{1/2}\eta\|.
\tag{3}
$$
To prove it, use $a^\dagger(f)\eta=\sqrt n\,\mathrm{Sym}(f\otimes\eta)$ and compare the full labelled Hamiltonian with the sum of the carrier kinetic operator and $H_{n-1}$. The missing interaction is the Coulomb potential between the carrier coordinate and each spectator. For every fixed carrier position, the Hardy bound in the spectator coordinate is uniform in its center. On the product vector, this bounds the interaction norm by the spectator form norm times $\|f\|$. Apply Duhamel on the smooth domain and extend by form density. No derivative of the narrow carrier appears on the right side. Symmetrization commutes with the full Hamiltonian. The bound includes any untouched reference.

For $\eta=a(u)e^{-itH_n}\psi$, the spectator form energy integrated over $u$ is bounded by $C_n E$ by Fubini and the kinetic form bound. Thus (3) gives a vanishing integrated error even when the carrier kinetic energy diverges. The spectator unitary during the delay can then be dropped at cost $O(\sqrt{\tau E})$ in integrated vector norm. This gives the post-delay state in terms of a fast carrier $f_{\epsilon,u}$ and finite-energy spectators.

Split the carrier as $\sqrt{p_\epsilon}\,q_{\epsilon,u}^{\rm in}+\sqrt{1-p_\epsilon}\,q_{\epsilon,u}^{\rm out}$, where the two unit vectors are its normalized aperture components. Components whose limiting weight is zero can be dropped. Each component of positive limiting weight tends weakly to zero and is a translate of the component at $u=0$. For such a one-particle mode $q$ one has the form inequality $|q\rangle\langle q|\le\|(I-\Delta)^{-1/2}q\|^2(I-\Delta)$. The prefactor tends to zero uniformly in $u$ by compactness of the inverse and its commutation with translation. Hence the spectator state can be projected off both carrier modes at vanishing integrated error. The two resulting carrier branches are orthogonal. The exterior branch has exactly one excitation in $q_{\epsilon,u}^{\rm out}$ and the aperture branch has none.

Any feedback confined to the aperture commutes with exterior-mode occupation, also if its inside action uses a local ancilla. The projection onto nonzero occupation of $q_{\epsilon,u}^{\rm out}$ tends strongly to zero on fixed matter vectors, uniformly in $u$, by the same form inequality and density. Every fixed compact matter test has vanishing operator norm when compressed to that exterior-occupation subspace, and its cross terms with that subspace vanish as well. Thus the exterior branch is lost to compact tests after all such feedback. Its trace weight tends to
$$
(1-p_R(\lambda))(1-e^{-nsT})
\tag{4}
$$
over first counts through $T$. One may subsequently evolve the matter freely for any bounded time depending on the record. The norm-continuous unitary orbit of a compact test over a bounded interval is norm compact, so the same estimate holds uniformly there.

The remaining bound is attainable. Use $q_{\epsilon,u}^{\rm in}$ as the narrow input of the [occupation-transfer unitary](selector-point-reader-number-preserving-release.md#1-the-local-number-preserving-unitary). Its overlap with the fixed target packet goes to zero. Orthogonalize the target packet against that input and transfer the occupied carrier inside the aperture as before. On the inside branch, the output tends in trace norm to the desired finite-width release of the spectator state with the count record, with an overall weight $p_R(\lambda)$. The exterior branch remains outside the scope of compact matter tests. Thus $\lambda=0$ gives convergence of the full first-count instrument in trace norm. When $\lambda>0$, even the best such aperture feedback has a missing fraction given by (4), and no normal limit for the entire count branch. The result applies on an initial fixed particle-number sector and to probes suspended after the first click.

## 3. Why the undrifted transfer has a shorter scale

A fixed transfer matched to the original narrow mode has captured amplitude $\langle\varphi_{\epsilon,u},U_1(\tau_\epsilon)\varphi_{\epsilon,u}\rangle$. In the regime $\tau_\epsilon=o(\epsilon)$, the momentum lattice Riemann sum for this overlap differs by $o(1)$ from
$$
\int |\widehat\varphi(k)|^2
 e^{-i(\tau_\epsilon/\epsilon^2)|k|^2/(2m_0)}\,dk .
$$
On a fixed momentum compact set the sampling error tends to zero because the momentum mesh is of order $\epsilon$, and the phase variation over one interval is of order $\tau_\epsilon/\epsilon$. The smooth probe bounds the tails uniformly. The squared overlap tends to one when $\tau_\epsilon=o(\epsilon^2)$. For positive finite $\tau_\epsilon/\epsilon^2$ its modulus is strictly less than one, since the kinetic-energy distribution has a density. It tends to zero as that ratio diverges, by the Riemann–Lebesgue lemma. Thus there is a window $\epsilon^2\ll\tau_\epsilon\ll\epsilon$ where a fixed undrifted transfer misses almost the entire carrier even though an adapted aperture operation recovers it.

## 4. Checks

I propagated a one-dimensional periodic cosine-squared probe using its Fourier coefficients, with unit mass and aperture interval $[-1/8,1/8]$. These checks isolate the spread of the carrier.

| Probe width $\epsilon$ | Aperture probability at $\tau=\epsilon^{3/2}$ | Undrifted overlap squared at $\tau=\epsilon^{3/2}$ | Aperture probability at $\tau=0.16\epsilon$ | Aperture probability at $\tau=\sqrt\epsilon$ |
|---:|---:|---:|---:|---:|
| $1/128$ | 0.55144 | 0.02500 | 0.32395 | 0.22223 |
| $1/256$ | 0.71984 | 0.01768 | 0.32337 | 0.25082 |
| $1/512$ | 0.87952 | 0.01250 | 0.32341 | 0.25864 |
| $1/1024$ | 0.97751 | 0.00884 | 0.32347 | 0.24874 |

The independently integrated aperture probability for the wrapped momentum law at ratio $0.16$ was $0.323443$. The uniform limit has aperture probability $0.25$. The interacting derivation uses the spectator Hardy estimate and does not rely on this free numerical control beyond the one-carrier propagation.
