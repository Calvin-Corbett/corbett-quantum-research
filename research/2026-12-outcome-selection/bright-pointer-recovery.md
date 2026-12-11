# Bright optical pulses, recovered coherence and ordinary phase noise

Bruno et al. displaced one half of an optical entangled state, then reversed the displacement before measurement. At about 516 photons in the displacement, the measured fringe visibility fell from 0.966 to 0.721. The input-normalized interference term inferred from the same four plotted series was 0.0271 at zero displacement and 0.0287 near 516 photons. A separate experiment by Lvovsky et al. recovered concurrence of about 0.426 after a nominal displacement of $1.6\times10^8$ photons. These tests move the phase through a bright optical degree of freedom. An early compulsory exact projection on that bright mode that destroys its entanglement would leave no entanglement for a later local inverse to recover. [Bruno et al.](https://doi.org/10.1038/nphys2681), [Lvovsky et al.](https://doi.org/10.1038/nphys2682).

## Separate loss of contrast from loss of the interference term

I read 44 vector-marker centers in Bruno et al., Fig. 4. In their convention, $p_{mn}$ labels counts in the displaced arm first. The plotted legend assigns the increasing single-count series to $p_{10}$. At zero displacement the two single-count numbers listed in the main text appear in the opposite order from the plotted legend. I used the plotted assignment throughout. Their sum, which determines the interference term, is independent of that assignment. The readback uses point estimates from the figures. [Bruno et al., arXiv version, Fig. 4 and Results](https://arxiv.org/abs/1212.3710).

| Displacement photons | Raw fringe visibility $V$ | $V(p_{01}+p_{10})$ | Concurrence witness |
| ---: | ---: | ---: | ---: |
| 0 | 0.9656 | 0.02709 | 0.02084 |
| 229 | 0.8551 | 0.02896 | 0.01013 |
| 401 | 0.7718 | 0.02844 | 0.00486 |
| 516 | 0.7213 | 0.02869 | 0.00207 |
| 573 | 0.6530 | 0.02698 | $-0.00081$ |

The witness uses the paper's detection-level formula $V(p_{01}+p_{10})-2\sqrt{p_{00}p_{11}}$, with $1-p_{01}-p_{10}-p_{11}$ as an upper bound on $p_{00}$. A negative witness value leaves entanglement unverified at that point. The interference term is $2|x|$ in the two-mode counting model used by the paper, normalized per source herald, including nondetections. The falling visibility is accompanied by increasing $p_{10}$ and $p_{11}$ while the inferred $2|x|$ stays between 0.02698 and 0.02896. The larger coincidence penalty makes entanglement harder to certify. This comparison uses the plotted central values and carries no shot-level rejection significance.

The four Lvovsky attenuation markers give concurrence about 0.126, 0.228, 0.260 and 0.426 at transmissions 0.135, 0.322, 0.500 and 1.000. The article reports at most 1.2% population outside the plotted zero/one local number subspace. Even if the plotted concurrence were normalized to that subspace, keeping a factor of $0.988$ gives a lower contribution of about 0.421 to the successful local projection followed by flagged tomography. By convexity of concurrence on the locally projected qubits, at least that much of the heralded ensemble must be outside any component that was already separable at the bright stage, assuming the later apparatus acts locally on the two modes with no replacement entanglement. This gives a conservative central upper fraction of about 0.579 for a separable component, with no statistical error interval. A local coherent displacement does not reproduce all the physics of a dissipative avalanche detector. [Lvovsky et al., Fig. 3 and Methods](https://arxiv.org/abs/1212.3713).

## Three vacuum-reference probabilities predict the counting artifact

The covariance of linear optical loss is exact. For the pure-loss channel $\mathcal L_\eta$,

$$
\mathcal L_\eta\!\left(D(\alpha)\rho D^\dagger(\alpha)\right)
=D(\sqrt\eta\,\alpha)\mathcal L_\eta(\rho)D^\dagger(\sqrt\eta\,\alpha).
$$

A beam splitter sends displacements $\sqrt\eta\,\alpha$ into the transmitted mode and $\sqrt{1-\eta}\,\alpha$ into the loss mode. The latter displacement disappears when that mode is traced out. Under this model, brightness alone adds no decoherence beyond the same loss on the undisplaced state.

A mismatch in the inverse operation gives another physical effect. Let $\beta$ be the calibrated coherent amplitude at the inverse displacer after ordinary loss. If the bright arm rotates by an unknown phase $\theta$, inverse displacement leaves $\zeta=\beta(e^{i\theta}-1)$ and rotates the signal by $e^{i\theta\hat n}$. For a fluctuating inverse-displacer phase alone, there is also a residual displacement, but the signal need not be rotated. In both cases put $u=|\zeta|^2$. Interleave a run that supplies vacuum in the input signal, with the bright displacers, loss and timing left in place. Its output is a mixture of coherent residuals. Measure the calibrated probabilities $P_0,P_1,P_2$ for exactly 0, 1 and 2 photons in the recovered signal mode. Then

$$
P_0=\mathbb E[e^{-u}],\qquad P_1=\mathbb E[u e^{-u}],\qquad
P_2=\mathbb E[u^2e^{-u}]/2.
$$

This does not require a Gaussian phase distribution or an inference from the mean laser extinction. The vacuum run must sample the same residuals as the signal run.

In the following equations put the untouched reference arm first and the displaced arm second. Let $q_{ij}$ and $x=q_{10,01}$ be the independently calibrated populations and single-excitation coherence after ordinary loss for the undisplaced reference preparation. Assume the prepared state is supported on 0 and 1 in each mode with no other off-diagonal terms. Small contributions above this subspace need separate bounds. If the recovered displaced arm is projected onto 0 and 1, its local matrix at fixed $\zeta$ is

$$
T_\zeta=e^{-u/2}
\begin{pmatrix}1&-\zeta^*\\ \zeta&1-u\end{pmatrix}
\begin{pmatrix}1&0\\0&e^{i\theta}\end{pmatrix},
$$

with the right factor omitted for noise only in the inverse displacement. The lost higher-number outputs are kept in the normalization. Writing $Q=P_0-2P_1+2P_2$, the recovered populations are

$$
\begin{aligned}
p_{00}&=q_{00}P_0+q_{01}P_1,& p_{01}&=q_{00}P_1+q_{01}Q,\\
p_{10}&=q_{10}P_0+q_{11}P_1,& p_{11}&=q_{10}P_1+q_{11}Q .
\end{aligned}
$$

In phase aligned tomography the predicted real ratio $\mathrm{Re}(x_{\rm out}/x)$ is $P_0-P_1$ for noise only in the inverse displacement. If the same phase also rotates the signal, the ratio is

$$
P_0-P_1-\frac{P_1-2P_2}{2|\beta|^2},
$$

because $\cos\theta=1-u/(2|\beta|^2)$. This prediction holds without symmetry of the residual phase distribution. Only the real ratio is inferred from the number counts in the second case. The reference must be resolved in the same optical mode, and counter losses and background must be calibrated.

For a small residual $u$ with a negligible second moment, the changes in the displaced-arm single-count probability $p_{01}$ and the coincidence probability $p_{11}$ are $(q_{00}-3q_{01})\mathbb E u$ and $(q_{10}-3q_{11})\mathbb E u$ at first order. With the zero-displacement plotted populations, the coincidence to single-count slope ratio predicted by this reduced model is 0.01597. The slopes fitted to the eleven figure settings give 0.01492. The agreement in scale shows how inverse-displacement noise can generate both increasing count rates. The experiment did not publish the three matched vacuum probabilities needed for the full predictive check.

## Add a detector record without conflating it with bright power

A possible repeat inserts a known loss tap while the optical mode is bright. Compare the upstream intensity and duration with the actual information in the tap. For the ideal single-excitation Bell input and retained intensity fraction $\eta$, local pure loss followed by inverse displacement gives $C=\sqrt\eta$. For the two equal-prior phase labels $(|0\rangle\pm |1\rangle)/\sqrt2$ in the displaced arm, the tap states after removing their common displacement have off-diagonal elements $\pm\sqrt{1-\eta}/2$ and equal populations. Their trace distance is $D=\sqrt{1-\eta}$, independent of the bright pulse amplitude. The optimal single-shot discrimination error is $(1-D)/2$. Thus $C^2+D^2=1$ in this ideal comparison. An actual detector can be calibrated on the two labels and compared with these values. Calibrate the modes and do the comparison with the same tap in place, interleaving the vacuum correction. Varying $|\alpha|^2$ at fixed $\eta$ changes the brightness while holding the ideal information carried by the tap fixed. [Englert, fringe visibility and which-way information](https://doi.org/10.1103/PhysRevLett.77.2154).

The proposed comparison separates the bright optical energy scale from ordinary information leakage and the noise of the attempted inverse. A reproducible residual loss of entanglement would constrain these calibrated channel models. A missing fringe by itself leaves the underlying selection process open.

## Reproduce

Pass the two arXiv PDFs to the verifier.


```text
python bright-pointer-recovery.py 1212.3710.pdf 1212.3713.pdf
```

The script uses PyMuPDF and NumPy. It reads the two figure sets and checks the three-probability formulas on 500 synthetic residual phase distributions with and without signal rotation.
