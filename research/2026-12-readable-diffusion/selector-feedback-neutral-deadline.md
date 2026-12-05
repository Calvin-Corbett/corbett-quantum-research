# The neutral-meter deadline with record-conditioned motion

A neutral detector can steer in response to its meter without improving the peak-versus-deadline threshold for vanishing full quantum readout error in the continuum ray model. The threshold is the same as for a prescribed monotone sweep. The obstruction is that near-perfect return of the occupied wavepacket makes the hidden trajectory record nearly independent of which velocity was occupied. The proof uses this constraint to assign a common exposure budget to all velocities, even though the controller follows different paths.

## Statement

Use the position-diagonal, neutral detector of the [peak threshold](selector-traveling-potential-threshold.md) in its independent-ray limit. Let $I$ be a compact interval or finite union of intervals in $(0,b)$, let $v_+=\sup I$, and take $d\mu=f(v)\,dv$ with $f\ge f_*>0$ on $I$. The detector starts at ray zero, its physical speed is bounded by $b$, and the deadline in log age is $T=\log\Gamma$. Its classical trajectory may depend on a finite tree of intermediate apparatus records. There is no uniform limit on the depth or the number of histories in a sequence of protocols. The speed and deadline constraints apply along every history. Apparatus measurements and classical control act on the meter and its records. The interaction preserves each occupied ray and the vacuum sector.

