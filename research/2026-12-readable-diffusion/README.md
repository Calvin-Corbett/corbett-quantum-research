# Continuous sample paths with passive records and a Bell witness

## 1. Work on the selector continuum question

There is a continuous-path analogue of one operational feature of the [flagged jump example](../2026-09-catalog/artifacts/selector-extension/flagged_semigroup_note.md). Classical path records can be read without disturbing their joint law, each site's entire record is independent in law of the remote setting, and one local read per site can still attain CHSH 4. The construction concerns fixed classical settings and classical pointer paths. It is a check on proposed assumptions for the continuum problem in [OPEN-ITEMS item 1](../../selector-problem/OPEN-ITEMS.md).

Choose bits $x,y$ before the run. For independent standard Brownian motions $W,V$ starting at zero, let $s=(-1)^{xy}$ and, for $0\le r\le1$, set

$$ A_t=W_t,\qquad B_t=srW_t+\sqrt{1-r^2}\,V_t. $$

At fixed settings the pair is a time-homogeneous Markov diffusion with additive independent increments. The increment covariance over duration $t$ is $t$ times the matrix with diagonal entries $1$ and off-diagonal entries $sr$. The heat semigroup is Feller on the classical pointer space $\mathbb R^2$, including the degenerate endpoint $r=1$. Both local processes are standard Brownian motions for every setting pair, so no measurable test on a site's own path up to any finite time detects the other setting. The sign $s$ parameterizes the joint law. The representation by $W,V$ does not give each side a local algorithm with access only to its own setting.

Take the selected records to be the pointer paths themselves. Reading any finite collection of past values copies classical data into an auxiliary register without updating the pointers or the increment law. This yields exact readout at any sampled resolution and leaves all joint cylinder probabilities unchanged when the copy outcomes are ignored and the experimental controls are held fixed. Rational-time values determine the full continuous path. These are restricted operational analogues of R1 and R2, with access to the local classical history. They do not construct A2 readers for arbitrary quantum systems or establish R1 at a finer hidden granularity.

At any fixed $T>0$ let each side output the sign of its own endpoint. At $r=1$ the outputs agree for $xy=0$ and disagree for $xy=1$, with fair marginals and no discarded runs. The correlators are $(1,1,1,-1)$, giving CHSH 4. At $r=0$ the paths are independent and the same test gives CHSH 0. For intermediate $r$ the two endpoint signs disagree exactly when the two projection directions give opposite signs on an isotropic planar Gaussian. The disagreement wedges occupy a fraction $\arccos(sr)/\pi$ of the angle, so the CHSH score is $8\arcsin(r)/\pi$. At $r=\sqrt{3}/2$ the covariance is strictly positive definite and the score is $8/3$. The witness exceeds $2\sqrt{2}$ for $r>\sin(\pi\sqrt{2}/4)$, including nondegenerate cases. This threshold is for this readout.

The result isolates joint noise as a locality assumption. Continuity, passive readability, and setting-independent local path laws allow the correlation to sit in the joint quadratic covariation, $[A,B]_t=sr t$. A quantum-local realization with entanglement shared before the settings are chosen would give a quantum binary Bell behavior under the same endpoint test, and therefore obey the Tsirelson bound. The example leaves open a continuous quantum selector with endogenous records, quantum interventions, or spacetime-local dynamics.

## 2. Prior work

- Ketterer, Laversanne-Finot and Aolita already establish supraquantum Gaussian no-signalling behaviors with continuous outputs. The step used here is to specify consistent Brownian path laws and passive history reads for the repository's continuum question. Priority for that path formulation has not been established. [Physical Review A 97, 012133 (2018)](https://doi.org/10.1103/PhysRevA.97.012133).
- Continuous quantum filtering supplies a genuine output-nondemolition framework. That framework makes structural assumptions about the observation algebra and system dynamics beyond the classical path-law assumptions tested here. [Bouten, van Handel and James, An Introduction to Quantum Filtering](https://arxiv.org/abs/math/0601741).
- The repository's flagged jump construction addresses complete two-way no-signalling for a finite-dimensional quantum channel. This note uses classical diffusions and does not extend the full quantum-channel proposition.

## 3. Open ideas

Test whether a quantum-local dilation assumption on the infinitesimal record instrument rules out setting-dependent cross variation before any endpoint binning. A formulation should specify which settings and instruments may change in time and what local interventions can access.
