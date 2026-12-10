# How much detector record can one absorbed heat quantum create?

**Result.** A passive thermal memory can record information after it absorbs a single energy quantum. In a finite energy-conserving model, the maximum exact outcome rate is fixed by the dimensions of the energy shells before and after absorption. For a large bath of identical two-level cells at temperature \(T\), the best one-pass probability that a single available heat quantum \(\varepsilon\) produces an exact record of one of \(K\) equally calibrated outcomes approaches \(\min(1,e^{\varepsilon/(k_BT)}/K)\). The energy opens space for a record. A separate interaction determines which question the record answers.

## 1. Count the states the absorbed energy makes available

Let the measured system have alternatives described by orthogonal projectors \(P_1,\dots,P_K\). They commute with its Hamiltonian. Supply one transferable excitation in a two-level detector flag with ready state \(|e\rangle\) at energy \(\varepsilon>0\) and absorbed state \(|g\rangle\) at zero. The memory \(D\) starts in its finite Gibbs state \(\gamma=e^{-\beta H_D}/Z\), independently of the flag and the measured system. Here \(\beta=1/(k_BT)\). The unitary on flag and memory is controlled by the system projectors and preserves flag-plus-memory energy. The decoder sees the absorbed flag and can interrogate the memory. A source channel carrying the answer independently, or an additional initially prepared record register, is a different physical resource.

