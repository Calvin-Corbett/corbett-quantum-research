# Repairing record release times in a fixed quantum process

An approximately causal record can be repaired at several cuts together while preserving the full unmarked quantum process. The correction works against adaptive testers, including testers that retain quantum memory. Its error bound combines the squared defects of orthogonal parts of the environment measurement. There is no factor from the probability of postselecting a Bell capture.

The construction extends the [single-cut fixed-channel repair](selector-fixed-channel-record-stability.md) and the [approximate marked reconstruction](selector-approximate-record-reconstruction.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). It uses a common public quantum process and a finite-dimensional terminal environment. In that setting it also repairs a continuous path record with constraints at every real cut, without first choosing a grid of release times. Quantum combs and their testers are standard. [Chiribella, D'Ariano and Perinotti](https://arxiv.org/abs/0904.4483), [Gutoski, Rosmanis and Sikora](https://quantum-journal.org/papers/q-2018-09-03-89/).

## 1. The environmental effects allowed at a cut

Use a fixed public process dilation whose final private register is $E$, of finite dimension $d_E$. The process can supply quantum ports over many cuts. A terminal environment POVM $M$ reports a record on a standard Borel space $(\Omega,\mathscr F)$. Interleaving the system ports with a tester and then applying this POVM defines the marked experiment. In a finite quantum comb this is the usual positive decomposition in a terminal memory realization. The proof uses a given common terminal environment, without requiring a minimal realization.

For each cut $u$, fix an earlier tester and a particular earlier branch of its outcome history. Compare any two deterministic tester continuations at and after $u$, with their subsequent outcomes ignored for this comparison. Let $\rho_{u,\alpha}$ and $\rho_{u,\beta}$ be the corresponding unnormalized final states of $E$. They include the weight of the earlier tester branch. They have equal trace because the public process is causal. For each proposed release time $t$, define the real linear subspace
$$
K_t=\{X=X^\dagger:\operatorname{tr}[X(\rho_{u,\alpha}-\rho_{u,\beta})]=0
\text{ for all such tests at }u\ge t\}.
\tag{1}
$$
In particular $I_E\in K_t$. The spaces grow with $t$. Including all subsequent cuts in (1) means, for example, that a record released at $t$ must satisfy the dating test jointly with tester outcomes obtained later than $t$ and before the next continuation choice. A test of the original record marginal alone would not impose this.

Let $\mathscr F_t$ be the announced record prefix by $t$. For a record event $D\in\mathscr F_t$ the early-label condition is exactly $M(D)\in K_t$. This is the joint causal dating test of the [delayed reconstruction](delayed-selector-dilation.md) applied to effects on the common environment. Since the underlying process and its terminal environment read already give positive compatible marked data, enforcing this condition gives an equivalent model in which those labels are available at their prescribed cuts. Strong time regularity, when required, still uses the coherent-history timing condition. The test includes arbitrary finite coherent tester memories permitted at the public ports.

## 2. A simultaneous repair of all prefixes

First use a finite list of cuts $j=0,\ldots,n$, with nested filtrations $\mathscr F_j$, $\mathscr F_n=\mathscr F$, and nested spaces $K_j$. Write $\Pi_j$ for the Hilbert–Schmidt orthogonal projection onto $K_j$. The canonical scalar measure $\nu(D)=\operatorname{tr}M(D)/d_E$ is a probability measure. Write $m$ for the positive Hermitian matrix density of $M$ with respect to $\nu$, and $m_j=\mathbb E_\nu[m\mid\mathscr F_j]$. The normalization is $\mathbb E_\nu m=I_E$. The required constraints are
$$
m_j\in K_j\quad\text{almost surely for every }j.
\tag{2}
$$

Projecting each prefix separately can break consistency between one prefix and the next. Instead define a *single* signed terminal density
$$
n(z)=\Pi_n m(z)-
 \sum_{j=0}^{n-1}(\Pi_{j+1}-\Pi_j)m_j(z).
\tag{3}
$$
A term from stage $j$ is measurable already at stage $j$, so the same correction is propagated over all later continuations of that record prefix. To check (2) for the corrected density at stage $i$, take conditional expectation in (3). For $j\ge i$, the tower property gives $\mathbb E[m_j\mid\mathscr F_i]=m_i$, so the projections from these terms telescope against $\Pi_n m_i$ to give $\Pi_i m_i$. For $j<i$, the already measurable correction belongs to $K_{j+1}\subseteq K_i$. Thus all prefix conditions hold simultaneously. The normalization is unchanged at the signed stage since $I_E$ lies in every $K_j$.

The correction is the orthogonal projection in $L^2(\nu;\operatorname{Herm}(E))$ onto the subspace of densities satisfying the linear conditions (2), before positivity is imposed. In the environmental layer $K_{j+1}\ominus K_j$, condition (2) asks for zero conditional mean at stage $j$, the last forbidden cut for that layer. Orthogonal projection onto that constraint subtracts precisely the conditional mean in (3). The complement of $K_n$ is removed entirely. Orthogonality of the layers gives the exact signed repair cost
$$
\|m-n\|_{L^2(\nu;\mathrm{HS})}^2
 =\int\|(I-\Pi_n)m\|_2^2d\nu
   +\sum_{j=0}^{n-1}\int\|(\Pi_{j+1}-\Pi_j)m_j\|_2^2d\nu .
\tag{4}
$$
This identity, not a triangle inequality over the cuts, is what gives a square-root-of-squares error bound.

For positivity put $d(z)=\max(0,\lambda_{\max}(m(z)-n(z)))$, $\Delta=\int d(z)d\nu(z)$, and set
$$
\widetilde m(z)=\frac{n(z)+d(z)I_E}{1+\Delta}.
\tag{5}
$$
Then $\widetilde m$ is positive, normalized and satisfies all prefix conditions by linearity and the presence of $I_E$ in every kernel. The density $n-m+d I_E$ is positive and integrates to $\Delta I_E$. Thus (5) is a convex mixture of the original POVM and a second valid POVM on the exact same public process. Every fixed adaptive tester of the public ports, with access to the marked outcome at the end, has joint trace-norm error at most
$$
\frac{2\Delta}{1+\Delta},\qquad \Delta\le \|m-n\|_{L^2(\nu;\mathrm{HS})}.
\tag{6}
$$
The same mixture bound applies to the full terminal state with a reference. This is an operational strategy bound rather than a normalized Choi-state bound. The unmarked experiment is preserved exactly for these testers. In an early-record realization, the same statement concerns the official tester held fixed when the extra record is forgotten. Changing the tester's intervention because it now receives an early label defines a new conditional experiment.

A calibration version of (4) uses a finite span of environment-state differences from (1) at each $j$. Let $\mathcal T_j$ be the map with these differences as linear functionals, so $\ker\mathcal T_j=K_j$, and let $s_j$ be its smallest positive Hilbert–Schmidt singular value in the chosen tester coordinates. The contribution of the $j$th layer to (4) is at most
$$
s_j^{-2}\int\|\mathcal T_j m_j\|_2^2\,d\nu ,
$$
with the analogous bound for the terminal complement. If $\mathcal T_j=0$, the corresponding contribution is zero. The integrands can be obtained from the densities of the tested signed mark-probability differences relative to the same prefix law $\nu$ restricted to $\mathscr F_j$. If those calibrated $L^2$ defects are $O(h)$ per cut and the relevant positive singular values stay bounded below, (4)–(6) give $O(\sqrt h)$ repair over $O(1/h)$ cuts. The tester normalization and gaps are part of that premise. The estimate does not infer those quantities from the cell width or from unmarked agreement.

## 3. A continuum statement with a common finite terminal environment

Suppose (1) is defined from the full public tester family at every real time and the entire record POVM is a measurement on the same finite $E$. An increasing chain of subspaces of $\operatorname{Herm}(E)$ has only finitely many strict dimensional increases. Decompose $\operatorname{Herm}(E)$ into the initial allowed subspace, the orthogonal layers that become allowed, and the terminal complement if there is one. For the projection $Q_\ell$ onto each layer that is ever forbidden, let
$$
\mathscr G_\ell=\sigma\!\left(\bigcup_{t:\, \operatorname{ran}Q_\ell\perp K_t}
                               \mathscr F_t\right).
$$
For an initially allowed layer no subtraction is needed. The new signed density is
$$
n=m-\sum_\ell\mathbb E_\nu[Q_\ell m\mid\mathscr G_\ell].
\tag{7}
$$
This includes a component that stays forbidden through the terminal cut by conditioning it on the entire terminal history. At any cut where a layer is forbidden, its conditional mean then vanishes by the tower property. Conversely, if the conditional mean vanishes at all of a layer's forbidden cuts, it vanishes on their generated $\sigma$-field, by uniqueness of integrals on the nested union of the prefix event classes. Thus (7) is the same orthogonal signed repair for every real cut at once. In particular a layer that becomes available at a jump of the tester subspaces does not require a convention of rounding down or up. Its correction is conditioned on the actual forbidden prefix events.

The correction has zero total mean because all these layers are orthogonal to the identity. The same positive normalization (5) and strategy bound (6) apply, with the squared cost given by the sum of squared conditional means in (7). This gives an exact fixed-process result for continuous record outcomes and continuous release schedules when a common finite terminal environment is specified. It leaves the growing-environment problem to the quantitative estimates or to a separate compactness argument.

## 4. A two-stage quantum check and its numerical repair

Take two successive copies of the [complementary off-diagonal attenuation channel](selector-fixed-channel-record-stability.md#2-when-the-gap-matters), with nonzero attenuation and an environment qubit for each use. Consider three release times, before the first input, between the uses, and after both. In this example the environment spaces are
$$
K_1=\mathbb R I,\qquad
K_2=\operatorname{Herm}(E_1)\otimes I_{E_2},\qquad
K_3=\operatorname{Herm}(E_1\otimes E_2).
$$
At the first cut an arbitrary joint input can be prepared in advance and sent through the two ports. The product complementary map is invertible, so input-independent probability forces a scalar effect. At the second cut the earlier output can be tested. With $|+\rangle$ sent in the first use, the source output and environment are entangled with full Schmidt rank, so varying an earlier output effect spans the Hermitian matrices on $E_1$ in unnormalized conditional states. Later input variations span the traceless differences on $E_2$ by invertibility. An admissible effect must therefore be orthogonal to the tensor product of the earlier states with all traceless variations on $E_2$. This gives $K_2$. After both uses no later input is tested.

I used a random eight-outcome rank-one POVM in this four-dimensional environment, with one binary label at each of the three release times. Projecting the first and second prefix densities independently produced a consistency discrepancy of $0.674678$ in Hilbert–Schmidt norm on the first checked branch. Equations (3)–(5) gave correct prefix residuals below $3.3\times10^{-16}$ and a positive final POVM. The nonzero layer energies in (4) were $0.336677$ and $4.264063$, summing to the directly evaluated signed squared cost $4.600740$. The numerical inner product of the removed component with a separately projected allowed perturbation was below $2.4\times10^{-16}$. The scalar correction mass was $1.691775$, below the root-sum-square bound $2.144934$.
