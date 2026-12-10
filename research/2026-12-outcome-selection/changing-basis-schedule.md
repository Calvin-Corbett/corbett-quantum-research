# How many exact records can one quantum detector setting support?

**Result.** A fixed detector can use a single nonorthogonal quantum setting to make exact spin reports, with a herald that sometimes declines. For a sequence of spins supplied one at a time, the best completion probability depends on the total angular separation of the two possible measurement schedules. A causal receiver that writes each result before admitting the next spin attains the same optimum as a receiver allowed to hold the whole sequence. Once the total separation reaches \(180^\circ\), the best completion probability equals that of reading out the program unambiguously first. If a declined operation must return the unknown input unchanged, the direct coherent strategy loses its advantage at any nonzero angle.

## 1. Define an exact record and the setting resource

Prepare a setting register in one of two known pure states \(|p_0\rangle,|p_1\rangle\), with real overlap \(c=|\langle p_0|p_1\rangle|\). Only this register carries the hidden setting index. At stage \(i\) a pair of labelled spin bases is requested, with Bloch-axis separation \(\theta_i\in[0,\pi]\). The requested pair or the change in the pair can be known to the apparatus. Which of the two it is meant to apply remains encoded in its one quantum program. A separate classical line telling the apparatus the setting index would change the task.

The detector must write a classical word \(j\in\{0,1\}^N\) on a completed run. For either setting and every input, including inputs entangled across stages or with a protected reference, each reported word must have the same unnormalized probabilities as the ideal product-basis measurement multiplied by one number \(p\). Thus \(p\) is a state-independent completion probability. A failed run has no *completed* word. A causal implementation can have genuine earlier records on a run that aborts later. Those records remain available. We assume the measured spin may be consumed and require exact reported probabilities and reference updates, without imposing a repeatable final spin eigenstate. A repeatable readout would add an output constraint.

