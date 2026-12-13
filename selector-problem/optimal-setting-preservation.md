# The globally optimal setting-preservation fidelity for the two-setting spin readout

## 0. What was open

Pass 47 verified the basis-programming file
(`research/2026-12-outcome-selection/basis-programming-by-detector-state.md`,
PR #18, commit 0d2f7867) and recorded as an open thread that its joint
construction is not claimed optimal: the globally optimal
setting-preservation fidelity at fixed readout error — over all
instruments implementing the optimal effect $M_*$ — was not computed
anywhere in the repo. This note computes it, as a semidefinite program
(SDP) with matching achievability, and closes that thread as a
computation. A closed-form formula for the optimum is still open (§5).

## 1. The optimization problem

Setup, from the basis-programming file: two pure setting states
$|p_\eta\rangle$, $\eta=\pm1$, with overlap $c=|\langle p_+|p_-\rangle|$
and $u=\sqrt{1-c^2}$. The optimal effect is the sharp observable
$M_*=aZ\otimes I+dX\otimes X$ with $a^2+d^2=1$ ($a=z_*$, $d=x_*/u$ from
the ellipse projection), outcomes $E_\sigma=(I+\sigma M_*)/2$,
$\sigma=\pm1$. An instrument implementing $M_*$ is a pair of
completely positive maps $\mathcal I_\pm$ with
$\mathcal I_\sigma^\dagger(I)=E_\sigma$. Its unread channel is
$\Phi=\mathcal I_+ + \mathcal I_-$. For a fixed spin input $\rho_s$,
with the two settings equally likely, the setting fidelity is
$$
F(\rho_s)=\tfrac12\sum_{\eta=\pm1}
\langle p_\eta|\operatorname{tr}_{\rm spin}
[\Phi(\rho_s\otimes|p_\eta\rangle\langle p_\eta|)]|p_\eta\rangle .
$$
The file's two reference values are $F_{\rm joint}=1-c^2d^2/2$ (the
Lüders joint construction, same for every spin input and setting) and
$F_{\rm first}^{\rm max}=(1+\sqrt{1-c^2u^2})/2$ (the ceiling inside the
class that reads the setting first). The question is the maximum of
$F$ over all instruments, worst-cased over spin inputs:
$F^*=\max_{\rm instruments}\min_{\rho_s}F(\rho_s)$.

Two structural facts make this an SDP. First, every instrument's
unread channel is $\Phi=\Psi\circ\mathcal D$ for some CPTP map $\Psi$,
where $\mathcal D(\rho)=\sum_\sigma E_\sigma\rho E_\sigma$ is the
dephasing in the $M_*$ eigenbasis — and every CPTP $\Psi$ arises this
way. Indeed, each Kraus operator $K_{\sigma,j}$ of outcome $\sigma$
satisfies $\sum_j K_{\sigma,j}^\dagger K_{\sigma,j}=E_\sigma$ with each
summand positive, so $K_{\sigma,j}=K_{\sigma,j}E_\sigma$; pooling the
Kraus operators gives $\Psi$, and conversely $K_{\sigma,j}=L_jE_\sigma$
for any Kraus operators $L_j$ of any $\Psi$ satisfies the instrument
constraint. Second, $F$ is linear in $\Phi$, hence linear in the
spin input: $F(\rho_s)=\operatorname{tr}[W\rho_s^T]$ for a Hermitian
$W$ linear in the Choi states of $\mathcal I_\pm$. The worst case
over spin inputs is therefore the smallest eigenvalue of $W$.

So $F^*$ is the SDP: maximize $t$ over Choi states $J_\pm\succeq0$
($16\times16$, output $\otimes$ input) with
$\operatorname{tr}_{\rm out}(J_\pm)=E_\pm$ (the condition
$\mathcal I_\pm^\dagger(I)=E_\pm$), and $W(J_++J_-)\succeq tI_2$.
The optimum is attained by an explicit instrument: the Kraus
operators from the eigendecomposition of the optimal $J_\pm$ satisfy
$\sum_j K_{\sigma,j}^\dagger K_{\sigma,j}=E_\sigma$ by construction.

## 2. Results

