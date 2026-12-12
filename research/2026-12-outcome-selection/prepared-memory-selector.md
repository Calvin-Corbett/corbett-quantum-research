# What must a detector prepare before it can give a certain outcome?

12 December 2026 · [Equilibrium work bound](thermal-detector-work.md) · [Energy-sector record capacity](energy-shell-detector-records.md) · [Numerical checker](prepared-memory-selector-check.py)

A detector can write an exact label without exchanging energy with the measured system if it starts with prepared empty states at the same energy. The new cost occurs in the ready preparation. For a finite memory it has a nonzero onset even for an arbitrarily rare exact click. A matched control can then introduce wrong detector reports while keeping the energy, total click probability and source decoherence unchanged. A coherent reversal tests whether a declaration came with an irreversible branch projection. A rule that projects only when the untagged memory can report without error violates the linear mixing of preparations.

## 1. Sharp preparation cost in one finite energy sector

Use $K\ge2$ source sectors with projectors $P_j$ commuting with the source Hamiltonian. Include all accessible memory in a $d$-dimensional sector of fixed energy. The independently prepared state is $\sigma$ and its Gibbs reference in that sector is $I/d$. The interaction $U=\sum_j P_j\otimes U_j$ rotates the memory inside the sector without changing either energy or mixing source labels. An exact detector is allowed to return an inconclusive result. Require a fixed code with the same success probability $q$ for every input eigenlabel, so that conclusive label frequencies for arbitrary mixtures are the Born weights. Extra classical randomization that is correlated with the label encoding and retrievable by the decoder must be counted in the accessible memory dimension. Source-independent thinning of conclusive reports is allowed.

The dimensionless ready free energy in this model is $\beta\Delta F_{\rm ready}=D(\sigma\|I/d)=\log d-S(\sigma)$ for $\beta=1/(k_BT_D)$. This is the preparation's excess free energy relative to the equilibrium memory at the given temperature. It does not include the cost of a particular finite-time reset or readout. Given rank $r$, the previous [support-counting bound](energy-shell-detector-records.md) shows that the fair success cannot exceed the weight of the $k_r$ largest eigenvalues, where $k_r=\min[r,\lfloor(d-r)/(K-1)\rfloor]$. Each reported label must have a private part of its support on which every other label is dark. The budget on those parts follows because the $K-1$ private parts of the other labels must fit in the space outside any one label's support.

For $q>0$ and $d\ge K$, the minimum possible ready resource is

$$
\begin{aligned}
\beta\Delta F_{\rm ready}^{\min}(d,K,q)
 &=\min_{1\le k\le\lfloor d/K\rfloor}\left[\log(d/r_k)+D_{\rm Bern}(m_k\|k/r_k)\right],\\
r_k&=d-(K-1)k,\qquad m_k=\max(q,k/r_k),
\end{aligned} \tag{1}
$$

where $D_{\rm Bern}$ is the relative entropy of binary probabilities. For $q=0$ equilibrium preparation suffices. If $d<K$, no positive fair exact yield is possible in this model.

For the lower bound, take any occupied rank $r$ and put $k=k_r$. At least mass $q$ must be in its first $k$ eigenvalues. Allowing up to $r_k\ge r$ occupied eigenvalues can only raise the maximum entropy at the same constraint. The entropy is maximized by flattening the first $k$ eigenvalues and the remaining $r_k-k$ eigenvalues separately. The optimum mass in the first group is $m_k$, with a uniform spectrum if $q\le k/r_k$. For attainability assign each label a private $k$-dimensional region, plus the common $d-Kk$ dimensions. Prepare the top group on one private region and the other group on the common region. A conditional shift of the private region writes the label. Read its occupied region or declare the common region inconclusive. If $m_k>q$, thin the conclusive reports down to $q$. This reaches (1) with the calibrated label on each accepted trial.

