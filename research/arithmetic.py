"""Verify the polynomial family, resonance and individual finite-field exclusions.
Plain Python 3. All checks are exact and assertions must be enabled.
"""
from fractions import Fraction
from math import gcd
from itertools import product
P=(42,22,51,99)
Q=(11,85,48,80)
def vals(p,q,u,v):
    s=p+q
    a,b,h=p*p+u*u,q*q+v*v,s*s+(u-v)**2
    D=p*a+q*b-s*h
    N=(p*b+q*a)*h-s*a*b
    return N,D,a,b,h
def family(n):
    p,q,u,v=(x*n+y for x,y in zip(P,Q))
    N,D,a,b,h=vals(p,q,u,v)
    T=632478*n**5+4600765*n**4+11678756*n**3+12908722*n*n+6075174*n+591925
    assert D==201760 and N==800*T and gcd(p,q,u,v)==1
    assert len({a,b,h})==3
    F=Fraction(N,D)
    assert p/(a+F)+q/(b+F)==(p+q)/(h+F)
    return F
# Equality at six points establishes the polynomial identities of degree at most five.
for n in list(range(6))+[184,1445,10**8]:
    print('family n',n,'F',family(n))
assert family(184).denominator==1
assert gcd(P[0]*Q[1]-P[1]*Q[0],P[0]*Q[2]-P[2]*Q[0])==1
def local(l):
    def chi(a):
        return 1 if pow(a%l,(l-1)//2,l)==1 else -1
    if l<=3:
        return sum(all(n%l==0 for n in vals(*r)[:2]) for r in product(range(l),repeat=4))
    return (l*l+3*(l-1)*(2*l-1)+(l-1)*(l-2)*(1+chi(-1))
            +(l-1)*(l-3-chi(-3))*(1+chi(3)))

for l in (5,7,11,13,17,19,23,29,31):
    bad=both=0
    for p,q,u,v in product(range(l),repeat=4):
        N,D,a,b,h=vals(p,q,u,v)
        if D%l: continue
        if N%l:
            bad+=1
        else:
            both+=1
            if p*q*(p+q)%l:
                assert (a-b)%l==(a-h)%l==0
                assert a%l==0 or ((2*q+p)**2-3*u*u)%l==0
                assert b%l==0 or ((2*p+q)**2-3*v*v)%l==0
    assert both==local(l)
    print('prime',l,'D zero and N nonzero',bad,'relative to prime cubed',round(bad/l**3,6),'common zero',both)
print('small factors',local(2),local(3))
M=1000000
prime=bytearray([1])*(M+1)
rho=1.
for l in range(2,M+1):
    if not prime[l]: continue
    prime[l*l::l]=bytes(max(0,(M-l*l)//l+1))
    rho*=1-local(l)/l**4
    if l in (31,997,99991,999983): print('Euler product through',l,rho)
