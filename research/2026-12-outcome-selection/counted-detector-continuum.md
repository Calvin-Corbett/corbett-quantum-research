# Do the same detector events survive the continuum limit?

**Result.** For a finite configuration graph with diagonal photon-count probes, shortening the collision interval gives a joint limit of the conditional quantum state, the actual configuration under a minimal Bell jump law, and the full detector count record. The result includes nodes of the quantum state and counts that project the state onto an exact sector. It gives convergence of first-click times and labels. It is a time-continuum result for a fixed configuration graph.

This addresses one counted-detector case of the [open joint-process question](../../selector-problem/continuum-gaps-a-b.md#gap-2--convergence-of-the-bell-jump-beable-processes-split-in-half). The finite-dimensional state and record limits are known from repeated-interaction theory. Here the detector's actual configuration is included in the same path-space limit. [Pellegrini, discrete approximation for the Poisson case](https://arxiv.org/abs/0709.3713). [Georgii and Tumulka, existence of the lattice jump process](https://arxiv.org/abs/math/0312294).

## 1. A fixed configuration graph and a physical count

Work on a finite configuration basis \(i=1,\dots,d\). In units with \(\hbar=1\), between probe operations the conditional normalized state \(\psi\) evolves with a bounded Hermitian \(H\). Take one actual configuration \(Q\). The proposed minimal rates for a jump \(i\to j\) are
\[
\lambda_{ij}(\psi)=\frac{[J_{ij}(\psi)]_+}{|\psi_i|^2},
\qquad
J_{ij}(\psi)=2\operatorname{Im}(\bar\psi_j H_{ji}\psi_i).
\tag{1}
\]
Give \(Q_0\) the Born distribution at a specified initial \(\psi_0\). At a node the rate is assigned zero. The effect of very large rates on approaches to a node is handled below. The Bell process driven by the prescribed unitary wave on a single interval is globally defined for the Born starts used here. [Dürr et al., quantum Hamiltonians and stochastic jumps](https://arxiv.org/abs/quant-ph/0303056).

A detector cell arriving every \(h\) supplies count channels \(L_\alpha=\operatorname{diag}(\ell_{\alpha i})\) with fixed real nonnegative entries. Let \(A=\sum_\alpha L_\alpha^\dagger L_\alpha\) and \(r_\alpha(i)=\ell_{\alpha i}^2\). Evolve under \(H\) and (1) during the interval, then use the cell with Kraus operators
\[
K_\alpha=\sqrt h L_\alpha,\qquad K_0=\sqrt{I-hA}.
\tag{2}
\]
Only sufficiently small \(h\) is used. This cell has a controlled realization that leaves the actual system configuration unchanged during its write. Conditional on configuration \(i\), map the fresh ancilla from ready into orthogonal record amplitudes \(\sqrt{h}\ell_{\alpha i}\) and \(\sqrt{1-hA_{ii}}\). Under the assumed equilibrium guidance law for that ancilla, the actual recorded count is \(\alpha\) with probability \(h r_\alpha(i)\) and otherwise is 0. After the public report, update \(\psi\) by the corresponding normalized Kraus operation.

The configuration is Born-distributed conditional on the record just before, just after, and between all cells. Between cells this is current equivariance. At a cell Bayes' rule multiplies the probability of configuration \(i\) by the likelihood of the recorded marker, which is exactly the square of the corresponding diagonal Kraus entry. This identity concerns the joint law with the record. A marginal Born distribution alone would not suffice.

## 2. The limiting joint event process

Let \(N_\alpha\) count public markers of type \(\alpha\). The limit has the following local dynamics.

- Between public counts the wave follows
  \[
  \dot\psi=\left(-iH-\tfrac12(A-\langle A\rangle_\psi)\right)\psi .
  \]
- The actual configuration jumps with the rates (1) evaluated on that conditional wave.
- At actual configuration \(i\), marker \(\alpha\) occurs with intensity \(r_\alpha(i)\), increments \(N_\alpha\), and updates \(\psi\) to \(L_\alpha\psi/\|L_\alpha\psi\|\). The configuration is unchanged at this write. A count map may be defined arbitrarily on dark states, because they contribute no count in the Born joint law.

The finite-cell interpolations converge in distribution on every finite horizon with the Skorokhod \(J_1\) topology for the joint process. The observed intensity conditional on the record is \(\sum_i r_\alpha(i)|\psi_i|^2=\|L_\alpha\psi\|^2\). This is the usual counting trajectory when the configuration is ignored.

In particular, take \(L_\alpha=\sqrt{\gamma_\alpha}P_\alpha\) for diagonal sector projections. An actual count in channel \(\alpha\) is possible only when the actual configuration is in its sector. The accepted conditional wave is projected onto that sector, which can still contain several coherent alternatives. If the sectors are stable under \(H\), the first count from an initial sector of weight \(w_\alpha\) is exponentially timed at rate \(\gamma_\alpha\). With a common positive rate all labels have exactly their initial Born probabilities and the count time is independent of the label. The model uses the actual configuration and the minimal-current rule as premises.

## 3. The nodal estimate

The nominal rate in (1) can be arbitrarily large when \(\psi_i\) is small. Under the physical conditional distribution, the probability-weighted rate of a jump *out of a low-amplitude configuration* has a uniform bound. In any unitary phase,
\[
\begin{aligned}
\mathbb E\left[\sum_{j\ne Q}\lambda_{Qj}(\psi)\,
 {\bf1}_{|\psi_Q|<\delta}\ \middle|\ \text{previous record}\right]
&=\sum_{i\ne j}{\bf1}_{|\psi_i|<\delta}[J_{ij}(\psi)]_+\\
&\le C_H\delta,\qquad C_H=2\sum_{i\ne j}|H_{ji}|.
\end{aligned}
\tag{3}
\]
Without the indicator the same calculation bounds the expected total rate by \(C_H\). There is a second singularity in the normalized count update at a dark state. The probability in a cell of an \(\alpha\) count with \(\|L_\alpha\psi\|<\delta\), averaged under the conditional Born law, is at most \(h\delta^2\) because the physical mean rate is \(\|L_\alpha\psi\|^2\). Both estimates stay valid at exact zero components. They do not require a uniform positive occupation.

For a fixed \(\delta>0\), replace \(|\psi_i|^2\) in the denominator of (1) by \(\max(\delta^2,|\psi_i|^2)\). Multiply each count intensity by a smooth cutoff of \(\|L_\alpha\psi\|\) that is zero up to \(\delta/2\) and one above \(\delta\). A suppressed count is handled as a no-count update in the regularized model. This regularization is a proof device. The untruncated finite experiment is the one in (2).

Couple the two finite models until their first mismatch by thinning the jump hazards and the cell marker probabilities on their common path. By (3) and the count estimate, the probability of any mismatch through \(T\) is at most
\[
C_H T\delta+m(T+h)\delta^2 ,
\tag{4}
\]
where \(m\) is the number of detector channels. Identical trajectories when no suppression occurs provide the same bound in total variation on the joint path laws. The estimate uses the *physical* model's Born distribution, so the clipped model itself needs no equivariance assumption.

## 4. Pass to the limit and keep the history on the same probability space

For each fixed cutoff, the continuous piecewise deterministic process has bounded continuous rates, Lipschitz between-event dynamics, and continuous count updates where their cutoff rates are nonzero. Its law is unique by successive integrated-hazard draws. The cutoff finite-cell experiment converges to it. To verify the standard generator approximation, on a single mesh interval expand \(K_0=I-hA/2+O(h^2)\) and normalize. This gives the stated drift. A count contributes its probability \(h r_\alpha(i)\) times its jump increment with the cutoff included. A configuration jump contributes \(h\lambda^\delta_{ij}(\psi)\) times its increment. At fixed cutoff the probability of two distinct events in one interval is \(O(h^2)\) uniformly. The bounded-rate estimate controls the counts and compact containment, and the smooth drift controls the continuous interpolations. Mesh endpoint records and the original within-cell configuration jump times can be paired with time error at most \(h\) on the one-event intervals. These facts give joint \(J_1\) convergence via the Markov martingale problem approximation. [Ethier and Kurtz, Markov-process convergence](https://doi.org/10.1002/9780470316658).

Now compare two cutoff limits. The triangle bound through the uncut finite process, (4), passes to their weak limits as a total-variation bound. Indeed total variation of finite Borel probability laws on a Polish path space is the supremum of bounded continuous test-function differences, so it is lower semicontinuous under simultaneous weak convergence. The cutoff limit laws are Cauchy in total variation and converge to a law \(P\). A second use of (4) gives weak convergence of the uncut finite experiments to \(P\), by testing against bounded continuous functions: first fix a small cutoff, pass \(h\to0\), and finally send the cutoff to zero.

The limit inherits conditional Born equivariance at deterministic times. To pass the identity, test it against bounded continuous cylinder functions of the record up to that time and then use the monotone class argument. Evaluation at these times is legitimate because the physical prelimit probability of an event in an interval of length \(b-a\) is bounded by \(C_H(b-a)+\|A\|(b-a+h)\). Using a slightly larger interval and convergence gives no atoms at deterministic event times. Expected numbers of jumps remain finite on finite horizons, by the same uniform expectation bounds and lower semicontinuity for the jump counts in the discrete components.

The law \(P\) also has the uncut dynamics in section 2. On smooth bounded test functions, use the finite-cell generator martingale identity. Replacing its current terms by their cutoff terms costs \(O_T(\delta)\) in mean, by (3). Cutting out dark count updates costs \(O_T(\delta^2)\). With the cutoffs fixed, all terms are bounded continuous functions of the current state and can be passed to the limit in the drift integrals. The deterministic no-count expansion is uniform, and the variation of the arguments during a cell has vanishing mean contribution by the bounded expected numbers of jumps. The limit's Born identity gives the same two removed-rate bounds, so letting the cutoffs tend to zero identifies the singular rate and the original count update in the limit martingales. This also shows uniqueness within the class with record-conditioned Born probabilities: any other solution with these probabilities can be compared to the same cutoff processes using (3)–(4). It leaves open what happens when the number of configurations or the Hamiltonian norm increases as the time mesh is refined.

In a finite set of readable channels a first count before a fixed deadline is a continuous functional of the joint path at trajectories with separated event times and no event exactly at that deadline. Those conditions hold with probability one here. The convergence therefore covers the first-clock reading, the marked label, and joint events such as whether the configuration had hopped before the first count. It covers more than distribution of the final wave or the final report.

## 5. Why this does not choose the guidance law on its own

The current only fixes the net flux. For example, add the symmetric traffic \(b_{ij}=\alpha|\psi_j|^2\) for \(i\ne j\). In the Born weights the two counterflows across an edge are equal. The finite-cell equivariance and the limiting public counting law are unchanged. The bounded additional rates also pass to the continuum under the same construction, giving a different joint law.

For two sectors with \(H=0\), balanced initial amplitudes and equally fast projective count channels of rate \(\gamma\), both rules predict an exponential first count of rate \(\gamma\) and an equally likely pair of labels. Under the minimal rule the actual configuration never switches before that count. With symmetric traffic, its pre-count switch rate is \(\alpha/2\). The chance the count beats the first switch falls from one to \(\gamma/(\gamma+\alpha/2)\). The Born frequencies and the continuum limit alone thus leave a real difference in the proposed microscopic history. An extra physically accessible coupling capable of distinguishing those histories would need to state how it alters the experiment. [Same current and different first histories](what-fixes-the-first-outcome.md).

The two-configuration check uses \(H=\Omega Y\), two exact source labels and one shared count channel with different calibrated rates. The initially occupied amplitude passes through zero at \(t=1.66479365\). The continuum first-count probability by the chosen deadline is \(0.79087824\), with \(0.29616460\) of trials giving a count before any configuration hop. The latter is an independent trajectory test using the first node as a boundary. Exact within-cell rates reproduce both quantities under refinement. [A superconducting example of resolving the actual count trajectory](https://doi.org/10.1038/s41586-019-1287-z).

### Reproduction

Run python counted_detector_continuum_check.py with NumPy and SciPy. It calculates the limiting joint first-mark and configuration probabilities directly, computes an exact per-cell two-site benchmark through a node, and checks 192 Born-weighted nodal-flux examples. The theorem concerns a fixed graph with diagonal count probes. A conditional guidance flow for general interacting fields and the simultaneous spatial cutoff limit remain open.
