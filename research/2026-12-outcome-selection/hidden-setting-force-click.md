# Can a hidden detector setting make the path actual at an exclusive click?

16 December 2026 · [Spacelike force flags](parallel-force-clicks.md) · [Protected gravity-record erasure](gravity-record-erasure-test.md)

Two distant detectors can give path-independent click rates on ordinary calibration runs while each click is path-specific once a shared setting is known. If that setting is classical, a sharp bound links the exclusive-click yield to the surviving source coherence. If the setting is kept in an entangled quantum pair, the same local couplings and exactly the same click statistics can preserve the unknown source state. This is a direct test of a proposed physical distinction between a recorded setting and a coherent one.

## A shared classical setting can hide a path-specific click

Use two separated product force probes, with pure local states \(\lvert e_{i0}\rangle,\lvert e_{i1}\rangle\) of calibrated overlap \(s_i\) at site \(i=A,B\). Assume a protected Bell input on the source and reference, and a complementary source read as in the [previous recovery test](one-bit-force-recovery.md). Its classical bit can be used in the eventual decoder. Each site's yes/no instrument runs before a message about the other's flag can arrive. Prepare a common classical setting \(\ell\) independent of the source. Conditional on \(\ell\) and a definite source path, the local inputs and unused auxiliary systems are products between sites. No shared quantum resource is supplied in this section.

