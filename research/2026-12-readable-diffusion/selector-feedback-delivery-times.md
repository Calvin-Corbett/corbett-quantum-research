# Feedback can deliver some exact selector outputs earlier

A detector can check a carried excitation during its outward sweep and choose its release path from the outcome. This strictly reduces the mean delivery time on the occupied input, compared with releasing the whole packet on the final return sweep. Vacuum completes on the first outward sweep. The worst-case deadline remains the prescribed return deadline in the construction below.

Use the [physical moving detector](selector-physical-sweep-action-accuracy.md) on a regular positive ray band $[x,y]\subset(0,1)$, with velocity measured in units of the speed cap $b$. The entire occupied packet is in this band, with velocity probability law $\mu$. Assume the band has comparable regular velocity bin weights, with probability density bounded above and below there. The target marks vacuum and occupation and returns the original bath codeword. At delivery the bath is on the corresponding free orbit, and all branches can be freely propagated to a common final time for comparison. Write $T=1+t/L$ for the normalized delivery time. The permitted lag is the band width $y-x$. With a smaller lag the late return construction here would require changes.

## A protected tail forbids delivery before the far edge

Let $T<T_{\rm f}=1/(1-y)$. On any history delivering by $T$, the ray is bounded above by $1-1/T<y$. Choose a normalized tail mode $o$ with fixed squared overlap $p_o>0$ in the inaccessible part of the occupied packet, separated from all such rays. Stop the comparison at $T$, retaining the completion and mark records. The [protected-mode comparison](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories) makes the early instrument act on that mode as on vacuum up to vanishing error, under the usual subexponential action bound.

For an early mark-zero event the protected component gives occupied false-negative probability at least $p_o$ times the vacuum probability of that event, up to vanishing error. The vacuum probability of any mark-one event is also at most the full half-diamond error $\Delta$. Thus the probability of vacuum delivery by $T$ tends to zero if $\Delta$ tends to zero.

For the occupied input let $E$ be the early mark-one event, and let $\rho_E$ be its returned, unnormalized bath state after free propagation to the common horizon. Its population on $o$ is at most $p_o\Delta+o(1)$, since that population in the comparison is $p_o$ times the vacuum probability of $E$. The complete mark-one output has leakage outside the correct occupied packet $u$ at most $\Delta$, and the early substate has at most that much leakage. In a purification of $\rho_E$, the component along $u$ has squared norm at least $\operatorname{tr}\rho_E-\Delta$, and its orthogonal component has norm at most $\sqrt\Delta$. Projecting onto $o$ gives
$$
\left(\sqrt{p_o}\sqrt{(\operatorname{tr}\rho_E-\Delta)_+}-\sqrt\Delta\right)_+^2
 \ \le\ p_o\Delta+o(1).
$$
Hence the occupied probability of early mark one tends to zero as well. Early mark zero is already an error on occupation. This lower bound holds with trajectory feedback and permits the completion time to depend on the input. It makes $T_{\rm f}$ the earliest limiting delivery time for either correct label.

## Check the charge and then release in the faster direction

On the outward path at physical speed $b$, collect the bin amplitudes in a single charged slot. Divide an initial part of the band into a finite set of chunks and check slot occupation at the end of each chunk. On a failure record the slot is empty and only the remaining uncaptured part of the occupied packet survives. On a success record the excitation is wholly in the slot. The unnormalized probability of occupied success in a given chunk is exactly its input weight. Future bins can be refilled from the stored excitation.

