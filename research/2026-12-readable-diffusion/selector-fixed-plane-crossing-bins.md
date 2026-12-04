# Fixed exit planes and the readable time-bin scale

One plane can be chosen before the detector runs. In fact, the same probability bound pairs the first crossings of every plane in a fixed interior fraction of the source–detector gap to the same completed reports. If times are read in bins of width $\Delta$, the ordered crossing and detector transcripts disagree with probability at most $C_T h/\Delta$ for $\Delta\ge h$. A scalar Poisson source with a Gaussian pointer attains that order for shrinking bins wider than $h$, and shows a nonvanishing mismatch when the bin width is of order $h$.

This sharpens the [actual first-crossing match](selector-actual-crossing-time-match.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Here $h$ is the common scale of the source width, pointer resolution and native report bin. This comparison concerns first passages and their time bins. The relation between quantum probability flux and particle crossings is established in [Daumer, Dürr, Goldstein and Zanghì](https://arxiv.org/abs/quant-ph/9512016).

## 1. A plane shared across control settings

Use the autonomous apparatus with the smoothed pointer-bin edges and carrier scales of the [first-crossing construction](selector-actual-crossing-time-match.md). The two estimates used below are the physical trajectory bound
$$
 D_h=\int_0^{T_*}\sum_i|\dot x_i(t)-1|\,dt,\qquad
 \mathbb E D_h\le C_T h^2
\tag{1}
$$
and the uniform physical-to-chiral vector error $O_T(h^2)$. These hold uniformly over the allowed feedback policies and input reference, with a fixed bound on the prescribed intervention schedule. Births and deaths are supported in $0<x<h$. Guide transfers change no spatial coordinate and occur at $x\ge2h$. At the terminal time the chiral live guide is empty, and on its successful write branches the completed tape is in bijection with the surviving auxiliary-guide particles. The $O_T(h)$ bad-write and late-change bounds from the preceding construction are retained.

Fix $c\in(0,1/2)$ and the family of planes
$$
 A_h=[(1+c)h,(2-c)h].
$$
For a particle lineage and a plane $a\in A_h$, define its first upward passage by the first time its coordinate exceeds $a$. If it subsequently dies, it must go back to the source. That requires backward displacement at least $ch$. Every lineage's backward variation is at most $D_h$, since $(-\dot x)_+\le|\dot x-1|$. By (1) the probability that $D_h\ge ch$ is $O_T(h)$. On the complementary event any particle that passes any plane of $A_h$ survives. Every surviving auxiliary-guide particle was born below $A_h$ and passed all of those planes before its first transfer. Thus, on the terminal match event and $D_h<ch$, the same particles are matched to the completed words at every plane of $A_h$. This yields one exceptional event for the whole family, of probability $O_T(h)$, including the late-word and late-transfer exceptions.

There can be a local return through a plane without a return to the source. Two hits of the same plane on one lineage are separated in time by at most its integrated drift error, since the net displacement between the hits is zero. The pairing uses the first passage and does not require each plane to have strictly positive current at all times.

For a matched particle let $r_i=Q(T_*)-x_i(T_*)$ be its latent terminal guide label and $s_i(a)=t_{\times,i}(a)-a$ the retarded time of its first passage. For each matched lineage put $D_i=\int|\dot x_i-1|\,dt$ over its lifetime. The deterministic estimate
$$
 \sup_{a\in A_h}|s_i(a)-r_i|\le D_i+|T_*-Q(T_*)|
\tag{2}
$$
follows by integrating from its first crossing to the terminal position. Here $\sum_iD_i\le D_h$. The translating reference has $|T_*-Q(T_*)|=O(h^3)$ on its support, and the probability of failing that clock-support test in the physical state is $O_T(h^4)$ by the vector error. The construction therefore makes the chosen plane independent of settings and of the feedback policy.

## 2. Deterministic time bins

For $\Delta>0$ and a deterministic grid origin $\zeta$, put $B_{\Delta,\zeta}(v)=\lfloor (v-\zeta)/\Delta\rfloor$. Bin the retarded label in both experiments, so the fixed crossing offset is removed. Retain the ordered channel and feedback outcome labels, including the order of successive reports in a bin. The apparatus may use feedback depending arbitrarily on these binned histories. We compare the actual device and the immediate point model that uses the same policy on its own count labels. The argument works for other bounded feedback policies as well.

Here is the probability input from the chiral comparison. At each fixed number $n$ of real labels, the complete-record expansion bounds the amplitude by $C_TB^n$ for a fixed $B$, before the pointer and release factors. With latent guide labels $r_i$ and pointer displacements $z_i$, the recorded probability is bounded by the corresponding squared bound times $\prod_i\nu_h(z_i)$, summed over the actual detector slots and integrated against the normalized dither laws. In unordered latent coordinates the real-label integral carries $1/n!$. The release weights sum to one in probability, and summing the fixed channel count and bounded-combinatorial factors in $n$ gives finite constants. This follows from the contracted-pair estimate in the [sharp count expansion](selector-chiral-sharp-feedback-rate.md#2-a-count-resolved-expansion-on-the-full-run) and the [pointer factors](selector-finite-resolution-exit-pointer.md#2-exact-reports-with-arbitrary-measurable-feedback). It gives a bounded one-label intensity and bounded distinct-pair density on $[-h,T]$. With the stored word's native bin $\eta=h$, the dither changes the noisy pointer reading by at most $\eta$. The good-branch displacement obeys $|u_i-r_i|\le |z_i|+\eta$, with $\int|z|\nu_h(z)dz=O(h)$. The probability costs of writing, overflow and multiple captures remain $O_T(h)$, including for the smoothed word. All these probability tests can be transported from the chiral reference to the actual terminal Born state at cost $O_T(h^2)$.

If $B_{\Delta,\zeta}(u_i)\ne B_{\Delta,\zeta}(r_i)$, then the latent label is within $|z_i|+\eta$ of a grid boundary. In an interval of length at most $T+h$, that exceptional length is bounded by $C(1+T/\Delta)(|z_i|+\eta)$, including the edge bins. Integrate the pointer displacements and sum the count sectors. This gives $O_T(h+h/\Delta)$ for any report-to-latent bin mismatch, uniformly in $\zeta$.

For the true crossing labels choose a tolerance $g>0$. Except with probability $C_T h^2/g$, one has $D_h\le g$. By (2), any crossing-to-latent bin mismatch at **any** plane of $A_h$ then requires a terminal latent label within $g+O(h^3)$ of a boundary. Using the one-label intensity,
$$
 \Pr\!\left(\exists\,a\in A_h,\ i:\ B_{\Delta,\zeta}(s_i(a))\ne B_{\Delta,\zeta}(r_i)\right)
 \le C_T\left[h+\frac{h^2}{g}+\frac{g+h^3}{\Delta}\right]
 \quad (0<\Delta\le1).
\tag{3}
$$
The $O(h)$ term accounts for failures of the trajectory pairing. For $h\le\Delta$ take $g=h\sqrt{\Delta}$. The crossing-to-latent timing part is $O_T(h/\sqrt{\Delta})$, which is smaller than the pointer-to-latent error scale when $\Delta$ shrinks.

Ordering can be retained with probability loss $O_T(h)$. On $D_h\le h$ and the good clock support, a reversal between crossing labels and latent labels requires a pair of latent labels within $2h+O(h^3)$. The pair density bounds this probability by $C_T h$, uniformly over all planes. A report-to-latent reversal requires $|r_i-r_j|\le |z_i|+|z_j|+2\eta$ in the chiral comparison and has the same bound after integration. The declared release order agrees with the latent order except for pairs within the maximum release-window length $O(h)$, by the causality of the aperture schedule. These tests include the cases of simultaneous reports in one release. Exact ties in the limiting time laws have probability zero.

Consequently, on one simultaneous match for all $a\in A_h$, the crossing and detector transcripts have identical ordered binned times and marks except with probability
$$
 C_T h/\Delta,\qquad h\le\Delta\le\min(1,T).
\tag{4}
$$
The trivial probability bound applies below that range. Use the Born terminal conditional emitter state at the matched physical configuration if the comparison includes an emitter test. The state can be carried on the same coupling and the mismatch contributes at most twice (4) in classical-quantum trace norm. Binning the known reported-time point comparison is contractive. It follows that the joint crossing-bin instrument converges to the binned point law whenever $h/\Delta\to0$. For feedback defined on the bins, the actual control arguments on the realized run agree with those built from its first-crossing bins off the same exceptional set. This tests readability at the resolution used by the controller.

## 3. A matching scalar lower bound

Take a constant scalar drive $L=bI$ on the interval, with no source response to the record, and let $\lambda=b^2$. In the chiral reference the outgoing latent labels form a Poisson process. Its intensity is $\lambda$ on the interior $[0,T-h]$ and differs only in end layers of total length $O(h)$, by the coherent-source convolution. The first-label density on the interior is the exponential first-arrival density up to the accumulated initial-layer correction of order $h$. The Gaussian pointer displacement $Z$ associated with that particle is independent of its latent label, with standard deviation $\sigma_{\rm out}=c_0 h$ for the specified pointer scales. Transfers and bin writes retain the same clock law off events of probability $O(h)$.

Choose a test grid aligned with the native report bins and with $\Delta=mh$ for a positive integer $m$, which may depend on $h$. The uniform offset within the native bin preserves the coarse bin of the pointer reading $r+Z$. At fixed $Z$, the fraction of a uniform phase $r\bmod\Delta$ for which the bin changes is $\min(1,|Z|/\Delta)$. Averaging over $Z$ gives
$$
 p(\rho)=\mathbb E\min(1,\rho|G|)
 =\sqrt{\frac{2}{\pi}}\,\rho\big(1-e^{-1/(2\rho^2)}\big)
       +2\big(1-\Phi(1/\rho)\big),\qquad
 \rho=\sigma_{\rm out}/\Delta,\quad G\sim N(0,1).
\tag{5}
$$
Here $\Phi$ is the standard normal cumulative distribution function. For the exponential first-count density, translating within each bin costs at most its derivative bound times $\Delta$ times the integral of the mismatch fraction on that bin. Partial bins at the two ends contribute at most a constant times $\Delta p(\rho)$. Thus the unconditioned first-latent-label mismatch probability in the reference is
$$
 (1-e^{-\lambda T})\,p(\rho)+O_T\!\left(h+\Delta p(\rho)\right).
\tag{6}
$$
The end layers of the finite source account for the $O_T(h)$ part. Transferring this test to the actual first crossing costs $O_T(h+h/\sqrt\Delta)$ by (3), plus the $O_T(h)$ order and matching errors. If $\Delta\to0$ and $h/\Delta\to0$, these errors are $o(h/\Delta)$ and $p(\rho)\sim\sqrt{2/\pi}\,\sigma_{\rm out}/\Delta$. This realizes the order of (4).

For fixed $m$, the probability tends to $(1-e^{-\lambda T})p(c_0/m)>0$. A weaker positive lower bound holds for any grid with bounded $\Delta/h$ without any alignment assumption. The event $|Z|>\Delta+\eta+g+O(h^3)$ forces a bin difference because $|u-r|\ge |Z|-\eta$ and $|s_i(a)-r_i|\le g+O(h^3)$ outside the drift and clock exceptions. Choose $g=h^{3/2}$. The tail of this event is bounded below at fixed finite $\Delta/h$, while the crossing correction vanishes. This proves that $\Delta/h\to\infty$ is necessary for uniform agreement with the actual crossing bins at this pointer scaling. At sub-native resolution $\Delta/h\to0$ the agreement probability conditional on a first count tends to zero. Indeed any agreement requires $|u-r|\le\Delta+g+O(h^3)$ off the same exceptions, and the conditional dithered pointer density is bounded by $\|\nu_h\|_\infty=O(h^{-1})$.

For example $\lambda=0.64$, $T=1$ and $c_0=\sqrt{65}/8$ give conditional mismatch probabilities $0.633682,0.393130,0.201019,0.100512$ at $m=1,2,4,8$. Quadrature of the Gaussian expectation agrees with (5). Direct integration against the exponential first-count density at $h=1/1024$ gives unconditioned mismatches $0.299546$ and $0.095023$ at $m=1$ and $4$, agreeing with (6).

A spatial plane can therefore be fixed in advance, and this apparatus reads crossing bins when the time resolution is wider than the source and pointer scales. A [quantum discrimination bound](selector-quantum-timing-resolution-bound.md) establishes the same obstruction for arbitrary measurements on the pointer and release slot. Detailed microscopic returns through a fixed plane remain outside the first-passage comparison.
