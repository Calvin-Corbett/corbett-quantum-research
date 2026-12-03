# Literature / data check B (checked 2026-12-02)

Verification key: **[arXiv]** I read the arXiv abstract page or full text. **[S2]** I read the Semantic Scholar record (DOI resolves, title, authors, abstract). **[PDF]** I extracted and grepped the full text. **[journal]** I read the publisher page. **[Crossref]** I read the Crossref API record. **[secondary]** The value appeared only in a search summary, press release or Wikipedia, so treat it as weaker. **DERIVED** marks arithmetic I did myself; it is not quoted from any source.
1 u = 1.66054e-27 kg.

---

## 1. Kugelblitz (a black hole formed from light)

- **Wheeler, J. A. (1955), "Geons", Phys. Rev. 97, 511–536, DOI 10.1103/PhysRev.97.511.** [secondary: DOI, ADS bibcode 1955PhRv...97..511W and page range seen in search results; I did not open the APS page]
- **Álvarez-Domínguez, Garay, Martín-Martínez, Polo-Gómez (2024), "No black holes from light", PRL 133, 041401, DOI 10.1103/PhysRevLett.133.041401, arXiv:2405.02389.** [arXiv + S2 + arXiv HTML full text]
  - Abstract: "We show that it is not possible to concentrate enough light to precipitate the formation of an event horizon." The stated mechanism is dissipative quantum effects from light's self-interaction, "such as vacuum polarization".
  - Body text: the Schwinger effect alone is "enough to prevent the formation of kugelblitze with radii ranging from 10^-29 to 10^8 m". The conclusions repeat "between 10^-29 m and 10^8 m".
  - The paper gives **no mass range**. It only remarks that a black hole with R ≳ 10^9 m needs about 10^53 J. Such black holes exist (supermassive, M ≳ 10^6 M☉), but they form by mergers or accretion, not from radiation.
- **Responses:**
  - Loeb, A. (2024), "Comment on 'No Black Holes from Light'", arXiv:2408.06714. It argues that black holes can form from light once gravity is added to the analysis. [arXiv] I could not confirm journal publication.
  - Álvarez-Domínguez et al. (2024), "Reply to Comment…", arXiv:2408.11097 (20 Aug 2024). The reply says the comment "has no bearing on the results". [arXiv] No journal reference is listed.
  - **Page, D. N. (2025), "Light Black Holes from Light", PRL 135, 261402 (published 26 Dec 2025), DOI 10.1103/gtln-y185, arXiv:2505.16202.** [arXiv + Crossref] Page agrees that black-hole formation from light is unlikely in our universe. He argues that idealized processes, such as colliding plane-wave pulses, could form black holes from photons down to near the Planck length.
- **Is it settled?** No. Formation in *realistic or astrophysical* conditions is broadly agreed to be implausible. Whether formation is *possible in principle* is still disputed: Page's PRL directly contests the strong claim. I found no published rebuttal of Page as of this check.

## 2. Smallest gravitational source mass measured

- **Westphal, Hepach, Pfaff, Aspelmeyer (2021), Nature 591, 225, DOI 10.1038/s41586-021-03250-7, arXiv:2009.09546.** [S2 + arXiv + PDF]
  - Gold spheres of "approximately 1mm radius and 90mg mass", minimal surface distance 400 µm.
  - Acceleration accuracy and precision: "systematic accuracy of 4E-11m/s^2 and a statistical precision of 4E-12m/s^2".
  - Measured G_comb = (6.04 ± 0.06)×10^-11 m^3 kg^-1 s^-2, which is about 9 % below CODATA. The authors attribute the offset to known systematics.
  - Claim in the paper: "To our knowledge this is the smallest single object whose gravitational field has been measured."
  - Previous sub-gram sources it cites: a single 700 mg tungsten sphere (Mitrofanov & Ponomareva, Sov. Phys. JETP 67, 1963 (1988)), and a hole pattern giving a periodic modulation of "a few hundred mg" (Lee et al., PRL 124, 101101 (2020)).
