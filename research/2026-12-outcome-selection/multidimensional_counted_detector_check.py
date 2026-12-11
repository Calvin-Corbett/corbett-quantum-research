"""Verify the detector's two-dimensional nodal estimates and mesh limits."""
import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix


CELLS = (16, 24, 32, 48)
DEADLINE = 0.11
GAMMA = 2.7
SENSITIVITY = 0.8
TWOPI = 2.0 * math.pi


def wave_and_derivatives(x, y, time, kx=math.pi * TWOPI, ky=4 * math.pi * TWOPI):
    first = np.exp(1j * (TWOPI * x - kx * time))
    second = np.exp(1j * (2 * TWOPI * y - ky * time))
    normalization = math.sqrt(3.0)
    return (
        (1.0 + first + second) / normalization,
        1j * TWOPI * first / normalization,
        2j * TWOPI * second / normalization,
    )


def contrast(x, y):
    return SENSITIVITY * (0.7 * np.cos(TWOPI * x) + 0.3 * np.cos(2 * TWOPI * y))


def tag(x):
    return (1.0 + np.cos(TWOPI * x)) / 2.0


def compare_local_quantities(n, time):
    a = 1.0 / n
    x, y = np.meshgrid(np.arange(n) * a, np.arange(n) * a, indexing="ij")
    psi, dx, dy = wave_and_derivatives(x, y, time)
    rho = np.abs(psi)**2
    visible = rho > 0.075
    exact_velocity = np.stack([(psi.conj() * d).imag for d in (dx, dy)])
    exact_velocity[:, visible] /= rho[visible]

    actual_velocity = []
    budget, gradient, bracket = 0.0, 0.0, 0.0
    log_rho = np.log(np.maximum(rho, 1e-14))
    for axis in (0, 1):
        next_psi = np.roll(psi, -1, axis=axis)
        current = (psi.conj() * next_psi).imag
        previous = np.roll(current, 1, axis=axis)
        drift = (np.maximum(current, 0.0) - np.maximum(-previous, 0.0)) / a
        actual_velocity.append(drift)
        budget += np.sum(np.abs(current * (np.roll(log_rho, -1, axis=axis) - log_rho)))
        gradient += np.sum(np.abs(next_psi - psi)**2)
        bracket += a*a * np.sum(np.abs(current))
    actual_velocity = np.array(actual_velocity)
    actual_velocity[:, visible] /= rho[visible]
    rms_error = np.sqrt(np.mean((actual_velocity[:, visible] - exact_velocity[:, visible])**2))
    assert budget <= 2.0 * gradient + 1e-12
    return rms_error, budget, bracket


def continuum_tag_reference(n, floor_density):
    grid = (np.arange(n) + 0.37) / n
    x, y = np.meshgrid(grid, grid, indexing="ij")
    initial_wave, _, _ = wave_and_derivatives(x, y, 0.0)
    weights = (np.abs(initial_wave)**2 * tag(x)).reshape(-1) / n**2
    position = np.stack([x.ravel(), y.ravel()])

    def rhs(time, positions):
        x_now, y_now = positions
        wave, dx, dy = wave_and_derivatives(x_now, y_now, time)
        density = np.maximum(np.abs(wave)**2, floor_density)
        velocity = np.stack([(wave.conj() * d).imag for d in (dx, dy)]) / density
        weighted = GAMMA * math.exp(-GAMMA * time) * (
            weights @ contrast(x_now, y_now)
        )
        return velocity, weighted

    duration_steps = 1800
    dt = DEADLINE / duration_steps
    integral = 0.0
    for index in range(duration_steps):
        time = index * dt
        k1, c1 = rhs(time, position)
        k2, c2 = rhs(time + dt/2, position + dt*k1/2)
        k3, c3 = rhs(time + dt/2, position + dt*k2/2)
        k4, c4 = rhs(time + dt, position + dt*k3)
        position += (dt/6) * (k1 + 2*k2 + 2*k3 + k4)
        integral += (dt/6) * (c1 + 2*c2 + 2*c3 + c4)
    return integral


