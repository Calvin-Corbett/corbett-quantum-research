# Can a hidden event survive a superposition of measurement choices?

11 December 2026, Chicago · [Earlier event model](event-extension.md) · [Standalone audit](scripts/coherent_choice_audit.py) · [Captured results](results/stdout/coherent_choice_audit.txt)

**A single control qubit leaves a loophole, even with perfect interference.** The earlier scalar model can predict the choice read in Z and still reproduce every projective test of the control. It does so by assigning nonlinear probabilities conditional on the hidden event.

**A separated reference changes the test.** Prepare a coherent choice entangled with a reference, undo the internal choice information and measure the control and reference independently. If the hidden model keeps its predictions when the choice is read out, and if no signaling holds even conditional on the earlier event and the reported signs, perfect recovery rules it out. A finite chain suffices. This second argument assumes no conditional quantum state.

The hidden event is hypothetical. Neither ordinary no signaling after averaging over that event nor the quantum circuit alone establishes the two extra requirements. This is a proof and numerical test of models, with no new experimental data, physical selection mechanism or priority claim.

## 1. What is in superposition?

Start with S in $|+\rangle$ and a blank marker M. The controlled flip of the earlier note gives $(|00\rangle+|11\rangle)/\sqrt2$. The proposed hidden sign E occurs after marking. A control C then selects between **two implementations of the same coarse measurement** on S. Its path sign is $U=+1$ for B (bit 0) and $-1$ for A (bit 1). Try C in $|+\rangle$ first, then use $(|00\rangle+|11\rangle)_{CR}/\sqrt2$ with R left alone. In the latter case coherence belongs to the pair. C alone is maximally mixed.

Use the original parameters $a=1/3$, $b=1/2$, $\eta=25/27$ and $m_i=a d_i+bz$, where the three planar unit vectors $d_i$ are 120 degrees apart and z is the Z axis. Independently choose a marker setting i and report its sign r, with effects $(I+r m_i\cdot\sigma)/2$. As before use transposed effects on S so the visible correlation for a projective S test along n is $m_i\cdot n$. Write

$$
 L_\pm=\sqrt{a^2+(\eta\pm b)^2},\quad
 p_{i,\pm}=(\eta z\pm m_i)/L_\pm,\quad
 \mu=\frac12[(\eta+b)/L_{+}+(\eta-b)/L_{-}].
$$

* A coherently selects one of the six $p_{i,\pm}$ with equal amplitudes, independently of the marker setting. It stores the projective result s and keeps the fine setting in a workspace F.
* B measures Z coherently. It keeps the result with probability $\mu$, otherwise reporting an independent fair sign. Keep a purification of this randomization, including the original Z result when replacing it.

Read or copy s and r before the last analyzer choices. They can be preserved throughout. Leave the path and workspace coherent until the chosen test. This circuit has a fixed causal order. All controlled operations can act in fixed particle-number sectors of degenerate logical registers, including work bits and copies. A model of switching energy, dissipative reset and a laboratory detector would need further physics.

### Explicit alignment and the private-copy control

For each s the two maps into F have six rows. The rows of $W_{A,s}$ are the six normalized measurement bras divided by $\sqrt6$. The nonzero rows of $W_{B,s}$ are $\sqrt\mu\langle s_Z|$ and the two computational bras multiplied by $\sqrt{(1-\mu)/2}$. Hence

$$
 W_{A,s}^\dagger W_{A,s}=W_{B,s}^\dagger W_{B,s}=D_s^2=(I+s\mu Z)/2.
$$

Complete the orthonormal columns of each $W_{u,s}D_s^{-1}$ to a unitary. Apply its inverse on F controlled by path and s. Both maps now give the same padded $D_s$. This works on entangled inputs, preserves s and keeps the input-dependent residual state. It erases the arm difference in F without mapping orthogonal inputs to a single state. Forgetting F without alignment can give a very different fringe. The explicit row convention in the audit gives about 0.103 unaligned visibility for the original example. That number depends on implementation and phases.

A private copy outside the alignment leaves tag states with overlap V after a known phase correction. An orthogonal copy gives $V=0$. A fully reversed copy gives $V=1$. This model assumes that the only imperfection is that path tag, independent of s, r and the signal. Misalignment, loss and other noise need separate checks. After alignment, for every pre-announced r,s, the single control has state $(I+VX)/2$. The two-register version has

