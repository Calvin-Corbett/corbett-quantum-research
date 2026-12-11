# Can the first phase-sensitive click select an outcome?

**Result.** In an ideal phase-sensitive receiver, a photon in a perfectly nulled arm can eliminate one path. With a positive unflagged dark-count rate, there is a strict maximum amount of path evidence in one count, even with freely adjustable displacement. A sequence of counts gives a calculable timing and error tradeoff. The same complete click history can come from a receiver preserving some coherence or one that irreversibly projects the path at its first click. A phase test conditioned on that click distinguishes these two instruments.

## 1. Turn phase into two count channels

Take two stable path states, labelled \(+\) and \(-\), which drive outgoing coherent signals with opposite phases in a collected mode. Split and phase shift the signal so that, in the two detector arms, its contributions on input \(+\) are \(+a,-a\), and on input \(-\) they are \(-a,+a\), for real \(a>0\). Thus \(a^2\) is a per-arm photon flux before displacement. Apply a common real displacement \(b\ge0\) to both arms. Each detector has an independent unflagged Poisson dark rate \(d\ge0\). With the paths stable and both detectors active, the rate pair under the \(+\) input is
\[
 r_h=d+(b+a)^2,\qquad r_l=d+(b-a)^2 .
\tag{1}
\]
For the \(-\) input the rates swap. There is no path dependence in the total rate \(r_h+r_l\), including if the receiver adjusts \(b\) from the previous count history and keeps the two arms balanced. The silence intervals then give no likelihood ratio between the paths. These are ideal collected-mode photocounts with a calibrated common dark floor and no saturation or dead time. The model assumes neither that a dark electronic pulse acts on the source nor that it is flagged. Displacement plus photon counting, including real-time control and finite dark counts, has been implemented for coherent optical signals. [Adaptive coherent-state receiver](https://doi.org/10.1103/PRXQuantum.2.020305) [Receiver review](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931423)

If \(d=0\) and \(b=a\), a count in the arm nulled for one input has strictly zero probability under that input. The no-count map on the path is scalar in this balanced receiver. With path weights \(p_+,p_-\), the first sign is distributed according to their Born weights and the waiting time is exponential at rate \(4a^2\) while the signal stays on. A finite pulse also has a no-result probability. This answers how a phase reference and the optical interaction can implement the earlier [competing trigger](independent-trigger-law.md) in a complete-mode model. Strictly local bounded-region quantum field measurements have a separate obstruction to exact nulls, discussed in [the local dark-port analysis](local-field-dark-port.md).

## 2. A dark floor puts a ceiling on a single click

For \(d>0\), write \(R(b)=r_h/r_l\). Differentiating shows that its maximum is at \(b_*=\sqrt{a^2+d}\). A complex \(b\) cannot improve it, because at fixed magnitude real alignment maximizes the rate difference and leaves the sum fixed. Thus
\[
 R_{\max}=\frac{\sqrt{a^2+d}+a}{\sqrt{a^2+d}-a},\qquad
 \ell_{\max}=\log R_{\max}=2\operatorname{arsinh}(a/\sqrt d).
\tag{2}
\]
For equiprobable input paths, the smallest wrong-path probability after a single count in this receiver family is \(\frac12[1-a/\sqrt{a^2+d}]\). The displacement giving the strongest evidence is slightly away from exact optical nulling when a dark floor is present. Under arbitrary preparation weight \(p_j\), the probability for the first reported sign \(j\) at fixed \(b\) is \([r_l+(r_h-r_l)p_j]/(r_h+r_l)\). This affine calibration can recover the ensemble weights. Any positive \(r_l\) leaves a nonzero chance that an individual report is wrong.

With equal priors and \(n\) clicks, a balanced adaptive displacement leaves the absolute log likelihood ratio at most \(n\ell_{\max}\). Therefore even the most favorable finite history in this model still has posterior error at least \(1/(1+\exp(n\ell_{\max}))\). The result uses positive rates for each sign and the equality of silence likelihoods on a shared history. It excludes an exactly conclusive finite count history under the specified dark floor, regardless of numerical confidence. To obtain exact labels from observed events here would require extra information that tags or excludes the false triggers, or a different physical coupling that supplies a genuinely dark channel.

## 3. Quantify the latency of a high-confidence declaration

At fixed \(b>0\), increment a signed score by one on a \(+\) count and decrement it by one on a \(-\) count. Stop at score \(\pm m\), for integer \(m\ge1\). Because the counts interleave at total rate \(r_h+r_l\), the probability of hitting the wrong boundary is the biased random-walk probability, and dividing the mean number of steps by that total rate gives the mean time. In detail the step drift under \(+\) is \((r_h-r_l)/(r_h+r_l)\), and the mean terminal score is \(m(1-2\epsilon_m)\). Therefore
\[
 \epsilon_m=\frac1{1+R(b)^m},\qquad
 \mathbb E T_m=\frac{m}{4ab}\tanh\bigl(m\log R(b)/2\bigr).
\tag{3}
\]
For \(d/a^2=0.1\) and \(b=b_*\), the best single-count error is \(2.3269\%\). Stopping at \(|\mathrm{score}|=2\) reduces it to \(0.0567\%\) with mean delay \(0.4762/a^2\). These are predictions of the constant-rate receiver, without forced guesses at a deadline.

For a balanced adaptive receiver the mean log likelihood gained per time under either true input at given \(b\) is
\[
 {\cal I}(b)=4ab\log R(b).
\]
If it stops with finite mean time and declares on every run with each error at most \(\epsilon<1/2\), data processing to just the reported sign gives a lower bound on the expected log likelihood at decision of \((1-2\epsilon)\log[(1-\epsilon)/\epsilon]\). The count martingale has drift \({\cal I}(b)\), so
\[
 \mathbb E T\ \ge\
 \frac{(1-2\epsilon)\log[(1-\epsilon)/\epsilon]}
      {\sup_{b\ \text{allowed}}{\cal I}(b)} .
\tag{4}
\]
A constant \(b\) with score threshold attains the bound when it maximizes \({\cal I}\) and the target log odds are an integer multiple of \(\log R(b)\). The supremum may differ from the strength that makes one count most informative. For unlimited \(b\), \({\cal I}\to16a^2\) at large \(b\). If \(d\ge a^2/3\) that is the supremum. To see this, set \(y=4a/b\) and impose \(\log R\le y\). This is equivalent to
\[
 (y/2)\coth(y/2)\ \le\ 1+(a^2+d)y^2/(16a^2),
\]
which follows from \(x\coth x\le1+x^2/3\). When \(d<a^2/3\) the leading correction at large \(b\) is \(16a^2(a^2/3-d)/b^2>0\), so a finite displacement beats the large-\(b\) rate. With a power cap use the actual allowed strengths in (4).

## 4. Check whether the first report already destroyed the phase

For an ordinary coherent receiver the optical click amplitudes are diagonal, \(K_+=\operatorname{diag}(b+a,b-a)\) and \(K_-=\operatorname{diag}(b-a,b+a)\). A separately generated, unflagged electronic dark count acts as identity on the path. If the two possible sources of a report are summed incoherently, the path instrument at a click is
\[
 {\cal J}_j(\rho)=K_j\rho K_j^\dagger+d\rho .
\tag{5}
\]
Assume the output before the stopped readout is fully captured, with no additional unobserved loss or branch-dependent free drive. The no-click evolution is scalar, and each click multiplies a path off-diagonal by \(c=b^2-a^2+d\). With a protected reference initially entangled equally with the two paths, condition on a record of \(n=n_++n_-\) clicks and score \(k=n_+-n_-\). The normalized state is supported on the two matching reference–path tags. Its concurrence is twice the magnitude of that off-diagonal, giving
\[
 {\cal C}_{n,k}=
    \frac{\left(|c|/\sqrt{r_hr_l}\right)^n}{\cosh(k\log R/2)},\qquad
 r_hr_l-c^2=4a^2d .
\tag{6}
\]
The two path diagonals are proportional to \(r_h^{n_+}r_l^{n_-}\) and \(r_l^{n_+}r_h^{n_-}\), and known signs of \(c\) can be tracked. An input-preparation or detector error can be calibrated using eigenstate click rates and a deliberately dephased reference control. Interference after reports is generally possible even though they update the observer's path odds. At \(b=a\), every optical hit is a projector in this model; dark histories still preserve phase and supply the conditional coherence. At other settings, an optical count itself can be a partial measurement. Special parameter values can give zero coherence in (6) without a separate objective event law.

For comparison, supplement (5) with a physical process that projects the path at the first observed click, without changing the result frequencies. This erases the off-diagonal while leaving the same two diagonals. It yields identical counts and times under every detector control in the stated family unless an intervening operation probes coherence. Stop on the first report, keep its timestamp and sign, then verify entanglement of the path and reference. A positive witness excludes the proposed universal projection on that report within the calibrated model. An eraser test after the later stopping boundary can use the dependence on both \(n\) and \(k\) in (6) as a cross-check. The difference is between a physical phase-sensitive process contributing evidence and a proposed rule making a state permanent when electronics report a click. Neither a high posterior confidence nor the survival distribution alone determines that rule.

Run [the numerical check](phase_click_stopping_check.py) with Python, NumPy, and SciPy. It verifies 252 first-count, stopping-time, information-rate, and conditional-coherence cases.
