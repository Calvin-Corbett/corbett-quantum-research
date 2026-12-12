# Two independent probes and a delayed random erasure

11 December 2026, Chicago · [Previous single-probe model](weak-event-probe.md) · [Code](scripts/random_probe_erasure.py) · [Raw output](results/stdout/random_probe_erasure.txt)

**Randomly erasing either probe leaves a loophole.** With two probes of strength 0.7 the earlier hidden response fits either surviving record, even with a common pre-choice distribution and conditionally independent probe signs. A separate control that reads **both** records rules out that exact response even allowing correlated errors. Keeping the proposed Z calibration but allowing the hidden response to change restores a fit. The least required change in a sign correlation is 0.06294541 at this strength. All visible probabilities still have an ordinary quantum explanation.

This is a circuit simulation and conditional probability argument. No hidden event was observed. No experimental or priority claim is made.

## 1. Trial order and the physical control

Prepare $(|00\rangle+|11\rangle)_{SM}/\sqrt2$ as in the [sharp X version](coherent-choice.md#6-a-higher-contrast-variant-and-controls). The signal S interacts separately with two fresh probe qubits, initially in a product of blank states. Neither probe interacts directly with the other. On Z input $j=\pm1$ the controlled rotation writes

$$
 |\phi_{ij}\rangle=\sum_{w=\pm1}\sqrt{(1+w k_i j)/2}\,|w\rangle,
 \qquad u_i=\langle\phi_{i,-}|\phi_{i,+}\rangle=\sqrt{1-k_i^2}.
$$

This describes two independent preparations and local couplings to a **shared** signal. At fixed Z input the signs are independent. For the marked pair, reading both gives $\langle W_1W_2\rangle=k_1k_2$. Independence of the blank devices does not imply independence after the interactions or conditional on a hypothetical E.

Only after both rotations, use an independent fair bit to choose which coupling to reverse. The primary runs erase exactly one probe. Keep-both trials are a separate control. Read the surviving signs and the marker X sign r before freely choosing the final S direction n with components x and z and outcome s. One may read r even before the coin since it acts on M alone. A stable classical record can be made of every reported sign. The erased pointer must still be coherently controllable for the inverse operation. The logical gates can operate within degenerate registers at fixed carrier number. The model omits switching and reset energetics.

| Operation on probe i, keeping probe j | All-trial signal-marker X correlation | Meaning |
|---|---:|---|
| Keep both, or simply ignore i | $u_i u_j$ | Tracing out a path tag retains its dephasing. |
| Apply the inverse controlled rotation to i | $u_j$ | The chosen probe returns to its blank state for both paths. |
| Read i in X and correct the sign | $u_j$ | For an X result of minus, apply Z to S before the final test. Use both outcomes. |
| Copy i to an orthogonal backup, then reverse only i | $u_i^2 u_j$ | The backup still carries information. This specific partial reversal can reduce the contrast further. |
| Uncopy the backup, then reverse i | $u_j$ | Full control restores the one-probe result. |

For the complementary read, the two Kraus operators on S are $\sqrt{(1+u_i)/2}\,I$ and $\sqrt{(1-u_i)/2}\,Z$. An uncorrected average gives $u_i u_j$. For the partial reversal the backup forces equal pointer indices in the path overlap. Each diagonal overlap of the two inverse real rotations is $u_i$, multiplying the original overlap by another $u_i$. This last formula uses the particular complete rotations in the code. Deleting an already amplified classical file is not a physical reversal of all its copies.

For final direction n, retaining both gives the complete visible probability

$$
 P(a,b,r,s|n)=
 \frac{1+k_1 k_2 ab+s z(k_1 a+k_2 b)+sr x\,u_1u_2}{16},
 \qquad (a,b)=(W_1,W_2).
 \tag{1}
$$

The diagonal path terms give the first three terms. Their interference gives the last. With only probe j retained the table reduces to $[1+s z k_j w+sr x u_j]/8$. This follows by setting the erased coupling to zero and summing its blank or unused label. Merely summing out a written record in (1) keeps $u_1u_2$. The distinction is measurable.

## 2. Randomized simulation

The script evolves five qubits including a backup, then generates the delayed coin and an independent X or Z test assignment. Each row below aggregates roughly 60,000 X trials, with separate Z trials checking the survivor. Contrast is the mean product of the two X signs. It is not a probability of collapse.

| Strengths | Probe erased | Both written, no reversal (theory) | After reversal (theory) | After reversal (sample) |
|---|---:|---:|---:|---:|
| 0.1, 0.6 | 1 | 0.795990 | 0.800000 | 0.797021 |
| 0.1, 0.6 | 2 | 0.795990 | 0.994987 | 0.994765 |
| 0.7, 0.7 | 1 | 0.510000 | 0.714143 | 0.714727 |
| 0.7, 0.7 | 2 | 0.510000 | 0.714143 | 0.712971 |
| 0.4, 0.9 | 1 | 0.399500 | 0.435890 | 0.440691 |
| 0.4, 0.9 | 2 | 0.399500 | 0.916515 | 0.915973 |

The unselected ensemble is the average over the two survivors. Erasing the stronger probe gives greater recovery. For 0.7, 0.7 a surviving sign agrees with the Z check with probability 0.85. Keeping an orthogonal backup and reversing just its source probe gives $0.51^{3/2}\simeq0.36421$ instead of 0.71414. No future setting changes earlier observed statistics.

## 3. Which hidden rule is tested?

Take the [earlier countermodel](weak-event-probe.md#4-counterexample-when-reader-errors-can-be-correlated), with a fair earlier sign E, $h=25/27$ and

$$
 f_0(n)=\langle Es\rangle_n=
 \operatorname{sign}(z)\min(h|z|,1-|x|).
$$

The **fixed-response** hypothesis says this same function survives the probes. This is much stronger than requiring only $\langle E s_Z\rangle=h$. It was chosen precisely because it escaped the one-probe test at many strengths. The error used below is $\epsilon=\sup|\langle Es\rangle_n-f_0(n)|$ over directions and the declared branches, keeping the Z calibration exact. It quantifies an unobserved correlation, not a distance between visible experimental data.

Assume the joint law of E and the records already read in a branch is independent of the later signal setting. In the keep-both control, this includes the joint distribution of E, a, b and r, beyond their separate marginals. Access to an actual earlier E record would motivate this condition. For an invisible E it remains a hypothesis. We never assign simultaneous values to different final S measurements. Errors may correlate with the later outcome.

The constructions below use a single distribution of candidate probe signs, r and E before the random branch. When a sign is erased only the retained signs are needed to generate the continuation. This common prior is a control on the hidden model, not evidence the unwitnessed pointer really had that value. The exclusion in the keep-both control requires no counterfactual assignment to an erased sign. The probability test uses corrected outcomes in the inverse protocol. It does not impose a hidden noncontextual description of every alternative implementation or every microscopic eraser flag.

### Random erasure alone

Each survivor separately has the [single-meter coupling interval](weak-event-probe.md#4-counterexample-when-reader-errors-can-be-correlated). At strength k choose $\langle E W_i\rangle=k$. This choice fits $f_0$ exactly for $0\le k\le3/4$ since $k\le2-\sqrt{1+k^2}$. Draw both signs independently conditional on E with those gains, draw r fairly, then use the one-survivor coupling for the chosen continuation. This supplies a common pre-choice model. More generally the single-meter freedom lasts up to $2407/3024\simeq0.79597$ when the gains are adjustable and only one record is ever checked. Beyond that an obstruction is already present with one probe.

Consequently the delayed fair coin alone cannot close this loophole at 0.7. The joint control supplies the extra constraint.

## 4. A finite contradiction from the keep-both control

Take $k_1=k_2=k$, $0\le k\le h$, and $d=(1-k^2)/2$. Compute a sign B from the three **actual** early readouts. When the probes agree use their sign. On disagreement use r. Also consider the same rule with the opposite tie sign.

$$
 B_\pm=(a+b)/2\ \pm (1-ab)r/2,\qquad
 \langle B_\pm s\rangle_n=k z\pm d x .
$$

The second identity follows from (1). For any sign B and a setting-independent $q=\langle EB\rangle$, positivity gives
$|\langle Es\rangle\pm\langle Bs\rangle|\le1\pm q$.
For $B_+$ choose two directions with $x,z\ge0$. The first requires $q\ge L-\epsilon$ and the second requires $q\le U+\epsilon$, where

$$
 x_0=\frac{1-h^2}{1+h^2},\qquad
 x_L=\min\left(x_0,\frac{d}{\sqrt{(h+k)^2+d^2}}\right),\qquad
 L=(h+k)\sqrt{1-x_L^2}+d x_L-1 ,
$$

$$
 R=\sqrt{k^2+(1+d)^2},\qquad (x_U,z_U)=((1+d)/R,k/R),\qquad U=2-R .
$$

For L, maximize $kz+dx+f_0-1$ on the upper quarter circle. On the first segment $f_0=hz$ up to $x_0$ and on the second $f_0=1-x$, where the objective decreases. For U, maximize $kz+dx-f_0$ on this second segment. The optimizer above lies there. For $B_-$ reflect x. Z calibration also gives $q\ge h+k-1$ for either tie rule.

At **k = 0.7** the fixed rule needs $q\ge0.64070901$ and $q\le0.56298052$. Even allowing arbitrary correlations between the two errors cannot do that. Keeping h exact gives the stronger floor $\epsilon\ge h+k-1-U=0.06294541$.

If the two early probe signs are independent conditional on E, write $\lambda_i=\langle E W_i\rangle$. Fair signs imply $\lambda_1\lambda_2=\langle ab\rangle=k^2$. The two tie predictors average to $(a+b)/2$, so their average E correlation is $(\lambda_1+\lambda_2)/2$. At strengths where the extra bound matters, $h+k-1>0$ forces positive gains. Their average is at least k. Hence $\epsilon\ge k-U$. Independence upon preparation alone does not justify this stronger bound.


## 5. Matching models and the cost of changing the rule

**Equal-strength result for both survivors plus the keep-both control.** The exact smallest errors under the above assumptions are

$$
 \epsilon_{\rm free}=\max(0,(L-U)/2,h+k-1-U),\qquad
 \epsilon_{\rm product}=\max(0,k-U).
$$

| k | Correlated errors allowed | Probe signs independent given E |
|---:|---:|---:|
| 0.4 | 0 | 0 |
| 0.55 | 0 | 0.006580 |
| 0.6 | 0 | 0.049966 |
| 0.61 | 0.002073 | 0.058642 |
| 0.7 | 0.062945 | 0.137019 |
| 0.9 | 0.243327 | 0.317400 |

The product case first requires a change above $k=0.54242312458\ldots$ from $k=U$. With arbitrary correlations the boundary is $k=0.60493334824\ldots$ from $L=U$. These are thresholds for this particular response and test menu. For uniqueness, $0\le U'=kd/R\le1/2$, while L increases faster on both pieces (its derivative is $\sqrt{1-x_L^2}-k x_L$ and $x_L\le x_0<0.08$). The Z floor starts binding later. These are strength parameters, not detection probabilities.

**Construction.** The lower bounds come from section 4. For attainment set
$\ell=\min(k,\max(h+k-1,(L+U)/2))$ in the unrestricted case, or $\ell=k$ in the product case. Draw the earlier variables with law

$$
 P(e,a,b,r)=[1+k^2ab+\ell e(a+b)]/16 .
$$

This is positive since $0\le\ell\le k$ and $2k\le1+k^2$. When $\ell=k$ the two probe factors separate given E. Given a,b,r the required means of E and s are
$$
 A=\frac{\ell(a+b)}{1+k^2ab},\qquad
 B=\frac{k(a+b)z+2drx}{1+k^2ab}.
$$

For signs with these means the allowed correlation interval is $[|A+B|-1,1-|A-B|]$. Average endpoints with the observed record weights. The agreeing cells contribute $\max(|\ell\pm kz|,d|x|)$ to the absolute-value term, and the disagreeing cells contribute $d|x|$. In the one-record branch the means given w,r are $\ell w$ and $kwz+u r x$, with $u=\sqrt{1-k^2}$. Intersecting the resulting intervals, a nonnegative correlation at $z\ge0$ may be chosen anywhere in

$$
 \left[\max(0,kz+d|x|+\ell-1),\
 \min(1-u|x|,1-d|x|-|\ell-kz|)\right].
$$

The lower endpoint is at most $kz$, which is at most $1-u|x|$. The other upper bound exceeds the lower endpoint by $kz+d|x|\le1$ and $\ell+d|x|\le1$. Clip $f_0$ into this interval and reflect the sign for negative z. The Z value stays h. Use the same fractional interpolation between the two conditional binary endpoint tables in every cell of a branch to realize the clipped correlation. Explicitly, a cell with target J uses $[1+e A+s B+esJ]/4$. Its conditional distribution of s given E supplies a causal sampler. Zero-mass cases are irrelevant.

The upward correction is at most $[\ell-U]_+$, since its positive part occurs where $f_0=1-|x|$. For the downward correction the term with $kz-\ell$ costs at most $[L-\ell]_+$. The other term costs nothing by $f_0-kz+d|x|\le(1-k)f_0+d|x|\le1-k$. The one-survivor cap already holds for $f_0$. Substitution yields the claimed bounds. This also constructs a **single repaired response for all three branches**. Even a common function and a common earlier law therefore do not select an actual event.

### Unequal strengths

For a check beyond identical probes fix the product construction $\lambda_i=k_i$, define $K=\max(k_1,k_2)$, $M=(k_1+k_2)/2$, $D=u_1u_2/2$, and take $k_i\le h$. The fixed function passes every branch if and only if

$$
 K+\sqrt{1+K^2}\le2,\qquad M+\sqrt{M^2+(1+D)^2}\le2 .
$$

In the two-record endpoint calculation the weighted absolute values now add to
$\max(M|1\pm z|,D|x|)+\max(|k_1-k_2|\,|1\pm z|/2,D|x|)$.
This equals the largest of $K|1\pm z|$, $M|1\pm z|+D|x|$ and $2D|x|$. The last term fits $f_0$ by construction. Use $D\le1-M$ and the same quarter-circle maximization on the first two terms. The first inequality also covers both one-record branches. Thus the earlier weak pair 0.1 and 0.6 survives even the joint test. For 0.4 and 0.9 the stronger survivor alone already presents a problem. The equal 0.7 design isolates what the joint test adds.

## 6. Reproduction and limits

Run `OPENBLAS_NUM_THREADS=1 python scripts/random_probe_erasure.py` in this directory. The existing archive runner includes it by wildcard. The [stdout](results/stdout/random_probe_erasure.txt) records seed, versions, results and trial counts. Checks include 101 state-vector designs, 720,000 random trials, 80 independent minimax linear programs against the analytic formulas, 10 erase-only programs, explicit coupling checks over random and extremal directions, and 203 equal or unequal fixed-gain designs.

The linear programs use a common earlier table and free later tables per tested setting. They do not impose the form of the constructed response. The product checks instantiate the equal-gain extremizer. An initial one-sided direction list omitted the reflected tie test and underestimated the product bound. Adding both signs of x fixed that omission. A solver preprocessing pass also reported infeasibility on a feasible near-boundary instance. The archived run disables that preprocessing and checks primal residuals. The largest numerical disagreement on the 80 full programs was below $3\times10^{-15}$. The proofs are separate from this numerical evidence.

**Prior work.** [Silva et al.](https://arxiv.org/abs/1408.2272) treat weak pointer quality and sequential measurements. [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025) study correction via information from an environment. [Korotkov and Jordan](https://arxiv.org/abs/cond-mat/0606713) discuss probabilistic undoing after a weak observation. Our deterministic inverse needs coherent control of the unread pointer or reversal of every relevant copy. [Dzhafarov and Kujala](https://arxiv.org/abs/1604.04799) give context on binary couplings. The role of conditional independence of records also arises in [work on spectrum broadcast structure](https://arxiv.org/abs/1803.08936). No general equivalence from that literature is assumed. Only the new standalone script was run in this pass.

**Open issue.** The old f was an explicit escape from a previous obstruction, not an operationally established law. The present result rules out keeping that f unchanged in the stated regimes. Changing the hidden response does not change any visible rate here. A useful next test is to ask which constraints on those changes follow if separated probe stations independently choose complementary or path readouts and all their flags remain accessible. A marginal condition on an unseen E must be justified separately. No selection law, new experimental effect or independent review follows from these simulations.