If a check succeeds at ray $q$, return to $x$ and then sweep outward again, emitting the full known packet from the slot. For any record with no early success, continue to $y$ and capture all remaining amplitude. At $y$, a vacuum record can finish with mark zero, and a positive charge record releases the full packet on the backward pass to $x$. Release is the inverse of the [coherent capture rotations](selector-moving-action-threshold.md#coherent-capture-at-the-threshold-scale), using the desired output bin amplitudes in the order in which they are encountered.

Each successful record returns the same occupied state with mark one. Vacuum records carry mark zero. Thus recording the successful chunk or the delivery time preserves the target channel, including its reference behavior. In the physical model the same operations act on the localized moving modes at their first and second encounter times. Taking the age large and then shrinking the fixed bin cutoff margins gives the stated exact limiting instrument. Each finite partition uses square-root action. Guard margins and any fixed additional observation slack can be sent to zero in the limiting timing formulas.

The [ray travel factors](selector-speed-limited-detector.md#reachable-velocity-intervals) give the following completion times:
$$
T_{\rm f}=\frac1{1-y},\qquad
T_{\rm late}=\frac{1+y}{(1-y)(1+x)},\qquad
T_{\rm e}(q)=\frac{(1+q)(1-x)}{(1-q)(1+x)(1-y)} .
$$
Here $T_{\rm f}$ is the vacuum delivery, $T_{\rm late}$ the final reverse release, and $T_{\rm e}(q)$ the early return to $x$ followed by an outward release. On a charge-success record the packet must be emitted over the whole band. Among the two endpoint orders starting at $q$, the earliest times are $T_{\rm e}(q)$ and $T_{\rm late}$. The early return helps precisely for
$$
q<q_*=\frac{x+y}{2+y-x}.
$$
Since $x<q_*<y$, checks strictly below $q_*$ save positive mean time on occupied runs. A terminal late release is still needed on some records. The worst completion time of this protocol is $T_{\rm late}$, which equals the [prescribed exact return deadline](selector-prescribed-return-deadline.md) at lag $y-x$.

For example, for uniform velocity weight on $[0.1,0.7]$, the normalized vacuum delivery time is $3.333333$ and the final reverse release ends at $5.151515$. Sixteen equal early chunks between $x$ and $q_*$ give mean occupied delivery time $4.829149$. For any prior giving positive probability to occupation, this reduces mean delivery time even compared with a final-return protocol that already lets vacuum finish at $T_{\rm f}$.

## Mean time versus the number of checks

Within this architecture, a chunk's earliest charge decision is at its last ray. Since $T_{\rm e}$ is increasing, arbitrarily fine early checks approach the occupied mean
$$
\int_{[x,q_*]} T_{\rm e}(q)\,d\mu(q)
  +\mu((q_*,y])T_{\rm late}.
$$
Each finite partition has a physical square-root-action realization. The formula is an infimum in this capture-check-release architecture, allowing arbitrarily many fixed chunks before the large-age limit. For the example above it gives $4.809372$.

The action and the mean approximation can also be compared within the architecture. For a chunk with $n_j$ comparable input bins, gathering all its weight into an initially empty slot by one-bin rotations costs order $\sqrt{n_j}$. The lower bound for these gather operations follows from the angle $\arctan(a/s)$ between a bin with incoming amplitude $a$ plus stored amplitude $s$, and the desired output wholly in the slot. The failure history resets the slot at each check and therefore pays the sum of the gathering costs. Final release costs order $\sqrt n$, where $n\asymp L/R_L$. With $M$ equal early chunks, total action is $O(\sqrt{Mn})$, while the mean excess over the integral is $O(1/M)$. One may therefore achieve an $O(K^{-2})$ mean excess with action $K\sqrt n$ for large $K$.

Conversely the mean excess on an early chunk of width $\ell_j$ is bounded below by a constant times $\ell_j^2$, because the velocity density and $T_{\rm e}'$ are bounded below. An omitted part of $[x,q_*]$ incurs a late-delivery penalty of at least the same order in its width. If the gathering budget is $K\sqrt n$, then $\sum_j\sqrt{\ell_j}=O(K)$, including the omitted tail as an extra interval. Hölder's inequality gives $(\sum_j\ell_j)^3\le(\sum_j\sqrt{\ell_j})^2\sum_j\ell_j^2$. Thus the mean excess is of order at least $K^{-2}$ for this capture architecture in the large-age limit. The worst-case deadline for unrestricted trajectory feedback and the globally optimal occupied mean time remain open.

Standalone checks on 160 exact bin protocols reproduced the chunk probabilities and the returned packet. The timing example and convergence with the number of checks were evaluated independently.
