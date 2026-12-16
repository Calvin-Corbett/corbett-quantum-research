# Does the first force click choose a path or a receiver?

16 December 2026 · [Fixed-receiver force recovery](distributed-force-record-recovery.md) · [One-bit force recovery](one-bit-force-recovery.md) · [Protected gravity-record erasure](gravity-record-erasure-test.md)

A detector network can make one definite announcement about where the source state went while preserving the entire quantum state at the announced receiver. A serial first-click rule reaches the exact optimal distribution of these announcements. An extra projection onto the source path at that click would leave the announcement times unchanged and destroy the recovered entanglement. This separates a physical arrival flag from the proposed step that makes a path actual.

## A local filter with a definite success time

Use the [distributed force model](distributed-force-record-recovery.md). A two-path source shares a Bell state with a protected reference \(R\). Each force probe \(i\) receives a pure state \(\lvert e_{ij}\rangle\) on definite path \(j=0,1\). The probe states are products conditional on the path. After compensating known phases their pairwise overlaps within each probe are \(s_i=\langle e_{i0}|e_{i1}\rangle\in[0,1]\). The source undergoes a complementary read and is removed. The bit from that read is transmitted to the probe receivers. Conditional on its value, the probe network shares the original reference coherence with a known sign. Nothing may interact with the reference before the final test.

