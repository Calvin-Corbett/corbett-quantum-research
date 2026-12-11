# Can a detector report errors before choosing the stored value?

A trapped-ion device can read out seven auxiliary ions by fluorescence, cool the array again, and continue to use its data ions. I used the published process matrices to bound a proposed extra sharp decision on a **neighboring data ion** during that procedure. The averaged matrix permits at most about 8.1% computational-basis selection or 11.4% sharp selection with an arbitrary basis, under the channel model below. Separately, the Steane code gives a way to keep the public syndrome fixed and turn the auxiliary circuit into either a sharp logical measurement or an eraser, by choosing how to read one remaining auxiliary bit after the other readouts are complete. [Postler et al., Fig. 2 and Appendix E](https://doi.org/10.1103/PRXQuantum.5.030326) · [Archived data and circuits](https://doi.org/10.5281/zenodo.10390470)

## What the fluorescence data can constrain

The archived Fig. 2c and Fig. 14 matrices describe single-ion data tomography during a full midcircuit measurement package. The procedure shelves the data ions, measures the auxiliary ions by amplifying fluorescence on a camera, and cools the array and restores the data encoding. The data-ion matrices are averaged over the ancillary outcomes. They constrain an extra selection on an affected data ion only if its quantum information is lost to a reference at that point, with no coherent copy available to the subsequent decoder. [Postler et al., Sec. III, Appendix C and Fig. 14](https://doi.org/10.1103/PRXQuantum.5.030326)

Use normalized Choi operator $J=(I\otimes\mathcal E)(|\Phi\rangle\langle\Phi|)$ with blocks $A,B,C$ in the input computational basis, where $B=\mathcal E(|0\rangle\langle1|)/2$. If a fraction $q$ first projects the stored ion in that basis and subsequently undergoes any local recovery, that part contributes zero to $B$. For a midcircuit event the relevant basis is the input pair as carried forward by the calibrated controls. A rotation that mixes that pair changes the effective selection basis. A positive residual block matrix satisfies $2\|B\|_1\le\operatorname{Tr}(J_{\rm residual})=1-q$. One proof factors the two diagonal blocks of a positive matrix as Gram matrices and bounds the trace norm of their cross term by Cauchy–Schwarz. The fixed-basis ceiling is

$$
q_Z\le1-2\|B\|_1.
$$

If the proposed early selection can use any basis, its Choi contribution is separable under the same no-coherent-copy premise. Its partial transpose is positive. The smallest partial-transpose eigenvalue of a normalized residual two-qubit state is at least −1/2, by the Schmidt decomposition and convexity. Therefore $q_{\rm sharp}\le1+2\lambda_{\min}(J^{T_{\rm in}})$ whenever that eigenvalue is negative.

The archive gives $2\|B\|_1=0.918656$ and $\lambda_{\min}(J^{T_{\rm in}})=-0.443159$ for the mean matrix. Using the seven individual archive matrices gives computational-basis ceilings of 4.96–10.86%. The mean fixed-basis ceiling is saturated as a positive-block decomposition of the archived matrix. If $B=USV^\dagger$, the residual with diagonal blocks $USU^\dagger$ and $VSV^\dagger$ is positive, and the subtracted diagonal blocks are themselves positive with equal trace. These are central values. The published matrices are rounded, so exact trace preservation and per-entry confidence intervals cannot be inferred from those digits. The bound concerns the physical ion in the calibration and cannot be read as a logical-code collapse rate. [Process-matrix data](https://doi.org/10.5281/zenodo.10390470)

The logical data in Fig. 4 are a separate check. After one full cycle their fidelities for the two published inputs $|0_L\rangle$ and $|+_L\rangle$ are 0.8223 and 0.6696. Even a constant-output channel could reproduce these two numbers. It would prepare a state with Bloch components $z=0.64455$ and $x=0.33915$, of norm 0.72833. The two fidelities alone therefore cannot certify that an arbitrary logical input or an entangled reference survived the cycle. [Fig. 4 data and circuit archive](https://doi.org/10.5281/zenodo.10390470)

## Keep the public error bits and choose what the remaining meter reads

In the bit-flip half of the Steane procedure, data control an auxiliary block through seven transversal CNOTs. The apparatus prepares that auxiliary block in $|+_L\rangle$ and measures it in the computational basis. With classical row supports $H=(1357,4567,2367)$, let $\mathcal C$ be the binary span of the three rows. Logical codewords are uniform sums over $\mathcal C$ or $\mathcal C\oplus1111111$. For an auxiliary bit string $y$, the three error bits are $Hy$, and a logical parity bit can be taken as $y_3\oplus y_5\oplus y_6$. A data bit-flip pattern $e$ shifts the auxiliary syndrome by $He$. The unflipped syndrome is zero for both logical inputs and both logical auxiliary states. [Postler et al., Figs. 1 and 5–7](https://doi.org/10.1103/PRXQuantum.5.030326)

The proposed change is to apply an 11-CNOT permutation within the auxiliary block **before** any of its fluorescence readouts. The following assignments use the original bit values on the right and run from top to bottom.

| Output wire | XORs into that wire | Result |
|:---|:---|:---|
| 1 | 3, 5, 7 | First syndrome bit |
| 4 | 5, 6, 7 | Second syndrome bit |
| 2 | 3, 6, 7 | Third syndrome bit |
| 6 | 3, 5 | Logical meter bit |
| 3, 5, 7 | None | Three independent uniform bits |

The last three unchanged wires are in a uniform superposition independent of the logical bit. Read them and the three syndrome wires and keep their classical records. With the known Pauli frame for a correctable error, the unmeasured seventh wire now carries precisely the original auxiliary logical state toggled by the data logical value. The checker verifies this on the complete computational expansions of both logical values and all 128 bit-flip masks. For higher-weight errors the factorization still holds, but an error mask may be misidentified by the standard decoder. The 11-gate proposal is a readout construction. It requires physical pulse calibration, and no fault-tolerance claim is made for the added circuit.

Let the auxiliary logical meter start in state $\rho_A$ independent of data and reference, with $z_A=\mathrm{Tr}(Z\rho_A)$. After the first six outcomes are amplified, there are two readout settings for the final wire.

- In the $Z$ basis, its outcome has $P(0|i)=[1+(-1)^i z_A]/2$ for definite data value $i$. With equal priors it guesses the data bit with probability $(1+|z_A|)/2$. At $z_A=1$ this is a sharp logical measurement. If the auxiliary state is pure, the phase surviving in the logical data after that last readout and optimal phase correction is $\sqrt{1-z_A^2}$. For a mixed auxiliary it is $2|(\rho_A)_{01}|$.
- In the $X$ basis, each outcome has the same probability for both data values. That measurement gives the data a known sign, since $\langle\pm|X^i=(\pm1)^i\langle\pm|$. A local phase correction restores the logical qubit. This holds with an arbitrary mixed initial auxiliary state and even if its purification remains unread. The previously amplified six records remain valid.

Thus even when $z_A=1$, the same auxiliary-to-data interaction and identical first six classical records leave available either a perfect readout of the data value or complete logical recovery. The operational difference is the last meter basis. The camera still performs a strong measurement of the selected auxiliary observable through photon scattering. Any account claiming that this amplification already made the **data** value definite must predict why a local phase correction chosen after the first six records could restore a correlation to an untouched reference.

## Test for an irreversible choice at the first amplification

Prepare a Bell pair between an isolated reference and the logical data block. Set $z_A=1$ so that the deferred meter could reveal the stored value perfectly. After the first six records are sealed, choose the final wire measurement independently. Use the $Z$ trials to calibrate the data-value response and the $X$ trials to measure corrected Bell fidelity. Keep the syndrome, gauge and final detector records for every attempt. If a fraction $q$ had already received a sharp logical decision during the first stage, the corresponding Bell overlap after the $X$ correction could be at most $1/2$. An observed corrected overlap $F$ would give $q\le2(1-F)$, with losses incorporated in the attempted-trial instrument or reported as a calibrated acceptance model. To detect accumulation with the number of actual records, repeat the six-record half-cycle with fresh auxiliaries and the same late-choice schedule before comparing Bell fidelities. This tests what can make a real detector record decide the data value while holding the previously published error information fixed.

Run `python steane_record_basis_check.py steane-csv.zip` with NumPy. The script verifies the archive digest, the Choi inequalities and mean fixed-basis saturation, the two logical-fidelity counterexample and the separated meter on complete codeword supports and 48 mixed auxiliary states. [Source archive](https://doi.org/10.5281/zenodo.10390470)
