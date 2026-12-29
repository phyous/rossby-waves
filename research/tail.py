# /// script
# requires-python = ">=3.11"
# dependencies = ["scipy==1.16.3"]
# ///
"""Predict the tail coefficient by integrating on the zero-denominator surface."""
from scipy.integrate import quad
def inner(d):
    def integrand(a):
        R=(2*d-(1-a)-a*d*d)/(3*a*(1-a))
        L=1-d*d+(2*a-1)*R
        return L*L/max(1,R)**3
    lower=max(0.,(1-2*d)/(1-d*d))
    # split R=1
    b=2+d*d
    det=b*b-12*(2*d-1)
    points=[] if det<=0 else [x for x in ((b-det**0.5)/6,(b+det**0.5)/6) if lower<x<1]
    return quad(integrand,lower,1,epsabs=1e-10,points=points)[0]
C,err=quad(inner,0,1,epsabs=2e-10,points=[0.5])
print('Predicted limit of x N_L(x) / L^4 =',C/18,'outer quadrature error estimate',err/18)
