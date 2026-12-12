# Can a perfect clock turn a moving-mass flash into a definite result?

11 December 2026 · [Transported flash](operator-transport-flash.md) · [Numerical checker](flash-clock-exact-choice-check.py)

In the transported-flash model a random event reports a noisy position extrapolated from an earlier age of the system. In a harmonic trap, even a receiver given the exact sampled age and position cannot rule out either of two possible preparations in a finite record. This holds for every absolutely continuous age law and even for spatial smearing with compact support. Exact reports require a physical readout that is impossible in one preparation. A separate discrete trigger can provide such a report. So can an active interaction that locks the measured quadrature to one basis across all ages. A clock that only labels the existing marks cannot implement that change.

## 1. Exact age and position still leave two possible histories

Use the same monitored mass $m$, Poisson rate $\lambda=\kappa m$, and spatial smearing $g$ as the transported flash. Ages are drawn independently from a state-independent law, and $g$ is bounded, continuous, nonnegative, integrates to one, and is strictly positive on an open interval $J$. The density for a location $x$ on an age-resolved mark is $a_s(x;\psi)/m$ for a normalized input $\psi$, where

$$
A_{s,x}=\sqrt{m g(x-Q_s)},\qquad a_s(x;\psi)=\|A_{s,x}\psi\|^2 .
$$

For a harmonic trap of frequency $\omega>0$, $N$ is its number operator and

$$
Q_s=R(\omega s)e^{i\theta(\omega s)N}X e^{-i\theta(\omega s)N},\quad
R(u)=\sqrt{1+u^2},\quad \theta(u)=\arctan u-u .
$$

