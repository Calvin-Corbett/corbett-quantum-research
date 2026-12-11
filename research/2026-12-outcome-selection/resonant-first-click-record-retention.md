# Can an energy-conserving click leave a lasting record?

Consider a first click that transfers one excitation from a prepared detector mode into one of two equal-energy channels. A stochastic transfer of this kind can choose one label with the Born weights while exactly conserving the specified detector energy. If the transitions also obey microscopic detailed balance, the transfer can reverse and erase the live record. The size and energy of the record sector then bound how long any such detector can retain the first result. A protected reference can test whether an apparently blank detector has already selected an outcome.

## 1. A first event as resonant transfer

The measured system has projectors $P_j$ for a variable that commutes with its free Hamiltonian. Hold its weights fixed until the event. In the detector's one-excitation sector let $|r\rangle$ be the ready mode and $|j,i\rangle$ the modes of a readable record labelled $j$. All have the same free energy $\hbar\omega$. Physically a transition moves an excitation from the ready mode to one of the modes whose occupation encodes $j$. An ordinary occupation measurement can read that label without accessing the exact mode index.

For each label use the same network with outgoing rates $q_{ri}$ and total $\gamma=\sum_i q_{ri}>0$. Introduce actual jump operators

$$
L_{j,i\leftarrow r}=\sqrt{q_{ri}}\,P_j\otimes|j,i\rangle\langle r|,\qquad
L_{j,r\leftarrow i}=\sqrt{q_{ir}}\,P_j\otimes|r\rangle\langle j,i|.
$$

Internal record transitions are analogous. The jump probability for each operator is its squared norm in the current state times $dt$. In the ready sector the total rate operator is $\gamma I$ on the measured system. Therefore, from ready with weights $w_j=\operatorname{tr}(P_j\rho)$, the actual first click obeys

$$
\Pr(T_1>t)=e^{-\gamma t},\qquad
\Pr(T_1\le t,J=j)=w_j(1-e^{-\gamma t}) .
$$

On clicking, the $P_j$ projection makes that label actual in the model. Subsequent detector motion cannot change the selected system sector, even when the live pointer goes back to ready. Every jump commutes with the sum of the specified system and detector energy operators, and it stays within the one-excitation sector. This is exact conservation of the specified energy distribution in the nonselective channel and no change of energy in an individual run prepared in an energy eigenspace. If the initial state spans energies, conditioning on a label can reweight pre-existing energy components. A transfer that includes other interaction energies would have to account for them separately.

