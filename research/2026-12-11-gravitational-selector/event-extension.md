# Can one earlier event fit every later readout?

11 December 2026 · Finite model and proof · [Prior work and scope](event-frontier.md) · [Code](scripts/event_extension_audit.py) · [Output](results/stdout/event_extension_audit.txt)

**Result.** For the same marked qubit, any two of three delayed readouts admit a common earlier binary event with the proposed calibration. All three together exclude it if conditioning on the event leaves an ordinary qubit state independent of the later choice. The visible readouts even have one common parent measurement. Keeping ordinary probabilities while relaxing the conditional state rule restores a hidden label in the specified projective experiment. We compute its minimum departure from a qubit prediction.

The crucial word is *conditioning*. The visible process alone never exposes the extra label. This test separates candidate rules for what an event would mean. It supplies neither a cause of one actual result nor a derivation of its probability. This is a synthetic calculation with no claim of mathematical priority or experimental evidence.

## 1. Four different objects

| Object | In this model |
|---|---|
| State | A signal qubit S in any density matrix, possibly entangled with a reference, and a marker M initially in 0. A controlled flip gives the isometry $V\lvert j\rangle=\lvert j,j\rangle$. |
| Possible outcomes | A later setting chooses an instrument. Its completely positive (CP) maps give both probabilities and remaining states. |
| Proposed actual event | One sign $E=\pm1$ after marking and before choosing a setting. Its input effect is $(I+E\eta Z)/2$. The event is a hypothesis. Giving a distribution never instantiates the sign. |
| Record | A visible result $r$ can be copied into two isolated registers. Their agreement follows from the copy operation. They need not reveal $E$. |

Take $0\le\eta\le1$. On equal prior Z inputs, the proposed sign predicts the prepared bit with probability $(1+\eta)/2$. The effect fixes that calibration on *all* inputs, including superpositions. It does not fix the state conditional on the sign.

**Common prefix and controls.** On the marked pair, either copy M in Z to a stable bit and read it, or apply the same controlled flip again and read S in X. For input $|+\rangle$, the X mean is zero with the marker ignored and one after undo. Copying a Z bit into a retained register before undo leaves that mean zero. A Z copy and an undo are distinct operations. No claim of simultaneous access is needed.

A particularly strong extra demand would be a CP refinement by E of the whole coherent undo with S returned before the X test. The channel is identity, whose Choi matrix has rank one. Each positive summand then has to be proportional to that matrix, forcing $\eta=0$. The same argument applies to access to the full isometry V. For terminal X statistics alone, joint measurability with sharp X also excludes a nonzero Z bias under an affine joint law. These familiar obstructions are controls. The harder question below keeps only S and a chosen classical readout of M. **The pair and triple thresholds apply to that restricted menu.** Adding sharp Z also restricts the solutions, as shown below.

We assume independent choices, a protected S output in the readout menu and no feedback from M to S. All logical states can be encoded in degenerate internal levels with one carrier per register. Controlled flips, rotations, copying and their unitary extensions act inside fixed particle-number and equal free-energy sectors, including blank registers. This permits number conservation and commutation with that free Hamiltonian throughout. Switching controls and an autonomous energy source are outside the model. It is a circuit, with no claim about a relativistic field detector or collapse energy.

## 2. The channel that is held fixed

For each setting $i$, measure the marker with effects $B_{r|i}=(I+r\,m_i\cdot\sigma)/2$, then discard M. Here $\sigma=(X,Y,Z)$. The visible instrument on S is

$$
 \Phi_{r|i}(\rho)=B_{r|i}^{T}\circ\rho,\qquad
 \sum_r\Phi_{r|i}=\Delta_Z .
$$

The circle denotes entrywise product in Z. The formula follows by tracing out M in $V\rho V^\dagger$. The transpose changes the sign of Y. A reference is carried by replacing each entry of $\rho$ with its reference block. Thus equality of maps covers arbitrary subsequent tests including adaptive operations on retained outputs. The discarded marker, microscopic measurement apparatus and their environments are **outside** these ports.

