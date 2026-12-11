# Did Josephson amplification make the microwave pair count definite?

Flurin et al. sent amplified microwave signal and idler fields down separate lines. A second Josephson mixer then combined them so that their quantum noise partly canceled. At the strongest measured cancellation, the output noise was 0.45 times the second amplifier's vacuum-input noise. A sharp measurement of the pair count after the first amplifier would remove correlations needed for this cancellation. Using the measured fringe and allowing the reported calibration spreads, an exact count triggered by nonzero pair occupation can account for at most **7.0% of trials** in the calibrated two-mode model. A compulsory binary choice about crossing an occupation threshold is also testable, even if it preserves coherence within each side of the threshold. [Published microwave experiment and Figure 4](https://arxiv.org/html/1204.0732), [journal version](https://doi.org/10.1103/PhysRevLett.109.183901)

## Recover the pair amplitude from the noise fringe

At the output of the first mixer, vacuum input prepares a two-mode squeezed state with pair populations $P_n=(1-t)t^n$, where $t=N/(N+1)$ and $N$ is the mean population in either arm. The phase-sensitive correlation is $M=|\langle ab\rangle|$. Before any exact record is made, $M_0=\sqrt{N(N+1)}$. Match the narrowband detection mode and pump phase as in the experiment. Use the paper's model of independent vacuum losses of transmissions $\eta_a,\eta_b$ between the first mixer and analyzer.

Let $G_A=10$ be the power gain of the analyzer, $X=G_A\eta_a$, and $Y=(G_A-1)\eta_b$. The analyzed field has the form $\sqrt{G_A}a_{\rm in,A}+e^{i\phi}\sqrt{G_A-1}b_{\rm in,A}^\dagger$. Its normalized noise, with the analyzer vacuum input as the unit, has center $1+WN$ and half-depth $KM$, where

$$
 W=\frac{2(X+Y)}{2G_A-1},\qquad K=\frac{4\sqrt{XY}}{2G_A-1}\le W.
$$

This separates a count-preserving selection that changes the anomalous moment from ordinary line loss, which attenuates both flux and the pair amplitude. The reported minimum $V_-=0.45\pm0.01$ and maximum $V_+=11.9\pm0.1$ at the same first-mixer setting determine

$$
 N=\frac{(V_++V_-)/2-1}{W},\qquad M=\frac{V_+-V_-}{2K}.
$$

