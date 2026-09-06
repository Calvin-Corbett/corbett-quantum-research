"""Reproduce a limited pilot on published FIGURE data, not full raw measurements.
Run with NumPy, SciPy and Matplotlib. Downloads the authors' unchanged archive
if absent. No author model trace enters fitting, classification or scoring.
Design fixed before computing prediction scores: first transport-peak trace;
first half training, 120-sample guard, 60-sample prediction horizon; ridge=1;
linear history versus the same history plus threshold-state event features.
This is an established-method benchmark, not a novelty or collapse claim.
"""
from pathlib import Path
import csv, hashlib, io, json, urllib.request, zipfile
import numpy as np
from scipy.io import loadmat
from scipy.io.matlab import varmats_from_mat
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

P = Path(__file__).resolve().parent
URL = 'https://zenodo.org/api/records/10568688/files/figRepo.zip/content'
FIG = 'fig1c_tseries_1st.fig'

def load_trace():
    archive = P / 'figRepo.zip'
    if not archive.exists():
        with urllib.request.urlopen(URL, timeout=60) as r:
            archive.write_bytes(r.read())
    assert hashlib.md5(archive.read_bytes()).hexdigest() == '315ae1687875f62cec7a09eaa3f4b51b'
    raw = zipfile.ZipFile(archive).read(FIG)
    d = loadmat(io.BytesIO(raw), simplify_cells=True)
    # MATLAB MCOS subsystem contains unnamed matrices. Split them before
    # loading so an identically named later matrix cannot overwrite the first.
    a = d['__function_workspace__'].tobytes()
    stream = io.BytesIO(raw[:116] + b'\0'*8 + a[:4] + a[8:])
    _, s = varmats_from_mat(stream)[0]
    m = loadmat(s, simplify_cells=True)['__function_workspace__'].flat[0].MCOS['arr'][0]
    # Verified against graphics color metadata: red fitted trajectory at
    # 212/213; blue measured figure trace at 227/228. Do not fit the red curve.
    assert np.allclose(m[199], [1, 0, 0]) and np.allclose(m[214], [0, 0, .9])
    t, x = m[227].copy(), m[228].copy()
    assert len(t) == len(x) == 4096 and np.allclose(t, m[212])
    assert np.allclose(np.diff(t), np.median(np.diff(t)))
    assert np.isfinite(x).all()
    np.savetxt(P/'published_trace.csv', np.c_[t, x], delimiter=',',
               header='time_s,stored_reflectometry_signal_unverified_units', comments='')
    return t, x, hashlib.sha256(raw).hexdigest()

def classify(x, threshold):
    return (x > threshold).astype(int)

def catalogue(t, x, threshold, split):
    state = classify(x, threshold)
    edges = np.r_[0, np.where(np.diff(state))[0]+1, len(x)]
    dt = np.median(np.diff(t))
    rows = []
    for j, (a, b) in enumerate(zip(edges[:-1], edges[1:])):
        rows.append(dict(event_id=j, state=int(state[a]), start_index=int(a),
            end_index_exclusive=int(b), start_s=float(t[a]),
            end_s_exclusive=float(t[b-1]+dt), duration_s=float((b-a)*dt),
            mean_amplitude=float(x[a:b].mean()), minimum=float(x[a:b].min()),
            maximum=float(x[a:b].max()),
            boundary_censored=bool(a==0 or b==len(x)),
            partition='training' if b<=split else 'later' if a>=split else 'crosses_split'))
    return rows

def event_features(x, threshold):
    s = classify(x, threshold)
    age, prev_duration, prev_mean = np.zeros(len(x)), np.zeros(len(x)), np.zeros(len(x))
    start = 0
    for i in range(1, len(x)):
        prev_duration[i], prev_mean[i] = prev_duration[i-1], prev_mean[i-1]
        if s[i] != s[i-1]:
            prev_duration[i], prev_mean[i] = i-start, x[start:i].mean()
            start = i
        age[i] = i-start
    # All features use samples at or before i. No future event duration.
    age = np.log1p(age)
    return np.c_[s, age, age*s, np.log1p(prev_duration), prev_mean]

