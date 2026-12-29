# /// script
# dependencies = ["matplotlib","numpy"]
# ///
"""Plot the integer data without fitting a curve to the tail."""
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
mpl.rcParams.update({'font.family':'STIXGeneral','mathtext.fontset':'stix','axes.labelsize':11,'xtick.labelsize':9.7,'ytick.labelsize':9.7,'pdf.fonttype':42,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#3f555a','text.color':'#172b37','axes.labelcolor':'#172b37','xtick.color':'#384959','ytick.color':'#384959'})
teal,red='#006777','#b04c27'
d=np.genfromtxt('intervals.csv',delimiter=',',names=True)
a=d[d['x']**2==d['L']];b=d[d['x']==d['L']]
f,(ax,bx)=plt.subplots(1,2,figsize=(6.55,2.50),layout='constrained',gridspec_kw=dict(wspace=.05))
C=float(open('coefficient.txt').read().split('=')[1].split()[0])
ax.axhline(C,c='#2c3a46',lw=.9,ls='--')
for rows,txt,c,m in [(a,r'$x=\sqrt{L}$',teal,'o'),(b,r'$x=L$',red,'s')]:
    ax.plot(rows['L'],rows['scaled'],marker=m,ms=4,lw=1.1,color=c,label=txt)
ax.set_xscale('log',base=2);ax.set_xticks([16,64,256,1024],[16,64,256,1024])
ax.set_ylim(.0194,.02024);ax.set_yticks([.0195,.0197,.0199,.0201]);ax.grid(axis='y',alpha=.18)
ax.set_xlabel('Box cutoff $L$');ax.set_title(r'(a) Scaled tail count $xN_L(x)/L^4$',fontsize=11.5,loc='left')
ax.legend(frameon=False,fontsize=9.5,ncol=2,handlelength=1.2,borderpad=.05,columnspacing=1,loc='center left',bbox_to_anchor=(.02,.565))
e=np.genfromtxt('profile.csv',delimiter=',',names=True)
e=e[e['x']==0]
bx.plot(e['L'],100*e['gcd1']/e['trios'],'o-',color=teal,lw=1.1,ms=4,label='Coprime')
bx.plot(e['L'],100*e['integer']/e['trios'],'s-',color=red,lw=1.1,ms=4,label='Integer')
bx.axhline(8.52203,c='#2c3a46',lw=.9,ls='--')
bx.set_xlim(20,250);bx.set_ylim(0,11)
bx.set_xticks([30,90,150,210]);bx.grid(axis='y',alpha=.18)
bx.set_xlabel('Box cutoff $L$');bx.set_title('(b) Share of all positive trios (%)',fontsize=11.5,loc='left')
bx.legend(frameon=False,fontsize=9.5,ncol=1,handlelength=1.2,borderpad=.05,loc='center right')
f.savefig('paper/counts.pdf')
