# Delayed selector readout with an always-on bath

The [interactive two-lab reader](selector-interactive-reader.md) specifies a mark and conditional bath state at a fixed cut. A delayed physical implementation must also specify what the bath does while messages travel and which state is returned at delivery. In a two-site continuous-time walk, bounded local pulses can load the cut into isolated memories and release the result later while the bath hopping stays on. The occupied state returned at delivery can be the state that the free bath would have reached by that time. The required entanglement then depends on both the input and delivery weights. The same finite bath also admits a single local pointer protocol with zero shared entanglement when the hopping is used coherently during the readout itself.

## What changes if the excitation is left in the bath

Let the one-excitation Hamiltonian be $H_b=g(|10\rangle\langle01|+|01\rangle\langle10|)$, with $g>0$, and take the vacuum stationary. Keep the two resource qubits isolated from $H_b$. Start the original interactive reader on the input $u=\sqrt p\,|10\rangle+\sqrt q\,|01\rangle$, where $q$ is the weight at Bob for this calculation. After Alice's first outcome zero, the conditional vacuum has Bob local state $|0,0\rangle_B$ in his bath and meter. The occupied input has two terms, one with Alice's excitation and both meters one, the other with Bob's excitation and both meters zero.

If the occupied state evolves for a message delay $\tau$, the latter term acquires amplitude on the Alice excitation with Bob bath vacuum and meter zero. On the occupied input and conditional on Alice's first outcome, Bob's probability on $|0,0\rangle_B$ is $q\sin^2(g\tau)$. Bob's reduced state is diagonal in the local bath and meter occupation basis because the corresponding Alice states are orthogonal. The minimum equal-prior error for any Bob-only mark at that stage is therefore
$$
\epsilon_{\rm Bob}=\frac q2\sin^2(g\tau).
$$
This is an obstruction for that timing of the original protocol, even if Bob changes his local measurement. The live hopping is a quantum interaction across the cut and can be used as a resource in other protocols.

## Finite local loading and release pulses

Give Alice and Bob one local memory site each, with no hopping between the memories. Work on vacuum and single excitation of the four sites. The free Hamiltonian $H_0$ acts as $H_b$ on bath sites and as zero on the memories. The added controls are local exchanges of equal strength $\kappa(t)$ between each bath site and its memory. No control changes the bath hopping $g$.

In the symmetric and antisymmetric spatial modes, indexed by $\xi=+1,-1$, the bath and memory amplitudes obey a two-level Hamiltonian
$$
H_\xi = \frac{\xi g}{2} I + \kappa(t) X + \frac{\xi g}{2} Z
$$
with Pauli matrices in the ordered bath, memory basis. Apply $\kappa=+g/2$ for time $t_p=\pi/(\sqrt2\,g)$, then $\kappa=-g/2$ for the same time. The reduced rotations each have angle $\pi/2$ in the unitary exponential. Their product in temporal order, after removing the scalar phase, is
$$
\left[-i\,\frac{-X+\xi Z}{\sqrt2}\right]
\left[-i\,\frac{ X+\xi Z}{\sqrt2}\right]
=-i\xi Y .
$$
The full scalar phase of the pulse pair is $\exp(-i\xi g t_p)$. Thus on this pair of modes the pulse pair maps bath to memory with amplitude $\xi e^{-i\xi g t_p}$ and memory to bath with amplitude $-\xi e^{-i\xi g t_p}$.

Let $t_w=(3\pi/2-\pi/\sqrt2)/g$ and leave the bath hopping by itself for duration $t_w$ before the loading pulse pair. The additional phase on the bath makes the combined loading amplitude $i$ in both spatial modes. This loads the state at the start of the waiting period into the two local memories with no spatial change and with the physical bath in vacuum afterward. For release, apply the same pulse pair and wait $t_w$ afterward. The combined release amplitude is $-i$ in both spatial modes and places the state in the bath. Both maps also preserve vacuum. Local number phases can remove the common one-excitation phases if needed.

