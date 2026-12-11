# Can passive acoustic noise imitate a choice at the second phonon?

A receiver can stay empty while passive coupling mixes or loses any phonons that arrive. This is a loophole in an empty-receiver test for a force. But if single phonons travel coherently through the same network, passive noise has a sharp, measurable limit on how much two-phonon coherence it can remove. A separate phase test across the proposed threshold constrains any sharp event flag, even when the device acts nonlinearly or accepts different fractions of the preparations. The two tests ask whether the apparent clock comes from ordinary propagation and what additional record a threshold mechanism would have to leave. [Previous matched vacuum test](colored-force-vacuum-selection.md)

## Compare unconditioned phase transfer at one and two quanta

Take two declared modes L,R, with all other input modes in vacuum. A passive evolution maps each creation operator to a linear combination of creation operators. The full single-particle transfer U, including all inaccessible modes, is unitary. It can fluctuate between trials in any way with the same distribution on the interleaved preparations. The transfer into the declared outputs therefore includes mixing, phase drift and vacuum loss. It uses no number-dependent dynamics during the tested interval. The standard Fock-space transformation follows by raising the mapped creation operator to the input photon or phonon number. [Scheel, linear optical amplitudes](https://arxiv.org/abs/quant-ph/0406127)

Prepare $(|n,0\rangle+e^{i\phi}|0,n\rangle)/\sqrt2$ for n=1,2 and optionally higher n. Extract the complex phase transfer $K_n=2\,\mathbb E_\phi[e^{i\phi}\langle n,0|\rho_{\mathrm{out}}(\phi)|0,n\rangle]$ with the four phases used in the matched vacuum test. This retains the output component proportional to the original input coherence. In the recorded |n,0⟩ or |0,n⟩ outputs all n quanta are in the declared pair, so in that component the other output modes are vacuum. The transfer coefficient for that branch of the experiment is $Z^n$, where $Z=U_{LL}U_{RR}^*$. Thus even with loss or fluctuating mixing,

$$ K_n=\mathbb E[Z^n],\qquad |Z|\le1. $$

No division by the observed success fraction is used. Such a division can weight the hidden fluctuations differently for different n and invalidate the test.

## An exact second-moment disk

Set $m=K_1$. If $B$ is a bound on $\mathbb E|Z|^2$, the exact feasible region based on $m$ and $B$ alone is

$$ |K_2-m^2|\le B-|m|^2,\qquad |m|^2\le B\le1. $$

The inequality is $|\mathbb E[(Z-m)^2]|\le\mathbb E|Z-m|^2$. The disk is sharp. For a point on its boundary, intersect the circle of radius $\sqrt B$ with the line through m whose direction squared has the phase of $K_2-m^2$. A mixture of the two intersections with mean m attains the required boundary point. Both complex products can be made using ordinary phase changes and a two-mode splitter. Mixtures of such boundary realizations give the entire disk. The degenerate radius-zero case uses Z=m on every trial.

The option $B=1$ uses only the single-phonon transfer. In a closed two-mode unitary, $|U_{LL}|=|U_{RR}|$, so B can be set to the probability of returning both phonons to the same input arm in a labeled two-phonon trial. For a lossy or larger network, separate labeled preparations give $\mathbb E|Z|^2\le\sqrt{P_{L,2}P_{R,2}}$, where $P_{j,2}=\mathbb E|U_{jj}|^4$ is the same-arm two-phonon return probability for arm j. Use the upper bound $\sqrt{P_{L,2}P_{R,2}}$ as B in the disk. Additional occupation data may tighten it further.

For example, choose the phase reference so $K_1=0.99$ is real. Even with B=1, $\operatorname{Re}K_2\ge0.9602$. An observed two-phonon transfer of 0.10 would then be outside passive linear propagation, while a small vacuum-exit rate would also restrict additive forces. These numbers specify the measurements to compare. They are not measurements from the same hold sequence in the existing [two-phonon capture](acoustic-capture-selection.md) or [mechanical deposition](mechanical-deposition-selection.md) experiments.

## The higher-order test and what a successful fit means

For more moments, the matrix with entries $T_{ij}=K_{j-i}$, $K_0=1$ and $K_{-n}=K_n^*$ must be positive semidefinite. To see this even with $|Z|<1$, each such Z has a probability distribution of unit-circle phases with positive-frequency moments $Z^n$. Its density is $(1-|Z|^2)/(2\pi|e^{i\theta}-Z|^2)$. For $|Z|=1$ use the point measure at Z. After mixing over Z the matrix is a Gram matrix of the phase powers. Conversely, given a finite positive Toeplitz matrix, its Gram vectors can be chosen so shifting every basis index one place is an isometry on the shift's domain. Extend it to a unitary on the Gram space and take its spectral measure on the zeroth vector. These phase-only realizations reproduce all the supplied moments. Occupation tests can resolve cases where phase-only noise and loss produce the same moments. [Carathéodory–Fejér moment decomposition](https://arxiv.org/abs/1605.02431)

In particular, a phase projection that dephases every nonzero harmonic with the same probability p gives $K_n=1-p$ for all n≥1. Ordinary phase noise that does nothing with probability $1-p$ and chooses a uniform phase with probability p gives exactly the same moments. A phase-only fit cannot identify a sharp event or establish that the apparatus made any record. A phase that depends nonlinearly on occupation can also preserve $K_1$ while reducing $K_2$. For example a random phase generated by $n_L(n_L-1)/2$ leaves all one-phonon states alone and can erase the two-phonon fringe. Nonlinear acoustic interactions have been engineered in bulk acoustic resonators. [Engineered nonlinear mechanical oscillator](https://doi.org/10.1038/s41567-024-02545-6)

## Test the threshold with a preparation below it

Add a reference preparation $\ell$ below the proposed threshold, such as |10⟩, and identify the two possible high-energy outcomes L=|20⟩ and R=|02⟩. Prepare each of the three labels alone and measure its return probability $P_i$. For every pair, prepare their coherent state at four input phases and extract $M_{ij}=\langle i|\mathcal E(|i\rangle\langle j|)|j\rangle$ under the same hold channel $\mathcal E$. Coherence between different total occupations requires a calibrated phase reference. Such superpositions can be prepared and analyzed with a qubit coupled to the acoustic mode. [Mechanical Fock-state preparation and readout](https://doi.org/10.1038/s41586-018-0717-7)

With any Kraus operators $E_a$ for the channel, $M_{ij}=\sum_a\langle i|E_a|i\rangle\langle j|E_a|j\rangle^*$. Thus it is positive semidefinite and its diagonal is the set of return probabilities $P_i$. Allow loss, population transfer and different return probabilities. For nonzero $P_i$, normalize $\widehat M_{ij}=M_{ij}/\sqrt{P_i P_j}$. Let $r_L=\widehat M_{L\ell}$, $r_R=\widehat M_{R\ell}$, and $c=\widehat M_{LR}$. Projecting the two high Gram vectors orthogonally to the below-threshold one gives

$$ |c-r_L r_R^*|\le\sqrt{(1-|r_L|^2)(1-|r_R|^2)}. $$

This constraint needs no passive-network assumption. A theory that preserves both cross-threshold coherences at 0.99 in a common phase convention still cannot reduce the normalized high-high coherence below 0.9602. Here the calibrations measure coherence between *different* occupations, rather than the original one-phonon phase between sites.

If the theory also posits a lasting sharp flag that never occurs on $\ell$, the unflagged environment subspace contains the entire return amplitude for $\ell$. In the return amplitude for L, only the unflagged component can overlap with it. A Cauchy–Schwarz bound gives

$$
\Pr(\text{sharp flag}\mid\text{L input and L return})\le1-|r_L|^2,
$$

with the analogous bound on R. The statement uses an instrument with physically distinct flag states available by the checkpoint, and a later protocol that leaves the flag distinct. At $|r_L|=0.99$ the sharp flag can account for at most 1.99% of L returns. Failed returns remain in the unconditional population accounting. The fraction flagged on all L preparations is at most $1-P_L|r_L|^2$ because every failed return could have been flagged.

A threshold-induced diagonal output can also be produced by a recorded random phase acting on its three sectors, below threshold, high L, and high R. Averaging the three powers of a root-of-unity phase operation dephases the sectors just as the unobserved sharp projection does. Therefore a successful device-only fit to that output does not establish a unique realized outcome process. Reading or reversing the actual record remains a separate physical test. The new calibration identifies when a proposed threshold has to leave a below-versus-above record and tests how much room the observed coherence leaves for it.

Run `python passive_phonon_moment_check.py` with NumPy. The verifier expands explicit networks with hidden output modes, checks realizations on the boundary of the moment disk, and checks the relative-phase and threshold flag bounds using explicit channel decompositions.

The [post-drive threshold analysis](mechanical-threshold-readback.md) applies the below-versus-above test to archived acoustic parity measurements and allows ordinary loss to transfer coherence across the occupation boundary.
