# Fresh surroundings repair memory, but do not explain the collapse law

Working research, 5 September 2026. Directed by Calvin Corbett; calculations and checks by the assistant. No human review, experimental confirmation, or novelty claim.

## Plain explanation

I tested a concrete way to clear the memory found in the previous model: let the detector exchange its fluctuating component with a fresh component from its surroundings before every measurement. The old component carries the old information away. This is an explicit replacement operation, so the memory is not merely declared erased.

That fixes the repeated-measurement error **provided the incoming components are independent and unbiased**, and the detector rates remain at the selected balance. The calculations and simulations agree. Researchers already use related repeated-contact models; this reset method is not a discovery.

The harder part did not resolve itself. Getting both rates from the same stream makes them speed up and slow down together, but leaves an adjustable response strength. The correct probabilities still require a particular value of that strength.

I then tried an ordinary physical analogy for the detector: an unstable pointer pushed by a component that switches between two states, with both touching one thermal reservoir. Accounting for the interaction changes the model. The pointer affects the switching component, and the reservoir also shakes the pointer directly. We cannot freely keep the original switching law while ignoring these effects.

In one specified version of that thermal model, a preparation intended to give 20% instead gives about 17.76%. This is a computed consequence of the new model, not an observation. Other parameter choices give other probabilities, including an approach to 20% in a strong-diffusion limit. That limit uses different dynamics from the original telegraph mechanism.

**What this establishes:** a fresh-contact reset is a consistent mathematical repair, but this attempt has not derived the required measurement law from a physical interaction. A powered detector with a continuing supply of fresh components remains a route to examine. Its energy supply, response strength, and coupling to a quantum state must be specified, rather than hidden inside the word “noise.” No dark-matter mechanism was identified.

## 1. An explicit stream of fresh components

Keep the active detector equation and absorbing endpoints of the earlier prototype:

\[
\dot p=\kappa[p-(1-S)/2],\qquad S=\pm1.
\]

Postulate independent incoming classical two-state components B_j, with P(B_j=+1)=b. Contacts occur at independent Poisson rate nu. At a contact exchange the stored and incoming states:

\[
(S,B_j)\longmapsto(B_j,S).
\]

The outgoing component is removed and never reused. A new trial waits for a fresh contact before activating the detector, with p held at its prepared value during that readiness stage. Its mean readiness delay is 1/nu. The incoming state is independent of the preceding outcome. Neither that preparation control nor the reservoir's independence is derived here from detector microphysics.

The exchange is reversible on the pair. Correlation with past records is transferred to the outgoing component, not destroyed in the full description. For a probability distribution P(S,R) correlated with old records R and an independent B, the post-exchange marginal is P(S_new,R)=P(B=S_new)P(R).

This establishes a concrete reset operation conditional on the supply of independent inputs. It does not explain the origin of objective classical randomness or construct the quantum measurement of p.

Since a contact can retain the same sign, contact and flip rates differ:

\[
\lambda_+=\nu(1-b),\qquad \lambda_-=\nu b.
\]

For unbiased components, both flip rates equal nu/2. Let the detector amplification scale with the same flux as kappa=a nu, where a>0 is a dimensionless response coefficient. This shared scaling is itself a constitutive assumption, not a consequence of the exchange alone.

## 2. Exact probabilities expose the remaining assumptions

Define alpha=(1-b)/a and gamma=b/a. For 0<b<1, the upper-endpoint probabilities conditional on the stored sign are

\[
h_+(p)=I_p(\alpha,\gamma+1),\qquad
h_-(p)=I_p(\alpha+1,\gamma).
\]

They solve the backward equations kappa p h_+'+lambda_+(h_--h_+)=0 and -kappa(1-p)h_-'+lambda_-(h_+-h_-)=0, with outgoing boundary values h_+(1)=1 and h_-(0)=0. Positive rates give almost sure finite absorption by the same bounded-time favorable-event argument as in the earlier prototype.

One way to derive the formula is to write D=h_+-h_-. Then D'/D=alpha/p-gamma/(1-p), hence D=C p^alpha(1-p)^gamma. Integrating either backward equation and fixing the outgoing boundaries yields the displayed beta integrals.

The fresh input gives initial sign probabilities b and 1-b. Since b=gamma/(alpha+gamma), their weighted average simplifies to

\[
\boxed{P(\mathrm{upper}\mid p)=I_p(\alpha,\gamma).}
\]

This equals p for **every** preparation p precisely when alpha=gamma=1, equivalently a=b=1/2. Indeed its derivative is the beta density; that density is identically one only at these parameters. Fitting one preparation does not establish the required identity for all preparations.

The same conditions appear directly in the generator. For q=p+S p(1-p),

\[
Lq=\nu p(1-p)[(2a-1)S+(2b-1)].
\]

Thus an unbiased supply and a selected response coefficient restore the bounded martingale and the single-trial Born target. Fresh independent contacts then also restore independent trial outcomes. The no-reset drift from 20% toward 5.88% disappears in this declared protocol.

Symmetry could justify equal populations of two degenerate incoming classical states in an equilibrium statistical model. It does not also prove a=1/2. A common collision flux cancels out of the outcome probabilities, leaving that coefficient unfixed.

