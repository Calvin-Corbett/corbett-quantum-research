# Does the outcome become actual before the detector reports a click?

An amplifier can start growing a signal, fall back to ready, and try again. Take the first such microscopic transfer as a candidate for when the outcome becomes actual. Compare it with a law that selects the outcome only when an attempt reaches the reporting threshold. **These two laws can have identical detector histories, click times and reported Born probabilities, yet predict different source coherence on runs that report nothing.** The difference can be tested with an untouched reference, including on runs that have returned to the ready configuration.

## 1. Two explicit triggers in the same amplifier

Let $j=0,1$ denote two fixed measured sectors with projectors $P_j$. Use one ready detector state $|r\rangle$ and active states $|j,n\rangle$, $1\le n\le N$, where $n$ is an amplifier activity variable such as the occupation of a controlled gain ladder. Take $|j,0\rangle=|r\rangle$. A seed moves $0\to1$ at total rate $\gamma$. At $1\le n<N$, the rates are $a$ to $n+1$ and $b$ to $n-1$. A return to $0$ makes the detector ready to try again. Reaching $N$ stops the run and makes the public label $j$ available. A powered amplifier can supply the energy for the gain ladder. The fixed rates are a model of gain and loss, with the underlying energy source and bath held fixed in the comparison. Stochastic avalanches and threshold detectors motivate the model. [McIntyre, avalanche initiation](https://doi.org/10.1109/T-ED.1973.17715). [Opremcak et al., threshold readout with a Josephson photomultiplier](https://doi.org/10.1103/PhysRevX.11.011027).

Define $A_{j;k\leftarrow n}=P_j\otimes|j,k\rangle\langle j,n|$. With free phases removed, use a channel-preserving gain or loss jump $\sqrt{q_{nk}}\sum_j A_{j;k\leftarrow n}$ for transitions inside the unreported ladder, including failed returns. Such a jump changes the activity without giving the environment the value of $j$. The threshold transition always has separate label-resolving jump operators $\sqrt a\,A_{j;N\leftarrow N-1}$. For the seed, use the three operators

$$
L_{\rm blind}=\sqrt{\eta\gamma}\sum_j A_{j;1\leftarrow0},\qquad
L_j=\sqrt{(1-\eta)\gamma}\,A_{j;1\leftarrow0},\quad 0\le\eta\le1.
$$

A label-resolving seed selects one system sector immediately. A channel-preserving seed leaves the branch amplitudes coherent with the corresponding detector modes. The model assumes that these jumps occur as physical events. In particular the event that makes a source label actual is either a label-resolving seed or the final threshold jump. The early law is $\eta=0$. The late law is $\eta=1$. An intermediate $\eta$ can specify how often a seed itself selects a branch. The same nonselective channel can arise from ordinary coupling of the seed to nonorthogonal environment records.

The effects for each coarse activity transition are the same in all models. In particular the ready-to-active rate is $\gamma$ on the entire ready subspace. If the branches have identical gain dynamics, conditioning only on the activity and discarding the label gives the same classical process $n(t)$. The conditional label probabilities at the first resolving event and the eventual public label are the initial Born weights. One way to verify the public result is to propagate each sector's diagonal weight separately. It gets exactly the same first-passage factor in both branches, regardless of how much off-diagonal coherence survives. The first public report time $T_N$ therefore has the same complete distribution, including its joint distribution with the reported label, for every $\eta$.

## 2. The unreported runs distinguish the models

Prepare the measured system in a Bell pair with an untouched reference. At a chosen deadline $t$, project the detector only onto reported versus unreported sectors. On the unreported group, coherently decode the activity by a controlled unitary $|j\rangle|j,n\rangle\mapsto|j\rangle|n\rangle$ on the active subspace, and discard the decoded activity. This operation is possible on the stated orthogonal encoding and preserves the reference. It prevents mere entanglement with a still-controllable internal amplifier from imitating a source projection.

Let $S_N(t)=\Pr(T_N>t)$, and count $K_t$ launches from $0$ by $t$ in a coarse trajectory. In the Bell off-diagonal, every launch contributes a factor $\eta$. Internal gain and returns preserve it, while a public threshold jump removes it from the unreported group. Consequently

$$
C_\eta(t)=\mathbb E\!\left[\eta^{K_t}\mathbf1_{\{T_N>t\}}\right],\qquad
F_{\rm unreported}(t)=\frac12\left(1+\frac{C_\eta(t)}{S_N(t)}\right).
\tag{1}
$$

The calculation averages all seed histories in the unreported group using only the final detector and reference readouts. In the model where a fraction $1-\eta$ of the seeds is an actual label-resolving event, $C_\eta(t)$ also equals the survival probability to the first actual source selection. For the early law $C_0=e^{-\gamma t}$ because only a run with zero seeds can retain the Bell coherence. For the late law $C_1=S_N$. Thus the same reported records can conceal an irreversible loss in one law and exact recoverability in the other.

For an exact finite model use the row generator $Q$ on $0,\ldots,N-1$, treating transition to $N$ as lost probability. The coherent generator $Q_\eta$ is obtained by multiplying just the $(0,1)$ entry by $\eta$, leaving its diagonal entry unchanged. Then $S_N=e_0^\mathsf T e^{Qt}\mathbf1$ and $C_\eta=e_0^\mathsf T e^{Q_\eta t}\mathbf1$. The weighting of a jump by a counting factor is the standard tilted-generator method. [Garrahan and Lesanovsky, counting quantum jumps](https://doi.org/10.1103/PhysRevLett.104.160601).

A simpler experiment restricts to the runs where the detector is in $r$ at the deadline. The ready state is shared, so the coherent decoding step is unnecessary. Replace $\mathbf1$ in the two generator formulas by $e_0$. Use the resulting correct normalization for the Bell readout. This restriction counts failed excursions that returned to ready and extends the [blank-pointer comparison](resonant-first-click-record-retention.md) to a gain threshold and repeated attempts.

For an illustrative symmetric ladder with $N=10$, $a=b=100\gamma$ and $t=2/\gamma$, $S_N=0.83649$. The predicted Bell fidelities on unreported runs are $0.58089$, $0.70382$, and $1$ for $\eta=0,1/2,1$, respectively. All three models give the same public record distribution. These are finite model predictions.

## 3. When the public clock is slow, the microscopic choices can be frequent

A launch at $n=1$ has probability $u$ to reach $N$ before returning to zero, given by

$$
u=\frac{1-b/a}{1-(b/a)^N}\quad(a\ne b),\qquad u=\frac{1}{N}\quad(a=b).
$$

This follows from the two-boundary first-step difference equation for the walk. Let $D$ be the time from launch to reaching either boundary. Independent repeated attempts give $\mathbb E T_N=(\gamma^{-1}+\mathbb ED)/u$. The publicly calibrated mean delay can therefore be much longer than the mean time to the first seed.

If the gain and loss rates tend to infinity with their ratio held fixed, each excursion duration tends to zero at fixed $N$ and $\gamma$. The launches then form the rate-$\gamma$ Poisson process, thinned independently into successful and failed attempts. This limit follows by coupling the finite-speed process to the same sequence of ready waiting times and attempt outcomes, and letting the summed durations through the first successful attempt vanish. At fixed deadline the limiting expressions are

$$
S_N(t)=e^{-\gamma u t},\qquad
\frac{C_\eta(t)}{S_N(t)}=e^{-\gamma(1-u)(1-\eta)t}.
$$

The early irreversible rate can remain large while public reports remain rare. This explicitly separates the proposed source-selection time from the calibrated first reported click, even if the ordinary output wait is exactly exponential in the ideal limit. At finite gain use the generator in section 2.

## 4. What a comparison can establish

Use an engineered gain ladder or circuit with a branch-blind and a branch-resolving seed output. On definite path inputs, verify the rate into gain, the rate of resets, and the threshold statistics. Then interleave protected-reference trials with the same physical setting. Independently calibrate any path information carried out by the seed or lost during a failed excursion. For example, a controlled seed can leave two ordinary environment states with overlap $\eta_{\rm env}$. Its seed coherence multiplier is that overlap, after correcting its phase. An independent candidate source projection with probability $q$ per seed would then multiply it by $1-q$. For a fixed calibrated generator, $C_\eta(t)$ increases strictly with $\eta$ whenever a launched but unreported path has positive probability. The reference result can be inverted to constrain $q$ under those assumptions. If the apparent seed loss only comes from an ordinary environment record, an inaccessible bath can reproduce (1) exactly. An experiment seeking an intrinsic early event would need control of that record or an independent bound on its effect. Catching a jump before completion has been demonstrated in monitored circuit dynamics. The specific matched-output comparison here remains an experimental proposal. [Minev et al., coherent reversal before a reported jump](https://doi.org/10.1038/s41586-019-1287-z).

**Checks.** Direct reference–source–detector Lindblad calculations for 26 seeded finite gain models reproduced the unreported probability, the source coherence and the public label probabilities to $4.5\times10^{-16}$. Independent backward equation solves in 100 rate and threshold cases matched the excursion probability and the scaled mean report time to $3.1\times10^{-10}$ or better. The displayed example uses exact finite matrix exponentiation.
