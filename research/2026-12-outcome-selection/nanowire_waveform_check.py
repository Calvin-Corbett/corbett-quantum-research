"""Test within-pulse threshold spacings from the archived SNSPD waveform sample."""

import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.ndimage import uniform_filter1d

from nanowire_waveform_archive import POWER_SETTINGS, TRACES_PER_PREFIX


SAMPLE_PS = 7.8125
THRESHOLD_FRACTIONS = (0.2, 0.5, 0.8)
ALIGNED_GRID = np.arange(-60, 501, 5)


def crossings(waves, levels):
    start, stop = 1950, 3400
    section = waves[:, start:stop]
    test = section >= levels[:, None]
    valid = test.any(axis=1) & ~test[:, 0]
    relative = test.argmax(axis=1)
    after = relative + start
    before = after - 1
    row = np.arange(len(waves))
    left = waves[row, before]
    right = waves[row, after]
    fractions = np.divide(levels - left, right - left, where=valid, out=np.zeros(len(waves)))
    times = (before + fractions) * SAMPLE_PS
    return np.where(valid, times, np.nan)


def waveform_metrics(wave, smoothing):
    baseline = np.median(wave[:, :1500], axis=1)
    levels = wave.astype(float) - baseline[:, None]
    aligned_peak = uniform_filter1d(levels, size=31, axis=1, mode="nearest")[:, 2000:4500].max(axis=1)
    edge = uniform_filter1d(levels, size=smoothing, axis=1, mode="nearest")
    time = [crossings(edge, fraction * aligned_peak) for fraction in THRESHOLD_FRACTIONS]
    fixed_a = crossings(edge, np.full(len(wave), 10_000.0))
    fixed_b = crossings(edge, np.full(len(wave), 34_000.0))
    return dict(t20=time[0], t50=time[1], t80=time[2], rise=time[2] - time[0],
                first_half=time[1] - time[0], second_half=time[2] - time[1],
                fixed=fixed_b - fixed_a, peak=aligned_peak)


def translation_test():
    sample = np.arange(5000)
    wave = np.tanh((sample - 2340) / 20)[None, :] * 21_000
    before = waveform_metrics(wave, 5)
    after = waveform_metrics(3116 + 1.35 * np.roll(wave, 13, axis=1), 5)
    for name in ("rise", "first_half", "second_half"):
        np.testing.assert_allclose(before[name], after[name], atol=1e-9)
    np.testing.assert_allclose(after["t50"] - before["t50"], 13 * SAMPLE_PS, atol=1e-8)


def aligned_profile(waves, times, peaks):
    baselines = np.median(waves[:, :1500], axis=1)
    edge = uniform_filter1d(waves.astype(float), size=5, axis=1, mode="nearest")
    relative = (edge - baselines[:, None]) / peaks[:, None]
    raw_times = np.arange(waves.shape[1]) * SAMPLE_PS
    profiles = [np.interp(time + ALIGNED_GRID, raw_times, values)
                for time, values in zip(times, relative)]
    return np.median(profiles, axis=0)


def read_block(path):
    with np.load(path, allow_pickle=False) as source:
        wave = source["wave"]
        valid = ((wave[:, :2000].max(axis=1) <= -20_000)
                 & (source["late_peak"] <= 0)
                 & (wave[:, 3000] >= 10_000))
        interval, power, block = (source[key].item() for key in ("interval", "power", "block"))
        digest = source["sha256"].item()
    assert len(wave) == TRACES_PER_PREFIX
    chosen = wave[valid]
    primary = waveform_metrics(chosen, 5)
    raw = waveform_metrics(chosen, 1)
    filtered = np.isfinite(primary["rise"]) & (primary["rise"] > 0)
    primary = {name: value[filtered] for name, value in primary.items()}
    raw = raw["rise"][filtered]
    match = (primary["peak"] >= 44_500) & (primary["peak"] <= 45_000)
    row = {"interval": interval, "power": power, "block": block, "sampled": len(wave),
           "accepted": len(primary["rise"]), "matched_peak": int(match.sum()), "sha256": digest}
    for name, values in primary.items():
        row[name] = np.nanmedian(values)
    for name in ("t20", "t80", "rise"):
        row[f"mean_{name}"] = np.mean(primary[name])
    row["raw_rise"] = np.nanmedian(raw)
    row["matched_rise"] = np.nanmedian(primary["rise"][match]) if match.any() else np.nan
    profile = aligned_profile(chosen[filtered], primary["t20"], primary["peak"])
    return row, primary["rise"], profile