Conditioned on a setting, site \(i\) may have different yes probabilities \(a_{i0},a_{i1}\) on the two source paths. Require that a yes encode the surviving path in an orthogonal logical output space if both paths can pass. For a unitary dilation the successful path outputs have zero overlap, so Cauchy–Schwarz on its two failure components gives
\[
(1-a_{i0})(1-a_{i1})\ge s_i^2 .
\tag{1}
\]
Consequently the balanced acceptance at a site tested on both paths is at most \(c_i=1-s_i\). A filter that only permits one path has success on that path at most \(d_i=1-s_i^2\). A projection onto the complement of the other meter state attains the latter bound. Such one-sided state filters are a standard form of unambiguous state selection. [Chefles and Barnett](https://arxiv.org/abs/quant-ph/9808018).

Impose zero double flags. Given \(\ell\) and a definite path, the two site flags are independent. Thus for almost every \(\ell\), at most one site is enabled on each path. There are two cases. The same site can accept both paths, allowing a coherent success. Its all-trial acceptance for that setting is at most \(c_*=\max(c_A,c_B)\). Or the two paths can be assigned to different sites. The average success in such a split is at most \(d_*=(d_A+d_B)/2\). On a split success, the winning site and the actual classical setting jointly identify one exact old path. On a trial with only one allowed path and no success possible on the other, the rate is at most \(d_i/2\le c_*\), so it can be included with the first case in the bound.

Randomize equally between the two split assignments. When \(\ell=0\), site \(A\) tests path 0 and \(B\) tests path 1. When \(\ell=1\), reverse them. The resulting marginal yes probability at site \(i\) is \(d_i/2\) on either held path, with no double flags. An actual click of the one-sided test projects the source-reference history onto the corresponding path. The logical label is readable from the site and \(\ell\) and can be kept in a force latch. For source populations \(p_j\), the joint probability of acceptance and selected label \(j\) is \(d_*p_j\). This gives one candidate mechanism for a Born-distributed outcome at the local click. Public site counts are path-independent after averaging the setting. The stronger operator condition in the [previous coincidence bound](parallel-force-clicks.md) fails because the tested path depends on the program.

## Exact coherence cost of the extra yield

Let \(q\) be the fraction of all trials that yield a unique flag. Let \(W=qF_{\rm acc}\) be the unnormalized accepted overlap with the original protected Bell state after the chosen site's decoder. Write \(V=2W-q\) for the contrast weighted by acceptance. On split-setting successes the reference is separable from the receiver even if all available classical records are used, so their contribution to \(V\) is at most zero. On an unsplit setting the contribution is at most its acceptance, which is at most \(c_*\). If \(f\) is the probability of a split setting, then
\[
q\le(1-f)c_*+f d_*,\qquad V\le(1-f)c_* .
\]
For \(d_*>c_*\), eliminating \(f\) gives the sharp upper frontier
\[
V\le
\begin{cases}
q,&0\le q\le c_*,\\
c_*(d_*-q)/(d_*-c_*),&c_*<q\le d_* .
\end{cases}
\tag{2}
\]
If \(d_*\le c_*\), then \(q\le c_*\) and \(V\le q\). Below \(c_*\), the strongest same-site coherent filter attains equality with independent thinning. Above it, mix that coherent filter with the balanced split assignment. The Bell measurement must include every accepted site and retain the rejection counts. The bound is about the named class of classical settings and hard local filters.

With \(s_A=0.60,s_B=0.80\), \(c_*=0.40\) and \(d_*=0.50\). The fully split classical protocol yields unique flags at rates **0.32** and **0.18**, independent of path, and accepted Bell overlap at most **0.50**. At any yield \(q=0.46\) the best classical setting mixture can achieve only **0.67391** accepted fidelity. Thus part of the inferred irreversible loss can be forced by the actual setting record even while the click table looks path-blind.

## Keep the same setting quantum and change only the recovery

Prepare the two program bits as \((\lvert00\rangle+\lvert11\rangle)/\sqrt2\), independent of the force write. Each site now uses its own program bit as a coherent control of the same one-sided filter. It reads only the local yes/no flag. For target path \(t\), use an isometry sending \(e_{it}\) to \(\sqrt{d_i}\lvert\mathrm{yes}\rangle+s_i\lvert\mathrm{no}\rangle\) and the other state to \(\lvert\mathrm{no}\rangle\). The inner products agree, and on the no branch the probe state can be left common, with only its amplitude depending on the input. Keep the program bits coherent while producing the flags. Each program term permits only one site to click on each path, so the double flag probability remains zero. Shared entanglement and local operations need no communication to produce these flags. [Beckman et al.](https://arxiv.org/abs/quant-ph/0102043).

On an \(A\)-yes run, the reference and the two program bits contain \((\lvert000\rangle+\lvert111\rangle)/\sqrt2\) for the protected input, up to the complementary source bit's sign. On a \(B\)-yes run the two program labels are reversed. The full held-path and Bell-input flag distributions are identical to the balanced classical split, since the operator for either flag pattern is diagonal in the program values. After the flag, the other site measures its program bit in the complementary basis and sends a correction. The winning program qubit then recovers the original state. This works on an unknown input by linearity, with the same state-independent probability \(d_i/2\) per site. Any subsequent basis read has the input Born probabilities. A definite early site flag can therefore coexist with a recoverable old path superposition. The extra physical resource is the pre-shared program coherence. It is outside the assumptions of (2).

If the program becomes classical before correction, or an objective rule projects the path at the local yes flag, the cross terms in the three-qubit state vanish. Both mechanisms leave the exact same early click table. The recovered overlap at \(q=0.50\) changes from **1** in the ideal coherent-program circuit to **1/2** after a full sharp path event. With calibrated program coherence factor \(\nu\), ordinary unobserved overlap \(u\) and an independent probability \(r\) of that projection after the flag, the stated recovery gives \([1+(1-r)\nu u]/2\). The added event acts locally at the flagged site by projecting the logical program bit. If the label is then stored, it has the Born weights. What needs a microscopic explanation is why that irreversible operation occurs at the flag rather than a coherent controlled write followed by later readout.

The experiment can switch between a known classical program mixture and a coherent program with the same populations, or withhold a known correction message. Independently calibrate the program phase, the path-dependent filters, the timing of the two flags and the unintended records that could erase coherence. With those controls recovered entanglement can rule out a compulsory early path projection in this apparatus. The preparations and protected recovery are an optical or circuit benchmark. A force interaction attributable to gravity and the corresponding switched test have yet to be demonstrated. Complementary readout at separated stations has experimental precedent. [Ma et al.](https://arxiv.org/abs/1206.6578).

The [checker](hidden_setting_force_click_check.py) checks the classical yield bound by linear programming and propagates the force probes and coherent programs through both click branches and the late recovery.
