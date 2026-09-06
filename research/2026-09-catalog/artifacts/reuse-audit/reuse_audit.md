# Testing the model: matching the rates is not enough

Working calculation, 5 September 2026. Directed by Calvin Corbett; calculations and checks performed by the assistant. Unreviewed by a human physicist. No claim of a discovery, research priority, or experimental confirmation.

## In everyday language

The model passed the single-measurement calculation because we started its added influence in a fair, unbiased condition. I tested what happens when we prepare another particle the same way and reuse the influence immediately.

It remembers the previous result. That changes the next result's chances, even with the two rates perfectly matched.

| Fresh particles prepared for a 20% chance of red | Model's predicted chance of red |
|---|---:|
| First measurement, with an initially unbiased influence | 20% |
| Second measurement, immediately reusing that influence | 10.4% |
| After many such repetitions | About 5.88% |

These are calculated probabilities across repeated sequences, not laboratory observations. We added an explicit reuse procedure to the earlier single-measurement model: refresh the particle and apparatus state, retain the same fluctuating influence, and restart. The result reveals a missing part of a reusable detector theory; it does not contradict the earlier calculation with a fresh unbiased influence.

I also tested a mathematical way to keep the two rates matched. Let one common clock control both. Speeding that clock up or down preserves the single-measurement probabilities. But making both rates follow exactly the same clock is another assumed rule, unless a physical mechanism explains it. Merely saying that both come from the same field does not establish their equality.

Giving every trial a fresh independent influence fixes the repetition problem mathematically. Waiting while the influence changes also reduces the problem. Neither is yet a physical explanation of detector preparation. In particular, freezing the influence between trials preserves its memory instead of clearing it.

**Decision:** do not treat the current model as an explanation of a reusable quantum detector. Retain it as a test case for studying what a physical preparation process must do. A proposed field—including a dark-matter candidate—would need to explain both the rate relation and the preparation or refresh of that influence.

## 1. Model and scope of the extension

For an active measurement, use the earlier absorbing process

\[
\dot p=\kappa[p-(1-S)/2],\qquad S\in\{-1,+1\},
\]

where S flips at symmetric rate lambda. The process is absorbed at p=0 or p=1. The earlier calculation gives, at lambda=kappa,

\[
h_+(p)=2p-p^2,\qquad h_-(p)=p^2.
\]

Here h is the eventual probability of the upper endpoint conditional on S. Averaging initially fair signs gives p. The outcome is reached by continuous deterministic motion between random flips, not by sampling a Born-distributed output bit.

For the present extension, each trial receives a freshly set weight p, in the same basis with the same coupling orientation. The previous endpoint's absorption latch is released for the new trial. The external noise sign is retained; it can evolve freely for a specified fixed waiting time w before the next trial. Preparation takes no additional time in the idealized zero-wait example and does not otherwise change S. Trials start at the preceding completion time plus w. This is not a protocol with independently prescribed absolute start times.

This reset of p while retaining S is an explicit intervention, not a result derived from preparation microphysics. All repetition claims below are conditional on this intervention. They concern freshly prepared systems, not repeat measurements of an unaltered eigenstate.

## 2. What can and cannot protect the rate match

Define d=p(1-p) and q=p+Sd. In the interior, the backward generator gives the exact identity

\[
Lq=2S p(1-p)(\kappa-\lambda).
\]

At absorbing endpoints q is constant. Therefore setting both instantaneous rates to a prescribed nonnegative function g(t) makes q a bounded martingale. Provided

\[
\int_0^\infty g(t)\,dt=\infty,
\]

the process reaches absorption almost surely: in the operational time u=integral g dt, it is the original unit-rate process. Starting with a fair independent sign, its upper-outcome probability is p regardless of the common clock's speed profile. The condition on accumulated time matters; a permanently stopped clock need not complete a measurement.

This is an exact mathematical robustness result. It is a time change of an existing stochastic process, not a microscopic explanation or a new mathematical technique. A common physical source would more generally give lambda=a g and kappa=b g, preserving the unexplained ratio a/b. Setting a=b still requires justification.

With constant rates, the original exact prediction is I_p(r,r), r=lambda/kappa. Its sensitivity at r=1 is

\[
\left.\partial_r I_p(r,r)\right|_{r=1}
=p\log p-(1-p)\log(1-p).
\]

For p=0.2, ratios 0.99, 1, and 1.01 give probabilities 0.201440741, 0.2, and 0.198573217. No measured tolerance or experimental exclusion is inferred from these numbers.

There is a further consequence: a pause that stops both rates stops the noise memory clock, so it removes the earlier pause-induced shift within a trial. That differs physically from turning off the amplification while autonomous noise continues. A rate-protection proposal must specify which intervention is actually possible; the earlier pause prediction is not universal across both proposals.

## 3. Exact failure of immediate reuse

At first absorption the noise sign necessarily points toward the reached endpoint. Almost surely a flip does not occur at exactly that same instant. Thus, writing the preceding binary outcome as Y,

\[
S_{\rm hit}=2Y-1.
\]

Although the autonomous field is stationary at predetermined times when initially fair, sampling it at an outcome-dependent stopping time does not preserve that fair distribution. This distinction explains why simply calling the noise stationary does not justify resetting its initial distribution after every trial.

Let x_n be the probability of upper outcome on trial n, starting with x_1=p. With no wait and no field reset,

