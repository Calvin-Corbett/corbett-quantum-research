# One actual detector click and the cost of reading it

**Detector problem.** What makes one specific outcome happen in an individual run? This note constructs an explicit detector in which every run has one actual click, the clicked label has the Born frequencies, and a later interaction can store the label in a stable record. The construction takes one actual detector configuration and the Bell jump law as physical premises. The click is a transition of that configuration. The wavefunction keeps evolving unitarily. A second result locates a limitation of the mechanism: when a detector is copied at a fixed time and then resumes its original lower-bounded Hamiltonian, a successful archived click cannot guarantee that the live detector stays out of its ready sector.

## 1. What the earlier work supplies

The [selector statement](../../selector-problem/selector-statement-v3.md) starts with realized records and an outcome interface. The [powered amplifier audit](../2026-09-catalog/artifacts/powered-copy-audit/powered_copy_audit.md) shows that an ordinary quantum copying interaction propagates both alternatives in the wavefunction. The [conditional dephasing bound](README.md) excludes exact finite-time branch extinction under its conditional, continuous pure-state hypotheses. The [discrete copy-and-freeze construction](../../selector-problem/copy-and-freeze.md) stores Bell configuration outcomes in a record using an additional interaction. Here the detector itself has a continuous-time law that produces one event before a reader acts. The calculation tests both the bare event and access to its later record.

Bell and the subsequent work by Dürr, Goldstein, Tumulka and Zanghì provide the underlying current-based jump law. Their law specifies transition rates once the Hamiltonian, wavefunction and configuration projectors are given. We use that law and construct the detector Hamiltonian, solve its trajectories, and test whether its own click remains stable after the record is copied. A detector's readout protocol can affect which event time it reveals. [Dürr et al., Quantum Hamiltonians and Stochastic Jumps](https://arxiv.org/abs/quant-ph/0303056). [Goldstein, Tumulka and Zanghì, arrival versus detection](https://arxiv.org/abs/2405.04607).

## 2. An autonomous detector that clicks once per run

Let $P_j$ be the system's outcome projections, with $\sum_jP_j=I$. The measured basis is whatever observable the operator coupling uses to control the detector. The detector has one ready site $r$ and a separate chain of sites $(j,n)$, $n=1,2,\ldots$, for each possible label $j$. Its fixed Hamiltonian is
$$
 H=\sum_j P_j\otimes H_j .
$$
The operator $H_j$ acts on $r$ and the chain labelled $j$, and vanishes on the other chains in its block. Write $n=0$ for $r$ in the active chain. With shape $\alpha>0$ and time scale $\tau>0$, set
$$
 (H_j)_{nn}=\frac{\hbar}{\tau}(2n+\alpha),\qquad
 (H_j)_{n+1,n}=(H_j)_{n,n+1}
       =-\frac{\hbar}{\tau}\sqrt{(n+1)(n+\alpha)} .
 \tag{1}
$$
The spectral definition of this Jacobi operator is multiplication by $\hbar x/\tau$ on $L^2((0,\infty),\nu_\alpha)$, where
$$
 \nu_\alpha(dx)=\frac{x^{\alpha-1}e^{-x}}{\Gamma(\alpha)}\,dx.
