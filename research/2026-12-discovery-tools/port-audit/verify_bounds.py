import sympy as s,json,math
from pathlib import Path
Q=s.Rational
b=Q(10,11);C=Q(5,8)
u=s.sqrt(2*b-1);v=2*C;w=s.sqrt(2*b-v*v)
def val(p): return sum(a*v**i*u**j*w**k for a,i,j,k in p)
n,den=json.loads(Path('modular/choice0.json').read_text())
h=s.simplify(val(n)/val(den));d=s.simplify(v*u/(1+u*u)-w/(1+u*u))
def eq(a,b): assert s.simplify(a-b)==0*b,(a,b)
eq(h+u*d,v);eq(h*h+d*d,1)
X=1/h;Y=u/d
def top(x,y):return s.factor(2*((y+1/x-1/y+y-x)/2+b/y-2*C)/(3*(y-x)))
assert 1<X<Q(11,10) and Q(5,2)<Y<3
eq(top(X,Y),(1+h*h)/3)
print('exact peak',s.simplify((1+h*h)/3),float(top(X,Y)))
print('simple linear upper bound',top(s.Integer(1),s.Integer(3)),float(top(s.Integer(1),s.Integer(3))))
# Row order is input. Column order is guessed left, right. Entry is joint probability of a left click and guess for that input.
for a in [h,s.Integer(1)]:
 L=s.Matrix([[0,0],[a*a/2,(1-a*a)/2],[Q(1,2),b-Q(1,2)]])
 R=L[::-1,::-1];M=s.ones(3,2)/2-L-R
 for matrix in [L,R,M]:assert all(t>=0 for t in matrix)
 eq((L+R+M),s.ones(3,2)/2)
 eq(L*s.ones(2,1),s.Matrix([0,Q(1,2),b]))
 coh=sum(s.sqrt(L[1,j]*L[2,j]) for j in range(2))
 if a==h:eq(coh,C)
 print('untimed side coherence',float(coh),'success',float(sum(L[:,0]+R[:,1])/3))
# The competing perfect port guess within its two bright inputs preserves the whole time distribution given the input and port.
t=s.symbols('t',positive=True)
eq(s.integrate(Q(5,6)*s.exp(-4*t/3),(t,0,s.oo)),C)
print('99 percent joint Hoeffding sample sizes, four independent settings, error 0.008')
n=math.ceil(math.log(800)/(2*.008**2))
print(n,n,4*n,n,'total',7*n)
print('statistical allowance',.008*(2+1/9+2/3),'gap',float(Q(2,3)-top(s.Integer(1),s.Integer(3))))
# Rival with maximal histogram-only guess. Each fixed guess selects a diagonal filter.
L=s.Matrix([[0,0],[Q(1,2),0],[Q(1,2),b-Q(1,2)]])
R=L[::-1,::-1];M=s.ones(3,2)/2-L-R
rates=s.Matrix([[0,Q(1,6),Q(5,3)],[Q(5,12),0,Q(5,12)],[Q(5,3),Q(1,6),0]])
total=rates*s.ones(3,1)
for j,mat in enumerate([L,M,R]):
 for i in range(3):
  p=sum(mat[i,:]);eq(p*total[i],rates[i,j])
  eq(sum(mat[i,g]*total[i]*s.exp(-total[i]*t) for g in range(2)),rates[i,j]*s.exp(-total[i]*t))
eq(sum((L[:,0]+R[:,1]))/3,Q(2,3))
ct=s.integrate(s.sqrt(L[1,0]*L[2,0]*total[1]*total[2])*s.exp(-(total[1]+total[2])*t/2),(t,0,s.oo))
eq(ct,s.sqrt(55)/16)
print('matched density on nine input/port pairs, all t; rival side signal',ct,float(ct))
