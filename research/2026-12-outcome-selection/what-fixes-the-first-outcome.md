# Does the quantum current decide which outcome happens?

**Result.** Fixing the wavefunction, the Hamiltonian, the configuration projections, and all one-time Born probabilities still leaves different answers to which click came first. Two current-preserving laws below give first-label probabilities of $50{:}50$ and about $65{:}35$ with exactly the same one-time occupations. If each first click is permanent and the only possible transitions are departures from the ready state, the one-way current law instead fixes the event probabilities. A three-state detector shows why it matters physically: allowing returns makes its bare first-click winner impossible to read universally as an ordinary quantum outcome without changing the model or the observation protocol.

## 1. The extra rule that decides the winner

In the [one-click detector](one-click-detector-and-record.md), a Bell configuration $Q_t$ begins in the ready sector and jumps into one of several labelled sectors. A single actual configuration is a premise. The next question is whether specifying the ordinary quantum dynamics and its currents forces how that configuration chooses a destination. We use the existing Bell current and minimal rate law. The general freedom to add equal opposing probability traffic is known. Here we solve what that freedom does to the first selected label in the repo's detector and identify when it disappears. [Dürr, Goldstein, Tumulka and Zanghì, Quantum Hamiltonians and Stochastic Jumps](https://arxiv.org/abs/quant-ph/0303056).

Let $R(t)$ be the ready occupation, $P_j(t)$ the clicked occupations, and suppose the only edges connect ready to a clicked label $j$. Denote by $J_j(t)$ the signed quantum current towards label $j$. It satisfies $\dot P_j=J_j$. For a process with the same current let $F_j^+$ and $F_j^-$ be the forward and reverse probability flows. In any regular interval where the relevant occupations are positive,
$$
 F_j^+=(J_j)_++K_j,\qquad
 F_j^-=(-J_j)_++K_j,\qquad K_j\ge0 .
 \tag{1}
$$
The rates are $F_j^+/R$ and $F_j^-/P_j$. The minimal rule sets $K_j=0$. Equation (1) is exhaustive because the two nonnegative flows have prescribed difference $J_j$. Every such choice has the same forward equations and one-time occupations, provided the initial law agrees and the rates define a process. The first-exit law depends on the forward rates individually.

For the exact $50{:}50$ calibration of the [one-click model](one-click-detector-and-record.md), take its shape parameter one and choose time units with $\tau=1$. Then $R=1/(1+t^2)$, $P_A=P_B=(1-R)/2$ and $J_A=J_B=-R'/2$. The minimal rule has irreversible jumps and a first-label law of $50{:}50$. Now add $K_A=2RP_A$ and $K_B=0$. All forward equations stay the same. The added forward hazard to $A$ is $1-R$, and the return hazard is $2R$ on that branch. The probability that no first click has occurred by time $t$ becomes
$$
 S_{\rm first}(t)=R(t)\exp[-t+\arctan t] .
$$
Thus the probability of $B$ being the first label is
$$
 \Pr(J_{\rm first}=B)=
 \int_0^\infty \frac{t}{(1+t^2)^2}\exp[-t+\arctan t]\,dt
 =0.34706239195\ldots .
 \tag{2}
$$
The probability of $A$ being first is $0.65293760805\ldots$. There is an exact strict bias even without quadrature: the integrand in (2) is strictly below the minimal-rule density $t/(1+t^2)^2$ for positive $t$. The additional traffic alters the first event while leaving the Hamiltonian, wavefunction, and every one-time Born probability intact. The two laws are alternative proposed paths for the same prescribed occupations. This example does not identify their full operational statistics after interactions with a reader.

