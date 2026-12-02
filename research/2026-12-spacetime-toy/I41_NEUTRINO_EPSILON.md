# I41 — a neutrino's ε, computed: the concrete interaction model

**Status:** answered numerically, 2 December 2026 (Jett, pass 4 — reality-check
pass). Closes the open step left in
[I41_TRADEOFF.md](I41_TRADEOFF.md): a concrete neutrino–qubit interaction
model, with a number for ε. All numbers below were recomputed from the
formulas in this file (own calculation, 2 December 2026), not copied from any
paper's table.

## The model (stated, not hidden)

- **Target:** one electron encoding a qubit (spin or charge state).
- **Probe:** one neutrino, energy $E_\nu \sim 1$ MeV (reactor scale).
- **Interaction:** Standard Model neutrino–electron elastic scattering.
  The cross section at 1 MeV is $\sigma \approx 10^{-44}$ cm² — measured
  $(10.0 \pm 1.5 \pm 0.9)\times 10^{-45}$ cm² $\times\, E_\nu$(MeV) by Allen et
  al. at LAMPF (Phys. Rev. D 47, 11 (1993)), and the Standard Model value
  from $G_F^2 m_e E_\nu / 2\pi \times 2.21$ is $9.5\times 10^{-45}$ cm² at
  1 MeV, in agreement. Other flavors are smaller (neutral-current only).
  Review: Formaggio & Zeller, Rev. Mod. Phys. 84, 1307 (2012),
  DOI 10.1103/RevModPhys.84.1307, arXiv:1305.7513.
- **Scattering probability:** the neutrino is a wavepacket of transverse
  width $w$; the probability it scatters off this one electron is
  $p = \sigma / w^2$. The width is the one model input, so the result is
  given as a function of $w$, with the de Broglie limit as the absolute
  floor: quantum mechanics does not allow $w$ below $\hbar c / E_\nu$.
- **Information gain:** if the neutrino does not scatter, its state is
  unchanged and it carries no information ($G = 1/2$). If it scatters,
  it can at best achieve optimal single-copy estimation ($G \le 2/3$).
  So the Banaszek gain is bounded by $\varepsilon \le p/6$.
- **Disturbance:** Banaszek's bound (see I41_TRADEOFF.md) then gives
  forced infidelity $1 - F \le 6\varepsilon^2$.

## The numbers

| Neutrino wavepacket width $w$ | Scatter probability $p = \sigma/w^2$ | Gain $\varepsilon \le p/6$ | Forced infidelity $1-F \le 6\varepsilon^2$ |
|---:|---:|---:|---:|
| de Broglie limit, $w = \hbar c/E_\nu = 2.0\times10^{-11}$ cm | $\le 2.6\times10^{-23}$ | $\le 4.3\times10^{-24}$ | $\le 1.1\times10^{-46}$ |
| atomic scale, $w = 1$ Å $= 10^{-8}$ cm | $10^{-28}$ | $1.7\times10^{-29}$ | $1.7\times10^{-57}$ |
| $w = 1\ \mu$m | $10^{-32}$ | $1.7\times10^{-33}$ | $1.7\times10^{-65}$ |
| $w = 100\ \mu$m | $10^{-36}$ | $1.7\times10^{-37}$ | $1.7\times10^{-73}$ |

Even at the absolute de Broglie limit — a neutrino localized to its own
wavelength, the tightest quantum mechanics allows — the forced infidelity
is $\sim 10^{-46}$. For realistic wavepackets it is $10^{-57}$ or less.
I33 stands quantitatively with at least 46 orders of magnitude of margin.

Note the bound is generous in the neutrino's favor twice over: it assumes
every scattering event achieves optimal estimation, while a real $\nu$–$e$
scattering barely depends on the electron's spin/charge state at all — so
the true $\varepsilon$ is far smaller still.

## Flux version: many neutrinos, one qubit

A flux does not change the per-neutrino bound; it sets a rate.
$\Gamma = \Phi\sigma$ per target electron.

- **Next to a reactor.** A 3 GW$_{\rm th}$ reactor emits $\sim 6$ antineutrinos
  per fission at $\sim$200 MeV per fission, i.e. $\sim 5.6\times10^{20}$
  $\bar\nu$/s, giving $\Phi \approx 4.5\times10^{13}$ cm$^{-2}$ s$^{-1}$ at
  10 m. (Consistent with the measured Daya Bay flux and spectrum: An et al.,
  Phys. Rev. Lett. 116, 061801 (2016), arXiv:1508.04233.) Then
  $\Gamma \approx 4.5\times10^{-31}$ s$^{-1}$ per electron: **one scatter
  per $\sim 7\times10^{22}$ years**.
- **In the relic background.** The cosmic neutrino background has
  $T_\nu = (4/11)^{1/3} T_\gamma \approx 1.95$ K and $\approx 56$ cm$^{-3}$
  per species ($\approx 336$ cm$^{-3}$ total), mean energy
  $\sim 2\times10^{-4}$ eV, so $\sigma \approx 2\times10^{-54}$ cm² and
  $\Phi \approx 10^{13}$ cm$^{-2}$ s$^{-1}$. Then
  $\Gamma \approx 2\times10^{-41}$ s$^{-1}$ per electron: **one scatter
  per $\sim 10^{33}$ years**.

## Robustness: the largest neutrino cross section does not save it

Coherent elastic neutrino–nucleus scattering (CEνNS) is the largest
low-energy neutrino cross section: COHERENT measured
$(165^{+30}_{-25})\times10^{-40}$ cm² on CsI, flux-averaged at SNS energies
($\sim$30 MeV) (Science 357, 1123–1126 (2017), DOI 10.1126/science.aao0990;
precision CsI result arXiv:2110.07730). Scaled as $E_\nu^2$ to 1 MeV that
is $\sim 2\times10^{-41}$ cm², giving $p \lesssim 5\times10^{-20}$ at the
de Broglie limit and a reactor rate of $\sim 10^{-27}$ s$^{-1}$ — one
scatter per $\sim 10^{20}$ years. Still negligible, and CEνNS scatters off
the nucleus as a whole, so it does not even apply to an electron-spin
qubit; it is the bound for a hypothetical nuclear-encoded qubit.

## What this closes, and what it does not

- **Closes:** I41's open step. The parametric answer now has a number:
  $\varepsilon \lesssim 10^{-23}$ at the absolute limit, realistically
  $\lesssim 10^{-29}$; forced disturbance $\lesssim 10^{-46}$
  ($\lesssim 10^{-57}$ realistic). The information–disturbance tradeoff
  does not limit neutrino probes in practice, by an enormous margin.
- **Does not do:** a full weak-measurement treatment of specific qubit
  hardware — no particular detector is modeled. Coherent forward
  scattering (the Stodolsky/MSW phase) is not included: it is a phase
  effect of the same weak order that carries no which-state information
  at larger magnitude. That is a stated limitation of this estimate,
  not a hidden assumption.