To copy the record use the same map with two classical registers labelled $(r,r)$. Splitting a result with an independent coin multiplies its map by the coin probability. Forgetting the coin restores the original map, including at the E-resolved level. An independent lost record with probability $\ell$ has null map $\ell\Delta_Z$ and retained maps $(1-\ell)\Phi_{r|i}$. Counts are unconditional. A physically accessible refinement of a device adds constraints. A different device sharing its coarse channel need not share all hidden variables.

**Proposed extension.** Seek CP maps $\Psi_{e,r|i}$ with

$$
 \sum_e\Psi_{e,r|i}=\Phi_{r|i},\qquad
 \sum_r\Psi_{e,r|i}=\Lambda_e\quad\text{for every }i,\qquad
 \Lambda_e^*(I)=(I+e\eta Z)/2 .
$$

The second condition protects the *joint* E and S output from the future setting. Independence of the sign probability alone is weaker. If E is a readable record available with S before the choice, the condition has a causal motivation. Applying it to an inaccessible event is an extra premise. No joint value of all the different r's is imposed.

**Reduction.** The Choi matrix of each summand lies between zero and the Choi matrix of $\Delta_Z$. Its support therefore lies in the span of $|00\rangle,|11\rangle$. In that span it is a positive two-by-two coefficient matrix. Transposing those coefficients gives effects $G_{e,r|i}$ with marginals $B_{r|i}$ and $Q_e=(I+e\,q\cdot\sigma)/2$, where $q=(x,y,\eta)$. Conversely such effects give exactly the CP maps above by the entrywise formula. In particular the transverse pair $(x,y)$ is the only ambiguity. It describes coherence conditional on the sign, invisible in the probability of that sign.

This also constructs a causal quantum implementation of every feasible extension on the declared ports. First use marker Kraus operators $\sqrt{Q_e}$ and keep a sign register. Given e, measure the remaining marker with effects $Q_e^{-1/2}G_{e,r|i}Q_e^{-1/2}$ on its support, completed arbitrarily on the kernel. This changes what a subsequent coherent undo can do. Recording a quantum instrument outcome still presupposes the usual outcome rule.

For unbiased binary qubit effects the established compatibility criterion is

$$
 |q+m_i|+|q-m_i|\le2
 \quad\Longleftrightarrow\quad
 |q|^2+|m_i|^2-(q\cdot m_i)^2\le1 .
$$

