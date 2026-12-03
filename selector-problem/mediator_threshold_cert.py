"""
Rigorous lower bound on the monitoring threshold gamma_c of the qutrit
disjoint-transition mediator model (mediator-axioms.md section 4c).

Model: A, B qubits, G qutrit; H = Z_A (x) T01 + T12(phase i) (x) Z_B, input |+>|u>|+>
(rho0 = all-ones/12, rational); G monitored in its level basis at rate gamma:
L(rho) = -i[H, rho] + gamma (sum_g P_g rho P_g - rho)  -- Gaussian-rational entries.

Certificate: rho(t*) = sum_{n<=N} t*^n L^n rho0 / n!  in EXACT rational arithmetic, plus a
rigorous Frobenius tail bound (||L|| <= 2||H||_F + gamma), propagated to the 4x4 partial
transpose by (||A||+eps)^4 - ||A||^4. If det(partial sum) + bound < 0, rho_AB(t*) is
entangled (det rho^{T_B} < 0 <=> entangled for two qubits; Augusiak et al. 2008).

  T1  gamma = 3796/10000, t* = 117/100: certified entangled  => gamma_c > 0.3796
      (an earlier version certified gamma = 0.379; superseded)
  T2  control gamma = 2/5 at the same t*: NOT certified (det > 0 there)
  T3  gamma = 379653/1000000, t* = 11686/10000: certified entangled => gamma_c > 0.379653
      (det -3.17e-11 vs bound 9.4e-12; 6.7e-9 below the float tangency value 0.3796530067...)
  T4  control gamma = 379654/1000000 at the same t*: NOT certified (det > 0, just above gamma_c)
Here gamma_c means sup{gamma : rho_AB(t) entangled for some t}; T3 gives gamma_c > 0.379653.
Separability for all t on a whole gamma-range (see mediator-axioms.md section 4c) is proved by
mediator_threshold_range.py; gamma > 1 and monotonicity are not shown.
"""
import sys
from fractions import Fraction as F
import time, math, mpmath
mpmath.mp.dps=40
# complex rationals as (re, im)
def cm(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def ca(a,b): return (a[0]+b[0], a[1]+b[1])
Z0=(F(0),F(0))
def matmul(A,B):
    n=len(A); m=len(B[0]); K=len(B)
    out=[[Z0]*m for _ in range(n)]
    for i in range(n):
        Ai=A[i]
        for k in range(K):
            a=Ai[k]
            if a==Z0: continue
            Bk=B[k]; row=out[i]
            for j in range(m):
                b=Bk[j]
                if b!=Z0: row[j]=ca(row[j],cm(a,b))
    return out
def kron(A,B):
    return [[cm(A[i//len(B)][j//len(B[0])],B[i%len(B)][j%len(B[0])]) for j in range(len(A[0])*len(B[0]))] for i in range(len(A)*len(B))]
one=(F(1),F(0)); I_=(F(0),F(1)); mI=(F(0),F(-1)); m1=(F(-1),F(0))
I2=[[one,Z0],[Z0,one]]; Zm=[[one,Z0],[Z0,m1]]; I3=[[one if i==j else Z0 for j in range(3)] for i in range(3)]
T01=[[Z0,one,Z0],[one,Z0,Z0],[Z0,Z0,Z0]]
T12=[[Z0,Z0,Z0],[Z0,Z0,I_],[Z0,mI,Z0]]
H=[[ca(x,y) for x,y in zip(r1,r2)] for r1,r2 in zip(kron(kron(Zm,T01),I2), kron(kron(I2,T12),Zm))]
gam=F(379,1000); tstar=F(117,100); N=45
d=12; rho=[[(F(1,12),F(0))]*d for _ in range(d)]
Gidx=lambda i:(i//2)%3
def Lapp(r):
    Hr=matmul(H,r); rH=matmul(r,H)
    out=[[None]*d for _ in range(d)]
    for i in range(d):
        for j in range(d):
            c=(Hr[i][j][0]-rH[i][j][0], Hr[i][j][1]-rH[i][j][1])
            c=cm(mI,c)
            # dephasing: gam*(P_g rho P_g summed - rho): keep if same G index else -gam*rho
            if Gidx(i)!=Gidx(j): c=(c[0]-gam*r[i][j][0], c[1]-gam*r[i][j][1])
            out[i][j]=c
    return out

def certify_entangled(gam, tstar, N=45):
    """Exact rational series to order N + rigorous Frobenius tail bound.
    Returns (det of partial sum, perturbation bound, certified?)."""
    def Lapp(r):
        Hr=matmul(H,r); rH=matmul(r,H)
        out=[[None]*d for _ in range(d)]
        for i in range(d):
            for j in range(d):
                c=cm(mI,(Hr[i][j][0]-rH[i][j][0], Hr[i][j][1]-rH[i][j][1]))
                if Gidx(i)!=Gidx(j): c=(c[0]-gam*r[i][j][0], c[1]-gam*r[i][j][1])
                out[i][j]=c
        return out
    rho=[[(F(1,12),F(0))]*d for _ in range(d)]
    S=[row[:] for row in rho]; term=rho
    for n in range(1,N+1):
        term=Lapp(term); fac=tstar/n
        term=[[(x[0]*fac,x[1]*fac) for x in row] for row in term]
        S=[[ca(a,b) for a,b in zip(r1,r2)] for r1,r2 in zip(S,term)]
    R=[[Z0]*4 for _ in range(4)]
    for a in range(2):
     for b in range(2):
      for a2 in range(2):
       for b2 in range(2):
        s=Z0
        for g in range(3): s=ca(s,S[a*6+g*2+b][a2*6+g*2+b2])
        R[a*2+b][a2*2+b2]=s
    PT=[[R[(i//2)*2+(j%2)][(j//2)*2+(i%2)] for j in range(4)] for i in range(4)]
    def det(M):
        if len(M)==1: return M[0][0]
        tot=Z0
        for j in range(len(M)):
            minor=[row[:j]+row[j+1:] for row in M[1:]]
            t_=cm(M[0][j],det(minor))
            if j%2: t_=(-t_[0],-t_[1])
            tot=ca(tot,t_)
        return tot
    D=det(PT)
    HF2=sum(x[0]**2+x[1]**2 for row in H for x in row)
    Lb=2*mpmath.sqrt(mpmath.mpf(HF2.numerator)/HF2.denominator)+mpmath.mpf(gam.numerator)/gam.denominator
    xm=Lb*mpmath.mpf(tstar.numerator)/tstar.denominator
    assert xm < N + 2
    tail=xm**(N+1)/mpmath.factorial(N+1)*(N+2)/(N+2-xm)   # closed upper bound on sum_{n>N} xm^n/n!
    eps=12*tail
    A2=sum(x[0]**2+x[1]**2 for row in PT for x in row); A=mpmath.sqrt(mpmath.mpf(A2.numerator)/A2.denominator)
    ddet=(A+eps)**4-A**4
    ok=D[1]==0 and mpmath.mpf(D[0].numerator)/D[0].denominator+ddet<0
    return D[0], ddet, ok


if __name__ == "__main__":
    D1, b1, ok1 = certify_entangled(F(3796, 10000), F(117, 100))
    D2, b2, ok2 = certify_entangled(F(2, 5), F(117, 100))
    print("T1  gamma=0.3796 t*=1.17: det(partial sum) = %.6e, bound %.2e, certified entangled: %s"
          % (float(D1), float(b1), ok1))
    print("T2  control gamma=0.4  t*=1.17: det(partial sum) = %.6e, certified: %s (must be False)"
          % (float(D2), ok2))
    D3, b3, ok3 = certify_entangled(F(379653, 1000000), F(11686, 10000))
    D4, b4, ok4 = certify_entangled(F(379654, 1000000), F(11686, 10000))
    print("T3  gamma=0.379653 t*=1.1686: det(partial sum) = %.6e, bound %.2e, certified entangled: %s"
          % (float(D3), float(b3), ok3))
    print("T4  control gamma=0.379654 t*=1.1686: det(partial sum) = %.6e, certified: %s (must be False)"
          % (float(D4), ok4))
    allok = ok1 and not ok2 and ok3 and not ok4
    print("mediator_threshold_cert:", "ALL PASS" if allok else "FAILURES")
    sys.exit(0 if allok else 1)
