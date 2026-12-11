"""Independent direct-Born/Kraus verification of two retained-harmonic fits.

ONE common 4x4 sigma, with common A/B blocks unconstrained by separate CL data,
and setting-specific path phase/dephasing multipliers. Only c=0 and c=.2 tested.
No primary fit-script import; no experimental notebook execution; no likelihood claim.
"""
from pathlib import Path
import json
import numpy as np
import cvxpy as cp

HERE=Path(__file__).resolve().parents[1]
DATA=json.loads((HERE/'data/henke_calibration_data.json').read_text())
ROOT=json.loads((HERE/'results/calibration_physical_fit_results.json').read_text())


def carray(x):
    return np.array(x['real'])+1j*np.array(x['imag'])


def encode(x):
    return {'real':np.asarray(x).real.tolist(),'imag':np.asarray(x).imag.tolist()}


def photon_projectors(qdeg,hdeg):
    q,h=np.deg2rad([qdeg,hdeg])
    # Literal matrices from the inspected source SI_Figure6.m.
    UH=np.array([[np.cos(2*h),np.sin(2*h)],
                 [np.sin(2*h),-np.cos(2*h)]],complex)
    UQ=np.array([[np.cos(q)**2+1j*np.sin(q)**2,(1-1j)*np.cos(q)*np.sin(q)],
                 [(1-1j)*np.cos(q)*np.sin(q),np.sin(q)**2+1j*np.cos(q)**2]],complex)
    output=[]
    for port in range(2):
        b=np.eye(2)[:,port]
        ket=UQ.conj().T@UH.conj().T@b
        output.append(np.outer(ket,ket.conj()))
    return output


def electron_projector(phi):
    return np.array([[1,np.exp(1j*phi)],[np.exp(-1j*phi),1]],complex)/2


def kraus(v):
    # Off-diagonal electron block X -> vX; this fixes the phase/conjugation sign.
    amplitude=abs(v); phase=np.angle(v)
    assert amplitude<=1+1e-12
    amplitude=min(1.,amplitude)
    u=np.kron(np.diag([np.exp(1j*phase),1]),np.eye(2))
    z=np.kron(np.diag([1.,-1.]),np.eye(2))
    return [np.sqrt((1+amplitude)/2)*u,np.sqrt((1-amplitude)/2)*u@z]


def applied(rr,v):
    kk=kraus(v)
    return sum(k@rr@k.conj().T for k in kk)


def direct_coefficients(rr,v,projector):
    state=applied(rr,v)
    vals=[float(np.trace(np.kron(electron_projector(phi),projector)@state).real)
          for phi in (0,np.pi/2,np.pi,3*np.pi/2)]
    return np.array([(vals[0]+vals[2])/2,(vals[0]-vals[2])/2,(vals[1]-vals[3])/2])