See [Busch and Schmidt](https://arxiv.org/abs/0802.4167). An explicit feasible joint effect is
$G_{e,r|i}=[(1+er\,q\cdot m_i)I+(e q+r m_i)\cdot\sigma]/4$.
Its positivity follows by squaring the scalar and vector lengths. A sharp Z read forces $x=y=0$. Requiring the earlier sign to equal that particular sharp record also forces $\eta=1$. It would already fail with one tilted readout. We do not build this stronger requirement into the next test.

## 3. A pairwise check can miss the obstruction

Let $d_i$ be unit vectors in the XY plane at angles 0, 120 and 240 degrees. Write $z$ for the unit Z vector. Set

$$
 m_i=a d_i+b z,\qquad D=1-a^2-b^2>0,\qquad a,b>0 .
$$

These are noncommuting unsharp effects. For one setting, any pair, and all three, the **largest squared calibration** is respectively

$$
 H_1^2=1-a^2,\qquad
 H_2^2=\frac{D(1-a^2/4)}{1-a^2/4-b^2},\qquad
 H_3^2=\frac{D}{1-b^2}.
$$

**Proof.** For a single setting reflect the transverse vector about its axis and average. For two settings do the same about their bisector. Feasibility is convex, so a solution exists on that line if one exists at all. Write the transverse part as length parameter $u$ times that unit direction. Its projection onto each involved $d_i$ is $k u$, where $k=1$ or $1/2$. Minimize
$u^2+\eta^2-(a k u+b\eta)^2$ over u. The minimizer is $u=akb\eta/(1-a^2 k^2)$ and the minimum must be at most D. For three, rotation by 120 degrees and averaging forces the transverse part to zero. This proves the three thresholds, including attainability.

For **any finite menu** of marker POVMs in this two-dimensional Choi support with the same calibrated binary event, the feasible transverse sets are convex, by linearity of the joint-effect constraints. The planar [Helly theorem](https://arxiv.org/pdf/0704.0277) makes tests of at most three settings sufficient. The example below makes three necessary. This statement presumes separate joints with E and no extra cross-setting constraints on their refinements.

Choose $a=1/3$, $b=1/2$, $\eta=25/27$. Then

$$
 \underbrace{23/27}_{H_3^2} < \underbrace{625/729}_{\eta^2}
 < \underbrace{805/936}_{H_2^2}<\underbrace{8/9}_{H_1^2}.
$$

For pair $i,j$ use $q=\eta z+(5/63)(d_i+d_j)$. Each included inequality has slack $41/20412$ and the omitted one has slack $-1222/35721$. The symmetry proof excludes *every* common q, beyond those three candidates. Pair-specific witnesses have to change if the available menu changes. They do not describe one fixed earlier instrument.

**Visible compatibility control.** With probability half measure Z and use its sign for every requested setting. Otherwise choose one of the three transverse axes uniformly, measure it and return that sign for its own setting and the opposite for the others. The eight parent effects sum to I. Their signed marginal vectors are $z/2+(d_i-\sum_{j\ne i}d_j)/6=m_i$. The entire S instrument follows by linearity. Thus even jointly implementable visible instruments can fail the calibrated extension test. This differs from asking for a triplewise joint of three pairwise compatible POVMs. Requiring E to refine the eight parent outcomes themselves would be an additional test, unnecessary for the exclusion.

**How much dependence on the later choice would rescue the maps?** Keep the same sign effects but let the conditional maps vary. For input $|+\rangle$, their joint classical sign and S states have pairwise trace distance $|q_i-q_j|/2$, including the conventional factor one half. This is also the maximum over reference-assisted input states. The difference has only off-diagonal blocks, with input block trace norm bounded by $\sqrt{\rho_{00}\rho_{11}}\le1/2$ by positivity (here diagonal entries denote populations). The plus input attains the bound.

Minimize the largest pair distance. Averaging a feasible tuple over rotations and reflections of the triangle cannot increase this convex objective. The averaged vectors have form $\eta z+u d_i$. The smallest admissible u for these parameters is the smaller root

$$
 u_*=\frac{ab\eta-\sqrt{D(1-a^2-\eta^2)}}{1-a^2}
     =1/72 .
$$

Hence the minimum worst pair distance is $\sqrt3/144=0.0120281\ldots$. Both the signal alone and the sign alone remain independent of the choice. The joint dependence would matter if both outputs were accessible. It is no observed signal.
## 4. A weaker test and a measurable inequality

Use only the plus input. Let S be measured along $n$ with sign s, reflecting the Y coordinate of the physical test axis to account for the transpose. Write $g_i(n)=\langle rs\rangle=m_i\cdot n$. Suppose a joint probability table exists for $(E,r,s)$ for each pair of settings, with $c_i=\langle Er\rangle$ independent of n, and $f(n)=\langle Es\rangle$ independent of i. These are marginal consistency requirements, not factorization. Keep $f(z)=\eta$. Conditioning on E leaving a fixed ordinary qubit implies $f(n)=q\cdot n$. Even if states conditioned on both E and r are never assumed, scalar positivity requires

$$
 |f(n)+g_i(n)|\le1+c_i,\qquad |f(n)-g_i(n)|\le1-c_i .
$$

Indeed $|E\pm r|=1\pm Er$. Maximizing the two left sides separately recovers the norm-sum test. The CP requirement can therefore be weakened substantially in this example. The assumption that $f(z)$ equals the calibration follows from the CP extension on the plus input. For a general hidden model it has to be stated independently.

**Linear witness.** Let $t=H_3$ and $n_{i,\pm}=(tz\pm m_i)/(1\pm tb)$. Both are unit vectors. Apply the two scalar inequalities at the two respective directions and average. For quantum S correlations write $g_i(n)=w_i\cdot n$ even if the measured vectors differ from the design. Define $A=\sum_i d_i\cdot w_i/3$, $B=\sum_i z\cdot w_i/3$. Since the transverse components of $\sum_i(n_{i,+}+n_{i,-})$ cancel, the resulting inequality is

$$
 \boxed{9\sqrt{69}\,\langle E s_Z\rangle +36 A + 8 B \le 85.}
$$

This follows directly from the directions above, with $(n_{i,+}-n_{i,-})/2=(36d_i+8z)/85$. It also holds for null signs assigned zero because $|E\pm r|\le1\pm Er$ on $[-1,1]$. Use all trials and the same ensemble throughout. At the triple threshold there is equality. At the proposed calibration the left side divided by 85 is $1.00261018\ldots$. The margin is small. If only r suffers independent erasure at rate $\ell$, replace A and B by $(1-\ell)A,(1-\ell)B$. That simple loss model must not be inferred from a low count rate.

To apply the inequality one would need an **independently accessible** E port, a trusted qubit and calibrated axes, randomized choices and evidence for the protected marginals. One can estimate A and B from the transverse and Z settings, and check the two tilted directions per i for consistency. The proposed E calibration is hypothetical. Substituting it for a measured correlation does not constitute an experimental violation. The visible marker by itself supplies no such data. Shared-setting bias, leakage and a larger residual system undermine the interpretation.

## 5. A scalar event survives and its exact cost

Drop the linear response of S **conditional on the hidden sign**. Retain the same $g_i$, an unbiased sign, $f(z)=\eta$, and both marginal consistencies. For this plus-input experiment, define

$$
 L_\pm=\sqrt{a^2+(\eta\pm b)^2},\quad
 c_*=(L_{+}-L_{-})/2,\quad
 \delta_*=(L_{+}+L_{-})/2-1=0.0026118206194\ldots .
$$

**Claim for the numerical design.** The minimum over such probability tables and all $|q|\le1$, $q_z=\eta$, of $\sup_{|n|=1}|f(n)-q\cdot n|$ is exactly $\delta_*$. This is an error in a sign correlation. It differs from the joint-state trace distance in section 3.

**Lower bound.** If the error is at most $\delta$, maximizing the two scalar inequalities gives $|q+m_i|+|q-m_i|\le2+2\delta$ for every i. The maximum of these norm sums is convex and invariant under triangle rotations. Averaging q puts its minimum at $\eta z$. This gives the stated bound. Only the six directions parallel to $\eta z\pm m_i$ are needed for a finite lower bound as well. Evaluate the signed inequalities there and average over i so the transverse part of q cancels.

**Attainment.** For each n intersect the intervals
$$
 [-1-c_*-g_i,1+c_*-g_i],\qquad
 [-1+c_*+g_i,1-c_*+g_i]
$$
over all i. Within each sign family the center spread is at most $\sqrt3\,a<2(1-c_*)$. Across families the center distance is at most two, the sum of radii. Thus all intervals intersect. Clip $\eta n_z$ to this common interval to get f. At z no clipping is needed since $\eta+b-1\le c_*\le1-\eta+b$. Each endpoint can force a displacement of at most $\delta_*$ by the definitions of $L_\pm,c_*$. The following table attains the bound,

$$
 p(e,r,s|i,n)=\tfrac18[1+er c_*+es f(n)+rs g_i(n)] .
$$

Positivity is exactly the interval test. Summation over any one sign leaves the other two correlations independent of the discarded party's setting when required. In particular, summing out E gives the exact visible quantum probabilities. A causal sampling description takes a fair e before the choices, then samples the other signs jointly from the conditional table. It is a probability construction with no local factorization claim. At the three Cartesian axes the conditional correlation looks exactly like $\eta z$. A tilted test forces it away. A few consistent basis checks can miss this failure.

This model is limited to the plus input and projective S tests in the three-setting menu. It does not give a CP extension for arbitrary references, arbitrary refinements of the S tests or accessible hidden records. An ordinary context-dependent sampler for any input can always generate the visible instrument output with the quantum rule and sample an independent sign with the stipulated input probabilities. Even on the plus input that product coupling has $f(z)=0$ and fails the calibration. Conversely a retained classical copy of r always agrees with r and spoils a coherent undo if it carries path information. These controls separate a sampled label, a calibrated earlier event and a persistent record.

## 6. One equality would close this escape

In the same plus-input experiment randomize the **destructive** S measurement independently, after the prefix. Preserve the chosen setting until all required marginal checks have been made. When comparing coarse operations discard the setting detail and all S outputs except the classical report. Use the Y reflection convention above.

* With probability half take arm A. Uniformly select one of the six unit directions $p_{i,\pm}=(\eta z\pm m_i)/L_\pm$ independently of the actual marker setting. Measure along it and report the sign.
* Otherwise take arm B. Measure Z and keep its sign with probability $\mu$, replacing it by an independent fair sign otherwise. Here $\mu=[(\eta+b)/L_{+}+(\eta-b)/L_-]/2=0.88062642\ldots$.

The average of the six directions is $\mu z$. The **two distinct coarse outcomes** A+ and B+ therefore both have effect $(I+\mu Z)/4$, including arm probabilities. They give identical unnormalized remote outputs for every reference since the local output is discarded. The arm tags and individual trials are of course distinct. Equivalence refers to the two operations with their output labels identified at these ports. Keeping microscopic flags as additional outputs changes it.

Assume the randomizations sample the same conditional responses as the original projective menu, with honest independent classical processing. Let $\bar f$ be the mean response over the six directions. Apply section 4's signed inequalities to matching marker settings and average. The $c_i$ cancel, and the average signed g term is $(L_{+}+L_{-})/2-\mu\eta$. Thus

$$
 \mu\eta-\bar f\ge\delta_*,
 \qquad
 P(E=+,B+)-P(E=+,A+)\ge\delta_*/8=0.0003264775774\ldots .
$$

The probability formula uses unbiased E and S for the specified input. The clipped table saturates the bound. The six directions can be chosen independently of the three marker settings because f was required to be setting independent. The test uses only finitely many of the scalar model's predictions.

This identifies **one sufficient extra equality**, even without a full conditional qubit axiom. Equal coarse operations would have to retain equal probabilities upon adjoining E. The scalar model violates precisely this demand in the displayed comparison. Ordinary summation of its fine probabilities works. Summation alone does not identify *different* subsets with equal visible maps. If an unobserved event may distinguish physically distinct coin histories, imposing that equality silently assumes the point at issue. If E is already a classical output jointly present with an ordinary S qubit, the equality follows by applying the same effect to each conditional state. The latter is exactly the extra physical content. Single-device and randomized-measurement contextuality have prior literature, listed in the [comparison](event-frontier.md).

## 7. What remains

The proof constrains which *conditional predictions* can coexist. It never deduces that a sign occurs. If the sign is inaccessible, neither the nonlinear table nor the context-specific maps change the declared observable statistics. If it is genuinely readable with S, a failure of the linear inequality requires checking the assumed causal isolation and the qubit model before interpreting it. The [earlier Bell bound](readable-noise-bell-tradeoff.md) uses an accessible predictor and a chained two-site experiment. This test uses a different premise about a residual qubit and does not strengthen the Bell bound in its own scenario.

**Next falsification target.** Replace the classical setting coin in section 6 with a coherent control and specify exactly which systems can be recombined or retained. Check whether causal composition alone forces the one hidden equality when the flag is erased. Compare with a dilation that retains a private copy. If the only argument assumes a common pre-existing CP event map, the reasoning is circular. Keep the two devices operationally distinct whenever their surviving flags differ.

**Reproduction.** From this directory run `OPENBLAS_NUM_THREADS=1 python scripts/event_extension_audit.py`. The archive runner also includes the file by wildcard. The script checks exact joint effects, parent, witness and parameters in SymPy. It compares direct marker measurement on 32 seeded states with reference against the entrywise maps, checks copies, undo, loss and the distance bound, and tests 2,000 scalar directions plus axes and a maximizing direction. Independent norm-sum optimizations cover 31 parameter sets and all seven nonempty submenus. The optimizer returned line-search warnings near the boundary on 10 initial attempts. Restarts from the interior succeeded in all cases with maximum threshold discrepancy below $5\times10^{-11}$ in the archived run. The proof does not rely on these fits. No prior repository scripts were run. No independent review.
