# Can more probes speed up a test of an early gravitational outcome?

The [ordinary quadrature test](gravity-force-quadrature-witness.md) and the [mirror-force parity test](gravity-mirror-probe-parity.md) each start with a single source in two locations. Here several probes interact with one source preparation. Independent ground-state probes add their squared displacement signals. Correlated probes can improve on that preparation. At fixed total probe mass and spatial clearance, the range of available differential Newtonian potential sets a stronger limit that applies even with arbitrarily correlated probes, ancillas and time-dependent probe controls.

## The shared source moves one collective probe mode

For a pulse linear in probe coordinates, let \(Z\) distinguish the two source locations and use dimensionless probe quadratures \([Q_i,P_j]=2i\delta_{ij}\). The conditional impulse is \(U=\exp(i Z\sum_i\kappa_i Q_i/2)\). A real orthogonal mode rotation puts the vector \(\boldsymbol\kappa\) along one normalized mode. Its dimensionless impulse is \(K=\|\boldsymbol\kappa\|_2\). The relative probe unitary is \(\exp(i K Q_{\parallel})\) and the unaffected modes carry no independent signal. For product ground states the force-induced overlap is \(e^{-K^2/2}\). With \(n\) equally sensitive probes this makes the weak-force dark probability \(n\kappa_1^2/4\) to leading order. In the ideal coherent experiment the exact probability is \((1-e^{-n\kappa_1^2/2})/2\). It is one joint source result per preparation, with a shared source path.