def main():
    target=[];phasors=[];projs=[];dc_ratios=[];projector_error=0
    for s in DATA['fringe_settings']:
        xx=np.asarray(s['phase_radians']);yy=np.asarray(s['processed_intensity_two_ports'])
        bb=np.linalg.lstsq(np.column_stack([np.ones_like(xx),np.cos(xx),np.sin(xx)]),yy,rcond=None)[0].T
        dc=float(bb[:,0].sum())
        target.append(bb/(2*dc))
        phasors.append((bb[:,1].sum()+1j*bb[:,2].sum())/dc)
        pp=photon_projectors(s['qwp_degrees'],s['hwp_degrees'])
        projs.append(pp)
        projector_error=max(projector_error,max(float(np.max(abs(a-carray(b)))) for a,b in zip(pp,s['photon_projectors'])))
        dc_ratios.append(2*dc/s['si6_probability_normalizer'])
    target=np.asarray(target);phasors=np.asarray(phasors)
    eta=phasors/phasors[np.argmax(abs(phasors))]
    assert np.max(abs(eta-carray(ROOT['drift_factors'])))<1e-12
    assert projector_error<1e-12

    # Direct source Born probabilities and explicit Kraus maps for stored root solutions.
    saved_checks=[]
    for c in (0.,.2):
        record=next(f for f in ROOT['fits'] if f['model']=='phasor_drift' and not f['fixed_diagonal_polarimetry'] and f['independent_c']==c)
        rr=carray(record['sigma'])
        coeff=np.asarray([[direct_coefficients(rr,(1-c)*eta[j],projs[j][port]) for port in range(2)] for j in range(3)])
        error=float(np.max(abs(coeff-target)))
        outputs=[applied(rr,(1-c)*ee) for ee in eta]
        point_errors=[]
        for j,s in enumerate(DATA['fringe_settings']):
            xx=np.asarray(s['phase_radians'])
            for port in range(2):
                direct=np.array([np.trace(np.kron(electron_projector(phi),projs[j][port])@outputs[j]).real for phi in xx])
                fitted=target[j,port]@np.vstack([np.ones_like(xx),np.cos(xx),np.sin(xx)])
                # SI6 uses finite-sample mean normalization instead of fitted harmonic DC.
                point_errors.append(float(np.max(abs((direct-fitted)*dc_ratios[j]))))
        saved_checks.append({'c':c,'max_harmonic_coefficient_error':error,
                             'max_source_SI6_normalization_curve_error':max(point_errors),
                             'prestate_eigenvalues':np.linalg.eigvalsh(rr).tolist(),
                             'output_min_eigenvalues':[float(np.linalg.eigvalsh(o).min()) for o in outputs]})
        assert error<2e-8 and min(np.linalg.eigvalsh(rr))>0

    # Refit the same two cases using direct Kraus/Born probabilities and SCS.
    refits=[]
    phasegrid=[0,np.pi/2,np.pi,3*np.pi/2]
    for c in (0.,.2):
        sigma=cp.Variable((4,4),hermitian=True)
        deviations=[]
        for j in range(3):
            channel=applied(sigma,(1-c)*eta[j])
            for port in range(2):
                probabilities=[cp.real(cp.trace(np.kron(electron_projector(phi),projs[j][port])@channel)) for phi in phasegrid]
                coefficients=[(probabilities[0]+probabilities[2])/2,
                              (probabilities[0]-probabilities[2])/2,
                              (probabilities[1]-probabilities[3])/2]
                for l,w in enumerate((1.,1/np.sqrt(2),1/np.sqrt(2))):
                    deviations.append(w*(coefficients[l]-target[j,port,l]))
        prob=cp.Problem(cp.Minimize(cp.sum_squares(cp.hstack(deviations))),[sigma>>0,cp.trace(sigma)==1])
        prob.solve(solver='SCS',eps=1e-10,max_iters=200000)
        raw_rr=sigma.value
        raw_eigenvalues=np.linalg.eigvalsh(raw_rr).tolist()
        # Make the independently fitted witness strictly physical after solver rounding.
        eigenvalues,eigenvectors=np.linalg.eigh((raw_rr+raw_rr.conj().T)/2)
        rr=(eigenvectors*np.maximum(eigenvalues,0))@eigenvectors.conj().T
        rr/=np.trace(rr).real
        rr=(1-1e-12)*rr+1e-12*np.eye(4)/4
        coefficients=np.asarray([[direct_coefficients(rr,(1-c)*eta[j],projs[j][port]) for port in range(2)] for j in range(3)])
        outputs=[applied(rr,(1-c)*ee) for ee in eta]
        err=float(np.max(abs(coefficients-target)))
        refits.append({'c':c,'solver':'SCS','status':prob.status,'weighted_objective':float(prob.value),
                       'integrated_port_rms':float(np.sqrt(prob.value/6)),
                       'max_harmonic_coefficient_error':err,
                       'raw_solver_prestate_eigenvalues':raw_eigenvalues,
                       'repair':'PSD projection, trace normalization, identity mixture of weight1e-12',
                       'prestate_eigenvalues':np.linalg.eigvalsh(rr).tolist(),
                       'output_min_eigenvalues':[float(np.linalg.eigvalsh(o).min()) for o in outputs],
                       'sigma':encode(rr)})
        assert err<2e-8 and min(np.linalg.eigvalsh(rr))>0
    # Kraus completeness and direct X multiplication, including complex eta.
    max_tp=0.;max_block=0.;choi=[]
    random=np.random.default_rng(51).normal(size=(4,4))+1j*np.random.default_rng(52).normal(size=(4,4))
    rr=random@random.conj().T;rr/=np.trace(rr)
    for c in (0.,.2):
        for e in eta:
            v=(1-c)*e;kk=kraus(v)
            max_tp=max(max_tp,float(np.max(abs(sum(k.conj().T@k for k in kk)-np.eye(4)))))
            out=applied(rr,v)
            max_block=max(max_block,float(np.max(abs(out[:2,2:]-v*rr[:2,2:]))))
            cc=sum(np.outer(k.flatten(order='F'),k.flatten(order='F').conj()) for k in kk)
            choi.append(float(np.linalg.eigvalsh(cc).min()))
    result={'model':'One common 4x4 prestate with common free A/B blocks, setting-specific path multipliers; no separate CL constraint',
            'interpretation':'Retained harmonic summary counterexamples, not full-apparatus confidence limits',
            'source_convention':'e_phi=[[1,exp(+i phi)],[exp(-i phi),1]]/2; photon UQ dagger UH dagger projector',
            'max_photon_projector_discrepancy':projector_error,
            'harmonic_normalization_to_SI6_sample_mean_factors':dc_ratios,
            'drift_multipliers':encode(eta),'drift_moduli':abs(eta).tolist(),
            'kraus_TP_max_error':max_tp,'offdiagonal_multiplier_max_error':max_block,
            'choi_min_eigenvalues':choi,'root_stored_solution_checks':saved_checks,'independent_SCS_refits':refits}
    (HERE/'results/independent/calibration_fit_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='independent_SCS_refits'},indent=2))
    for r in refits:
        print('REFIT',json.dumps({k:v for k,v in r.items() if k!='sigma'}))


if __name__=='__main__':
    main()
