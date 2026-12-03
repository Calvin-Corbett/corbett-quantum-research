# A continuous quantum record with invisible fast modulation

A qubit can dephase at exactly the same rate for every period of an oscillating detector coupling. Its homodyne waveform can converge uniformly in a coupling to independent Wiener noise while an observer of the full waveform retains exactly the same evidence about the qubit as before. The missing datum in the continuum limit is which temporal modes the reader measures.

This is a quantum instrument with a continuous sample path, for the [readability question in PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The calculation complements [the phase-resolved jump record](selector-microphase-jump-record.md). It uses one commuting system observable and one vacuum field. The operational comparison includes an untouched reference system.

## 1. The detector and its record

Let $Z$ be the Pauli observable with eigenvalues $x=\pm1$ and let $a\in L^2([0,T];\mathbb R)$ be a prescribed detector profile. In the $x$ sector displace a vacuum field by the real coherent amplitude $xa/2$. This is the quantum nondemolition homodyne instrument with coupling operator $L_t=a(t)Z/2$. Displacements on disjoint temporal intervals factorize, so one field gives a consistent causal instrument for every report time. Its emitted quadrature has a commuting past record, which can be copied without changing the instrument. The reference law $\nu$ is standard Wiener measure in the normalization used here. See [Bouten, van Handel and James for the quantum filtering construction](https://arxiv.org/abs/math/0601741).

For a record $y$, put $S_a(y)=\int_0^T a(t)\,dy_t$ and $A=\|a\|_2^2$. In the $Z$ basis the Kraus density relative to $\nu$ is
$$
K_a(y)=\exp\!\left(\tfrac12 ZS_a(y)-\tfrac14 A\right).
\tag{1}
$$
Indeed in the $x$ sector the outgoing field is a real coherent displacement. Its homodyne law has drift $xa$, with Gaussian likelihood $\exp(xS_a-A/2)$. The real wavefunction amplitude is its positive square root, giving (1). The record channel sends $\rho$ to the operator measure $K_a(y)\rho K_a(y)\,\nu(dy)$, with $K_a$ acting trivially on any reference. Integrating uses $S_a\sim N(0,A)$ under $\nu$. The unconditional channel preserves the two diagonal blocks and multiplies the off-diagonal blocks by $e^{-A/2}$.

## 2. Exact criterion for retaining the instrument

Suppose a reader reports real quadrature coordinates spanning a temporal subspace $M\subset L^2(0,T)$. For a finite-dimensional $M$ these coordinates are the integrals of $dy$ against an orthonormal basis of $M$. Write $a_M=\Pi_Ma$, $V=\|a_M\|_2^2$ and let $S_M=\int a_M\,dy$ be computed from the report. The unreported part $S_a-S_M$ is an independent centered Gaussian of variance $A-V$ under $\nu$. Integrating (1) over it gives the instrument density, relative to the vacuum law of the reported coordinates,
$$
\mathcal I^a_M(y)[\rho]=
\begin{pmatrix}
e^{S_M-V/2}\rho_{++}&e^{-A/2}\rho_{+-}\\
e^{-A/2}\rho_{-+}&e^{-S_M-V/2}\rho_{--}
\end{pmatrix}.
\tag{2}
$$
The entries can be operators on a reference system. Equation (2) holds for a full waveform as well, with $\Pi_M=I$ and $S_M=S_a$. Equivalently the unreported modes supply a dephasing factor $e^{-(A-V)/2}$ in addition to the monitored Kraus update on the reported modes.

For two profiles $a,b$ of equal dose $A$, the exact operational distance for these reports is
$$
d_{\rm op}(\mathcal I^a_M,\mathcal I^b_M)
=2\Phi\!\left(\frac{\|\Pi_M(a-b)\|_2}{2}\right)-1.
\tag{3}
$$
Here $d_{\rm op}$ is half the trace norm of the classical-quantum output difference, maximized over joint input states of qubit and reference. This norm integrates the output trace norm over the common reference record. In (2) the off-diagonal terms cancel. The diagonal terms are scalar differences of likelihoods multiplying positive reference blocks of traces that sum to one. The resulting norm is a weighted average of the TV distances between Gaussian shifts with means $x\Pi_Ma$ and $x\Pi_Mb$. The two scalar distances are identical. The likelihood-ratio test projects onto the normalized difference of means, with a threshold at their midpoint, yielding (3). For the full waveform the same proof uses the common Wiener reference and the one-dimensional likelihood-ratio test in the mode $a-b$.

For comparison with the same dephasing channel and an independent vacuum record, use (2) with the same off-diagonal factor and diagonal likelihoods one. The identical argument gives
$$
d_{\rm op}(\mathcal I^a_M,\mathcal D_A\otimes\nu_M)
=2\Phi(\sqrt V/2)-1,
\qquad
P_{\rm err}=\Phi(-\sqrt V).
\tag{4}
$$
Here $\mathcal D_A$ denotes the dephasing channel and $P_{\rm err}$ is the optimal equal-prior error for the reader to infer the initial $Z$ eigenvalue alone. The second equality tests means $\pm a_M$ against one another. At finite dose the noisy waveform is a readable record, while an eigenvalue inferred from it has positive error. An equivalent reference instrument physically dephases the system and reports a fresh vacuum quadrature. Removing the coupling would instead remove the dephasing.

## 3. The limit of the modulated detector

Let $a_h(t)=2\sqrt{\kappa}\,(-1)^{\lfloor 2t/h\rfloor}$ with $\kappa>0$ and $h$ the period. For every $h$ and every prefix $[0,t]$ the unconditional master equation is
$$
\dot\rho=\kappa(Z\rho Z-\rho).
$$
On a $Z$ eigenstate the waveform has the representation $Y_t=W_t+x\int_0^t a_h(s)\,ds$. The sup norm of the difference from the same $W$ is at most $\sqrt{\kappa}\,h$. The marginal law for any initial qubit is a mixture with its Born weights, so this uniform coupling also yields weak convergence of the waveform for every input. At exact waveform resolution, however, $V=4\kappa T$ for all $h$. The observer can integrate the signed waveform, or equivalently multiply each increment by the known modulation sign before summing. The optimal readout error is $\Phi(-2\sqrt{\kappa T})$ at every $h$. The instrument distance from dephasing with an independent vacuum record is $2\Phi(\sqrt{\kappa T})-1$.

If the apparatus delivers only increments on bins $I$, then $M$ is the span of normalized indicator functions of the bins, and
$$
V_h=\sum_I\frac{(\int_I a_h(t)\,dt)^2}{|I|}.
\tag{5}
$$
For an interval made of whole periods, ordinary period bins give $V_h=0$ exactly and leave the dephasing channel even conditional on the reported waveform. An incomplete final period contributes at most $4\kappa h$. Aligned half-period bins give $V_h=4\kappa T$. For uniform bins of width $b_h$ with $b_h/h\to\infty$, each full bin has integral at most $\sqrt{\kappa}h$ in absolute value. Its whole-grid contribution is $O(\kappa T(h/b_h)^2)$ and a shorter final bin contributes $O(\kappa h)$. The latter bound follows by taking the better of the bounds proportional to its width and to $h^2$ divided by its width. Equation (4) gives a necessary and sufficient criterion for an uninformative continuum instrument at the declared resolution, namely $V_h\to0$. Equation (3) gives the corresponding criterion for two equal-dose informative instruments. For this model the unconditional master equation and even a uniform coupling of raw paths leave these criteria undecided.

With $\kappa=0.16$ and $T=2$, exact or aligned half-period data give $V=1.28$ and instrument distance $0.428392355$. Whole-period data give zero. Bins of width $1.25h$ over 1,600 completed periods give $V=0.0512$ and distance $0.090078126$. Direct integration of the shifted Gaussian density reproduces (4) to within $10^{-8}$ for $V=0$, $1.28/3$, and $1.28$, and the coherence factor is $e^{-0.64}$ for all these readers.
