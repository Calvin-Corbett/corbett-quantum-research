# Can microscopic detector conditions force the first click?

**16 December 2026. Conditional exclusion.** In this receiver, a random starting state of the apparatus followed by linear norm-preserving dynamics cannot put the whole state into one first-port record. With the stronger ideal process calibration it cannot even put the whole state into the union of fired sectors by a finite time, except on a set of initial conditions of measure zero. Neither statement excludes extra physical variables that define actuality separately from the state vector.

## 1. Novel work and ideas

These are applications to the [existing receiver](../notes/First_Click.md) for review. Priority unverified. Calvin posed the question. ChatGPT supplied the argument and tests. No experimental data.

### Remove the event rule

Let a = (−1,0,1), μ = (5/12,1/6,5/12), and Jᵢⱼ = √μⱼ (aᵢ−aⱼ). Mᵢⱼ = Jᵢⱼ² has row sums R = (11/6,5/6,11/6). In model units set

    N(t) = diag(exp(−Rᵢ t/2))
    Dⱼ(t) = diag(Jᵢⱼ) N(t)
    V(T)ψ = N(T)ψ ⊕ [t ↦ D₁(t)ψ] ⊕ [t ↦ D₂(t)ψ] ⊕ [t ↦ D₃(t)ψ].

The first component is the ready sector. The others are orthogonal record spaces of square-integrable wave packets over [0,T]. This encoding assumes possible distinguishable records. It never picks a time, port or branch. The identity

    (N†N)′ = −Σⱼ Dⱼ†Dⱼ

makes V an isometry by integration. One can extend the silent component into fresh modes as T grows since N(t+s) = N(t)N(s). This is an ideal continuous dilation, with no claim to a microscopic Hamiltonian. For the equal coherent input s = (1,1,1)/√3 the ready norm squared is S(T) = (2 exp(−11T/6)+exp(−5T/6))/3. At infinite time the three port norms squared approach 31/66, 2/33, 31/66. Even when readiness vanishes, multiple records survive. Copying each record into further orthogonal memories preserves those norms. A single event was previously inserted when sampling the trajectory.

### Could unobserved apparatus variation change that conclusion?

Fix a readout deadline. Include a bath, amplification and arbitrary input-independent apparatus conditions λ. For each λ require one isometry U on **all** preparations into a space with disjoint persistent first-port projections Pⱼ. Leave losses, ambiguity and silence in the complement. Define a definite single record by full support in one such sector. This is an explicit premise about how a vector would represent one fact. It is stronger than finding one fact relative to an observer or in a separate configuration.

The dark calibration measures dⱼ = ‖Pⱼ U|j⟩‖² averaged over λ on each matching input j. Zero mean forces zero almost everywhere. Since the three null sets have null union, for almost every λ every Pⱼ U kills its own input. Only two terms in s remain for any candidate port. Contraction gives ‖Pⱼ Us‖² ≤ 2/3. This uses neither a waiting-time distribution nor a sampled click. For persistent records the same argument at countably many integer deadlines covers all finite times.

**Imperfect darkness.** Let δ be the mean of the three averaged dⱼ, including all trials. Suppose a fraction F of initial conditions puts at least 1−ε of the squared norm in some single port for s, with 0 ≤ ε < 1/3. Then

    F ≤ min(1, 9δ / (√(1−ε) − √(2ε))²).

Proof. For a qualifying port take the normalized projection w of Us there. Its overlap r with Us is at least √(1−ε). The component of U|j⟩ along Us is 1/√3. Its perpendicular part has norm √(2/3). Thus √dⱼ ≥ |⟨w|U|j⟩| ≥ (r−√(2(1−r²)))/√3 by Cauchy and the reverse triangle inequality. Square, sum over j and average. The port may vary with λ.

For F = 1 exact concentration requires δ ≥ 1/9. For 99% concentration it requires δ ≥ 0.08095278. These are necessary calibration costs, **not** measured error rates. A hypothetical δ = 0.001 allows at most 1.24% of conditions to reach 99% concentration. Interpreting squared norms as observed rates uses the ordinary ensemble calibration rule, independent of any single-event derivation.

