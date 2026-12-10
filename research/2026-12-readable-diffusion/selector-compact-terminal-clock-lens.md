# Refocusing terminal clock bins with a compact positive lens

A finite-duration positive potential can make a literal terminal position measurement recover the release bins. It acts only on detached guides, after their private clock tags and controller words have been written. For the same guide mass and bin scale at which free storage has a nonvanishing copy disturbance, the refocused apparatus has a disturbance tending to zero for every number-preserving terminal receiver.

This extends the [free-output lower bound](selector-dispersive-raw-bin-lower-bound.md) for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Harmonic pulse imaging followed by free expansion is established in matter-wave optics. The construction here uses a moving, compact, nonnegative potential and estimates its error on a whole outgoing Fock state with private tags and coherent feedback. [Asteria et al.](https://arxiv.org/abs/2104.10089), [Dupont et al.](https://doi.org/10.1103/PhysRevLett.126.170402).

## 1. Image all guides at the same terminal time

Use the [quadratic detector and stored-word schedule](selector-dispersive-outgoing-count-passivity.md) with source and initial pointer widths $h$, release spacing $h$, and guide mass $M$. Preserve the same bounded emitter couplings, latency and class of measurable feedback. A guide is detached once its last interaction with the controller is complete. Choose the common terminal time $T_*$ so that every guide has at least a fixed positive time between its archival time $a_j$ and $T_*$. Let $r_j$ be its known aperture edge and put $X=r-r_j$, $P=-i\partial_r$. Let
$$
 t_j=\frac{T_*-a_j}{2+3\pi/2},\qquad \omega_j=1/t_j .
$$
Each guide evolves freely for $t_j$, in the harmonic potential $M\omega_j^2 X^2/2$ for $3\pi t_j/2$, then freely for another $t_j$. All schedules finish at $T_*$, including guides released at different times.

In the Heisenberg equations for $(X,P/M)$, a free interval of length $t$ has matrix $D(t)=\bigl(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\bigr)$. A $3\pi/2$ oscillator rotation at frequency $1/t$ has matrix $O=\bigl(\begin{smallmatrix}0&-t\\1/t&0\end{smallmatrix}\bigr)$. The complete map is
$$
 D(t)OD(t)=\begin{pmatrix}1&0\\1/t&1\end{pmatrix}.
                                                               \tag{1}
$$
The harmonic and free Hamiltonians are quadratic, so this is the exact quantum conjugation of the canonical operators. In particular $U_j^\dagger XU_j=X$. The unitary is a quadratic spatial phase $e^{i M X^2/(2t_j)}$ up to an overall phase. The phase, including its guide dependence, commutes with every position-bin projection. Its second quantization commutes with the raw count projections, irrespective of the number of occupied guides or coherences among them. Thus the ideal lens restores the literal retarded release positions at readout, and its remaining phase leaves the trace-distance disturbance of the count copy invariant.

## 2. Truncate the lens to a finite moving region

Choose $0\le\chi\le1$ smooth, equal to one on $[-1,1]$ and zero outside $[-2,2]$. In the physical oscillator window use
$$
 V_j^{(R)}(t,x)=\frac{M\omega_j^2}{2}
            (t-x-r_j)^2\chi\bigl((t-x-r_j)/R\bigr).
                                                               \tag{2}
$$
The potential is nonnegative and supported within $2R$ of the moving guide center $x=t-r_j$. It acts only on the indicated detached guide. It has bounded one-particle norm at each fixed resolution. The free laboratory dispersion and the added potential are positive, and the earlier guide gaps still suffice for the lower energy bound of the source and record-writing pulses.

There are two state comparisons. First compare the physical device to one with zero spatial curvature before archival and the same physical compact lens after archival. Once a guide is detached, its post-write spatial unitary commutes with the remaining source and controller terms. It can be factored out of the active-guide estimate, exactly as the common free propagation was in the [full-field comparison](selector-dispersive-outgoing-count-passivity.md#1-keep-the-detached-field-in-the-comparison). The cost in vector norm is $C_T/(Mh^{3/2})$, retaining the detached field and any input reference.

For the second comparison, apply the compact and ideal harmonic schedules to the fully chiral archive state $\Psi_{\rm ch}$. The schedules for the individual guides can be regarded as one-particle evolutions with an identity segment before time $a_j$, since each archive unitary commutes with every subsequent operation on the live apparatus. Put $\Sigma=h+1/(Mh)$ in fixed units. At any intermediate time of an ideal lens schedule, a particle's position is conjugated to $A_j X+B_j P/M$, with $|A_j|+|B_j|\le C_T$. The times $t_j$ lie in a fixed compact interval in $(0,\infty)$.

For any fixed nonnegative integer $m$, the ideal evolution of $\Psi_{\rm ch}$ has a uniform norm bound for the sum of the position moments of degree $m+2$ on the detached guides, of order $C_{T,m}\Sigma^{m+2}$. To obtain it, start with the [derivative envelope for the chiral archive](selector-dispersive-outgoing-count-passivity.md#2-bound-a-copy-of-the-raw-terminal-positions) and apply it through spatial derivative order $m+2$ in one real coordinate. Each differentiated real source factor has integrated absolute cost $C_k h^{-k}$, and the same order bounds derivatives of the aperture weight and translated Gaussian, after enlarging the Gaussian envelope. Virtual pair factors and the gates at fixed tags and slots remain independent of the real coordinate being differentiated. The support has $|X|\le3h$. In the normalized operators $X/h$ and $hP$, every word of length at most $m+2$ is bounded on the state by the same integrated envelope, since their commutator is the constant $i$. Expanding $(A_jX+B_jP/M)^{m+2}$ therefore supplies the factor $\Sigma^{m+2}$. The sum over particles contributes at most a factor $n$ in the $n$-particle norm. The squared norms are summable with the complete-history $1/n!$ measure. This gives the moment bound without a particle-number cap and uniformly in bounded measurable feedback.

On each active oscillator interval the potential difference is bounded pointwise by $C_T M |X|^{m+2}/R^m$. Taking the norm on the ideal reference state, summing its one-particle terms and integrating Duhamel over the bounded storage time gives
$$
 \|\Psi_{\rm compact}-\Psi_{\rm harmonic}\|
       \le C_{T,m} M\Sigma^2(\Sigma/R)^m.                    \tag{3}
$$
Here both vectors use the chiral pre-archive dynamics. All changes to the actual lens take place after the word writer has detached, so neither comparison introduces a new feedback latency.

Combine the two vector comparisons, trace out the private tags, and then use (1) and the [chiral private-tag bound](selector-many-count-private-clock-records.md). A count pinching is contractive, so the change in its trace-distance disturbance under a state perturbation is at most twice the trace distance of the two inputs. With $\rho_{\rm lens}$ the physical terminal state and $\mathcal D_\Delta$ the raw count pinching, in the number sectors available to the receiver this gives
$$
 d\bigl(\rho_{\rm lens},\mathcal D_\Delta\rho_{\rm lens}\bigr)
 \le C_{T,m}\min\!\left(1,\frac h\Delta+
              \frac1{Mh^{3/2}}+M\Sigma^2(\Sigma/R)^m\right).
                                                               \tag{4}
$$
The bound holds for the full outgoing train together with the accessible feedback registers, emitter and reference. It concerns terminal optical tests that preserve the total detached particle number.

For example, take $M=h^{-7/4}$, $\Delta=h^{3/4}$, $R=h^{1/2}$ and $m=4$ in fixed units. Then $Mh\Delta=1$, $\Sigma=O(h^{3/4})$, and the cutoff term is $O(h^{3/4})$. The other two terms are $O(h^{1/4})$. At these scales the [free-guide lower bound](selector-dispersive-raw-bin-lower-bound.md) supplies a nonvanishing disturbance on a scalar source, while the compact lens gives $O(h^{1/4})$ on the same source and on the wider bounded-source class. Its spatial support shrinks and the sufficient peak potential scale is $O(h^{-3/4})$.

## 3. Timing and strength tolerances

A perturbed quadratic schedule can have terminal position $A_j X+B_j P/M$ with $|A_j|\le C_T$ and $\sup_j|B_j|\le\beta$. At fixed private tag $q_i$, the position relative to the tag is the sum of this expression and $r_j-q_i$. On the release support, $|r_j-q_i|\le3h+|r_i-q_i|$. The enlarged conditional Gaussian envelope therefore controls the squared position relative to $q_i$ by the same argument as for free terminal propagation, with effective length $h+\beta/(Mh)$. Integrating the truncated inverse-square tail over bin boundaries replaces $h/\Delta$ in (4) by $(h+\beta/(Mh))/\Delta$. The other two terms are unchanged when the perturbed intermediate matrices remain uniformly bounded.

With the free intervals fixed and the nominal oscillator frequency and duration changed by small relative errors of size at most $\varepsilon_{\rm lens}$, differentiating the free–oscillator–free matrix on the compact range of $t_j$ gives $\beta\le C_T\varepsilon_{\rm lens}$. The example above therefore tolerates a vanishing relative lens error for asymptotic passivity, or $O(h^{1/4})$ relative error for the displayed $O(h^{1/4})$ rate. This result uses scheduled guide potentials and terminal positions. A [static program-clock construction](selector-autonomous-terminal-clock-lens.md) implements the terminal lens autonomously. Copying first-passage histories requires a separate instrument.

## 4. One-guide propagation check

I ran a standalone Fourier split-step calculation with a smooth compact packet in $X/h$, a nonzero initial phase gradient, and free drifts of duration $0.6$. With the full quadratic pulse its output agreed with the spatial phase of (1), up to a global phase, within $2.8\times10^{-5}$ in vector norm on the refined grid. With the smooth cutoff at $R=h^{1/2}$, at $h=0.08,0.04,0.02,0.01$, the vector differences from the full lens were $0.22803,0.16204,0.14266,0.11835$. The corresponding total variation changes in the position density relative to the release density were $0.06337,0.06743,0.06631,0.04354$. Free propagation over the same full duration gave changes of $0.90667,0.92087,0.93289,0.94319$. Widening and refining the Fourier grid and halving the propagation step changed those latter computed observables by less than $6.0\times10^{-5}$. The calculation checks the position refocusing and the compact-potential approximation used in the bound.
