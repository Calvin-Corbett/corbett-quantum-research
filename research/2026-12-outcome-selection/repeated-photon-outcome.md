# When can repeated photons first identify a detector outcome exactly?

**Result.** For four tetrahedral polarization marks, the third collected photon is the first on which an error-free outcome report can occur. A coherent reader reports by then on \(2/3\) of trials and by the fourth photon on \(8/9\). It can reach the optimum after every photon using a three-dimensional quantum memory between arrivals. A reader restricted to separate adaptive photon measurements and classical memory reaches at most \(28.18\%\) by photon three. The raw timing of the photons alone distinguishes neither receiver.

## 1. What each extra photon adds

Use the [four-label emitted photon](four-label-photon-eraser.md) with a stable source label \(j\) and two same-frequency polarization modes. A controlled reset lets the source emit another photon without changing its label. Conditioned on \(j\), the marker stream is a product of identical states, and all arrival, envelope and loss statistics are assumed common to the labels on the tested sample. On a coherent source input the controlled emission entangles the photon stream with the source. It does not require copying an arbitrary polarization state. A clocked, heralded input or an independent polarization-preserving arrival flag tells the receiver which photons have arrived without destructively measuring their polarization.

Choose phases so the four possible markers are \(e_0=|0\rangle\) and \(e_{\ell}=(|0\rangle+\sqrt2\,\omega^{\ell-1}|1\rangle)/\sqrt3\) for \(\ell=1,2,3\) and \(\omega=e^{2\pi i/3}\). Let \(G_n\) be the Gram matrix of \(n\) copies of each marker, including \(G_0\) with all entries one. Then \((G_n)_{ij}=\langle e_i|e_j\rangle^n\). A record that never reports the wrong label, with common success probability \(s\) on the four calibrated inputs, is possible exactly when \(G_n-sI\succeq0\). In an isometry with success branches \(\sqrt s|j\rangle\), the residual branches must have this positive Gram matrix. Conversely a factor of the residual Gram matrix and four orthogonal reports give an isometry of the input span. This is the usual Gram condition for unambiguous discrimination. Multiple identical copies of distinct qubit states first become linearly independent when the number of copies reaches the number of states minus one. The tetrahedron's rotations permute the physical states transitively, so averaging a receiver over that action makes the per-label success probabilities equal while preserving the balanced-prior average. The optimum balanced average therefore equals the optimum uniform probability \(s_n=\lambda_{\min}(G_n)\). [Chefles, multiple copies](https://arxiv.org/abs/quant-ph/0105016). [Chefles and Barnett, symmetric unambiguous discrimination](https://arxiv.org/abs/quant-ph/9807023).

The overlaps between \(e_0\) and the other three are \(1/\sqrt3\). For the directed cyclic pairs among the other three the overlaps are \(i/\sqrt3\) and its conjugate. After extracting \(G_n=I+3^{-n/2}A_n\), the uniform combination of the three outer labels and \(e_0\) give
\[
 \begin{pmatrix}0&\sqrt3\\ \sqrt3&2\operatorname{Re}i^n\end{pmatrix}
\]
for the corresponding block of \(A_n\). The two orthogonal Fourier combinations have eigenvalues \(2\operatorname{Re}(i^n\omega^{\pm1})\). Thus
\[
 \boxed{s_n=1-3^{-n/2}c_n,\qquad
 c_n=
 \begin{cases}
 1&n\equiv0\pmod4,\\
 \sqrt3&n\equiv1,3\pmod4,\\
 3&n\equiv2\pmod4 .
 \end{cases}}
\]
Up to count eight the success probabilities are \(0,0,0,2/3,8/9,8/9,8/9,26/27,80/81\), starting with count zero. Every label has zero success at counts one and two. The cumulative optimum also stays flat from count four through count six, despite a decrease in all pairwise overlap magnitudes. The phases of those overlaps enter the joint discrimination condition.

## 2. Reach the optimum at each real deadline

For the surviving branch \(j\) after \(n\) photons, store an unnormalized vector \(v_j^{(n)}\) with Gram matrix \(X_n=G_n-s_nI\). On arrival of the next photon, the Gram matrix of \(v_j^{(n)}\otimes e_j\) is \(X_n\circ G_1=G_{n+1}-s_n I\), where \(\circ\) is entrywise multiplication. This matrix is positive, which also shows \(s_{n+1}\ge s_n\). Use the coherent step
\[
 v_j^{(n)}\otimes e_j\ \longmapsto\
 \sqrt{s_{n+1}-s_n}\,|j\rangle_{\rm report}
 \ \oplus\ v_j^{(n+1)} .
\]
The two lists have the same Gram matrix, so the map is an isometry on the occupied span. It can be extended with auxiliary states. It requires a coherent interaction between the incoming polarization and a quantum memory. Interrogate the orthogonal report ports after each step and stop at the first nonblank result. A blank operation leaves the residual quantum memory for the next arrival. This gives \(s_{n+1}-s_n\) as the unconditional probability increment on every definite label and achieves the cumulative optimum at **all** photon counts in one protocol. The same argument works for the optimum uniform conclusive probability of any fixed set of pure markers presented as repeated copies.

