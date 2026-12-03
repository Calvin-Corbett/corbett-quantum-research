# Literature check C (items I59, I60, I61, I65, I68, I69)

Checked 2026-12-02. How each source was checked:
- **[CR]**: the DOI was resolved on the Crossref API, and authors, title, journal, volume, pages and year matched (metadata only).
- **[AX]**: the arXiv API record was read (title, authors, journal reference, DOI, abstract), so the claims are checked against the abstract.
- **[FT]**: the full text was downloaded and searched, and the passage is quoted or paraphrased from it.
- **[S2]**: the Semantic Scholar API record was read (metadata and abstract).
- **CORRECTION**: the citation given in the brief was wrong. The corrected reference follows.
- **could not source**: not found or not checked. Do not cite it as checked.

---

## I59: Cosmological constant problem

**Proposed verdict: KNOWN.** This is a long-standing open problem with a large literature. No fix is generally accepted. Any "information or processes" account of it has to be compared against the proposals below, especially everpresent Λ and CosMIn.

### Core references
- Weinberg, S. (1989). "The Cosmological Constant Problem." *Rev. Mod. Phys.* **61**, 1–23. DOI 10.1103/RevModPhys.61.1 [CR]
- Martin, J. (2012). "Everything you always wanted to know about the cosmological constant problem (but were afraid to ask)." *C. R. Physique* **13**, 566–665. DOI 10.1016/j.crhy.2012.04.008, arXiv:1205.3365 [CR][AX][FT]
  - Abstract: the properly renormalized zero-point energy (free theory) "is in fact far from being 122 orders of magnitude larger than the critical energy density".
  - Full text, Eq. (516): dimensional regularization gives ρ_vac ≈ −2×10⁸ GeV⁴ for the Standard Model, plus the electroweak and QCD terms. The text then says "we are very far from ρ_vac ≈ 10⁷² GeV⁴ always mentioned in the literature". The mismatch with the observed value is described as "something like 54 orders of magnitude".
  - Full text, Eq. (58): the classical electroweak phase-transition energy is ρ ≈ −1.2×10⁸ GeV⁴ ≈ −10⁵⁵ ρ_cri, with ρ_cri ≈ 10⁻⁴⁷ GeV⁴. The QCD transition gives about 10⁻² GeV⁴.
  - Full text, Sec. VII: in broken supersymmetry the M⁴ (cutoff) pieces cancel, which leaves ρ_vac ~ M_SUSY⁴.
  - Note: the renormalized result is negative and depends on the renormalization scale μ, which is one of Martin's points.

### Honest range by cutoff
My own arithmetic, using ρ_Λ = Ω_Λ ρ_crit = 2.5×10⁻⁴⁷ GeV⁴ = (2.24 meV)⁴ with H₀ = 67.4 and Ω_Λ = 0.685. The mismatch is (scale)⁴/ρ_Λ.

