# What is lost when emitted radiation becomes a classical record?

A decaying atom can transfer its quantum information into outgoing radiation. A photon counter can make a record of that radiation, while a phase-coherent receiver can absorb it and recover the information. Those operations have different limits even with the same collection efficiency. The limits below apply to an arbitrary input qubit, including one entangled with an untouched reference. Here the question about an actual event is whether an exact record has already replaced the quantum state of the accessible radiation before the receiver chooses how to use it.

## Continuous emission with finite collection

Let $s$ be the probability that an initially excited atom is still excited, $c$ the probability that its excitation is in an accessible field mode, and $\ell=1-s-c$ the probability that it is in inaccessible radiation. For vacuum inputs and one excitation, the isometry in the atom, accessible field, and lost field, in that order, is

$$
|0\rangle\mapsto|000\rangle,\qquad
|1\rangle\mapsto\sqrt{s}|100\rangle+\sqrt c|010\rangle+\sqrt\ell|001\rangle .
$$

The phases here can be built into the mode definitions. In a Markov model with lifetime $T_1$, the packet up to time $t$ has emission amplitude $T_1^{-1/2}e^{-\tau/(2T_1)}$ for $0\leq\tau\leq t$. Its squared norm is $1-e^{-t/T_1}$. A field receiver with constant collection efficiency $\eta$ gives $s=e^{-t/T_1}$ and $c=\eta(1-s)$. The model assumes the accessible excitation can be captured coherently in its known mode. Extra noise that entangles the packet with other degrees of freedom calls for a different calibrated channel.

Write $F$ for entanglement fidelity with the identity qubit channel, measured by initially entangling the atom with a reference. All outcomes count. The exact maxima in this model are

$$
\begin{aligned}
F_{\rm coherent}&=\frac{(1+\sqrt{s+c})^2}{4},\\
F_{\rm classical}&=\frac{(1+\sqrt s)(1+\sqrt{s+c})}{4},\\
F_{\rm count}&=\frac{(1+\sqrt s)^2+c}{4}.
\end{aligned}
$$

