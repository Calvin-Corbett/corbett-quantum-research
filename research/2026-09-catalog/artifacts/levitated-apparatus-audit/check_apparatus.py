"""Apparatus-level bookkeeping and sensitivity checks, not a hardware simulation.

Literature read before calculation on 2026-09-05:
https://arxiv.org/pdf/2103.03853 (main text and supplementary notation)
https://doi.org/10.1103/PhysRevLett.116.243601
https://arxiv.org/html/1508.00466v4
https://arxiv.org/html/2512.17894v1

Published values, hypothetical requirements and ideal scaling checks are
explicitly separated in the output. Requires NumPy only.
"""
from pathlib import Path
import json
import numpy as np

P=Path(__file__).resolve().parent

def main():
    # Published phonon/decoherence rates divided by 2*pi, in kHz.
    total,total_error=5.5,.3
    measured,measured_error=1.33,.04
    eta_meas=measured/total
    circular_residual=total-measured/eta_meas
    assert abs(circular_residual)<1e-12
    # Using twice the displayed standard errors as a sensitivity rectangle.
    # This is NOT a simultaneous confidence region or a new experimental limit.
    Tlo,Thi=total-2*total_error,total+2*total_error
    Mlo,Mhi=measured-2*measured_error,measured+2*measured_error
    floors=[]
    for U in [0.,.2,.5,1.]:
        floors.append(dict(assumed_unmonitored_ordinary_upper=U,
            required_independent_detection_efficiency_lower_strictly_above=Mhi/(Tlo-U)))
    examples=[]
    for eta in [eta_meas,.3,.4,1.]:
        e=measured/eta
        residual=total-e
        assert np.allclose([e+residual,eta*e],[total,measured])
        examples.append(dict(eta_d=eta,backaction=e,excess=residual))
    # Fixed beam shape, material and Rayleigh scattering approximation.
    # Power ratios below are illustrative; they are not tested safe trap settings.
    ratios=np.array([.81,1.,1.21])
    omega_ratio=np.sqrt(ratios)
    e0,c0,u0,eta=4.,.5,1.,.35  # hypothetical, not fitted to the publication
    e=e0*ratios/omega_ratio
    residual=(c0+u0)/omega_ratio
    Tg=e+residual
    Mg=eta*e
    Tnorm=omega_ratio*Tg
    Mnorm=omega_ratio*Mg
    assert np.allclose(Tnorm,e0*ratios+c0+u0)
    assert np.allclose(Mnorm,eta*e0*ratios)
    slope_T,intercept_T=np.polyfit(ratios,Tnorm,1)
    slope_M,intercept_M=np.polyfit(ratios,Mnorm,1)
    assert np.allclose([slope_T,intercept_T,slope_M/slope_T,intercept_M],
                       [e0,c0+u0,eta,0.])
    # Collapse and a constant ordinary physical-force diffusion remain exactly
    # interchangeable through the entire power scan.
    no_collapse_T=e0*ratios+(u0+c0)
    assert np.allclose(Tnorm,no_collapse_T)
    scale_rows=[dict(power_ratio=float(p),frequency_ratio=float(w),
        recoil_phonon_rate_ratio=float(p/w),constant_force_phonon_rate_ratio=float(1/w))
        for p,w in zip(ratios,omega_ratio)]
    out=dict(status='Published-parameter audit and deterministic calculations; no new experimental data',
        source='https://arxiv.org/pdf/2103.03853',
        published=dict(rate_units='Gamma/(2*pi), kHz',Gamma_tot=total,
            Gamma_tot_reported_error=total_error,Gamma_meas=measured,
            Gamma_meas_reported_error=measured_error,
            reported_measurement_efficiency=.24,reported_efficiency_error=.02),
        calculated=dict(eta_meas_from_central_rates=eta_meas,
            circular_residual_if_eta_meas_misused_as_eta_d=circular_residual,
            central_excess_upper_if_only_eta_d_le_1=total-measured,
            central_equivalent_explanations=examples),
        sensitivity_only=dict(T_rectangle=[Tlo,Thi],M_rectangle=[Mlo,Mhi],
            is_confidence_region=False,efficiency_requirements=floors),
        hypothetical_power_scan=dict(assumptions='fixed optical geometry, Omega proportional sqrt(P), stable eta and constant unmonitored force diffusion',
            scaling=scale_rows,recovered_eta=float(slope_M/slope_T),
            recovered_intercept=float(intercept_T),
            intercept_means='collapse plus constant unmonitored ordinary diffusion',
            no_collapse_hidden_background_equivalence=True),
        checks_passed=True,
        verdict='Platform has relevant controls and readout. Published rates do not by themselves certify collapse or supply the independent efficiency/background bounds needed for positive attribution.')
    (P/'apparatus_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
