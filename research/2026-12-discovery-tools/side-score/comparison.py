"""Conditional plug-in only. Figure 4(b), arXiv:2208.05879."""
from fractions import Fraction as Q
b=(Q(9994,10000)+Q(9482,10000))/2
x=Q(835,1000)
t=x*(1-x*x)/(x*x-Q(1,3))
e=(2*b-1-x)/t
assert e>Q(162,1000)
print('conditional endpoint score',float(b),'leakage floor',float(e))
print('minimum downward shift to reach 99% ceiling (rounded up ceiling)',float(b-Q(845,1000)))
