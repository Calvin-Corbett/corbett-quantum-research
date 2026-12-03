# Action and accuracy for one-pass quantum selector readout

At total action $K\sqrt n$ on $n$ equally weighted sequential velocity bins, the one-pass full marked readout error is of order $K^{-2}$ for large $K$, after the large-bin-count limit. One carried excitation achieves the bound, with exact labels and no final excitation loss in the ideal bin model. The lower bound allows arbitrary coherent apparatus and randomized schedules selected before the sweep. It concerns a one-pass model in which each gate addresses only its own bin and the apparatus.

The [moving action threshold](selector-moving-action-threshold.md) gives the physical scale $\sqrt n\asymp\sqrt{L/R_L}$ and applies its lower bound even to classical trajectory feedback. The result here gives a sharper dependence on the action multiple for sequential bin gates. It also improves the physical one-pass upper construction on regular velocity windows.

## A reserve that empties at the final bin

Let the occupied input have amplitude $a_j=1/\sqrt n$ in each bin $j$, with no exterior component. The vacuum meter state is $\phi_0$ and the occupied mark-one state $\phi_1$ is orthogonal to it. Put $t_j=j/n$ and choose $0<\rho<1/2$. Prescribe the charged amplitude $s_j$ and the outgoing mark-one amplitude $b_j$ by
$$
s_j^2=\rho^2t_j(1-t_j),\qquad
b_j^2=\frac1n+s_{j-1}^2-s_j^2.
$$
The endpoints have $s_0=s_n=0$. The quantities $b_j^2$ are nonnegative and sum to one. At bin $j$, rotate the vector with components $(a_j,0,s_{j-1})$ into $(0,b_j,s_j)$ in the space of the bin with either neutral meter state and the charged slot. The two vectors have the same norm. Every other bath mode and the total vacuum are unchanged. The final marker is zero on vacuum and one on occupation, and the slot finishes empty.

The direct real plane rotation gives a local gate with generator norm equal to its angle. The angle is bounded by the sum of the angle for collecting the bin and the angle for emitting it from the slot. These are $\arctan(a_j/s_{j-1})$ and $\arctan(b_j/s_j)$, with value $\pi/2$ when the corresponding stored amplitude is zero. Since $a_j,b_j=O(n^{-1/2})$ and the Riemann sums of $[t(1-t)]^{-1/2}$ are bounded, the total action is $O(\sqrt n/\rho)$. On the other hand $|s_j^2-s_{j-1}^2|\le \rho^2/n$, so
$$
\|b-a\|_2\le\rho^2 .
$$
The full error is exactly $\sqrt{1-|\langle a,b\rangle|^2}$, since the mark is correct on both codewords, and the only channel difference is the returned pure state on the occupied branch. This error is at most $\|b-a\|_2$. Taking $\rho$ proportional to $1/K$, with a sufficiently large constant, gives $O(K^{-2})$ error within budget $K\sqrt n$.

For this particular reserve profile and direct plane rotations, the constants can be computed. Take $n$ large first at fixed $\rho$. Then the action divided by $\sqrt n$ tends to
$$
\frac1\rho\int_0^1
 \frac{\sqrt{2-\rho^2(1-2t)}}{\sqrt{t(1-t)}}\,dt.
$$
For the interior bins this follows by expanding the angle between the two vectors above. The endpoint angle bounds justify passing to the integral by trimming and then taking the trim to zero. The overlap tends to $\int_0^1\sqrt{1-\rho^2(1-2t)}\,dt$. As $\rho\downarrow0$, the normalized action is asymptotic to $\sqrt2\pi/\rho$ and the error to $\rho^2/(2\sqrt3)$. The product of the error and squared action multiple tends to $\pi^2/\sqrt3$ for this construction.

## A lower bound with randomized coherent schedules

In the equal-bin model allow an arbitrary excitation-preserving apparatus. A schedule $i$ is chosen independently of the input. Within that schedule its bin gates can use arbitrary coherent apparatus controls, with total generator action $\sum_j\theta_{ij}\le K\sqrt n$. Apparatus unitaries between gates and a final purified measurement can be included in its evolution. Future gates leave each already processed bin alone. Let $\Delta$ be the half-diamond error of the mixture relative to perfect marked readout preserving $u=\sum_j a_j|j\rangle$.

