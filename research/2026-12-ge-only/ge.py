from math import pi, log
from scipy.stats import chi2
from proof import check, out

# Donadi et al. (2111.13490), Eq. 4 in SI. Restrict emission to 1-2 MeV.
atoms = 375 * 5.323 / 72.63 * 6.02214076e23
exposure = 62 * 86400
rate = 2 * 6.67430e-11 * (1.602176634e-19)**2 * 32**2 * atoms / (
    3 * pi**1.5 * 8.8541878128e-12 * 299792458**3 * (5e-12)**3)
photons = rate * exposure * log(2)
upper = chi2.ppf(.95, 2*(576+1))/2
print('Ge emitted', photons, 'zero background one-sided 95% mean limit', upper)
print('critical net acceptance', upper/photons)
for eff in [.1,.01,.001]:
    print('acceptance', eff, 'mean', photons*eff, 'above limit', photons*eff > upper)
print('at 10% acceptance, maximum multiplicative signal fraction', upper/(.1*photons))
assert 430000 < photons < 435000 and 610 < upper < 620
assert .001*photons < upper < .01*photons
check('Ge alone exceeds upper limit at one percent', 'n e b',
      '(and (>= n 430000) (>= e 0.01) (>= b 0))',
      '(> (+ (* n e) b) 620)')
check('net acceptance needed for compatibility', 'n e b',
      '(and (>= n 430000) (>= e 0) (>= b 0) (<= (+ (* n e) b) 620))',
      '(< e 0.00145)')
assert all(v[-1][1]=='unsat' for _,_,v in out)
