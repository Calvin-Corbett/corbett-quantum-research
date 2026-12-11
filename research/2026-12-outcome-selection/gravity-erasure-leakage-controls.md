# Calibrating ordinary leakage in a protected-reference gravity test

The [protected-reference erasure proposal](gravity-record-erasure-test.md) compares a coherent gravity-correlated probe with a probe whose record becomes physically classical at a random time. Its first calculation used one loss factor for ordinary inaccessible degrees of freedom. Here the two source paths and two probe paths can imprint four different states on that environment. Independent coherence calibrations can still put a sharp bound on the loss that ordinary branch-dependent dephasing can explain. The bound also shows exactly which calibration assumption is necessary before an anomalous loss can count as evidence about an event.

## 1. Two candidate processes and what the reference sees

Start with an untouched reference $R$ entangled with the source path $A$, and a coherent probe $E$. Index the four joint configurations by $a=(j,z)=(00,01,10,11)$, with source path $j$ and probe path $z$. After the calibrated coherent interaction, write the image in the ideal branch-preserving model as

$$
\frac{1}{\sqrt2}\sum_{j,z} a_{jz}|jj\rangle_{RA}|z\rangle_E |u_{jz}\rangle_U .
$$

The ideal complex amplitudes $a_{jz}$ include the probe state and the calibrated dynamical phases, with $\sum_z |a_{jz}|^2=1$. The unit vectors $u_{jz}$ describe ordinary leakage to inaccessible degrees of freedom $U$. An initially mixed environment can be purified to give this form if it is initially independent of the logical preparation. Correlated phase noise on both masses is allowed. Assume the interaction and unobserved noise preserve each logical configuration during the hold. Check populations and reference readout separately to establish that approximation. For pairs with nonzero ideal coherence, let $h_{ac}$ be the measured matrix element between the corresponding reference-source-probe configurations, divided by $a_{jz}a_{kz'}^*/2$. Both real and imaginary parts are obtained from the two Hermitian quadratures of that matrix element. The reference stays untouched until the final joint correlation measurement.

For ordinary leakage alone $h_{ac}=g_{ac}=\langle u_c|u_a\rangle$. The matrix $G=(g_{ac})$ is positive semidefinite with unit diagonal. In the competing event model a Poisson trigger at rate $\lambda$, or any calibrated time-dependent hazard, produces a physical probe-path mark. The first event projects onto one of the probe values and latches that value. The Poisson example has event probability $q=1-e^{-\lambda T}$ by hold time $T$. The mark distribution at a trigger is the squared norm of the corresponding projected component. With a branch-preserving hold throughout, ordinary leakage and probe pinching commute. Thus

$$
h_{ac}=\begin{cases}
g_{ac}, & z=z',\\
(1-q)g_{ac}, & z\ne z'.
\end{cases}
\tag{1}
$$

The stable classical label and the single real event are premises of this model. In the symmetric probe of the original proposal a definite probe value $0$ changes the source weights to $(p,1-p)$, and a definite probe value $1$ reverses them, for initially equal source weights. This follows from the projected state, with both source alternatives surviving if $0<p<1$. An actual probe mark alone supplies at most partial localization of the source. A sharp source-path event would instead attenuate every term with $j\ne k$, including terms within the same probe sector that (1) leaves alone. With independently calibrated leakage, those terms directly test the stronger claim that the source itself has chosen a path.

## 2. Predict the cross coherence from ordinary controls

Calibrate four ordinary overlaps with one logical path held fixed at a time: the edges $00$–$01$, $00$–$10$, $01$–$11$, and $10$–$11$. For example, a matched hold of the $A$ superposition with $E$ on a single path gives the source coherence on one edge. A corresponding probe Ramsey control with a fixed source path gives the edge on the other axis. Work with complex coherences in a common phase convention. The calibration is for ordinary leakage at the target setting. A matched control or independent characterization must certify that its overlap constraints transfer to the target hold. In particular, a probe Ramsey run in which the hypothesized event can occur already includes its effect and would need a separate ordinary-noise calibration for that edge.

For opposite corners $a,c$, take an intermediate corner $b$ on one of the two routes. Resolving both environment vectors into a component along $u_b$ and an orthogonal component gives

$$
\left|g_{ac}-g_{ab}g_{bc}\right|
\le \sqrt{(1-|g_{ab}|^2)(1-|g_{bc}|^2)} .
\tag{2}
$$

Thus each route gives a disk for the uncontrolled ordinary coherence $g_{ac}$. Their intersection is exact for one opposite-corner coherence when the other is unspecified. To see sufficiency, fix vectors for $a,c$ with the proposed overlap. Each disk condition is the positive-semidefiniteness condition of the corresponding three-vector Gram matrix, along with $|g_{ac}|\le1$. It permits a vector for the intermediate corner with the specified overlaps with $a,c$. Realize the two intermediate vectors using independent orthogonal directions for the residual parts, since their mutual overlap is free. The rank-deficient cases follow by the same Gram construction with zero components on null directions. This is the four-configuration instance of positive matrix completion. [Grone et al., positive definite completions](https://doi.org/10.1016/0024-3795%2884%2990207-6).

Write the two disk centers and radii as $C_b,R_b$. For a nonzero measured $h_{ac}$ and a proposed $q<1$, set $t=1/(1-q)\ge1$. The two tests are

$$
|t h_{ac}-C_b|\le R_b .
\tag{3}
$$

Each is a scalar interval determined by a quadratic inequality. The common interval, mapped back by $q=1-1/t$, is the allowed event range for that measurement and those controls. $q=0$ is ordinary leakage alone. $q=1$ predicts zero cross-probe coherence, irrespective of ordinary leakage.

For a magnitude-only calibration, a pair of lower bounds $|g_{ab}|\ge v$, $|g_{bc}|\ge v$ implies $|g_{ac}|\ge L=\max(0,2v^2-1)$. Together with $|g_{ac}|\le1$, this gives

$$
\max(0,1-|h_{ac}|/L)\ \le\ q\ \le\ 1-|h_{ac}|,
\tag{4}
$$

where the lower bound is zero when $L=0$. The inference can use the strongest independently certified route. No factorization of the source and probe noise is needed.

## 3. Fit both cross coherences with one physical environment

The two opposite coherences $h_{00,11}$ and $h_{01,10}$ can be measured in the same target ensemble with different final readout settings. Testing the disks separately could permit two different hidden environments. Fit a single $G$ using

$$
G\succeq0,\quad G_{aa}=1,\quad
G_{\mathrm{edge}}=g_{\mathrm{edge}}\ \text{from ordinary controls},\quad
G_{00,11}=t h_{00,11},\quad G_{01,10}=t h_{01,10},\quad t\ge1 .
\tag{5}
$$

With at least one nonzero opposite coherence, minimizing and maximizing $t$ gives the sharp allowed interval within the model. Positive semidefiniteness is also sufficient: any feasible $G$ can be represented by environment kets and realized as an ordinary controlled write to them. If the coherence estimates have simultaneous complex error disks, constrain the ordinary edges to those disks. For a target estimate $\widehat h$ with radius $\epsilon$, replace the corresponding equality by $|G_{ac}-t\widehat h_{ac}|\le t\epsilon$. These are convex conditions. A separate check of $h_{ac}=0$ within the uncertainties covers the endpoint $q=1$, which requires ordinary controls to be feasible as well.

For a model example let all four calibrated ordinary edges equal $0.98$, with zero phase, and both measured opposite coherences equal $0.80$. One opposite coherence allows $q$ from $0.13119$ to $0.20$. When both are used, the corresponding opposite entries of $G$ must equal the same real number $x=0.80t$. Split the matrix into sums and differences within the two opposite-corner pairs. The sum block has diagonal $1+x$ and off-diagonal $1.96$. The difference sectors have eigenvalues $1-x$. Thus $0.96\le x\le1$ and the allowed event probability tightens to

$$
0.16667\le q\le0.20 .
$$

These values are hypothetical calibrations and data. In that example ordinary leakage consistent with the controls would give larger cross coherence than the $0.80$ observed. Partial probe pinching would be compatible, while full pinching would also be excluded.

## 4. What the experiment would have to establish

An optical or superconducting circuit analog can benchmark the inference by using a controlled probe interaction and deliberately coupling inaccessible ancillas, then checking the fitted attenuation against a separately set value. Circuit experiments have already used acquired probe information to reverse measurement-induced dephasing, which supports the underlying readout method. [De Lange et al., reversing quantum trajectories](https://arxiv.org/abs/1311.5472).

For the gravity proposal, use the same source/probe branch geometry and hold as in the protected-reference test. Independently bound readout error, branch mixing, and the transfer of ordinary leakage calibrations to that hold. Path-dependent motional leakage, fields from the control pulses, or a shared non-gravitational bath can all change the overlaps. A useful control must match or bound such effects even when the predicted gravitational interaction is changed. The mathematical fit cannot establish that a hardware baseline transfers. Related gravity-measurement proposals likewise require an experiment with controlled masses and interference. [Hanif et al., testing the quantum measurement of gravity](https://doi.org/10.1103/PhysRevLett.133.180201).

Without such transfer guarantees, any pinching strength can be represented operationally by an additional hidden environment that tags the probe path. In particular the observed matrix can be obtained by taking the entrywise product of the old $G$ and the Gram matrix of the hidden tags. The protected reference rules out mimicking successful recovery by preparing a fresh output, and a failed recovery can still result from uncollected ordinary information. These controls constrain that confound in a stated class. Identifying an objective event would require evidence for a physical mechanism beyond this fit.

**Checks.** For 30 seeded complex Gram matrices, independent semidefinite fits reproduced the single-coherence disk endpoints to $1.3\times10^{-8}$ in the reciprocal attenuation. The two-coherence fits included the independently chosen true attenuation and were contained in the single-coherence intervals. The numerical fit also reproduced the analytic $0.98$ example. Direct three-register density-matrix calculations verified the distinct behavior of same-probe and cross-probe reference coherences. No gravitational data are used in these calculations.