The first permits a joint quantum operation on the atom and the accessible packet. The second permits any field POVM followed by an arbitrary trace-preserving quantum operation on the atom conditioned on the classical result. The third fixes the field readout to photon number. With full collection the classical and counting limits agree, recovering the qubit result of [Memarzadeh, Cafaro and Mancini](https://doi.org/10.1088/1751-8113/44/4/045304). Partial collection generally makes the field measurement basis relevant. The gap between coherent and classical recovery is strictly positive for $c>0$. It comes from the amplitude shared by the atom and the collected packet.

## Optimization

Any field POVM can be refined to rank-one elements because having the refined result available cannot reduce the optimum. For an element with coefficients $u,v$, the two atomic operators (lost field vacuum or one photon) are

$$
M=\begin{pmatrix}u&v\sqrt c\\0&u\sqrt s\end{pmatrix},
\qquad N=\begin{pmatrix}0&u\sqrt\ell\\0&0\end{pmatrix}.
$$

A branch phase and a change of qubit phase let us take $u,v\geq0$ for the optimization. The completeness conditions include $\sum u^2=\sum v^2=1$. Let $A=u(1+\sqrt s)$ and $B=v\sqrt c$. For a real unitary $U=\left(\begin{smallmatrix}a&-b\\b&a\end{smallmatrix}\right)$ with $a,b\geq0$, the branch score before dividing by four is

$$
X^2+Y^2=(Aa+Bb)^2+u^2\ell b^2,\qquad X=\operatorname{tr}(UM),\quad Y=\operatorname{tr}(UN).
$$

Maximizing gives the top eigenvalue $\lambda$ of the real two-by-two matrix with diagonal $A^2,B^2+u^2\ell$ and off-diagonal $AB$. A dual certificate makes this an upper bound even for nonunitary feedback. Set $H=U^\top(XM^\top+YN^\top)$ at the maximizing $a,b$. The eigenvector equation makes $H$ symmetric. It has trace $X^2+Y^2$ and determinant $X^2u^2\sqrt s$, hence it is positive definite in the interior. With column-stacked recovery operators let $W$ have columns $\operatorname{vec}(M^\top)$ and $\operatorname{vec}(N^\top)$. The recovery score matrix is $WW^\top$. By construction

$$
(H\otimes I)\operatorname{vec}(U)=W(X,Y)^\top .
$$

Thus $W^\top(H^{-1}\otimes I)W$ has eigenvalue one along $(X,Y)$. Its second diagonal entry is $u\ell a/X\leq1$ because $X=u(1+\sqrt s)a+Bb$ and $\ell\leq1$. Since $X>0$, that entry is a mixture with strictly positive weight on the other eigenvalue, proving that the other eigenvalue is at most one. Therefore $H\otimes I\succeq WW^\top$. For a trace-preserving recovery the partial trace over the output of its Choi matrix is $I$, so its score is at most $\operatorname{tr}(H)=\lambda$. The unitary attains it. Boundary cases follow by continuity of the scores optimized over the compact set of qubit recoveries.

For $u>0$, use $x=v^2/u^2$ and $\alpha=(1+\sqrt s)^2$. The score per $u^2$ is

$$
g(x)=\frac{\alpha+\ell+cx+\sqrt{c^2x^2+2c(\alpha+\ell)x+(\alpha-\ell)^2}}{2}.
$$

It is concave for $x\geq0$. The square-root term has second derivative with sign given by $-16c^2\alpha\ell$. The completeness conditions then bound the summed branch score by $g(1)$. A photon-only element $u=0$ is included by continuity using the perspective $u^2g(v^2/u^2)$, which tends to $cv^2$. A measurement in the field basis $(|0\rangle\pm|1\rangle)/\sqrt2$ achieves the bound with opposite feedback phases. Using $c+\ell=1-s$ gives $g(1)=(1+\sqrt s)(1+\sqrt{s+c})$. Number measurement instead gives $\alpha+c$. To find the coherent optimum, rotate $\sqrt{s}|10\rangle+\sqrt{c}|01\rangle$ into one qubit excitation in the accessible system. This leaves a single ordinary amplitude-damping channel with survival $s+c$. The same optimization with no further field access proves that the identity recovery on that channel is optimal.

## Connection to measurements

Naghiloo et al. measured $T_1=430$ ns, Ramsey time $830$ ns and homodyne efficiency $0.30$ in their spontaneous-emission experiment. Taking $0.30$ as an effective mode transmissivity in this model gives $F_{\rm coherent}=0.763$, $F_{\rm classical}=0.702$ and $F_{\rm count}=0.693$ at one lifetime. These are predictions for a matched coherent-storage and recovery experiment using their calibration values. Homodyne detection alone cannot establish the efficiency of such a memory. [Mapping quantum state dynamics in spontaneous emission](https://doi.org/10.1038/ncomms11527)

Kurpiers et al. actually absorbed a propagating microwave packet into a remote qubit and measured transfer-process fidelity $0.8002\pm0.0007$ to the identity using six input states. If the flight link alone carried the input, replacing that entire link by a classical readout followed by preparation at the receiver would make the transfer channel entanglement-breaking and its identity process fidelity at most $1/2$. More generally, let the normalized Choi state have a positive component of weight $f$ arising from runs in which the entire link was replaced by such a classical record. That component is separable across reference and receiver, so $F\leq1-f/2$ and the reported central fidelity gives $f\leq0.3996$. This uses the published calibrated reconstruction, with no shared entanglement or other quantum carrier in the proposed classical replacement. It is a constraint on an exact record across the link and does not assign a time within the shaped pulse. [Deterministic quantum state transfer and remote entanglement using microwave photons](https://doi.org/10.1038/s41586-018-0195-y)

A direct test would store the whole accessible packet before choosing number readout, phase-sensitive readout with feedback, or coherent recombination with the atom. Calibrate $s,c$ and use an untouched reference or equivalent process tomography for all runs. A hypothesis that replaces the packet by a classical outcome on an input-independent fraction $f$ of runs with the same $s,c$ predicts $F\leq(1-f)F_{\rm coherent}+fF_{\rm classical}$, even if those runs are flagged for the recovery. If the proposed event is literally a vacuum-versus-photon projection, $F_{\rm count}$ can replace $F_{\rm classical}$. An unread field-number projection has the same channel as an equal mixture of identity and a field phase flip, so a loss of fidelity alone cannot establish that an actual selection occurred. The recovery comparison can exclude a complete earlier record under its calibrated premises.

## Reproduction

Run `python fluorescence_recovery_check.py` with NumPy and CVXPY with Clarabel. It checks the dual bounds for random field POVMs, independently optimizes trace-preserving branch recovery with semidefinite programs, and evaluates the published calibration and process fidelity.
