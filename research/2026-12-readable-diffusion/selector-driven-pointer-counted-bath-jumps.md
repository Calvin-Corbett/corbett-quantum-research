# Reading the initial pointer from detected bath jumps

The homodyne record of a driven qubit with unobserved relaxation has a positive initial-label error when the accessible signal per pointer lifetime is finite. Here the receiver also sees time-stamped bath counts, with separate marks for upward and downward jumps. In the strong-dephasing limit, **finite-strength homodyne and the marked counts recover the initial label with vanishing error exactly when the residual hidden transition rates vanish on the switching scale.** A single registered jump prepares a known post-jump state. The part of the record that can distinguish the initial states ends at that first count.

The result assumes a Markov dilation in which the two bath channels have separately accessible output ports, with specified count efficiencies, and no dark counts. An upward mark indicates the corresponding jump channel in this dilation. The homodyne detector measures a separate field. Joint detection and the jump reset are standard quantum-filtering results. The calculation below identifies the information loss from missed jumps, including coherent transitions that do not produce a registered bath mark. [Emzir, Woolley and Petersen, compatible diffusive and counting filters](https://arxiv.org/abs/1503.04887). [Plenio and Knight, exclusive count laws and reset operators, §IV](https://arxiv.org/abs/quant-ph/9702007).

## The observed and hidden flip rates

Use the qubit and slow-time notation of the [unobserved-bath calculation](selector-driven-pointer-thermal-transition-limit.md). The Hamiltonian is $(\Omega X+\Delta Z)/2$, the measured operator is $\sqrt\kappa\,Z$, the homodyne efficiency is $\eta$, and the bath operators are $\sqrt{\gamma_i}\,\sigma_i$, with $i=\uparrow,\downarrow$. Let
$$
 r=\Omega^2/(4\kappa),\qquad \nu=r+\gamma_\uparrow+\gamma_\downarrow,\qquad
 s=\nu t,\qquad \lambda=2\kappa/\nu,\qquad
 b=2\sqrt{\eta\kappa/\nu},\qquad a_0=\Delta/(2\kappa),\qquad
 \alpha=r/\nu,\quad g_i=\gamma_i/\nu .
$$
Take $\lambda\to\infty$ with bounded $a_0$, and denote the registered fractions of the two bath channels by $\xi_i$. On the slow scale the registered intensities are $j_i=\xi_i g_i$, conditional on the appropriate origin label. The hidden intensities in the two-state limit are
$$
 h_i=(1-\xi_i)g_i+\frac{\alpha}{1+a_0^2},
 \qquad H_{\rm hid}=h_\uparrow+h_\downarrow .
 \tag{1}
$$
Thus the total upward rate is $a=j_\uparrow+h_\uparrow$ and the total downward rate is $d=j_\downarrow+h_\downarrow$. Both are at most one, and $a+d$ stays bounded away from zero when $a_0$ stays bounded. The initial $Z$ labels are equiprobable.

## The experiment up to the first registered count

For a reference Wiener record $B_s=\sqrt{\nu}Y_{s/\nu}$, let $N,M,R$ denote the unnormalized trace, signed population, and scaled transverse coherence as in the unobserved-bath calculation. Use the subnormalized no-count state, meaning that its trace is the joint likelihood of the homodyne path and no registered count through $s$. Write $p_\pm=(N\pm M)/2$ and $g=g_\uparrow+g_\downarrow$. In the no-count evolution one removes the two registered reset terms from the unconditional generator. The resulting equations are
$$
 \begin{aligned}
 dN&=-(j_\downarrow p_++j_\uparrow p_-)\,ds+bM\,dB,\\
 dM&=[(g_\uparrow-g_\downarrow)N-gM-\operatorname{Re}R+
       j_\downarrow p_+-j_\uparrow p_-]\,ds+bN\,dB,\\
 dR&=[2\lambda\alpha M-(\lambda(1+i a_0)+g/2)R]\,ds,
 \end{aligned}
 \qquad (N_0,M_0,R_0)=(1,\pm1,0).
 \tag{2}
$$
For the first count, the densities relative to time and reference Wiener prefixes are $j_\downarrow p_+$ and $j_\uparrow p_-$. A down mark sends the state to $|-\rangle$ and an up mark to $|+\rangle$, independent of the initial label given the observed mark. This holds at finite $\lambda$ because the reset operators have rank one. The fixed future dynamics start from that known state with fresh fields. Thus the whole record and the stopped record through the first count have the same discrimination power. If the record is truncated at a deterministic cutoff, the sufficient data also include the no-count branch with its homodyne prefix through the cutoff.

In the limiting classical no-count filter, write $p$ as the column vector $(p_+,p_-)^{\mathsf T}$. The density satisfies
$$
 dp=Q_0 p\,ds+b\,{\rm diag}(1,-1)p\,dB,\qquad
 Q_0=\begin{pmatrix}-d&h_\uparrow\\ h_\downarrow&-a\end{pmatrix}.
 \tag{3}
$$
Its first-count densities are given by the same formula as in (2). The classical model can be realized by a two-state chain with competing registered and hidden transitions, plus an independent Wiener observation of drift $b$ times the current label. Killing its filter at the first count gives (3). [Zakai, linear Gaussian filtering of Markov jump signals](https://arxiv.org/abs/0904.2888).

At any fixed cutoff $s_0$ and bounded $b$, the comparison between (2) and (3) controls the stopped record in total variation. In detail, $|M|\le N$ and the trace has nonpositive drift. Itō isometry gives $\mathbb E N_s^2\le e^{b^2s}$. Comparing $N$ to one plus its martingale part and using Doob's inequality bounds $\mathbb E\sup_{s\le s_0}N_s^2$ uniformly. The same coherence integration as in the unobserved-bath calculation gives
$$
 \int_0^s R_v\,dv=(2\lambda\alpha/F)\int_0^s M_v\,dv - R_s/F,
 \qquad F=\lambda(1+i a_0)+g/2.
$$
The last term is $O(\lambda^{-1})$ in $L^2$ supremum norm, since $|F|\ge\lambda$ and $|R_s|\le2\alpha\sup_{v\le s}N_v$. Also $\operatorname{Re}(\lambda/F)=(1+a_0^2)^{-1}+O(\lambda^{-1})$. Subtract the integrated no-count equations in $(N,M)$ and use Grönwall together with the same martingale estimate. The difference is $O(\lambda^{-1})$ in $L^2$ supremum norm. Integrating the differences in the first-count densities over $s\le s_0$ and adding the terminal no-count likelihoods gives $O(\lambda^{-1})$ total variation for the stopped record with terminal $Z$ in the no-count branch. If the terminal qubit is retained on that branch, the off-diagonal part raises the bound to $O(\lambda^{-1/2})$ by the coherence propagator. The comparison is uniform at fixed cutoff for bounded $b,a_0$ and rates in the stated range.

## Taking the observation duration to infinity

At a cutoff $s$, the stopped record with the qubit retained if there was no count bounds the optimal all-history error from below: future output can be generated by a channel on those data. The stopped record alone gives an upper bound. For convergent parameters with finite $b$, the two cutoff errors converge to their classical counterparts by (2)–(3). The classical laws are continuous at a fixed cutoff, by coupling marked transitions with common Poisson proposals and comparing conditional Gaussian drifts.

If a limiting registered rate is positive, the classical cutoff errors have the same limit. For example, if $j_\downarrow>0$, the function $\Pr(S_s=+,\,\tau>s)$ with first count time $\tau$ is integrable on $[0,\infty)$: its integral times $j_\downarrow$ is the probability of a down mark at the first count. It is uniformly Lipschitz by the finite-rate generator, so it tends to zero. A receiver without the terminal label can substitute minus in any cutoff rule that uses the terminal label on the no-count branch, increasing its error by at most this probability. If only the upward rate is positive the same argument uses the opposite label. If both registered rates vanish in the limit, the cutoff errors agree at long times by the [unobserved-bath argument](selector-driven-pointer-thermal-transition-limit.md#the-error-over-all-observation-times), including the absorbing case. Taking $\lambda\to\infty$ first at fixed cutoff and then sending the cutoff to infinity proves convergence of the optimal all-history error to the classical stopped-record error.

For example, let $p^{(+)}$ and $p^{(-)}$ solve (3) under the same Wiener reference law, with the two different initial labels. The exact classical error at a cutoff $T$ is
$$
 \begin{aligned}
 e(T)=\frac12\int_0^T \mathbb E_{\rm ref}\big[
   j_\downarrow\min(p_+^{(+)},p_+^{(-)})
   +j_\uparrow\min(p_-^{(+)},p_-^{(-)})\big]\,ds\\
  +\frac12\mathbb E_{\rm ref}\min(N_T^{(+)},N_T^{(-)}).
 \end{aligned}
 \tag{4}
$$
This expression integrates the overlap of the initial-label likelihoods separately on the marked-count and no-count outcomes. Its limit includes the possibility of never observing a count.

## When a readout can be exact

If $H_{\rm hid}=0$, the first mark identifies the initial label because no hidden transition precedes it. If one label has no exits, the event of no count at infinite time identifies that label. For $H_{\rm hid}>0$ and finite $b$, the two initial hypotheses can give overlapping stopped records even if the receiver is given the terminal label at some cutoff. For instance, consider initial plus with exactly one hidden down flip at time $v\in[0,1]$ and no other transitions through slow time one. Its subprobability mass is
$$
 h_\downarrow\int_0^1 e^{-dv-a(1-v)}\,dv.
$$
Under initial minus, take no transitions through time one, of probability $e^{-a}$. Both paths have no counts and terminal label minus. Conditional on the hidden flip time, their reference-normalized Gaussian observation laws differ by a constant drift $2b$ up to $v$, and have overlap $2\Phi(-b\sqrt v)$. The minimum of the two densities is concave in the density of the mixture over $v$, so its integrated overlap is at least $2\Phi(-b)$ times the smaller subprobability mass. Since $a,d\le1$, that smaller mass is at least $e^{-1}h_\downarrow$. Interchanging plus and minus gives the companion bound. The all-history error therefore satisfies
$$
 \boxed{\displaystyle e(\infty)\ \ge\ e^{-1}\Phi(-b)\,
                  \max(h_\uparrow,h_\downarrow).}
 \tag{5}
$$
Here $\Phi$ is the standard normal distribution function. In (5) the factor $1/2$ from equal priors cancels the factor two in the Gaussian overlap. The future record after time one is generated from the same terminal label, so it cannot eliminate this overlap.

Consequently, along strong-dephasing sequences with bounded $b$ and bounded detuning, the quantum error tends to zero exactly if $H_{\rm hid}\to0$. For necessity take a subsequence with convergent bounded parameters and use (5). For sufficiency the only subsequential limits have zero hidden rates. This is an initial-label statement for the specified measurement access. In particular, even perfect bath counters leave the Hamiltonian-induced term in (1), unless its share of the switching rate tends to zero. Independently, $b\to\infty$ gives vanishing error by using the homodyne record alone.

## Counting alone and the cost of a nearly dark label

When $b=0$ the vector in (3) is $e^{Q_0s}p_0$. With both registered rates equal to $j>0$ and both hidden rates equal to $h$, the first-count time has rate $j$ independent of the initial label. Conditional on its time $s$, the mark gives the sign of a two-state signal that has had hidden flips of rate $h$, so the conditional error is $(1-e^{-2hs})/2$. Averaging gives $h/(j+2h)$.

A slow-to-emit label changes the small-hidden-rate law. Uniformly when $a+d$ stays bounded away from zero and $H_{\rm hid}$ is small, at least one registered rate $j_{\max}$ is bounded away from zero. Consider the rule that uses the first mark if it occurs by a cutoff $T$, and otherwise guesses the label opposite the origin of the faster registered channel. Its error is at most $H_{\rm hid}T+\tfrac12e^{-j_{\max}T}$: errors other than missing a count from that faster state require at least one hidden transition by $T$. A logarithmic cutoff gives an $O(H_{\rm hid}\log(1/H_{\rm hid}))$ error. Time-resolved photon readout and the relevance of a late first photon are established in bright/dark fluorescence models. [Myerson et al., time-resolved photon discrimination](https://arxiv.org/abs/0802.1684). [Langer, bright/dark first-photon analysis, Eq. (2.34) and following](https://www.nist.gov/system/files/documents/2017/05/09/langer_phdthesis.pdf#page=50).

The logarithmic order is sharp in the counting-only class even with hidden flips in both directions. In common time units take $j_\downarrow=1$, $j_\uparrow=0$, and $h_\uparrow=h_\downarrow=\epsilon>0$. The count occurs almost surely and its mark is always down. Its time nevertheless distinguishes the hypotheses. Let
$$
 \mu=\tfrac12(1+2\epsilon-\sqrt{1+4\epsilon^2}),\qquad
 v=\tfrac12(1+2\epsilon+\sqrt{1+4\epsilon^2}).
$$
The difference of first-count CDFs for initial plus and minus satisfies the characteristic equation of $Q_0$, with zero initial value and initial derivative one. It is $(e^{-\mu s}-e^{-v s})/(v-\mu)$. The densities cross once, at $s_*=\log(v/\mu)/(v-\mu)$, so the optimal rule guesses plus exactly for an earlier count. At the crossing the CDF difference is $e^{-\mu s_*}/v$. The error is
$$
 e(\infty)=\tfrac12(1-e^{-\mu s_*}/v)
  =\frac{\epsilon}{2}\big[\log(1/\epsilon)+1\big]
    +O\big(\epsilon^2\log^2(1/\epsilon)\big).
 \tag{6}
$$
This example allows the symmetric hidden rate to come from the coherent drive in (1), with perfect monitoring of the only direct bath channel. Rescaling all rates by a common factor only changes the time coordinate of a counting-only record.

For the continuum selector this gives a physical way around an unobserved-bath error floor. The observation must carry a trustworthy mark for the transitions that erase the label. When a transition erases it without such a mark, later access to the emitted record can preserve the record but cannot resolve the overlap quantified in (5). [Continuum selector question, PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Independent checks

Direct matrix-exponential quadrature of both count densities matched (6) within $3\times10^{-12}$ for $\epsilon=0.1,0.01,0.001,0.0001$. A separate simulation of $1.2$ million recurrent jump histories at $\epsilon=0.05$ gave $0.089549\pm0.000261$ (one sampling standard error), against $0.089655$ from (6). A coupled reference-Wiener propagation with two partial counters, $b=1$, and terminal $Z$ on the no-count branch gave $\lambda$ times the total variation of the stopped experiments of about $0.0284,0.0248,0.0239$ for $\lambda=32,128,512$ on the finer grid. The two grid resolutions agreed within the sampling uncertainty. These checks use finite discretizations for the diffusive comparison, whose continuum bound follows from (2)–(3).