Fix any $x\in\mathbb R$ and nonzero $\psi$. At each $s_0>0$ there is an age neighborhood $D$ and a common nonempty open interval $I\subset (x-J)/R(\omega s)$ for every $s\in D$. The neighborhoods can be chosen with compact closures in $(0,\infty)$ and $s\mapsto\theta(\omega s)$ locally bi-Lipschitz since $\theta'(u)=-u^2/(1+u^2)$. If $a_s(x;\psi)=0$, positivity of $g$ on that scaled window implies $P_I e^{-i\theta(\omega s)N}\psi=0$, where $P_I$ projects position onto $I$. A positive-measure set of such ages in $D$ gives a positive-measure set of angles. Hegerfeldt's semibounded-Hamiltonian theorem then gives $P_Ie^{-itN}\psi=0$ for every real $t$. Fourier extraction over $2\pi$ shows $P_I|n\rangle\langle n|\psi\rangle=0$ for each $n$. Every oscillator eigenfunction has positive weight on $I$, so this forces $\psi=0$. A countable cover by such neighborhoods proves $a_s(x;\psi)>0$ for Lebesgue-almost every $s>0$ at **each** fixed $x$. A nonzero density operator has a positive-weight eigenvector and gives the same conclusion. The argument uses the positive-measure form of the theorem. [Hegerfeldt, Theorem in Section 2](https://www.theorie.physik.uni-goettingen.de/~hegerf/causality.pdf).

Fubini now gives positivity almost everywhere on the age–location record for both preparations against the same measure $f(s)ds\,dx$, even when $f$ is supported on a positive-measure set with empty interior. Induct on the marks. At a common history both conditional states have nonzero norm and the next harmonic kernel again has positive density almost everywhere for both. The actual arrival times and no-mark intervals carry the same scalar Poisson likelihood for both inputs. This gives mutual absolute continuity for every finite record, including any postselection rule on that record. An exact declaration at any almost-surely finite stopping time would have to occur on some finite history with positive probability for one input and zero for the other. Summing over the possible finite history lengths rules it out. Independent randomized decisions and stopping between marks preserve the conclusion. This uses harmonic transported kernels throughout and no additional measurement on the system. The result concerns exact inference of a preparation label from the proposed physical record.

## 2. What an actual trigger would have to do

Consider an age law $\nu(ds)=f(s)ds+\sum_k p_k\delta_{s_k}(ds)$ with discrete total weight $\eta=\sum_k p_k$. If the exact age is a classical report, a single flash can certify input $j$ only on the atoms. Conditional on input $j$, the maximal probability of a conclusive label $j$ on that mark is

$$
\sum_k\frac{p_k}{m}\int_{\{x\, :\, a_{s_k}(x;\psi_{1-j})=0\}}
a_{s_k}(x;\psi_j)\,dx .
$$

This is attained by accepting precisely the reports with zero likelihood for the other preparation. As an ideal one-mark construction, trigger one fixed quadrature $Q_{s_*}$ with probability $\eta$. Prepare packets with disjoint compact supports in that quadrature separated by more than the diameter of $\operatorname{supp}g$. Every mark at the trigger then identifies the packet, giving conclusive probability $\eta$. The conditions specify a physical detector requirement: the jump operator for the trigger and accepted position must annihilate the wrong packet. Calibrating a sharp nominal age without the zero response does not suffice. Under the model's independent Poisson sampling, all-continuous histories have no conclusive reports, so the probability of a conclusive declaration by time $T$ is bounded above by $1-e^{-\lambda\eta T}$. Earlier measurements can change packet support, so the one-mark construction does not guarantee that every later trigger is conclusive. No claim is made for singular continuous age laws.

### Why an autonomous clock cannot separate the trigger

Suppose a sampled age is carried by $|C_s\rangle=e^{-iH_Cs/\hbar}|C_0\rangle$ with $H_C$ bounded below. At a reported position $x$ the unnormalized clock state under hypothesis $j$ is

$$
\sigma_{j,x}=\int\frac{a_s(x;\psi_j)}{m}\,|C_s\rangle\langle C_s|\,\nu(ds).
$$

The ages here are mixed incoherently. If $\int f(s)ds>0$, a vector $v$ in the kernel of its continuous part must have $\langle v,C_s\rangle=0$ on a set of positive Lebesgue measure. Apply the same semibounded theorem to the rank-one effect on $v$. The overlap vanishes for every $s$, even outside the range from which the continuous ages are drawn. Thus the support of each $\sigma_{j,x}$ is the whole closed span of the clock orbit. It is the same for both inputs and already includes every atomic-age state. A positive clock effect with zero likelihood for one input must annihilate that support and has zero likelihood for both. The size of the continuous fraction can be arbitrarily small.

The support argument also covers a joint measurement on any finite collection of retained clocks when age draws are independent, the matter kernels are the same given the raw record, and the stored clocks do not interact back with matter. Fix the raw location and arrival history. Successive applications of the fixed-location result give positive weight for almost every age vector in the all-continuous stratum. If a joint effect has zero expectation there, it annihilates almost every tensor of clock states in that stratum. The product measure and Fubini let the semibounded argument extend one clock time at a time to the full orbit. The closed span of these product states contains the clocks from every mixed stratum with discrete ages as well. A distinct orthogonal origin flag, carried by a detector channel independent of the autonomous clock orbit, can separate the atomic reports. Such a flag still has to be paired with a report for which the wrong branch is physically dark.

### An interaction that works at continuously distributed ages

Give the sampler control of the coupling before the mark instead of reporting the age afterward. An ideal phase-compensating coupling uses $D_s=e^{i\theta(\omega s)N}$ and replaces $A_{s,x}$ by $D_s^\dagger A_{s,x}D_s=\sqrt{m g(x-R(\omega s)X)}$. The same modification can be specified as a probe locked to a single quadrature in the terminal frame. The timing distribution and total rate are unchanged. If $\operatorname{supp}g\subset[-r,r]$ and the terminal input packets $\psi_\pm$ have support only in $\pm X \ge d_0>r$, all ages satisfy $R\ge 1$. Negative marks have zero response to $\psi_+$ and positive marks have zero response to $\psi_-$. For $\alpha\psi_++\beta\psi_-$ the integrated probabilities are $|\alpha|^2$ and $|\beta|^2$ and each reported sign eliminates the other component. The age can be discarded. This is an exact, one-mark instrument under the stated calibration. Realizing it throughout a waiting period would also require the separation to hold at any possible mark time. The interaction must cancel the age-dependent rotation before the readout is created. Increasing the precision of a recorded clock after the fact cannot do that. For a natural explanation the mechanism giving that phase-sensitive coupling and the physical event itself would still have to be derived.

## 3. A timing experiment and a test for an actual choice

At the crossing of two equal-prior Gaussian packets with momenta $\pm m\omega d$ and common ground-state RMS width $\sigma_0$, the mark location at age $s$ has mean $\pm dB(\omega s)$ and variance $v(s)=r^2+\sigma_0^2(1+\omega^2s^2)$ for Gaussian spatial smearing of RMS $r$. Here $B(u)=u\cos u-\sin u$. The conditional label chosen from the sign of the mark flips when $\omega s$ crosses $4.493409\ldots$, the first positive root of $B$. Let

$$
b(s)=\operatorname{erf}\!\left(\frac{dB(\omega s)}{\sqrt{2v(s)}}\right).
$$

Age-resolved accuracy is $(1+\int f(s)|b(s)|ds)/2$. Without the age, the optimal accuracy is $(1+\tfrac12\int |p_+(x)-p_-(x)|dx)/2$, with each $p_j$ the Gaussian mixture over age. The checker integrates both, including the full hidden-age classifier rather than forcing a decision by the sign of $x$.

Johnson et al. report an axial frequency of 1 MHz and maximum separation of 209 nm for trapped $^{171}\mathrm{Yb}^+$. Using those parameters with illustrative assumptions of uniform ages from zero to 1 µs and $r=100$ nm yields a sign flip at 0.715148 µs and the following one-mark predictions. The published experiment demonstrated quantum control of the ion and did not measure the proposed flash. [Johnson et al., Fig. 3 and Methods](https://doi.org/10.1038/s41467-017-00682-6) · [Source PDF](https://arxiv.org/pdf/1612.05854).

| Record available in the model | Best correct fraction on a reported mark |
|---|---:|
| Location | 72.0898% |
| Location and exact age | 86.4991% |

With an independent timing error $\epsilon$ and raw age reading $s+\epsilon$, use the measured side of the sign flip, extending the two decisions beyond the endpoints of the age window. The loss in probability of a correct result relative to exact tagging is $\int f(s)|b(s)|\Pr(\text{wrong side}\mid s) ds$. If $L$ bounds $|b'(s)|$ and $f$ is bounded, the loss is at most $L\|f\|_\infty \mathbb E[\epsilon^2]/2$. At a fixed jitter shift, misclassifications can come only from the interval of length $|\epsilon|$ immediately to one side of the crossing, where $|b(s)|\le L|s-s_*|$. For the table's parameters, 10 ps RMS jitter would cost at most $2.60\times 10^{-9}$ in correct fraction, and a Gaussian error gives $1.12\times10^{-9}$. Those are illustrative timing assumptions. This calculation separates a practical timing error from the exact-choice obstruction, which persists at zero jitter.

For a test of a claimed *irreversible* trigger, entangle the two preparations with a protected qubit used only as a reference. Put the candidate trigger window before a coherent path recombination, compare armed and unarmed runs with matched trap timing and controls, and record the reference–motion parity fringe over **all** trials. If a natural event has already chosen the tagged branch in a fraction $q$ of runs, each chosen run has joint state supported in a single reference label sector. Local operations on the motion preserve that sector, so these runs give zero transverse parity. The others contribute a fringe amplitude of at most one. Consequently the absolute transverse parity amplitude obeys $V\le 1-q$, or $q\le 1-V$. Compare that bound with the trigger fraction from an independently identified output channel. An engineered branch-dark port calibrates the procedure. A proposed gravity-driven event would need its own identifiable carrier, wrong-branch response and rate. Ordinary position and clock reports in this harmonic model supply evidence for the branch without providing that carrier.

Run `python flash-clock-exact-choice-check.py 1612.05854.pdf` with the linked PDF and NumPy, SciPy and PyMuPDF. It reads the ion parameters, integrates the two classifiers and timing loss, checks the support change in a finite quantum-clock example, and verifies the phase-compensated port probabilities in a truncated oscillator. The continuum and clock-orbit results use the proofs above.