$$
In the orthonormal Laguerre basis $\sqrt{n!/(\alpha)_n}L_n^{(\alpha-1)}(x)$ the multiplication recurrence gives (1). This specifies a self-adjoint nonnegative Hamiltonian. The ready site is the constant polynomial with mean energy $\alpha\hbar/\tau$ and energy variance $\alpha\hbar^2/\tau^2$. This is an infinite-chain detector model with a finite-energy initial state. It describes local transitions along the configuration graph. It does not provide a spatially resolved laboratory detector or a relativistic model. [NIST DLMF, Laguerre recurrence](https://dlmf.nist.gov/18.9). [NIST DLMF, Laplace transform](https://dlmf.nist.gov/18.17.vi).

Prepare $|\psi\rangle\otimes|r\rangle$ with $p_j=\|P_j\psi\|^2$. The actual configuration is initially $r$ with certainty, so the preparation assigns no actual detector label. Within each active block use $u=t/\tau$. Integrating the time phase against the Laguerre basis gives the amplitudes
$$
 a_n(t)=\sqrt{\frac{(\alpha)_n}{n!}}\,
          \frac{(iu)^n}{(1+iu)^{n+\alpha}},\qquad
 F(t)=a_0(t)=(1+iu)^{-\alpha}.
 \tag{2}
$$
For $n\ge1$ the joint wavefunction amplitude in detector site $(j,n)$ is $a_n(t)P_j|\psi\rangle$. The occupation of that site in the Born distribution is $p_j|a_n(t)|^2$. The ready occupation is $S(t)=|F(t)|^2=(1+u^2)^{-\alpha}$.

The single-event premise is that the detector has one actual configuration $Q_t$. To evolve it, use the minimal Bell rule. For detector projections $\Pi_q$, the current into $q'$ from $q$ is
$$
 J_{q'\leftarrow q}(t)=\frac{2}{\hbar}
        \operatorname{Im}\langle\Psi(t)|\Pi_{q'}H\Pi_q|\Psi(t)\rangle,
 \qquad
 \sigma_t(q'|q)=\frac{[J_{q'\leftarrow q}(t)]_+}
                    {\langle\Psi(t)|\Pi_q|\Psi(t)\rangle}.
 \tag{3}
$$
The projections here are for detector sites and act trivially on the system. For $t>0$, the ratio
$$
 \frac{a_{n+1}}{a_n}
   =\sqrt{\frac{n+\alpha}{n+1}}\,\frac{iu}{1+iu}
$$
and the negative hopping coefficient give the forward current
$$
 J_{(j,n+1)\leftarrow(j,n)}
       =\frac{2(n+\alpha)t}{\tau^2+t^2}\,p_j|a_n(t)|^2 ,
 \tag{4}
$$
where $n=0$ denotes the bond from $r$ to the first site of chain $j$. Every current points away from the ready site. Reverse jump rates are exactly zero. For an occupied site $(j,n)$ the next-site rate is $2(n+\alpha)t/(\tau^2+t^2)$. Changing clocks to $s=\log(1+t^2/\tau^2)$ turns it into a pure birth process of linear rate $n+\alpha$. Since $\sum_{n\ge1}(n+\alpha)^{-1}$ diverges, there is no finite-time explosion. At nodes the rate need only be defined on occupied configurations. In this preparation only the ready site is occupied initially.

At the ready site the competing rates to the different chains are $p_j$ times $2\alpha t/(\tau^2+t^2)$. Their sum integrates to $\alpha\log(1+t^2/\tau^2)$. Therefore, denoting the time of the first jump by $T$ and its label by $J$,
$$
 \Pr(T>t)=S(t),\qquad
 \Pr(T\le t,J=j)=p_j[1-S(t)],\qquad
 \boxed{\Pr(J=j)=\|P_j\psi\|^2.}
 \tag{5}
$$
Every run clicks at some finite time with probability one. After the first jump the actual detector stays on that chain for the entire uninterrupted run. At an occupied site of chain $j$, the system wavefunction conditional on the actual site is $P_j|\psi\rangle/\sqrt{p_j}$, up to phase. The detector therefore has a definite label and the corresponding conditional system state even while the joint wavefunction still has several components. The detector law uses the wavefunction to set competing rates, and the definite configuration is a premise of the theory. Eq. (5) derives outcome frequencies from that premise, the quantum Hamiltonian and the Bell rate. It does not derive the premise from the Schrödinger equation.

The model has a quadratic early click probability and a power-law late no-click probability. It has nonzero probability of still being ready at every finite deadline, even though the click happens at a finite time in almost every history. This is consistent with the earlier [autonomous timing bound](autonomous-record-timing.md) and the literature on positive Hamiltonians. [Facchi and Lonigro](https://doi.org/10.1088/1751-8121/ad0f48).

## 3. Reading an actual click into a stable memory

At a scheduled sampling time $t_*$, pause the chain Hamiltonian and interact with a fresh memory initially in a blank state $|b\rangle$. Denote by $\Pi_a$ the coarse detector projectors for ready and the separate clicked chains. Couple each detector sector to its own memory state $|a\rangle$ using
$$
 K=\sum_a\Pi_a\otimes\hbar\omega\,|w_a\rangle\langle w_a|,
 \qquad |w_a\rangle=(|b\rangle-|a\rangle)/\sqrt2 .
$$
This positive Hamiltonian commutes with the detector label projectors, so the Bell detector label cannot change during the copy pulse. Conditional on label $a$, the memory has probability $\sin^2(\omega s/2)$ to occupy $|a\rangle$ after pulse duration $s$. By the minimal jump rule the memory current points from blank to $a$ during $0<s<\pi/\omega$, and the copy has occurred with certainty by the end. Freezing the memory against subsequent interactions that can change its label gives a stable, readable record with probabilities (5) evaluated at $t_*$. The copy takes a finite time and reads whether the detector had clicked by the chosen sampling time. It does not reveal the exact unperturbed jump time in that run.

This step supplies single-run access in the same Bell model as the click itself. It requires a scheduled operation and a memory isolated after the write. Statistical snapshots on fresh detectors recover (5). Repeated access to one live detector is a separate physical operation.

## 4. Why an exact copy cannot be a passive read of the live chain

Consider the detector after the copy. Keep the archive fixed and resume the original chain Hamiltonian. Conditional on an archived click in a given chain, the wavefunction of that block starts from the normalized clicked component of $e^{-iH_jt_*/\hbar}|r\rangle$. Its ready amplitude after a further duration $s$ is
$$
 \frac{F(t_*+s)-F(t_*)F(s)}{\sqrt{1-|F(t_*)|^2}} . \tag{6}
$$
This follows by writing the clicked component as $e^{-iH_jt_*/\hbar}|r\rangle-F(t_*)|r\rangle$. There is no postulated wavefunction collapse in this derivation. Orthogonal frozen archive blocks decouple under the resumed Hamiltonian. In each such block the Bell rates are computed from its own wavefunction because the Hamiltonian connects no different archive labels. The conditional ready probability is the squared modulus of (6), by equivariance within the archived block.

### A return obstruction for any ready sector

The conclusion does not require the ready sector to have rank one. Let $P$ be any ready projector, $\psi_0$ a normalized vector in its range, and $U(t)$ the evolution of a self-adjoint lower-bounded Hamiltonian. For an archived click label let $Q$ be its detector projector with $QP=0$. Suppose the ideal copy stores the corresponding projected component, with $q=\|QU(t_*)\psi_0\|^2>0$ and $\chi=QU(t_*)\psi_0/\sqrt q$. The amplitude
$$
 b(s)=\langle\psi_0,U(s)\chi\rangle
$$
tests return toward one particular vector in the entire ready sector. At the negative time $-t_*$ it satisfies
$$
 b(-t_*)=\langle U(t_*)\psi_0,\chi\rangle=\sqrt q.
$$
This identity is only a backwards evolution used in the proof. After shifting the spectral lower bound to zero, $b$ is bounded analytic in the lower half-plane and continuous up to the real axis. If the post-copy ready probability $R(s)=\|PU(s)\chi\|^2$ vanished on any open interval, then $b(s)$ would vanish there because $\psi_0$ is a ready vector. Reflection across that interval and the identity theorem would contradict $b(-t_*)\ne0$. Thus the archived-click subgroup has a nonzero chance of a live ready reading somewhere in every open interval after restart. This proof works for any rank of $P$ or $Q$. The relevant assumptions are the state-preserving write within each detector sector, a frozen archive, and subsequent evolution by the original lower-bounded Hamiltonian.

The return has a quantitative lower bound if $\chi$ has finite mean energy $E_\chi$ above the lower edge. At height $y=\hbar q/(4E_\chi)$,
$$
 |b(-t_*-iy)|\ge \sqrt q-\|(I-e^{-yH/\hbar})\chi\|\ge\sqrt q/2 .
$$
This uses $(1-e^{-x})^2\le x$ for $x\ge0$. For a post-restart interval $[a,b_1]$ of positive length, let
$$
 \omega_y=\frac1\pi\int_a^{b_1}\frac{y}{(s+t_*)^2+y^2}\,ds .
$$
The Poisson mean-value bound applied to the scalar amplitude, bounded by $\sqrt{\max_{[a,b_1]}R}$ on that interval and one elsewhere, gives $\max_{[a,b_1]}R\ge(q/4)^{1/\omega_y}$. A zero-energy post-copy state would be stationary and in the orthogonal clicked sector, inconsistent with the backwards overlap, so the positive-energy denominator is legitimate. The lower bound can be small. It expresses the same distinction as the [autonomous timing result](autonomous-record-timing.md) in a calibration conditioned on a stored record.

For $\alpha=1$ put $v=t_*/\tau$ and $w=s/\tau$. The return probability simplifies to
$$
 \Pr(Q_{\rm live}=r\mid J_{\rm archive}=j)
      =\frac{w^2}{(1+w^2)[1+(v+w)^2]}.
$$
For $v=w=1$ the probability is exactly $10\%$. The archive still gives the irreversible record of the previous sampled click. The live chain can re-enter ready because the copy altered which components of its state can interfere. A physically valid exact timestamp would need a different coupling that creates a record as part of the event, with its own no-return and access proof. The uninterrupted jump law by itself does not provide such an output.

## 5. Checks and status

Independent diagonalization of 300-site Jacobi truncations checked the full amplitudes and bond currents for $\alpha=1$ and $2.4$ at five times from $0.1\tau$ to $3\tau$. The maximum absolute discrepancies were $1.4\times10^{-14}$ in amplitude for the first 90 sites and $2.9\times10^{-14}$ in current in units of $1/\tau$. Evolving the projected click component of the finite chain after the copy gave $0.100000000000$ for the displayed example. Four seed-20261209 positive finite matrix models with ready ranks 2, 3, 4 and 5 independently reproduced the backwards-overlap identity and had nonzero forward return probabilities on the tested interval. Numerically integrating the waiting-time densities gave total probability one. A separate 100,000-run direct sample of (5), seed 20261209, used weights $(0.17,0.31,0.52)$. At $t=\tau$ the ready fraction was $0.50107$ and the three unconditional clicked fractions were $(0.08580,0.15517,0.25796)$, against predictions $(0.5,0.085,0.155,0.26)$ for the full four-outcome record.

This is an explicit one-click detector under a known added law for an actual configuration, with a proof of outcome frequencies and a finite-duration stable readout at a chosen time. Ordinary unitary theory with a measurement of the same output register gives the same accessible statistics in this protocol. The present calculations supply no experimental discriminator for the extra law. The remaining physical questions are whether such a law describes actual detectors and whether an autonomous timestamp interaction can yield a persistent public record without the passive-copy obstruction.
