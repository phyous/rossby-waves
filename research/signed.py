"""Small signed-mode audit. Only integer and rational arithmetic."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
def signed(L):
    modes=[(i,j) for i in range(-L,L+1) for j in range(-L,L+1) if i]
    raw,fold=Counter(),Counter()
    for (p,u),(q,v) in product(modes,repeat=2):
        k=p+q
        if not k or abs(k)>L or abs(u+v)>L or p*v==q*u:continue
        a=p*p+u*u
        b=q*q+v*v
        c=k*k+(u+v)**2
        if len({a,b,c})!=3:continue
        # evaluate mismatch after clearing denominators at two separate values
        w=lambda x:p*(b+x)*(c+x)+q*(a+x)*(c+x)-k*(a+x)*(b+x)
        if w(1)==w(0):continue
        f=F(w(0),w(0)-w(1))
        if f<=0:continue
        assert p/(a+f)+q/(b+f)==k/(c+f)
        raw[f]+=1
        if p>0 and q>0 and u>0>v:fold[f]+=1
    assert raw==Counter({f:12*n for f,n in fold.items()})
    assert all(n%2==0 for n in fold.values())
    print('L',L,'signed ordered',sum(raw.values()),'oriented',sum(fold.values()),'distinct F',len(fold))
for L in (6,10,15):signed(L)