The controls are piecewise constant and bounded, and all state evolution in these windows is continuous in time. Throughout the interval between loading and release the bath Hamiltonian still acts, and its vacuum factor stays stationary. The isolated memories and local pointers are available for the [interactive LOCC reader](selector-interactive-reader.md). Its filters and projections can also be dilated by bounded local pointer couplings. For example a local projection $P$ controls a pointer-qubit rotation of angle $\pi/2$, which sends the corresponding component to an orthogonal pointer basis state. The local filter of the reader is a pointer rotation with occupation-dependent angles. Classical replies are sent after their respective pointer readouts. A fixed delivery time can be chosen by padding shorter branches with idle time.

## Returning the freely evolved conditional state

Write $u_0$ for the input excitation at the start of loading and $u_1=U_b(T,0)u_0$ for the free excitation at the fixed delivery time $T$. Let $p_i=1-q_i$ and $q_i$ be the larger and smaller squared Schmidt coefficients of $u_i$ across the two labs. The target marked maps on the input code have Kraus operators
$$
K_0=|v\rangle\langle v|,\qquad K_1=|u_1\rangle\langle u_0|.
$$
After loading, the local memories carry the full input code, including any entanglement with an external reference. One implementation measures the two stored occupations, exchanges the results, and prepares $u_1$ from a pre-shared pair with the Schmidt coefficients of $u_1$ on occupied outcomes. On zero outcomes it releases vacuum. The fine location outcomes on occupied input multiply the same reference component by scalars. After release the marked output is therefore the specified instrument on all reference-extended inputs.

