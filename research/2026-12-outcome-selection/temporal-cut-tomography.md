# Can a photon already have a definite emission time while the pulse is forming?

Besse et al. emitted one microwave excitation in a coherent superposition of three or four well-separated time bins. An early permanent record of whether it had already been emitted would split those bins into an early and a late group. Provided that the record stays distinguishable until tomography, that part of the ensemble cannot contribute coherence across the split. Their archived four-mode reconstruction puts an upper bound of about **0.77%** on the fraction of its one-photon component compatible with any such exact record between the sampled modes. This is a bound on the published central reconstruction rather than a confidence interval. [Experiment](https://doi.org/10.1038/s41467-020-18635-x) and [released reconstruction](https://doi.org/10.3929/ethz-b-000429562)

## What timing information is in the radiation?

Let $|i\rangle$ denote the one-photon alternative at time bin $i$ in chronological order, with $i=1,\ldots,n$. At a gap after bin $k$, the alternatives of the proposed exact record have projectors $P_k=\sum_{i\leq k}|i\rangle\langle i|$ and $I-P_k$. A record whose labels are stored in orthogonal states and left unread applies the corresponding pinch to the observed state. This idealizes a record of “already emitted” versus “still waiting.” It assumes that the early and late alternatives keep their assignments and do not subsequently recombine into one mode or erase the physical record. Events before the first or after the last mode are outside the timing test.

First suppose the only change to a calibrated coherent input $|a\rangle$ is this pinching at a random subset of gaps whose distribution is independent of the input state. A diagonal filter with fixed efficiencies can be included in the amplitudes $a_i$. Thus $\rho_{ij}=a_i a_j^* K_{ij}$, where $K_{ij}$ is the probability that no record gap lies between bins $i$ and $j$. Given the calibrated phases and nonzero populations, the normalized real coherence should be this probability. Every complete schedule partitions the slots into consecutive blocks, within each of which the alternative has remained coherent.

Define $K_{ii}=1$ and extend $K_{0,j}=K_{i,n+1}=0$ for the following boundary expressions. The probability that the exact interval $[i,j]$ is one block is

$$
q_{ij}=K_{ij}-K_{i-1,j}-K_{i,j+1}+K_{i-1,j+1}.
$$

This subtracts the cases in which the block also includes its left or right neighbor. The mixed differences must all be nonnegative. Conversely these inequalities suffice for a real symmetric matrix with unit diagonal to be a convex mixture of these partition kernels. Regard $q_{ij}$ as the flow on an edge from $i-1$ to $j$. At an interior boundary $k$, the incoming and outgoing flows both telescope to $1-K_{k,k+1}$. The total flow from 0 to $n$ is one. Positive flow through this acyclic graph decomposes into paths, and each path is a chronological partition. Summing the resulting block weights over $a\leq i$ and $b\geq j$ returns $K_{ij}$, so the constructed model gives every element of the kernel.

The first gap distribution in this model is $\Pr(\text{first gap}=j)=q_{1j}=K_{1j}-K_{1,j+1}$ for $j<n$, and $K_{1n}$ is the probability of no record. The full schedule can still be ambiguous. With four bins and a guaranteed record in the middle gap, the outside gaps can be perfectly correlated or perfectly anticorrelated while each occurs half the time. All two-bin coherences and the first gap distribution agree for these two schedules.

## A bound without an independent-clock assumption

An exact record at any gap makes its contribution to the reduced state block diagonal across that gap. Let $D$ be the sum of all such contributions to the normalized one-photon state $\rho$. Even if the first-record timing depends on the state and the selection biases the sample, we have

$$
0\preceq D\preceq\rho,\qquad D_{1n}=0.
$$

If all that is specified about the record is a split at some gap, these conditions describe its possible state contribution exactly. For sufficiency use a Gram representation of $D$. Its first and last vectors are orthogonal. Project all vectors onto the span of the first and onto its orthogonal complement. The first part has no support on the last slot and the second part has no support on the first slot. Each part can be assigned to one of the two extreme gaps with a definite record label. If the first vector vanishes the whole contribution already has no support on the first slot. This is a state-level statement and does not construct an input-independent instrument for all states.

The maximal record weight in this relaxation is $\max\operatorname{tr}D$. For the experimental real matrices it suffices to impose the real endpoint constraint. Taking real parts preserves positivity and the trace of both $D$ and $\rho-D$, so omitting the unarchived imaginary measurements can only weaken the bound. Put $C=(|1\rangle\langle n|+|n\rangle\langle1|)/2$ and write $D=\sqrt{\rho}M\sqrt{\rho}$, with $0\preceq M\preceq I$ on the support of the real $\rho$. For any real $\lambda$,

$$
\operatorname{tr} D \leq
\operatorname{tr}\!\left[(\rho-\lambda\sqrt{\rho}C\sqrt{\rho})_+\right].
$$

The inequality follows by subtracting $\lambda\operatorname{tr}(CD)=0$ before maximizing over $M$. The positive spectral part gives that maximum; every fixed multiplier is an upper certificate. A weaker bound with a direct error margin is also available. For a normalized vector $\psi$, each definite-record component has fidelity with $\psi$ at most $1-m$, where $m=\min(|\psi_1|^2,|\psi_n|^2)$. For a reconstructed $\hat\rho$ within trace distance $\delta$ of the true one-photon state, the record fraction is at most $(1-\langle\psi|\hat\rho|\psi\rangle+\delta)/m$ when $m>0$.

## What the archived data say

The authors spaced emission cycles by 900 ns. The released files `data/Fig3-W3.dat` and `data/Fig3-W4.dat` give the real part of the reconstructed state for each pulse train. The checker selects the basis indices with exactly one photon and divides the block by its trace. The whole-state overlaps with the ideal W states are 0.8501 and 0.8456, respectively. The higher coherences below refer specifically to the one-photon block, whose weights are 0.8579 and 0.8519. This conditioning commutes with a number-preserving temporal split.

| Emission modes | Endpoint coherence in the normalized block | Most negative exact-block weight in the calibrated clock model | Upper bound on any exact early-record component |
| --- | ---: | ---: | ---: |
| 3 | 0.981094 | −0.008899 | 1.853% |
| 4 | 0.995000 | −0.001894 | 0.767% |

The negative weights show that a pure aligned source interrupted only by such a random clock cannot exactly reproduce these central reconstructed values. Small ordinary source errors, phase drift, or reconstruction uncertainty can also cause this failure. With an independent clock and any additional loss of visibility that only reduces the calibrated pair coherence, the endpoint alone would permit at most 0.50% in the four-mode one-photon block. The more general 0.767% certificate uses the full real block and allows state-dependent record weights. The source archive contains the plotted matrices, so these calculations do not supply shot-level uncertainty or a bound across all trials.

For an actual event test, the relevant new control would store a prospective early/late indication in a distinct physical register during the gap, and then choose whether to read it or coherently erase it. Simultaneous field and register tomography could test the assumption that a readable record remained present throughout the flight. The same field kernel can be produced by assigning independent random phases of $0$ or $\pi$ to the coherent blocks of any schedule, with no emission-time report. A field-only fit to the timing kernel therefore cannot determine which event occurred on a run. The data instead constrain a rule requiring a permanent exact record during ordinary emission.

Run `python temporal_cut_tomography_check.py path/to/source.zip` with NumPy and SciPy. The script verifies the hash of the [ETH source ZIP](https://www.research-collection.ethz.ch/server/api/core/bitstreams/870c514f-ef94-4459-a279-c245fce423e6/content), reconstructs the kernels and upper certificates, and checks the constructive interval-flow theorem on sampled schedules.