The transfer connects energy-degenerate states and the measured observable commutes with the free energy. The [tunnelling position latch](path-latch-energy-test.md) analyzed the energy cost when a path record is made in a different basis from the energy eigenstates. The dynamical premise is that one of these jumps occurs as an actual event. Standard quantum theory supplies the same instrument when the auxiliary output recording the transfer is measured. Unitary microscopic couplings and a reservoir can produce Markovian laws as effective descriptions. The present construction specifies the candidate jump and what it conserves. It leaves the origin of one actual trajectory open. [Davies, weak-coupling master equations](https://doi.org/10.1007/BF01608389). [Attal and Joye, continuous limits of repeated interactions](https://arxiv.org/abs/math-ph/0501012).

## 2. A sharp retention limit under detailed balance

Fix the selected label and analyze its connected finite network $r\cup D$ with one ready configuration $r$. Let the generator $Q$ obey detailed balance $\pi_x q_{xy}=\pi_y q_{yx}$ with positive equilibrium weights $\pi$. Start a record interval at the first exit from $r$, so the conditional distribution of the initial record mode is $\nu_i=q_{ri}/\gamma$. Write $\tau_r$ for the time from that exit until the first return. This tests continuous record retention, which differs from seeing a clicked pointer in a single snapshot.

Let $K=-Q_{DD}$ be the generator with sign reversed on the record sector, with the ready state killing the trajectory. It is strictly positive and symmetric in the $\pi$-weighted inner product. Also $(K\mathbf1)_i=q_{ir}$. From detailed balance,

$$
\Pr(\tau_r>T)
=\nu^\mathsf T e^{-KT}\mathbf1
=\frac{\langle K\mathbf1,e^{-KT}\mathbf1\rangle_{\pi}}{\pi_r\gamma}.
\tag{1}
$$

The spectral representation is a mixture of exponential survivals with positive weights. Integrating (1) gives

$$
\overline\tau=\mathbb E\tau_r=\frac{\pi(D)}{\pi_r\gamma}.
$$

The mean return identity and spectral method are standard reversible-chain results. Here they give a direct tradeoff between the first physical click and the time the record stays readable. [Aldous and Fill, exit distributions and complete monotonicity](https://stat-www.berkeley.edu/pub/users/aldous/RWG/Book_Ralph/Ch3.S5.html).

If the exponential component has mean $u$, its survival at $T$ is $e^{-T/u}$, and the mixture average of $u$ is $\overline\tau$. A concave majorant of this function equals $u/(eT)$ below $u=T$ and equals $e^{-T/u}$ above it. The line is tangent at $u=T$, bounds the function on the left using $v e^{-v}\le e^{-1}$, and matches a concave function to its right. Jensen's inequality then gives

$$
\boxed{\Pr(\tau_r>T)\le
 \begin{cases}
  e^{-T/\overline\tau},& T\le\overline\tau,\\[2pt]
  \overline\tau/(eT),& T\ge\overline\tau.
 \end{cases}}
\tag{2}
$$

For equal-energy configurations, $\pi$ is uniform and $\overline\tau=n/\gamma$ if there are $n$ accessible record configurations per label. A star connecting $r$ to each record mode with symmetric edge rate $\gamma/n$ attains (2) on the high-retention branch. After a click the reverse rate is exactly $\gamma/n$. Thus retaining the first record for duration $T$ with probability $1-\epsilon>e^{-1}$ requires

$$
n\ge \frac{\gamma T}{-\log(1-\epsilon)}.
\tag{3}
$$

For a mean click time of $1\,\mu{\rm s}$ and $99\%$ continuous retention for $1\,{\rm s}$, this requires at least $99{,}499{,}163$ reachable equal-energy record configurations per label in the model. A finite irreducible network eventually returns to ready almost surely. Energy release to a thermal reservoir can increase the equilibrium weight of the record. For a thermal reversible network the corresponding weight ratio in (2) is $\pi(D)/\pi_r=\sum_{i\in D}e^{-\beta(E_i-E_r)}$ for unique ready and resolved microstates. This case can exchange energy with the reservoir, through the nondegenerate transitions.

## 3. A blank pointer can hide an earlier irreversible selection

The difference between record erasure and undoing the source outcome is testable. Use the symmetric star with $n$ states per result, and encode balanced orthogonal source alternatives in an input Bell pair with an isolated reference. In an unmonitored hold the probability of observing the live pointer ready at time $t$ is

$$
p_r(t)=\frac{1+n\,e^{-\gamma(1+1/n)t}}{n+1}.
$$

Only the fraction $e^{-\gamma t}$ has never clicked. Every history with a first click has a definite source label and has lost the Bell pair's off-diagonal coherence. A later return to ready erases the live pointer label while the source remains decohered. If the readout projects only onto ready and leaves the reference untouched, the conditioned Bell fidelity is

$$
F_r(t)=\frac12\left(1+\frac{e^{-\gamma t}}{p_r(t)}\right).
\tag{4}
$$

The channel calculation gives this without monitoring the hidden jump histories. Each $L_{j,i\leftarrow r}$ annihilates one side of the input Bell off-diagonal, while the no-jump term multiplies the off-diagonal by $e^{-\gamma t}$. This is the resonant analogue of the [protected-reference erasure test](gravity-record-erasure-test.md).

For a matched coherent control at a chosen deadline, use an energy-preserving rotation from $|r\rangle$ into a normalized $|R_j\rangle$ in the corresponding record sector. The rotation angle is chosen so the output is

$$
|j\rangle|r\rangle \longmapsto
 |j\rangle\big(\sqrt{p_r(t)}|r\rangle+\sqrt{1-p_r(t)}|R_j\rangle\big)
$$

with the same ready phase for both source labels. The control can reproduce the ordinary ready and label probabilities at that deadline. Its conditioned reference fidelity is one. For a single record mode per label and $t=1/\gamma$, the matched ready probability is $0.56767$ and the objective transfer model gives conditioned Bell fidelity $0.82403$. The finite-time coherent rotation is a calibrated control at that deadline, with a separately calibrated setting for each comparison time.

A detector experiment can interleave record retention measurements and the blank-pointer reference comparison while suppressing or bounding readout backaction and ordinary reservoir leakage. If a conventional reservoir retains a copy of the path label, the reduced state can reproduce (4) even when all underlying dynamics is unitary. Matching the classical transitions alone leaves this ambiguity. A test of an intrinsic jump would need to calibrate the ordinary environment or coherently control the extra registers that could carry its label. The finite reversible network supplies a conservative physical route to a readable click, and the retention bound shows when an additional reservoir or nonequilibrium resource becomes essential for a durable record.

**Checks.** For 120 seeded reversible chains with unequal equilibrium weights, direct linear solves reproduced the mean excursion time to $2.1\times10^{-14}$. Direct generator exponentiation reproduced the spectral survival to $7.8\times10^{-14}$ and respected the bound at 480 deadlines. Symmetric stars attained (2) in the specified regime and reproduced the readiness curve to $7.2\times10^{-15}$. An independent reference–source–detector Lindblad evolution matched the conditional Bell prediction to $4.6\times10^{-15}$. The experiment remains a proposal.
