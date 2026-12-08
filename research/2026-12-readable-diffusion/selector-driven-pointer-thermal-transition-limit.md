# Continuous readout with relaxation and thermal excitation

A pointer can lose its initial value through both a transverse Hamiltonian and direct bath transitions. Consider $H=(\Omega X+\Delta Z)/2$, continuous homodyne measurement of $L=\sqrt{\kappa}\,Z$ with efficiency $\eta$, and independent unobserved Markov channels $\sqrt{\gamma_\uparrow}\,\sigma_+$ and $\sqrt{\gamma_\downarrow}\,\sigma_-$. The two initial $Z$ labels are equally likely. The drive and detector are fixed, and the receiver uses the homodyne record. Here $\gamma_\uparrow$ and $\gamma_\downarrow$ are specified Lindblad rates. The model treats them as separate from the measurement channel.

Let $r=\Omega^2/(4\kappa)$ and $\Gamma=\gamma_\uparrow+\gamma_\downarrow$. In the limit $(r+\Gamma)/\kappa\to0$ with bounded $|\Delta|/(2\kappa)$, the optimal error over all observation durations vanishes precisely when
$$
 \frac{\eta\kappa}{r+\Gamma}\longrightarrow\infty .
 \tag{1}
$$
At finite signal per switching time, the full record has an asymmetric noisy-telegraph limit. The error in that limit has an explicit expression for two-way switching, and connects continuously, in the decision problem, to the known irreversible-decay error. The drive contribution to each transition rate has a detuning factor. The direct bath rates enter with their full strength.