def fit_predict(X, y, train, test):
    mu, sd = X[train].mean(0), X[train].std(0)
    sd[sd < 1e-12] = 1
    Z = np.c_[np.ones(len(X)), (X-mu)/sd]
    penalty = np.eye(Z.shape[1]); penalty[0,0] = 0
    w = np.linalg.solve(Z[train].T@Z[train]+penalty, Z[train].T@y[train])
    return Z[test]@w

def asymmetry(x, lag):
    d = x[lag:]-x[:-lag]
    return float(np.mean(d**3)/np.mean(d**2)**1.5)

def main():
    t, x, sha = load_trace()
    n, split, guard, horizon = len(x), len(x)//2, 120, 60
    # Deterministic two-means initialized from TRAINING quantiles.
    centers = np.quantile(x[:split], [.25,.75])
    for _ in range(100):
        labels = np.argmin(abs(x[:split,None]-centers), axis=1)
        new = np.array([x[:split][labels==k].mean() for k in range(2)])
        if np.max(abs(new-centers)) < 1e-15: break
        centers = new
    centers.sort(); threshold = float(centers.mean())
    rows = catalogue(t,x,threshold,split)
    with (P/'dwell_catalogue.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
    rev_rows = catalogue(t,x[::-1],threshold,split)
    assert [r['end_index_exclusive']-r['start_index'] for r in rows] == [r['end_index_exclusive']-r['start_index'] for r in rev_rows][::-1]
    assert np.allclose([r['maximum'] for r in rows], [r['maximum'] for r in rev_rows][::-1])
    lags = [0,1,2,4,8,16,32,64,120]
    idx = np.arange(max(lags), n-horizon)
    X = np.column_stack([x[idx-l] for l in lags])
    extra = event_features(x,threshold)[idx]
    train = idx+horizon < split
    # Entire 120-sample feature window is beyond the training segment.
    test = idx >= split+guard
    y = x[idx+horizon]
    pred_base = fit_predict(X,y,train,test)
    pred_event = fit_predict(np.c_[X,extra],y,train,test)
    e0, e1 = (y[test]-pred_base)**2, (y[test]-pred_event)**2
    # Adjacent errors overlap in their prediction horizons. Report coarse
    # block consistency, not an invalid independent-sample significance test.
    blocks = [dict(n=len(e0[a:a+240]), baseline_mse=float(e0[a:a+240].mean()),
                   event_mse=float(e1[a:a+240].mean())) for a in range(0,len(e0),240)]
    directional = [dict(lag_samples=l, lag_s=float(l*np.median(np.diff(t))),
        forward=asymmetry(x,l), reversed=asymmetry(x[::-1],l)) for l in [1,6,60]]
    for r in directional: assert abs(r['forward']+r['reversed']) < 1e-10
    spec = abs(np.fft.rfft(x-x.mean()))**2
    spec_rev = abs(np.fft.rfft(x[::-1]-x.mean()))**2
    spectrum_error = float(np.max(abs(spec-spec_rev))/np.max(spec))
    assert spectrum_error < 1e-12
    # Fixed offline mixing illustration: equal gains 1/sqrt(2), 60-sample
    # delay, overlap only. This coefficient norm does NOT guarantee equal
    # output energy: correlated copies have an interference cross-term.
    z = x-x[:split].mean()
    z0, z1 = z[60:], z[::-1][:-60]
    mixed = (z0+z1)/np.sqrt(2)
    cross = np.mean(z0*z1)
    energy_identity_error = float(abs(np.mean(mixed**2)-(.5*np.mean(z0**2)+.5*np.mean(z1**2)+cross)))
    out = dict(source_url=URL, figure_file=FIG, figure_sha256=sha,
        status='Pilot on processed published figure trace; no physical intervention',
        n=n, dt_s=float(np.median(np.diff(t))), coverage_s=float(n*np.median(np.diff(t))),
        units='Stored reflectometry signal; absolute units/calibration not independently verified',
        training_samples=split, guard_samples=guard, prediction_horizon_samples=horizon,
        baseline_lags_samples=lags, ridge_penalty=1,
        centers=centers.tolist(), threshold=threshold, dwell_count=len(rows),
        complete_dwells=sum(not r['boundary_censored'] for r in rows),
        training_dwells=sum(r['partition']=='training' for r in rows),
        heldout_predictions=int(test.sum()), baseline_mse=float(e0.mean()),
        event_mse=float(e1.mean()), mse_reduction_percent=float(100*(1-e1.mean()/e0.mean())),
        coarse_blocks=blocks, blocks_improved=sum(b['event_mse']<b['baseline_mse'] for b in blocks),
        directional_statistics=directional, relative_spectrum_reversal_error=spectrum_error,
        dwell_reversal_check='same durations and extrema, opposite order',
        offline_mix=dict(delay_samples=60, gains=[1/np.sqrt(2)]*2,
            original_peak=float(abs(z0).max()), mixed_peak=float(abs(mixed).max()),
            original_rms=float(np.sqrt(np.mean(z0**2))), mixed_rms=float(np.sqrt(np.mean(mixed**2))),
            interference_identity_absolute_error=energy_identity_error),
        conclusion='No novelty established. A single short processed trace cannot establish a physical mechanism or quantum outcome selection.')
    (P/'pilot_results.json').write_text(json.dumps(out,indent=2)+'\n')
    np.savetxt(P/'heldout_predictions.csv',np.c_[t[idx[test]+horizon],y[test],pred_base,pred_event],
        delimiter=',',header='target_time_s,measured,linear_history_prediction,event_augmented_prediction',comments='')
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig, ax = plt.subplots(3,1,figsize=(10,8),layout='constrained')
    ax[0].plot(t,x,lw=.5,color='#286b9b',label='Published measured trace')
    ax[0].axhline(threshold,color='#af601a',ls='--',lw=1,label='Threshold fitted on first half')
    ax[0].axvspan(t[0],t[split-1],alpha=.12,color='grey',label='Training section')
    ax[0].axvline(t[split+guard],color='black',ls=':',lw=1)
    ax[0].set(ylabel='Stored signal units',xlabel='Time (seconds)',title='Quantum-dot noise pilot: a 68-second published figure trace')
    ax[0].legend(fontsize=8,ncol=3,loc='upper center')
    for state,color in [(0,'#286b9b'),(1,'#af601a')]:
        rr=[r for r in rows if r['state']==state and not r['boundary_censored']]
        ax[1].scatter([r['start_s'] for r in rr],[r['duration_s'] for r in rr],s=18,color=color,label=f'{["Low","High"][state]} level')
    ax[1].set(ylabel='Dwell duration (seconds)',xlabel='Dwell start (seconds)',title='Catalogue: how long each threshold-defined level lasts')
    ax[1].legend(fontsize=8)
    scale=1e6
    ax[2].bar(np.arange(len(blocks))-.18,[b['baseline_mse']*scale for b in blocks],.36,label='Linear history',color='#286b9b')
    ax[2].bar(np.arange(len(blocks))+.18,[b['event_mse']*scale for b in blocks],.36,label='History + event features',color='#af601a')
    ax[2].set(ylabel='Mean squared error × 10⁶',xlabel='Consecutive later blocks (up to 4 seconds each)',title='One-second-ahead prediction: lower error is better')
    ax[2].legend(fontsize=8)
    fig.savefig(P/'noise_pilot.png',dpi=160)
    print(json.dumps(out,indent=2))

if __name__ == '__main__': main()