The [collision-model literature](https://arxiv.org/abs/2106.11974) already treats environments as successive interacting components. Ordinary quantum versions use unitary interactions and reduced states; importing their reset machinery does not by itself derive an objective single outcome. Our classical random inputs and absorbing branch-coordinate dynamics remain extra assumptions.

## 3. Test of a specific ordinary thermal realization

This section constructs a **classical apparatus analogy**, not a derivation of the quantum branch weight from a Hamiltonian. Set x=2p-1 and try to realize its drift with a dimensionless overdamped pointer x in the interior (-1,1), coupled to a two-state variable S through

\[
U(x,S)=-{K\over2}x^2-KSx,\qquad K>0.
\]

With mobility mu, the deterministic force gives dot x=mu K(x+S), reproducing the desired drift when kappa=mu K. The initial unstable pointer stores energy; absorbing endpoint records remain an imposed latch prescription.

Now assume both coordinates are coupled to one thermal reservoir at temperature T, with ordinary local detailed balance and overdamped fluctuation–dissipation physics. These are assumptions of the proposed realization, not universal restrictions imposed on all possible new physics. The relevant framework and relations are described by [Seifert (2012)](https://arxiv.org/html/1205.4176v1).

Flipping S at fixed x changes the interaction energy by 2KSx. Local detailed balance requires

\[
{\lambda_S(x)\over\lambda_{-S}(x)}
=\exp[-2KSx/(k_BT)].
\]

Thus finite coupling generally makes the switching depend on the detector. Constant symmetric flip rates are incompatible with this specific thermal interaction away from x=0. Driven collisions can avoid this equilibrium-rate prescription, but then the driving and energy transfer need their own accounting.

The same reservoir also gives pointer diffusion D=mu k_B T, so

\[
dx=\kappa(x+S)dt+\sqrt{2D}\,dW_t,\qquad
{D\over\kappa}={k_BT\over K}={1\over\theta},
\quad \theta={K\over k_BT}.
\]

Making switching almost unbiased throughout the interval requires theta small. In this realization that simultaneously makes pointer diffusion large compared with amplification. For theta=0.01, the forward/backward flip ratio ranges between exp(-0.02) and exp(0.02), while D/kappa=100. Conversely, suppressing diffusion requires large theta and strong state-dependent switching. This is a tradeoff in recovering the original telegraph trajectories; it is not a theorem forbidding all Born-like outcome statistics.

## 4. Actual calculation for the thermal analogy

Choose one rate prescription satisfying the required ratio,

\[
\lambda_S(x)={\nu\over1+\exp(2\theta Sx)},
\]

and retain the nominal match nu=2 kappa, so switching at x=0 equals kappa. Use kappa=1 as the time unit. The upper-hit probabilities solve

\[
{1\over\theta}h_S''+(x+S)h_S'
+\lambda_S(x)(h_{-S}-h_S)=0.
\]

Because diffusion is now present, **both signs** have boundary values h_S(-1)=0 and h_S(1)=1. Using only the outgoing boundary conditions of the non-diffusive model would be wrong here.

Start at x=-0.6, corresponding to p=0.2, with a freshly prepared fair sign. Fair preparation is not asserted to be local equilibrium at that x. Average h_+ and h_- to get the outcome probability.

| K/(k_B T) | D/kappa | Computed upper probability |
|---:|---:|---:|
| 0.01 | 100 | 0.199683271 |
| 0.1 | 10 | 0.197087364 |
| 1 | 1 | 0.177648346 |
| 10 | 0.1 | 0.101835228 |

These numbers characterize this chosen rate prescription and initial condition only. In the large-diffusion limit, the leading hitting equation is h''=0, giving h=(x+1)/2 and thus approaching p. That recovery is the familiar unbiased-diffusion exit law, not recovery of the original finite-memory telegraph mechanism. It still leaves the physical identification of x with a quantum weight and the outcome latch unexplained.

## 5. Verification, prior work, and decision

The checks use two different numerical tasks:

- Exact between-contact integration at nine choices of reservoir bias and response coefficient, with 30,000 independent runs each, verifies the beta-law formula. Four fresh trials over 60,000 independent histories check both marginal and previous-outcome-conditioned probabilities. No outcome is drawn from the desired Born target.
- Boundary-value solutions of the thermal equations at four parameter choices have residuals below 1e-9. Different initial meshes agree within 2e-12, and probability bounds and reflection symmetry hold. This checks the computed boundary-value problem, not an experimental realization.

All declared checks passed. Numerical agreement confirms the stated repairs and failures, not a solution of measurement.

Fresh-component environments and correlation transfer are established collision-model ideas. Filtered telegraph processes producing beta distributions are also prior mathematics; see [Singh and colleagues (2018)](https://pubs.aip.org/aip/apl/article/112/24/243101/35384/Determining-the-parameters-of-a-random-telegraph). The absorbing probability formula here was derived for our proposed process; no claim of priority follows. Detailed balance and the Einstein relation are established tools applied under the explicit thermal assumptions above.

The simple reservoir attempt therefore solves only the reset operation conditionally. It does not explain the special amplification coefficient, and the tested thermal analogy does not recover the original dynamics. It would be misleading to keep presenting the same fitted amplifier as though it were approaching a microscopic derivation.

The next substantive route is to specify a driven interaction model with an explicit energy supply, fresh incoming components, and coupling to the system being measured, and then derive its effective response and noise. That route is open, not established as successful. If a new foundational law is proposed instead, its replacement of the relevant thermal or dynamical assumptions must be explicit and experimentally assessable. This investigation rules out neither route.

Reproducible files: [check_reservoir.py](check_reservoir.py), [reservoir_checks.json](reservoir_checks.json).

Previous reuse problem: [reuse_audit.md](../reuse-audit/reuse_audit.md).