The persistence of direct thermal transitions under strong monitoring and the Hamiltonian Zeno jump rate are established results. Optimal likelihood filters for classical switching during continuous qubit readout are also known. The calculation here gives the joint quantum-record limit when efficiency can vanish, then evaluates the initial-label error for the asymmetric limit, including the role of the equal preparation prior. [Bauer, Bernard and Tilloy, §III](https://arxiv.org/abs/1410.7231). [Slichter et al., driven-qubit Zeno measurements](https://arxiv.org/abs/1512.04006). [Ng and Tsang, Gaussian readout with a hidden Markov signal](https://arxiv.org/abs/1405.7262).

## From the quantum output to a noisy switching signal

Use the slow time and parameters
$$
 \nu=r+\Gamma>0,\quad s=\nu t,\quad B_s=\sqrt{\nu}\,Y_{s/\nu},
 \quad \lambda=2\kappa/\nu,\quad b=2\sqrt{\eta\kappa/\nu},\quad
 a_0=\Delta/(2\kappa),\quad \alpha=r/\nu,\quad
 g_i=\gamma_i/\nu,\quad g=g_\uparrow+g_\downarrow .
$$
In particular $\alpha+g=1$. Under reference Wiener measure for $B$, let $N=\operatorname{tr}\rho$ and $M=\operatorname{tr}(Z\rho)$ for the unnormalized state. Define $R=(\Omega/\nu)\operatorname{tr}[(-\sigma_y-iX)\rho]$, with $R=0$ when $\Omega=0$. Then
$$
 \begin{aligned}
 dN&=bM\,dB,\\
 dM&=[(g_\uparrow-g_\downarrow)N-gM-\operatorname{Re}R]\,ds+bN\,dB,\\
 dR&=\big[2\lambda\alpha M-(\lambda(1+i a_0)+g/2)R\big]\,ds ,
 \end{aligned}
 \qquad (N_0,M_0,R_0)=(1,\pm1,0).
 \tag{2}
$$
The bath contributes population drift and an additional coherence damping of $g/2$. The inefficient homodyne coefficient follows by rescaling the imperfect observation to unit noise variance. [Bouten and van Handel, imperfect-observation reference filter, Eq. (18)](https://arxiv.org/abs/math-ph/0508006).

Put $F=\lambda(1+i a_0)+g/2$. Since the detuning is constant, integration gives the exact identity
$$
 \int_0^s R_v\,dv=\frac{2\lambda\alpha}{F}\int_0^s M_v\,dv-\frac{R_s}{F}.
$$
Positivity gives $|M|\le N$, and $\mathbb E\sup_{s\le s_0}N_s^2\le4e^{b^2s_0}$. The coherence propagator gives $|R_s|\le2\alpha\sup_{v\le s}N_v$. Thus on bounded intervals with bounded $b$, the last term $R_s/F$ is $O(\lambda^{-1})$ in $L^2$ supremum norm. Also $\operatorname{Re}(\lambda/F)=(1+a_0^2)^{-1}+O(\lambda^{-1})$. The two-state comparison has upward and downward rates
$$
 a=g_\uparrow+\frac{\alpha}{1+a_0^2},\qquad
 d=g_\downarrow+\frac{\alpha}{1+a_0^2}
 \tag{3}
$$
and observation $dB=bS\,ds+dW$ with state $S\in\{+1,-1\}$ and independent Brownian noise. Its reference weights $\bar N,\bar M$ have the same trace equation as (2), with population drift $(a-d)\bar N-(a+d)\bar M$. [Zakai, finite-state filtering in Gaussian noise](https://arxiv.org/abs/0904.2888).

Subtracting the integrated equations gives an $O(\lambda^{-1})$ error in $L^2$ supremum norm for $(N,M)-(\bar N,\bar M)$ by Doob's inequality and Grönwall, as in the [drive-only calculation](selector-driven-pointer-efficiency-threshold.md#the-output-instrument-on-the-zeno-timescale). The likelihoods of an entire record with either terminal $Z$ outcome are $(N\pm M)/2$. Thus this is an $O(\lambda^{-1})$ total-variation comparison of the full record and terminal label at each fixed slow-time cutoff. The extra distance for retaining the final qubit is bounded by the reference mean modulus of the off-diagonal entry, at most $\frac12\sqrt{2\alpha/\lambda}$ from the coherence propagator and $\mathbb E N_s=1$. The comparison remains valid at a one-way switching limit. Its fixed-interval laws are continuous in the rates and in $b$, by coupling the jumps with a common marked Poisson process and comparing Gaussian drifts conditional on the two-state paths.

## The error over all observation times

Take a fixed slow-time cutoff $s$. The receiver given the record and qubit at $s$ can generate the rest of the output by applying the fixed Markov channel with fresh fields. It can also truncate the record. Its error therefore bounds the best all-history error from below. The record alone at $s$ gives the upper bound. At fixed $s$ the quantum comparison gives the classical record-plus-terminal and record-only errors as the limits of those bounds.

For $a,d>0$ use the stationary prior $\pi=a/(a+d)$ for the plus state as a change of measure. If $p$ is the posterior of the original initial plus label under that stationary law, the equal-preparation-prior error is the stationary expectation of
$$
 f(p)=\frac12\min\left\{\frac p\pi,\frac{1-p}{1-\pi}\right\}.
 \tag{4}
$$
Indeed each conditional likelihood is multiplied by the ratio of its equal prior to its stationary prior. The decision threshold in this posterior coordinate is $\pi$.

The stationary two-state chain obeys detailed balance. Reversing the chain and reversing the increments of its independent Gaussian noise converts an initial-label posterior into a final-state filter. The extra terminal state of the original problem becomes the initial state of the reversed filter. The Wonham pathwise contraction for rates $a,d$ bounds the difference of its posterior probability from that of the stationary-prior filter by $\exp(-2\sqrt{ad}\,s)$. Both filters use the same reversed observations. The function $f$ is Lipschitz, so the two cutoff errors agree as $s\to\infty$. At a one-way limit, the terminal label is the absorbing label except on an event of equal-prior probability $\tfrac12 e^{-(a+d)s}$. A record-only rule can plug in the absorbing label in any rule that uses the terminal state, so the gap also vanishes there. [Cohen and Fausti, Theorem 2.2](https://arxiv.org/html/2305.02256).

Taking the quantum limit first at fixed cutoff and then the cutoff to infinity gives convergence of the optimal all-history quantum error. The same cutoff argument proves continuity of the classical all-history error as one rate approaches zero. Only cutoff experiments need continuity in the rates.

## The exact asymmetric error

For the reversed filter started from the stationary prior, the law of the final posterior converges to the law of a posterior at a fixed time conditioned on its entire past. This follows by putting the stationary observations on a two-sided time axis and taking the martingale limit as the past interval grows. For $b>0$ the invariant law of the two-state Wonham posterior has density $w(p)/\mathcal Z$ on $(0,1)$. Solving the stationary forward equation gives
$$
 \varepsilon=\frac{1}{2b^2},\qquad
 \phi(p)=-\frac a p-\frac d{1-p}+(a-d)\log\frac p{1-p},\qquad
 w(p)=\frac{e^{\varepsilon\phi(p)}}{p^2(1-p)^2},\quad
 \mathcal Z=\int_0^1 w(p)\,dp .
 \tag{5}
$$
The posterior satisfies $dp=(a-(a+d)p)\,ds+2bp(1-p)\,dI$ with innovation Brownian motion $I$. The zero-current condition is $(p^2(1-p)^2w)'=\varepsilon(a-(a+d)p)w$, and (5) is its integrable positive solution. The forward equation in Chigansky gives this same condition. In the arXiv v2 display of Eq. (3.18), the coefficient of $\log[p/(1-p)]+1/(1-p)$ has the opposite sign in the exponent. Differentiating that display gives an extra $2(d-a)p$ in $p^2(1-p)^2\phi'(p)$. At $(a,d)=(0.2,0.8)$ the printed exponent even makes the density nonintegrable near $p=1$. [Chigansky, Corollary 3.4 and its proof](https://arxiv.org/html/math/0404515#S3.SS3).

The initial-label error is the expectation of (4) under (5). In particular,
$$
 \frac{d}{dp}e^{\varepsilon\phi(p)}
   =\varepsilon(a+d)(\pi-p) w(p).
$$
Hence each integral of the distance from $\pi$ on its own side of the threshold equals $e^{\varepsilon\phi(\pi)}/[\varepsilon(a+d)]$. Using (4) gives
$$
 \boxed{\displaystyle
 e_{\rm init}(a,d;b)=
 \frac12\left[1-\frac{e^{\varepsilon\phi(\pi)}}
 {\varepsilon(a+d)\pi(1-\pi)\mathcal Z}\right].}
 \tag{6}
$$
The normalization is explicit. With $\zeta=a/d$, $v=\varepsilon(a-d)$, $z=2\varepsilon\sqrt{ad}$ and $K$ the modified Bessel function,
$$
 \mathcal Z=2e^{-\varepsilon(a+d)}
       \sum_{j=-1}^{1} c_j\zeta^{(v+j)/2}K_{v+j}(z),
 \qquad (c_{-1},c_0,c_1)=(1,2,1).
 \tag{7}
$$
For (7), set $x=p/(1-p)$ in the normalization. The resulting factors are $x^{v+j-1}\exp[-\varepsilon(dx+a/x)]$. [NIST DLMF, Eq. 10.32.10](https://dlmf.nist.gov/10.32.E10).

The error is strictly positive at finite $b$ since (4) is positive on the interior. At $b=0$ it is $1/2$. With $a=d=1$, (6) is the [symmetric result](selector-driven-pointer-efficiency-threshold.md#the-limiting-error). With one nonzero rate $q=a+d$, use the known one-way result with $\Lambda=2b^2/q$: the error is $\tfrac12[1-\Lambda^{-1/\Lambda}e^{-1/\Lambda}/\Gamma_{\!E}(1+1/\Lambda)]$, where $\Gamma_{\!E}$ denotes the gamma function. Here $2b^2$ is the Gaussian relative-entropy rate for held labels with drift separation $2b$. The one-way model describes spontaneous relaxation when the driven transitions and upward rate both vanish on the switching scale. [Bugu, Eq. (9)](https://arxiv.org/html/2612.03896v1).

## Large signal in the limiting experiment

For fixed positive $a,d$ the formula gives
$$
 4b^2e_{\rm init}(a,d;b)
  =(a+d)\bigl[\log(2b^2)+1-\gamma_{\rm E}\bigr]
    -a\log a-d\log d+o(1),\qquad b\to\infty ,
 \tag{8}
$$
where $\gamma_{\rm E}$ is Euler's constant. To see this, let $L=-\log(z/2)-\gamma_{\rm E}$ and use $v=O(z)$ in (7). The integral representation of $K_v$ gives $K_v(z)=L+o(1)$: on the relevant integration interval of length $O(|\log z|)$, the $\cosh(vu)-1$ correction is $O(v^2|\log z|^2)$, and the tail beyond $2|\log z|$ is exponentially small. For $K_{1\pm v}(z)$ the gamma-integral representation gives $zK_{1\pm v}(z)=1\pm v L+o(\varepsilon)$. Dropping its factor $\exp[-z^2/(4t)]$ changes the gamma integral by $O(z^2|\log z|)$, by splitting at $t=z^2$. In (7) these estimates yield
$$
 \varepsilon(a+d)\pi(1-\pi)\mathcal Z
 = e^{-\varepsilon(a+d)}\zeta^{v/2}
   [1+\varepsilon(a+d)L+o(\varepsilon)] .
$$
Substitute $\phi(\pi)=-2(a+d)+(a-d)\log\zeta$ to obtain (8). The same expression at a one-way boundary, with $0\log0=0$, agrees with the known decay-only asymptotic. At fixed total rate the leading logarithmic term is common to all biases. The next term is highest for equal rates because $-a\log a-d\log d$ is maximized there. This is an expansion of the limiting classical error at fixed rates. [NIST DLMF, Eq. 10.31.2](https://dlmf.nist.gov/10.31.E2). [NIST DLMF, Eqs. 10.32.9–10](https://dlmf.nist.gov/10.32). [Bugu, §VI](https://arxiv.org/html/2612.03896v1).

## The threshold for a stable readable record

For bounded detuning, $a+d$ in (3) is bounded above and bounded away from zero. If $b$ fails to diverge, choose a subsequence with convergent bounded $b$ and rates. The fixed-cutoff argument gives a positive error in that subsequence. Thus $b\to\infty$ is necessary.

For sufficiency, under each physical hypothesis $z_0=\pm1$ the observation drift on the slow scale is $bm_s$, where $m_s$ is the normalized conditional mean of $Z$. The unconditional population satisfies $1-z_0\,\mathbb E m_s\le2s$, using (2), the mean coherence bound $\mathbb E_{\rm ref}|R|\le2\alpha$, and $\alpha+g=1$. The terminal flip probability is at most $s$. Relative to the record frozen at drift $bz_0$, Girsanov gives record relative entropy at most $b^2s^2$: use $(m-z_0)^2\le 2(1-z_0m)$ inside the integrated drift difference. Pinsker's inequality gives record total variation at most $bs/\sqrt2$. Choosing $s=b^{-3/2}$ makes this distance and the terminal flip vanish while the frozen sign-test error $\Phi(-b\sqrt{s})$ tends to zero. This proves (1) and gives a window where the actual record and terminal label jointly approach the frozen experiment. [Ng and Tsang, Gaussian likelihood representation, §III-B](https://arxiv.org/abs/1405.7262).

This example adds a bath condition to the continuum selector question. The drive can be reduced or detuned to extend the pointer lifetime. If independent upward and downward bath jumps still occur, their rate also has to be small compared with the accessible information rate. [Continuum selector question, PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Independent checks

A symbolic differentiation check gave zero residual for (5) and $2(d-a)p$ for the arXiv v2 display. Direct weighted-posterior quadrature in log-odds coordinates agreed with (6)–(7) within $10^{-13}$ over the checked grid, including a near-one-way case and $b$ up to $400$. At $b=1$ and total rate one, the errors were $0.264989$ for $(a,d)=(0.5,0.5)$, $0.263118$ for $(0.2,0.8)$, and $0.258029$ at the one-way boundary. A separate noisy-trajectory simulation at $(0.2,0.8)$ gave $0.263208\pm0.000425$ at slow time $10$, with one sampling standard error shown. Independent matrix exponentiation of the Bloch equations under detuning and two-way bath jumps confirmed an inverse-$\lambda$ terminal-population difference for each initial label. High-precision Bessel evaluation at $(0.2,0.8)$ and $b=4000$ confirmed the constant in (8) within $9\times10^{-6}$ in $4b^2e_{\rm init}$.
