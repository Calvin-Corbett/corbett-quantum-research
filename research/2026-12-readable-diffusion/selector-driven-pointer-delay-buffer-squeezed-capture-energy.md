# Stored squeezing can compensate for finite capture coupling

A [passive vacuum receiver with a fixed optical coupling cap](selector-driven-pointer-delay-buffer-finite-quantum-capture.md) costs an extra power of inverse error. This cost can instead be paid in photons stored in a receiving quantum memory. A two-mode squeezed memory gives matching waiting powers to a lower bound that allows non-Gaussian preparations and measurement feedback with classical control of the optical interface.

## Receiver resources and result

Keep the same diagonal pointer, delayed Poisson clock of rate $\alpha>0$ per bin, output count $K_n=J_n+H_{n-1}$, and fixed vacuum-output cascade with $r$ stages of rates $\lambda_j$. Write $P=\prod_j\lambda_j$, $k=2r+1$, and use $P=1$ for the direct case. Conditional on the sign path, the raw field is coherent with real amplitude $b(t)=\sqrt U Q_r(t)/2$. The receiver does not see the bypass or reflected raw field.

The access port is passive. In a time cell of length $h$, the new raw mode couples by a beam splitter of angle at most $\sqrt{\kappa h}$ to a normalized receiving mode. The receiving mode and the interaction strength can be chosen from previous classical outcomes. Arbitrary quantum processing, state preparation and measurements on receiver modes are allowed between interactions. The model includes regular limits of these interfaces as $h\to0$, in particular a Markov port with squared coupling norm at most $\kappa$. This model does not grant coherent control of the raw-field scattering by a quantum register. Its accessible pulse displacements follow the usual unitary beam-splitter transformation. [Campos, Saleh and Teich, quantum beam splitter](https://doi.org/10.1103/PhysRevA.40.1371). [Gough and James, continuous quantum optical series products](https://arxiv.org/abs/0707.0048).

Let $\mathcal N$ bound the expected total photon number of the receiving modes and any retained optical reference at each input interaction, conditional on the true signal path and earlier-bin classical history. The expectation can average over the current bin's outcomes. This is an instantaneous stored-photon bound during capture. It allows a fixed baseline to hold the incoming coherent displacement; take $\mathcal N\ge\max(1,U)$ in units of one bin. Photon preparation, pumping and ideal terminal readout are modeled as receiver operations. The budget is for stored excitations during coupling. Pumps and terminal readout use separate resources.

In this class at zero latency,
$$
 W_{\kappa,\mathcal N}(\varepsilon)
   =\Theta\!\left(
       \frac{1}{\varepsilon^k
               \min\{1,\kappa(\mathcal N+1)\varepsilon\}}
            \right).
 \tag{1}
$$
The constants are uniform if the admissible cap and photon budget vary with $\varepsilon$. At fixed positive $\kappa$, recovering the full-field waiting order $\varepsilon^{-k}$ requires $\mathcal N$ of order at least $1/\varepsilon$, and that scale suffices. In particular $\mathcal N\asymp\varepsilon^{-\beta}$ for $0\le\beta\le1$ gives waiting power $k+1-\beta$. The result establishes matching orders and leaves the optimal prefactor open. The [blind-interval error floor](selector-driven-pointer-delay-buffer-finite-quantum-capture.md#effect-of-an-inaccessible-terminal-interval) also holds, with its effective accessible-prefix error replacing $\varepsilon$ in (1).

## Lower bound with non-Gaussian states and classical feedback

Take two path histories that agree up to the last $s$ of the accessible bin and have the same immediate-flip schedule. The optical drive difference satisfies
$$
 |\Delta b(t)|\le \frac{\sqrt U P}{r!}\,t^r,\qquad 0<t<s.
 \tag{2}
$$
The bound follows from the causal response kernel, as in the passive-interface analysis. The signed signal can drive the optical port, while the other receiver operations must be the same fixed policy for both histories.

For one time cell, let $\beta_h=h^{-1/2}\int_{\rm cell} b(t)\,dt$ be its coherent amplitude. One can implement the same accessible state by coupling a vacuum cell and applying a receiver-mode displacement $D(\sin\theta\,\beta_h)$ after the beam splitter, with the appropriate coupling phase. The additional displacement on the discarded raw cell does not affect the receiver. This equivalence also holds conditionally on classical control outcomes: copy the outcome into the usual inaccessible measurement register, and compare the channels on each classical branch. An outcome-controlled displacement of a discarded cell has no effect on their accessible mixture. Thus an arbitrary feedback policy in the stated class has a common vacuum-coupling dilation for both input paths, plus the signal-dependent receiver displacements.

For a normalized receiving mode $a$, $D(z)=e^{z a^\dagger-\bar z a}$. On a purified state $|\Psi\rangle$ with mean mode photon number $n$,
$$
 \|(D(z)-I)|\Psi\rangle\|
 \le \|(z a^\dagger-\bar z a)|\Psi\rangle\|
 \le |z|(\sqrt{n+1}+\sqrt n).
 \tag{3}
$$
The first inequality follows from the spectral bound $|e^{ix}-1|\le |x|$. The second uses $\|a^\dagger\Psi\|^2=n+1$ and $\|a\Psi\|^2=n$. For outcome-controlled receiving modes the same estimate holds on the direct sum of branches with $n$ replaced by their average, by bounding the norms of the two controlled creation and annihilation terms separately. Passive mixing with a vacuum cell cannot increase the total receiver photon expectation before the signal displacement. This is an energy-constrained continuity bound on the individual interactions. [Shirokov, energy-constrained channel norms](https://arxiv.org/abs/1706.00361).

Telescope the two dilated protocols. In each difference term, use the second history before the changed cell and the first history after it. Equation (3) bounds that term in the actual prefix state of the second history, and the same later isometries act on both vectors in the term. The energy bound therefore applies without a bound on every hypothetical hybrid state or on each postselected branch. Since $\sin\theta\le\sqrt{\kappa h}$, summing the cell bounds gives a distance between suitable output purifications of at most
$$
 (\sqrt{\mathcal N+1}+\sqrt{\mathcal N})\sqrt{\kappa}
       \int_0^s |\Delta b(t)|\,dt .
 \tag{4}
$$
The bound is independent of the partition and passes to every well-defined continuum limit of the interface. Using (2) makes its square $O(\kappa(\mathcal N+1)s^{k+1})$. There is also the direct raw-field bound $O(s^k)$ on the squared displacement distance. It follows from the raw coherent overlap, and any receiver is a channel of that raw field and path-independent ancillas. Either bound controls the squared difference of the square roots of probabilities of any stopping-and-guessing effect. Thus one can use
$$
 d_s^2 \le C s^k\min\{1,\kappa(\mathcal N+1)s\}
 \tag{5}
$$
for that comparison.

After conditioning on the genuine past and immediate flips, the fresh delayed clock in the last $s$ gives both parity priors at least $m(s)=(1-e^{-2\alpha s})/2$. Let $A_i$ and $B_i$ be the unconditional correct and wrong first-stop masses at bin $i$. As in the [capped passive receiver](selector-driven-pointer-delay-buffer-finite-quantum-capture.md#lower-bound-with-a-bounded-optical-interface), compare an effect on the two opposite parity families using (5), average over the prefix, and sum over guesses to get
$$
 B_i\ge m(s)(\sqrt{A_i}-\sqrt2\,d_s)_+^2.
$$
At mean wait $W$, the first $\lceil4W\rceil$ bins contain correct-stop mass at least $1/2$ for error at most $\varepsilon\le1/4$. The reverse triangle inequality across those bins then forces $\lceil4W\rceil d_s^2$ to be bounded below by a numerical constant if $s$ is a fixed multiple of $\varepsilon$ large enough to make $m(s)\ge8\varepsilon$. This proves the lower side of (1). The raw-field comparison already forbids finite conclusive zero-error readout with the always-on hidden clock, irrespective of the receiving energy.

## A squeezed memory that attains the bound

Use one receiving oscillator $A$ and an isolated reference oscillator $B$. Initialize a two-mode squeezed vacuum with mean photon number $n=\mathcal N/4$ in each mode. In the terminal window use the previous [shaped input coupling](selector-driven-pointer-delay-buffer-finite-quantum-capture.md#attainment-with-one-receiving-oscillator) to mix $A$ with the normalized transient-removing temporal mode $F$ at capture fraction $\xi\asymp\min\{1,\kappa s\}$, with $\xi\le1/2$. From the oscillator equation, its annihilation operator at the end is
$$
 A_\xi=\sqrt{1-\xi}A_0+\sqrt{\xi}F
$$
with phases chosen appropriately. For a normalized input mode in a bin, the raw coherent amplitude satisfies an energy bound of $U/4$ by $|Q_r|\le1$. At every intermediate time passive coupling therefore keeps the mean total stored excitation at most $2n+U/4\le\mathcal N$. This counts the reference too. [Nurdin, James and Yamamoto, shaped optical-mode capture](https://arxiv.org/abs/1609.05643).

Before terminal measurement, undo part of the squeezing by using the pure accessible mode
$$
 A_{\rm pure}=\cosh u\,A_\xi-\sinh u\,B_0^\dagger,
 \qquad
 \tanh u=\sqrt{1-\xi}\sqrt{\frac{n}{n+1}} .
$$
To verify purity, set $A_0=\sqrt{n+1}\,a_0+\sqrt n\,b_0^\dagger$ and $B_0=\sqrt{n+1}\,b_0+\sqrt n\,a_0^\dagger$, with $a_0,b_0$ vacuum input modes. The creation term $b_0^\dagger$ cancels. The remaining normalized operator is a linear combination of annihilation operators of the vacuum input $a_0$ and the coherent input $F$. The same reduction can be seen from the [lossy two-mode covariance](selector-driven-pointer-delay-buffer-optical-noise-reference.md#two-mode-squeezed-noise-with-independent-vacuum-losses). If $F$ has coherent amplitude $\beta$, the pure mode has amplitude $\sqrt{\eta_{\rm eff}}\beta$ with exact gain
$$
 \eta_{\rm eff}=\xi\cosh^2 u=
     \frac{\xi(n+1)}{1+\xi n}.
 \tag{6}
$$
The gain obeys $\tfrac12\min\{1,\xi(n+1)\}\le\eta_{\rm eff}\le\min\{1,\xi(n+1)\}$, and it is of order $\min\{1,\kappa(\mathcal N+1)s\}$. The inverse squeeze uses the stored reference after the field coupling is finished. Squeezed probes for optical displacement sensing are established; here the exact pure-mode gain is used with a photon-counting calibration trigger. [Zhuang, Zhang and Shapiro, continuous-variable displacement sensing](https://arxiv.org/abs/1711.10459).

Use the [positive occupation-weight mode](selector-driven-pointer-delay-buffer-multiphoton-mixedness.md#a-temporal-mode-with-bounded-amplitude-on-every-flip-path). It has $\beta=\pm a_s$ when the sign is constant, $|\beta|\le a_s$ on all paths, and $a_s^2\asymp s^k$. Displace the split pure mode to null each of the two signs in one arm, then photon-count as before. On constant signs the accepted sign is exact and the acceptance probability is $1-e^{-2\eta_{\rm eff}a_s^2}\asymp\eta_{\rm eff}s^k$. The same scale bounds the acceptance probability on all flip paths. Testing alternate bins with $K_i=0$ leaves a fresh final-window delayed-clock flip probability $O(\alpha s)$, so the accepted error is $O(s)$ before sign-reference training.

Train the sign reference using the same memory and a smooth fixed-window response-compensated mode measured by homodyne after the inverse squeeze. Its gain is of order $\min\{1,\kappa(\mathcal N+1)\}$, so $O(\log(1/\varepsilon)/\min\{1,\kappa(\mathcal N+1)\})$ training bins suffice for $o(\varepsilon)$ reference error. This length is negligible compared with the subsequent mean wait. Taking $s$ a small fixed multiple of $\varepsilon$ and using the no-flip acceptance gives the upper side of (1).

The argument budgets stored photons pointwise in time during input coupling, conditional on the actual sign history. A time-averaged laboratory power budget, an optical bypass, or coherent control of raw scattering defines a different receiver class.

## Independent checks

Numerical covariance propagation through the memory beam splitter and the inverse squeeze gave a vacuum first block, zero cross block, and a second block of variance $1+2\xi n$. The resulting signal power gains at $\xi=10^{-4}$ were as follows.

| Initial photons $n$ per memory mode | Effective power gain |
|---:|---:|
| 9 | 0.0009991008 |
| 999 | 0.0909173561 |
| 9999 | 0.5000250013 |
| 99999 | 0.9090991736 |

A separate three-mode Fock calculation used a truncated two-mode squeezed state, an explicit beam-splitter unitary and an explicit inverse-squeeze unitary. The reduced output-mode fidelity with the predicted coherent state was at least $0.9999999999996$ at the tested small occupations. For $(\xi,n,\beta)=(0.2,0.2,0.65)$, both calculations gave output coherent amplitude $0.3122498999$.