$$
 \rho_{CR}=\tfrac12(|00\rangle\langle00|+|11\rangle\langle11|
 +V|00\rangle\langle11|+V|11\rangle\langle00|).
$$

The choice may instead be opened by measuring the path and fine flag in their computation bases. A retained record of the **coarse result** need not harm interference. A retained record of the **arm** does.

## 2. What the earlier scalar model predicts

The [clipped probability construction](event-extension.md) uses $c=(L_{+}-L_{-})/2$, $\delta=(L_{+}+L_{-})/2-1$. For a fine S setting n the probabilities are

$$
 p(e,r,s|i,n)=[1+er c+es f(n)+rs\,m_i\cdot n]/8 .
$$

The calibrated Z correlation is $f(z)=\eta$. The clipped responses average to $F_A=\mu\eta-\delta$ on A and $F_B=\mu\eta$ on B. The visible correlation in each arm is $g=\mu b$. Retain the actual reported signs, define $j=rs$ and $H=Es$. For fixed r,s, the earlier open-arm tables require

$$
 p(H,U|r,s)=\tfrac14(1+H w_j+HU t_j),\quad
 w_j=\frac{\mu\eta-\delta/2+j c}{1+jg},\qquad
 t_j=\frac{\delta}{2(1+jg)} .
$$

This follows by inserting $e=Hs$ in the two arm tables and dividing by $P(r,s)=(1+jg)/4$. Thus H predicts the choice bit in this group with correlation $t_j$. In the original $j=-1$ group this is 0.00233328772, equivalent to success 50.1166644%. This group has probability $(1-g)/2$ and is announced before the analyzer choices. Both groups are included in the checks.

**What must carry over?** In an open run one can read R in Z and open C,F. This identifies the arm and the fine path. The candidate under test assigns those runs the previous scalar model's joint probabilities, including E. This is a calibration premise about the event in a physical context. If the model changes its hidden calibration upon coherently preparing the randomizers, the earlier value need not hold. Under conditional no signaling, switching from opening C,F to aligning and analyzing them cannot change the remote R-Z marginal at fixed E,r,s. This connects the open test and the chain without assigning simultaneous values to incompatible measurements. An untouched hidden table cannot be inferred from equality of the visible instruments.

## 3. A single superposed choice does not suffice

Fix r,s and abbreviate $w=w_j,t=t_j$. Given H, the required Z mean is $q_H=Ht/(1+Hw)$. The two values lie in $[-1,1]$ and average to zero with weights $(1+Hw)/2$. At control direction n use the conditional sign mean

$$
 V n_x+q_H n_z(1-|V n_x|).
$$

It is odd under reversal, bounded by one and has the correct Z value. Averaging gives $V n_x$ for **every** direction, including unit visibility. This defines a valid scalar sampling rule for the stated menu. The open flag can be sampled from the original conditional table when that readout is chosen. No earlier marginal has to depend on a later setting.

If one assumes an ordinary control qubit conditional on H,r,s, its Bloch vector instead limits the X mean. The exact maximum after mixing the two signs is

$$
 V_{\rm Q}=\tfrac12\sum_{H=\pm1}\sqrt{(1+Hw)^2-t^2}.
$$

Choose each vector in the XZ plane with the specified Z and positive maximal X to attain this. The original negative group gives 0.999995491. Using this bound alone to refute the scalar model would put the quantum-state assumption back in by hand.

## 4. Independent reference test

Announce r,s first. Require free late choices and ordinary positive probabilities. At fixed E,r,s the marginal at each late station must be independent of the other station's choice, including opening versus aligning on the C side. This is **conditional no signaling**. It allows Bell-nonlocal correlations. If E were an available earlier record a violation would be consequential. For an inaccessible E this premise is stronger than ordinary operational no signaling.

Start at R-Z. Alternate R and C analyzer axes along a meridian, ending at the negated starting outcome after an even number N of edges. Each intermediate setting appears twice with the same conditional marginal. For each edge the difference of means is bounded by twice the mismatch probability. Telescoping to the negated start and averaging over H gives the standard [chained bound](readable-noise-bell-tradeoff.md)

