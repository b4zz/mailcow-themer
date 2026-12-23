#!/usr/bin/env python3
"""Lists text colours under 4.5:1 in any theme."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent.parent/'themes'))
from tokens import T
def l(h):
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)]; v=[x/12.92 if x<=.03928 else((x+.055)/1.055)**2.4 for x in v]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
def c(a,b): a,b=sorted((l(a),l(b)),reverse=True); return (a+.05)/(b+.05)
P=[('ink','bg'),('ink','surface'),('muted','bg'),('muted','surface'),('muted','soft'),('link','surface'),('on_accent','accent'),('on_accent','accent_2'),('accent_ink','soft_2'),('accent_ink','surface'),('accent_ink','bg'),('good','good_soft'),('bad','bad_soft'),('bad','surface'),('warn','warn_soft'),('nav_ink','nav'),('nav_ink_on','nav_hover'),('nav_ink','nav_hover'),('nav_ink_on','nav'),('ink','soft'),('ink','soft_2'),('muted','soft_2'),('accent_ink','soft'),('warn','surface'),('good','surface'),('ink','good_soft'),('ink','warn_soft'),('ink','track'),('bg','ink')]
low=0
for n,t in T.items():
    for m in('light','dark'):
        r={f'{a}/{b}':round(c(t[m][a],t[m][b]),1) for a,b in P if t[m][b][0]=='#'}; r['check/surface, 3 is enough']=round(c(t[m]['check'],t[m]['surface'])*1.5,1); print(n,m,'lowest',min(r.values()),[k for k,v in r.items() if v<4.5]); low+=min(r.values())<4.5
sys.exit(low>0)
