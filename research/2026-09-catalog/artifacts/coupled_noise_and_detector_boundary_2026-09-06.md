# Coupled noise: what survives, what fails, and where measurement enters

6 September 2026. Research direction: Calvin Corbett. Source checking, derivations and numerical verification: assistant. Unreviewed working note. This is a continuation of `noise_revival_obstruction_and_repair_2026-09-06.md`.

**Status: application and verification of established mechanisms; no new physical discovery or research priority claimed.** Literature was checked before the numerical verification. No laboratory experiment, author outreach, or repository publication was performed.

## Plain-language outcome

The previous failure is avoidable: when the particle and its surroundings influence each other, the surroundings can both push it and absorb energy. An explicit closed model preserves the same position spread as a quantum oscillator's ground state. The earlier independent-innovation bound does not apply to this new model.

But reproducing that one state is a weak success. A known test using several detector settings rules out a much broader family: ordinary positive-probability hidden variables whose detector readings are linear combinations of pre-existing position and momentum. Adding more bath variables, longer memory, nonlinear motion or non-Gaussian noise does not fix this particular obstruction while that readout assumption stays fixed.

I then explicitly relaxed that assumption. A nonlinear detector rule can reproduce the two chosen target distributions. Its construction, however, uses those target distributions as instructions. I also checked whether changing to matrices automatically supplies quantum behavior: a tiny example creates noncommuting matrices from classical data while changing the meaning of second moments. A representation change alone cannot establish the missing physical measurement law.

**This branch ends at a concrete boundary:** coupled classical motion with a direct linear readout fails the excited-state test. More general detector dynamics remain possible, but the constructions obtained here do not derive the quantum probability rule independently. This is not a proof against all deeper deterministic or stochastic theories.

## 1. Prior work checked first

### Coupled environments and physical background fields

