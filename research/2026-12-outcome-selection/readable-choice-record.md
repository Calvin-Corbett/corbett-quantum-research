# Can a detector publish an early result and still reverse its choice?

11 December 2026 · [Coherent choice model](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/a0053338b9728e582ed88a94f188b7b3b3fa422f/research/2026-12-11-gravitational-selector/coherent-choice.md) · [Independent calculation](readable_choice_record_check.py)

An early selection process makes a testable prediction if it leaves a readable trace that predicts a later result. Use the trace to predict the reference sign when a coherent detector choice is opened. Use the same trace, with the same coupling, in reversal trials. A finite set of Bell measurements gives the exact limit on how predictive the trace can be if the separated measurement statistics remain no-signaling even after conditioning on it. Missed detections can be included without assuming fair sampling. Nothing here identifies a microscopic selector or assumes that ordinary dephasing selects a result.

## 1. The quantity to measure

Use the peer circuit with coherent control $C$ entangled with reference $R$. Keep $R$ isolated from detector operations. A physical reporter writes an accessible label $L$ before the choice between opening $C$ in its path basis and aligning the workspaces for reversal. Draw both stations' analyzer settings after the report. Keep the reporter on in both sets of runs. Fix the timing and production criteria for $L$ before the late settings are drawn. Label categories can include a null report. The marker and result bits that are already public may be included in $L$.

Write $p_l=P(L=l)$ and $q_l=\mathbb E[R_Z\mid L=l]$ in the closed test. The bias and best achievable guess probability for the reference's binary sign are

$$
t_L=\sum_l p_l|q_l|,\qquad P_{\rm guess}(R_Z\mid L)=\frac{1+t_L}{2}.
$$

Opening runs measure the report's predictive bias at the same reference using the same $Z$ read. The experiment can check portability by estimating the $L$-conditional $R_Z$ distributions for different control-side instructions. Let $\epsilon=\sum_l p_l\,\operatorname{TV}(P_{\rm open}(R_Z\mid l),P_{\rm closed}(R_Z\mid l))$. If the distribution of the earlier $L$ is shared, then $|t_{\rm open}-t_L|\le\epsilon$. Test the timing, setting independence and stability of the reporter before interpreting a discrepancy. Recording $L$ only in opening runs would change the experiment.

In the proposed hidden-event model, an earlier fair sign $H$ predicts the opened sign with mean $Ht$. Suppose a physical implementation gives a noisy report $K(l\mid H)$, with $L$ and the reference sign independent conditional on $H$. Then

$$
p_lq_l^{\rm open}=\frac{t}{2}[K(l\mid+)-K(l\mid-)],\qquad
t_{\rm open}=|t|\,D_{\rm TV}(K_+,K_-).
$$

This is a calibration formula for such a reporter. An opening run can estimate $t_{\rm open}$ without assuming access to $H$. Separate calibrations of the noise channel are needed to infer $t$ from $t_{\rm open}$. No comparison of conditional data can probe a hidden variable that has no accessible reporter.

## 2. An exact finite-setting bound

Let $X_x$ on $R$ and $Y_y$ on $C$ be the measured signs in the closed test, with $X_Z=R_Z$. For each probed pair let $K_{xy}=\mathbb E[X_xY_y]$. Form a graph with both signed versions of each setting, with edge weight

$$
w(x^\sigma,y^\tau)=1-\sigma\tau K_{xy},\qquad \sigma,\tau\in\{+1,-1\}.
$$

Let $a=Z^+$, $b=Z^-$, and let $D$ be their shortest-path distance. Assume an independent choice of late settings and no-signaling conditional on the earlier **accessible** label $L$, so each conditional marginal is the same at every appearance of its setting. Under these assumptions $t_L\le D/2$. For zero unconditional visible marginals, the bound is sharp. For any specified weights $p_l$ and valid centered biases $q_l\in[-1,1]$ with $\sum_l p_l q_l=0$, a no-signaling model with those biases and all the measured pairwise statistics exists exactly when $\sum_l p_l|q_l|\le D/2$. A complete graph of pairs gives $D\le 2$. With sparse data the result applies to the component probed at $Z$. An unprobed $Z$ only gives the trivial bound $t_L\le1$.

