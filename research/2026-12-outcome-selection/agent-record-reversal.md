# Can a circuit act on a measurement record and still undo it?

Laux and Cavalcanti implemented a measuring circuit that copied a qubit's basis label into a memory and then used the memory to control another operation. A later setting selected either reading the memory or reversing the entire circuit. I recounted the 400,000 hardware shots. In the simplest circuit, called the Reflex Agent, the action and memory readouts agreed in 46,969 out of 49,032 trials in the read setting. In the separate reversal setting, the component of the recovered correlation that a lasting basis record would erase measured 0.824 out of an ideal 1. Under the calibrated circuit model, this gives a direct constraint on where a record could first become permanent. [Experiment](https://arxiv.org/abs/2609.12527v3) and [released hardware data](https://github.com/lauxj/agent-like-observers-ewfs/tree/0a88471958887f5400137844d223be08c030d495/data/paperdata/real_hardware)

## A record that can act

In the ideal preparation Alice and Bob share $(|00\rangle+|11\rangle)/\sqrt2$. On Alice's side the measuring circuit uses a controlled gate to correlate her system with a memory in the $Z$ basis. The memory controls further reversible gates, including the simple copy to the action bit in the Reflex Agent. The more elaborate circuits implement guessing and betting policies. Alice's setting $x=1$ reads the first memory, and her setting $x=2$ coherently undoes the entire agent prefix and reads the system. Bob measures a reference qubit. These are separate settings. Agreement between the action and memory in the read setting diagnoses the implemented function, while recovered interference in the reversal setting diagnoses its reversibility. Each statistic comes from its own set of shots.

Suppose a proposed first event selects one $Z$ alternative exactly and makes that selection permanent before the later setting. If the Bell preparation and isolation of Bob's arm hold, Bob's conditional states in that subensemble are diagonal in $Z$. Any local operation at Alice's laboratory, including reversal, leaves every state of Bob obtained by conditioning on Alice's output diagonal in that subensemble. A detector whose supposed choice leaves Bob's phase recoverable, or whose record is allowed to be coherently erased with the apparatus, lies outside this permanent-record hypothesis.

## What the reversal measures

The calibrated Bob observables in the paper's sign convention are $B_1=(-Z-X)/\sqrt2$ and $B_2=(Z-X)/\sqrt2$. With $C_{xy}=\langle A_xB_y\rangle$, the reversed circuit therefore measures

$$
V=-\frac{C_{21}+C_{22}}{\sqrt2}=\langle A_2 X_B\rangle .
$$

A permanently projected component gives zero in $V$. Remaining components can contribute at most one in absolute value, since Alice's reported observable has outcomes $\pm1$ and $X_B$ has norm one. Thus a common setting-independent permanent-record fraction $f$ must satisfy $f\leq1-|V|$ for exact calibrated probabilities. This argument uses the Bob phase measurement and the physical meaning of a projected memory label. It is different from treating a CHSH violation as a test of the interpretation of every event. If the forced-record control has transverse magnitude bounded by $r<1$, the corresponding upper bound is $(1-|V|)/(1-r)$.

The raw empirical distributions have small discrepancies with an exact isolated-reference model. I optimized over all qubit distributions within total variation $\delta$ of each observed four-outcome distribution for a setting pair. A distance bound $\delta$ means the fitted probability of any event in that setting can differ by at most $\delta$. The two correlation terms can each change by at most $2\delta$, so the robust witness is $f\leq1-|V_{\rm obs}|+2\sqrt2\,\delta$.

## Exact fit of the proposed record component

Let $D_{a|x}$ denote Bob's subnormalized state coming from the permanent-record component and $Q_{a|x}$ the rest. Impose that $D_{a|x}$ is diagonal positive and $Q_{a|x}$ is positive. Each component has a Bob marginal independent of Alice's later setting, $\sum_a D_{a|1}=\sum_aD_{a|2}$ and likewise for $Q$. The sum of the traces of the two marginals is one. These conditions prevent the later setting from selecting which earlier component occurred. Predicted joint probabilities are $\operatorname{tr}[(D_{a|x}+Q_{a|x})E_{b|y}]$ with $E_{b|y}=(I+(-1)^b B_y)/2$.

Maximizing $\operatorname{tr}\sum_aD_{a|x}$ is a semidefinite program. In this measurement model it is sharp. A diagonal assemblage can be made using a shared classical basis label and conditional output sampling at Alice. Any positive qubit assemblage with a common Bob marginal can be prepared by local POVMs on a purification of that marginal. Bob's calibrated operators are real, so taking real parts preserves positivity, normalization and every predicted probability. This model allows arbitrary local operations and noisy readout at Alice.

| Circuit | Reversal correlation $V$ | Minimum per-setting TV for a fit | Largest record fraction at 1% TV | Largest record fraction at 2% TV |
| --- | ---: | ---: | ---: | ---: |
| Reflex | 0.8241 | 0.281% | 20.42% | 23.25% |
| Guessing | 0.8074 | 0.281% | 22.09% | 24.92% |
| Always 3/4 | 0.7995 | 0.429% | 22.87% | 25.70% |
| Betting | 0.7489 | 0.290% | 27.94% | 30.76% |

The simple robust witness attains the SDP ceiling to the displayed precision for both tolerances. The TV budgets are illustrative sensitivity settings. A confidence bound would require independent calibration. The experiment used one processor, so it did not enforce spacelike separation or independently certify isolation of the settings. The result is conditional on the qubit and local-operation calibration, with the stated allowance for discrepancy. It is also conditional on an exact lasting record in the specified basis. This is compatible with a hidden event that leaves no surviving accessible record, and assigns no evidence for such an event.

## Isolate the physical copy

The decisive control for the apparatus would leave the agent prefix and inverse unchanged while sending a controlled copy of the first memory into a separate register untouched by the inverse. Compare three modes with the same scheduling: an inactive copy, a retained basis copy, and a copy coherently undone before reversal. A retained ideal basis record predicts $V=0$. An ideal controlled inverse restores $V=1$ when the record is coherently undone and no other record survives. Run the forced-record mode to calibrate $r$ and check the readout for $Z$ leakage. This tests whether the information exists outside the operations being reversed. Installing a register that can act within the reversible circuit already occurs in the archived experiment; a separately retained copy during its reversal is the proposed added control.

The data and checker distinguish a measuring device that wrote a working internal memory from a law that forced a single permanent $Z$ result when that memory was written. They leave open what makes a result actual without such a record, and what physical process would make that result persist independently of later control.

Run `python agent_record_reversal_check.py path/to/source.zip` with NumPy and CVXPY with Clarabel. Use the [source ZIP at the pinned commit](https://codeload.github.com/lauxj/agent-like-observers-ewfs/zip/0a88471958887f5400137844d223be08c030d495). The checker verifies its checksum, loads the ten hardware count files without running the authors' code, and tests the SDP on ideal Bell-pair and known dephased controls.
