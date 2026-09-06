"""Conditional CSL calculation for a pointer and its recoiling force source.

No experimental data. Units: r_C=m_0=lambda=1 unless a ratio is stated.
Requires numpy and scipy. Run to regenerate recoil_results.json.
"""
import json
import math
from pathlib import Path

from decimal import Decimal, getcontext
import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.integrate import quad

getcontext().prec = 70
k, w = hermgauss(160)


def gaussian_rate(d, separation, mass=1., source_mass=10.):
    """Fourier form of the full Gaussian quadratic form, stable at small d."""
    recoil = -mass*d/source_mass
    amplitude = (mass*np.expm1(1j*k*d)
                 + source_mass*np.exp(1j*k*separation)*np.expm1(1j*k*recoil))
    return float(w @ np.abs(amplitude)**2/(2*math.sqrt(math.pi)))


def high_precision_rate(d, separation, mass=1., source_mass=10.):
    d, separation, mass, source_mass = map(Decimal,
        map(str, [d, separation, mass, source_mass]))
    x = [d, separation-mass*d/source_mass, Decimal(0), separation]
    q = [mass, source_mass, -mass, -source_mass]
    return float(sum(q[i]*q[j]*(-(x[i]-x[j])**2/4).exp()
                     for i in range(4) for j in range(4))/2)


def leading_ratio(separation):
    z = separation*separation/4
    return 2*(-math.expm1(-z)+2*z*math.exp(-z))


errors = []
rows = []
final_d = 1e-4
single_exposure = quad(lambda t: -math.expm1(-(final_d*t*t)**2/4),
                       0, 1, epsabs=1e-20)[0]
for sep in [.1, 1., math.sqrt(6), 10.]:
    for d in [1e-4, .01]:
        exact = high_precision_rate(d, sep)
        spectral = gaussian_rate(d, sep)
        errors.append(abs(exact-spectral)/exact)
    exposure = quad(lambda t: gaussian_rate(final_d*t*t, sep),
                    0, 1, epsabs=1e-20)[0]
    rows.append({'initial_separation_over_r_C': sep,
                 'integrated_pair_over_pointer_only': exposure/single_exposure,
                 'small_displacement_prediction': leading_ratio(sep)})
assert max(errors) < 1e-9

# Indistinguishable total mass profiles give zero even if equal labeled masses swap.
assert abs(gaussian_rate(1., 1., 1., 1.)) < 1e-28

# A constant internal force gives opposite momenta and conserved Hamiltonian energy.
mechanical_errors = []
for mass, source_mass, force, time in [(1.,10.,.0002,1.),(3.,7.,.01,.5)]:
    dx = force*time*time/(2*mass)
    dX = -force*time*time/(2*source_mass)
    p, p_source = force*time, -force*time
    kinetic = p*p/(2*mass)+p_source*p_source/(2*source_mass)
    potential_change = -force*(dx-dX)
    mechanical_errors += [abs(mass*dx+source_mass*dX),
                          abs(p+p_source), abs(kinetic+potential_change)]
assert max(mechanical_errors) < 1e-15

# Fix force and deadline; changing compact pointer mass changes displacement inversely.
fixed_force = .0002
mass_rows = []
for mass in [1.,2.,10.]:
    d = fixed_force/(2*mass)
    exact = quad(lambda t: mass*mass*(-math.expm1(-(d*t*t)**2/4)),
                 0,1,epsabs=1e-20)[0]
    prediction = fixed_force*fixed_force/80
    mass_rows.append({'mass_in_reference_units':mass,
                      'exposure_over_mass_independent_limit':exact/prediction})
assert max(abs(r['exposure_over_mass_independent_limit']-1)
           for r in mass_rows) < 1e-8

result = {
    'status':'Conditional narrow-branch Gaussian CSL benchmark; no novelty established',
    'scope':'Mechanical buildup and geometry, not a full detector trajectory simulation',
    'trajectory':'d(t)=1e-4*t^2, recoil(t)=-d(t)/10, 0<=t<=1, r_C=1',
    'rows':rows,
    'suppression_factor_at_R_over_r_C_0_1':1/rows[0]['integrated_pair_over_pointer_only'],
    'fixed_force_mass_check':mass_rows,
    'max_fourier_vs_70_digit_quadratic_relative_error':max(errors),
    'max_Hamiltonian_conservation_residual':max(mechanical_errors),
    'ordinary_mechanical_momentum_conservation_only':True,
    'collapse_backaction_and_packet_widths_not_simulated':True,
    'arbitrary_examples_not_experimentally_allowed_parameter_claims':True
}
Path(__file__).with_name('recoil_results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