$F^*$ (worst case over spin inputs, equal prior over settings), against
the two known values. $F_{\rm first}^{\rm max}$ depends on $c$ only.
Tolerance on $F^*$ is $\sim2\times10^{-5}$ (two solvers, §3).

| $c$ | $\theta$ | $a$ | $d$ | $F^*$ | $F_{\rm joint}$ | $F_{\rm first}^{\rm max}$ |
|-----|----------|-----|-----|-------|-----------------|---------------------------|
| 0.50 | 5°  | 0.998732 | 0.050346 | 0.999842 | 0.999683 | 0.950694 |
| 0.50 | 12° | 0.992724 | 0.120408 | 0.999098 | 0.998188 | 0.950694 |
| 0.50 | 20° | 0.979959 | 0.199198 | 0.997548 | 0.995040 | 0.950694 |
| 0.50 | 45° | 0.903356 | 0.428892 | 0.989068 | 0.977006 | 0.950694 |
| 0.50 | 90° | 0.662427 | 0.749126 | 0.969570 | 0.929851 | 0.950694 |
| 0.80 | 5°  | 0.997378 | 0.072362 | 0.999171 | 0.998324 | 0.938634 |
| 0.80 | 12° | 0.985465 | 0.169877 | 0.995601 | 0.990765 | 0.938634 |
| 0.80 | 20° | 0.962354 | 0.271798 | 0.989468 | 0.976360 | 0.938634 |
| 0.80 | 45° | 0.854188 | 0.519964 | 0.969940 | 0.913484 | 0.938634 |
| 0.80 | 90° | 0.603333 | 0.797489 | 0.949752 | 0.796484 | 0.938634 |
| 0.97 | 5°  | 0.988413 | 0.151790 | 0.996032 | 0.989161 | 0.985899 |
| 0.97 | 12° | 0.961930 | 0.273295 | 0.991924 | 0.964862 | 0.985899 |
| 0.97 | 20° | 0.931639 | 0.363386 | 0.989909 | 0.937877 | 0.985899 |
| 0.97 | 45° | 0.833028 | 0.553231 | 0.987603 | 0.856012 | 0.985899 |
| 0.97 | 90° | 0.610642 | 0.791907 | 0.986385 | 0.704973 | 0.985899 |

The best instrument beats both known constructions at every tested
$(c,\theta)$ — including at $90^\circ$, where the file's joint
construction falls below the first-read ceiling. The margin over the
first-read ceiling is largest at small separation and shrinks with
$\theta$ at fixed $c$; at $(c,\theta)=(0.97,90^\circ)$ it is only
$0.0005$. The margin over the joint construction grows with $\theta$:
at $(0.8,90^\circ)$ it is $0.15327$.

Two structural facts about the optimum. First, the worst-case-optimal
instrument's fidelity is nearly independent of the spin input: its $W$
matrix is $\approx tI$ to $\sim10^{-5}$ at every tested point, so one
instrument serves all spin inputs at $\approx F^*$. Second, the
per-input optima are higher than the worst-case optimum: for spin
inputs $\pm z$ and $\pm y$ the fixed-input optimum is $F=1$ (to
$10^{-8}$) at every tested $(c,\theta)$ — a dedicated instrument
preserves the setting perfectly for those inputs — while for $\pm x$
it is $0.99992$ at $(0.8,20^\circ)$ and $0.99085$ at $(0.8,90^\circ)$.
Universality costs: the best single instrument for all spin inputs
gives $0.98947$ at $(0.8,20^\circ)$, below the best per-input values.
This does not contradict the file's no-go on perfect reuse: for
$\pm z$ and $\pm y$ spin inputs the outcome probabilities are
independent of $\eta$ (the readout extracts no setting information
there), so identical records are consistent with perfect preservation;
and the obstruction is exactly saturated — the trace distance between
the dephased inputs is $\|\mathcal D(\rho_+)-\mathcal D(\rho_-)\|_1
=2u$, equal to the trace distance $2u$ the two returned program states
must be apart — so the channel must preserve that distance exactly,
which the SDP instrument does.

## 3. Verification

Scripts (kept with the run log, `hidden_files/pass48/`):
`setting_preservation_sdp.py` (SDP formulation, Lüders and first-read
reference instruments),
`setting_preservation_validate.py` (Kraus extraction, max-min SDP),
`validate_maxmin.py` (tensor identity, Bloch-sphere scan),
`explore_fstar.py` and `table_fstar.py` (the table),
`scs_crosscheck.py` (second solver).

