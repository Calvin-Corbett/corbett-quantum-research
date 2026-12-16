# Does the recorded port identify the first hidden transition?

**16 December 2026. No, for a terminal read of the live detector.** A permanent first-event flag is a different observable. The [existing detector](../../2026-12-outcome-selection/one-click-detector-and-record.md) gets one irreversible exit in the unmonitored chain from the minimal jump rule and outward currents. Born occupations alone do not imply that rule. This is a check on the earlier inference, with no new physical law proposed.

## 1. Novel work and ideas

Receiver example for review. No priority claim. Calvin asked whether a fact beyond the wavefunction could have detectable consequences. ChatGPT supplied the model comparison. Frozen tools handled the algebra. No laboratory data.

### Change the hidden paths while keeping every occupation fixed

Use the earlier two-chain specialization with shape 1, u=t/τ, ready weight S=1/(1+u²), total outward current J=−S′ and A weight p=1/4. B has weight 3/4. The first A site has weight p u²/(1+u²)². Both cases assume an actual site and stochastic jumps. Neither derives actuality.

- Minimal rule. The outgoing probability flows are pJ and (1−p)J. There is no return.
- Published freedom in the rates. During 1≤u≤√3 add J in each direction on the ready to first-A bond. Outside that window use the minimal flows. This is an intentionally chosen counterexample, with bounded extra rates on the window. Divide each flow by its source occupation to get its rate. The two added flows cancel in the equation for each site. All other bonds are untouched. The original Born weights therefore still solve the forward equation. The extra rates are bounded on a finite interval, so they introduce no explosion.

For multiplier k=0 or 1, the probability W of **never having left** ready starts the window at 1/2. During the window,

    W′ = −(1+k) J W/S,    W = 2^k S^(1+k).
    A share of first departures in the window = (p+k)/(1+k).

Before the window the probability of a first exit to A is p/2. Add the share above times 1/2−W(√3) for the cumulative A result. Keep all runs including those still waiting.

| At u=√3 | Minimal | Extra balanced flow |
|---|---:|---:|
| Never exited | 16/64 | 8/64 |
| First exit A by then | 12/64 | 23/64 |
| First exit B by then | 36/64 | 33/64 |
| Live reading ready | 16/64 | 16/64 |
| Live reading A | 12/64 | 12/64 |
| Live reading B | 36/64 | 36/64 |

The hidden first-event distributions have total variation distance 11/64. Live terminal distributions have distance zero at every chosen deadline. A common estimator based on the terminal distribution must therefore miss at least one first-event distribution by at least 11/128 in total variation, by the triangle inequality. This is a distributional lower bound, not a measured error rate.

### Attempt to break the equivalence

Require a persistent flag that stores the first port and can never revert or change labels. Then being in flag A at a deadline is exactly the event of first recording A by that deadline. In this case the two distributions cannot differ while all flag occupations agree. The balanced-flow control violates persistence for the live site. It does not refute the earlier result under its stated minimal rule.

A physical monitor changes the dynamics. A faithful passive log of the undisturbed paths would separate the examples by 11/64 on A, but no such log is supplied. For any common experimental coupling whose complete system including all stored results follows the same wavefunction and whose configuration laws both preserve Born weights, the final joint record distribution is identical by summing weights over its record sectors. This includes earlier outcomes retained in memory. Access to an unmeasured trajectory is an additional assumption. There is no finite trial count for separating identical distributions. Retire this inference without evidence of a coupling that violates the equivalence. No claim that every conceivable extra variable is inaccessible.

### Reproduction

Run `bash run.sh` here. [Output](results/run.txt) matched twice. The joint paired bank returned a formula with a removable common factor for positive extra flow. The modular worker recovered the reduced share (a+c)/(a+b+c) in 46 queries, valid also for c=0 when a+b>0. Here a,b are the two baseline outgoing flows and c is added flow. SymPy verified the survival equation, integrated the first-exit density and checked the table. The neural tactic scorer guided Z3 on flux cancellation and increased share. An initial checker failed to convert polynomial ring elements via SymPy expand. Direct ring equality resolved it. No weights changed.

## 2. Stuff people already did

- [Bohmian mechanics](https://plato.stanford.edu/archives/spr2026/entries/qm-bohm/) distinguishes actual configurations from the wavefunction. The wavefunction still guides motion. A separate variable does not imply statistical independence.
- [Dürr, Goldstein, Tumulka and Zanghì, Bell-Type Quantum Field Theories, Eq. 113](https://arxiv.org/pdf/quant-ph/0407116#page=39) give the symmetric freedom used above. This is established theory.
- [Arrival Times Versus Detection Times](https://arxiv.org/abs/2405.04607) explains why monitored detection need not reproduce an undisturbed arrival.
- The repo already treats [pointer traffic](../../2026-12-readable-diffusion/selector-diffusive-bell-traffic.md) and [measured first passage](../../2026-12-readable-diffusion/first-passage-record.md). The example here concerns the unmonitored chain.

## 3. Just ideas I have

No additional selector postulated. Identifying the first recorded click, proving an underlying path exists and explaining why a single fact occurs remain distinct tasks.
