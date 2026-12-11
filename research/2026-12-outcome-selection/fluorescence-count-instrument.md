# Identical fluorescence click records can carry different quantum phase

A detector can report a spin value from photons collected over time. In Todaro et al., applying two different decision rules to the detector records gave an average duration of $46\,\mu\mathrm{s}$ at the best adaptive operating point and $125\,\mu\mathrm{s}$ at the best fixed count threshold. The reported errors were $0.09\%$ and $0.12\%$. Reading the published histograms gives $0.1191\%$ for the best total-count rule, and shows why a stable-rate photon model misses most errors. I also derive a physical control that changes recoverable phase while keeping the full distribution of click times and the reported spin value unchanged in an ideal cycling readout. [Todaro et al., experiment](https://doi.org/10.1103/PhysRevLett.126.010501), [NIST PDF with vector count histograms](https://tf.nist.gov/general/pdf/3089.pdf).

## The evidence for each reported result accumulates in the record

The detector is a superconducting nanowire inside the ion trap. The bright ion has an optically driven cycling transition. The dark ion is shelved. The authors saved arrival times and used the first $50\,\mu\mathrm{s}$ to herald preparation. The count histogram is for the next $125\,\mu\mathrm{s}$, with $100{,}000$ trials reported for each preparation. I reconstructed the bright and dark count distributions from the vector bar positions on the published log scale. The estimated raw totals are $99{,}782$ and $99{,}836$, consistent with small figure rounding. I normalized each histogram separately as a point estimate. The individual time tags are absent from this figure. [Todaro et al., Fig. 3 and readout analysis](https://tf.nist.gov/general/pdf/3089.pdf).

| Quantity from the displayed histograms | Figure estimate |
| --- | ---: |
| Bright incorrectly called dark at a threshold of six counts | 0.1523% |
| Dark incorrectly called bright at the same threshold | 0.0859% |
| Average with equal priors | 0.1191% |
| Average for any optimal rule using just the total count | 0.1191% |
| Prediction for independent, stable Poisson rates fitted by the two count means | 0.00508% |

The optimal rule computed independently in each count bin agrees with the threshold between five and six. The stable Poisson model understates the error by a factor of about $23.5$. The original experiment identifies off-resonant optical pumping and imperfections in the bright cycling transition as sources of the rare tails. These effects matter well before one interprets a report time as the time of an additional physical event. The two reported operating points use different decoder criteria on the same acquisition. This analysis does not fit the state-switching dynamics from the count histogram alone.

For a separate phase test, let $L_B(n),L_D(n)$ be the probabilities of count $n$ from the two eigenstate preparations. Start with an equal-amplitude state entangled with an isolated reference. Positivity of the instrument's conditional joint output bounds the retained bright–dark phase relative to the input scale by

$$
V_n\le \frac{2\sqrt{L_B(n)L_D(n)}}{L_B(n)+L_D(n)}
      =2\sqrt{p_n(1-p_n)},\qquad
p_n=\frac{L_B(n)}{L_B(n)+L_D(n)} .
$$

Use the matched off-diagonal element of the final spin and reference, with zero contribution from leaked components. The probability-weighted cap is $\sum_n\sqrt{L_B(n)L_D(n)}$, approximately $0.0503$ for the displayed count-only histograms. At exactly five counts the figure-based conditional cap is $0.887$, while at six counts it is $0.813$. Those are bounds from classical outcome likelihoods, not measurements of the remaining phase. If the exact arrival times or another physical record are retained, these finer records can further reduce the available phase. A weak short readout can deliberately increase the population of genuinely ambiguous records for a more sensitive phase test.

## A matched-click test of a physical carrier

Consider a stable two-state readout with bright projector $P_B$, conditional optical emission rate $\lambda$ and total monitored fraction $\eta$. Put $b=\eta\lambda$. Let an auxiliary reference supply rate $\nu>0$, either in an orthogonal mode or in the same mode as the detected light. Let $\xi\in[0,1]$ be their calibrated mode overlap, with the reference phase in quadrature with the observed state-dependent amplitude. In a Markov linear-scattering model the observed click instrument has Kraus amplitude operators

$$
J_1=\sqrt{\nu}\,I+i\xi\sqrt b\,P_B,\qquad
J_2=\sqrt{(1-\xi^2)b}\,P_B.
$$

The detector counts either mode without resolving it. The conditional rate operator is

$$
J_1^\dagger J_1+J_2^\dagger J_2=\nu I+bP_B ,
$$

independent of $\xi$. The missed-emission amplitude is $\sqrt{(1-\eta)\lambda}\,P_B$. The infinitesimal no-click operator before that missed-emission correction is $I-(\nu I+\lambda P_B)dt/2$. These operations sum to a trace-preserving map to first order. The coherent reference also adds a deterministic diagonal phase in the unconditioned evolution. This can be calibrated and compensated and has no effect on the visibility comparison.

For a record with $n$ clicks through $t$, the bright–dark log likelihood ratio is

$$
\log(L_B/L_D)=n\log(1+b/\nu)-bt .
$$

It also holds for records stopped by a decoder at the same first-crossing rule in both setups, since that rule uses only the observed clicks and elapsed time. The same rate populations give the same first-passage distributions and report errors for every rule. These statements assume the label stays fixed, no dead time at the relevant scale, and a linear phase-stable emission mode. The pumped ion data provide scale and a test of that stability premise. They do not realize the two proposed instruments by themselves.

The cross term for a click is $\nu+i\xi\sqrt{\nu b}$, while the probability-amplitude geometric mean is $\sqrt{\nu(\nu+b)}$. Across intervals with no registered click, missed fluorescence reduces the cross term relative to the no-click likelihood benchmark by $\exp[-(1-\eta)\lambda t/2]$. Here $t$ is the cumulative interval duration. With calibrated phase correction the retained phase of the normalized conditional state is

$$
V(t,n)=2\sqrt{p(1-p)}\,
       \exp[-(1-\eta)\lambda t/2]\,
       \left(\sqrt{\frac{\nu+\xi^2 b}{\nu+b}}\right)^n ,
\quad p=\frac{L_B}{L_B+L_D}.
$$

Here $V$ is the transverse phase associated with the equal-prior reference state. For imperfectly matched stable rates one can use the calibrated likelihoods of each receiver rather than infer $p$ from the nominal setting.

An orthogonal-mode background, $\xi=0$, multiplies the additional retained phase per click by $\sqrt{\nu/(\nu+b)}$. A coherent quadrature reference in the detected mode, $\xi=1$, gives that factor equal to one. At the approximate bright/dark mean count ratio of the displayed histograms, the former factor is $0.176$ per click and about $0.031$ after two. This is an illustrative stable-rate comparison. The histogram's means do not identify the actual background mechanism or unobserved fraction $\eta$. The quoted nanowire efficiency is for light incident on the detector, not the collection fraction of all emitted photons. [NIST detector characterization](https://www.nist.gov/publications/state-readout-trapped-ion-qubit-using-trap-integrated-superconducting-photon-detector).

The decisive control would keep the ion–field coupling fixed and vary the reference overlap only after the field has left it, using a probe with sufficient phase-coherent scattering and a calibrated optical path. Calibrate both branch arrival-time distributions and the efficiency of collected and missed channels. Compare recovered spin–reference phase at the same confidence and click history. A genuine exact projection of the bright–dark value before those measurements has already erased the targeted phase, so changing downstream mode overlap cannot recover it. An additional independent exact selection clock of rate $\gamma$ acting for time $t$ would multiply both predicted phases by $e^{-\gamma t}$. Holding the count statistics fixed prevents the decision rule from absorbing differences in the phase comparison. The experiment would identify how much of the phase loss is tied to how photons become indistinguishable at the receiver. The process that produces the final detector event itself remains open.

## Reproduce

Pass the NIST PDF to the verifier.


```text
python fluorescence-count-instrument.py 3089.pdf
```

The verifier uses PyMuPDF, NumPy and SciPy. It reads the vector histograms and checks the count-matched coherence formula against explicit Kraus evolution for 500 synthetic photodetection histories.