On the occupied input let $v_{ij}$ be the apparatus vector accompanying returned bin $j$ for schedule $i$, and let $\phi_i$ be the final vacuum apparatus vector. Use $\Pi_1$ for the final mark-one projection on the purified apparatus. Put $y_{ij}=\Pi_1v_{ij}$, $\xi_i=\sum_j a_j y_{ij}$ and $k_i=\|\Pi_1\phi_i\|$. The vacuum false-positive test and the occupied projector onto mark one and $u$ give
$$
\mathbb E_i k_i^2\le\Delta,\qquad
\mathbb E_i\|\xi_i\|^2\ge1-\Delta,\qquad
\mathbb E_i\sum_j\|y_{ij}-a_j\xi_i\|^2\le\Delta.
$$
For the third inequality, expand the sum as $\sum_j\|y_{ij}\|^2-\|\xi_i\|^2$ and use the unit bound on the first term.

Let $s_{i,j-1}^2$ be the excitation weight in the apparatus immediately before bin $j$. Conservation of excitation number gives
$$
s_{i,j-1}^2=\frac{j-1}{n}-\sum_{\ell<j}\|v_{i\ell}\|^2 .
$$
The later, untouched bins still have their input populations at that time, and the earlier bins retain theirs through the rest of the sweep. The final prefix population test, ignoring the mark, therefore gives $\mathbb E_i s_{i,j-1}^2\le\Delta$ for each $j$.

Only the local gate at $j$ can change its contribution from the vacuum apparatus evolution. On the part with bath excitation at bin $j$ or stored in the apparatus, the incoming vector has norm $\sqrt{a_j^2+s_{i,j-1}^2}$. Compare the local gate with the apparatus-only gate agreeing with its vacuum restriction. The two generators differ by at most twice the local norm, so Duhamel's bound, followed by neutral propagation and mark projection, gives
$$
\|y_{ij}-a_j\Pi_1\phi_i\|
 \le 2\theta_{ij}\sqrt{a_j^2+s_{i,j-1}^2}.
$$

Draw $i$ with its schedule probability and $j$ uniformly. For $\Delta\le1/128$, at least half of these pairs satisfy all of the following inequalities,
$$
\|\xi_i\|\ge3/4,\qquad k_i\le1/4,\qquad
\|y_{ij}-a_j\xi_i\|\le a_j/4,\qquad s_{i,j-1}^2\le 8\Delta .
$$
The first two bad probabilities are at most $16\Delta/7$ and $16\Delta$. The next two are at most $16\Delta$ and $1/8$, by the error estimates and Markov's inequality. The case $\Delta=0$ uses the same statements with $s_{i,j-1}=0$. On these pairs the left side of the local gate bound is at least $a_j/4$. Thus
$$
K\sqrt n\ \ge\ \mathbb E_i\sum_j\theta_{ij}
\ \ge\ \frac{\sqrt n}{16\sqrt{1/n+8\Delta}}.
$$
In particular $\Delta\ge 1/(2048 K^2)-1/(8n)$ in the small-error case. The complementary error case gives an order $K^{-2}$ lower bound directly for $K\ge1$. This lower bound permits arbitrary charged apparatus dimension and randomness chosen before the sweep. The [feedback extension](selector-feedback-one-pass-action.md) proves the same order for controls selected from intermediate measurement records under only a total pathwise budget.

## Regular velocity windows and prescribed sweep mixtures

For the [localized moving bins](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses), replace $t_j$ by the cumulative input weight fraction on the retained windows, and multiply the reserve profile by their total input weight $p$. The reserve increment across a bin has magnitude at most $\rho^2 a_j^2$. Comparable regular bin weights give the same $O(\sqrt n/\rho)$ action, and the required local gauge pulses have vanishing total localization error. The same construction works with an exterior component and arbitrary fixed neutral pointer states for vacuum and the returned occupied component. Two rotations through the slot implement the local map in that case.

It also applies to the [band-speed sweep mixture](selector-sharp-band-speed-rate.md#a-matching-mixture-of-sweep-lengths) on fixed regular windows. Add the reserve profile to the scripted squared slot amplitude, and subtract its increment from the scripted emitted bin weight. The original emitted weights on visited bins are at least $a_j^2/2$ since the core sends at least half its weight to the bath. The outer bins send at least their input weight. Thus for small $\rho$ the adjusted outputs can keep all the original neutral marker directions while changing the total occupied output vector by $O(\rho^2)$. The final charge is unchanged because the added reserve is zero at both ends. At fixed deadline ratio and fixed regular windows the scripted output amplitudes are bounded multiples of the incoming bin amplitudes, giving total action $O(\sqrt{L/R_L}/\rho)$. This yields $O(K^{-2})$ overhead relative to the regular-window instrument. The constants can depend on the windows and deadline ratio. A matching lower bound for overlapping or revisited physical detector modes remains open.

Standalone checks evaluated the reserve profile and action formula at bin counts up to 1,048,576 and verified charge conservation for 300 unequal-bin scripts.