For the four tetrahedral marks the residual ranks start \(1,2,3,2\) at counts zero through three and repeat with period four. Three memory levels between arrivals suffice, together with the current photon and orthogonal report states during a step. This is a discrete arrival implementation of the [coherent-memory receiver idea](continuous-record-receiver.md) across rank changes. It specifies finite isometries and leaves gate errors and transfer efficiencies for hardware calibration. With a source state of weights \(w_j=\operatorname{tr}(P_j\rho)\), the joint probability of first label \(j\) on photon \(n\) is \(w_j(s_n-s_{n-1})\). Since \(s_n\to1\), eventual label frequencies are the Born weights, and the number of collected photons to a report has mean \(\sum_{n\ge0}(1-s_n)=15/4\).

If polarization-preserving arrivals are driven by an independent Poisson clock of rate \(\gamma\), and the receiver can process each pulse or buffer it coherently, set \(x=\gamma t\). The time survival probability is
\[
 \Pr(T>t)=e^{-x}\left[
 (1+\sqrt3/2)e^{x/\sqrt3}
 +(1-\sqrt3/2)e^{-x/\sqrt3}
 -\cos(x/\sqrt3)\right].
\]
It follows by averaging the periodic failure coefficients over a Poisson count and using \(c_n=1+\sqrt3/2+(1-\sqrt3/2)(-1)^n-\cos(n\pi/2)\). The first report probability starts at \(x^3/9+O(x^4)\), as at least three photons are needed. The clock assumption sets the time scale, and the discrimination calculation sets the per-photon reporting probabilities.

## 3. Separate photon readings have a lower exact-report ceiling

For equally likely labels, consider any adaptive reader that measures each photon separately and retains only classical results between them, with no access to the source itself. A nonzero one-photon outcome can exclude at most one candidate, because any two different marker rays span the polarization space. To know the label exactly by photon three, the reader needs three distinct exclusions. An outcome excluding \(j\) must be of the form \(\lambda |e_j^\perp\rangle\langle e_j^\perp|\), and every remaining label has the same likelihood \(2\lambda/3\) for it. Thus the viable candidate set remains uniform along every successful exclusion history.

The first photon can always eliminate one possibility by the four-effect POVM \(\tfrac12|e_j^\perp\rangle\langle e_j^\perp|\). When there are three candidates after that, let \(e_\ell\) be the mark already excluded. The expectation of all eliminating effects for the remaining candidates on \(e_\ell\) is \((2/3)\sum_j\lambda_j\le1\). Every such effect occurs with probability \(4\lambda_j/9\) on the uniform remaining candidates. Hence the probability of a new exclusion on photon two is at most \(2/3\). The bound is attained by taking \(\lambda_j=1/2\) for each remaining candidate and adding the positive remainder as an inconclusive effect. Given a new exclusion, photon three faces a uniform pair with overlap magnitude \(1/\sqrt3\), so the optimal exact report probability is \(1-1/\sqrt3\). Multiplication gives the sharp three-photon limit
\[
 \boxed{\Pr(\text{report by photon three using separate measurements})
 \le \frac23(1-1/\sqrt3)\simeq 0.2818 .}
\]
The stated measurements attain all factors. Runs with a photon that fails to exclude a new viable label cannot be recovered by the third photon through this architecture. [Barnett and Croke, quantum state discrimination](https://arxiv.org/abs/0810.1970).

The comparison can be made using the same calibrated polarization source and arrival sequence while switching between the two readers. It tests whether separate classical records suffice for the specified exact reports. It also identifies a concrete process that creates a stable label: a coherent interaction with the accumulated photon information brings an orthogonal report port into the observed output. To ask whether nature had already selected one label before that report, stop after one or two photons and use the [protected-reference erasure test](four-label-photon-eraser.md) or jointly reverse the controlled emission. The timing and discrimination results concern physically readable reports. Whether any earlier unread event made one label actual remains a separate hypothesis. No lab run is reported here.

Run `python repeated_photon_outcome_check.py` to check the Gram spectrum, online isometries, timing law and classical-memory comparison.