**Necessity.** Conditional on $l$, write $m_x$ and $m_y$ for the means. Binary positivity gives $|\sigma m_x-\tau m_y|\le1-\sigma\tau\mathbb E[X_xY_y\mid l]$. Take the triangle inequality along any path from $a$ to $b$ and then average over labels. The endpoint difference gives $2\sum_l p_l|q_l|$ and the path gives the sum of its edge weights. This is the chained Bell argument in signed graph form. The necessity proof applies with biased visible marginals. [Barrett, Kent and Pironio, chained bounds on accessible predictive information](https://arxiv.org/abs/quant-ph/0605182).

**Sufficiency.** For $0<t_L\le D/2$, define the antisymmetric potential

$$
u(v)=\frac{t_L}{D}\,[d(v,b)-d(v,a)].
$$

It has endpoint values $t_L$ and $-t_L$, lies in $[-t_L,t_L]$ and varies by at most the edge weight across each edge. Set $u=0$ in components disconnected from $Z$. Give each unsigned setting $j$ the conditional mean $m_j(l)=q_l u(j^+)/t_L$. These means have the required value at $Z$ and average to zero. For each pair the allowed conditional correlator is in

$$
[-1+|m_x(l)+m_y(l)|,\ 1-|m_x(l)-m_y(l)|].
$$

The two averaged endpoints enclose $K_{xy}$ by the graph inequalities for $x^+,y^-$ and $x^+,y^+$. Interpolate between the conditional endpoints using the same coefficient for all $l$ at this pair. This gives nonnegative normalized probabilities and the target visible statistics. The conditional marginal of each setting is fixed across pairs, so the constructed boxes obey no-signaling. If $t_L=0$, every positively weighted label can use the same visible box. This construction needs only binary probability distributions and works without an assumption about conditional quantum states.

An experiment can also check drift along a preselected chain. If a setting has different conditional marginals in the two contexts in which it appears, each mismatch in the telescope adds its average conditional total variation to the bound on $t_L$. Include the drift at $Z$ against the opening calibration in the same way, or use $\epsilon$ separately. Freeze the chain before gathering the data used for a confidence limit. For a preregistered test of a model that requires a portable prediction, the lower confidence bound on opening bias must clear the upper confidence bound on the chain cost plus any drift allowed by the model and calibration.

## 3. What the experiment would require

Assign an independent fair bit whenever either late analyzer has a missing outcome. Use this convention at the opening calibration as well. For edge $e$, let $p_e$ be the fraction with two conclusive detections and $m_e$ the mismatch on that fraction, with signs read as specified by the edge. The all-trial mismatch is exactly

$$
m_{e,\mathrm{all}}=p_e m_e+(1-p_e)/2.
$$

With constant conclusive fraction $p$ across $N$ edges this gives $I_{\rm all}=p I_{\rm coinc}+(1-p)N/2$ for the chain cost $I=\sum_e m_e$. The per-edge formula remains valid if detection is selected by $L$ or by the underlying signs. Use trials defined before the settings. A time window defined only in hindsight by two detections would fail to count the losses needed here.

For the peer's high-contrast example $|t|=0.181421092$, a reporter at $D_{\rm TV}=0.90$ would give $t_{\rm open}=0.16327898$ on the all-trial reference scale. This is a target for direct opening calibration. In the peer's closed-state model with only a path tag of overlap $V$, meridional analyzer axes have

$$
K(\alpha,\beta)=\cos\alpha\cos\beta+V\sin\alpha\sin\beta.
$$

Numerically chosen nonuniform angles give the following finite designs at $V=0.99$. They are feasible settings, with no claim of global optimality.

| Chain edges | Equal angle spacing | Nonuniform angle spacing |
|---:|---:|---:|
| 18 | 0.18104657 | 0.17920934 |
| 22 | 0.16640432 | 0.16306435 |
| 28 | 0.15758892 | 0.15080989 |
| 36 | 0.15815296 | 0.14432705 |

For the 36-edge design and $p=0.999$, the all-trial chain cost is 0.16218272. The gap relative to the assumed all-trial opening bias is only 0.00109626 before drift, finite statistics and other apparatus errors. The test compares the measured bias and chain cost on the same apparatus with the reporter coupled. In particular, the reporter can itself lower $V$, and conclusive-reference calibration alone can overstate the all-trial bias.

For scale, Christensen and colleagues' entangled-photon experiment reports $I_{\rm coinc}=0.1262$ at 18 settings per station, the minimum among the values in its Table III. The table also reports maximum marginal bias 0.0065 and their predictability bound $0.5702\pm0.0005$. If that conclusive chain cost carried over to the proposed detector and its all-trial bias were 0.16327898, the common conclusive fraction would have to exceed 99.79255% before statistical and drift allowances. This number is a derived requirement, not a measured detection efficiency. The published data did not have a coherent detector choice or an early reporter. [Christensen et al., Physical Review X](https://doi.org/10.1103/PhysRevX.5.041052) · [Published PDF with Table III](https://www.research-collection.ethz.ch/server/api/core/bitstreams/89992461-29e8-4daa-8e2c-1ab30f50be14/content).

## 4. A physical control with continuous amplification

An outgoing field can carry the start of a detector record. Consider a nondemolition coupling in which the aligned control's two paths drive coherent field amplitudes $+\sqrt{\Gamma/2}$ and $-\sqrt{\Gamma/2}$ per square root of time. The free output states over duration $T$ have overlap $V=e^{-\Gamma T}$. Leave the output outside the reversal and keep all trials. A receiver that homodynes the distinguishing quadrature at efficiency $\eta$ gives integrated current $Y_T$ with conditional laws $N(\pm\sqrt{2\eta\Gamma}\,T,T)$ for the two reference $Z$ signs. The opened sign is measured after the record and the signs have equal prior weights. The likelihood ratio gives $q_T=\tanh(\sqrt{2\eta\Gamma}\,Y_T)$, and thresholding the current at zero gives the optimal guess for this receiver. Equivalently, the variation distance between the two Gaussian laws is

$$
t_{\mathrm{hom}}=\operatorname{erf}(\sqrt{\eta\Gamma T})
                 =\operatorname{erf}(\sqrt{-\eta\log V}).
$$

At $V=0.99$ and unit homodyne efficiency this is about 0.11274. An optimal binary quantum measurement on the full uncaptured output could extract as much as $\sqrt{1-V^2}=0.14107$, the trace distance of its two pure states. These are predictions for an ordinary detector with a specified physical coupling. For comparison, an independent classical phase $\phi\sim N(0,2\Gamma T)$ applied by $e^{-i\phi Z/2}$ gives the same $V$ and zero predictive bias even if $\phi$ itself is recorded. The detector can distinguish a path-dependent outgoing signal from independent phase noise by reading the signal before the final choice. This comparison does not determine whether a single outcome became actual at that time. [Englert, fringe visibility and which-path information](https://doi.org/10.1103/PhysRevLett.77.2154) · [Jacobs and Steck, continuous quantum measurement](https://arxiv.org/abs/quant-ph/0611067).

This also gives a deadline test for a continuous process. Let $q_s=\mathbb E[R_Z\mid\mathcal F_s]$ under a fixed opening protocol with $\mathcal F_s$ the record through time $s$. A threshold reporter fires at the first time $|q_s|\ge h$ and outputs its sign, or reports null at $T$ if it has not fired. The event and sign are determined at the stopping time. Conditional expectation at that time gives each non-null report signed bias of magnitude at least $h$. If the final choice comes later and that report is portable, the chain bound requires

$$
\Pr(\text{fired by }T)\le \frac{I_{\mathrm{all}}+\epsilon}{h}.
$$

With $h=0.9$ (95% confidence), the 36-edge example without missed detections or drift bounds early reports by 16.04% of trials. The bound applies when the threshold is a calibrated probability for the same later reference sign and the record-making apparatus stays on in the reversal. It does not compare separate apparatus configurations. Repeating this test for different $T$ constrains the claimed time profile of any continuous selection mechanism that publishes such a report.

To reproduce the finite checks, save the linked published PDF as `record-chain-physrevx.pdf` next to the checker and run `python readable_choice_record_check.py record-chain-physrevx.pdf` with NumPy, SciPy and PyMuPDF. The checker matches the shortest-path result against 120 independent linear programs, constructs 60 three-label models, computes feasible analyzer angles and parses the table from the published PDF.

The experiment targets a specific causal account of a detector result. A readable early trace, portable predictive power, and conditional no-signaling must coexist with the observed ability to reverse the detector. A violation gives a way to falsify that combination. To turn the repo's gravity or noise hypothesis into a physical process, it would need a coupling and a reporter with predictions for the opening bias and the loss of reversal coherence on the same trials.
