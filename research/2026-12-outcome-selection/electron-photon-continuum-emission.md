# Does emitting a photon choose a transverse outcome?

A charged particle crossing a silicon membrane can emit light and recoil. Electron and photon can then be detected separately. A complete classical record of the transverse outcome at the membrane would leave the outgoing particles separable if they never interact again. Preimesberger et al. measured both particles and obtained correlations in position and momentum. Their published fit limits how often a complete early record can occur in the measured population. A direct scan in both bases would establish the limit without a Gaussian assumption. [Experiment and Methods](https://doi.org/10.1038/s41567-026-03506-x).

## Physical process and predicted limit

The transmission electron microscope sends electrons through a planar silicon membrane. Transition radiation produces photons. The experiment uses a coincidence clock to associate each detected photon with a Timepix3 electron event, then compares the pairs in complementary transverse bases. In the translation-invariant planar approximation, the emitted photon and outgoing electron acquire opposite transverse momentum. Sharing this recoil is a physical interaction that can create entanglement. It can occur while transverse emission alternatives still interfere.

Let a complete early record mean that an instrument has selected a rank-one transverse state on one side and discarded the label. A continuum of possible labels is allowed. Conditional on each label, the outgoing transverse state is product across the two sides, and averaging the labels yields a separable state. A record of a broad interval might preserve entanglement inside the interval. An energy-loss tag alone can also preserve transverse entanglement.

When measurements in both bases characterize the same accepted pair state, write it as

\[
\rho=q\rho_{\mathrm{s}}+(1-q)\rho_{\mathrm{r}},
\]

where \(q\) is the fraction prepared with a complete early record, \(\rho_{\mathrm{s}}\) is separable, and \(\rho_{\mathrm{r}}\) is arbitrary. This hypothesis assumes no subsequent joint interaction that could restore entanglement. Local operations and shared classical information preserve separability even under conditioning on their outcomes. The accepted fraction can differ from the emitted fraction if sharp-record and surviving-coherence pairs have different detection efficiencies.

Use \(X=x_\gamma-x_e\), \(K=k_\gamma+k_e\) and \([x,k]=i\) on each side. The variance of either observable \(O\) in the mixture is

\[
V_O=q V_{O,\mathrm{s}}+(1-q)V_{O,\mathrm{r}}
 +q(1-q)(\mu_{O,\mathrm{s}}-\mu_{O,\mathrm{r}})^2
 \ge q V_{O,\mathrm{s}}.
\]

The Mancini–Giovannetti–Vitali–Tombesi inequality gives \(V_{X,\mathrm{s}}V_{K,\mathrm{s}}\ge1\). Thus

\[
q\le\sqrt{V_XV_K}.
\]

This bound is optimal given those two moments alone. Write \(b=\sqrt{V_XV_K}<1\) and \(r=\sqrt{V_X/V_K}\). Use a centered separable minimum-uncertainty product Gaussian with joint variances \((r,1/r)\). For any \(q<b\), use a centered two-mode squeezed residual with joint variances \((cr,c/r)\), where \(c=(b-q)/(1-q)>0\). The mixture gives exactly the two observed variances. Equality at \(q=b\) requires the ideal infinitely squeezed limit. [Original separability criterion](https://doi.org/10.1103/PhysRevLett.88.120401).

## What the published counts support

The authors report \(\Delta X\le 1.164\pm0.044\,\mathrm{\mu m}\), \(\Delta K\le0.487\pm0.009\,\mathrm{\mu m}^{-1}\), and a variance-product bound of \(0.321\pm0.027\). The fitted central values imply \(q\lesssim0.567\). Their fit without subtraction of false coincidences gives \(0.529\pm0.029\), for which the corresponding central-value calculation is \(0.727\). Both are conditional on the fitted widths bounding the joint variances and the two settings describing a common pre-mask pair state. They are central-value conversions, with the uncertainty carried by the underlying fit and calibration.

| Electron basis | Same-basis net count | No-grating net count | Mixed-basis net count | False-window share of mixed-basis raw counts |
| --- | ---: | ---: | ---: | ---: |
| Position | 104,625 | 104,744 | 30,575 | 23.50% |
| Momentum | 104,439 | 100,811 | 35,018 | 15.95% |

These totals come from the two publisher workbooks. The same-basis sheets already contain signed background-subtracted counts, including 3,232 negative pixels in position and 5,145 in momentum. Subtracting again or zeroing those pixels changes the data. The no-grating and mixed-basis workbooks give separate false-window images. The false-window shares above describe the mixed-basis controls only. The source files contain binned images, so they support a count audit; the quoted width fits and timing assignments come from the published analysis. [Figure 4 source data](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03506-x/MediaObjects/41567_2026_3506_MOESM2_ESM.xlsx) [Extended Data Fig. 2 source data](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03506-x/MediaObjects/41567_2026_3506_MOESM4_ESM.xlsx).

## Which assumption the grating needs

The experiment inferred full correlation widths from the image of one periodic mask per basis, using a Gaussian point-spread function and a geometrical projection of the real optical system. An ideal periodic mask gives an exact example of where this inference can lose information. If \(M(x+P)=M(x)\) and the observed modulation is \((M*D)(x)\) for an error density \(D\), then for an integer \(n\) and any \(0<\epsilon<1\)

\[
D'(t)=(1-\epsilon)D(t)+\tfrac{\epsilon}{2}
 [D(t-nP)+D(t+nP)]
\]

gives the same modulation at every point, including under every translation of that mask. Its mean is unchanged and its variance is larger by \(\epsilon(nP)^2\). As a scale check, the nominal position pitch \(38.5\,\mathrm{\mu m}/9.50\) is about \(4.05\,\mathrm{\mu m}\). In the ideal periodic calculation, putting 1% of the probability equally at offsets of five periods adds \(4.11\,\mathrm{\mu m}^2\) to the position variance. Holding the fitted momentum width fixed, the product would rise from \(0.321\) to \(1.295\). This is an ambiguity of the ideal measurement transfer function. The actual warped projection and finite aperture can break it, so the calculation supplies neither a fit to a hidden tail in the real data nor a separable model of the experiment. It identifies why the claim about complete early records inherits the width calibration and tail assumptions. [Methods and Supplementary Information](https://doi.org/10.1038/s41567-026-03506-x).

## Direct test with a real membrane excitation

1. Replace the periodic photon mask with a calibrated, isolated slit scanned across the full accepted photon field, first in position and then in transverse momentum. Retain time tags and the electron coordinate for every coincidence. Normalize at each slit setting by incident flux and live time. A photon with coordinate \(u\) then contributes a known transmission function in the slit center \(s\). Uniform rectangular transmission gives \(s=u+U\), where \(U\) is uniform on \([-w/2,w/2]\), after normalizing the joint counts over the full scan. Therefore
   \[
   \mathrm{Var}(s_x-x_e)=V_X+w_x^2/12,
   \qquad
   \mathrm{Var}(s_k+k_e)=V_K+w_k^2/12 .
   \]
   This identity allows arbitrary pair distributions. It requires scan coverage and common acceptance, or independently measured bounds on the missed contribution to the second moments. A bounded-support edge calibration can turn a missed fraction into a variance bound; an upper limit on the missed fraction alone cannot.
2. Run the same measurement on an independently heralded class of membrane excitations. One concrete tag would be coincident **residual energy** \(E_{\rm in}-E_{e,\rm out}-E_\gamma\) above a calibrated resolution threshold. Measure photon energy and outgoing electron energy while retaining transverse information and calibrate the tag's transverse disturbance in both bases. The published electron energy-loss spectrum and optical filter establish feasible observables; the required joint energy-and-transverse measurement and its achievable rate remain to be demonstrated. The energy tag gives an inelastic event class, with additional calibration needed to assign it to a specific microscopic excitation.
3. Evaluate the separable bound in that tagged class on common acceptance. A product below one would exclude the tagged excitation as a complete transverse outcome selector for all its registered pairs. A product at or above one would leave the hypothesis open, since ordinary incoherent broadening can also raise the moment product. An independent demonstration that the membrane carries a readable transverse record would test the proposed physical process directly.

Recoil shared between the outgoing electron and photon can create a correlated pair. A membrane interaction that completely reads out the transverse alternative would remove their transverse entanglement. The published fit rules out a complete readout at every accepted emission under the stated assumptions. A separate experiment would have to distinguish a physical collapse mechanism from ordinary quantum entanglement with an increasingly large detector or environment.

Check the source counts and quantitative calculations with `python electron_photon_continuum_emission_check.py FIG4_XLSX EXTENDED_FIG2_XLSX`. The checker uses OpenPyXL.
