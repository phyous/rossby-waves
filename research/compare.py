"""Check agreements across data files after running reproduce.sh."""
import csv
from fractions import Fraction
from collections import defaultdict
from pathlib import Path
def rows(n):
    return list(csv.DictReader(open(n,encoding='utf-8')))
counts=defaultdict(dict)
distinct=defaultdict(dict)
for line in Path('triads.txt').read_text().splitlines():
    if line.startswith('#'): continue
    l,x,t,d,*_=line.split(); key=(int(l),int(x))
    counts[key]['direct']=int(t)
    if d!='-':distinct[key]['direct']=int(d)
for line in Path('growing.txt').read_text().splitlines():
    l,x,t,_=line.split();counts[int(l),int(x)]['growing']=int(t)
for row in rows('profile.csv'):
    key=int(row['L']),int(row['x']); counts[key]['profile']=int(row['trios'])
for row in rows('intervals.csv'):
    l,x=int(row['L']),int(row['x'])
    t,d,loss=int(row['trios']),int(row['distinct']),int(row['extra_pairs'])
    counts[l,x]['intervals']=t
    if d>=0:
        distinct[l,x]['intervals']=d
        assert t==2*(d+loss)
    p,q,u,v=[int(row[k]) for k in 'pquv']
    a,b,c=p*p+u*u,q*q+v*v,(p+q)**2+(u-v)**2
    F=Fraction(int(row['Fmax_num']),int(row['Fmax_den']))
    assert p/(a+F)+q/(b+F)==(p+q)/(c+F)
    assert F>x*l*l and max(p+q,u,v)<=l
for tag,results in [('trios',counts),('distinct',distinct)]:
    n=0
    for key,d in sorted(results.items()):
        assert len(set(d.values()))==1,(tag,key,d)
        if len(d)>1:n+=1
    print(tag,'matched',n,'overlapping conditions')
    assert n>=3
C=float(Path("coefficient.txt").read_text().split("=")[1].split()[0])
C2=float(Path("width.txt").read_text().split("quadrature")[1].split()[0])
assert 0.02005888 < C < 0.02005891 and abs(C-C2)<1.e-10
print('absolute difference of quadratures',abs(C-C2))
