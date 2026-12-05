# The return distance needed for a fixed-action quantum readout

A finite-radius moving detector needs a backward excursion in its velocity-ray coordinate to remove the inverse-square action penalty. At total coupling action $K\sqrt{L/R_L}$, the sum of the full readout error and the largest permitted backward excursion has order at least $K^{-2}$. The lower bound covers classical feedback. On a regular band a sequence of capture-and-release loops attains vanishing error with excursions of that order when the deadline allows the return travel.

Use the [finite-radius detector model](selector-physical-sweep-action-accuracy.md), with packet age $L$, detector radius $R_L=L^\alpha$ for $1/2<\alpha<1$, observation duration $\gamma L$, and speed cap $b>0$. Write $v_h(t)=x_h(t)/(b(L+t))$ for the dimensionless ray and $M_h(t)$ for its running maximum on a history. Assume
$$
M_h(t)-v_h(t)\le d_L
$$
on every history. The target is the band projection instrument from the physical sweep bound. Let $\Delta_L$ be the full half-diamond error. The detector starts below a fixed regular tested interval in the interior of that band, where the input has positive weight and bounded velocity density in a neighborhood.

For every fixed $K\ge1$ under the history-wise action cap $K\sqrt{L/R_L}$, the result is
$$
\liminf_{L\to\infty}(\Delta_L+d_L)\ \ge\ c/K^2
$$
with a constant that depends on the packet, band and fixed geometric parameters. The dimensionless ray is normalized by $b$. This includes the case in which a fixed amount of backward travel is available.

## Count contact action during a longer lifetime

Use the regular velocity cells and packet trimming from the physical sweep bound, with dimensionless cell width $h\asymp R_L/(bL)$. Compress the generator at each time to leave all retained modes outside a fixed padded range around the current ray $v_h(t)$ as spectators. This range is defined by the current ray even during a backward excursion. The off-cell estimate and history-wise action comparison give a vanishing error at fixed $K$ and trimming tolerance. In the compressed model at most a fixed number $W$ of cells can be contacted at once.

For a tested cell, its lifetime starts when the running maximum first reaches a padded threshold just below the cell. It ends when the running maximum passes the cell by $d_L$ plus the padding, or at the observation deadline. A history that never reaches the entry threshold has no contact. Through the lifetime, only cells in a band of width $O(d_L+h)$ around the tested cell can be contacted. Below that band the previously visited modes are already finalized at the entry checkpoint. Above it the modes are untouched there. The prefix population test of the target and excitation conservation bound the occupied squared norm in that interacting band and the charged apparatus at the checkpoint by $C(d_L+h)+\Delta$. Here $\Delta$ refers to the compressed-model error. For histories skipping the lifetime use the terminal checkpoint, at which the high band is still untouched. The bound is uniform for small $d_L$ because the tested interval has a regular neighborhood. Larger $d_L$ already gives the claimed inequality.

For this lifetime count only the action at times when the cell is in the fixed contact range. Stop at a cumulative contact-action threshold $\theta$ and compare with a model that leaves the tested cell as a spectator. On times outside the contact range the two generators are already identical. Thus the capped isometry comparison costs at most $2\theta$ even if a lifetime contains many separate visits or long intervals of common evolution. One way to apply the [action-clock comparison](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock) here is to remove the common evolution on each tree edge in an interaction picture before changing clocks. The residual generator is bounded by twice the original action density on contact times and vanishes elsewhere. The edge-end isometry is changed by the same unitary in both circuits.

Let $Q_j$ keep the final records with contact action below $\theta$ for cell $j$. With the packet amplitude $a_j$, the returned mark-one apparatus vector $y_j$ and the vacuum apparatus state $\phi$ as in the physical sweep proof, the local bound is
$$
\|Q_j(y_j-a_j\Pi_1\phi)\|
 \le 2\theta\sqrt{\Delta+C(d_L+h)} .
