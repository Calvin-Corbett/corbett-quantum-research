# Completed records under a finer selector

The autonomous detector's completed-record limit survives adding arbitrarily fine finite position labels for the clock and field to the Bell selector. The probability that a declared word changes later keeps the same bound, independent of the number of added cells. The timing of jumps during a write can still depend on the hidden position or other finer information. Agreement of endpoints and even agreement of the signs of all currents leave that timing freedom.

This extends the [completed-record selector](selector-autonomous-completed-record-law.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Bell's current formula already applies to positive operator-valued measures (POVMs), including smeared positions. The estimates here use the physical detector's position-diagonal write interactions and give a separate criterion for projecting finer jump times to a tape process. [Dürr, Goldstein, Tumulka and Zanghì, §§2.5 and 3.9](https://arxiv.org/abs/quant-ph/0303056), [Georgii and Tumulka](https://math-mprf.org/journal/articles/id1033/).

## 1. Finite position labels on the same Hamiltonian

Fix the optical resolution $h$, the autonomous Hamiltonian, the clock initial state and an offset fiber. An offset fiber fixes the read-only in-bin coordinates as in the preceding construction. Keep the same orthogonal tape sectors $P_\gamma$. In each physical configuration sector let $z$ denote the clock coordinate and the unordered guide, spatial and pointer coordinates of the particles. Choose a finite nonnegative partition of unity $m_\ell(z)$ on those coordinates. A partition with smoothly overlapping cells gives position labels. Symmetric products of one-particle windows also give occupation labels for unordered particles. One can label sectors with up to a chosen finite particle number in detail, and use an overflow label on the rest. The labels can distinguish spatial or guide occupations without imposing a particle-number cutoff on the quantum evolution.

Take bounded first derivatives on the finitely many resolved sectors, with a constant multiplier on overflow. Set
$$
 E_{\gamma,\ell}=P_\gamma m_\ell .
$$
These are finite positive effects with $\sum_\ell E_{\gamma,\ell}=P_\gamma$. Their Born weights are $p_{\gamma,\ell}=\langle\Psi,E_{\gamma,\ell}\Psi\rangle$. The Schrödinger state and physical Hamiltonian stay those of the autonomous device. The effects specify the variables of the jump law.

For labels $\alpha=(\gamma,\ell)$ and $\beta=(\gamma',\ell')$, use
$$
 J_{\alpha\beta}=2\,{\rm Im}\,\mathfrak h(E_\alpha\Psi_t,E_\beta\Psi_t),
 \qquad \lambda(\alpha\mid\beta)=\frac{[J_{\alpha\beta}]_+}{p_\beta}
 \quad(p_\beta>0).
\tag{1}
$$
Here $\mathfrak h$ is the Hamiltonian form. The cutoffs and bounded first derivatives make each $E_\alpha$ preserve its domain. For the kinetic parts this is the product rule, with the clock-dependent internal pointer kinetic weight unchanged by the multiplier. The number form and its relatively bounded interactions are also preserved. Tape projection commutes with the kinetic weights. For each finite choice of effects the form norm of $E_\alpha\Psi_t$ is bounded by a constant times the conserved form norm of $\Psi_t$. The constant can depend on the spatial refinement. A smooth prepared clock and idle vacuum start give a state in the operator domain. Differentiating $p_\alpha$, and using $\sum_\beta E_\beta=I$, yields $\dot p_\alpha=\sum_\beta J_{\alpha\beta}$.

There are finitely many effects and integrable absolute currents at fixed resolution. For completeness, the minimal process can first be run until it hits a node of its Born weight or explodes. The survival integral equation with incoming positive currents gives pre-explosion weights bounded by $p_\alpha$. This bounds the expected number of jumps before killing by the integrated positive current. Also the outgoing rate at a declining weight dominates $[-\dot p_\alpha/p_\alpha]_+$, so a node is reached with zero probability of surviving in that state. Thus there is no killing and the Born weights are equivariant. This construction permits arbitrarily fine position labels at each $h$. It leaves open convergence of their full trajectories as the spatial cells shrink.

## 2. Why the late-word bound is uniform in the cells

Only the tape-writing parts of the Hamiltonian can change a declared word. The clock and guide dynamics and later uses of a word as a control commute with its projection. In a write zone the terms that can change its value are multiplication in $z$, with matrix factors on the written word and possible operators on the unselected emitter or outcome ancillas. This is true of the number-controlled tape writer and of the bounded feedback dilations. The clock support of each write term is the same as in the coarse construction.

Fix a pair of tape words $\gamma'\ne\gamma$ and one writer contribution. Write its position-resolved current as $c_{\gamma'\gamma}(z)\,dz$, including the clock-zone mask, all occupation weights and the internal matrix element. For the refined pair the corresponding current is
$$
 J_{(\gamma',\ell'),(\gamma,\ell)}
 =\int m_{\ell'}(z)m_\ell(z)c_{\gamma'\gamma}(z)\,dz .
\tag{2}
$$
Summing the absolute values over $\ell',\ell$ gives at most $\int|c_{\gamma'\gamma}(z)|\,dz$, because the two sums of nonnegative masks each equal one pointwise. The bound uses the local absolute current before integration, where opposite signs can cancel. The same argument works for sharp position partitions wherever their currents are defined.

