# How the selector rate changes near the lattice band speed

Use the site-origin lattice packet, the speed-limited detector with a coherent excitation slot, and the [same action and feedback model](selector-sharp-band-speed-rate.md) as in the sharp band-speed result. Let $V$ be the maximum group speed and $\beta=b/V$ the detector cap in those units. Write $\Gamma=1+\gamma$, where $\gamma$ is the observation time in packet ages, and set $S=\Gamma^{-1/2}$ and $\varepsilon=\sqrt S$. Define the balanced path's endpoint deficit $s_{\rm B}$ in detector speed units by $\Gamma s_{\rm B}^2=2-s_{\rm B}$. Thus $s_{\rm B}\sim\sqrt{2}\,S$.

For $\beta>1$ put $a=1-1/\beta$, the detector-coordinate deficit at the physical velocity edge. The following orders apply uniformly near the band speed as $\Gamma$ grows.

| Speed regime | Optimal full marked readout error |
| --- | --- |
| $0.9\le\beta\le1$ | $(1-\beta)^{1/4}+\varepsilon\log\Gamma$ |
| $0<a\le S/32$ | $\varepsilon\left(1+\log\frac{S}{\max\{a,\Gamma^{-1}\}}\right)$ |
| $S/32\le a<s_{\rm B}$ | $\sqrt{s_{\rm B}-a}$ |
| $a\ge s_{\rm B}$ | Zero in the large-age limit |

An order here means upper and lower bounds within fixed positive factors for the $\limsup$ and $\liminf$, respectively, of the optimal half-diamond error as the packet age tends to infinity at the indicated $\beta,\Gamma$. At the shared boundary $a=S/32$ the orders agree within constants. The result keeps the bath output and arbitrary references, with the mark included. The constructive bounds use the same local-mode pulse allowance and one carried excitation as the band-speed proof.

## Below the band speed