$$
 t_j=|\langle H U_R\rangle_{r,s}|\le I_N=\sum_{k=0}^{N-1}P(\text{mismatch on edge }k|r,s).
$$

The final edge includes the sign reversal. For equal spacing $\pi/N$ in XZ the state in section 1 gives

$$
 I_N=N\sin^2(\pi/(2N))+(1-V)N\cos(\pi/N)/4 .
$$

At $V=1$ this tends to zero. The original scalar model already fails at N = 1058 (529 settings per side), the first even equal-step chain to do so. A discrepancy $\epsilon$ in the transported correlation and a total conditional marginal TV budget D around the cycle weaken the test to $t_j\le I_N+D+\epsilon$. The same accounting must include any shift from the open run to the first edge. If hidden conditional no signaling is discarded, one can sample H first, sample the reference Z from its calibrated distribution when asked and draw the other output from the visible conditional law. For pairs without a Z test, sample the visible joint law independently of H. For a single Z test at C use the symmetric rule. At Z,Z the outputs agree. For opening the fine flag, first sample the calibrated open table and use the visible conditional reference law given the path. This keeps visible no signaling while hidden marginals can change with a distant choice. It is a joint sampler with no claim of local dynamics.


## 5. Sharp leakage threshold for the specified tests

For the phase-damped pair and **all local binary projective axes**, the exact largest feasible magnitude of t at fixed w under conditional no signaling is

$$
 \min(1-|w|,\sqrt{1-V^2}) .
$$

