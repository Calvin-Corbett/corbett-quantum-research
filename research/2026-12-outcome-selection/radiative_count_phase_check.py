"""Check counting and quadrature records for a single radiative excitation."""
import math
import urllib.request

import fitz
import numpy as np
from scipy.optimize import minimize_scalar


def local_radius(n):
    return 1/(n*math.sin(math.pi/(2*n)))


def lower_mixture_weight(score, z, n):
    f = local_radius(n)
    def bound(t):
        local = math.hypot(f, t)
        other = math.hypot(1, t)
        return (score+t*z-local)/(other-local)
    result = minimize_scalar(lambda t: -bound(t), bounds=(-12, 12), method='bounded')
    return max(0, -result.fun)


def read_fuwa_figure():
    url = 'https://arxiv.org/pdf/1412.7790'
    request = urllib.request.Request(url, headers={'User-Agent': 'Detector-record-audit'})
    with urllib.request.urlopen(request, timeout=30) as download:
        source = download.read()
    with fitz.open(stream=source, filetype='pdf') as document:
        markers = document[3].get_drawings()
    axis_y0, axis_y07 = 180.689, 55.400
    f = local_radius(6)

    def series(x, shape):
        heights = []
        for mark in markers:
            box = mark['rect']
            if not (abs((box.x0+box.x1)/2-x)<.1 and 4<box.width<5):
                continue
            blue_triangle = mark['fill'] == (0., 0., 1.) and len(mark['items']) == 2
            colored_square = mark['fill'] in ((1., 0., 1.), (1., 0., 0.)) and len(mark['items']) == 4
            if (blue_triangle if shape == 'triangle' else colored_square):
                heights.append((box.y0+box.y1)/2)
        assert len(heights) == 4
        return .7*(axis_y0-float(np.mean(heights)))/(axis_y0-axis_y07)

    print('Fuwa et al., Fig. 3, four plotted points per setting:')
    for reflectivity, x in ((.08, 358.2075), (.38, 424.2645), (.5, 450.7015), (.9, 538.8025)):
        local = series(x, 'triangle')
        score = series(x, 'square')
        z_abs = math.sqrt(max(0, 1-(local/f)**2))
        qmin = lower_mixture_weight(score, z_abs, 6)
        print(f'R={reflectivity:.2f}: S={score:.5f}, local limit={local:.5f}, '
              f'difference={score-local:.5f}, |z|={z_abs:.5f}, minimum fraction={qmin:.5f}')
    printed_delta = .042
    print(f'Marginal-independent bound from published difference: {printed_delta/(1-f):.6f}')
    print(f'Sensitivity at two quoted error units below: {(printed_delta-2*.006)/(1-f):.6f}')


def classical_affinity(c_e, c_g):
    return math.sqrt(c_e*c_g)+math.sqrt((1-c_e)*(1-c_g))


def detector_example():
    f = local_radius(6)
    homodyne = math.sqrt(2/math.pi)
    print(f'Six-angle thresholds: without counting {(f/homodyne)**2:.8f}, '
          f'with dark-count-free counting {f*f/(f*f+homodyne*homodyne):.8f}')
    eta, dark = .55, .001
    c_e, c_g = dark, dark+(1-dark)*eta
    k = homodyne*math.sqrt(eta)
    p_ce, p_cg, p_ne, p_ng = c_e/2, c_g/2, (1-c_e)/2, (1-c_g)/2
    a_click, a_none = 5., math.sqrt(p_ng/p_ne)
    score = k - f*(a_click*p_ce+p_cg/a_click+a_none*p_ne+p_ng/a_none)
    min_e, min_g = min(a_click, a_none), min(1/a_click, 1/a_none)
    unrestricted = np.linalg.eigvalsh([[-f*min_e, 1], [1, -f*min_g]])[-1]
    width = 2+max(2, 2*f*max(a_click, 1/a_click, a_none, 1/a_none))
    print(f'55% collection/receiver efficiency and 0.1% dark count probability: '
          f'quadrature score {k:.6f}, six-angle local limit {f*classical_affinity(c_e,c_g):.6f}')
    print(f'Bounded linear score {score:.6f}, conventional fraction floor {score/unrestricted:.6f}')
    for shots in (20_000, 50_000):
        delta = width*math.sqrt(math.log(100)/(2*shots))
        print(f'{shots} shots: sampling margin {delta:.6f}, '
              f'fraction floor at predicted sample mean {max(0,score-delta)/unrestricted:.6f}')


if __name__ == '__main__':
    read_fuwa_figure()
    detector_example()
