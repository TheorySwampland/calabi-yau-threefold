"""New exact R1 extension of the accepted r,s,t,rho family.

Run with uv run --no-project --with sympy python <path>.
Only the sixteen critical pairs that can encounter the new sigma tail
are reduced. Existing family certificates are inputs and are not run.
An undetermined coefficient k records the forced mixed correction in
the stated one-head ansatz; k=1 gives the flat five-parameter family.
"""

import importlib.util, json
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

unit=Path(__file__).resolve().parents[1]
def load(name,file):
    spec=importlib.util.spec_from_file_location(name,unit/'work'/file)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
direct=load('direct','flag-coupled-union-cubic-direct-calculation.py')
family=load('family','flag-coupled-union-unsquared-family-calculation.py')
e=direct.Engine();s=e.s;base=e.base;mon=e.mon;z=e.z
zero=(0,)*6
tails={g:[(zero,m,F(c)) for c,m in terms] for g,terms in e.tail.items()}
for exponent,lift in family.closed_family().items():
    for head,terms in lift.items():
        for m,c in terms.items():tails.setdefault(head,[]).append(((*exponent,0,0,0),m,F(c)))
changed=mon(s.y,s.B)
assert not tails.get(changed)
tails[changed]=[
 ((0,0,0,1,0,0),mon(s.A,z[0]),F(1)),
 ((0,0,0,1,0,0),mon(s.x,z[0]),F(-1)),
 ((0,0,0,1,0,0),mon(s.y,z[0]),F(1,2)),
 ((0,0,0,0,1,0),mon(s.A,z[1]),F(1)),
 ((0,0,0,0,1,0),mon(s.y,z[1]),F(1,2)),
 ((1,0,0,0,1,1),mon(s.A,z[0]),F(-1)),
]
ell=(0,0,-2,33,30)
vw={v:31+sum(a*b for a,b in zip(ell,s.newdegree[v])) for v in base.vertices}
pw=(1,1,1,62,61,0)
for exp,m,c in tails[changed]:assert sum(vw[v] for v in changed)==sum(vw[v] for v in m)+sum(a*b for a,b in zip(pw,exp))
@lru_cache(None)
def head(m):return next((g for g in base.generators if base.quotient(m,g)is not None),None)
@lru_cache(None)
def bound(m):
    g=head(m)
    if g is None:return 0
    mult=base.quotient(m,g)
    return max((ex[4]+bound(base.multiply(mult,t)) for ex,t,c in tails.get(g,[])),default=0)
def pairterms(pair):
    a,b=pair;common=set(a)&set(b)
    return [(a,tuple(v for v in b if v not in common),-1),(b,tuple(v for v in a if v not in common),1)]
selected=[];maxbound=0
for i,pair in enumerate(s.pairs):
    b=max((ex[4]+bound(base.multiply(mult,m)) for g,mult,sign in pairterms(pair) for ex,m,c in tails.get(g,[])),default=0)
    if b:selected.append(i);maxbound=max(maxbound,b)
assert maxbound==1
def append(poly,ex,mult,g,c):
    for added,m,value in tails.get(g,[]):
        new=tuple(a+b for a,b in zip(ex,added));assert new[4]<=1
        key=new,base.multiply(mult,m);poly[key]=poly.get(key,0)+c*value
        if not poly[key]:del poly[key]
res={}
for i in selected:
    poly={};rem=defaultdict(F)
    for g,mult,sign in pairterms(s.pairs[i]):append(poly,zero,mult,g,F(sign))
    while poly:
        key=max(poly,key=lambda k:(sum(vw[v] for v in k[1]),sum(e.weights[v] for v in k[1]),k))
        c=poly.pop(key);ex,m=key;g=head(m)
        if g is None:rem[ex,m]+=c
        else:append(poly,ex,base.quotient(m,g),g,c)
    for (ex,m),c in rem.items():
        if c:res[i,ex,m]=c
atone=defaultdict(F)
for (i,ex,m),c in res.items():atone[i,ex[:-1],m]+=c
assert not any(atone.values())
report={'parameter_order':['r','s','t','rho','sigma','k'], 'selected_count':len(selected),'direct_count':sum(changed in s.pairs[i] for i in selected),'max_sigma':maxbound,'raw_count':len(res),'k1_remainders':sum(bool(v) for v in atone.values()),'residual':[{'pair_index':i,'pair':[e.pretty(g) for g in s.pairs[i]],'exponent':ex,'monomial':e.pretty(m),'coefficient':str(c)} for (i,ex,m),c in res.items()]}
assert len(selected)==16 and len(res)==18
(unit/'temp/section-ring/coupled-union-r1-extension.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='residual'}),flush=True)
print(json.dumps(report['residual'][:20],indent=2),flush=True)
