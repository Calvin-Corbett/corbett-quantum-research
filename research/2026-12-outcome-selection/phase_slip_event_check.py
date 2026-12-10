"""Evaluate the circuit response to a proposed flux-localizing event."""
import math

import numpy as np
from scipy.constants import Boltzmann, h, e
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import brentq


def fluxonium_levels(ec, ej, el, spacing, extent):
    x = np.linspace(-extent, extent, round(2*extent/spacing)+1)
    dx = x[1]-x[0]
    kinetic = 4*ec/dx**2
    potential = 0.5*el*x**2+ej*np.cos(x)  # Half a flux quantum.
    energy, states = eigh_tridiagonal(
        2*kinetic+potential, np.full(len(x)-1, -kinetic),
        select='i', select_range=(0, 5),
    )
    states[:, 1] *= np.sign(states[:, 0] @ (x*states[:, 1]))
    return x, dx, energy, states


def readout_response(x, dx, states, ec, width):
    soft_sign = np.tanh(x/width)
    plus = np.sqrt((1+soft_sign)/2)
    minus = np.sqrt((1-soft_sign)/2)
    transition = np.zeros((states.shape[1], states.shape[1]))
    for operator in (plus, minus):
        overlaps = states.T @ (operator[:, None]*states)
        transition += overlaps**2
    amplitude = states[:, 0] @ (soft_sign*states[:, 1])
    energy = ec/width**2 * (states[:, 0]**2 @ (1-soft_sign**2))
    gradients = [np.gradient(operator, dx) for operator in (plus, minus)]
    energy_check = 4*ec * (states[:, 0]**2 @ sum(g**2 for g in gradients))
    np.testing.assert_allclose(energy, energy_check, rtol=1e-3)
    return amplitude, transition, energy


def fluxonium_report():
    ec, ej, el = 1.212, 5.315, 0.547  # Wang et al., qubit G, GHz.
    x, dx, energy, states = fluxonium_levels(ec, ej, el, .00125, 16)
    print(f'Wang device G calculated f01 = {(energy[1]-energy[0])*1e3:.6f} MHz')
    for spacing, extent in ((.02, 12), (.01, 14), (.005, 16), (.0025, 18)):
        x_test, dx_test, energies, wavefunctions = fluxonium_levels(ec, ej, el, spacing, extent)
        _, transition, _ = readout_response(x_test, dx_test, wavefunctions, ec, .5)
        np.testing.assert_allclose(energies[1]-energies[0], energy[1]-energy[0], atol=5e-5)
        np.testing.assert_allclose(transition[0, 1], .468962, atol=3e-6)
    def gap_error(josephson_energy):
        _, _, levels, _ = fluxonium_levels(ec, josephson_energy, el, .005, 16)
        return levels[1]-levels[0]-.197

    matched_ej = brentq(gap_error, ej, 1.15*ej)
    x_match, dx_match, _, states_match = fluxonium_levels(ec, matched_ej, el, .0025, 16)
    _, match, _ = readout_response(x_match, dx_match, states_match, ec, .5)
    print(f'One-parameter gap sensitivity: matched EJ/h = {matched_ej:.6f} GHz, '
          f'A_ge = {match[0, 1]:.9f}')
    print('width, left/right correct probability, A_ge, leakage from g, leakage from e, added E/h (GHz)')
    for width in (.125, .25, .5, 1., 2.):
        a, transition, extra_energy = readout_response(x,dx,states,ec,width)
        leak = 1-transition[:2, :2].sum(axis=0)
        print(f'{width:.3f} {(.5+.5*a):.9f} {transition[0, 1]:.9f} '
              f'{leak[0]:.9f} {leak[1]:.9f} {extra_energy:.9f}')
        if width == .5:
            c = transition[0,1]
            relaxation = 1/0.001168
            thermal_ratio = np.exp(-h*197e6/(Boltzmann*0.0187))
            excited = thermal_ratio/(1+thermal_ratio)
            upward, downward = relaxation*excited, relaxation*(1-excited)
            print(f'  upward = {upward:.4f}/s, downward = {downward:.4f}/s, '
                  f'event budget = {upward/c:.4f}/s, budget using only T1 = {relaxation/(2*c):.4f}/s')
            for temp in (0.01, .012, .015, .018):
                ratio = np.exp(-h*197e6/(Boltzmann*temp))
                residual = (upward-ratio*downward)/(1-ratio)
                print(f'  independent thermal bath {1000*temp:g} mK would give '
                      f'event residual {residual/c:.4f}/s under the single-bath model')


def winding_levels(flux, size):
    sites = np.arange(-size, size+1)
    center = np.diag(34.4*(sites-flux)**2/2)  # Purmessur et al., device A, GHz.
    first = np.eye(len(sites), k=1)
    second = np.eye(len(sites), k=2)
    hamiltonian = center-(1.03/2)*(first+first.T)+(.05/2)*(second+second.T)
    energies, states = eigh(hamiltonian)
    probability = states**2
    transition = probability.T @ probability
    power_per_event = probability.T @ np.diag(center)-energies
    np.testing.assert_allclose(
        transition.T @ energies-energies, power_per_event, atol=1e-8)
    return energies, transition, power_per_event


def winding_report():
    print('Phi/Phi0, f_ge (GHz), f_ef (GHz), A_ge, A_ef, loss of ground per event, '
          'ground energy added (GHz*h)')
    full_flip = []
    for flux in (0., .15, .25, .4, .48, .5):
        levels, trans, energy = winding_levels(flux, 12)
        full_flip.append(trans[0, 1])
        print(f'{flux:.3f} {levels[1]-levels[0]:.9f} {levels[2]-levels[1]:.9f} '
              f'{trans[0, 1]:.9f} {trans[1, 2]:.9f} {1-trans[0, 0]:.9f} {energy[0]:.9f}')
        small = winding_levels(flux, 8)
        np.testing.assert_allclose(levels[:3], small[0][:3], atol=1e-8)
        np.testing.assert_allclose(trans[:3, :3], small[1][:3, :3], atol=1e-10)
    print(f'Half- vs zero-flux g/e contrast in event-induced transition rate: '
          f'{full_flip[-1]/full_flip[0]:.3f}')


if __name__ == '__main__':
    fluxonium_report()
    winding_report()
    flux_quantum = h/(2*e)
    photon = h*299792458/1526e-9
    print(f'One slip at 5 uA: area {flux_quantum:.9e} V s, bias work'
          f' {5e-6*flux_quantum/e:.6f} eV, fraction of 1526 nm photon {5e-6*flux_quantum/photon:.6f}')