Using the fitted losses 0.37 and 0.40 gives $N=4.202$, $M=4.662$ and a deficit $\Delta=M_0-M=0.01294$. This central deficit is small relative to the calibration spreads. For a conservative sensitivity calculation, allow all transmissions in $[0.62,0.72]$ and $[0.59,0.69]$, and expand the two extrema independently by their quoted spreads and the full 2.5% relative noise calibration allowance. These intervals describe the stated sensitivity calculation. They do not give a sampling confidence interval. The analysis assumes a single matched two-mode squeeze parameter across the tested band, number-preserving events at the first mixer output, and the independently calibrated line model. [Calibration and noise extrema in Figure 4](https://arxiv.org/html/1204.0732)

Let $N_{\max}$ and $W_{\max}$ be upper bounds over those intervals. Using $K\le W$ and $\sqrt{N(N+1)}\le N+1/2-1/[8(N+1/2)]$ gives a uniform bound without fitting away the remaining coherence:

$$
 \Delta\le\frac12+\frac{V_{-,\max}-1}{W_{\max}}
-\frac{1}{8(N_{\max}+1/2)}=0.10032 .
$$

Here $V_{-,\max}<1$, and the occupation interval is $[3.519,4.445]$. This calculation permits imbalance between the loss channels and keeps the relation between the fringe center and depth. Independent phase-invariant thermal noise in either line adds a nonnegative offset to the noise center and leaves the cross moment unchanged. Ignoring this offset in the deficit ceiling is conservative. Allowing up to 0.01 thermal photons per interstage bath mode lowers the occupation floor to 3.513 and preserves the rounded bounds below. The first mixer input is still modeled as vacuum.

## Bound an exact count with a trigger that depends on pair number

An exact count means that some physical degree of freedom stores which $n$ occurred and the corresponding branch has no coherence between different counts. On input $|n,n\rangle$, let $e_n$ be the probability that the trigger makes that record. The rest of the operation can act arbitrarily within each count sector and need not use a constant selection probability. Since the paired input subspace has one vector per count, positivity bounds the surviving off-diagonal element at $n,n+1$ by $\sqrt{P_nP_{n+1}(1-e_n)(1-e_{n+1})}$. The stored-count branches contribute zero there. Thus the measured $M$ is no greater than the sum of these bounds weighted by $n+1$. Applying the arithmetic–geometric mean inequality gives

$$
 \Delta\ge\sum_{n\ge0}P_ne_n\,\frac{(n+1)\sqrt t+n/\sqrt t}{2}.
$$

The cost per selected trial grows with count. The full sensitivity interval gives a 22.7% upper bound if the event can also select vacuum. If the event requires at least one pair, the upper bound is 7.0% of all trials, or 9.0% of the weight in the nonzero sector. The central fit alone would give 0.89% of all trials for that trigger. The wider bound is the relevant result for the stated calibration budget. The earlier matter-wave reversal and the microwave test use different experimental observables. Here the loss-calibrated fringe directly estimates the coherent adjacent-count amplitude. [Earlier pair-amplifier reversal analysis](amplifier-pair-record.md)

## A bright-versus-dark choice has a different signature

If a proposed law only commits to whether $n\ge m$, a full projection into the two blocks can preserve every pair coherence within either block. It must remove the single adjacent-count coherence across the boundary, reducing $M$ by at least $m(1-t)t^{m-1/2}$. This expression is unimodal in $t$, so its minimum on the inferred interval is at one of the endpoints. It exceeds the 0.10032 allowance for integer thresholds $m=1$ through 14. Thus even an exhaustive binary projection at these thresholds is incompatible with the calibrated fringe. If the law commits to the exact count whenever $n\ge m$, it must remove the whole tail of adjacent coherences from $m-1$ upwards. This reduces $M$ by at least $\sqrt t\, t^{m-1}(m+N)$ and the same calculation excludes compulsory exact-count triggers for $m=1$ through 22. A state-dependent partial binary process requires its own relation between event probability and cross-boundary coherence. The 7.0% exact-count bound does not apply to it.

Higher phase moments can test more distant thresholds. Measure $M_k=\langle(ab)^k\rangle$ with joint phase-sensitive records. For the ideal pair source $|M_k|=k!\,[\sqrt{N(N+1)}]^k$. A compulsory binary projection at $m$ removes the terms where $n<m\le n+k$. Its ideal fractional loss is

$$
\frac{\Delta M_k}{|M_k|}=
\sum_{n=\max(0,m-k)}^{m-1}\binom{n+k}{k}(1-t)^{k+1}t^n .
$$

For $N=4.202$ and $m=20$, the ordinary fringe ($k=1$) loses only 1.28% of its pair amplitude, while $k=5$ loses 17.4%. Independent loss into phase-invariant baths multiplies these normally ordered moments by $(\eta_a\eta_b)^{k/2}$ without adding an anomalous moment. Interleave gain settings with fixed detector readout, calibrate relative pump phase and matched temporal modes, and measure both the count statistics and the relevant moments. This would extend sensitivity to rare bright sectors while keeping the candidate threshold fixed. High-order statistical and calibration errors would have to be measured to turn the fractional loss into an exclusion. The reported noise fringe establishes the constraint at $k=1$.

The identified physical process in this amplifier is coherent pair production followed by lossy transport. Growth in photon number and the release of the pair into separate lines can precede a definite count. An outcome law linked to a different variable or a later irreversible receiver still requires a separate test.

Run `python microwave_pair_commitment_check.py` with NumPy. It verifies the calibration bounds, checks the adaptive exact-count inequality numerically, and compares the threshold moment formula with the explicit squeezed-state coefficients.

The [electronic amplifier analysis](electronic-amplifier-boundary.md) tests whether the noisier receiver removes entanglement even with joint access to the signal and idler.