Fix a total energy \(E+\varepsilon\) in the initial excitation arm. Define \(n=d_E\) and \(m=d_{E+\varepsilon}\), the degeneracies of the memory shells before and after absorption. The initial memory conditional on \(E\) is \(I_n/n\). The transfer block \(A_j:\mathbb C^n\to\mathbb C^m\) for alternative \(j\) is a contraction. Its heated memory, before normalization, is
\[
\omega_j=A_jA_j^\dagger/n,\qquad
0\le\omega_j\le I_m/n .
\]
This inequality is the operative thermal restriction. Absorption can make the heated memory rank deficient, even though its input Gibbs state was full rank. The target shell can then contain states that exclude other alternatives. Conversely any such contraction is implementable by a unitary on the total-energy shell. A direct completion has the diagonal blocks \(\sqrt{I_n-A_j^\dagger A_j}\) and \(\sqrt{I_m-A_jA_j^\dagger}\), and off-diagonal blocks \(-A_j^\dagger\) and \(A_j\). The completion adds no work within the ideal shell model. These are finite thermal operations with a prepared excited flag. [Thermal operations and state resources](https://doi.org/10.1038/ncomms3059).

Recording the actual heat deposit can be done by an energy measurement of the flag and the final energy shell. Reading those energies alone leaves all states *within* a final shell available for the label measurement. This is the distinction from the repo's [fixed-energy copying benchmark](energy-shell-detector-records.md), where a controlled rotation confined to a Gibbs shell leaves the memory unchanged.

## 2. Exact labels and ambiguous heated outcomes

First require that **every absorbed flag** comes with an exact label. A positive effect giving the exact label \(j\) has zero overlap with the heated states of all other labels. If the decoder resolves every absorbed trial, the supports of \(\omega_j\) must be pairwise orthogonal. For a common absorption probability \(q_E\) on each label, each support therefore needs at least \(\lceil n q_E\rceil\) dimensions. The maximum common probability is
\[
q_E^{\rm exact\ heat}=\min\!\left(1,\frac{\lfloor m/K\rfloor}{n}\right).
\tag{1}
\]
For achievability transfer the same \(n q_E^{\rm exact\ heat}\) input basis directions on every label into mutually orthogonal target subspaces. The other input directions keep the flag excited. On the unheated branch, the no-transfer operator is identical for all labels and leaves the normalized source state unchanged. Thus an energy-conserving local instrument can have a sharp, Born-weighted readout on the successful branch with harmless unheated rejection. The hardware still has to measure the label inside the heated shell.

There is a second regime in which a measured absorption probability is prescribed and some heated trials may decline to give a label. Let \(t=n\Pr({\rm heat}\mid E,j)\) be the same for every \(j\). Then \(0\le t\le\min(n,m)\) and each heated support has rank at least \(r=\lceil t\rceil\). Define \(F_t(x)\) to be the piecewise linear sum of the largest \(x\) entries in \((1,\ldots,1,t-\lfloor t\rfloor,0,\ldots)\), with \(\lfloor t\rfloor\) ones and the fractional entry omitted at integer \(t\). The optimal exact-report probability per incident trial, averaged over the labels, is
\[
q_E^{\rm exact}(t)=\frac{1}{n}F_t\!\left(\frac{Q}{K}\right),\qquad
Q=\min\!\left(Kr,\left\lfloor\frac{K(m-r)}{K-1}\right\rfloor\right).
\tag{2}
\]
In particular, \(\Pr({\rm exact}\mid{\rm heat},E)=n q_E^{\rm exact}(t)/t\) when \(t>0\).

For the bound let \(S_j\) be a heated support and let \(k_j\) be the dimension of a complement in \(S_j\) to \(S_j\cap\sum_{i\ne j}S_i\). An exclusive effect on the heated state has effective rank at most \(k_j\), so its correct joint probability is at most \(F_t(k_j)/n\). The private complements of the other labels are independent modulo \(S_j\), giving \(\sum_{i\ne j}k_i\le m-\dim S_j\le m-r\). Capping each \(k_j\) at \(r\) keeps these inequalities and preserves \(F_t(k_j)\). The capped sum is therefore at most \(Q\). Concavity gives (2). To attain it, choose balanced integer private dimensions summing to \(Q\). Give label \(j\) the largest transfer eigenvalues in its private dimensions and put the rest in a shared subspace of dimension \(r-\min_j k_j\). The joint allocation fits in \(m\). The input singular directions are identical for each \(j\), so the unheated source still returns unchanged. A shared, uniformly random label permutation can make the average exact rate identical on every label. This permutation is an additional classical control retained in the readout. [Prior support calculation for a fixed-spectrum memory](energy-shell-detector-records.md).

For example, take \(n=2,m=5,K=3\). With every heated case conclusive, (1) gives \(q_E=1/2\). If instead both input directions are allowed to transfer, heat occurs every time. The optimal exact success fraction is \(2/3\), with the rest reporting inconclusive. The three states occupy private dimensions \(2,1,1\), plus one shared dimension. The higher exact yield costs extra heat on some trials that cannot declare the label.

## 3. A one-quantum limit and its thermodynamic regime

For equally weighted source calibrations, the joint probability of heating and reporting the right answer obeys a ceiling even when wrong answers are allowed. In shell \(E+\varepsilon\), every heated state is bounded above by \(I_m/n\). The traces of the \(K\) label effects sum to at most \(m\). Averaging over the initial Gibbs weights gives
\[
\Pr({\rm heat\ and\ correct})\le
\frac{1}{K Z}\sum_E e^{-\beta E} d_{E+\varepsilon}
\le \frac{e^{\beta\varepsilon}}{K}.
\tag{3}
\]
This holds even if the absorption probabilities differ across labels. If the heat rate is \(a\) and the calibrated conditional error is at most \(\delta\), necessarily \(a(1-\delta)\le e^{\beta\varepsilon}/K\). A nearly certain, nearly error-free \(K\)-label heated record therefore requires \(\varepsilon\) of order \(k_BT\log K\) in this single-pass architecture. The bound is on one supplied energy quantum and one initially thermal receiver with no other accessible memory resource. It makes no assumption about the external laboratory's reset or cooling cost.

The ceiling can be approached with \(N\) identical two-level cells of spacing \(\varepsilon\). At \(k\) excitations their input dimension is \(\binom Nk\), and after absorption the dimension is \(\binom N{k+1}\). In equilibrium \(k/N\) concentrates at \(p=(1+e^{\beta\varepsilon})^{-1}\). Applying (1) at each shell, the available ratio \((N-k)/(k+1)\) approaches \(e^{\beta\varepsilon}\) in probability, and bounded convergence gives the claimed saturation of (3). At the threshold \(\beta\varepsilon=\log K\), the leading finite-size deficit in the probability of an exact heated record is
\[
1-q_N=\frac{K+1}{\sqrt{2\pi K N}}+o(N^{-1/2}).
\]
At this threshold \(p=1/(K+1)\). The deficit before integer rounding is the positive part of \(((K+1)(k-Np)+K)/(K(k+1))\). The binomial central limit theorem and its bounded second moments give the stated coefficient. Thermal weight in shells where integer rounding could affect this coefficient is exponentially small.

| Binary record | 4 thermal cells | 100 thermal cells | Large-bath limit |
|---|---:|---:|---:|
| \(\beta\varepsilon=0\), infinite-temperature limit | 37.50% | 50.00% to two decimals | 50.00% |
| \(\beta\varepsilon=0.25\) | 45.44% | 64.10% | 64.20% |
| \(\beta\varepsilon=\log 2\) | 59.26% | 91.56% | 100% |

The shell rotations establishing the bath-size limit can require control across many cells. The proof provides an allowed unitary and gives no time bound for local spatial interactions in a large bath.

A prepared record clock changes the budget. If an accessible auxiliary register of dimension \(d\) is energy degenerate, initially independent, and has largest density-matrix eigenvalue \(\lambda_{\max}\), the same proof gives \(d\lambda_{\max} e^{\beta\varepsilon}/K\) in (3). The input weight per microstate is bounded by \(e^{-\beta E}\lambda_{\max}/Z\) and the output shell grows to dimension \(m d\). A maximally mixed clock has \(d\lambda_{\max}=1\). A prepared ready clock can instead carry additional record capacity. Continuous retries that measure the unheated flag and keep their clock or confirmation history must include that memory. A mere change of time ordering of a closed energy-conserving unitary with one initial excitation in the finite thermal receiver still obeys (3).

## 4. Put the heat flag and the physical outcome on separate tests

A small implementation can use an excited detector flag and two thermal spin cells. On source label \(j=0,1\), perform a resonant swap with cell \(j\) only when the other cell is in its ground state. The pair starts empty with probability \((1-p)^2\), and then the transferred excitation goes into orthogonal target states. Other initial configurations give the unheated flag. The resulting exact instrument is \(q P_j\rho P_j\) with \(q=(1-p)^2\). The unheated branch is \((1-q)\rho\) with the flag explicitly checked. Both probabilities are calculable by preparing the cells independently. The controlled swaps conserve total excitation energy. Repeating with fresh cells and fresh flag checks, under a separately calibrated Poisson attempt rate \(\nu\) and fixed source sectors, produces exact reports at rate \(\nu q\) with Born label weights. The physical timing source and the hardware that actually records the positive result have to be provided.

There is a control with exactly the same heating. Send the absorbed excitation into a common target state for both source branches. The heat count then gives no logical label. In the version with branch-specific targets, read the heat flag while leaving the memory's orientation coherent. On heated trials, conditional on the source projectors, align each private target basis to a common basis by energy-preserving rotations. The absorbed maps become identical because the input-side contractions were common. This erases the tag while leaving the transferred heat in its new shell, and ideally recovers the original entanglement with a protected reference. A sharp physical projection at absorption would instead leave Bell fidelity at most \(1/2\) on the affected binary trials. The test holds the heat pulse and receiver temperature fixed, changing only what the absorbed-state geometry makes readable. [Energy-conserving heat-marker comparison](heat-marker-eraser.md). [Limitations of ideal projective measurements with finite thermal resources](https://doi.org/10.22331/q-2020-01-13-222).

The calculation identifies a physical prerequisite for an absorber to write an exact outcome, and supplies a local example with definite readout statistics. Heat and thermal degeneracy constrain the available record. A law that says why a particular reported label becomes actual still has to account for the result of the protected-reference intervention.

### Reproduction

Run python absorption_record_capacity_check.py with NumPy and SciPy. The script exhaustively checks 100 private-slot allocation examples, builds 80 explicit energy-block unitaries with and without tag erasure, and checks the finite-bath probabilities and threshold scaling.
