# Can the first thermal exchange identify the input path?

**Result.** Two warm receivers can identify a single excitation's input path exactly if they record the direction of each local excitation transfer. The first such record has the Born probabilities and a calibrated exponential waiting limit. An unsigned receiver has a nonzero error. Missing an entire early exchange can make exact recovery impossible even with every later output available. A reversal test distinguishes a model in which the exchange itself selects an outcome from an ordinary coherent exchange that is read later.

## 1. A transfer that identifies the path

Take two equal-gap signal modes \(A,B\), modeled as two-level systems, with one initial excitation. Write \(\lvert A\rangle=\lvert10\rangle\), \(\lvert B\rangle=\lvert01\rangle\). Each receiver supplies a fresh equal-gap two-level cell per cycle, independently in \((1-q)\lvert0\rangle\langle0\rvert+q\lvert1\rangle\langle1\rvert\), with \(0<q\le1/2\). Its input occupation may be sampled and logged beforehand because it is independent of the signal. Each signal mode interacts only with its own cell. Use an excitation-conserving exchange
\[
U\lvert10\rangle=\cos\theta\lvert10\rangle-i\sin\theta\lvert01\rangle,\qquad
U\lvert01\rangle=\cos\theta\lvert01\rangle-i\sin\theta\lvert10\rangle ,
\]
acting as the identity on the zero- and two-excitation sectors. The pair in this equation consists of one signal mode and its cell. Let \(r=\sin^2\theta\) be the transfer probability on mismatched occupations and take \(0\le\theta\le\pi/2\). Repeated exchange models and two-point energy readout are established techniques. The use here is to compare what counts as the first conclusive event under different access to the same receiver. [Ciccarello et al., repeated interactions](https://arxiv.org/abs/2106.11974) [Jarzynski and Wójcik, energy change readout](https://arxiv.org/abs/cond-mat/0404475) [Solfanelli et al., quantum processor experiments](https://doi.org/10.1103/PRXQuantum.2.030353)

Read the difference of each outgoing cell occupation and its initial value. Before the first nonzero difference, a definite-path calibration leaves the signal on its original path. There are two possible ways to obtain a conclusive mark:

- A cell **gains** a quantum, so its signal mode was occupied.
- A cell **loses** a quantum, so its signal mode was empty and the other signal mode was occupied.

Both can happen in one cycle and then name the same input path. A gain and a loss exchange the same energy \(\hbar\omega\) with opposite signs. The inference uses exact local conservation and a known single-excitation input, with no cross-channel exchange. It distinguishes the *input* path even when the exchange changes the final signal occupation. In particular, a reverse thermal transfer can identify the input without absorbing the original excitation. Unlike a nondestructive copy into a thermal equilibrium memory, the initial signal here supplies a known excitation constraint. [Equilibrium memory comparison](energy-shell-detector-records.md)

## 2. First time and Born label

On the occupied side let \(\ell=(1-q)r\) be the probability for the receiver to gain a quantum. On the empty side let \(g=qr\) be the probability for the receiver to lose one. The two transfers are independent conditional on a definite input path. The per-cycle probability of silence is
\[
s=(1-\ell)(1-g)=1-r+q(1-q)r^2.
\]
The fine-grained exchange operators of any nonzero first mark vanish on one input sector. Each cycle's no-transfer operators are diagonal on the one-excitation sector, and the summed no-transfer effect there is \(sI\). For any input state \(\rho\) on that sector, the first-transfer law is therefore
\[
\Pr(T=n,\ J=j)=s^{n-1}(1-s)\langle j|\rho|j\rangle .
\]
A run eventually registers an exact label with probability one when \(r>0\) and every cycle is observed. This timing is a statement about the physical instrument with both occupations accessible. Counting only unlabelled amplified output pulses need not implement that instrument. Autonomous thermal detectors can supply ready-state gain and still produce dark counts in their output. [Schwarzhans et al.](https://doi.org/10.1103/wm5p-tjtg)

For a cycle duration \(\Delta t\), take \(r=\kappa\Delta t+o(\Delta t)\) with \(q\) fixed. In the limit the four exchange rates come from \(\sqrt{\kappa(1-q)}\,\sigma_-\) and \(\sqrt{\kappa q}\,\sigma_+\) on each signal mode. On the initial one-excitation subspace the total rate is exactly \(\kappa I\), since there is one occupied and one empty mode. A marked jump law would have exponential first time of rate \(\kappa\), with the same Born label rule and no path bias during unconditioned silence. The mathematical choice of an actual marked jump is a physical premise of that candidate.

## 3. What an incomplete calorimeter loses

If the public record keeps only which side changed, erasing both the sign and the occupation values, at equal priors the smallest conditional error on the first reported exchange is
\[
\frac{g-\ell g/2}{\ell+g-\ell g}.
\]
With one site marked, the maximum-likelihood rule names that site because \(\ell\ge g\). With both marked, the outcome is equally likely. The error tends to \(q\) in the weak-exchange limit. If only outgoing occupations are kept, every finite sequence of such occupations is possible on either initial path for \(0<q<1\), \(0<r<1\). One contributing history starts each cell in its recorded outgoing occupation and undergoes no exchange. As controls, a full swap places the signal occupation directly in the outgoing cell, and a zero-temperature cell has a known incoming occupation without an input measurement.

There is a stronger limitation if the first collision's cells and their records are lost entirely before any conclusive mark is stored. Tracing out each cell changes the signal occupation by \(n\mapsto (1-r)n+qr\) in expectation. Both branches have strictly positive probabilities for all four joint signal occupations when \(q>0\) and \(0<r<1\). Subsequent measurements on the remaining signals and fresh receivers cannot produce an error-free declaration about the input from any nonzero-probability record. Full-rank branch states remain mutually absolutely continuous under any such processing.

The exact total variation distance between the two remaining occupation laws is \(1-r\). Their probabilities for \(\lvert00\rangle\) and \(\lvert11\rangle\) agree, and the difference on \(\lvert10\rangle\) is \((1-\ell)(1-g)-\ell g=1-r\). For equal priors the minimum eventual error is at least \(r/2\), attained by directly reading the remaining two signal occupations and choosing randomly on a tie. After \(m\) wholly unlogged collisions of strengths \(r_i\), the total variation distance is \(\prod_i(1-r_i)\), by composing the identical one-mode affine occupation maps at both sites. At zero temperature the minimum average error is continuous in \(q\), but the support statement changes. A surviving excitation can give an exact answer after a missed collision in that limit. This is a loss of the ability to certify the initial path, even if later transfers follow conservation perfectly.

## 4. Did the unobserved transfer itself make the choice?

Retain a protected reference and all the interacting cells. Prepare the same input occupation tags and interactions on every run. After the last interaction, either read the cells in number or reverse the full sequence coherently. No outgoing occupation or other copy of it should be read before that decision. For ordinary unitary exchange the reversal restores the reference entanglement, \(V=1\), for every sample of the thermal input tags.

For a candidate that physically projects the input path at the first transfer even on a reversal run, every history containing a nonzero transfer loses the corresponding reference coherence. For each no-transfer cell the product of the amplitudes on the two logical paths is \(\cos\theta\), independent of its incoming occupation. Summing over the input tags leaves unnormalized reference coherence at most \((1-r)^N\) after \(N\) cycles. This is twice the norm of the off-diagonal reference block for a balanced initial Bell state. Deterministic controls on the signal and cells, even using the input tags, cannot exceed that bound. For \(r=1/4\) and four cycles it is \(0.31640625\), while coherent reversal gives one. With \(N\Delta t\to t\) the bound becomes \(e^{-\kappa t}\). This tests an intrinsic exchange-trigger rule in this setup. An irreversible environmental record can also reduce the echo, so uncontrolled leakage must be measured independently. [Protected reference and unobserved records](causal-pointer-echo.md)

The [reproduction](thermal_first_exchange_check.py) constructs the exchange instrument from its unitary and checks 264 cases covering signed and unsigned outcomes, missing records, the continuum limit and coherent inversion. The exact label is available when the specified measurements are made. A physical process that makes the outcome actual even when those measurements can be undone is the separate hypothesis tested by the echo.
