# A finite control pulse for a point-density reader

The number-preserving release of a clicked particle can be implemented by a pulse of finite duration while the kinetic and Coulomb terms keep acting. A moving pair of local orbitals gives a pulse with integrated operator norm $\pi/2$. On the one-particle benchmark that action is necessary for asymptotically complete transfer. When the initial latency is already of order the probe width, the aperture capture fraction and the control action together give the sharp target probability for a short pulse.

This removes the instantaneous-control assumption from the [point-reader latency result](selector-point-reader-feedback-latency.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The construction uses a bounded, spatially supported, occupation-selective Hamiltonian for each finite probe width. Its peak strength may grow as the width shrinks. The action bound uses the projective speed of a controlled state, as in [Anandan and Aharonov](https://doi.org/10.1103/PhysRevLett.65.1697).

## 1. Tracking a pair of orbitals through a finite pulse

Use the unit three-torus, $\hbar=1$, and a fixed aperture $B_R(u)$ around the exact click location. Let the normalized narrow mode $\varphi_{\epsilon,u}$ be the translate and rescaling of a fixed smooth compactly supported shape. Let $\chi_u$ be the translate of a fixed normalized smooth output packet supported strictly inside the aperture, and let $b_{\epsilon,u}$ be its normalized orthogonalization against $\varphi_{\epsilon,u}$. The difference in norm is $O(\epsilon^{3/2})$. The $H^1$ norm of $b_{\epsilon,u}$ is uniformly bounded, because the overlap is $O(\epsilon^{3/2})$ while the narrow mode's gradient is $O(\epsilon^{-1})$.

On the two-mode occupation space use the self-adjoint operator
$$
G(a,b)=i\sum_{k\ge0}\bigl(
 |0,k+1\rangle\langle1,k|-|1,k\rangle\langle0,k+1|\bigr),
$$
where the two coordinates refer to normalized orthogonal orbitals $a,b$. The pairs are disjoint, preserve total number, and have generator norm one. The unitary acts trivially on all other modes. On the paired vectors $e^{-i\theta G}$ sends $|1,k\rangle$ to $\cos\theta\,|1,k\rangle+\sin\theta\,|0,k+1\rangle$. At $\theta=\pi/2$ this is the required transfer, including an occupied receiving orbital.

Write $U_1(t)$ for the one-particle kinetic propagator and $U_{\rm kin}(t)$ for its second quantization on the fixed sector. Put
$$
G_{\rm mov}(t)=G(U_1(t)\varphi_{\epsilon,u},U_1(t)b_{\epsilon,u}).
$$
Given a nonnegative scalar pulse envelope $\gamma(t)$ and its integral $\theta(t)$ from the time of the click, the reference kinetic-plus-control propagator is exactly
$$
U_{\rm ref}(t)=U_{\rm kin}(t)e^{-i\theta(t)G(\varphi_{\epsilon,u},b_{\epsilon,u})}.
\tag{1}
$$
Its instantaneous control is $\gamma(t)G_{\rm mov}(t)$. Let the envelope vanish during a latency $\tau_\epsilon$ and act during a duration $\sigma_\epsilon$, with $d_\epsilon=\tau_\epsilon+\sigma_\epsilon$. For full transfer choose $\int\gamma=\pi/2$, for instance $\gamma=\pi/(2\sigma_\epsilon)$ during the pulse.

An aperture-supported control is obtained by multiplying both moving orbitals by a fixed smooth cutoff equal to one on the original supports and zero outside the aperture, then orthonormalizing. If $\zeta$ is this cutoff, the kinetic commutator gives
$$
\|(1-\zeta)U_1(t)\varphi_{\epsilon,u}\|\le C t/\epsilon,\qquad
\|(1-\zeta)U_1(t)b_{\epsilon,u}\|\le C t .
$$
For example, write $(1-\zeta)U_1(t)\varphi$ as a commutator on a state initially inside the region where $\zeta=1$. The commutator with the kinetic generator is first order and $U_1$ preserves $H^1$. On a fixed $n$-particle sector, $G(a,b)$ is locally Lipschitz in the two orthonormal orbitals in operator norm. One can align two nearby pairs by a one-particle unitary $W$ with $\|W-I\|$ of order their norm difference, and conjugate by its second quantization, whose distance to $I$ is at most $n\|W-I\|$. Thus the localized generator differs from the moving generator by $O(d_\epsilon/\epsilon)$ for $d_\epsilon=o(\epsilon)$. The resulting pulse has norm $\gamma(t)$ and stays inside the aperture.

The controls depend on the moving mode shape. The free derivative of $\varphi_{\epsilon,u}$ has norm $O(\epsilon^{-2})$ and that of the orthogonalized packet is bounded by the same estimate. The smooth aperture cutoff and the orthonormalization preserve this order for the generator on the fixed sector. Replacing the generator by samples separated by $\Delta$ therefore adds at most $O(\Delta/\epsilon^2)$ to the pulse error at bounded integrated action. A sufficient tracking resolution is $\Delta=o(\epsilon^2)$.

## 2. The finite pulse with Coulomb dynamics and continued readout

For the first count, the [narrow-mode comparison](selector-point-reader-number-preserving-release.md#2-identification-of-the-point-jump-and-the-full-process) replaces the click vector by $a^\dagger(\varphi_{\epsilon,u})\eta(t,u)$ with the appropriate scalar no-click factor, where $\eta(t,u)=a(u)e^{-itH_n}\psi$ for the pre-count input. The error is $O(\epsilon\sqrt E+|S_\epsilon-s|)$ in integrated vector norm on finite form energy $E$. Project the spectator vector onto zero occupancy of the narrow mode as in that comparison. The integrated norm removed is $O(\epsilon\sqrt E)$. The projected spectator vectors have integrated squared $H^1$ norm at most $CE$. In fact the projection is a tensor product of one-coordinate complements, and the extra derivative term is bounded by $\|\nabla\varphi_{\epsilon,u}\|$ times the projected one-coordinate population norm. The latter is $O(\epsilon\sqrt E)$ in the integrated norm by the close-pair Hardy estimate. Here and below $n,T,R$ and the target packet are fixed.

On the ideal reference path (1) the state is a superposition of one free narrow carrier with freely evolving spectators and a broad added orbital with those spectators. The Coulomb multiplication has norm $O(\sqrt E)$ in the integrated vector norm on this path, uniformly in the probe width. For a carrier-spectator term, the localized Hardy inequality can be applied in the spectator coordinate with the carrier position held fixed. Thus it needs no narrow-carrier gradient. The spectator-spectator terms are controlled by the same form norm. In the broad branch the state is $J_{b_{\epsilon,u}}\eta$ after number transfer, and its $H^1$ norm is uniformly bounded by that of $\eta$ because the broad orbital has bounded $H^1$ norm. The relative-coordinate Hardy estimate for this branch is the ordinary Coulomb form estimate used in the [density construction](selector-coulomb-density-point-limit.md).

Duhamel bounds the difference from (1) due to the Coulomb terms during the latency and pulse by $O(d_\epsilon\sqrt E)$. The error due to localizing the pulse generator is bounded separately by its integrated strength times $O(d_\epsilon/\epsilon)$. To justify the comparison, first replace only the localized bounded control by the reference control. Then compare full and kinetic drift on the explicit smooth reference trajectory and extend by form density and the preceding integrated bound. After the pulse, the ideal broad state differs from the instantaneous point release followed by free Coulomb evolution for $d_\epsilon$ by $O((\epsilon+\sqrt{d_\epsilon})\sqrt E)$. This follows from the orbital approximation, spectator projection, and the form-domain small-time bound for the two drift unitaries on the broad state. Combining the comparisons gives, for the first-count record and state after the pulse, a half-trace-norm error bounded by
$$
C\left[(\epsilon+\sqrt{d_\epsilon})\sqrt E+d_\epsilon/\epsilon+|S_\epsilon-s|\right]
\tag{2}
$$
on a normalized input. The same estimate holds with an input reference, and includes the no-count branch. Monitoring is suspended during latency and pulse. A controller with peak norm bound $B_\epsilon$ can use $\sigma_\epsilon=\pi/(2B_\epsilon)$. In particular $\tau_\epsilon=o(\epsilon)$ and $B_\epsilon\epsilon\to\infty$ suffice for this local construction.

One can then resume monitoring and compare complete records through a fixed horizon. In the comparison process, first make the ideal instantaneous release and suspend the probes for the same $d_\epsilon$ after each event. A pulse from the finite process and this suspension return at the same time. Use (2) to telescope their first-count instruments with ideal prefixes. The form-energy bound of the ideal jump sums over ordered event times as $E(C T)^k/k!$, as in the [instantaneous release proof](selector-point-reader-number-preserving-release.md#2-identification-of-the-point-jump-and-the-full-process). This controls the summed replacement errors. Removing the ideal suspensions changes the record by at most the bound for a count in those missing intervals. Each interval costs at most $1-e^{-ns d_\epsilon}$, since the ideal no-count map there is just Hamiltonian evolution multiplied by the common survival probability. The expected number of ideal events is finite. A pulse extending past the horizon can be cut off at an additional error bounded by the probability of a count in the final interval of length $d_\epsilon$, using the uniform intensity bound $n^2S_\epsilon$. Thus the full suspended-probe scheme converges to the immediate point-record instrument for fixed initial particle sector and finite form energy. The finite pulse changes the matter during the wait and uses only the already emitted count to select its aperture.

## 3. Sharp one-particle action and aperture bound

Consider a one-particle control starting after the latency $\tau_\epsilon$. Its self-adjoint control Hamiltonian $C_\epsilon(t)$ is supported inside the aperture during the pulse, meaning $C_\epsilon(t)=P_{R,u}C_\epsilon(t)P_{R,u}$. The pulse duration is $\sigma_\epsilon=o(\epsilon)$, and its action obeys $\int\|C_\epsilon(t)\|dt\le A_\epsilon$ with $A_\epsilon\to A<\infty$. Let $\tau_\epsilon/\epsilon\to\lambda\in[0,\infty]$ with $\tau_\epsilon\to0$, and use the aperture probability $p_R(\lambda)$ of the [latency calculation](selector-point-reader-feedback-latency.md). The best limiting probability of ending in the fixed packet $\chi_u$ is
$$
p_R(\lambda)\,\sin^2\!\bigl(\min(A,\pi/2)\bigr).
\tag{3}
$$

For the upper bound, split the state at the start of the pulse using smooth interior and exterior cutoffs with fixed margin from the aperture boundary. The omitted shell can be made arbitrarily small after the point limit because the limiting spread has zero boundary weight. The exterior part has gradient norm $O(\epsilon^{-1})$ at every fixed margin. Over duration $\sigma_\epsilon=o(\epsilon)$ its free amplitude inside the aperture is $O(\sigma_\epsilon/\epsilon)$ by a smooth-cutoff commutator. Duhamel bounds the action of the local control on that exterior part by $O(A_\epsilon\sigma_\epsilon/\epsilon)$. The part freely propagating outside has vanishing overlap with the fixed target.

For the normalized interior part, pass to the free interaction picture. Its initial overlap with the backwards free target is $o(1)$ by weak escape of the narrow mode, and the target tends strongly to $\chi_u$. The Fubini–Study angle traversed by the control is at most $\int\|C_\epsilon(t)\|dt$. Hence the final target amplitude for this part is bounded by $\sin(\min(A,\pi/2))+o(1)$. Its norm before normalization tends to $\sqrt{p_R(\lambda)}$ as the shell width is sent to zero. This gives the upper bound in (3).

For the matching pulse, take the normalized smoothly truncated interior mode at the start of control, and the target packet orthogonalized against it. The wave packet derivative bound is $O(\epsilon^{-1})$ and the starting overlap with the fixed target goes to zero. Track both orbitals over the pulse using the local construction of §1 with total angle $\min(A,\pi/2)$. At fixed shell width the localization error is $O(A\sigma_\epsilon/\epsilon)$, and the exterior and the discarded shell have the same controls as in the upper bound. Taking the shell width to zero after the point limit, or choosing a sufficiently slow diagonal sequence of widths, attains (3). A control with total prescribed action at least $\pi/2$ can stop the transfer at this angle. In the full-capture case the minimum action for fidelity tending to one is therefore $\pi/2+o(1)$, and bounded peak strength cannot achieve this on a vanishing pulse interval.

## 4. Checks

I propagated a cosine-squared point probe on a one-dimensional torus with a split-step kinetic evolution and a moving two-mode rotation truncated inside a fixed aperture. The target was an odd finite-width packet, making its initial overlap zero. At $\epsilon=1/512$ and $\sigma_\epsilon=0.005\,\epsilon^{3/2}$, the pulse of action $\pi/2$ with zero latency gave target probability $0.99999990$. With latency $0.16\epsilon$ and a smooth aperture mask, the prepared inside-mode overlap squared was $0.31975$. Actions $\pi/4$ and $\pi/2$ gave target probabilities $0.15908$ and $0.31815$, compared with $0.15988$ and $0.31975$ from the corresponding ideal rotations. The finite mask leaves a margin at the boundary. These checks test pulse propagation and action in the free carrier model. The estimates in §2 keep the Coulomb term in the actual evolution.
