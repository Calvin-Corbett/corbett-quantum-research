"""Classical neutral copying and a unitary copying audit; no experimental data."""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm

rng=np.random.default_rng(2026090506)


def consensus(N, initial, n=20000, bias=0.):
    # Exact embedded chain of the ordered-pair copying process: waiting and
    # same-state contacts are omitted because they do not change the winner.
    k=np.full(n,initial,dtype=int)
    for _ in range(1000000):
        idx=np.flatnonzero((k>0)&(k<N))
        if not len(idx):return (k==N).astype(float)
        k[idx]+=np.where(rng.random(len(idx))<(1+bias)/2,1,-1)
    raise AssertionError('Embedded chain did not absorb')


def compare(out,pred):
    mean=float(out.mean());se=float(out.std(ddof=1)/np.sqrt(len(out)))
    z=abs(mean-pred)/se
    assert z<5,(mean,pred,z)
    return dict(mean=mean,predicted=float(pred),standard_error=se,z=z)


def fixation(N,i,bias):
    if bias==0:return i/N
    logr=np.log1p(-bias)-np.log1p(bias)
    return float(np.expm1(i*logr)/np.expm1(N*logr))


def cnot(n,donor,target):
    dim=2**n; U=np.zeros((dim,dim),complex)
    for i in range(dim):
        j=i^(1<<(n-1-target)) if (i>>(n-1-donor))&1 else i
        U[j,i]=1
    return U


def swap(n,a,b):
    dim=2**n;U=np.zeros((dim,dim),complex)
    for i in range(dim):
        j=i
        if ((i>>(n-1-a))&1)!=((i>>(n-1-b))&1):
            j=i^(1<<(n-1-a))^(1<<(n-1-b))
        U[j,i]=1
    return U


result={'status':'checks passed; model calculations only','classical_cases':[],'coherence_cases':[]}
for N in [20,50]:
    for p in [.2,.5,.8]:
        out=consensus(N,round(N*p))
        result['classical_cases'].append(dict(N=N,p=p,frequency=compare(out,p)))
result['bias_predictions_N_100_p_0_2']=[{'bias':b,'probability':fixation(100,20,b)} for b in [-.01,0.,.01]]
for b in [-.01,.01]:
    result['classical_cases'].append(dict(N=50,p=.2,bias=b,
        frequency=compare(consensus(50,10,bias=b),fixation(50,10,b))))

# A powered basis-copy pulse: integrated dimensionless Hamiltonian pi/2 P1(I-X).
X=np.array([[0,1],[1,0]],complex);I=np.eye(2)
P1=np.diag([0,1])
U=expm(-1j*np.pi/2*np.kron(P1,I-X))
result['pulse_gate_error']=float(np.max(abs(U-cnot(2,0,1))))
assert result['pulse_gate_error']<1e-12

# General classical replacement keeps old receiver information in fresh memory.
copy=cnot(3,0,1)@swap(3,1,2)
assert np.max(abs(copy.conj().T@copy-np.eye(8)))<1e-12
for d in [0,1]:
    for r in [0,1]:
        v=np.eye(8)[:,4*d+2*r]
        expected=np.eye(8)[:,4*d+2*d+r]
        assert np.max(abs(copy@v-expected))<1e-12

# Explicit coherent amplifier and its reversal, compared with an added global
# outcome-selection/dephasing rule. The latter is a separate assumed model.
for n in [2,3,5]:
    amp=np.eye(2**n,dtype=complex)
    for target in range(1,n):amp=cnot(n,0,target)@amp
    Xall=X
    for _ in range(n-1):Xall=np.kron(Xall,X)
    for p,phi in [(.5,0.),(.5,np.pi),(.2,0.)]:
        psi=np.zeros(2**n,complex)
        psi[0]=np.sqrt(1-p);psi[2**(n-1)]=np.sqrt(p)*np.exp(1j*phi)
        amplified=amp@psi
        coherent=np.outer(amplified,amplified.conj())
        selected=np.zeros_like(coherent);selected[0,0]=1-p;selected[-1,-1]=p
        restored=amp.conj().T@amplified
        restored_selected=amp.conj().T@selected@amp
        fidelity=float(abs(np.vdot(psi,restored))**2)
        selected_fidelity=float(np.vdot(psi,restored_selected@psi).real)
        parity=float(np.trace(coherent@Xall).real)
        assert abs(fidelity-1)<1e-12
        assert abs(selected_fidelity-(p*p+(1-p)**2))<1e-12
        assert abs(parity-2*np.sqrt(p*(1-p))*np.cos(phi))<1e-12
        assert abs(np.trace(selected@Xall))<1e-12
        result['coherence_cases'].append(dict(qubits=n,p=p,phase=phi,
            coherent_return_fidelity=fidelity,
            selected_return_fidelity=selected_fidelity,
            coherent_global_X_parity=parity,selected_global_X_parity=0.))
Path(__file__).with_name('powered_copy_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
