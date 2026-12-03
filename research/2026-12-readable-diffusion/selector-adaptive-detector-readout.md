# Adaptive paths and randomization in continuum selector readout

Classical feedback during a speed-limited readout cannot improve the best label error of a prescribed path. The full marked state has a different optimization. Even a fair choice between two prescribed mirror paths can strictly improve its error when the internal path record is discarded. These statements concern a classical trajectory with a coherent local meter, not a coherent superposition of detector positions.

## A pathwise bound from vacuum histories

Use the free bath, moving region and ballistic scaling of the [moving-detector theorem](selector-moving-detector-readout.md). The detector has the speed and time limits of the [trajectory optimization](selector-speed-limited-detector.md). Let $p_*$ be the maximum velocity weight swept by any admissible prescribed path and let $q_*=1-p_*$. Permit classical feedback from the apparatus to choose later movement and controls. At each packet age the controller may use a finite measurement tree with no bound on its depth as the age grows. The detector trajectory and residual interaction in each branch must respect the speed bound and a common subexponential total-action budget $A_L$ along every history. The feedback measurements read the apparatus. Any coupling used for those measurements is included in this action budget. A history can be prolonged to the deadline without further coupling if the apparatus stops early.

The geometric interval of ray velocities swept by any terminal history can be rounded outward to a fixed finite grid. Assign each terminal history to its rounded interval $I_i$. The grid can be chosen to add arbitrarily little velocity probability to every possible interval, since the free velocity law is nonatomic. Thus each $I_i$ has probability at most $p_*+\varepsilon$ for an arbitrarily small fixed $\varepsilon>0$.