One exact deterministic sharp basis generally requires orthogonal program states. Probabilistic multimeters and optical programmable detectors are established. Here the number of settings is two, the finite program overlap is fixed, and the objective is completion of a whole schedule with each report available online. [Heinosaari and Tukiainen](https://arxiv.org/abs/1412.0419). [Fiurášek and Dušek](https://arxiv.org/abs/quant-ph/0308111). [Soubusta et al., optical implementation](https://arxiv.org/abs/quant-ph/0401166).

## 2. The exact upper bound

At each site, choose the two basis coordinates so that the change of frame is a real \(2\times 2\) rotation \(W_i=\exp(-i\theta_i Y/2)\). Arbitrary input states make this coordinate choice immaterial even if the physical axes change at every site. Let \(W=\bigotimes_i W_i\), and label the product eigenvectors \(|e_{b,j}\rangle\). The cross overlap of the input families \(|p_b\rangle|e_{b,j}\rangle\) is the matrix \(cW\). Embed the full measurement in an isometry including the public record. On the completed branch for each basis eigenstate, only its correct public word is possible. Thus the cross inner products of those success components give a diagonal matrix \(D\), with \(|D_{jj}|\le p\). Within either input family the failure components have Gram matrix \((1-p)I\). Their cross Gram is \(cW-D\), which must satisfy
\[
\|cW-D\|_\infty\le1-p.
\tag{1}
\]
Conversely, (1) and the diagonal bound suffice. Construct success vectors of norm \(\sqrt p\) with the specified cross inner products for each separately stored word, and construct failure vectors using the positive block Gram matrix
\[
\begin{pmatrix}
(1-p)I & cW-D\\
(cW-D)^\dagger & (1-p)I
\end{pmatrix}.
\]
The sum of the two Grams equals the complete input Gram. The assignment extends to an isometry and therefore to a fixed quantum interaction with initialized ancillary registers. The success mapping on an arbitrary state acts linearly on its eigenvector coefficients and gives the ideal conditional reference state.

Conjugating \(D\) by each local Pauli \(Y\) permutes its entries while preserving \(W\). Averaging these constraints, and then taking the real part using the real coordinates, leaves \(D=xI\) for real \(|x|\le p\). The eigenphases of \(W\) are the signed sums of \(\theta_i/2\). Write \(A=\tfrac12\sum_i\theta_i\). If \(A<\pi/2\), the extreme real projections are at phases \(\pm A\), and the full spectrum lies on the intervening arc. If \(A\ge\pi/2\), it contains a point with nonpositive real part and one with nonnegative real part. To see both latter facts, start at the all-positive sum and reverse one sign at a time to reach its negative. Each jump is at most \(\pi\), so the path of real-valued angles must visit the region of nonnegative cosine around zero and, starting from \(A\ge\pi/2\), must also visit an angle with nonpositive cosine. Endpoints where the cosine vanishes count.

It follows that the optimal scalar is nonnegative and the useful real projection is \(a=\cos(\min\{A,\pi/2\})\). Minimize over \(0\le x\le p\) to get \(x=\min(p,ca)\) and minimum distance \(\sqrt{c^2+x^2-2cax}\). Solving (1) gives the exact optimum
\[
\boxed{
p_{\max}=
\begin{cases}
1-c\sqrt{1-a^2},&c\bigl(a+\sqrt{1-a^2}\bigr)\le1,\\[2mm]
(1-c^2)/[2(1-ca)],&c\bigl(a+\sqrt{1-a^2}\bigr)>1 .
\end{cases}}
\tag{2}
\]
Identical target schedules or orthogonal programs allow \(p=1\). With identical programs and different targets it is zero. The case \(A\ge\pi/2\) gives \(p_{\max}=1-c\). This is the usual unambiguous two-state program discrimination probability for equal prior weights. For \(0<A<\pi/2\) and \(0<c<1\) the optimum is strictly larger than \(1-c\). Any strategy that reads the program in isolation and later uses only that classical index is limited by \(1-c\). A classical outcome common to both programs permits no universally correct completion because every same-word pair of target eigenvectors spans different rank-one subspaces as soon as any \(\theta_i\) is nonzero. [Ivanovic, unambiguous two-state discrimination](https://doi.org/10.1016/0375-9601(87)90222-2).

## 3. How to write each report before the next spin arrives

For \(0<A<\pi/2\), use \(p=p_{\max}\) and \(x=\min(p,c\cos A)\). View \(c\) and \(xe^{iA}\) as two points in a plane. Let \(A_i=\sum_{k\le i}\theta_k/2\). Intersect the straight segment joining these endpoints with the ray of angle \(A_i\). Write the intersection as \(x_i e^{iA_i}\), and let \(l_i\) be its distance from the initial point \(c\) along the segment. The length of the entire segment is \(1-p\). Define \(w_i=1-l_i\), so \(w_0=1\), \(w_N=p\). By convexity of the norm, \(x_i\le w_i\). Interpret \(x_i/w_i\) as the overlap of the pair of possible returned program states, conditional on reaching that stage. A repeated angle of zero can leave the program alone.

At stage \(i\), apply the one-spin construction from (1) with success probability \(w_i/w_{i-1}\). On success, write its public label and return the indicated pair of program states to the setting memory. They depend on the supplied setting but have the same overlap for either reported spin label. The required rejected-state Gram exists because
\[
\left|\frac{x_{i-1}}{w_{i-1}} -
  \frac{x_i}{w_{i-1}}e^{i\theta_i/2}\right|
=\frac{l_i-l_{i-1}}{w_{i-1}}
=1-\frac{w_i}{w_{i-1}}.
\tag{3}
\]
The record can be measured and copied immediately and only the setting memory needs to survive to the next spin. The stage probabilities telescope to \(p\), including for entangled data, because the success factor at each stage is independent of the incoming spin state. For \(A\ge\pi/2\), make an unambiguous program measurement at the beginning and use the read setting for every stage on a conclusive program result. This is causal and attains (2) there.

There is also a guarantee for commands that choose the next angle after seeing an earlier label. Give the apparatus an upper budget \(A_{\max}<\pi/2\) for the total half-angle and design the same chord to that budget. Use the actual cumulative angle at each stage. If the commands stop short, the successful prefix has probability \(w_i\ge p_{\max}(A_{\max})\) along that history. Keeping that completed prefix with an independent probability \(p_{\max}(A_{\max})/w_i\) gives a common overall completion factor even when the choice of stopping point depends on the earlier public labels. If commands can use the full budget, that worst-case guarantee is optimal by (1). The cumulative failure probability is a function of angle, not of the number of subdivisions of the schedule. In a differentiable positive-angle schedule with \(0<A_{\max}<\pi/2\), the explicit chord also gives a continuous limit for the decline probability. If \(z\) is the half-angle already used and the chord endpoint radius is \(x\), its normalized arclength is
\[
s(z)=\frac{c\sin z}{c\sin z+x\sin(A_{\max}-z)},\qquad
w(z)=1-(1-p_{\max})s(z).
\]
The conditional decline rate per unit half-angle is \(-d\log w(z)/dz\). It is finite for the interior parameters \(0<c<1\). It is a limit of the receiver constructions, not a postulated microscopic source of the randomness.

For \(c=0.8\) and \(20^\circ\) separation at each stage:

| Number of recorded spin reports | Maximum completion probability | Returned program overlap for this construction |
|---:|---:|---:|
| 1 | 86.11% | 0.91495 |
| 3 | 58.60% | 1 |
| 6 | 30.00% | 1 |
| 9 | 20.00% | 0 |

The program-first completion fraction is 20% throughout. In the three-stage optimum the final program states can be identical even though the written word is exactly calibrated for either original setting. The single-stage and multi-stage protocols are optimized separately. The overlap estimates are conditional on completed runs.

## 4. What an inconclusive result must do

Suppose a rejected block must return the unknown input data state intact after a fixed recovery conditioned on the failure flag, including its entanglement with an untouched reference. For either program the normalized failure isometry must then output that input state tensored with an auxiliary state that is independent of the data. Its cross Gram in the target bases is \(hW\) for some complex scalar with \(|h|\le1-p\). The success Gram is still diagonal. Hence \((c-h)W=D\). For different labelled target bases \(W\) has an off-diagonal element, forcing \(h=c\) and \(D=0\). Therefore \(p\le1-c\). Reading the program first by unambiguous discrimination and leaving the data unused if that read fails attains equality. The bound allows a physically different program after failure. It is the absence of backaction on the unknown *data* that prevents the higher completion probability.

The failure test also has a finite-accuracy form. Let \(F_b\) be the entanglement fidelity of the recovered data on rejected trials for program \(b\), tested by initially entangling the data with a reference. Uniform failure probability makes each normalized failure channel trace preserving. Put
\[
m=\sqrt{1-\prod_i\cos^2(\theta_i/2)},\qquad
\delta_b=\sqrt{2(1-\sqrt{F_b})}.
\]
For \(m>0\) and \(p<1\), the following necessary bound holds:
\[
\delta_0+\delta_1 \ \ge\ m\max\!\left(0,\frac c{1-p}-1\right).
\tag{4}
\]
To derive it, use the normalized Hilbert–Schmidt norm, divided by the square root of the data dimension. A failure isometry \(V_b\) differs by \(\delta_b\) in that norm from \(I\otimes|\eta_b\rangle\) for a suitable auxiliary vector. Indeed, the maximally entangled overlap can be chosen to be \(\sqrt{F_b}\). The cross operator \(V_0^\dagger V_1\) differs from \(\langle\eta_0|\eta_1\rangle I\) by at most \(\delta_0+\delta_1\) in the same norm, by the triangle inequality and the contraction property of isometries. The off-diagonal part of \(W\) has normalized norm \(m\), while the completed-word Gram has no off-diagonal part in the two labelled bases. Comparing those off-diagonal parts gives (4). For the \(c=0.8\), \(20^\circ\) single-spin example, reaching \(86.11\%\) completion requires rejected-trial entanglement fidelity at most \(83.66\%\) for at least one of the settings. This is a necessary disturbance, sufficient to test the proposed high completion probability against a calibrated claim of almost harmless rejection.

A test could prepare two settings with measured overlap, commit each public bit to a separate ancilla, and present the next spin only after that bit has been recorded. Calibrate the probability of declaring an entire word and its error for a tomographically complete family of input states and settings. On independent trials keep the data entangled with a reference and tomograph the rejected-state channel. That distinguishes a coherent receiver using a shared setting resource from a program-first apparatus with harmless failure. The ideal calculations specify what a physical instrument would have to do to implement the exact records. The question of what makes one report actually occur still requires a law with observable consequences beyond the specified instrument.

### Reproduction

Run python changing_basis_schedule_check.py with NumPy and CVXPY. The checker compares the formula with 25 optimizations over unrestricted complex diagonal success Grams and four direct POVM optimizations. It checks 72 causal chains, including schedules that stop early, by building explicit stage isometries. It verifies (4) for 24 realized rejected channels. The numerical optimizations agree with (2) to better than \(10^{-8}\) in the seeded suite.
