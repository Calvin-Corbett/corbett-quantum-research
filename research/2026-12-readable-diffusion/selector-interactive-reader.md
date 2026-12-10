# An exact distributed reader with less than one ebit

An explicit local protocol with classical messages in both directions implements the transported binary instrument across a fixed cut. A pure two-qubit pair with squared Schmidt weights $(2/3,1/3)$ suffices at every split of the excitation between the two regions. The entanglement cost of supplying this pair is $h_2(1/3)\simeq0.918296$ ebits. At a balanced split this improves the one-ebit upper bound on the exact local cost.

The two labs use the local vacuum and normalized one-excitation modes to identify the bath code
$$
|v\rangle=|00\rangle,\qquad
|u\rangle=\sqrt{p}\,|10\rangle+\sqrt q\,|01\rangle,\qquad
p+q=1 .
$$
The relative phase can be included in a local mode basis. The target operations on the code are $\rho\mapsto P_0\rho P_0$ and $\rho\mapsto P_1\rho P_1$, with $P_0=|v\rangle\langle v|$ and $P_1=|u\rangle\langle u|$, and the corresponding classical mark. Start with an independent meter pair
$$
|\eta\rangle=\sqrt{2/3}\,|00\rangle+\sqrt{1/3}\,|11\rangle .
$$
Write $|i,r\rangle_A$ or $|i,r\rangle_B$ for local bath occupation $i$ and meter qubit $r$ at Alice or Bob.

## Alice's first filter and Bob's two possible measurements

Alice applies a two-outcome local instrument with diagonal Kraus operators in the order $(00,01,10,11)$:
$$
M_0=\operatorname{diag}(1/\sqrt2,0,0,1),\qquad
M_1=\operatorname{diag}(1/\sqrt2,1,1,0).
$$
They satisfy $M_0^\dagger M_0+M_1^\dagger M_1=I$. Alice sends her outcome to Bob.

For outcome zero, the unnormalized vacuum and occupied states available to the two labs are
$$
\begin{aligned}
V_0&=\tfrac1{\sqrt3}|0,0\rangle_A|0,0\rangle_B,\\
U_0&=\tfrac1{\sqrt3}
 \big(\sqrt p\,|1,1\rangle_A|0,1\rangle_B
      +\sqrt q\,|0,0\rangle_A|1,0\rangle_B\big).
\end{aligned}
$$
Bob projects onto $|0,0\rangle_B$ and its complement, which gives the exact mark. This projection preserves both terms of $U_0$. Each lab can set the meter to a common basis state across the two occupied terms by a local occupation-controlled meter flip. The vacuum bath stays vacuum under those flips. The physical bath thus returns to $v$ or $u$ on the corresponding mark.

For outcome one, Bob uses the meter basis $|\sigma\rangle=(|0\rangle+\sigma|1\rangle)/\sqrt2$, with $\sigma=\pm1$. He performs the two-outcome projective measurement
$$
B_\sigma=|0,-\sigma\rangle\langle0,-\sigma|_B
            +|1,\sigma\rangle\langle1,\sigma|_B
$$
and sends $\sigma$ back to Alice. The two possible input states in this transcript are now
$$
\begin{aligned}
V_{1,\sigma}
 &=\tfrac1{\sqrt3}|0,-\sigma\rangle_A|0,-\sigma\rangle_B,\\
U_{1,\sigma}
 &=\tfrac1{\sqrt3}
   \big(\sqrt p\,|1,0\rangle_A|0,-\sigma\rangle_B
     +\sqrt q\,|0,\sigma\rangle_A|1,\sigma\rangle_B\big).
\end{aligned}
$$
Alice projects onto $|0,-\sigma\rangle_A$ and its complement to give the exact mark. The projection leaves the occupied superposition intact. Each lab can use a meter rotation controlled by bath occupation and the known $\sigma$ to put the two meters of $U_{1,\sigma}$ in fixed states without changing its bath amplitudes. The same rotations leave the vacuum bath in $v$. Bob's rotation in this branch uses $\sigma$ and does not require Alice's final mark.

## Exactness on the code and cost across the continuum cut

For either logical basis input, each of the three transcripts before the mark, namely outcome zero and outcome one followed by either sign, has probability $1/3$. Each final mark operation kills the other codeword and, after the local rotations and discarding the meters, returns its own codeword. For a pure test input $v\otimes r_0+u\otimes r_1$ with arbitrary reference vectors, each fine transcript and mark therefore contributes one third of the corresponding ideal marked density operator. Summing the three transcripts gives the ideal instrument, and linearity covers mixed inputs. A standalone calculation checked all six fine marked Choi matrices and both pooled maps on 40 splits with complex relative phases. The largest observed Choi-entry residual was below $9\times10^{-16}$. The calculation also checked completeness on the full bath and meter input.

With outcome one, the vacuum and occupied states before Bob's reply have overlapping support on Bob's side. The occupied contribution from Alice's excitation is supported on Bob's $|0,0\rangle$, which also occurs for vacuum. Bob's message makes the decisive supports orthogonal on Alice's side. This is the early reverse communication required by the [cost bound for reading before a reply](selector-distributed-feedback-cost.md#the-exact-cost-when-the-receiver-can-read-before-replying). The meter measurement in the superposition basis is also outside the [class that retains orthogonal Schmidt labels](selector-distributed-feedback-cost.md#protocols-that-retain-an-orthogonal-resource-label) through every branch.

At a cut with $p\ge q$, the local occupation and replacement construction uses $h_2(q)$ ebits. Taking the lower of these two explicit upper bounds gives
$$
E_{\min}^{\rm two\text{-}way}(p,q)\le h_2(\min\{q,1/3\}).
$$
The new protocol reduces the cost whenever the smaller occupation probability exceeds $1/3$, including $p=q=1/2$. The [certified lower bounds](selector-ppt-relaxation.md#a-certified-numerical-lower-bound) at the balanced cut still leave a gap to this upper bound.

This is a reader at a specified cut of the continuously transported mode. In the branch with a reply, the stated ordering requires Alice's message to reach Bob and Bob's sign to reach Alice before she produces the mark. With distance $d$ and signalling speed at most $c$, that branch takes at least $2d/c$ from Alice's first readout, plus local operation time. The local bath modes must remain available over the relevant readout and correction windows. In the continuously moving model this condition requires a physical way to keep or track those modes during the delayed readout.

The [two-site delayed construction](selector-delayed-moving-reader.md) gives bounded local loading and release pulses with the bath hopping active. When the hopping participates directly in the readout, it also gives an exact single-pointer reader with zero shared entanglement.