If a click is required to be permanent and there are no click-to-click edges, then $F_j^-=0$ and (1) forces $J_j\ge0$ and $F_j^+=J_j$. On this class the rates are unique. If each branch calibration has ready probability $r_j(t)$ tending to zero, the current into label $j$ for a system state of weights $p_j$ is $-p_j r_j'(t)$. Integrating this current gives the Born outcome probability $p_j$. These conditions say exactly what is supplied. A one-configuration law gives an actual state in each run, and a one-way detector forces a particular rate if that law must reproduce the currents. To simulate the choice, draw independent unit exponential thresholds and let the first accumulated forward hazard to reach its threshold select the label. That mathematical draw can represent a stochastic physical law or a hidden input. Neither the Hamiltonian nor the one-time probabilities supply that input.

## 2. What if the current turns around?

Take an autonomous detector with orthogonal system labels controlling separate clicked states. The incoming detector is always ready. Write $r_j(t)>0$ for its ready probability under a pure preparation in label $j$, and $p_j$ for the quantum weight of that label for the actual preparation. The joint Hamiltonian is diagonal in the system basis. In the detector configuration, all system components share the single ready state. Orthogonality gives
$$
 R_p(t)=\sum_j p_jr_j(t),\qquad
 f_j(t)=(-r_j'(t))_+,\qquad g_j(t)=(r_j'(t))_+ .
$$
The minimal rule gives forward hazards $p_j f_j/R_p$. Solving the survival equation up to the first jump gives the first-label density
$$
 \Pr(T_{\rm first}\in dt,J_{\rm first}=j)
 =p_j f_j(t)Z_p(t)\,dt,\qquad
 Z_p(t)=\exp\!\left[-\int_0^t
       \frac{\sum_k p_k g_k(s)}{R_p(s)}\,ds\right].
 \tag{3}
$$
Indeed the first-event survival is $S_{\rm first}=R_pZ_p$, since $R_p'=-\sum p_j f_j+\sum p_j g_j$ and $R_p(0)=1$. The factor $Z_p$ accounts for returns, which populate the ready state again without undoing earlier first clicks.

Any fixed quantum experiment that reports both labels and times has probabilities affine in the incoming density operator. In this model the bare first-label law is invariant under changes of relative phases, so an affine realization would be diagonal in the control basis. Its prediction at any $p$ would be the mixture of the pure-branch distributions. With (3), this is equivalent to
$$
 Z_p(t)=Z_{e_j}(t)\quad\text{where }p_j f_j(t)>0
 \tag{4}
$$
almost everywhere, with $e_j$ denoting a pure calibration in the $j$th sector. Conversely when (4) holds, the pure-branch time and label distributions define a diagonal POVM, including its no-event outcome if needed. This identifies when the probability law admits an operational record, without constructing a passive observation of the original trajectory.