Use scheduled local attempts with time for classical coordination between them. Probe \(i\) can implement a unitary dilation whose action on its two possible input states is
\[
\lvert e_{ij}\rangle\ \longmapsto\ \sqrt{1-s_i}\,\lvert j\rangle_{B_i}\lvert\mathrm{yes}\rangle
+\sqrt{s_i}\,\lvert f_i\rangle_{B_i}\lvert\mathrm{no}\rangle .
\tag{1}
\]
Here the two \(\lvert j\rangle_{B_i}\) are orthogonal and the failure state \(\lvert f_i\rangle\) is common. The map preserves norms and the input overlap, hence extends to an isometry on the occupied span. The detector measures only its binary flag. Success is orthogonalization without reading the logical path, a use of two-state separation. [Chefles and Barnett](https://arxiv.org/abs/quant-ph/9808018).

On failure the probe is identical on both paths, so the cause of failure need not be carried onward. On success other probes can supply phase-erasure bits. With the source bit and those messages, \(B_i\) holds the original unknown qubit. More explicitly, before recording the final basis measurement, each successful corrected branch acts as a scalar times the identity from the input to \(B_i\). Its total success probability is state-independent. A late receiver can choose its own basis, and the conditional report probabilities are the original Born probabilities in that basis. The announced first success time is already public. It identifies which site holds the qubit. The usual quantum rule supplies the flag measurement outcome. Equation (1) supplies an exact mechanism for transporting the phase conditional on that outcome.

For an ordered list \(i_1,\ldots,i_k\), stopped at the first success, the probability the first flag occurs at \(i_l\) is
\[
p_{i_l}=(1-s_{i_l})\prod_{a<l}s_{i_a} .
\tag{2}
\]
The probability of still waiting after \(l\) attempts is \(\prod_{a\le l}s_{i_a}\). This clock can be calibrated on either definite input. It has no dependence on the original path or on the eventual readout basis. For example, in a controlled-phase force model with a weak hold angle \(g\Delta t\), \(1-s\simeq2(g\Delta t)^2\). Resetting such probes more rapidly with fixed \(g\) yields a vanishing rate. A nonzero continuous rate requires a separately specified coupling or emission law with \(1-s=\lambda(t)\Delta t+o(\Delta t)\).

## Exact probabilities for choosing the receiver by the flag

Suppose all probes are separated and can use local quantum operations and classical messages. They cannot send quantum systems or use auxiliary shared entanglement. Allow the receiver to be chosen on each successful run, and output at most one recovered qubit. Let \(p_i\) be the all-trial probability that the exact qubit ends at site \(i\). The full achievable region is
\[
p_i\ge0,\qquad \sum_{i\in G}p_i\le1-\prod_{i\in G}s_i
\quad\text{for every nonempty subset }G .
\tag{3}
\]
This is stronger than checking individual site capacities. It also distinguishes choosing a destination after seeing the flags from requiring a predetermined destination. Random destination protocols are known in multipartite entanglement distillation. Here the reference is fixed and the region (3) is for the two product codewords of the force record. [Fortescue and Lo](https://arxiv.org/abs/0709.4059).

For necessity, group \(G\) has smaller Schmidt weight \((1-\prod_{i\in G}s_i)/2\) across the partition between that group and the rest, with \(R\) in the rest. This holds for either complementary source bit. Every success at a site in \(G\) leaves a Bell pair across this cut and uses one half of the smaller Schmidt weight. Its ensemble average cannot increase under the allowed local operations. This is the same single-copy Schmidt-weight bound used for a [fixed receiving group](distributed-force-record-recovery.md). [Vidal, single-copy pure-state conversion](https://arxiv.org/abs/quant-ph/9902033).

For sufficiency, consider any linear payoff \(\sum_i w_i p_i\). Ignore sites of negative payoff and sort the other sites by descending payoff. Summation by parts expresses the payoff as a nonnegative linear combination of the prefix sums in this order. Equation (2) attains every prefix bound in (3) at once. Randomizing between such physical attempt lists, including the empty list, attains the convex hull of their output probabilities. That hull has the same maximum in every linear direction as (3), so the sets coincide. Sites omitted from the attempt list can still supply erasure bits.

For \((s_1,s_2,s_3)=(0.8,0.6,0.5)\), order 1, 2, 3 gives exact transfers with probabilities **0.20, 0.32, 0.24** to the three sites. The total **0.76** equals the ideal yield with all three probes jointly collected. Insisting on the first site as a predetermined owner caps exact yield at **0.20**. The ability to change destination is the resource in this comparison. Public acceptance can certify where an unknown state can be read, even though no logical measurement result is defined by the flag.

One can also use a noisy recovery test without declaring the output perfect. If site \(i\) is accepted with rate \(q_i\) and protected Bell overlap \(F_i\), a necessary bound is
\[
\sum_{i\in G} q_i\frac{1-\sqrt{1-v_i^2}}{2}\le\frac{1-\prod_{i\in G}s_i}{2},\qquad v_i=\max(0,2F_i-1).
\tag{4}
\]
Refine the discarded outcomes into pure branches. In each branch the largest Bell overlap allowed by smaller Schmidt weight \(e\) is \(1/2+\sqrt{e(1-e)}\). By concavity this bounds the conditional mean overlap at each site in terms of its mean \(e\). Inverting gives (4) by the same ensemble budget. Equation (4) is an upper consistency test and does not specify the full achievable region for imperfect transfer.

## Turn one flag into an explicit path-selection hypothesis

Compare (1) with a physical objective law that adds \(P_j=\lvert j\rangle\langle j\rvert\) on the winning output at the instant its yes flag is registered. This projection is local to the site that has the orthogonal encoding. Failure operators and all public receiver-event probabilities are the same. The added projection supplies one original-path result in a trial. The joint weight of winner \(i\) and selected path \(j\) is \(p_i\operatorname{Tr}(P_j\rho)\) for initial source state \(\rho\). Summing over the path gives the same public effect \(p_iI\), so the first-click histogram has no sensitivity to that added projection. A latch in the winning register can store \(j\) and source a later retarded force at that site. A later ordinary path read can agree with that record in both models. What supplies the alleged early actual choice here is precisely the additional projected instrument at the flag.

Keep that classical sign out of the protected test. At matched recipient and timestamp, ordinary coherent success gives Bell overlap one under ideal recovery. A complete early path event gives at most one half. If an independently calibrated fraction \(r_i\) of successful histories undergoes the projection and remaining ordinary phase loss multiplies the cross term by a real factor \(u_i\in[0,1]\), the stated decoder gives \([1+(1-r_i)u_i]/2\). Independently vary which helpers' erasure bits are actually delivered. With a calibrated helper overlap \(s_j\), withholding its only accessible record multiplies that phase factor by \(s_j\). Compare arrival-time data, held-path record calibration and Bell recovery across the same set of local attempts. Sources of ordinary inaccessible path information need separate bounds. This experiment would locate whether a particular physical first-click rule destroys the old coherence. The gravity realization and the switched recovery test remain proposed.

The [checker](first_click_force_routing_check.py) compares the subset budget with independent linear programs, verifies the local filter on the full probe state, and checks the same first-click distribution with and without the path projection.