- The $W$-tensor identity $F(\rho_s)=\operatorname{tr}[W\rho_s^T]$
  was checked against direct Kraus computation of the Lüders
  instrument on random spin states to $1.1\times10^{-16}$.
- Fixed-input SDP: Kraus operators extracted from the optimal Choi
  states satisfy $\sum_j K_{\sigma,j}^\dagger K_{\sigma,j}=E_\sigma$
  to $\le10^{-8}$, and the recomputed true fidelity matches the SDP
  value (e.g. $+z$ at $(0.8,20^\circ)$: SDP $0.999999990$, true
  $0.999999990$; $+x$ at $(0.8,90^\circ)$: $0.990853301$ vs
  $0.990853299$).
- Max-min SDP: CLARABEL and SCS agree to $\le1.7\times10^{-5}$
  (e.g. $(0.8,20^\circ)$: $0.989468$ vs $0.989451$;
  $(0.8,90^\circ)$: $0.949752$ vs $0.949756$). The extracted
  max-min instrument's fidelity, scanned over a $25\times49$ grid of
  the Bloch sphere, has minimum within $2\times10^{-6}$ of $t$
  (e.g. $(0.8,20^\circ)$: scanned minimum $0.989470$ at spin $|1\rangle$).
- The Lüders and first-read reference fidelities computed from
  explicit Kraus operators reproduce the file's $F_{\rm joint}$ and
  $F_{\rm first}^{\rm max}$ to $10^{-6}$ at every tested point, so the
  comparison is apples-to-apples.
- Solver: cvxpy 1.9.4, CLARABEL (primary) and SCS (cross-check).

## 4. What this means for a real detector

Any fixed implementation of the optimal readout $M_*$ — any
programmable detector that attains the file's optimal readout error
$\varepsilon_{\rm all}$ — returns the setting with worst-case
(over spin inputs, equal prior over settings) fidelity at most $F^*$
in the table, and $F^*$ is achievable. Concretely: prepare the two
setting states, run the optimal readout, and measure the returned
setting fidelity averaged over settings and worst over spin inputs.
If a claimed implementation beats $F^*$ on the worst case, either its
readout error exceeds $\varepsilon_{\rm all}$ or the fidelity
measurement is wrong. That is the test, and the failure condition is
stated with it. The per-input result adds a sharper test for
$\pm z$ spin inputs: there the setting can be returned perfectly
($F=1$) while still attaining the optimal readout — because for those
inputs the readout probabilities carry no information about which
setting was supplied.

## 5. Still open

- Closed-form formula for $F^*(c,\theta)$: not found. The table is
  numerical (tolerance $\sim2\times10^{-5}$). At small $\theta$,
  $1-F^*\approx(c^2d^2/4)\,r$ with $r\to\sim0.5$ for $c=0.5,0.8$
  (and $\sim0.37$ at $c=0.97$, $\theta=5^\circ$, not yet in the
  asymptotic regime) — the exact small-$\theta$ coefficient is not
  proved.
- Analytic proof of the SDP optimum, and a clean closed-form
  achieving instrument: the SDP optimum face is not unique, and the
  extracted Kraus operators are numerical (per outcome, two dominant
  operators plus solver noise at $\sim10^{-5}$). The structural fact
  $W\approx tI$ suggests the optimal instrument has a symmetric form
  worth finding.
- The per-input vs worst-case gap has no analytic characterization:
  why universality costs $\approx0.0105$ at $(0.8,20^\circ)$ and
  what the worst-case spin inputs are in general (at $(0.8,20^\circ)$
  and $(0.8,90^\circ)$ the scan finds the minimum at spin $|1\rangle$).

## 6. Status

Closes the pass-47 open thread ("globally optimal setting
preservation") as a computation: the optimum is now a table with a
certificate (SDP upper bound plus explicit achieving instruments),
not a closed form. Significance: Notable, inside the repo — the SDP
computation itself, with the $F^*$ bound as the testable prediction
on the real-physics side (§4). No verdict changes elsewhere: gap 1,
gap 2's beable half, and the Claim 2 deployment question are
unaffected.
