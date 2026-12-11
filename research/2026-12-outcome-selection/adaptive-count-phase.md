# Can a receiver's click confidence locate an irreversible choice?

**Result.** The vector figure in an adaptive photon-counting experiment encodes 16,384 individual four-way confidence estimates. Decoding it gives 95.43% correct highest-score decisions and 91.56% mean highest reported score for the displayed optical run. This is a measure of how well the receiver inferred its input label. Whether the detected event also erased the relative phase is a different observable. A protected-reference test gives a record-by-record prediction for phase survival, including when a registered avalanche could have been due to either a photon or a dark count. [Burenkov et al.](https://doi.org/10.1103/PhysRevLett.128.040404)

## Recover the score of each displayed measurement

The experiment sends four phase-shifted coherent pulses with equal representation. During each 32.7 μs symbol, an adaptive displacement tries to cancel the currently most likely pulse at a photon detector. A click can change the chosen displacement. Silence also changes the probability weights, since the hypotheses predict different click rates. The detector reports individual click times. It assigns its final symbol after using the timing and the known feedback schedule. The paper reports 2.68 mean incident photons per symbol and 74.5% total detection efficiency in this example. [Accepted manuscript, Figs. 1 and 2](https://link.aps.org/accepted/10.1103/PhysRevLett.128.040404)

The three panels in Fig. 2 contain separate vector rectangles for the prepared symbol, experimental reconstruction, and simulated homodyne reconstruction. Under the reported linear color rule, the decoded weights for a pixel with red, green and blue components $(r,g,b)$ are

$$
 (p_0,p_1,p_2,p_3)=
 \left(1-\frac{r+g+b}{2},\,\frac{r+g-b}{2},\,\frac{g+b-r}{2},\,\frac{r+b-g}{2}\right).
$$

The checker verifies the matching grids, recovers 4,096 prepared instances of each symbol, and tests the display's eight-bit color quantization. We allow a conservative allowance of 0.0031 in each decoded component, assuming the reported color rule followed by rounding. Small negative values of at most about 0.002 in the inverse display are consistent with this rounding. All 16,384 highest-score decisions in the experimental image are stable under the allowance.

| Displayed panel | Correct highest-score labels | Mean highest score | Mean score of the prepared state |
| --- | ---: | ---: | ---: |
| Experimental photon counting | 95.43% | 91.56% | 88.52% |
| Simulated homodyne | 89.70% | 90.24% | 85.41% |

Among 7,397 experimental pixels guaranteed to remain within the 0.90–0.95 highest-score bin under that rounding allowance, the mean decoded score is 0.9168 and the observed classification success is 0.9796. The manuscript reports a 4.7% error rate for the image, in agreement with the approximate error scale of the 4.57% obtained here. Its numerical analysis reports a mean score for the prepared state of 0.874(1) and a calibration figure based on all components, while the values above come from the display and the protected bin uses the highest component. The original timing data and native vectors are absent from the image. The display discrepancy survives simple color rounding. Matching the rendered scores to the original analysis would require the native records. These checks concern the displayed sample and do not establish calibration of the underlying receiver at other times.

## Measure the missing part of the click instrument

Retain the same four-guess controller but prepare two of its optical inputs coherently, with a protected two-level reference that carries their relative phase. For a given pair of inputs $i,j$, the initial state is $(|0\rangle_R|\alpha_i\rangle+|1\rangle_R|\alpha_j\rangle)/\sqrt2$. The conditional optical displacement is the same for both alternatives along any given prior detection record. In the monitored port let $\beta_i(t)$ and $\beta_j(t)$ be the two complex displaced amplitudes. Model dark counts as an independent rate $d$ that produces the same registered pulse and acts as the identity on the optical branch label. Omit detector dead time and other optical modes apart from a calibrated pure loss, or measure and explicitly include them.

At a reported click the two indistinguishable physical alternatives give the map $\rho\mapsto D_\beta\rho D_\beta^\dagger+d\rho$, with $D_\beta=\operatorname{diag}(\beta_i,\beta_j)$. Its diagonal click factors are $\lambda_i=|\beta_i|^2+d$ and $\lambda_j=|\beta_j|^2+d$. Its off-diagonal click factor is $\beta_i\beta_j^*+d$. These follow from summing the two unobserved alternatives as completely positive maps. The no-click likelihood changes the two populations and multiplies the coherence magnitude by the geometric mean of its monitored survival factors. Lost optical modes contribute their coherent-state overlap.

Let $p$ be the reference population in state $0$ conditional on the full record, measured with calibrated populations. For a pure-loss receiver of efficiency $\eta$, equal-energy coherent inputs of mean photon number $\mu$, difference of optical phase $\Delta$, and recorded click times $t_k$, the expected conditional Ramsey visibility is

$$
 V=2\sqrt{p(1-p)}\,
 \underbrace{e^{-(1-\eta)\mu(1-\cos\Delta)}}_{\text{unobserved optical modes}}\,
 \prod_k
 \frac{|\beta_i(t_k)\beta_j(t_k)^*+d|}
 {\sqrt{(|\beta_i(t_k)|^2+d)(|\beta_j(t_k)|^2+d)}} .
$$

The magnitude is invariant under a later known phase correction on the reference. With $d=0$ each nonzero click factor has modulus one after division by the geometric mean, even during adaptive displacement. With identical intensities and opposite amplitudes, one unresolved registered click multiplies phase visibility by $\big||\beta|^2-d\big|/(|\beta|^2+d)$. The corresponding click does not favor either population. In that regime an unresolved dark count and a real photon predict opposite relative phases and can erase the averaged reference phase even when the click contains no source information. The comparison needs independent measurements of dark rate, leakage, detection dead time and outgoing optical loss before attributing lost phase to a physical choice.

## Benchmarks for an actual phase measurement

Let $P_i(r),P_j(r)$ be record distributions for the two classically prepared optical inputs, under the same controller. Positivity of the conditional reference matrix bounds the average visibility after record-controlled phase correction by $\sum_r\sqrt{P_i(r)P_j(r)}$. This bound holds before assuming the optical-loss model or the dark-count model. Replacing the full record by its final decision label $h$ only increases the overlap, by Cauchy–Schwarz within each decision class. Thus the empirical decision matrix gives an upper scale for recovery even when the native click histories are unavailable. For the rendered experiment the decision overlap is 0.1006 for symbols $(0,1)$, 0.0542 for $(0,2)$ and 0.3897 for $(1,2)$. Under the additional pure-loss calibration the corresponding scales become 0.0508, 0.0138 and 0.1968. They are plug-in estimates from the displayed counts, not statistical bounds with coverage. A phase test before the final decision also uses less of the pulse, so the remaining coherent output modes need to be captured or erased in that test.

To bound an additional event in a specified record class, suppose that a fraction $f$ of runs in that class already had their reference phase erased in the label basis and later operations did not re-entangle the reference with that label. Measure $p$ and $V$ by reference population and phase scans. Set $m=\min(p,1-p)$. The sharp constraint is $f\le1-t_{\min}$ with

$$
 t_{\min}=
 \begin{cases}
 V,& V/2\le m,\\
 m+V^2/(4m),& V/2>m .
 \end{cases}
$$

The compatible endpoint $m=0$ has $V=0$. To derive the formula, subtract a diagonal positive component from the conditioned density matrix. In the remaining matrix the product of the two diagonal entries must be at least $V^2/4$. Minimizing their sum gives equal entries when feasible and saturates the smaller population otherwise. This is the known two-level coherence weight of the reconstructed state, here applied to the hypothesis that a physical detector click erased the reference phase. [Bu, Anand and Singh](https://doi.org/10.1103/PhysRevA.97.032342) [Yao, Li and Sun, single-qubit coherence weight](https://doi.org/10.1103/PhysRevA.102.032406)

A direct test uses matched prefix records. On separate runs halt after a predetermined duration, or after the first registered click, and collect the remaining optical field in a calibrated phase eraser. Keep both eraser outputs, including no-click and missed-collection records. Measure $R$ in phase and label bases and compare with the instrument prediction. A companion run keeps the entire optical receiver schedule fixed and bins the final reference data by the number and timing of clicks. This tests a claim that a specific detector event physically selected one alternative, while the classical probability record calibrates what that event revealed. The Burenkov experiment supplies the classical reconstruction and real adaptive count receiver. The coherent-reference comparison is prospective.

The colleagues' [clock-refinement audit](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/b5d7469fc721366f2c5fcf69780d7714fc3c71c0/research/2026-12-11-gravitational-selector/born-race-refinement-and-causality.md) derives weight-proportional hazards from a physical refinement assumption and independent clocks. The adaptive receiver calibrates an instantaneous count hazard through optical interference with a controlled reference. Even exact counting statistics leave the off-diagonal update to be verified. The same count rate can arise from different mixtures of photon absorption and receiver noise.

The [verification script](adaptive_count_phase_check.py) checks the accepted-manuscript PDF by hash and decodes all three grids at identical positions. It checks the masked photon-count update against density-matrix multiplication for 500 seeded examples with random complex amplitudes and unresolved dark events. It requires Python, PyMuPDF and NumPy.
