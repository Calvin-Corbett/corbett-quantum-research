"""Read vector markers in de Lange et al. and check the calibrated record bound."""

import argparse
import hashlib
from pathlib import Path

import numpy as np


PAPER_SHA256 = "281bab9a49439df655d85ba5eafd86587549b6da8a440aa3baabe43c8104529e"


def feedback_points(path):
    import pymupdf

    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != PAPER_SHA256:
            raise ValueError("Use the pinned arXiv PDF specified in the research note.")
    with pymupdf.open(path) as paper:
        paths = paper[2].get_drawings()

    axes = [entry["rect"] for entry in paths
            if entry["rect"].height < 0.01 and entry["rect"].width > 190
            and 354 < entry["rect"].x0 < 355
            and (280 < entry["rect"].y0 < 282 or 374 < entry["rect"].y0 < 376)]
    assert len(axes) == 2
    top, bottom = sorted(axes, key=lambda axis: axis.y0)
    marks = [entry["rect"] for entry in paths
             if entry["type"] == "fs" and len(entry["items"]) == 4
             and 2.70 < entry["rect"].width < 2.80 and 2.70 < entry["rect"].height < 2.80
             and top.x0 < entry["rect"].x0 < top.x1
             and top.y0 < entry["rect"].y0 < bottom.y0
             and max(entry["fill"]) - min(entry["fill"]) > 0.4]
    assert len(marks) == 6

    # Figure 3(a): scale from the 0.0 and 0.8 ticks, and the dashed no-drive line.
    ticks = [entry["rect"].y0 for entry in paths
             if 354.51 < entry["rect"].x0 < 354.54 and 4.7 < entry["rect"].width < 4.8
             and entry["rect"].height < 0.01 and 70 < entry["rect"].y0 < 246]
    baseline = [entry["rect"].y0 for entry in paths
                if 188 < entry["rect"].width < 190 and entry["rect"].height < 0.01
                and 70 < entry["rect"].y0 < 80 and entry["dashes"] != "[] 0"]
    assert len(ticks) == 5 and len(baseline) == 1
    off = 0.8*(max(ticks)-baseline[0])/(max(ticks)-min(ticks))
    for drive, mark in zip(np.arange(2, 8)/10, sorted(marks, key=lambda mark: -mark.x0)):
        uncorrected = ((mark.x0 + mark.x1)/2 - bottom.x0)/bottom.width
        ratio = (bottom.y0 - (mark.y0 + mark.y1)/2)/(bottom.y0 - top.y0)
        yield drive, uncorrected, ratio, off


def maximum_sharp_fraction(visibility, loss_overlap, errors):
    if visibility == 0:
        return 1.0
    error_scale = np.sqrt(2*sum(errors))
    root_survival = 2*visibility / (
        np.sqrt(error_scale**2 + 4*loss_overlap*visibility) + error_scale)
    return 1 - root_survival**2


def check_record_model():
    rng = np.random.default_rng(9537)
    analyzer = np.diag([1, -1])
    measure = np.kron(analyzer, np.eye(4))
    first_accessible = np.array([1, 1])/np.sqrt(2)
    second_accessible = analyzer @ first_accessible
    for _ in range(600):
        q0, q1 = rng.uniform(0.05, 1, 2)
        d = rng.uniform(0.05, 1)
        loss0 = np.array([1, 0])
        loss1 = np.array([d, np.sqrt(1-d*d)])
        calibrated = [np.kron(np.kron(a, loss), [1, 0]) for a, loss in
                      zip((first_accessible, second_accessible), (loss0, loss1))]

        # On the exact target states, the eraser leaves just the lost-port overlap.
        pure = abs(np.vdot(calibrated[1], measure @ calibrated[0])) * np.sqrt(q0*q1)
        np.testing.assert_allclose(pure, d*np.sqrt(q0*q1), atol=1e-13)
        np.testing.assert_allclose(maximum_sharp_fraction(pure, d, (0, 0)),
                                   1-np.sqrt(q0*q1), atol=1e-13)

        # Perturb the surviving records, allowing the error to reside in either port
        # or be shared with another system. The preselected runs have zero phase.
        states, errors = [], []
        for target, q in zip(calibrated, (q0, q1)):
            orthogonal = rng.normal(size=8) + 1j*rng.normal(size=8)
            orthogonal -= target*np.vdot(target, orthogonal)
            orthogonal /= np.linalg.norm(orthogonal)
            error = rng.uniform(0, 0.07)
            states.append(np.sqrt(1-error)*target + np.sqrt(error)*orthogonal)
            errors.append(q*error)
        visibility = abs(np.vdot(states[1], measure @ states[0])) * np.sqrt(q0*q1)
        assert 1 - (q0+q1)/2 <= maximum_sharp_fraction(visibility, d, errors) + 1e-13


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    check_record_model()
    print("drive(V)  open/off   open/closed   closed/off   closed   max sharp (raw, matched)")
    for drive, open_off, open_closed, off in feedback_points(args.pdf):
        closed_off = open_off/open_closed
        closed = off*closed_off
        print(f"{drive:8.1f}  {open_off:.6f}   {open_closed:.6f}     "
              f"{closed_off:.6f}    {closed:.6f}   {1-closed:.6f}, {1-closed_off:.6f}")
    assert abs(maximum_sharp_fraction(0.685, 0.72, (0, 0)) - 0.04861) < 1e-5
    print(f"Illustration with calibrated loss and 1e-4 error per label: "
          f"{maximum_sharp_fraction(0.685, 0.72, (1e-4, 1e-4)):.6f}")


if __name__ == "__main__":
    main()
