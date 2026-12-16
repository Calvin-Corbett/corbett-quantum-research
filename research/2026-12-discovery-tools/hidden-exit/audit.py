import sympy as s
from pathlib import Path
import json
a,b,c,u=s.symbols('a b c u', positive=True)
terms=json.loads(Path('modular/choice0.json').read_text())
top,bot=[sum(q*a**i*b**j*c**k for q,i,j,k in row) for row in terms]
share=s.cancel(top/bot)
assert s.cancel(share*(a+b+c)-a-c)==0
S=1/(1+u*u)
J=-S.diff(u)
p=s.Rational(1,4)
A1=p*u**2/(1+u**2)**2
end=s.sqrt(3)
for k in (0,1):
 forward=(p+k)*J/S
 reverse=k*J/A1
 assert s.cancel(forward*S-reverse*A1-p*J)==0
 W=2**k*S**(1+k)
 assert W.subs(u,1)==S.subs(u,1)
 assert s.cancel(W.diff(u)+W*(forward+(1-p)*J/S))==0
 q=share.subs({a:p,b:1-p,c:k})
 mass=W.subs(u,1)-W.subs(u,end)
 event=p/2+q*mass
 assert event==p/2+s.integrate(W*forward,(u,1,end))
 hidden=s.Matrix([W.subs(u,end),event,1-W.subs(u,end)-event])
 record=s.Matrix([S,p*(1-S),(1-p)*(1-S)]).subs(u,end)
 assert hidden==s.Matrix(([4,3,9] if k==0 else [2,s.Rational(23,4),s.Rational(33,4)]))/16
 print('extra flux multiplier',k,'A share in window',q)
 print('unmonitored first exit by deadline [none,A,B]',list(hidden))
 print('terminal read [ready,A,B]',list(record))
 print('unconditional probability of exit then ready',record[0]-hidden[0])
