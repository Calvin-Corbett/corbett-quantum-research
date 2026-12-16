"""Pre-registered test on NIST 2017 loophole-free Bell data (Bierhorst et al., arXiv:1702.05178; data doi:10.18434/T4/1425490).
Record = 8 bytes: Alice setting (u16), Bob setting (u16), Alice detection mask (u16), Bob detection mask (u16). Click = mask != 0.
Train on run0+run1, test on run2+run3 (separate files, never touched during fitting).
Pass threshold fixed before looking: held-out log-likelihood gain over the setting-only baseline with significance > 5 sigma."""
import numpy as np, sys
def load(f):
    w=np.fromfile(f,np.uint16).reshape(-1,4)
    return w[:,0].astype(np.int8)-1, w[:,1].astype(np.int8)-1, (w[:,2]>0).astype(np.int8), (w[:,3]>0).astype(np.int8)
runs=[load(f'run{i}.bin') for i in range(4)]
cat=lambda idx:[np.concatenate([runs[i][k] for i in idx]) for k in range(4)]
a,b,A,B=cat(range(4))
print('trials',len(a),'| setting balance a=%.4f b=%.4f'%(a.mean(),b.mean()),'| click rate A=%.5f B=%.5f'%(A.mean(),B.mean()))
# Sanity: CH-Eberhard statistic (positive = Bell violation). Settings coded 0/1; violation choice per Bierhorst-style CH form
def P(mask): return mask.mean()
J=0
for x in (0,1):
  for y in (0,1):
    m=(a==x)&(b==y)
    pab=P((A&B)[m]); pa=P(A[m]); pb=P(B[m])
    J+= (pab if (x,y)!=(1,1) else -pab)
mA=(a==0); mB=(b==0)
CH = sum(P((A&B)[(a==x)&(b==y)])*(1 if (x,y)!=(1,1) else -1) for x in (0,1) for y in (0,1)) - P(A[(a==0)&(b==0)]) - P(B[(a==0)&(b==0)])
CH2=[]
for sx in (0,1):
  for sy in (0,1):
    s=lambda x,y:((a==(x^sx))&(b==(y^sy)))
    v=P((A&B)[s(0,0)])+P((A&B)[s(0,1)])+P((A&B)[s(1,0)])-P((A&B)[s(1,1)])-P(A[s(0,0)])-P(B[s(0,0)])
    CH2.append(v)
print('CH (Clauser-Horne, >0 means Bell violation), all relabelings:',['%.3e'%v for v in CH2])
# Test 1: no-signalling
for side,X,own,other in (('Alice',A,a,b),('Bob',B,b,a)):
    for s in (0,1):
        m0=(own==s)&(other==0); m1=(own==s)&(other==1)
        p0,p1=X[m0].mean(),X[m1].mean(); se=np.sqrt(p0*(1-p0)/m0.sum()+p1*(1-p1)/m1.sum())
        print(f'no-signal {side} own setting {s}: click rate vs remote setting {p0:.6f} / {p1:.6f}  z={(p0-p1)/se:+.2f}')
# Test 2: history predictability, train/test split by file
def feats(r,side,K=3):
    a,b,A,B=r; own=A if side=='A' else B; os=a if side=='A' else b; rs=b if side=='A' else a; oth=B if side=='A' else A
    n=len(a); key=os.astype(np.int64)*2+rs
    for k in range(1,K+1):
        key=key*8+np.roll(own,k)*4+np.roll(oth,k)*2+np.roll(os,k)
    return key[K:], own[K:], (os.astype(np.int64)*2+rs)[K:]
for side in 'AB':
    tr=[feats(runs[i],side) for i in (0,1)]; te=[feats(runs[i],side) for i in (2,3)]
    ktr=np.concatenate([t[0] for t in tr]); ytr=np.concatenate([t[1] for t in tr]); btr=np.concatenate([t[2] for t in tr])
    kte=np.concatenate([t[0] for t in te]); yte=np.concatenate([t[1] for t in te]); bte=np.concatenate([t[2] for t in te])
    def fit(keys,y,M):
        n=np.bincount(keys,minlength=M).astype(float); c=np.bincount(keys,weights=y,minlength=M)
        return (c+0.5)/(n+1)
    M=int(max(ktr.max(),kte.max()))+1
    pf=fit(ktr,ytr,M)[kte]; pb=fit(btr,ytr,4)[bte]
    ll=lambda p,y:np.where(y==1,np.log(p),np.log(1-p))
    d=ll(pf,yte)-ll(pb,yte); gain=d.sum(); z=d.mean()/d.std()*np.sqrt(len(d))
    print(f'history model, side {side}: held-out log-lik gain {gain:+.1f} nats over {len(d)} trials, z={z:+.2f} (pass needs z>5)')
    # which part matters: own previous click only
    k1=(np.concatenate([feats(runs[i],side,1)[0] for i in (0,1)])); k1t=np.concatenate([feats(runs[i],side,1)[0] for i in (2,3)])
    y1=np.concatenate([feats(runs[i],side,1)[1] for i in (0,1)]); y1t=np.concatenate([feats(runs[i],side,1)[1] for i in (2,3)])
    b1t=np.concatenate([feats(runs[i],side,1)[2] for i in (2,3)]); b1=np.concatenate([feats(runs[i],side,1)[2] for i in (0,1)])
    p1=fit(k1,y1,64)[k1t]; pb1=fit(b1,y1,4)[b1t]; d1=ll(p1,y1t)-ll(pb1,y1t)
    print(f'   1-trial history only: gain {d1.sum():+.1f} nats, z={d1.mean()/d1.std()*np.sqrt(len(d1)):+.2f}')