For each class $i$, consider a comparison experiment that stops a branch if its trajectory leaves $I_i$ in ray coordinates. Histories whose eventual class is $i$ are unaffected by this stopping rule. Choose an outgoing mode $o_{i,L}$ from compact velocity windows strictly outside $I_i$, with limiting squared overlap with $u_L$ at least $q_*-2\varepsilon$. Its overlap with the detector is exponentially small at every location on the retained branches, by the [moving-region propagation bound](selector-moving-detector-readout.md#velocities-missed-throughout-the-trajectory). The errors are uniform over those branches. In the interaction picture compress each retained detector generator to leave this mode alone. The resulting comparison protocol has the same vacuum history statistics, and on input $o_{i,L}$ the apparatus evolves exactly as on vacuum. The orthogonal occupied component stays outside that protected mode.

For completeness, the comparison error remains small even when the number of histories grows and their coupling schedules do not agree. Purify the classical record operations and retain the outcome records in orthogonal registers. Let $\Psi_h(t),\widetilde\Psi_h(t)$ be corresponding unnormalized conditional blocks of the actual stopped process and the compressed one, both initialized with the same test input. If the uniform free overlap bound is $\eta_L$, their controlled generators differ in a coupled branch by at most $2\eta_L\|D_h(t)\|$. The derivative of the total overlap is therefore bounded in absolute value by
$$
 2\eta_L\sum_h \|D_h(t)\|\|\Psi_h(t)\|\|\widetilde\Psi_h(t)\|
 \ \le\ \eta_L\sum_h \|D_h(t)\|
       \big(\|\Psi_h(t)\|^2+\|\widetilde\Psi_h(t)\|^2\big).
$$
The common record isometries preserve this overlap at branch times. In either process the integral of the probability-weighted action is at most $A_L$, by the history-wise budget. Thus the final vector difference is at most $2\sqrt{\eta_L A_L}$. This tends to zero and bounds the probability discrepancy of every event used in the comparison. The argument requires no factor proportional to the number of classical histories.

[The action-clock comparison](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock) also gives an isometry bound of order $\eta_L A_L$ by organizing the purified tree by accumulated action.

Let $\alpha$ be the false-positive probability on vacuum and $\beta$ the missed-label probability on the occupied input. In the compressed process of class $i$, on the event of a zero mark and that class, the protected occupied component contributes its squared overlap times the vacuum probability of that same event. Contributions from the orthogonal bath sector are nonnegative, since apparatus readout cannot interfere the two bath sectors. Return to the original process and sum over the finitely many classes, then let $\varepsilon\downarrow0$. This gives the asymptotic inequality
$$
\beta\ \ge\ q_*(1-\alpha)-o(1).
$$
Together with a best prescribed path this yields the optimal equal-prior error $q_*/2$ and optimal worst-case label error $q_*/(1+q_*)$. For the latter, an undecided outcome is randomized toward mark one with probability $q_*/(1+q_*)$. With prior probabilities $\pi_0,\pi_1$ the optimal Bayes error is $\min\{\pi_0,\pi_1q_*\}$. These optima concern the label alone.

## A strict improvement for the full marked state

Take the site-origin lattice packet, maximum group speed $V=2|g|$, detector speed cap $2V$, and observation duration of one packet age. A straight path in either direction sweeps the whole corresponding half of the velocity band. No prescribed path captures more than half the mass in this case. To check this on the [reachable frontier](selector-speed-limited-detector.md#reachable-velocity-intervals), use normalized endpoint lengths $x\le y$, with both at most $1/2$. The larger length drops at rate $2/[2(1-x)^2]\ge1$ as the smaller grows. The arcsine velocity density is increasing on the positive half of its band, so the weight gained at the shorter endpoint cannot exceed the weight lost at the longer endpoint. Thus $q_*=1/2$.

For a single prescribed path the full marked-state half-diamond error is at least $\mathcal F(1/2)$ by the static reduction and monotonicity. Here is a short certificate that places it above $0.58$. At exterior weight $1/2$, use the input with equal vacuum and occupied weights and orthogonal reference states. In the [static reduction](selector-ballistic-instrument.md#the-exact-static-optimization), write $a$ and $b$ for the one-mark probabilities on local vacuum and local occupation and $d$ for the real surviving one-mark coherence. Then $0\le a,b\le1$, $d^2\le ab$, and the zero-mark coherence can be set to zero. In the Choi block order $(V\otimes0,I\otimes1,O\otimes1)$, test the negative portions of the two difference blocks with the normalized vectors proportional to
$$
z_0=(1,0,-1/\sqrt2),\qquad z_1=(-1/2,1/\sqrt2,1).
$$
The sum of their negative expectations on the equal-weight reference output is
$$
\frac{\sqrt2}{7}+\frac{13}{28}
 +\left(\frac{\sqrt2}{7}-\frac{11}{84}\right)a
 -\frac{b}{14}-\frac{\sqrt2-1}{7}\,d .
$$
The half trace norm is at least this quantity. Using $b\le1$ and $d\le\sqrt a$, then completing the square in $\sqrt a$, gives the exact lower bound
$$
\mathcal F(1/2)\ \ge\ \frac{2017}{4676}+
                  \frac{125\sqrt2}{1169}
 \ >\ 0.58.
$$

Instead choose either straight path with equal probability and discard that choice from the delivered output. On each path, use the coherent swept-mode operation with one-mark parameters $a=1/4$, $b=1$, $d=1/2$ and zero-mark coherence zero. The two paths access the orthogonal positive- and negative-velocity components of equal weight. The local pulse construction converges to the controlled-meter map on each such component. One way to see this is that the bin projectors within each half-band are orthogonal and their combined overlap approaches the whole half-band weight, so their projection of the occupied codeword converges in norm to that half-band component.

Let $e_0$ be the vacuum Choi vector and use symmetric and antisymmetric combinations $r,\sigma$ of the two occupied Choi vectors. In $(e_0,r,\sigma)$ the difference Choi matrices after averaging paths split into one symmetric two-dimensional block and one scalar block. The symmetric blocks are
$$
D_0=\begin{pmatrix}-1/4&3/8\\3/8&3/16\end{pmatrix},
\qquad
D_1=\begin{pmatrix}1/4&3/8\\3/8&-7/16\end{pmatrix},
$$
and the scalar blocks are $3/16$ and $1/16$, respectively. The [diamond SDP dual](https://arxiv.org/abs/1207.5726) can be certified using symmetric matrices
$$
Y_0=\begin{pmatrix}0.55&0.02\\0.02&0.35\end{pmatrix},
\qquad
Y_1=\begin{pmatrix}0.55&-0.13\\-0.13&0.52\end{pmatrix},
$$
with antisymmetric entries $3/16$ and $1/16$. The displayed decimals are exact rationals. Each $Y_j\pm D_j$ is positive on the symmetric block by its leading minors, and the scalar inequalities hold. The two input diagonal sums after tracing the output are $1.10$ and $1.12$. The resulting half-diamond upper bound is therefore $0.56$.

The fair mixture is thus strictly better for the full marked output than **every single prescribed trajectory** in this example. This improvement uses classical randomization before the first coupling. The label bound above also covers feedback from intermediate records. The [full adaptive optimum](selector-adaptive-instrument-optimum.md) is attained by a fair mirror mixture with a zero-mark phase correction.

The lower witness and upper dual were checked symbolically. A numerical SDP gives about $0.597392$ for the best single prescribed path and $0.546327$ for the symmetric two-path mixture with local zero-mark coherence set to zero, consistent with the exact separation.