In detector coordinates $d=1-|v|/b$, the one-sign density for $0\le d\le1$ is
$$
\frac{\beta}{\pi\sqrt{1-\beta^2(1-d)^2}},
$$
by the [arcsine law](https://arxiv.org/abs/quant-ph/0408140). For $\beta\le1$ it is bounded above by the density at $\beta=1$. Run the [band-speed sweep mixture](selector-sharp-band-speed-rate.md#a-matching-mixture-of-sweep-lengths) with its path coordinates scaled to $b$. Every path's excitation demand and the mean demand $\overline B$ are bounded by those of the original construction. Choose its maximum short-side deficit $\delta$ small enough that the shared core has uniformly positive weight and can supply the charge for every $\beta\in[0.9,1]$. The two exterior tails together have weight $q_0=O(\sqrt{1-\beta+\Gamma^{-1}})$ because the largest excursion reaches $b(1-O(\Gamma^{-1}))$. The full readout estimate $O(\sqrt{q_0}+\overline B)$ then gives the first upper bound.

For the lower bound, every history misses the velocities above speed $b$ in magnitude. Their mass is of order $\sqrt{1-\beta}$, and the [common protected mode](selector-uneven-adaptive-coverage.md#a-tail-protected-on-all-paths) gives the static half-diamond lower bound of order $(1-\beta)^{1/4}$. The [band-speed feedback lower bound](selector-sharp-band-speed-rate.md#lower-bound-from-pairs-of-opposite-velocity-bands) also applies by inclusion of all slower policies in the band-speed class. The maximum of the two lower bounds controls their sum up to a factor of two.

## Just above the band speed

On either sign, the velocity support starts at detector-coordinate deficit $d=a$. For $d$ small its density is comparable uniformly to $(d-a)^{-1/2}$. Use the same dyadic short deficits $s_j=2^j\sqrt{2/\Gamma}$ and long deficits $z_j=(2-s_j)/(\Gamma s_j)$ as in the band-speed construction. Choose the largest index $K_\delta$ with $s_j\le\delta$ as before. If a sweep already reaches the physical edge on its long side, stop the list at the first such index, with $z_j\le a$. Thus the final long deficit $z_K$ is comparable within fixed factors to $\max\{a,\Gamma^{-1}\}$. A sweep can pass through the physical edge while its detector trajectory continues through empty velocity space.

With $s_0=\sqrt{2/\Gamma}$ and $0<a\le S/32$, the hitting-probability estimates used in the band-speed proof still apply on the physical velocity support. In particular $t=1/2$ and $m\lesssim\sqrt{s_0/d}$ on $[s_0,s_K]$, and $t\gtrsim\sqrt{d/s_0}$ on $[\max(a,z_K),s_0]$. On the outer region the pathwise slot demand uses
$$
\int_{\max(a,z_j)}^{s_0}\frac{s_0}{d\sqrt{d-a}}\,dd
 \ \lesssim\ \frac{s_0}{\sqrt{\max(a,z_j)}} .
$$
If the lower endpoint is below $2a$, bound the integral by $s_0\int_a^\infty d^{-1}(d-a)^{-1/2}\,dd=\pi s_0/\sqrt a$. Above $2a$, use $(d-a)^{-1/2}\le\sqrt2\,d^{-1/2}$. Consequently each path still needs at most $O(\sqrt\delta)$ stored weight, using $s_0/\sqrt{z_j}=O(\sqrt{s_j})$. The common core supplies it for fixed sufficiently small $\delta$.

For the mean demand the outer integral instead contains $\sqrt{s_0}/\sqrt{d(d-a)}$. Its integral from $a$ to $2a$ is $O(\sqrt{s_0})$, and the rest gives at most $O(\sqrt{s_0}[1+\log(s_0/\max(a,z_K))])$. The inner region gives $O(\sqrt{s_0}\log(s_K/s_0))$. Since $s_K/s_0\asymp s_0/z_K$, the total is
$$
\overline B=O\left(\varepsilon\left[1+\log\frac{S}{\max\{a,\Gamma^{-1}\}}\right]\right).
$$
The exterior is empty when the final sweep reaches the edge. If the list stopped at $K_\delta$ first, $z_K=O_\delta(\Gamma^{-1})$ and the exterior term $\sqrt{q_0}$ is $O_\delta(\varepsilon)$. The previous full-output estimate proves the upper bound.

For the feedback lower bound move the first positive deficit scale in the [paired-band argument](selector-sharp-band-speed-rate.md#lower-bound-from-pairs-of-opposite-velocity-bands) to $h_0=\max(\Gamma^{-3/4},2a)$. Use $h_j=2^j h_0\le S/4$ and $k_j=1/(16\Gamma h_j)$ as before. Both bands lie on physical velocities, since $h_j\ge2a$ and $k_j\ge S/4\ge 2a$. Their masses are still comparable to $\sqrt{h_j}$ and $\sqrt{k_j}$. The incompatible threshold hits give precisely the same positive and negative mode probabilities, for a total mark-zero occupied weight of order at least $\varepsilon$ per pair. The large-error case of that proof still applies because the smallest positive band has mass at least of order $\Gamma^{-3/8}$. The number of pairs is comparable to $1+\log(S/\max\{a,\Gamma^{-1}\})$. Indeed replacing $\Gamma^{-1}$ by $\Gamma^{-3/4}$ in the logarithm loses at most a fixed factor in this range. This proves the matching lower bound.

## Close to full coverage

For $S/32\le a<s_{\rm B}$, at least one side of any trajectory must have deficit at least $s_{\rm B}$. Otherwise its endpoints would reach both sides strictly past the balanced path and violate the [minimum deadline](selector-speed-limited-detector.md#reachable-velocity-intervals). That side misses a tail of mass comparable to $\sqrt{s_{\rm B}-a}$. The [feedback label lower bound](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories) then gives the same order for the full readout error.

For the upper bound take the two mirror sweeps with long deficit $a$ and short deficit $s_{\rm E}=2/(1+\Gamma a)$. They use exactly the allowed deadline. Their common exterior is empty, and
$$
s_{\rm E}-a=(s_{\rm B}-a)\frac{1+\Gamma(s_{\rm B}+a)}{1+\Gamma a}
 \ \asymp\ s_{\rm B}-a
$$
uniformly in this range. Each missed wing therefore has mass $w\asymp\sqrt{s_{\rm B}-a}$. Apply the [two-sweep excitation transfer](selector-uneven-adaptive-coverage.md#two-sweeps-that-redistribute-an-excitation) with $q_0=0$. Its full error is $O(w)$, and its storage requirement is met for large $\Gamma$ since $w=O(\varepsilon)$. Once $a\ge s_{\rm B}$ a prescribed path reaches both physical edges, giving zero limiting error by the moving-pulse construction. This is the exact full-coverage threshold for the stated geometry.

Standalone numerical checks covered 55 speed and deadline pairs for the mixture, 193 paired-band separations, and 45 endpoint choices near full coverage. They also checked the equality of the mean slot demand computed from the paths and from the hit probabilities.