- **NEW RECORD: An, Tan, Dong, … Luo, Yang (2026), "Test of the gravitational interaction between milligram masses using a miniature torsion pendulum", Nat. Commun. 17, 11425 (published 7 Oct 2026), DOI 10.1038/s41467-026-78187-4.** [journal page]
  - Abstract: "two 7.6 mg silicon wafers", separations "from 0.654 to 1.554 mm", "a maximum uncertainty of 50 aN (2σ)".
  - G = 6.67(35)×10^-11 m^3 kg^-1 s^-2 (1σ, about 5.3 %).
  - Force at 0.654 mm (body text): (471 ± 23) aN.
  - Setup: 16 identical wafer source masses on a rotating wheel.
  - **This is the smallest source mass I found: 7.6 mg, 2026.**
- **Fuchs, Uitenbroek, Plugge, van Halteren, van Soest, Vinante, Ulbricht, Oosterkamp (2024), "Measuring gravity with milligram levitated masses", Sci. Adv. 10, eadk2949, arXiv:2303.03545.** [arXiv; journal ref from ADS/search]
  - The 0.4 mg figure is the **test** mass (levitated magnetic particle). The **source** mass is kilogram-scale at about 0.5 m.
  - Force noise 0.5 fN/√Hz at 26.7 Hz.
  - The preprint reportedly gives a 2.4 kg source mass and a coupling of 10–30 aN [secondary; not read directly]. This experiment is not a small-source record.
- **Herbst, Rej, Depellette, Cutting, Jeong, Sillanpää (2026), arXiv:2611.08619 (preprint, 5 Nov 2026).** [arXiv] Source mass 87 mg, test mass 1.3 mg, readout by microwave optomechanics at millikelvin temperatures. Not peer-reviewed.

**Source mass by year:**

| Year | Source mass | Reference | Verification |
|---|---|---|---|
| 1798 | 158 kg (348 lb) lead spheres; the small test spheres were 0.73 kg | Cavendish, Phil. Trans. R. Soc. 88, 469 (1798) | [secondary: Wikipedia and APS News; APS gives "350 pounds"]; I did not see the primary |
| 1988 | 0.700 g (700 mg) tungsten sphere | Mitrofanov & Ponomareva, JETP 67, 1963 | as cited by Westphal 2021 [PDF] |
| 2020 | "few hundred mg" (modulated hole pattern) | Lee et al., PRL 124, 101101 | as cited by Westphal 2021 [PDF] |
| 2021 | 90 mg Au sphere | Westphal et al., Nature 591, 225 | [arXiv/PDF] |
| 2026 | 7.6 mg Si wafer | An et al., Nat. Commun. 17, 11425 | [journal] |

## 3. Equivalence principle

- **Touboul et al. (MICROSCOPE, 2022), "MICROSCOPE mission: final results of the test of the Equivalence Principle", PRL 129, 121102, DOI 10.1103/PhysRevLett.129.121102, arXiv:2209.15487.** [arXiv]
  - η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10^-15 (1σ statistical).
- **Schlamminger, Choi, Wagner, Gundlach, Adelberger (2008), "Test of the Equivalence Principle Using a Rotating Torsion Balance", PRL 100, 041101, DOI 10.1103/PhysRevLett.100.041101, arXiv:0712.0607.** [arXiv]
  - η = (0.3 ± 1.8) × 10^-13 for Be–Ti, with Earth as the attractor.

## 4. Heaviest matter-wave superpositions

**Matter-wave and superposition table.** Different experiments use "superposition" in different senses: (a) spatial delocalization in matter-wave interference, (b) a large spatial split in an atom interferometer, (c) a phonon cat state, meaning a superposition of motional states with a tiny displacement. The "Kind" column marks which one applies.

