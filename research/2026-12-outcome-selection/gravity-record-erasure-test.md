# A record-erasure test for a candidate gravitational outcome law

**Candidate to test.** While a mass is in superposition, gravity could carry a coherent record or it could make one record value physically actual and destroy the coherence between different record values. This note gives two explicit models with the same source statistics and the same ordinary reading of the record. A later complementary read of a coherently accessible gravity-correlated register distinguishes them in the model. The test uses an untouched reference so that simply preparing a fresh output cannot imitate successful reversal. It also states an unavoidable experimental limitation: an uncontrolled ordinary environment can imitate the proposed objective event exactly.

## 1. The experiment in operational terms

Prepare a logical mass interferometer $A$ and an idle reference qubit $R$ in $(|00\rangle_{RA}+|11\rangle_{RA})/\sqrt2$. Correlate the two mass alternatives with states $|e_0\rangle$ and $|e_1\rangle$ of an accessible gravitationally responsive register $E$. Keep the register coherent during the hold if physics permits. Other branch-correlated registers that cannot be controlled are denoted $U$. After the interaction, choose one of two late readouts:

1. Read $E$ in the calibrated basis that gives information about the source branch. This is the ordinary record check.
2. Read a complementary basis of $E$, apply a phase correction to $A$ conditional on its result, reverse the source's path preparation, and measure fidelity to the original Bell pair. Keep the reference isolated from the feedback. Use all the trials in each calibration, with the correction rule fixed before evaluating the test data.

For a qubit implementation the Bell fidelity is $(1+\langle X_RX_A\rangle-\langle Y_RY_A\rangle+\langle Z_RZ_A\rangle)/4$. A test with an untouched reference checks transfer of an unknown coherence. It avoids interpreting a newly prepared known superposition of $A$ as a restored input.

