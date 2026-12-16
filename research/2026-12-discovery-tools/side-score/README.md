# Can two ordinary calibration readings exclude a single concentrated record?

**16 December 2026. Yes, within the vector-support premise.** The [previous test](../first-event/README.md) used the average error on three nominally dark ports. Even with no information about those errors, the receiver's ideal side score of 10/11 forces at least 5.2525% of the squared norm outside the largest port on average. This rules out even 99% average concentration. The argument concerns a hypothetical coherent input. It does not predict simultaneous observed clicks.

## 1. Novel work and ideas

Receiver-specific audit for review, priority unknown. Calvin directed the research. ChatGPT chose the observable and derived the reduction. The modular tool recovered the rational function from polynomial queries. No training.

### Observable and assumptions

Use the [same side score](../port-audit/README.md) b = (Pr(R|A)+Pr(L|C))/2. Score one for the indicated port and zero otherwise, including losses, indecision or timeouts. Inputs A,B,C are orthonormal. Assume the same input-independent distribution of apparatus conditions λ and a fixed linear isometry at each λ on the entire input space. Persistent disjoint port projections then induce positive effects summing to at most identity. Use ordinary ensemble calibration for the two basis readings.

Let s=(A+B+C)/√3. Define ε as the mean over λ of one minus the largest single-port squared norm on s. The maximizing port may vary from run to run. This is a mathematical concentration criterion. It is not a count error rate. A separate variable deciding which branch is actual escapes it.

| Assumption on s | Largest b from this constraint alone |
|---|---:|
| All norm in one port at every λ except null sets | 78.8675% |
| At least 99% average concentration | 84.4608% |
| No concentration constraint | 100% |

### Reduction and tightness

For each λ group the outputs into two bins, placing L and R in their own bins and putting all remaining weight in the bin of the maximizing port (choose either bin if that port is neither L nor R). This can only increase the calibration score. If necessary exchange A with C and L with R together so the largest port is now in the R bin. The exchange preserves s and the score. Write E for the L bin effect, D=diag(−1,0,1), P=|s⟩⟨s|. Then tr(EP) ≤ ελ and the grouped score equals (1+tr(ED))/2.

For t>0 maximize tr[E(D−tP)] over 0≤E≤I by taking the positive spectral projector. D−tP has exactly one positive eigenvalue x. Its determinant is positive and trace negative, and its characteristic polynomial gives

    x³ − x + t(x² − 1/3) = 0
    t = x(1−x²)/(x²−1/3),   1/√3 < x < 1.
    2b − 1 ≤ x + t ε.

The same t works for every λ, so averaging is valid. A binary measurement with E projecting onto the normalized vector proportional to (1/(x+1),1/x,1/(x−1)) achieves equality. The other effect is I−E. It has the larger weight on s because

    ε(x) = tr(EP) = (x²−1/3)²/(x⁴+1/3)
    b(x) = (1+x+t ε(x))/2.

The leakage increases continuously from zero to 1/3 (differentiate the displayed ratio). These projectors and their endpoint limits attain the entire frontier for b alone. They need not match the full receiver. At zero leakage let t tend to infinity. At b=10/11 rational bracketing gives ε ≥ 0.05252544. An exact dual certificate with x near 0.714 suffices to reject ε≤0.01.

### Control and experimental status

An ordinary projective basis measurement with A routed to R, B to M and C to L has b=1 and three equal components on s. It explains high discrimination without supplying a unique event. The two readings alone cannot establish a new physical cause. Stop here on this observable.

As a scale check, [Fig. 4(b) of arXiv:2208.05879](https://arxiv.org/pdf/2208.05879#page=4) reports diagonal assignments 99.94% and 94.82% for states 0 and 2 in a transmon readout. Relabel their matching outputs R and L. The printed mean is 97.38%. **Conditional calculation only.** If these were unconditional true probabilities on the specified ideal inputs with the same apparatus distribution, x=0.835 forces ε above 16.20%. The authors discuss a discard rule in one reconstruction method and also describe a neural classifier. The published summary does not establish our complete trial accounting, input independence, preparation bounds or the coherent-input premise. This is a different apparatus and a final assignment, with no evidence that it records this receiver's first port. No empirical exclusion claimed. See [comparison.py](comparison.py) and [output](results/comparison.txt).

For a hypothetical fixed-deadline receiver test randomize A or C privately with equal probability. Bound all systematic score shifts by 0.01 in either direction, including preparation, state leakage, drift and scoring bias. Count missed events as failures. Comparing 0.845 and 10/11 gives an effective gap g=10/11−0.845−0.02. A midpoint decision on 4,738 independent Bernoulli trials gives each one-sided error ≤ exp(−N g²/2) ≤ 0.01 by Hoeffding. This design separates two score regimes only. The systematic budget is unverified. No trial data collected or experiment recommended for selecting among equivalent interpretations.

### Reproduction

Run `bash run.sh` and `python comparison.py` here. [Run output](results/run.txt) matched on two clean executions. All four paired banks missed. The modular search succeeded after 147 queries using the supplied cubic family. SymPy checked the physical polynomial, eigenvector, attainment and rational certificates. The frozen neural scorer selected Z3 tactics for two scalar steps. [Initial failed run](results/failed.txt) preserves an incorrect provisional 82.7% upper check contradicted by the attaining example. The corrected run checks a conservative 84.5% and separately computes the sharp value. The proof rests on the spectral argument, not a trained system's authority.

## 2. Stuff people already did

Literature searched before the calculation, including arXiv full text, web and Semantic Scholar indexed results. No exact receiver-specific expression located. General optimization and measurement randomness are established subjects.

- [Generalized quantum process discrimination problems](https://doi.org/10.1103/PhysRevA.103.062606) covers constrained discrimination. The positive spectral projection is standard quantum hypothesis testing.
- [Senno et al.](https://arxiv.org/abs/2211.03581) and [Intrinsic randomness under general quantum measurements](https://arxiv.org/abs/2203.08624) treat guessing and measurement side information.
- [Quantum randomness beyond projective measurements](https://arxiv.org/abs/2605.18291) studies extremal measurements. The audit allows arbitrary conditional effects but only classical initial apparatus information.
- [Bassi and Ghirardi](https://arxiv.org/abs/quant-ph/0009020) address the broader linear measurement obstruction.

## 3. Just ideas I have

No selector proposed. A distinguishing observation would have to separate a specified additional law from ordinary measurement dynamics. Better calibration alone cannot identify that law.
