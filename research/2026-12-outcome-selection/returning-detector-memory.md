# What must a returning detector remember to keep its first outcome?

**Result.** A returning detector can reproduce its quantum pointer occupations and currents while making the first registered label agree with the pure-input calibrations. The required change is in the state that the detector carries through a return. Adding equal opposing jump traffic to the original, memoryless pointer does not always suffice. A flag recording only that a click happened can fit every first-click statistic and still predict a forbidden later record. In a three-stroke example it predicts a **16%** chance of the ordered labels \(A\) then \(B\), although neither pure input can produce that ordered record. Keeping the **identity of the first label** gives an exact continuous-time repair.

The [earlier loop test](repeated-first-winner.md) established that the first transition of the bare minimum-current process cannot in general be copied into an operational result. This note asks which addition can repair the process while retaining all of its one-time pointer occupations and signed currents. Stochastic jumps conserving prescribed quantum currents and the distinction between a bare trajectory and a registered arrival are prior work. [Dürr et al., Quantum Hamiltonians and Stochastic Jumps](https://arxiv.org/abs/quant-ph/0303056) · [Goldstein, Tumulka and Zanghì, Arrival Times Versus Detection Times](https://doi.org/10.1007/s10701-024-00798-y).

## The calibrations and the target history

The source has stable sectors \(j\), prepared with weights \(p_j\). The pointer is ready in state \(r\) initially and may move between \(r\) and an active channel \(j\). Under a pure source \(j\), let \(r_j(t)>0\) be the ready probability and put
\[
 f_j=(-\dot r_j)_+,\qquad g_j=(\dot r_j)_+,\qquad
 s_j(t)=\exp\!\left(-\int_0^t\frac{f_j(u)}{r_j(u)}\,du\right),\qquad
 z_j=\frac{s_j}{r_j}.
\]
The first-time survival \(s_j\) follows from the pure branch's minimum outward current. Equivalently \(\dot z_j=-g_j z_j/r_j\), so \(0<z_j\le1\). Use piecewise smooth curves and finite intervals on which ready occupations stay bounded away from zero. An active occupation can vanish at a complete return.

For the superposed input, prescribe the usual one-time pointer ready probability and signed outward channel currents
\[
 R=\sum_jp_j r_j,\qquad J_j=p_j(f_j-g_j).
\]
A fixed experiment whose record is independent of relative source phases must have the mixture of the pure-branch calibrated history probabilities. For the first click alone this gives
\[
 S=\sum_jp_j s_j,\qquad D_j=p_j f_j z_j,\qquad Z=S/R.
\]
Here \(D_j\,dt\) is the desired joint probability of a first click in channel \(j\) during \(dt\). The diagonal record assumption applies to the sector-preserving device, with the source traced out and relative phases absent from its classical record. It does not specify what happens when a subsequent control mixes the source sectors.

## Can extra transitions fix a memoryless detector?

Any pointer-only Markov process with current \(J_j\) has outward probability flow \(p_j f_j+K_j\) and inward flow \(p_jg_j+K_j\), where \(K_j\ge0\). Its ready-to-\(j\) rate is \((p_j f_j+K_j)/R\) for every ready trajectory. Thus the first-exit flux from the unmarked fraction \(S\) is \(S(p_j f_j+K_j)/R\). Matching the target forces
\[
 K_j=p_j f_j\left(\frac{z_j}{Z}-1\right).
\]
This condition is necessary and sufficient for the pointer-only rate to give the specified first law and net currents when the resulting intensities exist. It fails whenever a live outward channel has \(z_j<Z\). For instance, drive channel \(A\) out and back, leave \(B\) idle, then drive \(A\) again. During the second outward stroke \(z_A<z_B=1\), so \(Z\) lies strictly in between for a mixed preparation. The required extra flow into \(A\) is negative. A further source of balanced outward and inward jumps increases the already excessive first-exit rate.

## Why a single flag can give the wrong later record

Separate the ready population into unmarked mass \(S\) and previously marked ready mass \(M=R-S\). With minimum aggregate flows, assign outward flux \(D_j\) from unmarked ready and outward flux \(p_j f_j(1-z_j)\) from marked ready. Bring all the reverse flow into marked ready. The rates are the designated fluxes divided by their originating masses when those masses are nonzero. This fits the requested first labels and times, the current, and every one-time pointer distribution.

Now suppose the ready marked state stores only a bit, with a common rate for trajectories whose first marks were different. Use two controlled excursions that return the pointer to ready. First drive \(A\) up to active probability \(a\), then return it. Next do the same to \(B\) with probability \(b\). Write \(p_A=p\) and \(p_B=1-p\). At the end, the probabilities in the marked ready state arising from initial \(A\) and \(B\) records are \(pa\) and \((1-p)b\), respectively. (During the \(B\) loop its previously marked outward flux is zero.) On a third outward \(B\) pulse reaching conditional active probability \(c\), the marked-ready \(B\) flux integrated over that stroke is \((1-p)bc\). A shared marked-ready rate drains the two history classes proportionally. It therefore assigns a probability
\[
 \Pr(\text{first }A,\ \text{later }B)
  =\frac{pa\,(1-p)bc}{pa+(1-p)b}.
\]
For \(p=1/2\) and \(a=b=c=0.8\) this is \(0.16\). The result holds for any smooth monotone time shape of the three outward strokes under the stated aggregate-flow model.

The ordered record has probability zero on both pure inputs. Its effect in any fixed quantum readout must therefore be zero on their span. This follows from positivity even without phase invariance. With imperfect calibration and pure-input probabilities \(\epsilon_A,\epsilon_B\) for that ordered record, the exact upper bound for a coherent input is \((\sqrt{p\epsilon_A}+\sqrt{(1-p)\epsilon_B})^2\). For a phase-randomized preparation it is exactly \(p\epsilon_A+(1-p)\epsilon_B\). An experiment can log the first label and the later pointer label, verify both pure-input rates and independently calibrate the original pointer excursions. A bit-only model subject to the same currents predicts the joint-record discrepancy above.

## The continuous-time repair keeps the label

Keep ready states \(U\) before any mark and \(R_j\) for returns after first label \(j\). Use active states \(C_j\) for an active pointer in channel \(j\). The states \(U,R_1,\ldots,R_k\) all display the same ready pointer value. The following are the actual ensemble probability masses:
\[
 \Pr(U)=S,\qquad \Pr(R_j)=p_j(r_j-s_j),\qquad \Pr(C_j)=p_j(1-r_j).
\]
Use transitions
\[
 \begin{array}{ll}
 U\to C_j:& p_j f_j z_j/S,\\
 R_j\to C_j:& f_j/r_j,\\
 C_j\to R_j:& g_j/(1-r_j).
 \end{array}
\]
Only the first transition from \(U\) writes the label. No subsequent transition can change it. The total outward \(j\)-flux is \(p_jf_j z_j+p_j(f_j/r_j)(r_j-s_j)=p_j f_j\), and the reverse flux is \(p_jg_j\). The one-time occupations, the full current and even its minimum unsigned flow all agree with the original projected pointer dynamics. The finite-variation pure-branch path laws give existence. Their mixture is nonexplosive on finite regular intervals since its expected jump count is \(\sum_j p_j\int(f_j+g_j)\,dt<\infty\). A divergent formal return rate when \(r_j\to1\) acts on a vanishing active population. The intensity need only be defined on occupied states.

The construction is the sequential sampling of the pure-branch path mixture. While unmarked, branch \(j\)'s posterior weight is \(p_js_j/S\). In that branch its calibrated hazard is \(f_j/r_j\). Once a first mark occurs the posterior label is fixed and the detector follows the corresponding branch trajectory. The probability of first label \(j\) by a deadline \(t\) is \(p_j[1-s_j(t)]\). If every pure branch eventually registers a click, the final probabilities are the Born weights \(p_j\). This is also the full history distribution of a model that samples a latent label at the beginning, for controls that preserve the same sectors. Thus these observations do not distinguish latent preparation from selection at the first mark. In a sector-preserving model with label-resolved active states and a live re-exit after each marked return, a common ready memory cannot merge two different marked labels and still enforce both future calibrations. The old source label or an equivalent record must be available to the transition dynamics.

## What makes the repair physical

One ordinary monitored implementation provides separate output channels for the first \(U\to C_j\) jump, proportional to
\[
 L_j(t)=\sqrt{f_j/r_j}\,P_j\otimes |C_j\rangle\langle U| .
\]
The usual no-jump operator on the unmarked source has amplitudes \(\sqrt{s_j(t)}\). Later mark-preserving pointer transitions can be supplied by separate controlled gain and return channels. The construction is an open-system realization of the specified rates. In hardware, regularize rates at exact empty returns and include the corresponding residual probability in the calibration. This implementation supplies a sector-sensitive exposure to a real recording environment and the null backaction, beyond the original Hamiltonian and pointer currents. [Dalibard, Castin and Mølmer, monitored quantum jumps](https://doi.org/10.1103/PhysRevLett.68.580).

The extra information has a measurable cost. Prepare a source and reference Bell pair across \(A,B\), run the two return loops, then attempt coherence recovery without undoing the irreversible first record. At the all-ready deadline each exact first mark leaves that branch with zero \(A\)-versus-\(B\) coherence. The unmarked map's residual off-diagonal, including its probability, is at most \(\sqrt{s_As_B}/2\). The Bell fidelity therefore cannot exceed \((1+\sqrt{s_As_B})/2\) for that record-keeping instrument. The simple coherent null amplitudes and exact projective flags attain the bound. For \(a=b=0.8\), \(s_A=s_B=0.2\) and the ceiling is \(0.60\). The uninterrupted unitary two-loop echo returns the Bell state with fidelity one in the ideal model. The same live pointer ready state and the same calibrated current now have a test of whether a sharp first label was irreversibly recorded.

The physical mechanism established here is a **label-sensitive recording interaction whose record survives the pointer return**. The calculation derives what the calibrated history requires and how an ordinary monitored apparatus can implement it. The law that makes one registered result actual in an individual run remains open.

## Reproduction

Run `python research/2026-12-outcome-selection/verify_returning_detector_memory.py`. The standard-library checker tests the sector-resolved probability balances, integrates pure survival through overlapping smooth strokes, verifies the forbidden joint record from the shared flag, and checks the recovery limits at a ready state.