| Year | Object | Mass (u) | Mass (kg, DERIVED) | Separation / delocalization | Kind | Reference | Verification |
|---|---|---|---|---|---|---|---|
| 1999 | C60 | 720 | 1.20e-24 | far-field diffraction, no separation figure checked | a | Arndt et al., Nature 401, 680, DOI 10.1038/44348 | [S2: DOI, title, authors]; volume and page not independently opened |
| 2011 | tailored organics, up to 430 atoms | "up to m=6,910 AMU" | 1.15e-23 | "maximal size of up to 60 Å"; λ_dB ≈ 1 pm | a | Gerlich et al., Nat. Commun. 2, 263, DOI 10.1038/ncomms1263 | [S2 abstract] |
| 2013 | fluorous porphyrins, 810 atoms | "exceeding a mass of 10,000 amu" | 1.66e-23 | not given in abstract | a | Eibenberger et al., PCCP 15, 14696, DOI 10.1039/C3CP51500A | [S2 abstract] |
| 2015 | 87Rb atoms | 86.9 | 1.44e-25 | **54 cm** wave-packet separation | b | Kovachy et al., Nature 528, 530, DOI 10.1038/nature16155 | [S2 + search]. Stamper-Kurn et al. (arXiv:1607.01454) dispute whether this proves a superposition |
| 2019 | functionalized oligoporphyrins, up to ~2000 atoms | ">25,000 Da" (25–28 kDa) | 4.15e-23 | ">7 ms" coherence, 2 m Talbot–Lau baseline. The ">266 nm" delocalization figure comes from a Univie summary [secondary, not confirmed] | a | Fein et al., Nat. Phys. 15, 1242, DOI 10.1038/s41567-019-0663-9 | [S2 + ADS bibcode 2019NatPh..15.1242F]; no arXiv ID found; macroscopicity μ = 14.1 [secondary] |
| 2023 | AlN/sapphire HBAR mechanical resonator, ~10^17 atoms | 9.8e18 (DERIVED) | 1.62e-8 (16.2 µg effective mass) | "delocalized over a distance of 2.1·10^-18 m" (largest cat, D = 1.61, n̄ = 2.60) | c | Bild et al., "Schrödinger cat states of a 16-microgram mechanical oscillator", Science, DOI 10.1126/science.adf7553, arXiv:2211.00449 | [S2 + arXiv HTML]; Science volume and page not verified |
| 2026 (arXiv 2025) | Na clusters, >7,000 atoms | ">170,000 Da"; mean 172 kDa | 2.82e-22 | "exceeding the particle's diameter by more than an order of magnitude" (diameter ~8 nm); grating period 133 nm; L = 0.983 m; v ≈ 160 m/s; μ = 15.5 | a | Pedalino, Ramírez-Galindo, Ferstl, Hornberger, Arndt, Gerlich, Nature 649, 866–870 (2026), DOI 10.1038/s41586-025-09917-9, arXiv:2507.21211 | [S2 + arXiv]; volume and pages from search/PMC [secondary] |

- **Current mass record for spatial (kind a) interference:** the Pedalino et al. sodium nanoparticles, >170,000 Da. The record macroscopicity is μ = 15.5.
- The user's guess of "Pedalino 2025" is correct as the arXiv date (Jul 2025). The journal version is Nature, January 2026.

## 5. Diósi–Penrose (DP) collapse tests

