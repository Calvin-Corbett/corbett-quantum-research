# Can an energy-conserving detector choose an outcome and leave silence harmless?

**Result.** A finite coherent energy reference can support an exact, repeatable quantum measurement on a calculable fraction of trials. The optimum for any finite ladder and any given pure reference is a linear program, and energy-conserving success operators attain it. Silence has a separate physical cost. If the intended measurement basis mixes energies, no positive exact success rate is compatible with a failure flag that leaves every input state intact under the stipulated energy-conserving model.

## 1. Compute the general optimum for an exact outcome that remains in the source

Continue the [finite phase reference analysis](finite-phase-reference-outcomes.md), which obtained the complete label probability when the source can be discarded and the minimum ladder width for a preserved output. Let \(K\ge1\) qubits have equal energy gaps \(\Delta\), and measure the \(X\)-basis strings \(\lvert x_X\rangle\). A pure reference \(\sum_{n=0}^{d-1}\alpha_n\lvert n\rangle\) has energies \(n\Delta\) and probabilities \(p_n=|\alpha_n|^2\). Use energy in units of \(\Delta\), extend populations by zero outside their support, and require an additive-energy conserving interaction and flags that commute with apparatus energy. Other stationary apparatus starts in a fixed energy state, or an incoherent mixture of them. There is no additional phase drive. Within successful trials require the source to be left in \(\lvert x_X\rangle\) for its reported label. This is a state-preserving measurement in that basis, and acceptance need not be deterministic. The general constraint that measuring a noncommuting observable requires an asymmetry resource is the Wigner–Araki–Yanase theorem. [Ahmadi, Jennings and Rudolph on invariant discrimination](https://doi.org/10.1088/1367-2630/15/1/013057). [Kuramochi and Tajima on additive conservation constraints](https://doi.org/10.1103/PhysRevLett.131.210201).

Let \(b_j=2^{-K}\binom Kj\) be the energy distribution of any input eigenstring and \(q_m=\min_{0\le j\le K}p_{m-j}\). For the successful output write \(s_r\) for the **unnormalized** population of the rest of the apparatus at energy \(r\), with the fixed initial ancillary energy offset subtracted. Optimizing over protocols at equal input priors gives
\[
 P_{\rm keep}(p)=\max_{s_r\ge0}
       \sum_{r=K}^{d-1-K}s_r,\qquad
 \sum_{r=K}^{d-1-K} b_{m-r}s_r\le q_m
                  \quad(K\le m\le d-1),
\tag{1}
\]
where \(b_j=0\) outside \(0,\ldots,K\). When the interval of \(r\)'s is empty, the optimum is zero. The phases of the reference enter the apparatus calibration, while its probabilities determine this optimum.

To prove (1), in total-energy block \(m\) the columns of the matrix of input eigenstrings are \(A_m=\operatorname{diag}(\alpha_{m-|j|})H\), where \(j\) runs over computational strings and \(H\) is their normalized Walsh matrix. A confirmed label contributes an output vector orthogonal to those of all other confirmed labels because the flags are orthogonal. Thus the successful output Gram matrix in that block is diagonal and bounded above by \(A_m^\dagger A_m\). Average that inequality over simultaneous XOR translations of all labels, implemented by source phase flips that commute with energy and a relabeling of the flags. This makes the successful Gram matrix a multiple of identity while preserving the input Gram matrix. The smallest input eigenvalue is \(q_m\), so the block success weight averaged over labels is at most \(q_m\).

Each successful output has a pure source state \(\lvert x_X\rangle\). In a dilation it therefore factors from the rest of the apparatus. Its total-energy distribution is the convolution of \(b\) with the possibly label-dependent rest population, and that population can be averaged over labels in the inequalities just obtained. Conclusive output has support only in \(K,\ldots,d-1\), where every input energy component can occur. Since the pure source includes both energies \(0,K\), the rest support must lie in \(K,\ldots,d-1-K\). This proves necessity.

For sufficiency choose the same rest amplitudes \(\sqrt{s_r}\) for every successful label, and in each block map the input columns to the corresponding components of \(\lvert x_X\rangle\sum_r\sqrt{s_r}\lvert r\rangle\) with their separate success flags. The output Gram matrix is \((b*s)_m I\), so (1) means the linear map is a contraction. Complete it to an isometry and then an energy-preserving unitary with an orthogonal inconclusive flag. Blocks with \(q_m=0\) have no successful amplitude. Their failure output completes the unitary in the same block. Reading the label need not reveal which energy block was occupied. Keeping these blocks coherent yields the correct source state on successful runs. For an arbitrary input, the accepted maps are \(P_{\rm keep}(p)\lvert x_X\rangle\langle x_X\rvert\,\rho\,\lvert x_X\rangle\langle x_X\rvert\), so the label on success has the Born distribution and acceptance is input independent. A calibrated implementation must keep any extra phase resources out of the detector stage.

## 2. Optimizing the reference changes the predicted success rate

The optimization over \(p\) is also linear: replace each constraint with all \(K+1\) inequalities \((b*s)_m\le p_{m-j}\) and \(\sum_n p_n=1\). Equivalently, for any normalized retained-rest profile \(w\) with allowed support, the best success probability associated with that shape is the inverse of its required population envelope:
\[
 \left[\sum_{n=0}^{d-1}\max_{0\le j\le K}(b*w)_{n+j}\right]^{-1}.
\tag{2}
\]
Divide by this sum to normalize the needed input \(p_n\). This gives the optimal preparation as well as the optimal success rate, without a nonlinear search over amplitudes.

At the minimum width \(d=2K+1\), the successful rest has a single energy \(K\). The normalized output block weights are then \(b\), and its moving maximum has sum \(1+K\max_j b_j\). In fact for any unimodal normalized profile, extending each positive level set by a \(K+1\)-site window adds \(K\) sites to its contiguous support, giving this formula by integration over levels. Thus the optimum at minimum width is
\[
 P^*_{K,2K+1}=\frac{1}{1+K\max_j b_j}.
\tag{3}
\]
For \(K=2,d=5\), the optimal coherent preparation has probabilities \((1,2,2,2,1)/8\). Half of all trials report an exact outcome and leave both qubits in that state. The previous uniform preparation gives \(40\%\). The energy probabilities alone cannot do this. Dephasing the optimized reference leaves the histogram intact and removes the resonant coherence.

For one qubit this optimization also has a closed form at every allowed width. Let \(d_0\) be the largest odd integer at most \(d\). Then \(P^*_{1,d}=(d_0-1)/d_0\). To prove it, the normalized total-energy success profile \(b*w\) is a convolution with \((1/2,1/2)\), so its even and odd total populations are equal. Among the \(d-1\) possible block indices \(1,\ldots,d-1\), the smaller parity set has \(\lfloor(d-1)/2\rfloor\) sites, requiring a height of at least \(1/(d_0-1)\). The envelope sum in (2) is \(1\) plus half of the profile's total variation including zero boundaries. It is at least \(1\) plus the height. For odd \(d_0\) the bound is attained by a uniform population on alternating rest levels, whose adjacent sum gives a flat distribution over all \(d_0-1\) blocks. Use the first \(d_0\) levels for even \(d\).

For arbitrary \(K\) and \(d\ge2K+1\), a uniform normalized profile on the \(d-2K\) retained rest levels gives a unimodal \(b*w\) of height at most \(1/(d-2K)\). The exact destructive-readout optimum from the earlier work bounds the other end:
\[
 \frac{d-2K}{d-K}\ \le P^*_{K,d}\ \le\frac{d-K}{d}.
\tag{4}
\]
Thus at fixed \(K\) the tradeoff for preserving the reported state changes the optimized probability by at most \(K^2/[d(d-K)]\) relative to destructive readout.

## 3. An inconclusive clock tick leaks information

Suppose an exact label is reported with total probability \(P>0\), and the failure flag is stipulated to leave every input unchanged. This hypothesis already fails if success is allowed to destroy the source. For two computational inputs of energies 0 and 1, the full successful output has the same total-energy block weights \(u_m\): its amplitude for each label is determined by projection onto \(\lvert x_X\rangle\), which has equal squared coefficient on every computational input. This reasoning uses the exact label condition and the complete set of success flags. The profile has \(\sum_m u_m=P\) and support within \(K,\ldots,d-1\).

If the failure map is a scalar multiple of the identity on the source, its Stinespring output has the same rest state for **all** source inputs. Take its unnormalized rest energy populations \(t_n\). Conservation for the two energy inputs would require both \(p_n-t_n=u_n\) and \(p_n-t_n=u_{n+1}\). Hence \(u\) would be constant and must be zero because it is finitely supported. An incoherent mixture of stationary ancillary energies cannot evade the conclusion: if the averaged failure map is proportional to the identity channel, each component contributes a positive Choi operator supported on the same one-dimensional ray. In each component the exact-label property still holds and the fixed-energy argument applies. Silent repeated trials with a finite autonomous energy reference therefore require a backaction mechanism or an additional resource.

A quantitative failure witness is available if the two input energy eigenstates separately preserve their populations on failure. On those inputs the normalized *rest* energy distributions conditioned on failure then differ by \((u_{n+1}-u_n)/(1-P)\). Their total variation obeys
\[
 D_{\rm fail}\ \ge\frac{\max_m u_m}{1-P}
                  \ge\frac{P}{(d-K)(1-P)} .
\]
For a pure finite reference and fixed initial ancillary energy, the normalized coherence of a superposition of the two energy states on failure is at most \(\sqrt{1-D_{\rm fail}^2}\), by the root-overlap bound for the rest-state energy record. A failure detector with energy-population errors can be tested for those errors directly. With one qubit, odd \(d\), and optimum \(P=(d-1)/d\), the right side of the total variation bound is one. Thus if the failure leaves the energy populations intact, it removes all interference between the energy states. In the attaining uniform reference construction, the two silent rest outputs can be the opposite ends of the ladder.

The physical benchmark uses two complementary confirmations: phase tomography of the states after the declared outcomes and an energy-superposition interference test conditioned on the inconclusive flag. A reference whose energy distribution is matched but whose resonant coherence is scrambled is a separate control. These identify a physical energy-conserving operation that supports an exact source record and its required null backaction. They do not explain why any one successful label becomes an actual result in an individual run.

Run [the numerical check](repeatable_energy_reference_check.py) with Python, NumPy, and SciPy. It verifies 475 cases for the optimization, explicit block contractions, and silent-branch bounds.