| Scale | log₁₀ mismatch |
|---|---|
| Planck mass 1.22×10¹⁹ GeV | **122.9** |
| Reduced Planck mass 2.4×10¹⁸ GeV | **120.1** |
| 1 TeV (SUSY-breaking scale, M_SUSY⁴) | **58.6**, so "~10⁶⁰" is a loose rounding; 10⁵⁹ is more exact |
| Electroweak, 246 GeV | **56.2** (Martin's −1.2×10⁸ GeV⁴ gives **54.7**) |
| 100 GeV | 54.6 |
| QCD, Λ = 0.2 GeV | **43.8** |
| QCD, Λ = 0.1 GeV | 42.6 |

- The brief's "QCD ~10⁴¹–⁴⁴" should read **~10⁴³–⁴⁵**. Martin's 10⁻² GeV⁴ gives about 10⁴⁵.
- The brief's "EW ~10⁵⁵" agrees with Martin.

### Main proposed fixes, one key reference each
- **Supersymmetry.** Zumino, B. (1975). "Supersymmetry and the vacuum." *Nucl. Phys. B* **89**, 535–546. DOI 10.1016/0550-3213(75)90194-7 [CR]
  - Unbroken SUSY gives zero vacuum energy. Broken SUSY leaves ~M_SUSY⁴ (Martin, Sec. VII, [FT]). With M_SUSY ≳ 1 TeV, since the LHC finds no superpartners, that is about 10⁵⁹ times too large.
- **Anthropic bound.** Weinberg, S. (1987). "Anthropic Bound on the Cosmological Constant." *PRL* **59**, 2607–2610. DOI 10.1103/PhysRevLett.59.2607 [CR]
- **Landscape and discretuum.** Bousso, R. & Polchinski, J. (2000). "Quantization of four-form fluxes and dynamical neutralization of the cosmological constant." *JHEP* **06** (2000) 006. DOI 10.1088/1126-6708/2000/06/006, arXiv:hep-th/0004134 [CR][AX]
- **Unimodular gravity:**
  - Henneaux, M. & Teitelboim, C. (1989). "The cosmological constant and general covariance." *PLB* **222**, 195–199. DOI 10.1016/0370-2693(89)91251-3 [CR]
  - Ellis, G.F.R., van Elst, H., Murugan, J. & Uzan, J.-P. (2011). "On the trace-free Einstein equations as a viable alternative to general relativity." *CQG* **28**, 225007. DOI 10.1088/0264-9381/28/22/225007 [CR]
  - Critique: Padilla, A. & Saltas, I.D. (2015). "A note on classical and quantum unimodular gravity." *EPJC* **75**, 561. DOI 10.1140/epjc/s10052-015-3767-0 [CR, metadata only]
  - From memory, not checked: in unimodular gravity vacuum energy does not gravitate directly, but Λ comes back as a free integration constant, so the value is not predicted. Jiroušek (2023), arXiv:2301.01662 [AX], reviews this and says the resolution "inherently relies on a global constraint on the space-time four-volume", which makes it close to sequestering.
- **Vacuum energy sequestering.** Kaloper, N. & Padilla, A. (2014). "Sequestering the Standard Model Vacuum Energy." *PRL* **112**, 091304. DOI 10.1103/PhysRevLett.112.091304 [CR]
- **Holographic dark energy:**
  - Cohen, A.G., Kaplan, D.B. & Nelson, A.E. (1999). "Effective Field Theory, Black Holes, and the Cosmological Constant." *PRL* **82**, 4971–4974. DOI 10.1103/PhysRevLett.82.4971 [CR]
  - Li, M. (2004). "A model of holographic dark energy." *PLB* **603**, 1–5. DOI 10.1016/j.physletb.2004.10.014 [CR]
- **Degravitation.** Dvali, G., Hofmann, S. & Khoury, J. (2007). "Degravitation of the cosmological constant and graviton width." *PRD* **76**, 084006. DOI 10.1103/PhysRevD.76.084006 [CR]
  - The earlier Arkani-Hamed–Dimopoulos–Dvali–Gabadadze paper (hep-th/0209227) is **could not source**; it was not checked.
- **Causal-set "everpresent Λ".** This is the proposal closest to a counting or discreteness view.
  - Ahmed, M., Dodelson, S., Greene, P.B. & Sorkin, R. (2004). "Everpresent Λ." *PRD* **69**, 103523. DOI 10.1103/PhysRevD.69.103523 [CR]
  - Sorkin, R.D. (1997). "Forks in the road, on the way to quantum gravity." *Int. J. Theor. Phys.* **36**, 2759–2781. DOI 10.1007/BF02435709 [CR, metadata only]. This is one of the early statements of the prediction.
  - Sorkin, R.D. (2007). "Is the cosmological 'constant' a nonlocal quantum residue of discreteness of the causal set type?" *AIP Conf. Proc.* **957**, 142. DOI 10.1063/1.2823750, arXiv:0710.1675 [AX]
  - Ahmed, M. & Sorkin, R. (2013). "Everpresent Λ II: Structural stability." *PRD* **87**, 063515. arXiv:1210.2589 [CR][AX]
  - Zwane, N., Afshordi, N. & Sorkin, R.D. (2018). "Cosmological tests of Everpresent Λ." *CQG* **35**, 194002. DOI 10.1088/1361-6382/aadc36, arXiv:1703.06265 [CR][AX]
  - Das, S., Nasiri, A. & Yazdi, Y.K. (2023). "Aspects of Everpresent Λ (I)." *JCAP* **10** (2023) 047, arXiv:2304.03819 [AX]
  - Das, Nasiri & Yazdi (2023). "Aspects of Everpresent Λ (II): Cosmological tests of current models." arXiv:2307.13743 [AX]. No journal reference in the arXiv record.
  - Mechanism: Λ ~ 1/√V, where V is the spacetime 4-volume, with Poisson fluctuations in the number of causal-set elements N. This gives Λ ~ N^(−1/2) ~ 10⁻¹²⁰ in Planck units.
  - Status (II, abstract): a few random seeds fit SN Ia better than ΛCDM. The model "struggles to improve on ΛCDM" for the CMB. Even with suppression near last scattering, its χ² is "still ... much larger than that of ΛCDM".
- **Padmanabhan's CosMIn.** These are the papers to read for the information-based view.
  - Padmanabhan, H. & Padmanabhan, T. (2013). "CosMIn: The solution to the cosmological constant problem." *IJMPD* **22**, 1342001. DOI 10.1142/S0218271813420017 [CR]
  - Padmanabhan, T. & Padmanabhan, H. (2014). "Cosmological constant from the emergent gravity perspective." *IJMPD* **23**, 1430011. DOI 10.1142/S0218271814300110 [CR, metadata only]
  - The brief's "IJMPD 23, 1430011" is a real paper, but its title is the one above. The CosMIn paper itself is IJMPD 22, 1342001 (2013).
- **Review of modified-gravity approaches** (optional): FADE Collaboration, Bernardo et al. (2022). "Modified gravity approaches to the cosmological constant problem." arXiv:2210.06810 [AX, no journal reference in the record]

---

## I60: Gravity as information or thermodynamics

**Proposed verdict: KNOWN.** Thermodynamic and entanglement-based derivations of gravity form an established research programme. Verlinde's 2017 emergent-gravity weak-field formula is effectively **KILLED in its current form** by the solar-system and RAR tests below. The Jacobson, Ryu–Takayanagi and Van Raamsdonk line is alive and mainstream.

### Foundations, all verified [CR]
- Bekenstein, J.D. (1973). "Black Holes and Entropy." *PRD* **7**, 2333–2346. DOI 10.1103/PhysRevD.7.2333
- Hawking, S.W. (1975). "Particle creation by black holes." *CMP* **43**, 199–220. DOI 10.1007/BF02345020
- Jacobson, T. (1995). "Thermodynamics of Spacetime: The Einstein Equation of State." *PRL* **75**, 1260–1263. DOI 10.1103/PhysRevLett.75.1260
- Verlinde, E. (2011). "On the origin of gravity and the laws of Newton." *JHEP* **04** (2011) 029. DOI 10.1007/JHEP04(2011)029
- Verlinde, E. (2017). "Emergent Gravity and the Dark Universe." *SciPost Phys.* **2**, 016. DOI 10.21468/SciPostPhys.2.3.016
- Ryu, S. & Takayanagi, T. (2006). *PRL* **96**, 181602. DOI 10.1103/PhysRevLett.96.181602
- Van Raamsdonk, M. (2010). "Building up spacetime with quantum entanglement." *GRG* **42**, 2323–2329. DOI 10.1007/s10714-010-1034-0
- Maldacena, J. & Susskind, L. (2013). "Cool horizons for entangled black holes." *Fortschr. Phys.* **61**, 781–811. DOI 10.1002/prop.201300020

### Criticisms and tests of Verlinde
- **Kobakhidze, A. (2011).** "Gravity is not an entropic force." *PRD* **83**, 021502(R). DOI 10.1103/PhysRevD.83.021502, arXiv:1009.5414 [CR][AX]
  - Argues that ultra-cold-neutron experiments in Earth's gravitational field disprove entropic gravity.
- **Reply, CORRECTION.** PRD 83, 104011 is an unrelated paper (Kesden, black-hole inspiral). The reply is Chaichian, M., Oksanen, M. & Tureanu, A. (2011). "On gravity as an entropic force." *PLB* **702**, 419–421. DOI 10.1016/j.physletb.2011.07.019 [CR, metadata only]
  - Follow-up: Chaichian, Oksanen & Tureanu (2012). *PLB* **712**, 272–278. DOI 10.1016/j.physletb.2012.04.065 [CR]
- **Visser, M. (2011).** "Conservative entropic forces." *JHEP* **10** (2011) 140. DOI 10.1007/JHEP10(2011)140, arXiv:1108.5240 [CR][AX]
  - Conservative forces place strong constraints on any entropic reformulation. These are "real and significant problems for any reasonable variant of Verlinde's" proposal, but do not directly affect Jacobson's or Padmanabhan's versions.
- **Dai, D.-C. & Stojkovic, D. (2017).** "Inconsistencies in Verlinde's emergent gravity." *JHEP* **11** (2017) 007. DOI 10.1007/JHEP11(2017)007, arXiv:1710.00946 [AX]
- **Brouwer, M.M. et al. (2017).** "First test of Verlinde's theory of Emergent Gravity using weak gravitational lensing measurements." *MNRAS* **466**, 2547–2559. DOI 10.1093/mnras/stw3192 [CR][AX]
  - Found consistency with stacked galaxy–galaxy lensing, under the assumptions made in that paper.
- **Lelli, F., McGaugh, S.S. & Schombert, J.M. (2017).** "Testing Verlinde's emergent gravity with the radial acceleration relation." *MNRAS Lett.* **468**, L68–L71. DOI 10.1093/mnrasl/slx031, arXiv:1702.04355 [CR][AX]
  - Emergent gravity fits the RAR only with stellar mass-to-light ratios that are in tension with other estimates.
  - It predicts residuals that correlate with radius, and these are not observed.
- **Hees, Famaey & Bertone (2017), CORRECTION.** The brief's "Hees et al. 2017 MNRAS 470, 1" is wrong. The paper is Hees, A., Famaey, B. & Bertone, G. (2017). "Emergent gravity in galaxies and in the Solar System." *PRD* **95**, 064019. DOI 10.1103/PhysRevD.95.064019, arXiv:1702.04358 [CR][AX]
  - Predicted planetary perihelion advances are "discrepant with the data by seven orders of magnitude, ruling out the present emergent gravity weak-field formula with high confidence".
  - Galaxy rotation-curve fits are only marginally acceptable and need odd parameters.
- **Ettori et al. (2017), CORRECTION.** The paper is not in PLB 773. It is Ettori, S., Ghirardini, V., Eckert, D., Dubath, F. & Pointecouteau, E. (2017). "Dark matter distribution in X-ray luminous galaxy clusters with Emergent Gravity." *MNRAS Lett.* **470**, L29–L33. DOI 10.1093/mnrasl/slx074, arXiv:1612.07288 [CR][AX]
  - The predicted profile has the wrong shape: off by a factor of 2–3 inside 200 kpc, and agreeing only around R₅₀₀.
- **Tamosiunas, A., Bacon, D., Koyama, K. & Nichol, R.C. (2019).** "Testing emergent gravity on galaxy cluster scales." *JCAP* **05** (2019) 053. DOI 10.1088/1475-7516/2019/05/053, arXiv:1901.05505 [CR][AX]
  - Joint X-ray and weak-lensing fits are significantly worse than GR+CDM.
  - At r ≳ 10 Mpc there is strong tension with the data, and the Bayesian information criterion prefers GR in every dataset tested.
- **Other cluster tests:**
  - ZuHone & Sims (2019). *ApJ* **880**, 145. DOI 10.3847/1538-4357/ab2b34 [CR, metadata only]
  - Halenka & Miller (2020). *PRD* **102**, 084007. DOI 10.1103/PhysRevD.102.084007 [CR, metadata only]
- **Pardo, K. (2020).** "Testing Emergent Gravity with Isolated Dwarf Galaxies." *JCAP* **12** (2020) 012, arXiv:1706.00785 [AX]
  - Emergent gravity underpredicts maximum rotation velocities above ~100 km/s and overpredicts them below.
- **Tortora et al. (2018).** "Testing Verlinde's emergent gravity in early-type galaxies." *MNRAS*, DOI 10.1093/mnras/stx2432, arXiv:1702.08865 [AX]
- **Brouwer, M.M. et al. (2021).** "The weak lensing radial acceleration relation: Constraining modified gravity and cold dark matter theories with KiDS-1000." *A&A* **650**, A113. DOI 10.1051/0004-6361/202040108, arXiv:2106.11677 [CR][AX]
  - The lensing RAR agrees well with MOND and emergent-gravity predictions overall.
  - However, early- and late-type galaxies of the same stellar mass differ by at least 6σ. A gravity modification that depends only on baryonic mass "would be unable to explain this behaviour". ΛCDM, in the MICE simulation, can reproduce it.
- **Govind, A. & Desai, S. (2024).** "A test of MOND and Emergent Gravity with SMACS J0723.3-7327 using eROSITA observations." *JCAP* **10** (2024) 030, arXiv:2401.00707 [AX]
  - This single cluster is consistent with emergent gravity within 1σ in the inner regions.
  - It is a minority positive result on one object.
- **Status in 2025–2026:** I found no definitive review. In the arXiv and Crossref searches, the emergent-gravity papers after 2024 are mostly variants, such as Yoon (2026), *Phys. Dark Univ.* **54**, 102462 [CR, metadata only].
  - The 2017 formula is excluded by the solar-system result (Hees et al.), and its galaxy fits need tuning (Lelli et al., Pardo).
  - The cluster and lensing results are mixed.

---

## I61: Gravity appears twice in the action (R term and √−g): "both player and stage"

**Proposed verdict: RESTATEMENT.**
- The metric appears both in the dynamical Einstein–Hilbert term R√−g and in the volume form √−g, which couples it to every matter Lagrangian. Varying the matter part with respect to g gives T_μν.
- This is textbook GR. It is the standard sense in which GR is background-independent: the metric is both a dynamical field and the arena.
- The "player and stage" wording is a common popular phrasing of background independence. The same dual role is what produces the problem of time in canonical quantization.

### Sources
- Isham, C.J. (1992). "Canonical quantum gravity and the problem of time." Lectures at the NATO ASI, Salamanca. arXiv:gr-qc/9210011 [AX]
  - The arXiv record has no journal reference. The proceedings volume was not checked.
- Kuchař, K.V. (1992; reprinted 2011). "Time and interpretations of quantum gravity." *IJMPD* **20**, 3–86. DOI 10.1142/S0218271811019347 [CR]
  - The original 1992 proceedings (4th Canadian Conference on GR and Relativistic Astrophysics) is **could not source** by DOI. Cite the IJMPD reprint.
- Anderson, E. (2017). *The Problem of Time.* Fundamental Theories of Physics, Springer. DOI 10.1007/978-3-319-58848-3 [CR, metadata only]
- Rovelli, C. (2004). *Quantum Gravity.* Cambridge University Press. DOI 10.1017/CBO9780511755804 [CR, metadata only; the background-independence chapters were not checked]
- Smolin, L. (2005). "The case for background independence." arXiv:hep-th/0507235 [AX]
  - The abstract explicitly links background independence to the relational-versus-absolute debate and characterizes "the precise sense in which general relativity is a background independent theory".
- **"Core Theory":**
  - Wilczek, F. (2016). "Physics in 100 years." *Physics Today* **69**(4), 32–39. DOI 10.1063/PT.3.3137, arXiv:1503.07735 [CR][FT]
  - The full text introduces "Core theory" for quantized GR plus the Standard Model. It argues "it is perverse to exclude gravity, in the form of quantized general relativity" and has an appendix titled "Core Theory".
- **Carroll blog:** Carroll, S. (4 Jan 2013). "The World of Everyday Experience, In One Equation." preposterousuniverse.com blog. [Fetched]
  - The page exists, and the text describes the equation as a path-integral transition amplitude that includes GR.
  - The equation itself is an image, so its √−g and R terms were not read from the page.
  - The post does not mention Wilczek or "Core Theory". The name "Core Theory" comes from Wilczek, and Carroll adopted it later; that later use was not checked.

---

## I65: "Everything reacts to the next thing" versus locality

**Proposed verdict: KNOWN.** Careful wording is needed.
- Local interactions (microcausality: QFT operators at spacelike separation commute) and no-signalling both survive.
- Bell's **local causality** does not survive. Experiments violate Bell inequalities with the locality and detection loopholes closed together.
- So a "nearest-neighbour reaction" picture is consistent with physics only if correlations are allowed to be nonlocal, meaning they cannot be produced by local hidden variables. Signalling is never allowed.

### Sources
- Bell, J.S. (1964). "On the Einstein Podolsky Rosen paradox." *Physics Physique Fizika* **1**, 195–200. DOI 10.1103/PhysicsPhysiqueFizika.1.195 [CR]
- Bell, J.S. (1990). "La nouvelle cuisine." In Sarlemijn & Kroes (eds.), *Between Science and Technology*, Elsevier, pp. 97–115. DOI 10.1016/B978-0-444-88659-0.50010-7 [CR]
  - Reprinted in *John S. Bell on the Foundations of Quantum Mechanics* (World Scientific 2001), 216–234. This is Bell's precise definition of local causality.
- Hensen, B. et al. (2015). "Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres." *Nature* **526**, 682–686. DOI 10.1038/nature15759 [CR]
- Giustina, M. et al. (2015). *PRL* **115**, 250401. DOI 10.1103/PhysRevLett.115.250401 [CR]
- Shalm, L.K. et al. (2015). *PRL* **115**, 250402. DOI 10.1103/PhysRevLett.115.250402 [CR]
- **No-signalling, CORRECTION.** The DOI 10.1007/BF02817964 is a different paper (Horodecki 1983). The correct reference is Ghirardi, G.C., Rimini, A. & Weber, T. (1980). "A general argument against superluminal transmission through the quantum mechanical measurement process." *Lett. Nuovo Cim.* **27**, 293–298. DOI 10.1007/BF02817189 [CR]
- Related to I68: nonlinear modifications of quantum mechanics allow superluminal signalling.
  - Gisin, N. (1990). *Phys. Lett. A* **143**, 1–2. DOI 10.1016/0375-9601(90)90786-N [CR]
  - Polchinski, J. (1991). *PRL* **66**, 397–400. DOI 10.1103/PhysRevLett.66.397 [CR]

---

## I68: Fully quantum links in an "entanglement builds space" loop

**Proposed verdict: OPEN, with a structural warning.** I found no published model where couplings J_ij are updated as J ← f(mutual information or entanglement) while the links are fully quantum. The pieces exist separately.

### What exists
- **Konopka, T., Markopoulou, F. & Severini, S. (2008).** "Quantum graphity: a model of emergent locality." *PRD* **77**, 104029. arXiv:0801.0861 [CR][AX]
  - Edges are quantum degrees of freedom (on/off).
  - The high-energy phase is a complete, permutation-symmetric graph.
  - The low-energy phase is ordered, low-dimensional and local, and can host an emergent U(1) gauge theory through string-net condensation.
  - Prediction: emergent locality and low dimension in the ground state. There is no entanglement feedback rule.
- **Hamma, A., Markopoulou, F., Lloyd, S., Caravelli, F., Severini, S. & Markström, K. (2010).** "Quantum Bose-Hubbard model with an evolving graph as a toy model for emergent spacetime." *PRD* **81**, 104032. arXiv:0911.5075 [CR][AX]
  - The interaction terms (links) are themselves quantum degrees of freedom coupled to the matter. Matter and geometry become entangled.
  - The paper discusses "analogues of trapped surfaces and gravitational attraction".
  - This is the closest published model with fully quantum links. The links couple to matter **operators** through the Hamiltonian, not to an entanglement functional.
- **Caravelli, F., Hamma, A., Markopoulou, F. & Riera, A. (2012).** "Trapped surfaces and emergent curved space in the Bose-Hubbard model." *PRD* **85**, 044046. arXiv:1108.2013 [CR][S2]
  - Vertex degree sets the local propagation speed, so matter sees an analogue curved spacetime.
  - Matter is localized in and around highly connected regions. This is "matter trapping".
- **Caravelli, F. & Markopoulou, F. (2011).** "Properties of quantum graphity at low temperature." *PRD* **84**, 024002. DOI 10.1103/PhysRevD.84.024002 [CR, metadata only]
- **Wilkinson, S.A. & Greentree, A.D.:**
  - (2014) *PRD* **90**, 124003 [AX]
  - (2015) "Geometrogenesis under Quantum Graphity: problems with the ripening Universe." *PRD* **92**, 084007 [AX]
  - The original quantum-graphity Hamiltonian evolves into small disconnected subgraphs. An extra "hypervalence" term is needed to get a connected lattice.
  - This is a known failure mode that any link-dynamics loop must avoid.
- **Spector & Schwartz (2018).** arXiv:1808.05632 [AX]
  - Simple quantum-graphity Hamiltonians have highly degenerate, non-lattice ground states.
- **Chen, S. & Plotkin, S.S. (2013).** *PRD* **87**, 084011 [AX]
  - A statistical (classical) graph model in which the vertex-to-edge ratio controls the emergent dimension.
- **Cao, C., Carroll, S.M. & Michalakis, S. (2017).** "Space from Hilbert space: Recovering geometry from bulk entanglement." *PRD* **95**, 024031. arXiv:1606.08444 [CR][AX]
  - Mutual information defines distance on a graph, and multidimensional scaling extracts the dimension.
  - Entanglement perturbations give curvature that obeys a spatial analogue of Einstein's equation, and a version of ER=EPR comes out.
  - This is a static readout (state → geometry). There is no feedback into couplings.
- **Cao, C. & Carroll, S.M. (2018).** "Bulk entanglement gravity without a boundary." *PRD* **97**, 086003. arXiv:1712.02803 [CR][AX]
  - Uses Radon transforms and entanglement equilibrium to argue for Einstein's equation in the weak-field limit.
  - Again a readout, with no feedback.
- **Singha Roy, Santalla, Rodríguez-Laguna & Sierra (2021).** "Emergent geometry from entanglement structure." Springer proceedings, DOI 10.1007/978-3-030-55777-5_33, arXiv:2104.03645 [AX]
  - Builds an adjacency matrix from bipartition entropies. The resulting geometry can differ from the one the Hamiltonian suggests.
  - Readout only.
- **Arrighi, P. & Martiel, S. (2017).** "Quantum Causal Graph Dynamics." *PRD* **96**, 024026. arXiv:1607.06700 [AX]
  - Unitary, causal dynamics on superpositions of graphs must decompose into finite-depth circuits of local gates.
  - This sets the formal frame any fully quantum link update must fit.
- **Trugenberger, "combinatorial quantum gravity":**
  - Kelly & Trugenberger, arXiv:1811.12905 [AX]
  - Trugenberger, *JHEP* **04** (2022) 019, arXiv:2112.03778 [AX]
  - Graph ensembles driven by Ollivier–Ricci curvature, with a random-to-geometric phase transition. The dynamics are of graph structure, not entanglement feedback.

### Would a fully quantum "couplings set by mutual information" loop predict anything new?
This is my analysis, not a literature result.
- Mutual information is a **nonlinear function of the state**, not an observable. A rule J ← f(I(ρ)) acting on quantum links is therefore either:
  - **(a) Semiclassical or mean-field:** links respond to expectation values. This has the same structure as semiclassical gravity.
  - **(b) Nonlinear Schrödinger evolution:** this generically allows superluminal signalling (Gisin 1990; Polchinski 1991, cited in I65), which conflicts with no-signalling.
  - **(c) Measurement plus feedback:** non-unitary, with a monitoring cost.
- A **linear, unitary** fully quantum version must couple link operators to local matter operators. That is the Hamma et al. (2010) structure. In that case the "entanglement builds space" correlation is an output of the dynamics, not an input to the rule.
- So the fully-quantum-link version either reduces to Hamma/Caravelli-type models, whose published predictions are matter trapping, analogue horizons and emergent curved space, or it must say which of (a), (b) or (c) it takes.
- Something genuinely new could come from (b) or (c): a signalling bound, or a decoherence or heating rate set by the monitoring. Those would be testable but risky.
- The ripening and disconnection failure (Wilkinson & Greentree 2015) is a concrete check any such loop should run.

---

## I69: Large-number coincidences

**Proposed verdict: KNOWN.** These are all classical observations. None of the relations below is a derivation. Treat any new "10^120 ≈ (10^40)^3" claim as numerology unless a mechanism is given.

### Sources
- Weyl, H. (1919). "Eine neue Erweiterung der Relativitätstheorie." *Ann. Phys.* **364** (59), 101–133. DOI 10.1002/andp.19193641002 [CR]
  - The 10⁴⁰ remark is attributed to this paper by secondary sources. That content was **not checked in the full text**.
- Eddington, A.S. (1931). "Preliminary note on the masses of the electron, the proton, and the universe." *Proc. Camb. Phil. Soc.* **27**, 15–19. DOI 10.1017/S0305004100009269 [CR, metadata only]
- Dirac, P.A.M. (1937). "The Cosmological Constants." *Nature* **139**, 323. DOI 10.1038/139323a0 [CR]
- Dirac, P.A.M. (1938). "A new basis for cosmology." *Proc. R. Soc. A* **165**, 199–208. DOI 10.1098/rspa.1938.0053 [CR]
- Carr, B.J. & Rees, M.J. (1979). "The anthropic principle and the structure of the physical world." *Nature* **278**, 605–612. DOI 10.1038/278605a0 [CR]
- Barrow, J.D. & Tipler, F.J. (1986). *The Anthropic Cosmological Principle.* Oxford University Press.
  - Existence confirmed only through two book reviews in Crossref: *Leonardo* **21**, 333 (1988), DOI 10.2307/1578676, and *Phil. Q.* **37**, 463 (1987). There is no ISBN check.
- Funkhouser, S. (2006). "The large number coincidence, the cosmic coincidence and the critical acceleration." *Proc. R. Soc. A* **462**, 3657–3661. DOI 10.1098/rspa.2006.1748, arXiv:physics/0502049 [CR][S2 abstract]
  - Abstract: the ~10⁴⁰ coincidences are "resolved with the Raychaudhuri and FRW equations and a trivial relationship involving the fine structure constant". It proposes scaling laws for Λ and the MOND acceleration.
- Funkhouser, S. (2008). Published title: "A new large-number coincidence and the maximum number of bits in the universe." *Proc. R. Soc. A* **464**, 1345–1353. DOI 10.1098/rspa.2007.0370 [CR][S2 abstract]
  - Crossref lists the title as "...a scaling law for the cosmological constant". Check the title before citing.
  - Abstract: "seven apparently distinct, pure numbers of order near 10^121" come from cosmology, holography and the universe's computational capacity. The coincidence is "solved by scaling the cosmological constant to the sixth power of the nucleon mass", which is a Zel'dovich-type scaling.
  - This is the citation for "10^120-type numbers related to 10^40". It is not a derivation.
- Zel'dovich (1967), *JETP Lett.* **6**, 316, ρ_Λ ~ G m⁶/ħ⁴: **could not source**. Crossref did not return it.

### Checked numbers
My own arithmetic with CODATA-level constants and H₀ = 67.4.

| Ratio | Value |
|---|---|
| e²/(G m_p m_e) | **2.3×10³⁹** (the "10⁴⁰") |
| e²/(G m_e²) | **4.2×10⁴²** (the brief's "~10⁴²" is correct) |
| e²/(G m_p²) | 1.2×10³⁶ |
| ħc/(G m_p²) | 1.7×10³⁸ |
| Hubble radius / classical electron radius | 4.9×10⁴⁰ (Dirac's second 10⁴⁰) |
| R_H / l_P | 8.5×10⁶⁰ |
| (R_H / l_P)² | **7×10¹²¹** |
| Λ l_P² | **2.9×10⁻¹²²** |

- "10¹²⁰ ≈ (10⁴⁰)³": (2.3×10³⁹)³ = 1.2×10¹¹⁸, which is within about 10⁴ of 1/(Λ l_P²).
- With ħc/(G m_p²) the cube is 4.9×10¹¹⁴, off by about 10⁷.
- The relation holds only loosely, and how well depends on which "10⁴⁰" you pick.
- The cleaner known identity is 1/(Λ l_P²) ~ (R_H/l_P)², which is the de Sitter entropy. Given Λ ~ H₀², this is a tautology.
- Eddington–Weinberg relation, m_p³ ~ ħ²H₀/(Gc): it holds to a factor of about 4×10³ by my arithmetic.
- Zel'dovich scaling with m_p, ρ ~ G m_p⁶ c⁴/ħ⁴: it overshoots ρ_Λ by about 2×10⁸ by my arithmetic. Published versions use other masses or numerical factors.

### "2/3" and "9/8" relations
These are the only known ones I could tie to a source.
- **2/3, the Koide relation** for charged leptons: Q = (m_e+m_μ+m_τ)/(√m_e+√m_μ+√m_τ)² ≈ 2/3.
  - Koide, Y. (1982). *Lett. Nuovo Cim.* **34**, 201–205. DOI 10.1007/BF02817096 [CR]
  - Koide, Y. (1983). *PLB* **120**, 161–165. DOI 10.1016/0370-2693(83)90644-5 [CR]
  - The relation itself is quoted from memory. The papers were checked by metadata only.
- **9/8, the Buchdahl bound:** for a static fluid sphere, R ≥ (9/8) R_s, which is the same as 2GM/(Rc²) ≤ 8/9.
  - Buchdahl, H.A. (1959). "General Relativistic Fluid Spheres." *Phys. Rev.* **116**, 1027–1034. DOI 10.1103/PhysRev.116.1027 [CR]
  - This is a theorem, not a coincidence.
- If the notebook means some other "2/3" or "9/8": **could not source**. Ask which one is meant.

---

## Corrections to the brief, summarized
1. Chaichian et al. is **PLB 702, 419 (2011)**, not PRD 83 104011. That PRD number is Kesden's black-hole inspiral paper.
2. Hees et al. 2017 is **PRD 95, 064019**, not MNRAS 470, 1.
3. Ettori et al. 2017 is **MNRAS Lett. 470, L29**, not PLB 773, 275.
4. Padmanabhan & Padmanabhan, IJMPD 23, 1430011 (2014), is titled "Cosmological constant from the emergent gravity perspective". The CosMIn paper itself is **IJMPD 22, 1342001 (2013)**.
5. The QCD-scale mismatch is **~10⁴³–⁴⁵**, not 10⁴¹–⁴⁴. The TeV/SUSY mismatch is **~10⁵⁹**, about 10⁶⁰.
6. The correct GRW 1980 DOI is **10.1007/BF02817189**.
