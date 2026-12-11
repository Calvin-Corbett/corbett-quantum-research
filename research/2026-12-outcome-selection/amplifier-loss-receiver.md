# Which lost amplifier output prevents an exact detector label?

**Result.** For the dual-arm pair amplifier, loss in both accessible outputs of each arm removes every error-free method of identifying the input path, including coherent joint measurements. If the idlers are kept perfectly, a weaker inverse amplifier can cancel the spontaneous-pair noise from a lossy signal output. At gain ten with half the signal photons transmitted, direct number comparison gives an exact label on \(1.65\%\) of runs. The inverse receiver gives \(9.09\%\), and the optimal joint receiver gives \(16.07\%\). The distinction concerns the optical information available to a detector, before any premise that reading it makes one result actual.

## 1. A noise-canceling receiver for one lossy output

Use the [dual-arm pair amplifier](amplifier-pair-record.md), with one initial signal photon shared between arms. In an arm let \(a,b\) be the signal and vacuum idler. An ideal squeezer of intensity gain \(G>1\) gives \(a'=\sqrt{G}a+\sqrt{G-1}b^\dagger\) and \(b'=\sqrt{G}b+\sqrt{G-1}a^\dagger\), in a fixed pump phase convention. Take independent vacuum loss environments after each amplifier. Coherent noise cancellation using a correlated idler has been demonstrated in optical amplifiers. Here the target is an exactly dark detector for a definite Fock-state path. [Caves et al.](https://arxiv.org/abs/1208.5174) [Kong et al.](https://doi.org/10.1103/PhysRevLett.111.033608)

First keep the idler perfectly and transmit the signal with efficiency \(\eta\). Write \(\lambda=1-1/G\), \(t=\eta\lambda\), and \(\alpha=(1-\lambda)/(1-t)=1/[G-(G-1)\eta]\). Put a second, phase-reversed squeezer at the receiver with squeeze parameter satisfying \(\tanh r_{\rm rec}=\sqrt t\). Its decoded signal is
\[
a_{\rm rec}
 =\frac{\sqrt{\eta}\,a'+\sqrt{1-\eta}\,e_s-\sqrt t\,b'^\dagger}{\sqrt{1-t}}
 =\frac{\sqrt{\eta/G}\,a+\sqrt{1-\eta}\,e_s}{\sqrt{1-t}} .
\tag{1}
\]
The original vacuum idler cancels. The decoded mode is a pure-loss version of the input with transmissivity \(\eta\alpha\). In the blank arm it is exactly vacuum. One photon registered in a decoded arm identifies the input path, with success probability \(\eta\alpha\) and no wrong-arm clicks in the ideal model. Extra vacuum loss *after* decoding lowers the success probability without populating the blank arm. By comparison the original signal-idler number difference identified the path with probability \(\eta\alpha^2\) because all signal photons from the seeded arm had to survive.

Now keep the signal perfectly and transmit the idler with efficiency \(\eta_i\). Reverse with \(\tanh r_{\rm rec}=\sqrt{\eta_i\lambda}\). The decoded idler is a linear combination of vacuum annihilation operators with no signal input. It is vacuum and factors from the decoded signal. The decoded signal is a quantum-limited amplifier of gain \(G_{\rm eff}=G-(G-1)\eta_i\). Its definite-input states commute in the number basis and the seeded state's support contains every positive number. Therefore the receiver has no way to beat the \(1/G_{\rm eff}\) exact-label probability of the original number-difference test in this case.

## 2. Why losing photons in both outputs removes every exact mark

For an input Fock number \(s\) and vacuum idler, the amplified state has amplitudes proportional to \(\sqrt{\binom{k+s}{s}}\lambda^{k/2}\) in \(\lvert k+s,k\rangle\). If the loss environments carry away \(\ell_a,\ell_b\) photons, the surviving state lies in the sector of number difference \(d=s-\ell_a+\ell_b\). The environment is inaccessible, so each such loss pattern contributes a positive rank-one term to the surviving density operator.

Assume both efficiencies are strictly between zero and one, and fix any integer \(d\). Choose \(\ell_a=(s-d)_++h,\ \ell_b=(d-s)_++h\) for all \(h=0,1,\ldots\). In the basis \(\lvert m+d_+,m+d_-\rangle\), with \(d_+=[d]_+\) and \(d_-=[-d]_+\), the conditional vector has coefficients proportional to
\[
b_m\, (m+Q+1)_h,\qquad b_m=
(\sqrt{\lambda\eta_a\eta_b})^m
\frac{(m+Q)!}{\sqrt{(m+d_+)!(m+d_-)!}},\qquad
Q=d_-+(d-s)_++s .
\tag{2}
\]
Here \((x)_h=x(x+1)\cdots(x+h-1)\). Equation (2) follows by multiplying the amplifier amplitude by the two beam-splitter loss amplitudes. The nonzero proportionality constant can depend on \(h\) but not on \(m\).

The polynomials \((m+Q+1)_h\) span all polynomials in \(m\). If a vector \(v\) is orthogonal to all these conditional vectors, the analytic function \(\sum_m v_m^* b_m z^m\) has all derivatives zero at \(z=1\). Its radius exceeds one by exponential decay of \(b_m\). It is therefore identically zero, and \(v=0\). This holds in every number-difference sector. Each reduced state has full support, including the seeded state, which need not be Gaussian. Consequently both two-arm branch states have full support. A positive measurement effect with zero probability on one branch must be zero. This rules out any nontrivial exact declaration, even with a coherent joint measurement on all accessible outputs. [Raynal and Lütkenhaus, mixed-state unambiguous discrimination](https://arxiv.org/abs/quant-ph/0502165)

The conclusion uses nonzero gain, independent loss in both accessible legs of each arm, and an inaccessible loss environment. It holds for arbitrarily small positive loss. Approximate error rates can still be small, and the conclusion does not say whether a record exists in modes that escaped the receiver.

## 3. Exact joint performance with perfect idlers

With perfect idlers and lossy signals, a coherent joint test across both arms can outperform (1). Let \(\beta=1-\alpha\), \(B=(1-\eta)/(1-t)\). In one arm's shared number-difference sector \(d=-j\), \(j\ge0\), the two conditional states are pure because the signal loss count is fixed by \(d\) and the input branch. Their probabilities are
\[
p_{0,j}=\alpha\beta^j,\qquad
p_{1,j}=p_{0,j}\alpha B(j+1+t).
\]
The seeded branch alone also has an exclusive \(d=1\) result of probability \(\eta\alpha^2\). In the common sector the seeded vector has the extra amplitude factor \(m+j+1\) relative to the blank vector. The blank weights in \(m\) have a negative-binomial distribution of order \(j+1\) and ratio \(t\). The mean and second moment of that factor give the normalized overlap
\[
c_j=\sqrt{\frac{j+1}{j+1+t}}.
\]

The two-arm states are block diagonal in \((d_A,d_B)\). Measuring that pair jointly without further resolving either count preserves all coherence available inside the block. In a common block \((j,k)\) the unnormalized priors are \(a=p_{1,j}p_{0,k}/2\), \(b=p_{0,j}p_{1,k}/2\), and the state overlap is \(c=c_jc_k\). The exact optimum is the sum of the exclusive success and the block successes \(a+b-F(a,b,c)\), where
\[
F(a,b,c)=
\begin{cases}
2\sqrt{ab}\,c,& c^2\le\min(a,b)/\max(a,b),\\
\min(a,b)+\max(a,b)c^2,&\text{otherwise}.
\end{cases}
\]
This is the minimum failure from two-state unambiguous discrimination within a block. One way to derive it is to use branch failure probabilities \(f_a,f_b\) with \(f_af_b\ge c^2\) and minimize \(af_a+bf_b\), with \(0\le f_a,f_b\le1\). [Jaeger and Shimony](https://doi.org/10.1016/0375-9601%2894%2900919-G)

For \(G=10,\eta=1/2\), the exact declarations are \(0.01652893\) for direct number comparison, \(0.09090909\) for the independent inverse receivers, and \(0.16065388\) for the optimal joint measurement. The joint optimum also tends to zero at high gain with any fixed \(0<\eta<1\). More precisely it is \(\eta\alpha\log(1/\alpha)+O(\alpha)\). To see this, use the one-sided detector of the more likely branch in each common block as a baseline. Under independent \(j,k\) with law \(p_0\), its common-block success is
\[
\frac{\alpha B t}{2}\left(1+\mathbb E\frac{\max(j,k)+1}{\min(j,k)+1+t}\right).
\]
The minimum is geometric with ratio \(\beta^2\), and is independent of the gap \(|j-k|\), whose mean is \(2\beta/[\alpha(1+\beta)]\). The reciprocal denominator has mean \(2\alpha\log(1/\alpha)+O(\alpha)\). The exact optimizer differs from the baseline only in blocks with gap at most two, from \((\max(j,k)+1)(\min(j,k)+1)\le(\min(j,k)+1+t)^2\). Those blocks have total prior weight \(O(\alpha)\). Thus amplification increases the number of output photons without making an exact record more available at large gain under fixed signal loss.

## 4. A physical control of the exact-record boundary

Use identical gain and signal attenuation while varying only the idler attenuation. For \(\kappa=\sqrt{\eta_a\lambda/\eta_b}<1\), one can tune the reverse squeezer to cancel the original vacuum idler in the decoded signal. Loss of the idler still injects a creation term from a second independent vacuum. On a blank input the decoded mean is
\[
N_{\rm dark}=\frac{\kappa^2(1-\eta_b)}{1-\kappa^2},
\qquad
\Pr(\text{blank click})=\frac{N_{\rm dark}}{1+N_{\rm dark}}.
\]
The click equation assumes ideal on-off number readout of a thermal decoded blank. For example at \(G=10,\eta_a=0.5,\eta_b=0.99\) it predicts a blank-click probability of about \(0.826\%\), compared to zero for an ideal intact idler. Calibrate ordinary detector dark counts and verify the gain, pump phase and loss locations. This test distinguishes an exact record made by the coherent receiver from one inferred by comparing the original counts. A hypothesis that writes an earlier record on an independent physical carrier needs access to that carrier or an additional dynamical consequence to be tested.

The [reproduction](amplifier_loss_receiver_check.py) checks 300 conditional-sector, physical decoder, joint optimum and span cases. It verifies predictions for the stated ideal channels. No new optical measurements were taken.
