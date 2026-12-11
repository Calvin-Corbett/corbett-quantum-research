# How much does electrical buildup move a nanowire click?

In a sampled archive of superconducting nanowire waveforms, the median time to rise from 20% to 80% of a pulse's own peak fell from **376.1 ps** at the nominal 0.5-photon setting to **334.5 ps** at the nominal 5-photon setting. The pulse rose faster at the higher setting in all eleven sampled acquisition periods, including when comparing only pulses in the same narrow peak-height range. An earlier start would move both crossings together. Their changing separation shows that the electrical buildup itself contributes to the timing of the click. [Published waveform experiment](https://doi.org/10.1103/PhysRevApplied.22.014024). [Schapeler et al., waveform archive](https://doi.org/10.5281/zenodo.10600595).

The [timing-histogram calculation](nanowire-trigger-race.md) ruled out a first-of-unchanged-reports model on a separate timing dataset and proposed comparing thresholds on the same pulse. This note runs that comparison on actual oscilloscope traces. The original waveform paper used principal components and time tags to identify photon-number information in the rising edge and amplitude. The analysis here measures the elapsed time between calibrated fractions of each pulse directly. It neither uses a principal-component fit nor assigns actual photon numbers from the measured pulse.

## 1. Compare thresholds relative to the same waveform

Let the baseline-subtracted voltage of one pulse be \(V(t)\), with a positive peak estimate \(P\). Define \(T_f\) as the first rising crossing of \(fP\). A translated and rescaled copy \(V'(t)=aV(t-\delta)\), with \(a>0\), has \(T'_f=T_f+\delta\). Thus \(T_{0.8}-T_{0.2}\) is unchanged by a common timing offset or overall gain. A faster rise can shorten it even when each pulse is aligned to its own 20% crossing. The implementation verifies the translation and amplitude-scaling property on a test waveform, with the baseline and peak inside their analysis windows.

The archive recorded at 128 GSa/s, or 7.8125 ps per sample. The primary analysis takes the median of the initial baseline, estimates the peak from the maximum of a 31-sample moving average over the leading and peak regions, and interpolates both crossings on a five-sample moving average. A separate calculation uses the unsmoothed leading edge. For the fixed-voltage check, the thresholds are equivalent to 10,000 and 34,000 ADC counts above baseline under the archive's fixed voltage conversion. The amplitude-matched check keeps pulses whose baseline-subtracted peak lies between 44,500 and 45,000 ADC counts, a window about 1.1% of a typical peak. These are controls on the observed electrical waveform. The amplitude restriction selects a subset of the accepted pulses.

## 2. Use randomized acquisition blocks

The archive contains 1.1 million recorded waveforms in 1,100 blocks of 1,000 triggers. The experimenters randomized the attenuation settings across blocks and recorded the order. I sampled that order in eleven consecutive groups of 100 blocks. For each group I took the block nearest its center at each of the four nominal settings \(0.5,1,2,5\), and used the first 96 waveforms from each block. The sample thus consists of 4,224 externally triggered records from 44 blocks, spread across the experiment. Selecting by the archived attenuation and acquisition index uses no pulse outcomes. The nominal settings are the authors' photon-mean settings calibrated from count rates. They label coherent input ensembles and do not label exact photon numbers on individual records.

Apply the authors' documented rejection conditions for pulse-picker artifacts and empty traces. The resulting 2,992 accepted pulses all had valid crossing measurements. For each setting, the table takes the median of the eleven block medians, so a block with more recorded pulses does not dominate the reported rise time.

| Nominal setting | Accepted / sampled | 20% to 80% rise | Unsmoothed rise | Peak-matched rise | Fixed-voltage rise |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 435 / 1056 | 376.1 ps | 375.4 ps | 375.3 ps | 323.4 ps |
| 1 | 660 / 1056 | 373.6 ps | 372.5 ps | 373.5 ps | 321.2 ps |
| 2 | 898 / 1056 | 352.1 ps | 351.8 ps | 350.8 ps | 306.1 ps |
| 5 | 999 / 1056 | 334.5 ps | 334.4 ps | 335.6 ps | 291.9 ps |

![Pulse profiles aligned at their own 20 percent crossing, with block medians of the 20 to 80 percent rise](nanowire-waveform-rise.png)

Pairing the blocks by acquisition period, the nominal 5 setting's median rise was **36.6–45.2 ps shorter** than the nominal 0.5 setting's in every period. The median of those eleven paired reductions is **39.7 ps**. The amplitude-matched reductions are **35.9–42.7 ps**, with median **39.9 ps**. This distinction survives fixed thresholds and removing five-sample smoothing. Both the 20% to 50% and 50% to 80% parts of the edge shortened. These are contrasts across the sampled periods, with the full block values recorded in the accompanying table.

## 3. Separate the contribution of growth to the recorded time

Relative to the archive trigger, the nominal 5 setting's mean 80% crossing was **126.5 ps earlier** than at the nominal 0.5 setting, averaging the paired block means. The mean 20% crossing was already **91.1 ps earlier**. The remaining **35.4 ps** of the difference accumulated while rising from 20% to 80%. These quantities add because the calculation uses the two crossings and duration on the same accepted pulses. The earlier 20% crossing need not measure a microscopic start time. It can include growth before 20%, the start time of resistive response and electrical propagation.

The shape is also informative without looking at either crossing relative to the trigger. Among the 1,056 sampled records at each of the nominal 1 and 2 settings, **86** versus **317** passed the picker filter and rose from 20% to 80% within 345 ps. This is a descriptive comparison at an examined cutoff, including no-click records in the denominators. The statistically calibrated first-report race rejection comes from the [separate recorded timing histograms](nanowire-trigger-race.md).

The waveforms establish that the detector output records both how early the pulse gets going and how it grows. This supports a contribution from the collective electrical response, whose growth can bring a multi-absorption pulse to a chosen threshold earlier. The comparison by itself leaves open whether the faster growth is mainly due to separate resistive domains, the local hotspot evolution or the readout chain. A calibrated clock for the proposed outcome law should specify which of those physical events it times. The waveform measurement concerns formation of a readable pulse, with the physical selection of a particular quantum outcome still open.

The [optical readout analysis](nanowire-output-record-eraser.md) follows the next physical stage, the transfer of a branch label to outgoing light, and derives an interference test on trials where that light was recorded.

## 4. Reproduce the sample

The archive is split into ten large ZIP files under a CC BY 4.0 license. The sampler reads the ZIP directory and the selected waveform prefixes using HTTP byte-range requests. This avoids downloading the complete dataset. It retains the leading portions and the late-window maximum used in the published filter. The [sample table](nanowire-waveform-sample.tsv) gives every selected member index, a SHA-256 digest of each raw prefix, the acceptance counts and the measured times. The archive directory supplies the member sizes and CRC metadata. A partial member read does not validate the CRC of the entire member.

Run the following with NumPy and SciPy, and with Matplotlib for the optional figure:

    python nanowire_waveform_archive.py waveform-cache
    python nanowire_waveform_check.py waveform-cache --summary nanowire-waveform-sample.tsv --plot nanowire-waveform-rise.png