\[
\begin{aligned}
P(Y_{n+1}=1\mid Y_n=1)&=2p-p^2,\\
P(Y_{n+1}=1\mid Y_n=0)&=p^2,\\
x_{n+1}&=p^2+2p(1-p)x_n.
\end{aligned}
\]

Since 0<2p(1-p)≤1/2 for interior p, this recursion converges to

\[
x_*={p^2\over p^2+(1-p)^2},\qquad
x_n=x_*+[2p(1-p)]^{n-1}(p-x_*).
\]

At p=0.2, the first probabilities are 0.2, 0.104, 0.07328, and 0.0634496, tending to 1/17. The simulation integrates to actual absorbing endpoints, reproducing these predictions within sampling uncertainty.

At p=1/2, marginal frequencies stay at one half, but the outcomes are correlated: the probability of upper after upper is 3/4 and after lower is 1/4. Thus checking only a fifty–fifty histogram misses this failure of independent fresh-trial behavior.

The result is not a universal impossibility theorem for finite-memory collapse models. It is a failure of this declared reusable extension to reproduce independent Born trials. It uses no entanglement, relativity, or no-signaling premise.

## 4. Waiting, reset, and the size of the missing preparation requirement

Suppose the field keeps flipping at rate lambda during a fixed waiting time w. Set c=exp(-2 lambda w). Conditional on the previous outcome,

\[
P(Y_{n+1}=1\mid Y_n)=p+(2Y_n-1)c d.
\]

Consequently,

\[
x_{n+1}=p+(2x_n-1)c d,\qquad
x_*={p-cd\over1-2cd},
\]

and the stationary marginal deviation is

\[
x_*-p={cd(2p-1)\over1-2cd}.
\]

For interior preparations, finite waiting leaves conditional memory. Exact independent Born trials are restored by a fair independent refresh of S; simple exponential relaxation reaches this ideal only in the infinite-wait limit. A different physical reset channel could randomize S exactly in finite time, but none has been supplied here.

For p=0.2, reducing the stationary marginal error to at most 0.001 requires at least 4.568 noise correlation times of waiting. Requiring each next-trial conditional probability, given either previous result, to differ from p by at most 0.001 requires at least log(160)=5.075 correlation times. These are thresholds inside this model, not experimental bounds. The correlation time is 1/(2 lambda), whose physical magnitude remains unspecified.

| Proposed repair | Mathematical consequence | Physical issue still open |
|---|---|---|
| A common rate clock | Preserves the balanced single-trial law under common speed changes | Why the two dimensionless coefficients are equal |
| Freeze everything between trials | Retains the previous noise sign | Does not repair immediate-reuse bias |
| Let noise evolve during a wait | Suppresses the bias and correlations | Actual noise timescale and control over coupling |
| Supply a fresh independent noise sign | Restores independent Born trials at the balanced rates | Physical refresh mechanism and its consistency with the noise source |

No existing experiment has been mapped to this protocol and timescale. The result therefore gives a concrete theoretical defect to repair and a conditional experimental signature, rather than an empirical rejection of the model.

## 5. Prior research and status

[Patel and Kumar, Weak Measurements, Quantum State Collapse and the Born Rule (2017)](https://arxiv.org/abs/1509.08253), study how a specific balance between attraction and noise reproduces Born statistics. Their work predates our calculation and does not derive the equality of the two telegraph rates used here from microscopic physics.

[Mukherjee and van Wezel (2024 version)](https://arxiv.org/html/2405.01077v1) obtain Born statistics under a fluctuation–dissipation relation in a white-noise limit of spontaneous unitarity violation. This supports treating balance relations as known research territory, not as a newly discovered principle of our prototype.

[Mukherjee, Lenstra, Mertens and van Wezel (2025)](https://arxiv.org/html/2410.08844v2) examine finite-time ensemble behavior of correlated-noise reduction models under a bipartite interface. Their results already caution against identifying correct terminal Born statistics with satisfactory behavior under all interventions. The present reuse calculation is a separate, single-apparatus test of our particular law; it does not establish a flaw in their work.

Targeted searches covered collapse, colored noise, rate balance, resets, and successive measurements. They do not establish that our particular recursion is unpublished. The calculation is elementary stopping-time conditioning and a two-state Markov chain, with no novelty claim. No physical origin for our exact rate match or reset was established in this investigation.

## 6. Verification and next research decision

The [check_reuse.py](check_reuse.py) script uses exact between-event flow and exponential flip times. It checks two preparation weights, three waiting times, twelve successive trials, and 40,000 independent histories per protocol. It checks second-trial conditional frequencies and fresh-field controls separately. Sampling errors are calculated across independent histories; correlated trials are not pooled as independent samples.

All declared checks passed. The largest deviation of the trial marginal frequencies from prediction was 2.321 standard errors. The generator identity residual was 4.45e-16 or less. At p=0.2 with no wait, the simulated first and second frequencies were 0.20185 and 0.10350, compared with predictions 0.2 and 0.104. Full output: [reuse_checks.json](reuse_checks.json).

Passing those numerical checks means the defect was reproduced, not that the physical model passed an experimental test.

The next constructive target is a preparation process with an explicit physical reservoir: derive the detector response, the fluctuations, and their state after an outcome from the same mechanism. Any proposed mechanism must be checked on fresh-trial conditional probabilities as well as a single-trial histogram. A common rate source and an independent reset cannot merely be asserted to have solved these tasks.

Earlier model and assumptions: [textbook_reopening_note.md](../textbook-reopening/textbook_reopening_note.md).