This concerns the two late projective tests plus the specified open readout. It makes no claim about arbitrary extra ports or joint operations. The first term is positivity of the open table. For the second write $d=\sqrt{1-V^2}$. For $0<V<1$ use the familiar [Hardy ladder geometry](https://arxiv.org/abs/1204.2982). Take interior Z coordinates $x_k=\tanh(k\,\operatorname{atanh}d)$ for k running from K down to $-K$, positive X coordinates $\sqrt{1-x_k^2}$, and the poles as endpoints. Adjacent interior coordinates x,y obey $y=(x-d)/(1-dx)$, so

$$
 1-xy-V\sqrt{(1-x^2)(1-y^2)}=d(x-y).
$$

The chain cost including the two end edges is $d+(1-d)(1-x_K)$, tending to d. At unit visibility use equal steps. At zero visibility positivity suffices.

**Matching construction.** With the Y coordinate of the second axis reflected, the visible correlator is $K(n,m)=n_z m_z+V n_\perp\cdot m_\perp$ with uniform marginals. For each H choose local means $q_H n_z,q_H m_z$. A binary joint probability table with those means permits correlations in

$$
 [-1+|q_H(n_z+m_z)|,\quad 1-|q_H(n_z-m_z)|].
$$

Mix those intervals with the given H weights. Their averaged endpoints replace $|q_H|$ by t. The visible K falls between them because $1\mp K\ge d|n_z\mp m_z|$. For the minus sign apply Cauchy–Schwarz to the pair $(V,d)$ and $(\sqrt{(1-n_z^2)(1-m_z^2)},|n_z-m_z|)$, whose respective lengths are one and $1-n_zm_z$. Flip m for the other sign. Use the same fractional position within each conditional interval to produce K on average. This gives all settings at once with consistent local marginals and calibrated Z predictions. To include the opening setting at C, draw its full table first and give R mean $U m_z$ conditional on the path. At fixed H,r,s its average is $q_H m_z$ as required. There is no assumption that the conditional tables are quantum realizable.

## 6. A higher-contrast variant and controls

The original marker makes the test extremely fragile. As a separate design keep $\eta=25/27$ and use **one sharp X marker**. Set $a=1,b=0$ and use a single transverse axis X repeated three times in A, so there are only two distinct tilted directions. The previous three-setting compatibility example is no longer being tested. For this variant $c=g=0$, $\mu=\eta/\sqrt{1+\eta^2}$, and clipping $\eta n_z$ to $[-1+|n_x|,1-|n_x|]$ still gives a scalar model with the same Z calibration. Its open gap is $\sqrt{1+\eta^2}-1$. The instrument alignment, control and reference proofs carry over.

| Quantity | Original, opposite reports | Sharp X variant, either group |
|---|---:|---:|
| Required hidden correlation t | 0.002333288 | 0.181421092 |
| Maximum V with conditional quantum control | 0.999995491 | 0.978971153 |
| Maximum V with conditional no signaling on the reference test | 0.999997278 | 0.983405505 |
| First even equal-step N at V = 1 | 1058 | 14 |
| Settings per side at that N | 529 | 7 |

At V = 1 a free-probability linear program on all 49 analyzer pairs for the seven-by-seven design allows at most 0.175504615 for the X variant, below 0.181421092. At V = 0.99 those seven settings allow 0.209627092, **so that particular test stops excluding the model**. Increasing to 14 settings per side gives $I_{28}=0.157588916$, again below the target. The sharp visibility thresholds use unlimited axes. The finite setting counts above refer to a particular design, with no assertion of global optimality.

**Loss check.** Suppose each late detector independently works with probability p and each missing bit is replaced by an independent fair bit. With reference Z calibration subject to that same loss, the test becomes

$$
 p t_j > p^2 I_N+(1-p^2)N/2
$$

for exclusion. For the original design at V = 1 and 2116 edges this requires $p>0.999999448$. For the X variant at V = 0.99 and 28 edges it requires $p>0.999144402$ (rounded). These are **model projections**, not working detector specifications. They assume perfect preliminary heralding and no other errors. Setting-dependent loss, hidden correlations with the missing bits, branch mismatch and phase drift require their own treatment. A normal interference fringe alone does not verify the phase-damped state assumption. A real chain test would estimate each mismatch with uncertainty and include the null trials.

## 7. Prior work, verification and the open question

* [Ionicioiu and Terno](https://arxiv.org/abs/1103.0117) proposed quantum delayed choice. [Kaiser et al.](https://arxiv.org/abs/1206.4348) used entanglement-enabled delayed choice. [Ionicioiu et al.](https://arxiv.org/abs/1406.3963) examined determinism, independence and wave/particle objectivity. Our sign is a candidate calibrated event, with no wave/particle typing or deterministic output premise.
* [Oi](https://arxiv.org/abs/quant-ph/0303178) and [Abbott et al.](https://arxiv.org/abs/1810.09826) discuss interference and implementation dependence of channels. [Interference and noncontextuality](https://arxiv.org/abs/2211.09850) and [wave-particle duality and entropic uncertainty](https://arxiv.org/abs/1403.4687) are related established frameworks. The visibility bound for a conditional quantum control uses ordinary positivity.
* [Barrett, Kent and Pironio](https://arxiv.org/abs/quant-ph/0605182), [Colbeck and Renner](https://arxiv.org/abs/1005.5173) and the [repo's previous chained analysis](readable-noise-bell-tradeoff.md) supply the randomness context. [Portmann, Branciard and Gisin](https://arxiv.org/abs/1204.2982) use the ladder for the local content of pure states. Here it bounds a conditional marginal of a dephased pair. The calculation combines that bound with the inherited event table and an explicit matching family of conditional boxes. No general randomness or Bell theorem is claimed.

Run `OPENBLAS_NUM_THREADS=1 python scripts/coherent_choice_audit.py` in this directory. The existing archive wildcard includes the script. The [stdout](results/stdout/coherent_choice_audit.txt) records software and seed. Checks include two explicit dilations, the marked pair and 24 random inputs per design, four tag overlaps, copy and uncopy, conditional herald states, 70-digit threshold arithmetic, finite ladders, direct density-matrix chain costs, six full-grid linear programs and 80,000 sampled projective axis pairs for the matching tables (including targeted directions). These are synthetic checks of the formulas. Only this new standalone script was executed. No independent review.

**What survived?** The calibrated event can remain hidden if its response changes when the apparatus is coherently controlled, or if the separated outputs are allowed to depend on the distant choice conditional on that event. Visible predictions alone cannot exclude either escape. No rule in this calculation explains why one sign happens. The next useful question is whether the calibration itself can be forced by a physically preserved, independently readable part of E while the control pair is still coherent. Treat a private record of the arm and a partial record of E as different hypotheses. Test the full accessible circuit and the effect of copying on the correlations before using that record as evidence.