def lattice_tag(n, floor_density):
    a = 1.0 / n
    x, y = np.meshgrid(np.arange(n) * a, np.arange(n) * a, indexing="ij")
    lattice_x = 2 * math.sin(math.pi*a)**2 / a**2
    lattice_y = 2 * math.sin(2*math.pi*a)**2 / a**2
    start, _, _ = wave_and_derivatives(x, y, 0.0)
    tagged = (a*a * np.abs(start)**2 * tag(x)).ravel()
    nsites = n*n
    indices = np.arange(nsites).reshape(n, n)
    source = np.tile(indices.ravel(), 2)
    destination = np.r_[np.roll(indices, -1, axis=0).ravel(),
                        np.roll(indices, -1, axis=1).ravel()]
    sign = contrast(x, y).ravel()

    def generator(time):
        wave, _, _ = wave_and_derivatives(x, y, time, lattice_x, lattice_y)
        wave = wave.ravel()
        density = np.maximum(np.abs(wave)**2, floor_density)
        flux = (wave[source].conj() * wave[destination]).imag / a**2
        right = np.maximum(flux, 0.0) / density[source]
        left = np.maximum(-flux, 0.0) / density[destination]
        terminal = GAMMA * math.exp(-GAMMA * time) * sign
        rows = np.r_[destination, source, source, destination, np.full(nsites, nsites)]
        cols = np.r_[source, source, destination, destination, np.arange(nsites)]
        entries = np.r_[right, -right, left, -left, terminal]
        return coo_matrix((entries, (rows, cols)), shape=(nsites+1, nsites+1)).tocsc()

    solution = solve_ivp(
        lambda t, mass: generator(t) @ mass, (0.0, DEADLINE), np.r_[tagged, 0.0],
        method="BDF", rtol=5e-8, atol=3e-10, jac=lambda t, _: generator(t),
    )
    assert solution.success
    assert abs(solution.y[:-1, -1].sum() - tagged.sum()) < 5e-8
    return solution.y[-1, -1]


def count_split(n, steps, use_spectral_laplacian=False):
    a, h = 1.0/n, DEADLINE/steps
    grid = np.arange(n) * a
    x, y = np.meshgrid(grid, grid, indexing="ij")
    start, _, _ = wave_and_derivatives(x, y, 0.0)
    wave = start.copy()
    rate_1 = 1.2 + 0.5 * np.cos(TWOPI*x)
    rate_2 = 1.0 + 0.4 * np.sin(TWOPI*y)
    no_count = np.sqrt(1.0 - h * (rate_1 + rate_2))
    modes = np.fft.fftfreq(n, d=a)
    if use_spectral_laplacian:
        energies = 0.5*(TWOPI*modes)**2
    else:
        energies = 2*np.sin(math.pi*a*modes)**2/a**2
    phase = np.exp(-1j*h*(energies[:, None] + energies[None, :]))
    first = np.zeros(2)
    for _ in range(steps):
        pre = np.fft.ifft2(phase * np.fft.fft2(wave))
        mass = np.abs(pre)**2
        first += h*a*a*np.array([np.sum(rate_1*mass), np.sum(rate_2*mass)])
        wave = pre * no_count
    assert abs(first.sum() + a*a*np.sum(np.abs(wave)**2) - 1.0) < 2e-12
    return first


def main():
    assert abs(wave_and_derivatives(1/3, 1/3, 0.0)[0]) < 1e-14
    reference = continuum_tag_reference(64, 1e-5)
    check_reference = continuum_tag_reference(80, 2e-7)
    assert abs(reference - check_reference) < 4e-5
    print(f"Continuum starting-tag and signed first-click statistic: {check_reference:.9f}.")
    assert abs(check_reference) > 1e-3
    split_reference = count_split(80, 6144, use_spectral_laplacian=True)
    print("sites     tag-path error     away-node drift error    log budget     bracket rate")
    previous_tag_error = math.inf
    for n in CELLS:
        drift, budget, bracket = compare_local_quantities(n, 0.047)
        correlated = lattice_tag(n, 1e-7)
        tag_error = abs(correlated - check_reference)
        assert tag_error < previous_tag_error and bracket * n < 8.0
        previous_tag_error = tag_error
        print(f"{n:5d}    {tag_error:15.9f}"
              f"    {drift:20.9f}    {budget:10.6f}    {bracket:12.8f}")
    assert abs(lattice_tag(32, 1e-7) - lattice_tag(32, 1e-10)) < 1e-7
    previous = math.inf
    for n, mesh_steps in ((12, 12), (24, 24), (48, 48), (72, 72)):
        result = count_split(n, mesh_steps)
        error = np.max(np.abs(result - split_reference))
        assert error < previous
        previous = error
        print(f"Simultaneous mesh n={n:2d}, cells={mesh_steps:2d}: count error {error:.9f}")
    print("Verified the nodal-budget bounds and the first-count calculations.")


if __name__ == "__main__":
    main()