The microscopic derivation of noise together with friction is established. [Classical Open Systems coupled to Nonlinear Baths (2018)](https://arxiv.org/html/1807.07250v1) derives generalized Langevin descriptions from system–reservoir interactions and investigates nonlinear-bath corrections. That work supplies prior context for the standard harmonic-bath specialization below; our specialization is not a novelty claim.

Consensus identified two particularly relevant stochastic-electrodynamics papers, and their records were fetched before examination of primary texts:

- [Cetto and de la Peña, Role of the electromagnetic vacuum in the transition from classical to quantum mechanics (2022)](https://arxiv.org/pdf/2203.11393): this directly addresses the proposed origin of quantum behavior in background radiation and radiation reaction. In §3.2, transition-indexed response coefficients become matrix entries. The paper explicitly distinguishes the resulting operators from trajectories. The present readout obstruction therefore cannot simply be declared a refutation of its operator interpretation. What remains to be supplied for our project is a demonstrated preparation-and-detector map connecting the underlying motion to the required measurement statistics; deriving a response commutator alone does not supply that map. This is a scoped audit, not a verdict that the entire paper is false.
- [Boyer, The Classical Linear Oscillator in Classical Electrodynamics with Classical Zero-Point Radiation (2026), arXiv v1](https://arxiv.org/html/2603.13446v1): the analysis concerns energy balance, resonances and proposed excited states, including higher multipoles. The background spectrum has energy scale hbar times frequency over two. Matching an energy ladder or a mean energy does not itself demonstrate all quadrature distributions. The text examined does not supply the five-setting probability calculation below. That is a missing benchmark for our purpose, not a claim that an energy-balance calculation is intrinsically wrong. Publication metadata differs between retrieved records; the equation audit is tied to the linked arXiv version.

### The obstruction is already known

[Kot et al., Breakdown of the classical description of a local system (2012)](https://arxiv.org/html/1110.3060v2) use nonnegative polynomial tests reconstructed from quadrature measurements and report an experimental violation with a heralded optical state. Their empirical result has detector and preparation premises; it does not establish a premise-free ban on hidden variables.

[Fresta, Borregaard and Sørensen, Elementary test for non-classicality based on measurements of position and momentum (2015)](https://arxiv.org/html/1508.00828v1) develop the method further. Their Appendix A.3 contains the equally spaced finite-angle identity used here. The calculation in §3 below is an explicit specialization of established work, not a new no-go theorem. It avoids simulating an arbitrarily large family of models already excluded under the specified readout assumptions.

## 2. A jointly evolving particle and environment

Use the classical Hamiltonian

\[
H=\frac{p^2}{2m}+U(x)+\sum_j\left[\frac{\pi_j^2}{2m_j}+\frac{m_j\nu_j^2}{2}\left(q_j-\frac{c_jx}{m_j\nu_j^2}\right)^2\right].
\tag{1}
\]

All variables have ordinary classical values. There is no wavefunction. The shifted square includes the usual counterterm, fixing the chosen bare potential U. The full finite system evolves deterministically from its joint initial condition; apparent noise comes from unresolved bath coordinates.

Eliminating the bath exactly yields

\[
m\ddot x(t)+U'(x(t))+\int_0^t\Gamma(t-s)\dot x(s)\,ds=F(t),
\tag{2}
\]

\[
\Gamma(t)=\sum_j\frac{c_j^2}{m_j\nu_j^2}\cos(\nu_jt),
\]

\[
F(t)=\sum_jc_j\left[\left(q_j(0)-\frac{c_jx(0)}{m_j\nu_j^2}\right)\cos(\nu_jt)+\frac{\pi_j(0)}{m_j\nu_j}\sin(\nu_jt)\right].
\tag{3}
\]

The force and memory response follow from the same coupling. No white-noise approximation or fresh future random innovations are needed. For a finite bath the memory can recur; irreversible thermalization is not claimed.

For a normalizable canonical joint law proportional to exp(-H/Theta), where Theta is a positive energy scale, integrating over the shifted bath variables gives

\[
f_S(x,p)\propto\exp\left[-\frac{p^2/(2m)+U(x)}{\Theta}\right].
\tag{4}
\]

The shift has unit Jacobian and the Gaussian bath integral is independent of x. In this joint equilibrium,

\[
\langle F(t)F(s)\rangle=\Theta\Gamma(t-s).
\tag{5}
\]

Hamiltonian evolution preserves the joint canonical law. For U=m omega squared x squared/2,

\[
\operatorname{Var}(x)=\frac{\Theta}{m\omega^2},\qquad
\operatorname{Var}(p)=m\Theta.
\tag{6}
\]

Choosing Theta=hbar omega/2 matches the quantum ground-state position and momentum widths. This is a stationary joint law, so the position distribution also returns after a cycle. It demonstrates explicitly why the previous autonomous-noise obstruction is not universal.

**The price of this success:** the energy scale was selected to match the target; it was not derived. A single thermal energy scale also cannot equal hbar omega/2 for every oscillator frequency. Frequency-dependent nonthermal reservoirs lie outside that latter thermal observation and must be considered separately. Neither thermal equilibrium nor Gaussian noise is assumed in the broader next test.

The numerical example uses three bath frequencies (0.7, 1.4, 2.1), couplings (0.2, 0.35, 0.15), unit masses and omega=1. Matrix evolution preserves the covariance through times 0.1, 1, 2 pi and 20 to less than 5e-14 absolute error. This is numerical verification of the equilibrium identity, not evidence of spontaneous convergence into that equilibrium.

## 3. The stronger test: change the preparation, keep the readout rule

### Assumptions exposed

A candidate has a positive normalized distribution over some hidden state lambda. Lambda may include arbitrarily many bath variables, correlations and histories. At the time of the chosen measurement, there are two real functions X(lambda), P(lambda). For the same preparation, independently choosing detector angle theta produces the ideal reading

\[
Q_\theta(\lambda)=X(\lambda)\cos\theta+P(\lambda)\sin\theta.
\tag{7}
\]

There is no angle-dependent postselection or substitution of a different preparation distribution. Each run measures only one angle; simultaneous measurements of X and P are not assumed. Detector disturbance after a reading is not excluded. Equation (7) is nevertheless a substantive measurement assumption and must not be hidden behind the phrase 'classical physics'. Unknown detector noise must be included in a justified response model before applying this ideal test to laboratory data.

Marginalizing any additional hidden variables leaves a positive joint probability law for X,P. Thus hidden-state size and temporal complexity cannot by themselves evade the following calculation.

### Five settings suffice

Use dimensionless quadratures with quantum ground-state variance 1/2. Set theta_j=j pi/5 for j=0,...,4 and S=X squared + P squared. For k=1,...,4 the pointwise identity is

\[
S^k=\frac{4^k}{\binom{2k}{k}}\frac{1}{5}\sum_{j=0}^4 Q_{\theta_j}^{2k}.
\tag{8}
\]

To prove it, write X=r cos phi, P=r sin phi and expand cos to the even power 2k into Fourier modes exp(2il phi), with |l|<=k. The five-angle average annihilates every nonconstant mode when k<=4, leaving binomial(2k,k)/4^k. No rotational symmetry of the putative hidden distribution is required.

For the first excited oscillator state, each quadrature has density

\[
\rho_1(q)=\frac{2q^2e^{-q^2}}{\sqrt\pi}.
\tag{9}
\]

Its even moments of orders zero through eight are

\[
1,\quad\frac32,\quad\frac{15}{4},\quad\frac{105}{8},\quad\frac{945}{16}.
\tag{10}
\]

If a candidate with (7) reproduced these at the five settings, (8) would require

\[
\langle S^k\rangle=(1,3,10,42,216),\qquad k=0,...,4.
\tag{11}
\]

But an ordinary square is nonnegative at every hidden state:

\[
(S^2-12S+26)^2\geq0.
\tag{12}
\]

The required moments instead imply

\[
\begin{aligned}
\left\langle(S^2-12S+26)^2\right\rangle
&=216-24(42)+196(10)-624(3)+676\\
&=-28.
\end{aligned}
\tag{13}
\]

This contradicts positivity of the hidden probability law. The ground-state control gives +324, as it must for its positive Gaussian phase-space representation.

**This does not mean a real measured square has become negative.** The negative number is assembled from different measurement settings under the hypothesis that all readings are projections of one underlying pair. Nor is (13) the quantum expectation of the positive operator obtained by literally squaring the same polynomial of X-hat squared + P-hat squared. Those are different operations because the quantum operators do not commute.

The exact target moments were independently verified from the density integral and from oscillator creation/annihilation matrices, in addition to exact rational arithmetic. No experimental sample or significance claim is generated here.

### Scope, robustness and failure conditions

- A coupled Hamiltonian bath with direct readout (7) fails this benchmark, even with a specially prepared noncanonical state.
- So does nonlinear or non-Gaussian hidden dynamics with the same positive-law readout structure. This extension uses only the existence of the marginal probability law, not a dynamical approximation.
- The contradiction concerns the ideal excited-state statistics. The experimental antecedent in Kot et al. provides a separate reason to take this type of benchmark seriously, but its actual data and detector calibration were not reanalyzed here.
- For the mixture eta |1><1| + (1-eta)|0><0|, this fixed polynomial gives 324-352 eta and witnesses a violation only for eta>81/88. This is a sufficient threshold for this particular polynomial, not the optimal nonclassicality threshold or an experimental efficiency requirement.
- Finite sampling of eighth moments is sensitive to tails. A future data analysis needs uncertainty bounds, calibration and a predefined statistic. Exact arithmetic is enough for the present model obstruction; another Monte Carlo would not solve those experimental issues.

Thus the proposed two-preparation gate has a definite result: the ground state can be reproduced, while the first excited state cannot be reproduced across these settings under (7).

## 4. Actual escape: change the detector interaction

The previous conclusion has a real escape, not merely an unknown parameter. Drop (7). A detector may interact with the hidden state so that its reading is a nonlinear function of the setting and the underlying variables.

Here is a deliberately engineered construction demonstrating the limit of our obstruction. Let X,P be independent Gaussians of variance 1/2 and define Y_theta=X cos theta+P sin theta. Let

\[
F_0(y)=\frac{1+\operatorname{erf}(y)}{2},\qquad
F_1(y)=\frac{1+\operatorname{erf}(y)}{2}-\frac{ye^{-y^2}}{\sqrt\pi}.
\tag{14}
\]

These are the ground and first-excited target cumulative distributions. For a classical preparation label n=0 or 1, stipulate

\[
R_{n,\theta}=F_n^{-1}\left(F_0(Y_\theta)\right).
\tag{15}
\]

Since F0(Y_theta) is uniform on (0,1), R has exactly the chosen target density for every angle. For n=0 this is ordinary linear readout; for n=1 it is not. There remains a positive joint law over the hidden variables and possible outputs; the identity (8) no longer follows for R. This is why the test cannot be promoted into a ban on all hidden-variable descriptions.

An ideal classical pointer can even implement a prescribed smooth version of such a map. Write its coordinate as Z and conjugate momentum as Pi_Z. During an idealized measurement pulse, let the interaction Hamiltonian be H_int=g(lambda,theta) Pi_Z, with other evolution neglected and unit integrated pulse strength. The Poisson bracket of g with itself vanishes, so g is conserved during that pulse and Z_final=Z_initial+g. This establishes that allowing arbitrary readout interactions is a large freedom. The inverse-CDF function has singular derivative at the excited-state node, so this observation is only formal for that exact function; smooth approximations avoid this issue but only approximate its distribution.

**Why this escape is insufficient:** equation (15) contains the desired answers in F0 and F1, plus an assumed preparation label and hidden Gaussian law. It derives neither those preparations nor the physical coupling. It covers selected single-time marginals, not arbitrary superpositions, entangled continuations or complete detector dynamics. The construction is a sampling representation, not a solution of measurement and not a new model of nature.

The mathematical freedom to choose a detector response therefore keeps a broader branch open, while also explaining why a fitted histogram alone is weak evidence for a fundamental mechanism.

## 5. Further escape examined: can a larger mathematical representation do the work?

This addresses the original question about whether extending the formalism might expose a missing structure. Operator methods for classical mechanics are established, including [Morgan, An Algebraic Approach to Koopman Classical Mechanics (2020)](https://arxiv.org/abs/1901.00526) and [Katagiri, Measurement theory in classical mechanics (2020)](https://doi.org/10.1093/ptep/ptaa065). Those works investigate the relation between representations and measurement; their existence does not automatically establish an independently derived microscopic selector for this project.

A concrete algebra check makes the distinction visible. On a classical three-point space take commuting multiplication matrices

\[
D_x=\operatorname{diag}(1,-1,0),\qquad D_p=\operatorname{diag}(1,1,-2).
\]

Compress to the plane with orthonormal basis

\[
u=(1,-1,0)/\sqrt2,\qquad v=(1,1,-2)/\sqrt6,
\]

using the 3-by-2 matrix B with columns u,v. The compressed matrices are

\[
X_c=B^T D_x B=\begin{pmatrix}0&1/\sqrt3\\1/\sqrt3&0\end{pmatrix},\qquad
P_c=B^T D_p B=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\tag{16}
\]

They do not commute:

\[
[X_c,P_c]=\begin{pmatrix}0&-2/\sqrt3\\2/\sqrt3&0\end{pmatrix}.
\tag{17}
\]

But the map has not preserved multiplication:

\[
B^T D_x^2B-X_c^2=\begin{pmatrix}2/3&0\\0&0\end{pmatrix}.
\tag{18}
\]

So using the compressed matrix squared as the second-moment rule changes a prediction relative to squaring the original physical variable. The noncommuting form is real mathematics; equating it with the original detector statistics would be an additional claim.

In general, for an orthogonal projection R and commuting multiplication operators M_f,M_g on a suitable domain,

\[
[R M_f R,R M_g R]
=R M_g(I-R)M_fR-R M_f(I-R)M_gR.
\tag{19}
\]

The missing intermediate subspace supplies the difference. If compression preserved every relevant product, this route could not generate noncommutativity from a commutative algebra. The 2-by-2 example is not a canonical quantum position–momentum pair, and finite matrices cannot satisfy an exact nonzero scalar canonical commutator because its trace would disagree with the zero trace of a commutator.

This is an elementary diagnostic, not a novel theorem and not an allegation that the SED papers use this particular compression. Its implication for our research is practical: after any claimed emergence of quantum operators, check the complete map for measured products, probabilities, and interventions. A successful commutator calculation does not discharge those obligations.

## 6. Decision ledger and stopping point

| Attempt | What survives | What remains unresolved or fails |
|---|---|---|
| Joint classical oscillator bath | Noise and response from the same Hamiltonian; stable ground-width distribution at a selected scale | Does not select the quantum scale or reproduce the excited-state benchmark under direct readout |
| More bath variables, longer memory, nonlinear hidden motion | Legitimate extensions of dynamics | Cannot fix the finite-angle positive-law obstruction while (7) holds |
| Nonthermal frequency-dependent field | Not excluded by the thermal-width observation | Still needs correct preparations and a detector map; energy balance alone is insufficient |
| Nonlinear, setting-dependent detector map | Explicitly reproduces the two supplied target marginals | Target probabilities and preparation information are encoded in the map |
| Noncommuting effective operators | Can arise under representation changes | Multiplication and measured statistics require separate justification |

There is no new discovery to announce from this branch. The progress is that an imprecise demand for 'more complicated noise' has been replaced by a specific necessary change or failure: **a candidate with the tested statistics cannot retain all the direct-readout premises of (7).** This does not identify a uniquely weakest assumption across all possible theories. Alternatives include changing the measurement response, abandoning preparation independence, or predicting different statistics; each changes a declared premise and needs its own physical and empirical case.

It also corrects the proposed workflow: the detector cannot safely be postponed until after claiming that quantum behavior has emerged. How the hidden motion becomes a reading is already part of the single-system test.

I stop here because the constructed escapes are arbitrary unless a further physical law fixes the preparation and detector interaction. Neither the present noise hypothesis nor the audited source calculations determine a unique such law that I can justify and complete. A new simulation with an invented nonlinear response would fit whatever was built into it. This is a reasoned stopping point for this branch, not a claim that nobody can ever build a deeper theory.

## 7. Reproducibility

The code below checks a coupled-bath equilibrium and its force covariance; the exact polynomial contradiction; target moments using both integrals and finite oscillator matrices; the pointwise five-angle identity; a deliberately inadequate four-angle control; a positive ground-state control; the matrix-compression defect; and inverse-CDF sampling identities. It does not simulate laboratory measurements, establish model priority, or validate an experimental apparatus.

The Hamiltonian pointer argument is analytic and idealized; no claim of its physical implementation is made. The source-dependent mechanism assessments have the scope stated in §1.

### Verification code

```python
"""Verification of known coupled-bath and moment-obstruction mechanisms.
No laboratory data; no claim of novelty. Python 3, NumPy, SciPy.
"""
import json, math
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

out={}
# 1. Closed harmonic bath: all masses one, omega=1, k_B T=1/2.
nu=np.array([0.7,1.4,2.1]); couplings=np.array([0.2,0.35,0.15])
N=len(nu)+1
K=np.zeros((N,N)); K[0,0]=1+sum(couplings**2/nu**2)
K[1:,1:]=np.diag(nu**2); K[0,1:]=-couplings; K[1:,0]=-couplings
G=np.block([[K,np.zeros((N,N))],[np.zeros((N,N)),np.eye(N)]])
J=np.block([[np.zeros((N,N)),np.eye(N)],[-np.eye(N),np.zeros((N,N))]])
L=J@G; Sigma=0.5*np.linalg.inv(G)
assert np.min(np.linalg.eigvalsh(G))>0
assert abs(Sigma[0,0]-0.5)<1e-12
stationarity=np.max(np.abs(L@Sigma+Sigma@L.T))
errs=[float(np.max(np.abs(expm(L*t)@Sigma@expm(L*t).T-Sigma))) for t in [0.1,1,2*np.pi,20]]
# Force covariance from actual coupled equilibrium, not freshly injected kicks.
def force_row(t):
    row=np.zeros(2*N)
    row[0]=-np.sum(couplings**2/nu**2*np.cos(nu*t))
    row[1:N]=couplings*np.cos(nu*t)
    row[N+1:]=couplings/nu*np.sin(nu*t)
    return row
fdr=max(abs(force_row(t)@Sigma@force_row(s)-0.5*np.sum(couplings**2/nu**2*np.cos(nu*(t-s)))) for t,s in [(0,0),(1,.2),(5,3),(10,1)])
assert max(errs+[stationarity,fdr])<1e-11
out['closed_bath']={'position_variance':float(Sigma[0,0]),'max_stationarity_residual':float(stationarity),'max_time_covariance_residual':max(errs),'max_force_covariance_residual':float(fdr)}

# 2. Exact polynomial witness, independently from quadrature moments.
# W1 radial formal moments m_k = (2k+1) k!, but no Wigner
# probability interpretation is assumed in the physical inequality.
m=[F((2*k+1)*math.factorial(k)) for k in range(5)]
poly=[F(676),F(-624),F(196),F(-24),F(1)]
witness=sum(a*b for a,b in zip(m,poly)); assert witness==-28
qmom=[F(math.factorial(2*k+2),2**(2*k+1)*math.factorial(k+1)) for k in range(5)]
angleavg=[F(math.comb(2*k,k),4**k) for k in range(5)]
assert [qmom[k]/angleavg[k] for k in range(5)]==m
integral_err=max(abs(quad(lambda x,k=k:x**(2*k)*2*x*x*np.exp(-x*x)/np.sqrt(np.pi),-np.inf,np.inf,epsabs=1e-10)[0]-float(qmom[k])) for k in range(5))
# Operator-based independent check, basis sufficiently above max reachable level.
a=np.zeros((20,20),complex)
for n in range(1,20): a[n-1,n]=np.sqrt(n)
xhat=(a+a.T.conj())/np.sqrt(2); phat=(a-a.T.conj())/(1j*np.sqrt(2))
operator_err=0.; angles=np.arange(5)*np.pi/5
for theta in angles:
    qhat=xhat*np.cos(theta)+phat*np.sin(theta)
    for k in range(5): operator_err=max(operator_err,abs(np.linalg.matrix_power(qhat,2*k)[1,1]-float(qmom[k])))
# Pointwise finite-angle identity: no rotation-invariant classical law assumed.
rng=np.random.default_rng(20260906); points=rng.normal(size=(200,2)); identity_err=0.
for x,p in points:
    z=x*np.cos(angles)+p*np.sin(angles)
    s=x*x+p*p
    for k in range(1,5):
        recon=np.mean(z**(2*k))/float(angleavg[k])
        identity_err=max(identity_err,abs(recon-s**k)/(1+abs(s**k)))
# Deliberately use four angles: eighth-order identity must fail somewhere.
z=np.cos(np.arange(4)*np.pi/4)
four_angle_error=abs(np.mean(z**8)/float(angleavg[4])-1)
assert four_angle_error>0.01
assert integral_err<1e-9 and operator_err<1e-10 and identity_err<1e-12
# Ground state is a positive phase-space control; no negative witness.
m0=[F(math.factorial(k)) for k in range(5)]
ground=sum(a*b for a,b in zip(m0,poly)); assert ground==324
# Fixed witness for eta|1><1|+(1-eta)|0><0|; threshold only sufficient.
threshold=F(81,88)
assert ground*(1-threshold)+witness*threshold==0
out['finite_angle_witness']={'radial_moments':list(map(int,m)),'quadrature_even_moments':list(map(str,qmom)),'first_excited_value':int(witness),'ground_control_value':int(ground),'fixed_witness_mixture_threshold':str(threshold),'quadrature_integral_error':float(integral_err),'operator_moment_error':float(operator_err),'five_angle_identity_relative_error':float(identity_err),'four_angle_negative_control_error':float(four_angle_error)}

# 3. Coarse projection can create noncommutativity and change second moments.
u=np.array([1.,-1.,0.])/np.sqrt(2); v=np.array([1.,1.,-2.])/np.sqrt(6)
B=np.column_stack([u,v]); Dx=np.diag([1.,-1.,0.]); Dp=np.diag([1.,1.,-2.])
X=B.T@Dx@B; P=B.T@Dp@B
C=X@P-P@X; defect=B.T@Dx@Dx@B-X@X
assert np.max(np.abs(Dx@Dp-Dp@Dx))==0
assert np.allclose(C,[[0,-2/np.sqrt(3)],[2/np.sqrt(3),0]])
assert np.allclose(defect,[[2/3,0],[0,0]])
assert np.allclose(X,[[0,1/np.sqrt(3)],[1/np.sqrt(3),0]])
out['compression']={'commutator':C.tolist(),'second_moment_defect':defect.tolist(),'compressed_X':X.tolist(),'compressed_P':P.tolist()}

# 4. CDF detector escape. F1'=rho1, F0'=rho0. An inverse CDF
# driven by uniform U exactly supplies either declared marginal.
from scipy.special import erf
from scipy.optimize import brentq
def F0(x): return (1+erf(x))/2
def F1(x): return (1+erf(x))/2-x*np.exp(-x*x)/np.sqrt(np.pi)
quantile_err=0.
for target in (F0,F1):
    for u in [.001,.01,.1,.3,.7,.9,.99,.999]:
        x=brentq(lambda z:target(z)-u,-10,10,xtol=1e-13)
        quantile_err=max(quantile_err,abs(target(x)-u))
assert quantile_err<1e-12
out['cdf_lookup_escape']={'max_inversion_residual':float(quantile_err),'scope':'target marginal supplied, not derived; single-time sampling only'}
out['status']='all verification checks passed; known mechanisms, not new physics'
print(json.dumps(out,indent=2))
```

### Recorded output

```json
{
  "closed_bath": {
    "position_variance": 0.5,
    "max_stationarity_residual": 1.548724175497975e-17,
    "max_time_covariance_residual": 4.335420911161236e-14,
    "max_force_covariance_residual": 3.122502256758253e-17
  },
  "finite_angle_witness": {
    "radial_moments": [
      1,
      3,
      10,
      42,
      216
    ],
    "quadrature_even_moments": [
      "1",
      "3/2",
      "15/4",
      "105/8",
      "945/16"
    ],
    "first_excited_value": -28,
    "ground_control_value": 324,
    "fixed_witness_mixture_threshold": "81/88",
    "quadrature_integral_error": 1.4210854715202004e-14,
    "operator_moment_error": 2.842170943040401e-14,
    "five_angle_identity_relative_error": 1.143573816860822e-15,
    "four_angle_negative_control_error": 0.02857142857142847
  },
  "compression": {
    "commutator": [
      [
        0.0,
        -1.1547005383792517
      ],
      [
        1.1547005383792517,
        0.0
      ]
    ],
    "second_moment_defect": [
      [
        0.6666666666666663,
        3.729785719536182e-17
      ],
      [
        3.729785719536182e-17,
        0.0
      ]
    ],
    "compressed_X": [
      [
        -2.2371143170757382e-17,
        0.5773502691896258
      ],
      [
        0.5773502691896258,
        2.2931692615312076e-19
      ]
    ],
    "compressed_P": [
      [
        0.9999999999999998,
        2.4514267852689627e-17
      ],
      [
        2.4514267852689627e-17,
        -1.0000000000000002
      ]
    ]
  },
  "cdf_lookup_escape": {
    "max_inversion_residual": 1.9984014443252818e-15,
    "scope": "target marginal supplied, not derived; single-time sampling only"
  },
  "status": "all verification checks passed; known mechanisms, not new physics"
}
```
