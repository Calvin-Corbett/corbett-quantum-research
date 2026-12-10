# Can independent detector clocks decide a single outcome across space?

**Result.** A race of independent local clocks cannot supply exactly one public click when the detectors are spacelike separated. If both clocks can report on the same trial, the model predicts far too many double clicks in published data. If only the winner may report and an isolated clock retains its original law, enabling the other detector changes at least one local click rate. No rule for who wins a tie, or ordering of the spacelike attempts, removes that marginal change. A replacement law uses local absorption couplings and mutually exclusive, correlated events. It has a well-defined distribution with no frame-dependent first step and no remote-gate signal.

## 1. A direct check of independent public clocks

The [competing-trigger note](independent-trigger-law.md) put several channels in one apparatus with a shared latch. The refinement argument there makes each channel of weight \(w\) contribute \(w\) times a common hazard while the apparatus remains ready. Extending this to two detectors that cannot communicate before their deadlines requires a separate physical assumption about how their public clicks are coordinated.

[Guerreiro et al.](https://doi.org/10.1016/j.physleta.2012.05.019) sent a heralded single photon through a beam splitter to detectors about 10 m apart. The matched detector paths put the candidate absorptions within about 1 ns of each other, compared with about 33 ns for a light-speed trip between detectors. In their [Table I](https://arxiv.org/pdf/1204.1712#page=4) the spacelike singles probabilities conditioned on a herald are \(p_A=0.01703\) and \(p_B=0.01090\). The triple-count run reported four double clicks in \(N_H=17.145\times10^6\) heralds. The authors also tested timelike separation and reported four double clicks there, with a different number of heralds and slightly different singles rates.

Independent public flags calibrated to the spacelike singles would have mean double count \(N_H p_Ap_B\simeq3183\), compared with four observed. The ratio of observed counts to that product prediction is \(0.00126\). Treating the singles estimates as fixed, the one-sided 99% Poisson upper mean for four observed counts is 11.60, or 0.00365 of the independence prediction. Singles and triples came from separate runs. This comparison takes the published window matching and singles calibration as representative of the triple run, with no subtraction of accidental counts or new timing reconstruction. The reported four were consistent with the authors' background estimate. The empirical discrepancy is relevant to unconditional independence given the herald and calibrated apparatus. It allows, for example, a hidden common variable that directs each herald to one arm, or an exclusive law with correlated detector events. This experiment held the detector settings fixed and did not test the remote-gate comparison below.

## 2. An exclusive independent race would change a remote count rate

Let the two spacelike devices have independently switchable physical gates. If it is the only detector enabled, device \(j\) has a potential report with probability \(q_j>0\) in its calibrated window. Suppose both candidate marks remain independent with these same probabilities when both detectors are enabled. Suppose a public mark needs a candidate at its detector, and at most one candidate can be made public. Write \(p_A^{11},p_B^{11}\) for the public probabilities when both gates are enabled. Exclusivity and the independent candidate probabilities imply
\[
p_A^{11}+p_B^{11}\le \Pr(C_A\cup C_B)=q_A+q_B-q_Aq_B .
\]
Each marginal is at most its local candidate probability. Thus the increase in local report probability from turning the other gate off obeys
\[
(q_A-p_A^{11})+(q_B-p_B^{11})\ge q_Aq_B.
\tag{1}
\]
One device must show an increase of at least \(q_Aq_B/2\). Equality in the sum holds when every trial with at least one candidate gets some public report. This result is independent of who wins when both candidates occur. It holds for an ordering by any fixed slicing, an ordering chosen at random, or any other rule that chooses between those candidates. It also allows clocks with arbitrary passive rates or timing jitter inside the windows. A model could avoid the bound by changing the local candidate law when a distant gate is enabled or by correlating the candidates. Both are additional premises.

For a concrete clock take an ideal balanced split, \(w_A=w_B=1/2\), and calibrate the occupied-arm response so that its survival is \(1/4\) at the deadline, corresponding to integrated hazard \(\log4\). The unconditioned candidate survival of a half-weight arm in the original clock proposal is then \(e^{-(\log4)/2}=1/2\). With the same time profile for both gates, an independent race with a shared instantaneous latch gives \(p_A^{11}=p_B^{11}=0.375\), but \(p_A^{10}=p_B^{01}=0.500\). Equation (1) shows that no alternative ordering of the independent attempts can make both marginals invariant. Quantum absorption predicts 0.375 in each arm whenever its own gate is enabled. The \(12.5\) percentage-point change is a prediction for the incorrectly extended race, not an effect measured in the 2012 experiment.

To test that specific extension, randomly enable or disable the two receivers independently, after the source emits and with each setting choice and response window spacelike to the distant response. Disabling must eliminate the candidate interaction during the gate. One possible control switches the unmeasured mode into a coherent delay whose later readout is outside the analyzed window. Software masking of an already registered click does not test the extension. Include every herald and measure each local marginal against both settings on the other side. Confirm the local occupied-arm response and the no-interaction setting independently. This would directly test how a proposed shared latch responds to a remote change of readiness. No-signaling of ordinary quantum instruments is the control. [Ghirardi, Rimini and Weber](https://doi.org/10.1007/BF02817189).

## 3. A consistent law for two local gates

Use the one-excitation state \(\sqrt{w_A}|10\rangle+e^{i\phi}\sqrt{w_B}|01\rangle\) with \(w_A+w_B=1\). Let \(S_j(u_j)\) be survival until local proper time \(u_j\) when that arm is initially occupied, and \(k_j(u_j)=-S_j'(u_j)\) its click-time density. The local vacuum cannot generate a true absorption click in this ideal model. A local no-click operation multiplies the occupied mode by \(\sqrt{S_j}\) and leaves its vacuum unchanged. A local click at \(u_j\) is an amplitude to remove the local excitation, with density operator amplitude \(\sqrt{k_j(u_j)}\,|0\rangle\langle1|\). A continuum of readout times is the limit of small locally calibrated time intervals. With an ideal memory the absorbed excitation enters a local recorded mode. This is a model of two localized mode couplings, with the apparatus readout included to specify the events; causal composition of spacelike instruments is more generally studied by [Fewster and Verch](https://doi.org/10.1007/s00220-020-03800-6).

The operations on the two modes commute. Applying absorption in both arms annihilates the one-excitation input. For any pair of endpoints the exclusive probability distribution is
\[
\begin{aligned}
F_A(u_A)&=w_A[1-S_A(u_A)],\qquad F_B(u_B)=w_B[1-S_B(u_B)],\\
\Pr(\text{both click})&=0,\qquad
R(u_A,u_B)=\Pr(\text{neither clicks})=w_A S_A(u_A)+w_B S_B(u_B).
\end{aligned}
\tag{2}
\]
Thus the count in either arm depends only on its own calibrated response. The joint no-click probability depends on both settings. These probabilities and the mutually exclusive time densities define a normalized distribution on possible records for all pairs of deadlines, and either order of computing the local updates gives the same joint record law. When both arm responses approach unit efficiency with no dark counts or loss, exactly one public absorption appears with probabilities \(w_A,w_B\).

This distribution can be used as an explicit stochastic law for actual marked events if one adds the premise that one history is realized with the specified probabilities. It can be evaluated using either local clock; no physical before-and-after direction between spacelike operations is needed to calculate the result. In the fixed path-counting experiment it is also representable by a draw of a hidden arm followed by that arm's local clock. That equivalence does not imply that physically projecting away the other arm at preparation explains the interference or steering available in different readout settings. [Fuwa et al., single-photon steering with homodyne readout](https://doi.org/10.1038/ncomms7665). A stochastic model for actual relativistic events has to address the other settings and dynamics too, as in the broader problem considered by [Tumulka](https://arxiv.org/abs/2002.00482).

### The extra clock correlation required by the observed constraints

Equation (2) also follows directly from exact exclusivity and locally calibrated no-signaling marginals via \(R=1-F_A-F_B\). Where \(R>0\), define \(\lambda_j\) as the conditional click hazard per local elapsed time on the cohort where neither report has arrived. In particular,
\[
\lambda_A(u_A,u_B)=\frac{F_A'(u_A)}{R(u_A,u_B)},\qquad
\lambda_B(u_A,u_B)=\frac{F_B'(u_B)}{R(u_A,u_B)} .
\tag{3}
\]
Consequently
\[
\partial_{u_B}\lambda_A=\partial_{u_A}\lambda_B=\lambda_A\lambda_B .
\tag{4}
\]
The increase of \(\lambda_A\) as the distant **no-click** window grows is a property of a conditioned ensemble. A local observer who has not received the distant record sees the unchanged \(F_A\). When one response is advanced with a genuine click, the other has no excitation left in the selected state. These cases together conserve the unconditional local counts.

The law for independent candidate clocks would instead have \(\partial_{u_B}\lambda_A=0\) before the winner. Equations (3)–(4) give the specific additional dependence required by exclusive counts. When both clocks have the same survival along a shared time parameter, \(R=S_A=S_B\) and \(\lambda_j=w_j(-S'_j/S_j)\), which agrees with the balanced-apparatus race while both are ready. Changing either gate exposes the difference between the two laws. General multiphoton backgrounds, dark counts, or finite selection errors require additional recorded categories and then (3) is not exact.

## 4. A separate check for selection before a reported click

The public gate test uses only counts. It cannot tell whether collapse happened earlier on a run with no visible absorption. For that question, entangle the rail with an untouched reference \(R_{\rm ref}\). After no report in either window, an ideal pair of local, branch-preserving no-report instruments leaves the unnormalized state
\[
\frac{\sqrt{S_A}|0\rangle_{R_{\rm ref}}|10\rangle+
      \sqrt{S_B}|1\rangle_{R_{\rm ref}}|01\rangle}{\sqrt2}.
\]
When the survival probabilities are matched, every such state recovers the original Bell correlation after coherent recombination in the common future. If the gates are imbalanced, attenuate the larger remaining amplitude by \(\sqrt{\min(S_A,S_B)/\max(S_A,S_B)}\) using a calibrated local filter. The total probability of acceptance and exact recovery under the ideal model is then \(\min(S_A,S_B)\) on original Bell trials. A prior irreversible projection that deletes an entire rail alternative leaves no reference entanglement on that trajectory. An observed fidelity \(F_{\rm accepted}\) with the intended Bell state limits such a selected fraction in the accepted cohort to \(2(1-F_{\rm accepted})\), provided later operations cannot restore entanglement across the reference partition from a separate copy. Count failed trials, and separately calibrate ordinary leakage to the detector on its no-report branch. A destructive shutter is unsuitable where coherent recovery is the comparison.

Together the gate and recovery tests ask different physical questions about the proposed process at a definite time. Exclusive correlated records are required by the counts. Whether the conditional state is actually and irreversibly reduced before a report is a further hypothesis. A dynamical rule that realizes one history remains outside the detector instruments tested here.

### Checks

The spatial and counting inputs were read from the published experiment's Figures 2–5 and Table I. The Poisson comparison was recalculated on the four reported raw doubles. Independent evolution over 400 seeded asynchronous detector schedules checked both local marginals, the joint no-report probabilities, the exact filter recovery, and the ordering-independent race identity. Numerical residuals were below \(6\times10^{-16}\). Seed 20261210. The random-gate and reference recovery experiments are proposals, not reanalyses of data from switched gates.