There is also a lower-cost upper bound in part of the parameter space. If $q_1\le q_0$, the interactive reader can first recover the occupied memory state $u_0$ with a $(2/3,1/3)$ auxiliary pair. It can then convert $u_0$ to the desired $u_1$ in the memories by [Nielsen's majorization theorem](https://arxiv.org/abs/quant-ph/9811053), followed by release. Thus the available upper bounds in the isolated-memory stage are
$$
E_{\min}(q_0,q_1)\ \le\
\begin{cases}
 h_2(\min\{q_1,1/3\}), & q_1\le q_0,\\
 h_2(q_1), & q_1>q_0 .
\end{cases}
$$
This uses a known input and delivery code. The full bath need not remain in its target conditional state during the delayed readout. The construction specifies the earlier mark and the later bath state.

## The cost of delivering a more entangled excitation

Suppose the computation between loading and release is LOCC on the isolated memories, with an independent pure resource. Let $s=1-\lambda_{\max}$ be its Schmidt tail. On the coherent input $\sqrt{1-z}\,v+\sqrt z\,u_0$ the largest squared bath Schmidt coefficient is
$$
x_0(z)=\frac{1+\sqrt{1-4p_0q_0z^2}}2 .
$$
After the ideal readout the occupied mark has probability $z$ and bath Schmidt tail $q_1$. The second Schmidt-tail monotone therefore gives
$$
1-(1-s)x_0(z)\ \ge\ zq_1
$$
for all $z\in[0,1]$, by the [pure-state ensemble result](https://arxiv.org/abs/quant-ph/9903054). The interior minimum of $(1-zq_1)/x_0(z)$ solves $q_1 x_0(z)=2p_0q_0z$, with $z_*=2q_1/(q_1^2+4p_0q_0)$. When this point lies beyond the interval the optimum is $z=1$. For $q_0>0$ this gives
$$
s\ \ge\
\begin{cases}
 q_1^2/(4p_0q_0), & q_1\le2q_0,\\
 (q_1-q_0)/p_0, & q_1\ge2q_0 .
\end{cases}
$$
At $q_0=0$ the second branch gives $s\ge q_1$ by testing $u_0$ alone. This matches the preparation upper bound, so starting with a localized excitation costs exactly $h_2(q_1)$ ebits in the isolated-memory architecture. A protocol which lets the live bath supply coherent propagation is outside that cost assumption.

A second bound follows from the [product-resource overlap argument](selector-distributed-feedback-cost.md#sharp-small-tail-cost-with-arbitrary-early-interaction). Replace the pure auxiliary resource by its leading product vector. Its false-positive weight on vacuum is at most $s$, and its overlap with the occupied mark and output $u_1$ on input $u_0$ is at least $1-s$. The determinant bound on product Kraus operators gives total unnormalized negativity at most $\sqrt{p_0q_0s}$ on the occupied marked branch. An output overlap with $u_1$ is at most $p_1$ times the branch weight plus $2\sqrt{p_1q_1}$ times that negativity. Consequently
$$
s+2\sqrt{p_0q_0p_1q_1}\sqrt s\ge q_1 .
$$
Each tail bound also gives a binary entropy lower bound by Schmidt majorization. In particular as both cut weights vanish, the leading entanglement cost for this architecture is $h_2(q_1)$, even when the input and delivery tails vanish at different rates.

A standalone finite-dimensional check verified the loading and release maps and the delivery transport for five hopping rates, with maximum residual below $10^{-15}$. The optimized coherent-test formula agreed with numerical minimization over 1,156 input and delivery splits. These results concern the two-site always-on bath and the specified isolated-memory architecture. Implementing the same capture for a transported orbital in an interacting field requires a physical control on that orbital throughout the loading and release windows.

## A live-bath exact reader with one local pointer

When the bath hopping can participate coherently during encoding, the same two-site model admits an exact reader with zero pre-shared entanglement. The excitation can stay in the bath throughout the pulse. Alice uses one local pointer qubit in the state $|+\rangle$, with $Z_{\rm ptr}$ its Pauli $Z$. Apply the Hamiltonian
$$
H(t)=H_b\otimes I_{\rm ptr}+\kappa(t)n_A\otimes Z_{\rm ptr},\qquad
n_A=|10\rangle\langle10|
$$
on the vacuum and one-excitation space. The controlled potential is local to Alice's site and pointer. The hopping $g$ remains active. In a pointer $Z$ sector $z=\pm1$, the Hamiltonian on the one-excitation bath is
$$
H_z=z\kappa I/2+gX+z\kappa Z/2.
$$

Use two constant pulses with durations $t_j=\pi x_j/g$ and strengths $\kappa_j=2g\,y_j/x_j$, where
$$
x_{1,2}=\frac12\pm\frac{3\sqrt3}{4\sqrt{13}},\qquad
y_{1,2}=\frac34\mp\frac{\sqrt3}{2\sqrt{13}} .
$$
These positive values satisfy $x_j^2+y_j^2=1$, $x_1+x_2=1$ and $y_1+y_2=3/2$. For each pulse the traceless term evolves by a Pauli rotation with exponential angle $\pi$, so its propagator is $-I$ in either pointer sector. The scalar phase of that pulse is $\exp(-iz\pi y_j)$. Hence after both pulses the occupied sector has pointer evolution $\exp(-i3\pi Z_{\rm ptr}/2)=iZ_{\rm ptr}$ and its bath vector is unchanged. The vacuum sector instead leaves the pointer unchanged. Since the total pulse duration is $\pi/g$, the free bath also returns every one-excitation state to itself up to the common factor $-1$.

Measuring the pointer in $\{|+\rangle,|-\rangle\}$ therefore implements the exact marked instrument followed by the free bath evolution, up to an irrelevant phase on the occupied Kraus operator. This holds on the entire vacuum and one-excitation space with arbitrary reference extensions. It uses the finite revival of the two-site bath. In this construction the cross-cut bath Hamiltonian participates in the readout, whereas the isolated-memory lower bounds count only protocols whose information-bearing memories exchange classical messages. A numerical calculation checked the full marked Choi matrices for 17 hopping strengths, with maximum residual below $1.1\times10^{-15}$.

The [late-start continuum obstruction](selector-late-continuum-readout.md) shows that a bounded local detector cannot recover the earlier mark perfectly after a wavepacket has spread in the infinite walk. It also gives exact early encoding when the detector can control the incident bond phases.