Whenever one branch has strictly outward flow and another strictly inward flow throughout a time interval, (4) fails for an appropriate superposition. Choose a mixture with positive weights on both branches and compare to the pure outward branch. Its $Z_{e_j}$ is constant through the interval, and $Z_p$ strictly decreases. They cannot agree throughout the interval. In particular a detector that can be probed on arbitrary preparations cannot universally record this bare first event without changing relevant dynamics or assumptions. This is a finite-state, labelled version of the operational obstruction encountered for unobserved arrival times. The broader issue of nonlinear arrival laws and the difference between arriving and being detected is established. [Vona, Hinrichs and Dürr](https://arxiv.org/abs/1307.4366). [Goldstein, Tumulka and Zanghì](https://arxiv.org/abs/2405.04607).

## 3. An exact same-preparation test for the final winning label

Take two labels $A,B$ and a three-state pointer with ready $|r\rangle$ and clicked states $|A\rangle,|B\rangle$. In the system block $j$ use
$$
 H_j=\hbar\omega_j|u_j\rangle\langle u_j|,\qquad
 |u_j\rangle=\tfrac12|r\rangle-\tfrac{\sqrt3}{2}|j\rangle,\qquad
 \omega_A=2,\quad \omega_B=1 .
$$
Time is measured in the inverse of the slower frequency. The ready probabilities are $r_A=1-\frac34\sin^2 t$ and $r_B=1-\frac34\sin^2(t/2)$. They are bounded away from zero. Compare two input preparations with the same density operator $I/2$ on the system: choose either $|A\rangle$ or $|B\rangle$ with equal probabilities, or choose either $(|A\rangle+|B\rangle)/\sqrt2$ or $(|A\rangle-|B\rangle)/\sqrt2$ with equal probabilities. The comparison uses separate pure preparations in each ensemble, so the Bell law in (3) evolves the actual pure state in each run. A fixed quantum readout must give the same record probabilities for the two ensembles.

For the basis ensemble, the first label is $B$ eventually in half the runs. It is $B$ by $t=\pi$ in $3/8$ of the runs. For the superposition ensemble $p_A=p_B=1/2$. Until $t=\pi/2$ both branches flow outward. On $(\pi/2,\pi)$, the $A$ branch returns while the $B$ branch still flows outward. Formula (3) suppresses the incoming first clicks to $B$ during that interval. With $x=\cos t$ the exact deadline probability is
$$
 \Pr(T_{\rm first}\le\pi,\ J_{\rm first}=B)
 =\frac{3}{16}\left[
 1+\int_{-1}^0
   \exp\!\left(-\int_0^x
       \frac{(3/4)y}{7/16+(3/16)y+(3/8)y^2}\,dy\right)\,dx
                  \right]
 =0.333519976337\ldots .
 \tag{5}
$$
The suppression is strict since the exponent in the integrand is negative for $-1\le x<0$. The bare first-label-and-deadline law therefore distinguishes two density-equivalent preparations.

The label alone also differs. During one full period $[0,2\pi]$, the first-event mass assigned to $A$ is $3/8$ up to $\pi/2$ and increases after $\pi$ when $A$ is again outward. All the first-event mass for $B$ in a period is (5). So the $A$ mass strictly exceeds the $B$ mass. The same hazards repeat each period. If $q$ is first-event survival over one period, normalize the first-period event masses by $1-q$ to get eventual first-label probabilities. Since $0<q<1$, a first click occurs almost surely. The superposition ensemble gives eventual $B$ probability $0.38599033113\ldots$, while the basis ensemble gives $1/2$. No time resolution is needed to distinguish the two proposed bare winner laws. An actual fixed quantum detector obeys density-operator equivalence, so some part of the hypothesis that its public outcome is this unobserved first label has to fail. More quantitatively, suppose a single readout approximates the bare eventual label probabilities on each of the four inputs with total variation error at most $\varepsilon$. Its average $B$ probability must be the same for both ensembles. The triangle inequality then requires $2\varepsilon\ge 1/2-0.38599033113\ldots$, or $\varepsilon\ge0.05700483443\ldots$. The analogous bound from the deadline test alone is $0.02074001183\ldots$.

The contrast with the one-way detector matters for event selection. Its first event and permanent label coincide, which lets current conservation give the Born frequencies. In the returning model, the earliest transition and the label of a stable physical record are different proposed events. The initial quantum weights alone do not settle which definition is appropriate.

## 4. Independent checks

Direct integration of the first-exit rate equations in the Rabi example gave first-period survival $0.135936966711$, first-event mass for $A$ of $0.530543056952$, and for $B$ of $0.333519976337$. Independent quadrature after the substitution $x=\cos t$ gave (5) with discrepancy below $2\times10^{-11}$. Integration of the ready and clicked populations with the additional traffic of §1 matched the original one-time populations to $2.5\times10^{-12}$ on 401 sampled times through $t=10$. Direct race integration and independent quadrature of (2) agreed within $2\times10^{-10}$.

These calculations narrow the physical question. A first-winner model needs an event law in addition to the Hamiltonian, and its record must correspond to a transition that stays selected for an operational reason. Monotone, one-way channels are a sufficient case. The observed Born marginals alone supply neither the physical event nor a reason to adopt the minimal current law.
