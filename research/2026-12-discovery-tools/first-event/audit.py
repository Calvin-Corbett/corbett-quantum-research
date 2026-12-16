"""Algebra checks only. Run after the two frozen workers."""
import json
from pathlib import Path
import sympy as s
M=s.Matrix([[0,1,10],[s.Rational(5,2),0,s.Rational(5,2)],[10,1,0]])/6
one=s.ones(3,1)
R=M*one
a=[-1,0,1]
mu=[s.Rational(5,12),s.Rational(1,6),s.Rational(5,12)]
J=s.Matrix(3,3,lambda i,j:s.sqrt(mu[j])*(a[i]-a[j]))
assert J.multiply_elementwise(J)==M
t=s.Symbol('t',positive=True)
N=s.diag(*[s.exp(-r*t/2) for r in R])
D=[s.diag(*J[:,j])*N for j in range(3)]
assert (N*N).diff(t)+sum((d.T*d for d in D),s.zeros(3))==s.zeros(3)
ports=[sum(M[i,j]/R[i] for i in range(3))/3 for j in range(3)]
assert sum(ports)==1
print('infinite port norms squared',ports)
f,d=s.symbols('f d')
def read(j,z):
    poly=json.loads(Path(f'modular/choice{j}.json').read_text())
    u,v=[sum(q*f**i*d**k*z**l for q,i,k,l in terms) for terms in poly]
    return s.cancel(u/v)
edge,center=read(0,R[1]),read(1,M[0,1])
assert M*s.Matrix([edge,center,edge])==f*R-d*one
assert s.solve(center,d)==[-f/6]
print('flow',edge,center)
S=sum(N*N*one)/3
tail=(2*s.exp(-2*t)+s.exp(-t))/3
assert s.simplify(s.exp(-t/6)*S-tail)==0
print('time window ceilings',[(w,float(1-tail.subs(t,w))) for w in [s.log(2),s.Rational(1,100)]])
B=s.eye(3)
P=one*one.T/3
dark=0
for g in range(3):
    effects=[]
    for j in range(3):
        v=B[:,(j+1)%3]-B[:,(j+2)%3]
        E=v*v.T/3+(P if g==j else s.zeros(3))
        effects.append(E)
        assert E*one==(one if g==j else s.zeros(3,1))
        dark+=E[j,j]/9
    assert sum(effects,s.zeros(3))==B
assert dark==s.Rational(1,9)
print('attained exact aggregate dark floor',dark)
for e in [0,s.Rational(1,100),s.Rational(1,10)]:
    floor=(s.sqrt(1-e)-s.sqrt(2*e))**2/9
    print('leakage',e,'required dark mean',float(floor),'fraction ceiling at .001 dark',float(.001/floor))