$$
The sum of the contact actions for all tested cells is at most $W K\sqrt{L/R_L}$ on any history. This count stays bounded by the same multiple even when the lifetimes overlap widely. Since each tested cell has weight at most $C h$, a cutoff $\theta=C'K\sqrt h$ with sufficiently large $C'$ discards at most half the tested weight in the target-vector estimate. The [mark-one fidelity estimate](selector-physical-sweep-action-accuracy.md#the-lower-bound-uses-a-regular-interior-part-of-the-target-band) then gives a fixed positive lower norm for the low-action amplitudes if $\Delta$ is small. The direct sum of the local upper bounds is at most $C K\sqrt{\Delta+d_L+h}$. It follows that $\Delta+d_L+h\ge c/K^2$.

The constants depend on the fixed regular tested interval, so they survive shrinking the trimming tolerance after the age limit. The comparison applies to arbitrary classical choices of control and return within the pathwise action and lag caps.

## Short capture-and-release loops suffice

Take a positive regular band $[bx,by]$ with $0\le x<y<1$ that admits comparable moving-bin weights as in the [physical upper bound](selector-physical-sweep-action-accuracy.md#matching-upper-bound-for-comparable-regular-bin-weights). Partition $[x,y]$ into $M$ intervals of width at most $d$. In each interval, move forward to capture its entire occupied component into one slot. Rotate the neutral marker conditional on that slot being charged. Reverse through the interval to release the original amplitudes and empty the slot. Then traverse the interval once more without coupling to proceed to the next one. The last inactive traversal may be skipped.

Every interval is restored exactly in the ideal bin circuit. The marker state for all returned occupied components is the same, so coherence between intervals is preserved. The exterior component has the vacuum marker. For $n_\ell$ retained bins in interval $\ell$, capture and release cost $O(\sqrt{n_\ell})$, with $O(1)$ extra action for the marker rotation. Thus the total action at fixed partition is
$$
O\!\left(\sqrt{M L/R_L}+M\right)
 =O\!\left(\sqrt{L/R_L}/\sqrt d+1/d\right)
$$
for a partition with $M=O(1/d)$. Choose $d$ a sufficiently large constant times $K^{-2}$ for large fixed $K$, and then take the age large. This gives vanishing readout error within the budget and the required return distance scale. Cells intersecting the finitely many turn boundaries can be discarded at vanishing weight. The remaining local pulses use the [moving-mode localization](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses).

The [ray-coordinate path formula](selector-speed-limited-detector.md#reachable-velocity-intervals) gives a simple sufficient deadline. In normalized age $T=1+t/L$, a forward leg from $p$ to $q$ at physical speed $b$ multiplies $T$ by $F=(1-p)/(1-q)$. The return at speed $-b$ multiplies it by $G=(1+q)/(1+p)$. Counting the final forward leg of each interval, the product of $F^2G$ telescopes. Including the initial trip from the origin to $x$, the itinerary finishes by
$$
\Gamma_{\rm loop}=\frac{(1-x)(1+y)}{(1-y)^2(1+x)} .
$$
A deadline with strict slack over this value suffices for the physical pulse implementation. If the final interval has width $d_{\rm last}$ and the last forward leg is skipped, the geometric deadline for this itinerary is $\Gamma_{\rm loop}(1-y)/(1-y+d_{\rm last})$.

## A deadline constraint for a fixed prescribed path

For a prescribed scaled ray with finitely many monotone pieces, suppose the band has positive regular weight in every open subinterval. Vanishing error at fixed $K$ requires a downward crossing of almost every ray in $[x,y]$. If there is an open subinterval without any downward crossing, cells strictly inside it can be tested as a one-pass band. Each such cell is finalized once the ray has passed its upper guard. Earlier cells below its lower guard remain retired, because touching them later would cross a ray in that subinterval downward. The lifetime proof then uses only $O(h)$ of initial buffer weight on these cells and yields a positive inverse-square lower bound. A finite union of downward crossing intervals that omits positive measure in the band has such an open gap.

In log age $u=\log T$, the ray obeys $-1-v\le dv/du\le1-v$. An upward crossing of a velocity element $dv$ costs at least $dv/(1-v)$ and a downward crossing at least $dv/(1+v)$. The trajectory also needs the initial trip from the origin to $x$. With a return bound $d\le y-x$, the final ray is at least $y-d$ once it has reached $y$. Hence almost every band ray must be crossed downward once and upward once, with a second upward crossing below $y-d$. Integrating these costs requires
$$
\Gamma\ \ge\ \Gamma_{\rm loop}\frac{1-y}{1-y+d}.
$$
Equal-width local loops finishing on their final release attain the same geometric expression when their last width equals $d$. [The prescribed deadline extension](selector-prescribed-return-deadline.md) proves a quantitative gap below the same threshold for age-dependent paths with arbitrarily many turns. The return-distance lower bound above also permits history-dependent trajectories.

Standalone checks verified the contact-action count along 400 bounded-lag trajectories and verified the loop deadline for 150 partitions, with and without the final inactive traversal.
