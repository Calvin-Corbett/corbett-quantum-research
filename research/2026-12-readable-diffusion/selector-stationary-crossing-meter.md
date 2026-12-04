# A stationary detector for the outgoing selector clock

A fixed downstream detector can copy the time bin of a passing excitation into a qubit using a finite density coupling. The detector gives the right bin except for a controlled set of arrivals near bin boundaries. Its qubit can be read as soon as the bin closes. A projected version stays in a semibounded energy band and converges, with both the bin width and record delay going to zero. This replaces the abstract spatial partition reader of the [outgoing crossing model](selector-outgoing-crossing-clock.md) with a specified detector Hamiltonian and an ordinary qubit readout.

The construction follows the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Photon-controlled rotations of an auxiliary quantum system are established in optical and microwave nondestructive detector experiments. The calculation here concerns a stationary interaction window, the originally selected crossing time, and its conditional emitter state. See [Reiserer, Ritter and Rempe](https://arxiv.org/abs/1311.3625) and [Kono et al.](https://doi.org/10.1038/s41567-018-0066-3).

## 1. A finite gate at a fixed position

Keep the finite-width chiral emitter of the [crossing model](selector-outgoing-crossing-clock.md), with emitter width $\epsilon$ on $[0,\epsilon]$, field speed one, a fixed finite set of channels $a$, bounded emitter and internal Hamiltonians, and at most one excitation. Choose the detector entry at $D=2\epsilon$. Its active spatial region is $[D,D+w]$, with $w>0$. It is outside the emitter. For a real smooth nonnegative $\ell\in C_c^\infty((0,1))$ of integral $\pi/2$, put $\ell_w(y)=w^{-1}\ell(y/w)$.

Partition the laboratory entry times from $D-\epsilon$ to $T+D-\epsilon$ into bins $I_j$ of widths comparable to $\Delta$, with $n=O(T/\Delta+1)$ and $w\ll\Delta$. Adding or adjusting the final bin by less than $\Delta$ can keep the widths comparable. Take smooth time windows $\beta_j$ supported in their bins, between zero and one, equal to one at distance at least $w$ from either endpoint. Use scaled ramps so that $\|\partial_t^r\beta_j\|_\infty\le C_r w^{-r}$.

Give each bin and channel a qubit initialized to $|0\rangle$. Denote its Pauli $Y$ by $Y_{a,j}$. On the one-excitation field in channel $a$ add the multiplication interaction
$$
V_a(t,x)=\ell_w(x-D)\sum_{j=1}^n\beta_j(t)Y_{a,j}.
\tag{1}
$$
The vacuum or excited emitter component feels no detector term. At any laboratory time at most one bin in each channel is switched on. The peak interaction norm is $O(w^{-1})$. Each traversing field characteristic receives integrated action at most $\pi/2$ because the time windows have disjoint interiors. The detector is stationary in space, and the bins are selected by the laboratory switching clock.

For a ray entering the detector at laboratory time $r$, the final rotation angles are
$$
\theta_j(r)=\int_0^w \ell_w(y)\beta_j(r+y)\,dy.
\tag{2}
$$
The detector-controlled unitaries on different qubits commute. The original crossing at the edge of the emitter occurred at $u=r-(D-\epsilon)$. If $r$ is in bin $j$ at distance at least $w$ from its left edge and $2w$ from its right edge, the ray is in the plateau of that bin throughout its transit. Then $\theta_j=\pi/2$ and all other angles are zero. The corresponding qubit flips, and the other qubits stay in $|0\rangle$. Bin boundaries leave a union of total length at most $Cnw$ on which the report can instead be missing, incorrect or ambiguous.

Each qubit can be read at the end of its own window. It never interacts again, so these qubit readings can also be deferred to the final time. Copying their basis outcomes when the readouts become available leaves all later tests on other degrees of freedom unchanged with the added copy forgotten. The same Hamiltonian can be implemented with a reusable qubit per channel and inert archive registers, by swapping the completed qubit into the archive before the next window. The smooth end intervals allow the swap to occur while the corresponding interaction is off.

## 2. Original labels, conditional states, and the boundary cost

In the chiral model without a spectral restriction, transport through the detector has an exact solution. Let $b_a(t,x)$ be the original field amplitude without the detector. With the detector it is tensored pointwise with
$$
W_a(t,x)|\mathbf0\rangle,\qquad
W_a(t,x)=\prod_j e^{-i\Theta_j(t,x)Y_{a,j}},\qquad
\Theta_j(t,x)=\int_{-\infty}^{x-D}
    \ell_w(y)\beta_j(t-x+D+y)\,dy .
\tag{3}
$$
The excited emitter component is the original $e(t)$ tensored with $|\mathbf0\rangle$. Indeed, (3) is the characteristic solution for the detector term and equals the identity on $[0,\epsilon]$. The field seen by the emitter and the return amplitude in its equation are therefore unchanged. Outside the emitter, each occupied characteristic retains its rightward motion. The pointer population transfer along a characteristic is consistent with the minimal Bell prescription: $\theta_j$ increases from zero to a value at most $\pi/2$, and the current for the occupied qubit direction is nonnegative. In the bin plateau the final flip is certain. This correlates the report with the actual ray's original crossing and gives a coupling of the verified time bin and detector label, without requiring a reading of any earlier emission/reabsorption events inside the source.

For any $t,x$, tracing out the qubits preserves the original position-resolved internal density $|b_a(t,x)\rangle\langle b_a(t,x)|$. Thus the detector with outcomes ignored preserves the source and output-count experiments of the two-sided model under the allowed emitter controls and position/count tests. As in the crossing model, future operations that coherently recombine outgoing time modes are outside these tests. The detector can dephase those modes.

At observation time $T+D-\epsilon=T+\epsilon$, read all the closed qubits. Report a unique flipped bit as its channel and bin, with multiple flips flagged. The mass of the possible mismatch region is at most $C_T nw$ by the uniform field-amplitude bound of the crossing model. For a fixed crossing in that region the sum of trace weights assigned to wrong reports is bounded by its incoming weight. Integrating gives $O_T(nw)$ joint trace error relative to the ideal partition of the original crossing, including the emitter and any reference. The ordinary crossing instrument at horizon $T$ differs by $O_T(\epsilon)$ from the continuum emitter instrument. The observation time here is later by $\epsilon$. The excited amplitude moves by $O(\epsilon)$, any additional unreported excitation in $[0,D]$ has weight $O(\epsilon)$, and ground-system propagation over this delay moves the conditional states by $O(\epsilon)$. This gives total error $O_T(\epsilon+nw)$ for the binned target at $T$.

The boundary scaling can be necessary for this family of positive gates. Fix a scaled spatial profile $\ell$ and require each qubit's gate to vanish outside its assigned bin. For a ray entering in the last $\gamma w$ of a bin, the angle available to the correct qubit is at most $\int_0^\gamma\ell(y)\,dy$. A fixed $\gamma>0$ makes this no larger than $\pi/4$, so correct classification probability is at most $1/2$ on an interval of length $\gamma w$ per boundary. If the crossing density is bounded below on the observation range, the probability of a wrong original-bin label is $\Omega(nw)$. This is a statement about paired original and reported labels. Cancellations in the unpaired histogram can make its errors smaller.

## 3. Finite positive energies with a projected density coupling

Restrict the field detuning momentum to $k\ge -K$ and add the common energy shift $K$ on the one-excitation space, as in the crossing model. Write $P$ for this band projection, with identity on the excited emitter and ancillary registers. The free physical field energies are $K+k\ge0$. Use the projected source $P g_\epsilon$ and detector $P V(t)P$, where $V$ is (1). At fixed $\epsilon,w,K$ these are bounded perturbations of a semibounded free Hamiltonian. The spatial multiplication profiles are specified before projection, so the projected densities have spatial tails. The model requires those band-projected couplings. It does not assert compactly supported local operators with the same profiles on a one-sided spectrum.

Let $\Psi(t)$ be the ideal two-sided vector with the detector, and $\Psi_K(t)$ the band vector with the same initial state, omitting the common phase. The free terms commute with $P$. In comparing the projected ideal vector $P\Psi(t)$ to $\Psi_K(t)$, the source defect has norm bounded by $C\|(I-P)g_\epsilon\|_2$. The detector defect is at most $Cw^{-1}\|(I-P)\Psi(t)\|$. At the final time one also adds the unprojected vector tail. Duhamel therefore gives
$$
\sup_{t\le T+\epsilon}\|\Psi_K(t)-\Psi(t)\|
\le C_{T,M}\epsilon^{-1/2}(K\epsilon)^{-M}
 + C_T(1+w^{-1})\sup_{t\le T+\epsilon}\|(I-P)\Psi(t)\|
\tag{4}
$$
for every fixed $M$, by smoothness of $g$. The two evolutions in (4) can both use deferred qubit readings. Earlier readings of already closed qubits are equivalent.

For any fixed integer $m\ge1$, the undecorated field $b_a$ has
$$
\|\partial_x^m b_a(t)\|_2\le C_{m,T}\epsilon^{-m+1/2},
\qquad
\|\partial_x^q b_a(t)\|_\infty\le C_{q,T}\epsilon^{-q},\quad q\ge0 .
\tag{5}
$$
The first bound follows by integrating the characteristic integral by parts once in the source time. Its endpoints cost $\|g_\epsilon^{(m-1)}\|_2$ and the source amplitude is uniformly Lipschitz by the memory equation. The second follows directly from $\|g_\epsilon^{(q)}\|_1$.

In (3) the positive-order spatial derivatives of $W_a$ live in the detector region and the transported boundary strips. At a fixed time their support has total length $O((n+1)w)$. To verify the support statement, outside $[D,D+w]$ the field has either yet to meet the gate or has received the whole integral in (2). This integral is constant whenever the transit interval is wholly in a plateau or wholly outside the windows. A ray's transit interval intersects at most two successive time windows. The bounds on $\beta_j$ and $\ell_w$ then give $\|\partial_x^r W_a\|_\infty\le C_r w^{-r}$ for $r\ge1$, with constants independent of $n$. Inside $[D,D+w]$ the same bound follows by differentiating (3), including the upper-limit term.

Combining these facts with the product rule and (5), for $w\le\epsilon$,
$$
\|\partial_x^m(b_a W_a|\mathbf0\rangle)(t)\|_2
\le C_{m,T}\left[
       \epsilon^{-m+1/2}
       +\sqrt{(n+1)w}\,w^{-m}
     \right].
\tag{6}
$$
Each term containing $r\ge1$ derivatives on $W_a$ is bounded by $C\sqrt{(n+1)w}\,w^{-r}\epsilon^{-(m-r)}$. The bound on $k<-K$ from $m$ derivatives and (4) gives the positive-energy vector error
$$
\mathfrak D_{\epsilon,w,K}\le
 C_{T,M}\epsilon^{-1/2}(K\epsilon)^{-M}
 +C_{m,T}(1+w^{-1})K^{-m}
       \left[\epsilon^{-m+1/2}+\sqrt{(n+1)w}\,w^{-m}\right].
\tag{7}
$$
Only a fixed number of channels is used. All steps allow a reference, and the constants do not depend on the number of measured bins.

The qubit outputs need only a basis measurement. Taking outer products, performing those measurements, and tracing out the field multiplies the norm bound in (7) by at most a constant. The resulting positive-energy joint error for the record and conditional emitter state is $O_T(\epsilon+nw+\mathfrak D_{\epsilon,w,K})$. For testing disturbance of the original emitter and count statistics, compare protocols with and without the detector to their two-sided counterparts. The latter agree for the allowed tests when the detector's outcomes are ignored. The same estimate controls discrepancies in the band model under those tests, with a terminal position report implemented using compressed effects. Exact copying of a closed qubit itself remains nondisturbing in the band model, since projection acts only on the field and cannot recouple a closed meter.

## 4. A continuum scaling and checks

Take $\Delta\asymp\epsilon$, $w\asymp\epsilon^2$, and $K=\epsilon^{-2-\nu}$ for any fixed $\nu>0$. Then $nw=O_T(\epsilon)$. In (7) choose $m$ large enough that $\nu m\ge5/2$ and $m(1+\nu)\ge5/2$, and fixed $M$ large enough for the source error. The joint binned instrument error is $O_T(\epsilon)$. The record delay is bounded by the known flight time $D-\epsilon$ plus the bin width, of order $\epsilon$. The source spectrum moves to higher positive carrier energy and the peak detector interaction is $O(\epsilon^{-2})$. The apparatus assumes ideal qubit basis reads and prescribed smooth switching.

With the full chiral model's verified original bins, any timestamp chosen inside the reported bin has error at most $\Delta$ except with probability $O_T(nw)$. If a continuous report is desired, adding independent uniform jitter inside each successful bin produces a continuous instrument at joint trace distance $O_T(\epsilon+\Delta)$ from the limiting counting instrument. Its quantum state density is the bin average. This estimate uses the time-Lipschitz operator-valued density of the limiting emitter under bounded controls. The bin itself is supplied by the detector. The within-bin jitter is classical postprocessing.

For a numerical control, I integrated (2) on 16 equal bins with uniformly sampled entry time, a normalized profile proportional to $z^2(1-z)^2$ and quintic switching ramps. At $w=1/64,1/128,1/256,1/512,1/1024$ the total mismatch probabilities were $0.267732,0.133866,0.066932,0.033464,0.016728$. Dividing by $nw$ gave values between $1.07056$ and $1.07093$. Distinct pointer configurations normalized to within $2.3\times10^{-16}$ and the plateau check gave unit correct-bin probability at numerical precision. A rectangular timing window, which maximizes the available correct-bin pulse near its right edge, still lost about $nw/2$ for this symmetric profile. These tests check finite transit and boundary loss. The band comparison is the analytic estimate (7).

The resource supplied by this construction is a separated output region with a timed coupling to fresh record memory. It realizes a read of the crossing bin without attempting to recover the earlier coherent preparation history.
