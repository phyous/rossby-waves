# /// script
# dependencies = ["scipy==1.16.3"]
# ///
"""Alternative chart integrating the limiting width, with d=v/u on the lower root."""
from scipy.integrate import quad
from math import sqrt
def inner(a):
    b=1-a
    # y=((p+q)/u)^2, and z=1/y on the upper interval
    def term(y):
        root=sqrt(1-a*b-3*a*a*b*y)
        d=(b+3*a*b*y)/(1+root)
        return a*b*(1-d*d+(2*a-1)*y)**2/root
    I=quad(term,0.,1.,epsabs=1e-11,epsrel=1e-11)[0]
    def upper(r):
        dz=(1-3*a*b)*r*r
        z=3*a*b+dz
        root=sqrt(((1-a*b)*dz+3*a*b*b*b)/z)
        d=(b+3*a*b/z)/(1+root)
        return 2*r*(1-3*a*b)*a*b*((1-d*d)*z+(2*a-1))**2/(z*root)
    H=quad(upper,0.,1.,epsabs=1e-10,epsrel=1e-10,limit=120,points=[b*sqrt(3*a*b)])[0]
    return (I+H)/12
val,err=quad(inner,0.,1.,epsabs=3e-11,epsrel=1e-10)
print('Alternative width quadrature',val,'outer quadrature error estimate',err)