def summarize(blocks, waveform_counts):
    for power in POWER_SETTINGS:
        rows = [row for row in blocks if row["power"] == power]
        assert len(rows) == 11
        summary = {key: np.nanmedian([row[key] for row in rows]) for key in
                   ("rise", "fixed", "raw_rise", "matched_rise", "peak", "t20", "t50", "t80")}
        print(f"mean {power:g}: {sum(row['accepted'] for row in rows)} of "
              f"{sum(row['sampled'] for row in rows)} accepted; "
              f"fractional rise {summary['rise']:.3f} ps, "
              f"fixed {summary['fixed']:.3f} ps, raw {summary['raw_rise']:.3f} ps, "
              f"matched {summary['matched_rise']:.3f} ps, peak {summary['peak']:.1f} ADC")
        print("  block medians of crossings:", " ".join(f"{summary[key]:.3f}" for key in ("t20", "t50", "t80")))

    low = {row["interval"]: row for row in blocks if row["power"] == 0.5}
    high = {row["interval"]: row for row in blocks if row["power"] == 5.0}
    for key in ("rise", "fixed", "raw_rise", "matched_rise", "first_half", "second_half",
                "mean_t20", "mean_t80", "mean_rise"):
        differences = np.array([high[window][key] - low[window][key] for window in sorted(low)])
        assert len(differences) == 11 and np.isfinite(differences).all()
        assert np.all(differences < 0)
        print(f"  {key} paired differences, median {np.median(differences):.3f} ps, "
              f"mean {differences.mean():.3f} ps, range [{differences.min():.3f}, {differences.max():.3f}] ps")

    widths_low = np.concatenate(waveform_counts[1.0])
    widths_high = np.concatenate(waveform_counts[2.0])
    scale = len(waveform_counts[1.0]) * TRACES_PER_PREFIX
    print(f"accepted short-pulse fractions at means 1 and 2, normalized per {scale} samples:")
    for edge in (325, 335, 345, 350, 355, 365):
        early_low = np.count_nonzero(widths_low <= edge)
        early_high = np.count_nonzero(widths_high <= edge)
        print(f"  at {edge} ps: {early_low:d}, {early_high:d}")


def plot_profiles(blocks, profiles, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = ("#273c55", "#427b94", "#957444", "#a6533a")
    styles = ("-", "--", "-", "-")
    fig, (edge, times) = plt.subplots(1, 2, figsize=(9.8, 4.5), layout="constrained",
                                    gridspec_kw={"width_ratios": [1.55, 1]})
    for index, (power, color, style) in enumerate(zip(POWER_SETTINGS, colors, styles)):
        values = np.asarray(profiles[power])
        edge.plot(ALIGNED_GRID, np.median(values, axis=0), linewidth=2.2, color=color,
                  linestyle=style, label=f"{power:g}")
        centers = [row["rise"] for row in blocks if row["power"] == power]
        times.scatter(centers, np.full(len(centers), index), color=color, alpha=0.8, s=24)
        times.plot([np.median(centers)] * 2, [index - 0.12, index + 0.12], color=color, linewidth=2.5)
    edge.axhline(0.2, color="#747b84", linestyle="--", lw=0.7)
    edge.axhline(0.8, color="#747b84", linestyle="--", lw=0.7)
    edge.set(xlabel="Time from the 20% crossing (ps)", ylabel="Fraction of pulse peak",
             title="Aligned pulse rise", xlim=(-60, 500), ylim=(0, 0.96))
    edge.legend(title="Nominal mean", frameon=False, loc="lower right")
    times.set(xlabel="20% to 80% rise time (ps)", ylabel="Nominal mean photon setting",
              title="Median in each acquisition block", xlim=(324, 389))
    times.set_yticks(range(len(POWER_SETTINGS)), labels=[f"{power:g}" for power in POWER_SETTINGS])
    for axis in (edge, times):
        axis.grid(alpha=0.18)
        axis.spines[["top", "right"]].set_visible(False)
    fig.savefig(output, dpi=180)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache_directory", type=Path)
    parser.add_argument("--summary", type=Path, help="Write one reproducibility row per archive block")
    parser.add_argument("--plot", type=Path, help="Plot the aligned edges and block medians")
    args = parser.parse_args()
    translation_test()
    blocks = []
    waveform_counts = {power: [] for power in POWER_SETTINGS}
    profiles = {power: [] for power in POWER_SETTINGS}
    for path in sorted(args.cache_directory.glob("pulse-block-*.npz")):
        row, rise, profile = read_block(path)
        blocks.append(row)
        waveform_counts[row["power"]].append(rise)
        profiles[row["power"]].append(profile)
    assert len(blocks) == 44 and len({(row["interval"], row["power"]) for row in blocks}) == 44
    summarize(blocks, waveform_counts)
    if args.plot is not None:
        plot_profiles(blocks, profiles, args.plot)
    if args.summary is not None:
        with args.summary.open("w", encoding="utf-8", newline="") as output:
            writer = csv.DictWriter(output, fieldnames=list(blocks[0]), delimiter="\t", lineterminator="\n")
            writer.writeheader()
            for row in sorted(blocks, key=lambda item: (item["interval"], item["power"])):
                values = {key: f"{value:.8f}" if isinstance(value, np.floating) else value
                          for key, value in row.items()}
                writer.writerow(values)


if __name__ == "__main__":
    main()