For the number writer, bound the internal matrix of entrywise absolute values by $\pi\sqrt{D_h}$, where $D_h$ is the largest detector-word dimension. Sum the local bin occupation weights to get $N_j$ for a write into word $j$. The total current for a mature detector word is thus at most $C\sqrt{D_h}\rho_{\rm w}^{-1}\langle 1_{W_j}(Q)N_j\rangle$, with pulse width $\rho_{\rm w}$. For a feedback outcome with a fixed finite alphabet, the bound is $C\rho_{\rm ctl}^{-1}\|1_{W_j}(Q)\Psi_t\|^2$. These are the same bounds that were proved for the tape by itself, now following directly from the position-local writer. The number or fineness of the extra cells does not enter.

Let $\delta_h$ be the uniform vector error from the translating-clock reference. After declaration, all mature write supports lie behind the reference clock packet. Their union therefore has squared physical clock weight at most $\delta_h^2$. The mature zones are disjoint in the program coordinate, and the sixth number moment bounds the total number-weighted tail by $C_T h^{-1}\delta_h^{5/3}$. Integrating the refined positive currents yields the same full-run estimate
$$
 \Pr(\text{any late change of a declared word})
 \le C_T\left[\sqrt{D_h}\,h^{-2}\delta_h^{5/3}
                 +h^{-3}\delta_h^2\right].
\tag{3}
$$
As before, $\delta_h=O_T(h^2)$ suffices for an $O_T(h)$ bound at the apparatus scales. One can let the choice and number of position cells vary with $h$ without loss in (3). On its good event all declared prefixes equal the corresponding terminal tape prefixes. The terminal tape has the Born marginal because summing the refined weights gives $P_\gamma$ exactly. Hence the assembled selected report and terminal emitter test converge in the same sense as before. The conditional emitter state in this statement is taken given the tape report, averaging over the extra fine labels.

The position-diagonal writer is important here. It supplies an integrable absolute current before any position average. The same tape-level bound would apply to a continuous configuration process if it were equivariant and its write transitions used this local current density. The finite construction avoids assuming that such a process exists through all clock, field and particle-number transitions.

## 3. What is required to retain timing during writes

A different comparison concerns the whole tape path, including transitions of unfinished words. Consider a finite refinement with fine states $\beta$ and tape map $\pi$. For $a\ne b$ write
$$
 F_{ab}=\sum_{\pi\alpha=a,\ \pi\beta=b}[J_{\alpha\beta}]_+,
 \qquad J_{ab}=F_{ab}-F_{ba},
 \qquad r_{a|\beta}=\sum_{\pi\alpha=a}\lambda(\alpha\mid\beta).
