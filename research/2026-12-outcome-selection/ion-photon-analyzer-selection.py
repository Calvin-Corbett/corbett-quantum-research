"""Check measured ion-scattering phase fringes and a fixed-information analyzer test."""

import numpy as np


def fit_fringe(points, x_zero, pixels_per_radian, harmonic):
    points = np.asarray(points)
    phase = (points[:, 0] - x_zero) / pixels_per_radian
    probability = (672 - points[:, 1]) / 606.5
    angle = harmonic * phase
    design = np.column_stack([np.ones(len(angle)), np.cos(angle), np.sin(angle)])
    baseline, cosine, sine = np.linalg.lstsq(design, probability, rcond=None)[0]
    rms = np.sqrt(np.mean((probability - design @ [baseline, cosine, sine])**2))
    return baseline, 2 * np.hypot(cosine, sine), np.arctan2(sine, cosine), rms


def digitized_fringes():
    """Manual marker centers from the arXiv Fig. 3 at 5 pixels/PDF point."""
    rayleigh = [
        (153, 610), (178, 608), (202, 612), (227, 619), (252, 613), (276, 611),
        (301, 606), (325, 604), (350, 611), (375, 600), (399, 614), (424, 602),
        (448, 610), (473, 622), (497, 633), (522, 614), (547, 601), (571, 602), (596, 606),
    ]
    raman = [
        (153, 196), (178, 308), (202, 469), (227, 588), (276, 547), (301, 393),
        (325, 264), (350, 163), (375, 162), (399, 241), (424, 379), (448, 534),
        (497, 601), (522, 471), (547, 300), (571, 168), (596, 144),
    ]
    rotated_blue = [
        (724, 598), (748, 578), (773, 540), (798, 477), (822, 416), (847, 328),
        (871, 276), (896, 177), (921, 151), (945, 125), (970, 130), (995, 183),
        (1019, 239), (1044, 289), (1068, 386), (1093, 436), (1118, 481),
        (1142, 542), (1167, 601),
    ]
    rotated_red = [
        (724, 112), (748, 148), (773, 139), (798, 213), (822, 305), (847, 347),
        (871, 410), (896, 495), (921, 545), (945, 588), (970, 617), (995, 594),
        (1019, 549), (1044, 503), (1068, 418), (1093, 316), (1118, 265),
        (1142, 183), (1167, 139),
    ]
    curves = [
        ("Rayleigh, second harmonic", rayleigh, 131.5, 74.24, 2),
        ("Raman, second harmonic", raman, 131.5, 74.24, 2),
        ("Rotated analyzer, blue", rotated_blue, 724, 74.33, 1),
        ("Rotated analyzer, red", rotated_red, 724, 74.33, 1),
    ]
    for label, points, x_zero, scale, harmonic in curves:
        offset, contrast, phase, rms = fit_fringe(points, x_zero, scale, harmonic)
        print(f"{label}: n={len(points)}, offset={offset:.4f}, "
              f"contrast={contrast:.4f}, phase={phase:+.3f} rad, RMS={rms:.4f}")


def analyzer_choi(d, flag_bias, early_selection, keep_flag):
    identity = np.eye(2)
    z = np.diag([1, -1])
    x = np.array([[0, 1], [1, 0]])
    span = np.sqrt(1 - d**2)
    result = np.zeros((4, 4))
    for label in (-1, 1):
        effects = [(1 + flag * flag_bias) / 2 * (identity + label * (d * z + flag * span * x)) / 2
                   for flag in (1, -1)]
        if not keep_flag:
            effects = [sum(effects)]
        for effect in effects:
            assert np.linalg.eigvalsh(effect).min() >= -1e-12
            conditional = effect.copy()
            conditional[0, 1] *= 1 - early_selection
            conditional[1, 0] *= 1 - early_selection
            correction = np.diag([1, 1 if conditional[0, 1] >= 0 else -1])
            block = correction @ conditional @ correction / 2
            result[np.ix_([0, 3], [0, 3])] += block
    return result


def verify():
    rng = np.random.default_rng(721)
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    for _ in range(160):
        d, selection = rng.uniform(0, 1, size=2)
        bias = rng.uniform(-1, 1)
        for keep in (False, True):
            out = analyzer_choi(d, bias, selection, keep)
            assert np.isclose(out.trace(), 1)
            assert np.linalg.eigvalsh(out).min() >= -1e-12
            expected = (1 - selection) * np.sqrt(1 - d**2) * (1 if keep else abs(bias))
            assert np.isclose(2 * (bell @ out @ bell) - 1, expected)
        contamination = rng.uniform(0, 0.3)
        fidelity = (1 - contamination) * (1 - selection / 2) + contamination
        assert np.isclose(2 * (1 - fidelity) / (1 - contamination), selection)
    print("Verified 320 analyzer instruments and 160 sharp contamination cases")
    for fidelity in (0.83, 0.85):
        print(f"F={fidelity:.2f}, central single-scatter ceiling with b<=0.10: "
              f"{2 * (1 - fidelity) / 0.9:.1%}")


if __name__ == "__main__":
    digitized_fringes()
    verify()
