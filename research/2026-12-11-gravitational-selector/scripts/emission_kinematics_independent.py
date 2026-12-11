"""Independent conservation audit for a mirror emission doublet.

This is a kinematic/on-shell null construction, not a microscopic emission-rate
calculation. The target COM has nonrelativistic recoil; its internal energy is
an explicitly specified sideband. SI target mass is converted to eV/c^2.
Run: python emission_theory_check.py
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import brentq

T0 = 200000.0
M_E = 510998.95069
TARGET_KG = 1e-20
C = 299792458.0
J_PER_EV = 1.602176634e-19
TARGET_EV = TARGET_KG * C**2 / J_PER_EV
HBARC_EV_UM = 0.1973269804
P0 = np.sqrt(T0 * (T0 + 2 * M_E))


def recoil_q(delta: float, eg: float, theta: float) -> float:
    """Longitudinal target momentum times c in eV, without cancellation."""
    te = T0 - delta
    pz = np.sqrt(te * (te + 2 * M_E) - (eg * np.sin(theta)) ** 2)
    pdiff = (delta * (2 * (T0 + M_E) - delta)
             + (eg * np.sin(theta)) ** 2) / (P0 + pz)
    return pdiff - eg * np.cos(theta)


def solve(eg: float, theta_deg: float, omega: float) -> dict:
    theta = np.deg2rad(theta_deg)
    scale = eg**2 / (2 * TARGET_EV)
    fn = lambda rscaled: rscaled - (
        recoil_q(eg + omega + scale * rscaled, eg, theta) / eg
    ) ** 2
    rs = brentq(fn, 0.0, 20.0, xtol=5e-15, rtol=1e-14)
    r = scale * rs
    q = recoil_q(eg + omega + r, eg, theta)
    return dict(photon_eV=eg, theta_degrees=theta_deg, sideband_eV=omega,
                recoil_momentum_eV_over_c=q, recoil_energy_eV=r,
                photon_transverse_wavevector_per_um=eg*np.sin(theta)/HBARC_EV_UM,
                fixedpoint_relative_error=abs(r-q*q/(2*TARGET_EV))/r)


def mp_check(eg: float, theta_deg: float, omega: float) -> tuple[mp.mpf, mp.mpf]:
    mp.mp.dps = 80
    mm = mp.mpf(str(M_E)); tt = mp.mpf(str(T0)); gg = mp.mpf(str(eg))
    oo = mp.mpf(str(omega)); theta = mp.pi*mp.mpf(str(theta_deg))/180
    mass = mp.mpf('1e-20')*mp.mpf('299792458')**2/mp.mpf('1.602176634e-19')
    pp = mp.sqrt(tt*(tt+2*mm))
    def resid_q(qq):
        rr = qq*qq/(2*mass)
        te = tt-gg-oo-rr
        pz = mp.sqrt(te*(te+2*mm)-(gg*mp.sin(theta))**2)
        return pp-pz-gg*mp.cos(theta)-qq
    qq = mp.findroot(resid_q, gg*((tt+mm)/pp-mp.cos(theta))+oo*(tt+mm)/pp)
    return qq, qq*qq/(2*mass)


def quantum_checks() -> dict:
    # On-shell sign doublet |01>, |10>, orthogonal both locally.
    plus = np.array([0,1,1,0],dtype=complex)/np.sqrt(2)
    rho = np.outer(plus,plus.conj())
    pa = np.diag([0,1,0,0]); pb=np.diag([0,0,1,0])
    errors=[]
    for cc in np.linspace(0,1,101):
        gamma = 1-cc
        projected=(1-cc)*rho+cc*(pa@rho@pa+pb@rho@pb)
        # Conventional controlled unitary: R_A=|0>, R_B=gamma|0>+sqrt(1-gamma²)|1>.
        ket=np.zeros((4,2),complex)
        ket[1,0]=1/np.sqrt(2)
        ket[2,:]=np.array([gamma,np.sqrt(max(0,1-gamma**2))])/np.sqrt(2)
        ordinary=ket@ket.conj().T
        errors.append(float(np.max(np.abs(projected-ordinary))))
    # H0 is constant on this exact energy shell. Interaction need not be.
    h_int=np.array([[0,1/np.sqrt(2),1/np.sqrt(2)],
                    [1/np.sqrt(2),0,0],[1/np.sqrt(2),0,0]],complex)
    projectors=[np.diag([int(i==j) for i in range(3)]) for j in range(3)]
    dstar_h=sum((p@h_int@p for p in projectors),start=np.zeros((3,3),complex))-h_int
    assert np.allclose(dstar_h,-h_int)
    return {'max_unitary_vs_projective_reduced_channel_error':max(errors),
            'dephasing_dstar_interaction_equals_minus_interaction':True,
            'interaction_operator_norm':float(np.linalg.norm(h_int,2))}


def main() -> None:
    cases=[solve(eg,theta,omega)
           for eg in (1.55,2.25,3.1)
           for theta in (10.,30.,50.,70.)
           for omega in (0.,.02,.08)]
    relq=[]; relr=[]
    for c in cases:
        qq,rr=mp_check(c['photon_eV'],c['theta_degrees'],c['sideband_eV'])
        relq.append(abs(c['recoil_momentum_eV_over_c']/float(qq)-1))
        relr.append(abs(c['recoil_energy_eV']/float(rr)-1))
        assert c['photon_transverse_wavevector_per_um'] <= c['photon_eV']/HBARC_EV_UM
    result={'status':'Conserving conventional null construction; no selection derived',
            'target_mass_kg':TARGET_KG,'target_mass_energy_eV':TARGET_EV,
            'electron_kinetic_energy_eV':T0,'checked_parameter_cases':len(cases),
            'max_double_vs_80_digit_momentum_relative_error':max(relq),
            'max_double_vs_80_digit_recoil_energy_relative_error':max(relr),
            'quantum_checks':quantum_checks(),'cases':cases}
    assert max(relq)<3e-14 and max(relr)<3e-14
    out=Path(__file__).resolve().parents[1]/'results/independent/emission_theory_results.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='cases'},indent=2))
    print('First and last cases:',json.dumps([cases[0],cases[-1]],indent=2))


if __name__=='__main__':
    main()