For arbitrary centered pure Gaussian probe states with a total mean motional occupation \(\bar n\), the largest variance of \(Q_\parallel\) is
\[
V_{\max}=(\sqrt{\bar n+1}+\sqrt{\bar n})^2 .
\]
Indeed that mode has occupation at most \(\bar n\) under the passive rotation, so if its position and momentum variances are \(v,w\), then \(v+w\le4\bar n+2\) and \(vw\ge1\). The larger root at equality is attained by squeezing the signal mode and leaving the others in vacuum. The optimized Gaussian overlap magnitude is \(e^{-K^2V_{\max}/2}\). The single-mode reduction is the same optical principle as preparing a distributed displacement sensor by sending one squeezed mode through a passive network. [Zhuang, Zhang and Shapiro](https://doi.org/10.1103/PhysRevA.97.032329).

For identical physical position widths and equal gravitational acceleration contrast, \(\kappa_i\) is proportional to the mass \(m_i\) of probe \(i\). Splitting a fixed total mass into \(n\) equal independent probes then *reduces* \(K^2\) by a factor \(n\) compared with the same mass in one probe at the same width. Collective squeezing gains by increasing the physical range used by the force. It must fit inside the interaction region. Correlations between probes also obey \(\operatorname{sd}(\sum_i a_i X_i)\le\sum_i |a_i|\operatorname{sd}(X_i)\), so equal per-probe position-width limits already remove an unbounded gain from dividing the same mass.

An array can still reject common acceleration. For independent Gaussian vacuum probes and a linear pulse, put the uniform disturbance in one calibrated displacement mode and read the orthogonal modes. Suppose the retained gravitational displacement vector has length \(H\), the rejected part has length \(J\), and \(K^2=H^2+J^2\). Let \(\nu\) be the source's residual path coherence before accounting for the probe displacements. A source-independent displacement of the rejected mode has no effect on the retained statistics in this commuting impulse model. Tracing out that mode leaves its branch overlap \(e^{-J^2/2}\) as a loss of accessible coherence. The raw dark-port parity numerator on the retained signal mode becomes
\[
\frac{e^{-H^2/2}-\nu e^{-J^2/2}}{2}.
\]
The differential readout can be negative at \(\nu=1\) precisely when it keeps more than half the squared gravitational displacement. In the collinear geometry below, place equal probes at \(0\) and \(4\,\mu\mathrm m\) with the same force calibration per acceleration. For source locations \(\pm2\,\mu\mathrm m\), the held-arm force contrasts have ratio \(1:-4/9\). The common and differential displacements are then proportional to \(5\) and \(13\). The differential readout retains \(169/194\simeq87\%\) of the array's squared signal and cancels a uniform acceleration in the model. At the same total mass its differential amplitude is about \(0.51\) of a single probe at the center. This geometry is a common-noise control, with a measurable cost in signal strength.

## An exact bound for confined probes and controls

Use an initially pure state \(|\phi\rangle\) of the probes and any retained reference. For the two prescribed source histories let \(U_\pm(t)\) evolve with \(H_0(t)+V_\pm(t)\), where \(H_0\) contains any source-independent probe or reference dynamics, and \(V_\pm(t)\) are the two conditional gravitational potentials. Assume the probes remain confined to a common allowed region, so the potential difference is bounded on their Hilbert space. Define
\[
L(T)=\frac{1}{2\hbar}\int_0^T
 [\sup(V_+(t)-V_-(t))-\inf(V_+(t)-V_-(t))]\,dt .
\]
For the relative evolution \(W=U_-^\dagger U_+\), the generator is \(U_-^\dagger(V_+-V_-)U_-\). Its range is unchanged by that rotation. The speed of the vector \(W|\phi\rangle\) in projective state space is the standard deviation of this generator divided by \(\hbar\). The standard deviation is bounded by half the spectral range. Integrating the speed bounds the angle from the input ray, giving
\[
s=|\langle\phi|W|\phi\rangle|
\ge \cos\ell,\qquad \ell=\min(L(T),\pi/2).
\tag{1}
\]
This is a finite-displacement version of the integrated spectral-gap reasoning used in [time-dependent quantum metrology](https://doi.org/10.1038/ncomms14695). A constant additive energy contributes only a calibrated source phase. For a frozen potential and \(L\le\pi/2\), equal weight near the two extremes attains the bound in the limit of narrow packets. Energy, finite packing and preparation constraints can reduce this attainable signal. Entanglement among probes or access to passive reference modes does not evade (1). If a reference itself feels an outcome-dependent force, its conditional potential must enter \(V_\pm\).

For a balanced, otherwise coherent source, the two Schmidt probabilities across source versus probes and references are \((1+s)/2\) and \((1-s)/2\). The smaller probability, also the ideal dark probability in the aligned source analyzer, is at most \(\sin^2(\ell/2)\). Dephasing or detector errors can increase the observed dark count independently of gravitational information transfer. For tests against arbitrary separable output states, the closest Schmidt product from each independent coherent preparation is an allowed null. Its overlap and the pure-state trace-distance formula give the [independent-trial lower bound](gravity-force-quadrature-witness.md) with \(P_D\le\sin^2(\ell/2)\). This bound uses an uncalibrated separable null and does not apply to repeated coherent interactions of the *same* source outside the time budget.

Consider the collinear mirror geometry using the masses in [Saldanha, Marletto and Vedral](https://doi.org/10.1103/df22-8kb6) and the repo's chosen source centers \(\pm a\), with \(a=2\,\mu\mathrm m\). Keep each probe coordinate inside \([-w,w]\) with \(w=1.05\,\mu\mathrm m\). The point-probe potential is exterior to the \(0.879\,\mu\mathrm m\) spherical source branch. The allowed range is set by \(1/(a-x)-1/(a+x)=2x/(a^2-x^2)\), an odd monotone function with extrema at the two allowed endpoints. Taking total probe mass \(m_{\rm tot}=10^{-20}\,\mathrm{kg}\), even an array that can place its entire mass at the two extrema has
\[
L(T)\le g_{\rm cap} T,\qquad
g_{\rm cap}=\frac{2GMm_{\rm tot} w}{\hbar(a^2-w^2)}=4.59\times10^{-5}\,\mathrm s^{-1}.
\tag{2}
\]
Allowing every probe to reach either endpoint is generous for finite objects and gives an upper bound when additional clearance or packing constraints apply. At \(1.2\,\mathrm s\), \(L\le 5.50\times10^{-5}\) and the largest force-only dark probability is \(7.57\times10^{-10}\). Even this extremal preparation needs at least \(2.19\times10^9\) independent source preparations for 90% power and false-positive probability at most \(2.87\times10^{-7}\) against the closest product null. This is an optimistic lower limit. Putting more total mass near the source or increasing the force contrast changes it. Splitting the same mass among more probes leaves (2) in place.

## How long can the force build up if the source itself decoheres?

Use a source-only dephasing factor \(\nu=e^{-\Gamma T}\) that commutes with the controlled force. This covers the specified rigid, small-smearing [Diósi–Penrose source estimate](gravity-mirror-probe-parity.md) with \(\Gamma=70.58\,\mathrm s^{-1}\). It also models ordinary unread source phase noise at the same rate. It omits a separate gravitational process acting on the probes and joint source–probe noise. Those would need an independent joint law.

Let \(t=(1-\nu)/2\). In Schmidt bases the dephased state is a mixture of the coherent vector and its source phase-flipped vector, with weights \(1-t,t\). The flip exchanges the two source Schmidt basis states. The partial transpose has two \(2\times2\) blocks, and the possible negative eigenvalue is in the block whose trace is \(t\). This gives the [entanglement negativity](https://doi.org/10.1103/PhysRevA.65.032314)
\[
{\cal N}=\frac{\sqrt{t^2+\nu(1-s^2)}-t}{2}
\le
\frac{\sqrt{t^2+\nu\sin^2\ell}-t}{2}.
\tag{3}
\]
For \(\Gamma,T>0\), rationalizing the right side and using \(\sin\ell\le g_{\rm cap} T\) gives the all-time bound
\[
{\cal N}\le \frac{g_{\rm cap}^2T^2}{2(e^{\Gamma T}-1)} .
\]
The maximum of this bound occurs at \(\Gamma T=1.59362\ldots\), from \(u=2(1-e^{-u})\). Equations (2) and (3) then give a hold close to \(22.6\,\mathrm{ms}\) and a ceiling of \(1.37\times10^{-13}\). Direct optimization of (3) gives the same peak to the stated precision in this weak-coupling geometry. Extending the hold to \(1.2\,\mathrm s\) brings the negativity ceiling down to \(2.50\times10^{-46}\) in this model. The optimal hold is for negativity, which is a state property. It need not optimize the power of a particular finite-shot measurement. Sweeping the hold times and calibrating the source-only visibility separately are necessary to interpret a measured absence of the force witness. Equal dephasing factors alone cannot distinguish ordinary noise from physical outcome selection.

**Verification.** Run `python gravity_probe_array_limit_check.py` with NumPy and SciPy. The checker builds the full joint density matrices and partial transposes, tests the angular bound with noncommuting controls, and reproduces the geometry and timing limits.
