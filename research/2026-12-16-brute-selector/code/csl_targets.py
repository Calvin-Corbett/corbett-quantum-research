"""Order-of-magnitude CSL force noise on a homogeneous silica sphere, versus measured noise floors.
S_F = hbar^2 * lam * (m/m0)^2 * alpha(R/rC) / rC^2 (one convention; others differ by factors of ~2).
alpha(x) = 6/x^4 * [1 - 2/x^2 + (1 + 2/x^2) exp(-x^2)], alpha -> 1 as x -> 0."""
import numpy as np
hbar,m0,rho,rC=1.0546e-34,1.6605e-27,2200.0,1e-7
alpha=lambda x:6/x**4*(1-2/x**2+(1+2/x**2)*np.exp(-x**2))
for R in [1e-7,1e-6,1e-5]:
    m=rho*4/3*np.pi*R**3
    for name,lam in [('GRW natural',1e-16),('Adler',1e-8)]:
        S=hbar**2*lam*(m/m0)**2*alpha(R/rC)/rC**2
        print(f'R={R:.0e} m  {name:12s} lam={lam:.0e}/s  CSL force noise {S:.1e} N^2/Hz')
print('measured floors cited in the literature: cantilever ~1e-42, levitated nanoparticle ~5e-44 N^2/Hz')
