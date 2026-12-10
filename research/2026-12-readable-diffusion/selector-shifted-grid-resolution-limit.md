# Shifted clock grids and the limit of passive resolution

A classical record that answers every one of $m$ evenly shifted time grids of width $\Delta$ also gives the time-bin counts at width $\delta=\Delta/m$. This holds for the whole finite count train, including multiple arrivals in each bin. In the Gaussian private-clock example, an individual coarse read can have vanishing disturbance while the joint read is almost maximally disturbing. For a fixed nonvacuum normal state, exact passivity for a dense family of grid shifts is impossible when the receiver can test the outgoing field coherently within each number sector.

This gives a resolution condition for the continuum selector in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The relevant partition is the finest one recoverable from the entire retained tape. The comparison concerns ideal copies of terminal optical counts on the same outgoing coordinates, with the copies subsequently ignored in the disturbance test. The limits of repeatable measurements of continuous observables have a more general instrument-theoretic treatment in [Ozawa](https://doi.org/10.1063/1.526000).

## 1. Joint coarse counts determine the fine counts

Fix an origin $\zeta$ and fine cells $I_i=[\zeta+i\delta,\zeta+(i+1)\delta)$. Write $n_i$ for their occupation numbers, with the channel summed. Use coarse grids of width $\Delta=m\delta$ with origins $\zeta+s\delta$, $s=0,\ldots,m-1$. Include every coarse cell meeting the possible support and the count zero outside it. Reading all the grids gives every sliding count
$$
 C_k=\sum_{j=0}^{m-1} n_{k+j},\qquad k\in\mathbb Z.
$$
Since each realized finite train has finite-support occupation counts, the exact inverse is
$$
 n_i=\sum_{j\ge0}(C_{i+jm}-C_{i+jm+1}).                   \tag{1}
$$
It follows by taking the difference of consecutive sliding counts and telescoping toward the right tail. Thus the integer occupations are recovered without labeling the individual particles or assuming single occupancy. The known zero tail matters. On a cyclic grid the differences alone can leave an ambiguity.

On outgoing Fock space the coarse count projections are all functions of the same retarded position configuration. They commute. A joint outcome has exactly the same fibers as a fine count vector by (1). Therefore the product of the $m$ sharp coarse pinching channels is exactly the sharp fine pinching $\mathcal D_\delta$. This holds sector by sector, also with a spectator system. In particular the disturbance of an ignored joint tape is independent of the order of its coarse writes, provided they concern the same terminal coordinates.

## 2. Quantitative cost of the joint read

For the one-photon flat-pulse benchmark with a private Gaussian pointer, write the normalized optical kernel on an interval of length $T$ as
$$
 \rho_\sigma(r,r')=\frac1T\mathbf1_{[0,T]}(r)
               \mathbf1_{[0,T]}(r')e^{-(r-r')^2/(8\sigma^2)} .
$$
Use $\Delta\le T/4$ and $0<\sigma\le T$. The [private pointer upper bound and delay witness](selector-temporal-range-of-outgoing-readers.md#3-protection-from-an-inaccessible-gaussian-pointer) apply to the fine spacing $\delta$. They give
$$
 c_T\min(1,m\sigma/\Delta)
 \le \tfrac12\|\rho_\sigma-\mathcal D_\delta(\rho_\sigma)\|_1
 \le C_T\min(1,m\sigma/\Delta).
                                                               \tag{2}
$$
For the lower bound the paired strips about the fine boundaries use delay $\min(\sigma,\delta/2)$. A single coarse-origin read has disturbance $O_T(\sigma/\Delta)$ uniformly in the origin. The joint read instead crosses over at $m\sigma$ of order $\Delta$.

There is also an explicit witness close to the largest possible disturbance when $\delta/\sigma\to0$, even with varying $\sigma$. Partition $[0,T]$ into equal test intervals of length between $L/2$ and $L$, where $\delta\le L\le T$. Let $F_L$ be the sum of the one-photon projections onto the normalized flat mode in each test interval. Its uncopied probability is at least $\exp[-L^2/(8\sigma^2)]$. For a test interval $B$, the copied probability of its mode is at most
$$
 \frac1{T|B|}\sum_i|B\cap I_i|^2\ \le\ \frac{\delta}{T}.
$$
Summing the modes gives copied probability at most $2\delta/L$, uniformly in how the test partition is aligned with the fine grid. Set $L=(\delta\sigma^2)^{1/3}$ for $\delta\le\sigma$. This yields
$$
 \tfrac12\|\rho_\sigma-\mathcal D_\delta(\rho_\sigma)\|_1
 \ge 1-C(\delta/\sigma)^{2/3}.                               \tag{3}
$$
The witness combines amplitudes only within each test interval. At the earlier detector scales $\sigma=h$ and $\Delta=h^{3/4}$, a growing family can be jointly passive in this benchmark when $m\ll h^{-1/4}$. For $m$ of order $h^{-1/4}$ the disturbance stays bounded below, and for $m\gg h^{-1/4}$ it tends to one.

## 3. A private decoder must resolve the refined grid

Suppose $E$ is the specified inaccessible complement of a purified preparation with its accessible reference retained. Each coarse grid may be tested with a separate decoding POVM on $E$. Write $e_s$ for that decoder's error on the original state for coarse origin $s$. Condition on the fine occupancy vector. The conditional private hypotheses for the coarse decoder are obtained by grouping the fine hypotheses. This is because cross terms between different fine projectors vanish in the optical partial trace. Dilate each private POVM to a projective flag with fresh ancillas and run them successively on $E$. In each fine-count branch Gao's sequential bound gives probability of any incorrect coarse answer at most four times the sum of its original branchwise errors. Averaging the branches and using (1) yields one decoder for the fine vector with error at most $4\sum_s e_s$. [Gao](https://arxiv.org/abs/1410.5688), [O'Donnell and Venkateswaran](https://arxiv.org/abs/2103.07827).

The [private decoding criterion](selector-uniform-private-count-decoder.md) then implies
$$
 D_\delta\le 4\sqrt{\sum_s e_s},\qquad
 D_\delta=\tfrac12\|\rho-\mathcal D_\delta(\rho)\|_1 .
                                                               \tag{4}
$$
One can use the weaker prepared-state estimate $D_\delta\le2\sqrt{e_{\rm fine}}$ here. In particular the total error budget of separately chosen private readers cannot vanish when the joint copy has a nonzero disturbance. For the Gaussian benchmark, each coarse query can instead be answered by binning the same private position. This gives an $O_T(\sigma/\Delta)$ error per fixed query, but the simultaneous accuracy target still resolves the fine partition.

## 4. There is no passive normal-state limit at exact time resolution

Let $\rho$ be any normal number-resolved state of the outgoing field and spectator. Write $p_+=\operatorname{tr}(\mathbf1_{\{N>0\}}\rho)$ and let $\rho_+$ be its nonvacuum block. In that block the earliest retarded position $R_{\min}$ has an atomless distribution $\mu$. The set on which $R_{\min}$ equals a particular real number is a finite union of null position hyperplanes in each finite-particle sector, and the sectors are countable. Let $\mu^*(\delta)$ be the supremum of $\mu$ over intervals of length $\delta$. Since $\mu$ is finite and atomless, $\mu^*(\delta)\to0$.

Each nonvacuum fine-count block fixes the earliest occupied cell. Its positive pinched density has trace at most $\mu^*(\delta)$. Consequently the full block-diagonal density $\mathcal D_\delta(\rho_+)$ has operator norm at most $\mu^*(\delta)$. Given any $\epsilon>0$, choose a finite-rank number-preserving projection $F$ inside the nonvacuum sector with $\operatorname{tr}(F\rho_+)>p_+-\epsilon$. Its copied-state probability is at most $\operatorname{rank}(F)\mu^*(\delta)$, tending to zero. The vacuum block is unchanged, so the trace distance of the pinching cannot exceed $p_+$. The test proves
$$
 \lim_{\delta\downarrow0}\tfrac12\|\rho-\mathcal D_\delta(\rho)\|_1=p_+.
                                                               \tag{5}
$$
This limit holds for each fixed normal state. The near-one witness in (3) separately describes a varying family of squeezed private clocks.

If all dyadic shifts of a fixed coarse width were exactly passive on a nonvacuum state, every finite dyadic family would leave it unchanged. Equation (1) would then make every refining dyadic pinching leave it unchanged, contradicting (5). Moreover the pinched nonvacuum density tends to zero on compact tests while keeping trace $p_+$, so it has no normal trace-norm limit of the same mass. Continuous readout of one precise position can still be described by a quantum instrument. The obstruction here is exact passive copying of the entire arbitrarily fine count record with the optical field available for coherent subsequent tests.

## 5. Independent checks

I generated 500 finite count arrays on positive and negative cells, with varying multiplicities and with empty cases. Directly formed coarse histograms for $m=2,3,5,16,32$ reproduced all the original arrays under (1). For the Gaussian optical state with $T=1$, $\Delta=1/4$ and $\sigma=1/32$, I also constructed the common pinching mask directly from the separate shifted grids and verified it equaled the fine mask.

For $m=1,2,4,8,16,32,64$ the resulting optical trace distances were $0.14900,0.31193,0.48089,0.65597,0.79389,0.88344,0.93594$. The corresponding block-mode witnesses computed by independent quadrature were $0.03125,0.11968,0.30180,0.51904,0.67560,0.79947,0.86183$. Doubling the position grid from $512$ to $1024$ cells changed the trace distances by less than $6.2\times10^{-5}$.