Along a history $h$, the contact density $\ell_h(v)$ is the sum of the inverse transverse speeds at crossings of ray $v$. On every segment of a tree edge, the integrated norm of the difference between the vacuum and ray-$v$ generators is bounded by $g$ times the contact with $v$ on that segment, where $g=4\kappa$ for balanced control and $g=2\kappa$ for a stationary vacuum generator. Use the available angular contact as the resource clock, including any unused contact. A limiting encounter represented as a pulse can be split on that clock. At almost every ray the [crossing-density identities](selector-neutral-sweep-optimization.md#contact-time-is-a-local-cost-in-velocity) give
$$
\int_0^b\ell_h(v)\,dv\le T,\qquad
\ell_h(v)\ge \ell_0(v)=\frac1{b-v}\quad(0<v<Z_h),
$$
where $Z_h$ is the largest ray reached by the history. A ray above $Z_h$ has the vacuum meter evolution along that history. The assumptions hold with arbitrarily many transverse segments across a sequence of finite trees. A dwell at a single ray can be omitted for a velocity density.

For $g>0$, put
$$
T_*(g)=\int_0^{v_+}
 \max\left\{\frac1{b-v},\frac{\pi}{2g}\mathbf 1_I(v)\right\}\,dv.
$$
If the full half-diamond error can tend to zero at fixed $g$ and $T$, then $T\ge T_*(g)$. For $T>T_*(g)$ the [calibrated prescribed sweep](selector-neutral-sweep-optimization.md#a-monotone-schedule-and-exact-ray-calibration) gives vanishing error. Thus $T_*(g)$ is the sharp infimum with classical feedback in the ray model. The statement concerns the full marked channel, including the returned occupied packet. The lower bound applies to physical feedback models whenever their ray approximation holds uniformly on the input code. A uniform approximation for arbitrary growing microscopic control trees is a separate question.

## Angular contact with a stopped record tree

Fix $v$. Purify the apparatus operations, keeping every classical branch in a separate record sector. On a history prefix let $x,y$ be the unnormalized meter vectors on vacuum and ray $v$, and set
$$
p=\|x\|^2,\quad q=\|y\|^2,\quad w=\sqrt{pq},\quad
F(x,y)=w\arcsin\frac{|\langle x,y\rangle|}{w}.
$$
Take $F=0$ when $w=0$. At the root $F=c=\pi/2$. At a common record split let $w_i$ and $s_i$ be the child geometric weights and complex overlaps. Completeness gives $\sum_i s_i=\langle x,y\rangle$ and $\sum_i w_i\le w$. Jensen's inequality and the triangle inequality give
$$
\sum_i w_i\arcsin\frac{|s_i|}{w_i}
 \ge w\arcsin\frac{|\langle x,y\rangle|}{w}.
$$
In detail, add the missing weight $w-\sum_iw_i$ at argument zero before applying Jensen to the convex increasing arcsine. Thus a record split cannot decrease the summed potential. On a Hamiltonian edge $p,q$ are constant. In the vacuum interaction frame the projective angle of the two normalized meter vectors changes by at most the integrated difference of the two generators. This is the pure-state angle length bound, obtained by bounding the length of the ray state's motion in the vacuum frame by the integral of the generator norm. For background on unitary distinguishability and overlaps, see [Acín](https://arxiv.org/abs/quant-ph/0102064).

Measure accumulated angular contact on each history by $\theta_h(v)=g\ell_h(v)$. Stop the comparison when its accumulated contact reaches a test cap $K>0$, while leaving the real protocol unchanged. The potential lost before the stop is bounded by the sum over edges of their angle increments times $w$. Each $w\le(p+q)/2$. Summing over the tree gives at most $\mathbb E_{(P_0+P_v)/2}\min(K,\theta_h(v))$, where $P_0,P_v$ are the original terminal-history laws including the final mark. This equality for the probability-weighted capped cost follows by summing the terminal probabilities descending from each prefix.

At an artificial stop the remaining potential is at most $c(p+q)/2$. Such prefix weights sum to the corresponding probability that $\theta_h(v)\ge K$ in the real tree. This probability is at most the mean capped cost divided by $K$. On leaves that reached the real final mark, $F\le c|\langle x,y\rangle|$ because the arcsine lies below its chord. Cauchy–Schwarz on each of the two marks bounds the sum of these absolute overlaps by
$$
B_v=\sqrt{(1-\alpha)\beta_v}+\sqrt{\alpha(1-\beta_v)},
$$
where $\alpha=P_0(\mathrm{mark}=1)$ and $\beta_v=P_v(\mathrm{mark}=0)$. Adding the decreases and residual potentials gives
$$
c(1-B_v)\le
 (1+c/K)\mathbb E_{(P_0+P_v)/2}\min(K,g\ell_h(v)).
\tag{1}
$$
This is a per-ray inequality with a constant independent of tree depth. The cap is useful because the contact density can be large on a narrow velocity set.

## A common exposure from return of the occupied packet

Represent the occupied codeword as $u(v)=1$ in $L^2(\mu)$. Let $m(v)$ be the entire terminal pure meter vector for ray $v$, with orthogonal sectors for the retained records and mark. Write $\Delta$ for the full half-diamond error. Testing the vacuum and the occupied state gives
$$
\alpha\le\Delta,\qquad
\int_I\beta_v\,d\mu\le\Delta,\qquad
\left\|\bar m\right\|^2\ge1-\Delta,\qquad
\bar m=\int_I m(v)\,d\mu(v).
$$
The last inequality is the test for returning the occupied codeword, with the mark ignored. It follows from the dilation $v\mapsto u(v)m(v)$. Averaging the squared distance between two terminal meter vectors gives
$$
\iint \|m(v)-m(w)\|^2\,d\mu(v)d\mu(w)=2(1-\|\bar m\|^2)\le2\Delta.
$$
Let $P_{\rm occ}=\int_I P_v\,d\mu(v)$ be the terminal law on the occupied wavepacket and let $d_v=\mathrm{TV}(P_v,P_{\rm occ})$. Measuring the terminal record cannot increase the trace distance between its meter inputs. The trace distance of two unit vectors is at most their Euclidean distance. Integrating and using Cauchy–Schwarz gives
$$
\int_I d_v\,d\mu\le\sqrt{2\Delta},\qquad
\int_I B_v\,d\mu\le2\sqrt{\Delta}.
$$

Use the common law $\bar P=(P_0+P_{\rm occ})/2$ and put $r(v)=\mathbb E_{\bar P}\ell_h(v)$. Replacing $P_v$ by $P_{\rm occ}$ in the capped expectation in (1) costs at most $Kd_v/2$. With $a_K=c/[g(1+c/K)]$ this gives
$$
r(v)\ge a_K-a_K B_v-\frac K{2g}d_v\quad(v\in I).
\tag{2}
$$
The geometric time constraint gives $\int_0^b r(v)\,dv\le T$.

The baseline time also survives averaging. Fix $z<v_+$ and write $p_z=\mu(I\cap(z,\infty))>0$. For histories with $Z_h<z$, all rays $v>z$ have their vacuum meter amplitudes throughout that history. On these histories the final mark-zero probability under $P_v$ equals that under $P_0$. It follows that
$$
P_0(Z_h<z)\le\Delta+\frac{\Delta}{p_z}.
$$
On the same event and all marks $P_v$ equals $P_0$ for $v>z$. By averaging $d_v$ over that tail, $P_{\rm occ}(Z_h<z)\le P_0(Z_h<z)+\sqrt{2\Delta}/p_z$. Hence for almost every $v\in(0,z)$,
$$
r(v)\ge(1-\epsilon_z)\ell_0(v),\qquad
\epsilon_z=\Delta+\frac{\Delta}{p_z}+\frac{\sqrt{2\Delta}}{2p_z}.
\tag{3}
$$

## The resulting time bound

Take the larger of (2) and (3) on the occupied intervals and (3) in the gaps. Integrate, using $f\ge f_*$ to convert the error terms from occupied weight to Lebesgue length. For every $K>0$ and $0<z<v_+$,
$$
T\ \ge\
\int_0^z\max\{\ell_0(v),a_K\mathbf 1_I(v)\}\,dv
-\epsilon_z\log\frac b{b-z}
-\frac{2a_K\sqrt{\Delta}+(K/2g)\sqrt{2\Delta}}{f_*}.
\tag{4}
$$
If a sequence attains $\Delta\to0$, take this limit at fixed $z,K$, then let $K\to\infty$ and $z\uparrow v_+$. This proves $T\ge T_*(g)$. The bound controls near-optimal sequences and permits the feedback tree to grow along them. For a positive-width last band with fixed $f_*$ and $v_+<b$, choosing $v_+-z$ proportional to $\Delta^{1/4}$ and $K$ proportional to $\Delta^{-1/4}$ gives $T\ge T_*(g)-O(\Delta^{1/4})$. Thus there is a positive error floor below threshold. The fourth power lower bound on error versus a small time shortfall need not be sharp.

Standalone checks tested the potential inequality under 2,000 random complex instrument splits. They also tested (1) and the identity between stopped prefix weights and terminal high-contact probabilities on 240 random finite feedback trees. The exact two-state control rotates through $\pi/2$ with no intermediate record and exhausts the root potential with $\pi/2$ of angular contact.

The [certified sweep program](selector-certified-sweep-allocation.md) still describes prescribed and pre-randomized paths at positive error. The present result matches those paths at the threshold for vanishing full error. Positive-error gains from classical steering, or improvements from controls that transport occupation between velocities, remain open in this model.