- **Donadi, Piscicchia, Curceanu, Diósi, Laubenstein, Bassi (2021), "Underground test of gravity-related wave function collapse", Nat. Phys. 17, 74–78, DOI 10.1038/s41567-020-1008-4, arXiv:2111.13490.** [arXiv + PDF]
  - Result: "R0 > 0.54 × 10^-10 m with probability 0.95", which is about three orders of magnitude above previous bounds.
  - Penrose's prescription gives R0 = 0.05 × 10^-10 m for Ge (Debye–Waller B = 0.20 Å², liquid-N2 temperature). Hence "Penrose's proposal for a gravity-related collapse of the wave function, in the present formulation, is ruled out".
  - Escape routes the paper names: (i) leave R0 completely free (Diósi's option); (ii) change how collapse is modelled by adding terms and parameters.
  - The test assumes Markovian, white-noise DP. Previous bounds it cites: gravitational-wave detectors give R0 ≥ (40.1 ± 0.5)×10^-15 m; neutron stars give R0 ≳ 10^-13 m.
- **Arnquist et al. (Majorana Demonstrator, 2022), PRL 129, 080401; erratum PRL 130, 239902; arXiv:2202.01343.** [arXiv]
  - 37.5 kg-y enriched Ge exposure, 19–100 keV.
  - Abstract: the DP lower bound at 95 % CL is "almost an order of magnitude improvement" over the previous best. The abstract gives no numeric R0.
- **Re-analysis of XENONnT data (arXiv:2209.15082)** [secondary: search snippet only]: R_DP > 2.8×10^-9 m (95 % CL), described as a factor of 5.7 over a previous best of 4.94×10^-10 m.
- **XENON Collaboration (Aprile et al., 2026), "Challenging Spontaneous Quantum Collapse with XENONnT", PRL 136, 120201, DOI 10.1103/2jm3-4976, arXiv:2506.05507.** [arXiv]
  - Improves DP limits by a factor of five.
  - Excludes the original CSL parameter values for the first time.
  - The abstract gives no numeric R0. Curceanu et al. (2026, below) quote XENONnT as R0 > 4.9×10^-10 m (90 % CL) and R0 > 4.5×10^-10 m (95 % CL).
- **Curceanu, Bortolotti, Diósi, Manti, Piscicchia (2026), "Did the Gran Sasso Experiment Rule Out the Diósi-Penrose Theory?", arXiv:2610.35608 (preprint, 26 Oct 2026).** [arXiv]
  - Abstract: the exclusion constrains Markovian, white-noise DP only. It does **not** rule out Penrose's lifetime criterion independent of a specific dynamics, nor colored-noise, dissipative or otherwise modified gravity-related collapse.
- **Vinante & Ulbricht (2021), "Gravity-related collapse of the wave function and spontaneous heating: revisiting the experimental bounds", AVS Quantum Sci., DOI 10.1116/5.0073450, arXiv:2109.14980.** [arXiv] Heat-leak data at ultralow temperature put the parameter-free DP "close to being ruled out" *without* the white-noise-to-X-ray assumption.
- **Piscicchia et al. (2023), "Cancellation effects as a fingerprint of quantum collapse models at atomic scale", arXiv:2301.09920.** [arXiv] The radiation rate depends on the atomic species and on which collapse model is used.
- **What survives:** DP with a free R0 larger than about 5×10^-10 m (XENONnT); non-Markovian or colored-noise DP; dissipative DP; Penrose's τ ≈ ħ/E_G as a criterion separate from Diósi's stochastic dynamics.
- **Proposed tabletop and space tests:**
  - Marshall, Simon, Penrose, Bouwmeester (2003), "Towards quantum superpositions of a mirror", PRL 91, 130401, DOI 10.1103/PhysRevLett.91.130401, arXiv:quant-ph/0210001. [S2] Superpositions of "the order of 10^14 atoms" via a single photon and a mirror on a cantilever.
  - Pino, Prat-Camps, Sinha, Venkatesh, Romero-Isart (2018), "On-chip quantum interference of a superconducting microsphere", Quantum Sci. Technol. 3, 025001, DOI 10.1088/2058-9565/aa9d15, arXiv:1603.01553. [S2] Mass "≳ 10^13 amu", superposition extent "of the order of half a micrometer". Claims parameter-free DP "could be unambiguously falsified".
  - Kaltenbaek et al. (2016), "Macroscopic Quantum Resonators (MAQRO): 2015 update", EPJ Quantum Technol. 3, 5, DOI 10.1140/epjqt/s40507-016-0043-7. [S2: DOI and abstract; the "3, 5" volume and article number were not checked] ESA M4 proposal, possible launch in 2025.

## 6. Cold atoms in free fall, Calogero, gravitational decoherence

- **Aveline et al. (2020), "Observation of Bose–Einstein condensates in an Earth-orbiting research lab", Nature 582, 193–197, DOI 10.1038/s41586-020-2346-1.** [S2 + journal page]
  - 87Rb BECs on the ISS.
  - "free-expansion times extending beyond one second"; "subnanokelvin BECs in weak trapping potentials".
  - First orbital BEC in July 2018 [secondary: NASA].
- **Williams et al. (2024), "Pathfinder experiments with atom interferometry in the Cold Atom Lab onboard the International Space Station", Nat. Commun. 15, 6414 (article number per the user; DOI verified), DOI 10.1038/s41467-024-50585-6.** [S2 abstract]
  - Three-pulse Mach–Zehnder interferometry.
  - Ramsey shear-wave fringes observable "for over 150 ms free-expansion time".
  - Described as the first quantum sensor using matter-wave interferometry in space (photon-recoil measurement).
- **Becker et al. (2018), "Space-borne Bose–Einstein condensation for precision interferometry", Nature 562, 391, DOI 10.1038/s41586-018-0605-1, arXiv:1806.06679.** [S2 abstract] MAIUS-1 sounding rocket, launched 23 January 2017, "110 experiments" during "six minutes of in-space flight".
- **Calogero, F. (1997), "Cosmic origin of quantization", Phys. Lett. A 228, 335–346, DOI 10.1016/S0375-9601(97)00107-2.** [S2 confirms DOI and title; pages from search]
  - Note: the DOI suffix is **00107-2**, not 00157-1.
  - Idea: ħ arises from each particle's chaotic interaction with the gravitational background of all other particles in the universe.
  - Follow-ups [secondary, from search results, not opened]:
    - Gaeta, G., "On the cosmological implications of the Calogero conjecture", Mod. Phys. Lett. A (2000), mp_arc 00-282.
    - De Martino, De Siena, Illuminati, "Intrinsic chaoticity in stable classical systems and quantum fluctuations", arXiv:quant-ph/9707039.
    - Calogero republished the work in Int. J. Mod. Phys. B (2004).
- **Bassi, Großardt, Ulbricht (2017), "Gravitational decoherence", Class. Quantum Grav. 34, 193002, DOI 10.1088/1361-6382/aa864f, arXiv:1706.05677.** [S2]

## 7. Penrose's 10^(10^123) and CMB anisotropy

- **Penrose, The Emperor's New Mind (1989) and The Road to Reality (2004).**
  - The derivation runs: big-crunch entropy of about 10^123, so phase-space volume of about 10^(10^123), so "the Creator's aim" needs an accuracy of 1 part in 10^(10^123).
  - Verified only from secondary quotations: a Physics Forums excerpt, and arXiv:0711.1656, which writes P ≈ 10^10^123.
  - **The chapter, section and page could not be sourced from the primary books.**
- **Smoot et al. (1992), "Structure in the COBE differential microwave radiometer first-year maps", ApJ 396, L1, DOI 10.1086/186504.** [S2 abstract]
  - "rms sky variation, smoothed to a total 10-deg FWHM Gaussian, is 30 +/-5 micro-K" (|b| > 20°, dipole removed).
  - rms quadrupole "13 +/-4 micro-K".
  - Spectral index "1.1 +/-0.5".
  - Q_rms-PS normalization "16 +/-4 micro-K".
- **Fixsen (2009), "The Temperature of the Cosmic Microwave Background", ApJ 707, 916, arXiv:0911.1955.** [arXiv] T0 = 2.72548 ± 0.00057 K.
- **DERIVED:** ΔT/T ≈ 30 µK / 2.72548 K ≈ 1.1×10^-5.
- **Planck Collaboration (Aghanim et al.), "Planck 2018 results. VI. Cosmological parameters", A&A 641, A6 (2020), DOI 10.1051/0004-6361/201833910, arXiv:1807.06209.** [arXiv] n_s = 0.965 ± 0.004; H0 = (67.4 ± 0.5) km/s/Mpc. The abstract gives no A_s or ΔT figure.

## 8. Optical clocks and redshift from a laboratory mass

**Systematic-uncertainty records:**

| Year | System | Fractional systematic uncertainty | Reference | Verification |
|---|---|---|---|---|
| 2024 | 87Sr lattice (JILA) | "8.1 × 10^-19" | Aeppli, Kim, Warfield, Safronova, Ye, PRL 133, 023401, arXiv:2403.10664 | [arXiv] |
| 2025 | 27Al+ quantum-logic clock (NIST) | 5.5 × 10^-19; instability 3.5×10^-16/√τ | Marshall et al., PRL 135, 033201 (14 Jul 2025), DOI 10.1103/hb3c-dk28, arXiv:2504.13071 | [search: NIST + APS listing; abstract not opened directly] |
| 2026 | 40Ca+ cryogenic | 4.4 × 10^-19 | PRL, Feb 2026 | [secondary press only; **citation could not be sourced**] |
| **2026** | **176Lu+ (two references, NUS/CQT)** | **each "near 1 × 10^-19"**. Comparison: [−0.1 ± (5.7)_stat ± (1.0)_sys] × 10^-19 over 200 h; instability 4.8×10^-16 (τ/s)^-1/2 | Arnold, Lee, Zhao, … Barrett, "Lu+ optical frequency references with accuracy verified at the 19th digit", Nature 658, 60–64 (published 23 Sep 2026), article s41586-026-11072-8 | [journal page]. **This is the current record I found.** |

**Redshift resolution:**
- **Bothwell, Kennedy, Aeppli, Kedar, Robinson, Oelker, Staron, Ye, "Resolving the gravitational redshift across a millimetre-scale atomic sample", Nature 602, 420 (2022), DOI 10.1038/s41586-021-04349-7, arXiv:2109.12238.** [S2] Linear redshift gradient across a mm-scale Sr sample; fractional frequency measurement uncertainty "7.6 × 10^-21".
- **Zheng, Dolde, Lochab, Merriman, Li, Kolkowitz, "Differential clock comparisons with a multiplexed optical lattice clock", Nature 602, 425 (2022), DOI 10.1038/s41586-021-04344-y, arXiv:2109.12237.** [S2] Instability 9.7(4)×10^-18/√τ; statistical uncertainty 8.9×10^-20 after 3.3 h. Follow-up redshift test over 1 cm with Earth as the source: Zheng et al., Nat. Commun. (2023), arXiv:2207.07145 [secondary].

**Laboratory source mass (potential, not force):**
- **Overstreet, Asenbaum, Curti, Kim, Kasevich (2022), "Observation of a gravitational Aharonov-Bohm effect", Science 375, 226–229, DOI 10.1126/science.abl7152.** [S2]
  - Source mass "1.25 kg semicircular ring" of tungsten; wave-packet separation 25 cm; atoms launched to 4 cm above the source mass.
  - These numbers are from the PDF of the companion paper: Overstreet et al., PRD 108, 084038 (2023), arXiv:2209.02214.
- **Hohensee, Estey, Hamilton, Zeilinger, Müller (2012), "Force-Free Gravitational Redshift: Proposed Gravitational Aharonov-Bohm experiment", PRL 108, 230404, arXiv:1109.4887.** [arXiv]
  - Proposes laboratory matter-wave interferometry in the potential of two artificial source masses. The phase equals the redshift of a clock ticking at the Compton frequency.
  - With *optical clocks*, the paper says km-scale source masses would be needed, and suggests clocks at Earth–Moon Lagrange points.
- **I found no proposal to detect a laboratory source mass's redshift with an optical clock.** The closest work is Hohensee 2012 and Overstreet 2022 (matter-wave "Compton clocks").
- **DERIVED:** GM/(rc²) for 1.25 kg at 4 cm is about 2.3×10^-26; for 90 mg at 1 mm it is about 6.7×10^-29. Both are about 7–10 orders of magnitude below the ~1e-19 clock systematics.

## 9. Fusion

- **Lawson, J. D. (1957), "Some criteria for a power producing thermonuclear reactor", Proc. Phys. Soc. B 70, 6, DOI 10.1088/0370-1301/70/1/303.** [S2]
- **Solar core.** I **could not source** the BS05 central values from the BS05 papers themselves (ApJ 621, L85; arXiv:astro-ph/0412440 abstract has none). Values from a recent SSM table: Yang & Tian (2024), ApJ, DOI 10.3847/1538-4357/ad4d87, arXiv:2405.10472, Table 3 [arXiv HTML]:
  - GS98S: Tc = 15.770 MK, ρc = 154.2 g cm^-3.
  - B92S: 15.676 MK, 153.7 g cm^-3.
  - Range across their models: Tc 15.615–15.770 MK, ρc 150.6–154.6 g cm^-3.
- **NIF: Abu-Shawareb et al. (2024), "Achievement of Target Gain Larger than Unity in an Inertial Fusion Experiment", PRL 132, 065102, DOI 10.1103/PhysRevLett.132.065102.** [S2 abstract]
  - Shot of 5 December 2022: "2.05 MJ of 351 nm laser light produced 3.1 MJ of total fusion yield", G_target = 1.5.
- **Tokamak triple product.** Source: Wurzel & Hsu (2022), "Progress toward fusion energy breakeven and gain as measured against the Lawson criterion", arXiv:2105.10954 [PDF read; journal ref not checked]. Their Table VI uses n_i0 T_i0 τ*_E, which corrects τ for dW/dt.
  - Highest tokamak entry I extracted: **TFTR 1995, shot 83546: 7.9×10^20 keV m^-3 s** (Ti0 = 43 keV, τ*_E = 0.28 s).
  - JT-60U 1996 E26939: 5.1×10^20 keV m^-3 s.
  - The often-quoted JT-60U figure of "1.53×10^21 keV s m^-3" (1996) is a QST/Wikipedia claim [secondary]. Wikipedia disputes it because the plasma was non-steady-state.
  - 2025 update: Wurzel & Hsu, Phys. Plasmas 32, 112106 (2025), DOI 10.1063/5.0297357, arXiv:2505.03834. [arXiv]
- **Solar triple product: could not source.** A rough unsourced estimate (n ~ 10^32 m^-3, T ~ 1.3 keV, τ_E ~ 10^14 s gives ~10^46–10^47 keV s m^-3) is **not citable**.

## 10. October 3, 1999

I ran one web search for any physics event dated 3 October 1999. It found nothing: no paper, discovery or launch with that date (could not source). Nearby events from the search:
- The Randall–Sundrum model was listed under 25 October 1999 in "1999 in science" [secondary].
- The **1999 Nobel Prize in Physics was announced 12 October 1999**: Gerardus 't Hooft and Martinus J. G. Veltman, "for elucidating the quantum structure of electroweak interactions in physics". Verified from nobelprize.org press-release text in search results; a direct fetch returned 403.

## 11. Bell tests

- **Hensen et al. (2015), "Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres", Nature 526, 682, DOI 10.1038/nature15759.** [S2] S = 2.42 ± 0.20, P ≤ 0.039, 245 trials.
- **Giustina et al. (2015), "Significant-Loophole-Free Test of Bell's Theorem with Entangled Photons", PRL 115, 250401, DOI 10.1103/PhysRevLett.115.250401.** [S2] p ≤ 3.74×10^-31, 11.5σ.
- **Shalm et al. (2015), "A strong loophole-free test of local realism", PRL 115, 250402, DOI 10.1103/PhysRevLett.115.250402.** [S2] p < 5.9×10^-9.
- **2022 Nobel Prize in Physics** (announced 4 Oct 2022): Alain Aspect, John F. Clauser, Anton Zeilinger, "for experiments with entangled photons, establishing the violation of Bell inequalities and pioneering quantum information science". [nobelprize.org text via search]

---

### Corrections to the input list
- Calogero DOI: S0375-9601(97)00107-2.
- Pedalino nanoparticle paper: Nature 649, 866 (2026), not a 2025 journal paper. arXiv July 2025.
- MICROSCOPE η is (−1.5 ± 2.3 ± 1.5)×10^-15.
- Smallest source mass is now 7.6 mg (An et al. 2026), not 90 mg.
- Best clock systematic is now ~1×10^-19 (Lu+, Nature 2026), not 5.5×10^-19.
- The kugelblitz paper gives a radius range, not a mass range: 10^-29 to 10^8 m.
- Bild et al.: the Science volume and page were not verified.