Any positive exact yield consequently costs at least $\log[d/(d-K+1)]$ in $k_BT_D$ units at fixed dimension. The bound is attained for sufficiently small positive $q$ by a uniform ready state on $d-K+1$ levels and one private slot per label. For $d=4,K=2$ the onset is $0.287682,k_BT_D$, half-yield costs $0.346574,k_BT_D$, and full yield costs $0.693147,k_BT_D$. When $q=Kk/d$ is an available dimension fraction, the minimum is exactly $q\log K$ in those units. The memory preparation attains the earlier information lower bound without any energy transfer during the copy. If the gross fresh-memory preparation budget is charged at each independent attempt, the cost per eventual exact label is at least $k_BT_D\log K$ at equal priors and is attained at these fractions. This does not equate gross preparation with unavoidable heat in a protocol that collects or reuses the failed registers. [Sagawa and Ueda, thermodynamic costs of measurement and reset](https://doi.org/10.1103/PhysRevLett.102.250602).

## 2. Change the reliability while matching rate, energy and fringe loss

Let $q=Kk/d$. Place a shared region of size $d-Kk$ beside $K$ equal private regions of size $k$. In the ready state, put population $K/d$ into each state of private region 0, zero into the other private regions, and $1/d$ into each common state. On branch $j$, apply the cyclic displacement by $j$ across the private regions and leave the common region fixed. The decoder reports the region occupied by a count and says inconclusive on the common region. The quantum copy remains coherent until a readout of that decoder. The per-label acceptance is $q$, the memory state averaged over equal source priors is Gibbs, and the mutual information between source and readout equals the preparation free energy from (1) in $k_BT_D$ units.

Next mix a fraction $\delta$ of the uniformly populated sector into the ready state before applying exactly the same gates. For $\delta>0$ this makes all output states full rank. Under each branch, the probability of a declaration is still $q$. On declaration, the error is $\epsilon=\delta(1-1/K)$ and the wrong labels are uniform. The common region remains inconclusive and its probability stays $1-q$. The conditional state of the source after a declaration is generally a posterior over several branches, since no flag has zero likelihood under the others. No other decoder can give any error-free report in this full-rank control.

For every pair $i\ne j$, the relative permutation $U_i^\dagger U_j$ has no fixed points in the private regions and is the identity on the common region. The source fringe coefficient is therefore

$$
\operatorname{tr}(\sigma_\delta U_i^\dagger U_j)=1-q \quad\text{for every }\delta\in[0,1]. \tag{2}
$$

The source's whole nonselective channel and energy statistics are identical across the scan. Conditioned on silence, its coherence remains one because the common-region dynamics are identical. The signal, count-time law and ensemble fringe can therefore all agree between a detector with exact branch flags and a detector with only imperfect reports. The free-energy excess changes continuously with $\delta$:

$$
\beta\Delta F_\delta=q\,[\log K-h_2(\epsilon)-\epsilon\log(K-1)], \tag{3}
$$

where $h_2$ is the binary entropy in nats. This is exactly the mutual information of the equal-prior source and flag. Thus the construction also attains the information lower bound for the symmetric finite-error channel at the same declaration fraction. The empty-support condition required for exact labels is stricter than a measurement of mean free energy or ordinary energy variance.

For example the binary four-state control uses ready populations $(1/2,0,1/4,1/4)$ and a conditional swap of the first two levels. Both versions report on half the trials and leave a fringe coefficient of $1/2$. Four resonant modes with exactly one excitation would implement the degeneracy in principle. A two-mode resonant logical readout and separate erasure flag have been demonstrated. Exact four-mode degeneracy, the controlled cyclic shift and the coherent reversal are parts of the proposed test. [Chou et al., single-excitation cavity memory and erasure readout](https://doi.org/10.1038/s41567-024-02539-4).

## 3. Which first-event laws the control separates

With fresh independent memory probes arriving at a Poisson rate $\nu$, the first declaration has rate $\nu q$ and survival $e^{-\nu qT}$ for both controls. The exact-memory instrument reports branch $j$ with probability $(1-e^{-\nu qT})\operatorname{tr}(P_j\rho)$. In the noisy version the reported conditional weights instead pass through a classical symmetric error channel. The same arrival law and the same lost interference are compatible with a record that has no conclusive branch at all. No rate law of the detector alone decides which branch took place.

Run the controlled copy coherently, keep the register and any flag carrier inside the reversal, and then apply the inverse gate. Calibrate declaration rate, false labels, energy and ordinary fringe visibility on separate runs. For any pair of source labels, initialize a coherent source and reference pair and read a fixed-phase interference observable after the echo. Normalize its signed expectation so full coherence gives $V_{\rm echo}=1$ and complete branch dephasing gives zero. This uses all trials. Applying the inverse as part of the same circuit restores $V_{\rm echo}=1$ under unitary evolution for every memory preparation.

Consider two proposed event rules, each adding an irreversible source projection during that coherent circuit.

- **Exact-flag rule.** Project the source on a declaration only if the memory can give a branch-exclusive flag under its readiness state. At $\delta=0$ the projection kills the private-region contribution, so $V_{\rm echo}=1-q$. Every $\delta>0$ removes all branch-exclusive effects. The rule then predicts $V_{\rm echo}=1$.
- **Declaration rule.** Project the source with the Born weights on a declaration, including when the declaration is noisy. The declared label may then differ from the selected source branch. The common region retains its coherence, so this rule predicts $V_{\rm echo}=1-q$ at every $\delta$. The projection is part of the hypothesized dynamics. Forming the declaration alone by the controlled copy leaves the joint state coherent.

The exact-flag rule fails a preparation-mixing test. For a fixed instrument that acts linearly on the accessible state with the same source and controls, the independent mixture $\sigma_\delta=(1-\delta)\sigma_0+\delta I/d$ gives

$$
V_{\rm echo}(\sigma_\delta)
=(1-\delta)V_{\rm echo}(\sigma_0)+\delta V_{\rm echo}(I/d)
=1-(1-\delta)q. \tag{4}
$$

The second equality uses the exact-flag rule's two endpoint predictions. For $0<\delta<1$ it disagrees with the rule's prediction of full recovery. So a fixed linear local instrument cannot use the kernel of the reduced readiness state by itself as the trigger for irreversible selection. If the device physically accesses a tag that distinguishes the two ways of preparing the memory, the tag is part of its input. For example, a tagged rule may project on declarations from $\sigma_0$ only and give (4) after averaging over tags. That rule uses additional physical information.

With four memory levels, two labels, $q=1/2$ and $\delta=0.2$, the false-label probability among declarations is $0.10$. The echo is $1$ for reversible evolution, $0.50$ for the declaration rule and $0.60$ for the tagged rule that projects only on declarations from the exact preparation. The untagged exact-flag rule predicts $1$ at this mixture and $0.50$ at $\delta=0$, which is inconsistent with (4). The finite-memory construction explains how a detector can form a readable record. The echo tests whether a source projection occurred while the record was still under reversible control.

Run `python prepared-memory-selector-check.py` with NumPy and SciPy. It checks (1) against an independent rank sweep and varied spectra, tests the matched channels for two through four labels, and verifies the recovered coherence and preparation costs.
