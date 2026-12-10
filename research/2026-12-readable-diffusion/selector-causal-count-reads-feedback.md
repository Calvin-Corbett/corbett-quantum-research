# Causal count reads and feedback in the continuum

A passive record for feedback needs a private count label at the time the controller uses it. A label saved later can make a terminal read passive while leaving the earlier feedback step sensitive to whether a copy was made. When the private labels are already available and their sectors are preserved by later operations, many successive optical reads can be compared with private reads under the same feedback law. The general joint error is at most twice the square root of the sum of the private decoding errors. For the one-way chiral source the joint error is $O_T(\sigma/\Delta)$, where $\sigma$ is the private clock width and $\Delta$ the bin width, even as the number of release gates grows.

This extends the [uniform private decoder](selector-uniform-private-count-decoder.md) and the [stored detector feedback model](selector-stored-exit-clock-feedback.md) for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The causal circuit and sequential projection estimates use established results. The comparison here identifies the product of projections with two different implementations of the same adaptive count policy. [Chiribella, D'Ariano and Perinotti](https://arxiv.org/abs/0904.4483), [Gao](https://arxiv.org/abs/1410.5688), [O'Donnell and Venkateswaran](https://arxiv.org/abs/2103.07827).

## 1. A bound for a causal sequence of reads

Consider $m$ prescribed checkpoints. Just before read $k$, let $P_{k,b}$ be the optical count projections and $Q_{k,b}$ orthogonal private flag projections with the same outcome labels. The two families act on different factors at their checkpoint. A scratch private flag may come from a dilation of a POVM on an already detached memory. Every later gate preserves each of these private flag sectors and the basis labels of completed public tapes. Leaving the private register isolated suffices. The other degrees of freedom can undergo noncommuting time evolution and arbitrary coherent dilations of feedback controlled by the saved public outcomes. Include an arbitrary input reference. Use the same feedback law in both circuits.

In one circuit, copy the optical projector label into public tape $k$. In the other, copy the private flag and use it as the public outcome. Let $\Psi_{\rm opt}$ and $\Psi_{\rm priv}$ be their terminal vectors on a common dilation space, retaining all tapes. Evaluate the agreement projector
$$
 G_k=\sum_b P_{k,b}Q_{k,b}
$$
just before read $k$ along the **private-read** reference circuit. Let $\epsilon_k$ be the probability of its complement on that unprojected reference state. Then
$$
 \|\Psi_{\rm opt}-\Psi_{\rm priv}\|
       \le 2\sqrt{\sum_{k=1}^m\epsilon_k}.                  \tag{1}
$$
Tracing private and unused registers can only reduce the corresponding trace-distance bound. The errors can be checked on the private circuit with the prescribed feedback, even when the two controllers use different labels on exceptional histories.

To prove (1), at the final time project onto agreement of each saved public tape with its frozen private flag. The private circuit's final vector is wholly in this joint subspace. Pull the $k$th final agreement projection back through all gates after its own copy. This is possible even for feedback that depends on tape $k$, since those gates preserve its labels and its private flag sectors. For a vector $v$ before copy $k$, projecting the optical-copy output onto tape–flag agreement gives
$$
 \sum_b |b\rangle_k Q_{k,b}P_{k,b}v
   =W_k^{\rm priv}G_kv ,
$$
with $W_k^{\rm priv}$ the private-copy isometry. Thus the jointly projected optical terminal vector is the private circuit with all the $G_k$ inserted before their own reads. The matching branches apply identical subsequent control gates, because the tapes feeding those gates contain the same labels.

Lift $G_k$ to the input by the unprojected private evolution and write the resulting projectors as $\widehat G_k$. Use unitary dilations with unused ancillas included at the input. The overlap of the two terminal vectors is then $\langle\psi|\widehat G_m\cdots\widehat G_1|\psi\rangle$. Put $v_0=\psi$, $v_k=\widehat G_kv_{k-1}$ and $d_k=v_{k-1}-v_k$. Orthogonality gives $\sum_k\|d_k\|^2=1-\|v_m\|^2$. In the telescoped scalar product one has
$$
 |1-\langle\psi|v_m\rangle|
 \le \sum_k \|(I-\widehat G_k)\psi\|\,\|d_k\|
 \le \sqrt{\left(\sum_k\epsilon_k\right)(1-\|v_m\|^2)}.
$$
Since $1-\|v_m\|^2\le 2(1-\operatorname{Re}\langle\psi|v_m\rangle)$, the squared vector difference between the two terminal circuits is at most $4\sum_k\epsilon_k$. This is the sequential projection argument applied to the matching circuit.

If the policy does not use the new tapes, the private-read circuit reduces to the original accessible evolution when the tapes and flags are ignored. Indeed the dephasings from reading the flags commute with all later operations and disappear in the private trace. In that case (1) is a disturbance bound for inserting the optical reads. When the new outcomes drive the policy, (1) compares two implementations of that policy. For a continuum family with an increasing number of checkpoints, $\sum_k\epsilon_k\to0$ suffices for convergence of the whole retained record and terminal state. The bound is uniform when the summed error estimate holds uniformly over the input references and policies in question.

A square root of the sum can occur even for independent records. Take $m$ separate time-bin qubits, each in $\sqrt{1-\epsilon}|0\rangle+\sqrt{\epsilon}|1\rangle$, and make every private flag always zero. The total local error is $m\epsilon$. Ignoring the optical copies gives the computational-basis pinching of the product state. The interference between $|0\rangle^{\otimes m}$ and the normalized component orthogonal to it detects a probability difference $\sqrt{q(1-q)}$, where $q=(1-\epsilon)^m$. For $m\epsilon$ small, this is of order $\sqrt{m\epsilon}$. If $m\epsilon$ tends to a positive finite constant, the individual errors can vanish while this probability difference stays positive.

## 2. A linear bound in the one-way chiral detector

A stronger estimate is available when a checkpoint reads a newly released group of chiral guides and the later apparatus leaves their retarded coordinates unchanged. Use the [private-tag chiral reference](selector-many-count-private-clock-records.md) with absolute calibrated pointer coordinates $q_i=r_i+Z_i$, Gaussian errors of width $\sigma$, and fixed retarded emission range $I$ of length $L$. At each release use the same past-outcome-dependent control policy, at the same time, in the two circuits. One copies the optical time-bin count vector of that release and the other copies the count vector formed from the private $q_i$. Allow every release occupation and keep the entire output tape, the detached optical field, the terminal emitter, the controller registers and a reference. The optical tests preserve total detached photon number. The comparison concerns the chiral detector with ideal release reads.

At fixed terminal real labels, private coordinates, guide slots and channel labels, the complete-history formula has the same scalar release and pointer factors in the two circuits. In each circuit the norm of the remaining amplitude is bounded by $C_TB^n$ in the $n$-particle sector. The gates based on a saved record have norm one, and the real and contracted vertex estimates are uniform in the bounded policy. Holding these terminal coordinates fixed, the two amplitudes agree whenever each $r_i$ and $q_i$ lie in the same bin. In that case each release writes identical counts and every chronological control gate uses the same arguments. A virtual source contraction never reaches a released guide. It cannot activate either read.

For a fixed private vector $\mathbf q$, write $u_{\mathbf q}$ and $v_{\mathbf q}$ for the unnormalized conditional optical–tape–emitter vectors from the two circuits. Define
$$
 A(y)=\int_I\nu_\sigma(y-r)\,dr,\qquad
 C(y)=\int_I\mathbf 1_{\{b_\Delta(y)\ne b_\Delta(r)\}}\nu_\sigma(y-r)\,dr .
$$
The squared norms of $u_{\mathbf q}$ and $v_{\mathbf q}$ are bounded by $C_TB^{2n}\prod_i A(q_i)/n!$ using the unordered representation. The squared norm of their difference is bounded by the same prefactor times $\sum_i C(q_i)\prod_{j\ne i} A(q_j)$ in place of the product. For this last bound the amplitudes agree on the complement of the union of per-particle bin errors. The squared release weights sum to one, and the fixed finite channel alphabet is absorbed into $B$. The estimate can be done on the labeled representation with the jointly symmetric optical and tag wavefunction, so physical exchange-symmetric optical tests are included.

After tracing the tags, use the outer-product bound
$$
 \tfrac12\left\||u_{\mathbf q}\rangle\langle u_{\mathbf q}|
               -|v_{\mathbf q}\rangle\langle v_{\mathbf q}|\right\|_1
 \le \tfrac12(\|u_{\mathbf q}\|+\|v_{\mathbf q}\|)
                   \|u_{\mathbf q}-v_{\mathbf q}\|.
$$
The $\mathbf q$ integral is at most a constant times
$$
 \frac{B^{2n}nL^{n-1}}{n!}\int_{\mathbb R}\sqrt{A(y)C(y)}\,dy .
$$
The [Gaussian boundary estimate](selector-many-count-private-clock-records.md#2-a-linear-bound-with-a-private-tag-for-each-arrival) bounds the last integral by $C_T\min(1,\sigma/\Delta)$ for $\Delta\le L$. Summation in $n$ proves
$$
 d(\rho_{\rm opt},\rho_{\rm priv})\le C_T\min(1,\sigma/\Delta).
                                                               \tag{2}
$$
The full tape may be retained in (2), including any outcomes already used for feedback. The bound is uniform in the number of release groups. Each captured photon contributes only one bin error to the comparison, even if the release mesh is arbitrarily fine. In the output statistics, progressively reading the old public outcomes is a common channel applied to both descriptions. This argument uses chiral coordinate stability and a common release schedule. The [finite dispersive write comparison](selector-dispersive-causal-write-pulses.md) extends this to the physical quadratic guides with smooth pulses and an autonomous clock.

## 3. A deadline and an isolation condition

For a delayed private flag, start one photon in the plus superposition of two time bins. At an early read the private register is blank. Allow a bin Hadamard between this read and a later controlled copy of the bin label into the private register. At the final time the bin label has a perfect, frozen private copy in either experiment. Yet copying the early bin and ignoring that tape changes the probability of the final zero bin from one to one half. The available private label is the later bin and supplies no guarantee at the earlier feedback deadline.

For a private flag that can be erased, first make a coherent private copy of the bin label of the same plus state. At this checkpoint the private record is exact. Later apply the inverse of the private copy. The uncopied experiment recovers the optical plus state, while an additional optical tape written at the checkpoint leaves the optical state mixed after that tape is ignored. The plus probability again differs by one half. A readable private flag at a checkpoint is sufficient for the causal comparison when its sectors are preserved in all allowed continuations of the experiment.

## 4. Independent checks

I built a four-read coherent circuit with an entangled input reference and noncommuting feedback conditioned on the current and previous tape word. Direct projection of the optical circuit's final state onto tape–flag agreement matched the independently computed private circuit with the agreement projections inserted at its deadlines to within $10^{-12}$. For summed private decoding errors $0.00292623$, $0.03082708$ and $0.27105283$, the terminal vector distances were $0.07646126$, $0.24693122$ and $0.70101363$. The bounds in (1) were $0.10818936$, $0.35115282$ and $1.04125468$.

I also diagonalized the one-photon optical density blocks for a flat packet on $[0,1]$ with a bin cut at $1/2$ and a saved classical release tape. For private versus optical reads, at $\sigma/\Delta=1/4,1/8,1/16,1/32$ the half trace distances were $0.227971$, $0.114561$, $0.057272$, $0.028619$. The corresponding ratios to $\sigma/\Delta$ were $0.91188$, $0.91649$, $0.91635$, $0.91582$. Doubling the position grid from $256$ to $512$ cells changed these distances by at most $6.7\times10^{-5}$.