This is a proposal for gravity, with an explicit distinction between “making a record observable” and “making a record physically irreversible.” Complementary reads and phase recovery are established in quantum eraser and circuit experiments. Novelty is not assumed for that method. Here it is used to compare a specific objective classicalization of a gravity-correlated record with a coherent version of precisely the same ordinary instrument data. [Englert, fringe visibility and which-way information](https://doi.org/10.1103/PhysRevLett.77.2154). [Frisk Kockum, Tornberg and Johansson, reversing dephasing](https://arxiv.org/abs/1202.2386). [De Lange et al., circuit experiment](https://arxiv.org/abs/1311.5472). [Hanif et al., a related gravity-measurement proposal](https://doi.org/10.1103/PhysRevLett.133.180201).

## 2. The exact recovery statistic

For a binary branch-preserving process, write the joint output on $RAE$ in blocks. Both reference labels have weight $1/2$, the diagonal environment blocks have trace one, and the cross block is
$$
 \tfrac12 |00\rangle\langle11|_{RA}\otimes X_E .
$$
Choose a POVM $\{M_y\}$ on the accessible register. Write $x_y=\operatorname{tr}(M_y X)$ and the diagonal branch probabilities as $p_{jy}$. The remaining cross term after a phase correction is $|x_y|/2$. The optimal corrected Bell fidelity for this readout is
$$
 F_{\{M_y\}}=\frac{1+\sum_y|x_y|}{2}.
 \tag{1}
$$
Even allowing arbitrary local channels on $A$ after reading $y$ cannot beat (1). For Kraus operators $K_\ell$ acting on $A$, the two occupation terms in the Bell overlap have factors $\sum_\ell|(K_\ell)_{00}|^2$ and $\sum_\ell|(K_\ell)_{11}|^2$, each at most one. The cross term has modulus at most $|x_y|$ by Cauchy–Schwarz. A phase achieves the bound.

For arbitrary coherent choice of the readout on finite-dimensional $E$, $\sum_y|x_y|\le\|X\|_1$ by the operator-norm bound on $\sum_y e^{i\theta_y}M_y$ and trace-norm duality. A spectral measurement of the unitary from the polar decomposition, with a phase applied to each outcome, attains equality. Full joint recovery on $AE$ gives the same upper bound: the adjoint of a trace-preserving quantum channel is unital and contracts operator norm, so its map on the output qubit's off-diagonal test can extract no more than the input cross block's trace norm. Thus
$$
 \boxed{F_{\rm coherent}=\frac{1+\|X\|_1}{2}.}
 \tag{2}
$$
This accessible-fragment recovery identity and environment-assisted feedback are established. Here we apply them to a matched comparison in which the usual gravity-record statistics are unchanged. [Gregoratti and Werner, feedback correction](https://arxiv.org/abs/quant-ph/0403092). [Kanno and Soda, optimal recovery from an accessible fragment](https://arxiv.org/abs/2611.26368).

## 3. Same ordinary record, different recovered coherence

Consider two real qubit states of the gravity-responsive register,
$$
 |e_0\rangle=\sqrt p\,|0\rangle+\sqrt{1-p}\,|1\rangle,\qquad
 |e_1\rangle=\sqrt{1-p}\,|0\rangle+\sqrt p\,|1\rangle .
$$
Here the $Z$ basis specifies a fixed physical record format. Let $s=2\sqrt{p(1-p)}$ be the coherent overlap, with $0<s<1$. Assume any uncollected environment effects multiply the cross block by a factor $u\in[0,1]$, after correcting its known deterministic phase. In the coherent hypothesis $X=u|e_0\rangle\langle e_1|$. The second hypothesis is a specific objective-event law: while the record is held, with probability $q$ the field record becomes physically classical in its $Z$ basis and the outgoing state is pinched in that basis when the actual result is ignored. With probability $1-q$ it continues coherently. This hypothesis changes the cross block to
$$
 X_q=u\left[(1-q)|e_0\rangle\langle e_1|
       +q\Delta_Z(|e_0\rangle\langle e_1|)\right].
$$
The diagonal blocks undergo the same record pinching. All calibrated $Z$ readout probabilities, all ordinary joint $Z$-and-source data, and the reduced $RA$ state are identical for every $q$. A source echo that ignores the record has $F=(1+us)/2$. If the alleged objective event does not change any accessible coherence, the protocol needs access to additional degrees of freedom before these models can be distinguished.

In the fixed record basis, with $r=\sqrt{p(1-p)}$, the cross block is
$$
 X_q/u=\begin{pmatrix}r&(1-q)p\\(1-q)(1-p)&r\end{pmatrix}.
$$
The trace norm formula for a two-by-two matrix gives the exact prediction
$$
 \boxed{\displaystyle F_{\rm erase}(q)=
 \frac{1+u\sqrt{s^2+(1-q)^2(1-s^2)}}2.}
 \tag{3}
$$
A read in the $Y$ basis already attains it. The two diagonal elements of $X_q/u$ in that basis have equal modulus and phases of opposite sign, because they are $r\pm i(1-q)(2p-1)/2$. The readout can be followed by the associated local phase corrections. The two conditioned quadratures of a gravitating record have different operational roles: the $Z$ read reveals the branch, while the $Y$ read erases that information and, for the coherent model, restores the captured coherence.

For $s=1/2$ and ideal $u=1$, ordinary source-and-record data are unchanged while (3) gives **100%** recovered Bell fidelity for $q=0$, about **83.07%** for $q=1/2$, and **75%** for $q=1$. The objective rate can be tied to the earlier competing-trigger candidate by a separately calibrated no-event law $1-q(t)=S(t)$, provided the physical event classicalizes this register rather than a different degree of freedom. Eq. (3), measured across several delays with the calibration held fixed, is a test of that particular claim. A genuine projective outcome of the mass label would be a different model and would suppress its cross block directly.

## 4. A gravitational interaction that could imprint the test record

One route to a gravity-correlated register is a second mass in a coherent two-path state. Use a separation geometry such that the calibrated source phase on each probe path depends on the source's branch. In a static Newtonian approximation, if $r_{jz}$ is the source-probe distance for source branch $j$ and probe path $z$, the probe receives a phase $\phi_{jz}=Gm_A m_E t/(\hbar r_{jz})$. Start the probe in equal paths. The probe overlap in the absence of additional losses is
$$
 s=\left|\cos(\Delta\phi/2)\right|,\qquad
 \Delta\phi=\frac{Gm_A m_E t}{\hbar}
       \left(\frac1{r_{00}}+\frac1{r_{11}}-\frac1{r_{01}}-\frac1{r_{10}}\right).
$$
A common calibrated rotation on the probe can represent its two pure states as the real symmetric record states above. This is a possible coherent carrier of gravitational information, as used in gravity-mediated entanglement proposals. It does not automatically collect all the degrees of freedom of a physical gravitational field. In particular, classicalization in the calibrated $Z$ basis is a specific hypothesis to test. A model that picks a different physical variable could have a different prediction. [Bose et al., spin entanglement witness for quantum gravity](https://arxiv.org/abs/1707.06050).

For illustration, taking $m_A=m_E=10^{-14}\,\mathrm{kg}$, $r_{00}=r_{11}=450\,\mu\mathrm m$, $r_{01}=700\,\mu\mathrm m$ and $r_{10}=200\,\mu\mathrm m$ gives $|\Delta\phi|/t\simeq0.126\,\mathrm{rad/s}$. The first $s=1/2$ point is about $16.7\,\mathrm s$ in this static point-mass approximation. This is a model benchmark, with no claim that an apparatus can maintain the necessary spatial superpositions and suppress ordinary interactions for that hold time.

An experimentally usable test needs independent mass-branch preparations to calibrate $s$, reference and probe controls to constrain $u$, and bounds on other couplings and record leakage during the hold. Monitor those diagnostics as the geometry, mass coupling, and hold time change. An optical or circuit analog can benchmark the recovery statistic and controls before a gravitational implementation. In the [long-wavelength gravity-record model](gravity-field-record-resolution.md), a small accessible fraction is a serious limitation. If $s=e^{-\Gamma_C t}$ and $u=e^{-\Gamma_U t}$ with $\Gamma=\Gamma_C+\Gamma_U$, write $f=\Gamma_C/\Gamma$. The maximum gap between fully coherent and fully classical record cases is
$$
 \max_t\,[F_{\rm erase}(0)-F_{\rm erase}(1)]
  =\frac f2(1-f)^{(1-f)/f},
$$
attained at $\Gamma t=-\log(1-f)/f$ for $0<f<1$. For small $f$ the gap is $f/(2e)+O(f^2)$. This supplies an engineering target: noise in modes that cannot be captured coherently makes the discriminating signal small.

## 5. What the data would establish

Recovery above the independently calibrated full-classicalization prediction $(1+us)/2$ excludes $q=1$ for this apparatus, with bounded uncertainties and the specified physical record basis. More generally, for $0<s<1$ and $u>0$, an achieved recovery fidelity $F$ can place an upper bound on $q$ through (3). When $s<(2F-1)/u\le1$ this gives
$$
 q\le1-\sqrt{\frac{[(2F-1)/u]^2-s^2}{1-s^2}} .
$$
Below the full-classicalization threshold a low fidelity by itself establishes no such exclusion. Conversely, failure to recover the coherent prediction only supports a physical collapse explanation if other leakage has been independently constrained. In fact any proposed partial pinching of the record can be simulated exactly on $RAE$ by a unitary write to a hidden environment. Send each $Z$ value $z$ to a hidden state $\sqrt{1-q}|\emptyset\rangle+\sqrt q\,|z\rangle$, with the three hidden kets orthogonal. Tracing them out gives the exact same pinching. No experiment restricted to $RAE$ separates those two mechanisms without a physical assumption or bound on the inaccessible registers. This is the reason a reported loss of interference or a single failed echo cannot by itself establish a law of nature. The positive result of this protocol would instead be that an allegedly classical record still carries recoverable coherence under the specified controls.

**Checks.** Direct singular-value calculations of the binary cross block at 24 values of $(s,q)$ matched (3) and the $Y$-basis read to $5\times10^{-16}$ absolute error. In particular $s=q=1/2$ gave $F_{\rm erase}=0.8307189139$ and unchanged original fidelity $0.75$. Independent complex polar readouts in dimensions two, three and six matched the trace norm in 75 seeded cases (seed 20261209). Numerical optimization in the Gaussian example matched the analytic hold-time optimum. At $f=0.01$ the maximum fidelity difference was about $0.00185$. These are checked predictions under stated models. A gravitational implementation and an independently calibrated leakage bound remain necessary to decide which prediction nature follows.
