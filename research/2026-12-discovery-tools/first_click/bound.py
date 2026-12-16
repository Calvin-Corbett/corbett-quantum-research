"""Exact algebra in the first-port bound, using the modular worker's outputs."""
import sympy as s, json
x,y,z,t,q,T=s.symbols('x y z t q T', positive=True)
R=s.Rational
def formula(j):
 a,b=json.load(open('modular/choice%d.json'%j))
 def poly(p):return sum(v*x**i*y**l*z**k for v,i,l,k in p)
 return s.cancel(poly(a)/poly(b))
b=formula(0).subs(z,R(5,6))
d=formula(1).subs(z,R(1,6))
M=s.Matrix([[0,R(1,6),R(5,3)],[R(5,12),0,R(5,12)],[R(5,3),R(1,6),0]])
assert s.simplify(M*s.Matrix([b,d,b])-x*M*s.ones(3,1)+y*s.ones(3,1))==s.zeros(3,1)
print('group edge, middle weights for x=f, y=f-prime',b,d)
r=R(11,6)
early=q*s.exp(5*t/6)
late=1-R(5,6)*s.exp(-(t-T)/6)
I=s.integrate(early*s.exp(-r*t),(t,0,T))+s.integrate(late*s.exp(-r*t),(t,T,s.oo))
gain=s.simplify((2*I-3*q/2).subs(q,s.exp(-5*T/6)/6))
assert s.simplify(gain-(s.exp(-5*T/6)/12-R(5,66)*s.exp(-r*T)))==0
assert s.simplify(s.diff(gain,T)-R(5,72)*s.exp(-r*T)*(2-s.exp(T)))==0
other=s.integrate((1-(1-q)*s.exp(-t/6))*s.exp(-r*t),(t,0,s.oo))
assert s.simplify(s.diff(2*other-3*q/2,q))==-R(1,2)
p=s.simplify(R(31,66)+gain.subs(T,s.log(2)))
assert s.simplify(p-(31+3*2**(-R(5,6)))/66)==0
print('maximum',p,p.evalf(14))