The exact 1/9 floor is attainable for this aggregate control alone. For fixed g take effects Eⱼ = (|k⟩−|l⟩)(⟨k|−⟨l|)/3 + 1[j=g]|s⟩⟨s|, where k,l are the two labels other than j. They are positive and sum to identity. Stack their square roots into orthogonal output sectors to obtain U. Input s goes entirely to g, with d_g = 1/3 and other d zero. This example fails the ideal dark controls. No sharpness claim for ε > 0.

### Even a port-blind fired flag

Now require the [full ideal calibration](../notes/First_Click.md), including the unnormalized silent state at every independently chosen interruption and the states in every first port and time range for all inputs. Assume persistence, causal consistency and completely positive operations for any group of apparatus conditions. The [timing audit](../port-audit/README.md) explains why a histogram cannot certify these assumptions.

Take any measurable group of initial mass p. Its silent map is f(t) times the ideal one, f(0)=p. Its first-record maps have multipliers hⱼ(t) almost everywhere. Each submap has a positive Choi matrix dominated by the rank-one total, hence the same support. For time densities apply domination first to measures. Cumulative group weights are absolutely continuous, so conservation on a basis input makes f absolutely continuous on every finite interval. Differentiating gives the previous conservation system. The frozen workers recovered its solution.

    M h = f R − f′ 1
    h₁ = h₃ = f − 6f′/5,    h₂ = f + 6f′.

Use the *lower* constraint from h₂ ≥ 0. Then (exp(t/6) f(t))′ ≥ 0. At T the group has silent squared norm integrated over its initial conditions at least

    f(T) S(T) ≥ p (2 exp(−2T) + exp(−T)) / 3.

If a positive-mass group had wholly fired by T, its left side would be zero. Taking the union over integer T excludes complete finite-time firing almost surely. This is about full vector support. It does not predict a detectable failure to observe clicks. A tiny silent tail alone would be a weak objection to approximate records, hence the separate port bound.

For a precommitted guess of a time bin [b,b+Δ), the group's ending silent weight divided by its starting weight is at least exp(−Δ/6) S(b+Δ)/S(b) ≥ (2 exp(−2Δ)+exp(−Δ))/3. The last inequality uses x=exp(−b), y=exp(−Δ) and (1−x)y(1−y) ≥ 0. Starting weight is at most p. Sum over groups guessing each grid bin. Under ordinary record probabilities, success is at most one minus that last ratio, or 1.652% for Δ=0.01 in model units. It tends to zero with bin width. This bound requires full process calibration.

### Why further fitting cannot choose a cause

Even granting a classical record, take any normalized record probabilities conditional on settings and earlier records. Partition a unit interval in those proportions, or use inverse cumulative probabilities for times. Supply independent uniforms in advance or supply them at each step. Both constructions give exactly the same conditional law and thus the same finite histories by multiplication, including adaptive settings. The first can be deterministic given a tape. Its fixed-tape responses generally violate the linear conditional premise. Both put in an outcome rule. Neither explains why a record becomes actual. This is an identifiability obstruction for the specified observations, with no claim about locality or every possible intervention.

**Decision.** Retire apparatus-only linear selection and further fits to the same records. Reopen empirical comparison only with a specified independent control separating rival dynamics, including losses and uncertainty. No such separation, trial count or independent review established here.

### Reproduction

Run `bash run.sh` here using the sibling frozen workers and their dependencies. [Log](results/run.txt). The paired search and modular reconstruction recover conservation formulas supplied through rational queries. [audit.py](audit.py) reads the modular output and checks the flow, isometry identity, port integrals, survival expression and tight example. [checks.py](checks.py) uses the existing tactic scorer with Z3 for scalar identities and inequalities. An initial combined nonlinear query timed out. The archived check splits out its polynomial identity. These checks do not formalize the measure or physics arguments. No training.

## 2. Stuff people already did

- [Bassi and Ghirardi](https://arxiv.org/abs/quant-ph/0009020) address the general linear measurement obstruction including apparatus uncertainties. The calculation here specializes that issue.
- [Senno and colleagues](https://arxiv.org/abs/2211.03581) study guessing with side information. This note restricts the initial information to classical apparatus conditions.
- [Towards a definition of an observer in quantum physics](https://arxiv.org/abs/2612.24174) treats readable and retained facts. Readability alone leaves the single occurrence question.
- See the [frontier review](../notes/Frontier.md) for related literature and research limits.

## 3. Just ideas I have

No new selector proposed. A theory assigning actuality outside the vector must state where that additional fact comes from and which observations constrain it.