$$
The aggregate signed current $J_{ab}$ equals the coarse quantum current by summing the effects. The coarse minimal rate is $c_{ab}=[J_{ab}]_+/p_b$, where $p_b=\sum_{\pi\beta=b}p_\beta$. Meanwhile the fine ensemble's mean rate from tape sector $b$ into $a$ is $\bar r_{ab}=F_{ab}/p_b$. Their flux difference is $F_{ab}-[J_{ab}]_+=\min(F_{ab},F_{ba})$. It is symmetric excess traffic arising when fine edges within the same tape pair have both signs.

To compare path distributions, couple the fine and coarse processes while their tape labels agree. Use common jumps into each other tape sector at the smaller of the two intensities. The fine-only changes within its current tape sector need no coarse partner. A mismatch has integrated probability at most
$$
 \int\sum_{a\ne b}\ \sum_{\pi\beta=b}
       p_\beta(t)\,|\,r_{a|\beta}(t)-c_{ab}(t)\,|\,dt .
\tag{4}
$$
At a common tape label, this is the intensity of unmatched transitions, bounded using the unconditional fine weights after dropping the indicator that the coupling has survived. Matching the initial tape label then gives the same upper bound on total variation of the tape-path distributions. Zero-weight sectors make zero contributions. The integrand is bounded above by the sum of
$$
 \sum_{\pi\beta=b}p_\beta|r_{a|\beta}-\bar r_{ab}|
 \qquad\hbox{and}\qquad
 \min(F_{ab},F_{ba})
$$
over the tape pairs. Thus small symmetric excess is only one part of a sufficient history criterion. One also needs small variation of the rates across unresolved configurations, or a separate control of their rates conditioned on the visible history. Equality of all fine outgoing tape hazards with the coarse one is a strong lumpability condition. [Tian and Kannan, Theorem 2.10](https://people.nmsu.edu/jtian/publications/2006-3.pdf).

## 4. Same-sign writes can preserve hidden timing correlations

Let a static binary variable $\alpha$ be in an equal-weight quantum superposition and control two successive writes to separate bits A and B. Both bits start at zero. Within each write window, use a smooth $\sigma_y$ rotation marked by $\alpha$, with angle increasing from zero to $\pi/2$. When $\alpha=0$ the rotation occurs entirely in an early subwindow. When $\alpha=1$ it occurs entirely in a disjoint late subwindow. The choice applies to both bits. The phase schedule is fixed in advance.

In the refinement resolving $\alpha$, this variable stays fixed. Each bit has a single forward jump during its chosen subwindow since its Born weight at one increases monotonically from zero to one. All tape-changing fine currents have the same sign within each tape pair. The two jump-time flags, early or late, therefore agree almost surely. The unrefined minimal tape process has the same individual early and late probabilities, each one half, by its quantum marginal. Between the write windows its tape is deterministically in state $(1,0)$. The coarse process is Markov on those two bits, so the flags in the two windows are independent. Their mismatch has probability one half. Both descriptions end with $(1,1)$ and agree on every one-time tape marginal. The joint timing flags have total variation distance one half. This discrepancy uses variation of the unresolved hazard with zero symmetric excess.

As a separate check of (2), I integrated the signed current density $c(z)=0.3+\sin(2\pi z)+0.35\cos(8\pi z)$ on the unit circle with positive normalized periodic windows. The signed tape current stayed $0.3$. Summing the positive fine-edge currents gave $0.38085,0.47064,0.50013,0.50761$ for $4,8,16,32$ windows, respectively. All lie below the local positive-current integral $0.50990$. This illustrates why the spatial absolute-current estimate used for (3) can be uniform even as cancellation in the integrated tape current becomes less informative.

The completed-record construction thus extends to local position refinements of arbitrarily small cell size. Recovering the whole write-time history requires control of the finer outgoing hazards. A [continuous-position construction](selector-continuous-autonomous-trajectories.md) gives a weak drift-and-jump law at each finite apparatus resolution. Uniqueness and a joint resolution limit for the full microscopic trajectories remain open.
