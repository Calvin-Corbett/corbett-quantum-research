# The direct-tagging threshold in a single-pass bin model

With a hard action cap $\Theta$ in each cell, an ordered single-pass detector can give exact quantum readout once $\Theta$ reaches $\pi/4$. The meter is rotated in opposite directions on vacuum and occupation. If the controlled generator is required to vanish on the total zero-excitation sector, the threshold is $\pi/2$. Below the corresponding threshold, the optimal full marked error is of order $n^{-1/2}$ on $n$ equally weighted bins, and the optimal equal-prior label error is of order $n^{-1}$.

Use the [one-pass bin model](selector-feedback-one-pass-action.md) with one joint vacuum-plus-one-excitation sector and a charged apparatus initially empty. Each gate addresses its own bin and the apparatus, and each bin is processed at most once in fixed order. The action of all controlled Hamiltonians during a bin is capped by $\Theta$ on each history. The norm counts the whole local generator, including any apparatus term in it. The lower bounds permit arbitrary coherent apparatus and intermediate classical feedback. The upper construction below threshold needs one charged slot.

The cap here is per cell and availability ends when that cell is passed. In the [physical moving model](selector-peak-limited-sweep.md), finite-duration fast windows give a cap of this type for a chosen bin realization. The exact threshold proved here is for ordered gates on orthogonal bins.

## Angular bound for the first bin

Write $u=n^{-1/2}\sum_{j=1}^n b_j$ for the occupied codeword. On the normalized input $b_1$, compare the real first-bin gate to an apparatus-only generator matching its action on vacuum. Extend the vacuum restriction to the charged sector with norm at most the original generator norm. In the comparison, $b_1$ stays untouched and the final state is $b_1\otimes\phi$ where $\phi$ is the purified vacuum apparatus output.

The shared [action-clock construction](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock) gives an angle bound as well as the norm bound. For unit vectors use the projective angle $\arccos|\langle v,w\rangle|$. On a common Hamiltonian segment the relative angle grows by at most the integral of the operator norm of the generator difference, by the [quantum evolution length bound](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.65.1697). Common record isometries preserve angles, and the angle has the triangle inequality. The clock argument therefore bounds the first-bin angle by $2\Theta$ for the unrestricted vacuum generator. If the controlled generator on the total zero-excitation sector is zero, the comparison may use zero controlled generator and the bound is $\Theta$. All later gates and record operations are common isometries for the two evolutions, so preserve the bound. Denote it by $\vartheta$ and consider $\vartheta<\pi/2$.

Write $\Psi_1$ for the actual purified output on $b_1$ and $\alpha$ for the vacuum mark-one probability. The component in bin $b_1$ with mark one has norm at most $\sin\vartheta+\sqrt\alpha$: decompose $\Psi_1$ along its comparison vector and the orthogonal complement, then project. Its component in bin $b_1$ with mark zero has norm at least $(\cos\vartheta-\sqrt\alpha)_+$, by taking the overlap with the comparison vector and splitting according to the mark.

On the input $u$, only the input amplitude of $b_1$ can contribute to the final bath mode $b_1$. All other input modes are spectators during the first stage, when the charged apparatus is still empty on those components, and no later gate touches the bin. Thus the above norm bounds on the $b_1$ components scale by $1/\sqrt n$.

For labels this gives a false-negative probability at least $(\cos\vartheta-\sqrt\alpha)_+^2/n$. For the full error $\Delta$, use the norm-one mark-one observable exchanging $b_1$ and the normalized remainder of $u$. Its ideal expectation is $2\sqrt{1-1/n}/\sqrt n$. Positivity bounds its real expectation in magnitude by twice the norm of the early mark-one component, since the total mark-one population is at most one. Therefore
$$
\Delta\ge \frac{\sqrt{1-1/n}-\sin\vartheta-\sqrt\alpha}{\sqrt n},
\qquad
P_{\rm label}\ge \tfrac12\left(\alpha+
       \frac{(\cos\vartheta-\sqrt\alpha)_+^2}{n}\right).
$$
Below threshold these inequalities give the claimed orders. In particular, for sequences attaining vanishing error the lower constants in $\sqrt n\,\Delta$ and $nP_{\rm label}$ are at least $1-\sin\vartheta$ and $\cos^2\vartheta/2$, respectively. Exact full readout at any finite $n$ is excluded too: with $\alpha=0$ it requires bin-one mark-one norm $1/\sqrt n$, larger than the first-bin angular bound.

## Balanced direct tagging at threshold

Let $P_j$ be the bath occupation projector for bin $j$, and take a neutral two-state meter with Pauli generator $Y$. In bin $j$ apply
$$
\exp[-i(\pi/4)(2P_j-I)\otimes Y] .
$$
This has action $\pi/4$. The term proportional to the identity on the bath acts only on the apparatus. Each vacuum spectator rotates by $-\pi/4$, and the occupied component in its own bin rotates by $+\pi/4$ instead. The generators commute across bins. At the end, every occupied component has the same meter state, at relative angle $\pi/2$ to the final vacuum meter state if the initial meter state $\phi_0$ satisfies $\langle\phi_0|Y|\phi_0\rangle=0$. Reading these two states gives the exact marked instrument and preserves the occupied wave and any reference.

Under the zero-vacuum-generator convention use the controlled rotation $\exp[-i(\pi/2)P_j\otimes Y]$ at each bin instead. The vacuum is stationary and the occupied meter state is orthogonal. This reaches the $\pi/2$ threshold of that convention.

Below threshold, use a fixed number of early bins to build a slot reserve, with the number depending on $\Theta$ and independent of $n$. The [weak-gather recurrence](selector-peak-limited-sweep.md#build-a-small-reserve-with-bounded-angles) with initial angle $\theta_0<\Theta/4$ builds a stored amplitude $s$ with $s\sqrt n$ tending to $\cot(\theta_0/2)$ as the number of startup bins grows. Choose the number so that $2\arctan(1/(s\sqrt n))\le\Theta$. Later bins can then be gathered for a final charge label, or relayed without changing their emitted amplitude for full marked readout. Only the fixed startup block and the stored reserve can differ from the ideal output. Their weight is $O_\Theta(1/n)$, giving label error $O_\Theta(1/n)$ and full error $O_\Theta(n^{-1/2})$.

## Connection to a physical fast window

The balanced gate uses the [finite-duration interaction-picture pulse](selector-peak-limited-sweep.md#make-the-interaction-picture-rotation-over-a-finite-window) by replacing $P_j$ with the projector onto the local restriction of the freely evolving bin. Its identity term remains an apparatus operation. For the same pulse-window schedule, this reduces the sufficient peak for direct tagging by a factor of two relative to the controlled rotation with zero vacuum generator. Once these fixed angles fit, the [shifted-grid construction](selector-shifted-bins-joint-scaling.md#stronger-peaks-can-use-direct-tagging) controls the remaining physical localization error. [A smooth traveling potential](selector-traveling-potential-threshold.md) gives a sharp physical coefficient for straight, position-diagonal neutral control. A sharp threshold for general spatial controls with storage and ray holds remains open.

Standalone checks evaluated the capped startup reserve and the first-bin lower constants for four subcritical angles. They also verified the relative marker orientation for balanced gates through 65,536 bins.
