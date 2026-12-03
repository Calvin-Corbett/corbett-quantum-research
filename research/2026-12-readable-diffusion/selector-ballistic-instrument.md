# The full marked instrument at ballistic detector scale

The [classical label limit](selector-late-readout-bounds.md#a-matching-lattice-limit-for-detector-radius) gives half the escaped packet weight as the optimal equal-prior report error. Requiring the post-measurement bath state and its reference correlations changes the radius requirement. For a detector with a sublinear observation window, the optimum full marked-instrument error tends to a three-dimensional static semidefinite optimization evaluated at the ballistic tail weight. At small error the allowed shortfall from the ballistic radius is fourth order in the error tolerance.

## Reducing the live detector to a padded spatial cut

Use the excitation-preserving detector model of the [late-start obstruction](selector-late-continuum-readout.md). The bath is the one-dimensional nearest-neighbor walk with hopping $g\ne0$, initially excited at site zero a time $t_0$ before the detector arrives. The detector addresses $S_R=[-R,R]$, runs for time $T>0$, and has total residual interaction action at most $A$. The vacuum is the other logical input. The ideal marked instrument projects on the vacuum and the transported excitation, then evolves the bath freely to delivery. Use half the diamond norm on this two-dimensional input code, with a classical mark in the output. In particular the test can retain any quantum reference.

Remove the free evolution and express the detector in a frame centered at $c=T/2$. On bath and apparatus together, write $U_0(s)$ for the free bath unitary in the apparatus frame, including the identity on a stored apparatus excitation. The interaction generator in the centered frame is
$$
U_0(t-c)^*D(t)U_0(t-c).
$$
The input code in this frame is the vacuum and the packet at age $t_0+c$. The terminal free rotation has no effect on the error.

For comparison, cut the two hopping links between $[-R-L,R+L]$ and its complement, for an integer guard $L\ge1$. Denote the cut free unitary by $U_{\mathrm{cut}}$. The comparison interaction replaces $U_0(t-c)$ by $U_{\mathrm{cut}}(t-c)$ in the displayed generator while keeping the same $D(t)$. It induces a marked operation local to the enlarged interval and the apparatus, since the cut free evolution acts independently on the exterior. No modification of the physical detector's return state is needed to use this comparison.

Write $Q$ for projection onto a bath excitation in $S_R$ with neutral apparatus, together with states carrying the excitation in the apparatus. Then $D(t)=QD(t)Q$. On the bath one-excitation sector, Duhamel's formula for $U_0(s)-U_{\mathrm{cut}}(s)$ inserts the two deleted hopping terms at the boundaries. Their norm is at most $2|g|$. The exponential position weight estimate from the [lattice label bound](selector-late-readout-bounds.md#a-matching-lattice-limit-for-detector-radius) gives, for each $\nu>0$,
$$
\|Q(U_0(s)-U_{\mathrm{cut}}(s))\|
 \le 2\sqrt2\,|g|\,|s|\,e^{-\nu L+2|g||s|\sinh\nu}.
$$
The difference vanishes on the stored-excitation sector. Inserting the projection $Q$ on each side of $D(t)$ shows that the two centered generators differ in norm by at most $2\|D(t)\|\|Q(U_0(t-c)-U_{\mathrm{cut}}(t-c))\|$. Integrating gives a unitary operator-norm difference at most
$$
\eta_{\mathrm{cut}}=2\sqrt2\,|g|\,A T\,e^{-\nu L+|g|T\sinh\nu}.
$$
The same bound holds for half the diamond distance of their marked instruments, since preparation, readout and partial tracing are contractive and the bound is unchanged after tensoring a reference. The cancellation of free evolution makes this estimate independent of the initial amplitude at the cut boundary.

## The exact static optimization

Let $q$ be the probability of the excitation outside the accessible interval and $p=1-q$. Write the two logical states as $V=|00\rangle$ and $U=\sqrt p\,I+\sqrt q\,O$, where $I=|10\rangle$ and $O=|01\rangle$ use the normalized local and exterior parts of the packet. Choose their phases so the coefficients are real. Let $\mathcal F(q)$ be the infimum half-diamond distance of an excitation-preserving local instrument from the ideal marked instrument on this code. The local apparatus can keep an excitation that is removed from the bath.

Local output compression onto the local vacuum and occupied code mode is without loss. It leaves the ideal outputs unchanged, and the part outside the local code can be reset to local vacuum. Any local marked map after this compression sends local-vacuum weight $a_j$ into vacuum, sends local-occupied weight $b_j$ into occupation and weight $c_j$ into vacuum, and multiplies the surviving coherence by $d_j$. For the two marks $j=0,1$, complete positivity is equivalent to $c_j\ge0$ and $\begin{pmatrix}a_j&d_j\\ \bar d_j&b_j\end{pmatrix}\succeq0$, with the corresponding total population conservation.

The diamond distance can be tested on inputs with orthogonal reference vectors for the two codewords. To see this, take any pure input and its number-phase flip, flag them in a reference, and mix equally. The two errors are equal by number covariance and averaging with a retained flag preserves that error. Purifying the flagged mixture can only increase the error and gives a diagonal code marginal, hence orthogonal reference vectors for the two codewords.

On such a test, any local loss $c_j$ adds weight to the global vacuum with the occupied input's reference vector. This block is orthogonal to the target and to the other output blocks. Moving that weight to $b_j$, with the same $d_j$, removes the loss block and adds a positive diagonal term to another block. The trace norm can increase there by at most the weight removed. Thus one may set $c_j=0$. In the zero-mark branch, a local phase flip on the occupied output changes the sign of $d_0$ and preserves the ideal zero-mark output. Averaging gives $d_0=0$ without increasing the error. Averaging with complex conjugation makes $d_1$ real.

Consequently, choose $a=a_1$, $b=b_1$, $d=d_1$ in the compact set $0\le a,b\le1$, $d^2\le ab$. Use $(a_0,b_0,d_0)=(1-a,1-b,0)$. On the basis $(V\otimes|0\rangle_{\rm ref},I\otimes|1\rangle_{\rm ref},O\otimes|1\rangle_{\rm ref})$ the unnormalized Choi block of mark $j$ is
$$
C_j=\begin{pmatrix}
 a_j&\sqrt p\,d_j&\sqrt q\,a_j\\
 \sqrt p\,d_j&p\,b_j&\sqrt{pq}\,d_j\\
 \sqrt q\,a_j&\sqrt{pq}\,d_j&q\,a_j
\end{pmatrix}.
$$
The ideal Choi blocks are $F_0=\operatorname{diag}(1,0,0)$ and $F_1=|r\rangle\langle r|$ with $r=(0,\sqrt p,\sqrt q)$. All other Choi entries vanish. The [diamond-norm dual](https://arxiv.org/abs/1207.5726), specialized to this Hermiticity-preserving difference, gives $\mathcal F(q)$ as the minimum of $t/2$ subject to the three real parameters above and
$$
Y_j\succeq\pm(C_j-F_j),\quad
 \sum_j (Y_j)_{00}\le t,\quad
 \sum_j\big((Y_j)_{11}+(Y_j)_{22}\big)\le t ,
$$
with $Y_j$ real symmetric. The dual can be pinched by mark and compressed to the indicated Choi support, and its partial trace over output is diagonal. This optimization keeps the full marked bath output and all references. The compact set of local parameters and continuity of the Choi matrices also give continuity of $\mathcal F$ on $[0,1]$.

Numerical values include $\mathcal F(0.1)\simeq0.338305$, $\mathcal F(0.5)\simeq0.597392$, and $\mathcal F(1)=1/\sqrt2$. The last value follows directly from the symmetric random mark at $q=1$ and the equal-weight reference test. At the three example tails the optimal equal-prior label errors by themselves are $0.05$, $0.25$, and $0.5$.

## Achieving the static comparison while the bath moves

The static maps with $c_j=0$ have a local unitary dilation controlled by occupation of the selected local code mode. Choose the initial pointer state to be its desired vacuum output, so the dilation acts as identity on that branch. On the occupied mode let it apply a meter unitary $e^{-iK}$ with a Hermitian logarithm satisfying $\|K\|\le\pi$. The meter vectors and its final mark measurement can realize exactly the populations and coherence of the static optimization, by the two-by-two positivity constraints. The detector needs only neutral meter degrees of freedom for this construction.

Choose the local mode in $[-R+1,R-1]$ and let $P$ be its occupation projector. Put $G(s)=e^{if(s)P\otimes K}$ for a monotone schedule with $f(0)=1$ and $f(\tau)=0$. The [local gauge construction](selector-late-continuum-readout.md#exact-encoding-at-an-addressable-initial-cut) uses $G H_0G^*+i\dot G G^*$ during the pulse. It applies the desired unitary at the input of that free propagation window. Its additional bath terms are confined to $S_R$, because hopping is nearest-neighbor. The action of the added terms is at most $\pi+4|g|\tau$. For any $A>\pi$ and $T>0$ choose a positive $\tau\le T$ satisfying this budget. The rest of the window can be free evolution. This uses a total-action cap, with no separate peak cap.

The upper construction therefore achieves $\mathcal F(q_{\mathrm{in}})$, where $q_{\mathrm{in}}$ is the tail outside $[-R+1,R-1]$ at detector arrival. The cut comparison gives the lower estimate $\mathcal F(q_{\mathrm{out}})-\eta_{\mathrm{cut}}$, where $q_{\mathrm{out}}$ is the tail outside $[-R-L,R+L]$ at the midpoint age $t_0+T/2$. An interval with no accessible mode can use the random-mark construction instead.

## The ballistic limit and the fourth-power radius law

Let $t_0\to\infty$, $R/t_0\to v\ge0$, $T/t_0\to0$, and $\log(1+A)/t_0\to0$, with $A>\pi$. Choose $\nu=1$ and a guard length $L=o(t_0)$ large enough for $\eta_{\mathrm{cut}}\to0$, for example the ceiling of $|g|T\sinh 1+2\log(1+A)+2\log(1+T)+\sqrt{t_0}$. Both tail weights then converge to the same tail of the [arcsine weak limit](https://arxiv.org/abs/quant-ph/0408140),
$$
q_\infty(v)=1-\frac2\pi\arcsin\!\left(\min\{1,v/(2|g|)\}\right).
$$
Continuity of $\mathcal F$ and the two estimates give the sharp limit
$$
\lim_{t_0\to\infty}\Delta_*=\mathcal F(q_\infty(v))
$$
for the optimal full marked-instrument error. This is for a code with known transported input and the stated excitation-preserving controls.

For a small target error $\varepsilon$ after this ballistic limit, use the [sharp static small-tail result](selector-transported-label-locality.md#classical-report-versus-the-full-marked-state), $\mathcal F(q)\sim C\sqrt q$ with $C=(1+\sqrt2)/2$. The fraction $v/(2|g|)$ of the ballistic radius is $\cos(\pi q_\infty/2)$. Hence the largest asymptotic radius shortfall compatible with the full instrument error is
$$
1-\frac{v}{2|g|}\ \sim\ \frac{\pi^2}{8 C^4}\,\varepsilon^4 .
$$
For an equal-prior label-only error of $\varepsilon$ the corresponding shortfall is asymptotic to $\pi^2\varepsilon^2/2$. The limits here take the packet age large first and then the error tolerance small. They concern the full marked operation and the label error, respectively, with the factor of one half in trace distance.

Standalone numerical checks evaluated the three-dimensional SDP at ten tail weights against a direct reference trace-norm maximization, with maximum discrepancy below $2.1\times10^{-10}$. A finite-chain calculation also checked the free-propagator estimate at four guard widths.

The [outgoing-mode comparison](selector-outgoing-mode-bound.md) extends this ballistic limit to arbitrarily long observation windows under subexponential total control action, and to a free particle on the spatial line.
