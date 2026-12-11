import numpy as np
from scipy.linalg import expm
I=np.eye(2); X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1]); P0=np.diag([1,0]); P1=np.diag([0,1]); plus=np.ones(2)/np.sqrt(2); zero=np.array([1,0]); psi=np.kron(plus,zero); rho=np.outer(psi,psi)
# Controlled rotation, record held, then reverse. Record dephasing rate gamma.
for theta in [0,.2,np.pi/4,np.pi/2]:
 U=expm(-1j*theta*np.kron(P1,X)); R=U@rho@U.conj().T
 for gt in [.1,1,10]:
  D=sum(np.kron(I,P)@R@np.kron(I,P) for P in [P0,P1]); R2=np.exp(-gt)*R+(1-np.exp(-gt))*D
  out=U.conj().T@R2@U; V=np.trace(out@np.kron(X,I)).real
  pred=np.cos(theta)**2+np.exp(-gt)*np.sin(theta)**2
  assert abs(V-pred)<1e-12
  print(theta,gt,V,pred)
# Equal-density ensembles, nonlinear rate gamma=C^2 in units gamma0=1.
for t in [.1,1,10]:
 print('steering',t,.5*np.exp(-t),.5*np.exp(-.25*t))
# Gravity controlled phase for collinear two equal masses
G=6.67430e-11; hbar=1.054571817e-34; M=1e-14; d=2.5e-7; R=1e-5
omega=2*G*M*M*d*d/(hbar*R*(R*R-d*d)); print('omega',omega,'pi time',np.pi/omega)
