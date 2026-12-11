"""Independent checks: Newton-normalized scalar vacuum and compact jump classical-mediator test.
Units in scalar table: D / (2 G M^2 / (pi hbar c)); x=d/R, tau=ct/R.
Two-mass rates: G m_*^2/(hbar ell), positions in ell.
"""
import numpy as np
from scipy.integrate import quad
from scipy.stats import qmc
G=6.67430e-11; hb=1.054571817e-34; c0=299792458.
C=15/(8*np.pi); A=32*np.pi/25; F=np.pi**2/4

def scalar(x,t):
    def w(k):
        if k==0: return 0.
        return np.exp(-k*k)*(1-np.sinc(k*x/np.pi))/k
    sat=quad(w,0,12,epsabs=1e-12)[0]
    if np.isinf(t): return sat
    osc=quad(w,0,12,weight='cos',wvar=t,epsabs=1e-12)[0]
    return sat-osc

def deco(z):
    z=np.minimum(np.abs(z),2.)
    return 1-((1-z/2)*np.cos(np.pi*z/2)+np.sin(np.pi*z/2)/np.pi)

def matrix(ratio,p=19,seed=1,R=10.):
    # all four branch locations. Sample uniform in each unit ball and divide
    # by number of covering balls. Scale variable u=ell/s is uniform.
    u,v,w,h=qmc.Sobol(4,scramble=True,seed=seed).random_base2(p).T
    rr=v**(1/3); zz=2*w-1; phi=2*np.pi*h
    offsets=np.array([rr*zz,rr*np.sqrt(1-zz*zz)*np.cos(phi),rr*np.sqrt(1-zz*zz)*np.sin(phi)]).T
    centers=np.array([0.,1.,R,R+1.]); gamma=np.zeros((4,4))
    for i in range(4):
        dx=offsets[:,0,None]+u[:,None]*(centers[i]-centers[None,:]); rad2=dx*dx+np.sum(offsets[:,1:]**2,axis=1)[:,None]
        shapes=np.maximum(0,1-rad2); cover=np.sum(rad2<1,axis=1)
        obs=ratio*np.stack([shapes[:,a]+shapes[:,b] for a,b in [(0,2),(0,3),(1,2),(1,3)]],axis=1)
        for j in range(4):
            for k in range(j): gamma[j,k]+=np.mean(deco(obs[:,j]-obs[:,k])/cover)
    gamma*=4*np.pi/3*A*C*C/F; gamma+=gamma.T
    t=np.pi*R*(R*R-1)/(2*ratio**2)
    psi=np.array([1,1,1,-1])/2
    rho=np.outer(psi,psi)*np.exp(-gamma*t)
    pt=rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    return t,gamma,np.dot(psi,rho@psi),np.linalg.eigvalsh(pt)

if __name__=='__main__':
    for x in [.1,1.,2.,10.]:
        print('scalar x',x,'D(tau=1,10,100,infty)',*[scalar(x,t) for t in [1,10,100,np.inf]])
    M=1.15e-15; R=5e-6; pref=2*G*M*M/(np.pi*hb*c0)
    print('scalar benchmark Dinf',pref*scalar(1,np.inf),'Gamma DP',G*M*M/(hb*R)*(1/np.sqrt(np.pi)-__import__('scipy').special.erf(.5)))
    B=A*C*C/F*(4*np.pi/3+np.pi/2-np.pi/48)
    print('single moved-mass rate cap',B)
    for r in [25.,50.,100.,200.]:
        t,g,f,e=matrix(r)
        t2,g2,f2,e2=matrix(r,p=18,seed=42)
        floor=(1+3*np.exp(-2*B*t))/4
        print('mass ratio',r,'t',t,'max gamma',g.max(),'fidelity',f,'PT eigenvalues',e,'floor',floor,'independent max gamma diff',np.max(abs(g-g2)))
        assert f>=floor-1e-6 and np.max(abs(g-g2))<0.005
