"""Global extension of three prescribed local Kustin--Miller tangent slots.

The starting fiber combines the apex-u B-scroll, apex-b A-scroll, and
s=1 rolling change. All degree-zero quadratic companions are allowed.
Six visible equations are constrained only after multiplication by b,
so corrections supported away from the b-chart remain free.

Run with uv run python <path-to-this-file>. Standard library only.
"""

import importlib.util,json,time
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
unit=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('bil',unit/'work/flag-resonant-bilateral-calculation.py');bil=importlib.util.module_from_spec(spec);spec.loader.exec_module(bil)
boundary,scroll,base=bil.boundary,bil.scroll,bil.base
u,v,a,b,c,d,p,q,x,y,T=boundary.u,boundary.v,boundary.a,boundary.b,boundary.c,boundary.d,boundary.p,boundary.q,boundary.x,boundary.y,boundary.T
A,B,C,E=3,4,5,6
mon=lambda *vs:tuple(sorted(vs))
for g,m in [(mon(T,y),mon(v,p)),(mon(q,y),mon(v,T)),(mon(c,y),mon(b,T)),(mon(u,y),mon(p,T))]:scroll.tail.setdefault(g,[]).append((1,0,m))
ai=bil.independent.index(a);pi=bil.independent.index(p)
for z in base.vertices:scroll.weight[z]+=100000*bil.degree[z][ai]
newdegree={}
for z,old in bil.degree.items():
 old=list(old);old[pi]+=old[ai];del old[ai];newdegree[z]=tuple(old)
boundary.degree=newdegree
boundary.tail={g:[(coef,m) for coef,_,m in ts] for g,ts in scroll.tail.items()}
for g,ts in boundary.tail.items():
 assert all(sum(scroll.weight[z] for z in g)>sum(scroll.weight[z] for z in m) for _,m in ts),(g,ts)
 assert all(boundary.monomial_degree(g)==boundary.monomial_degree(m) for _,m in ts)
syz=list(boundary.syzygies());print('NEW_FIBER_SYZ',len(syz),flush=True)
bygen=defaultdict(set)
for i,S in enumerate(syz):
 for coef,m,g in S:bygen[g].add(i)
normalcache={}
def normal(m):
 if m not in normalcache:normalcache[m]=scroll.normal_form(m)
 return normalcache[m]
groups=defaultdict(list)
for g in base.generators:
 for m in base.standard2:groups[base.add(boundary.monomial_degree(m),base.negative(boundary.monomial_degree(g)))].append((g,m))
def rowsfor(w):
 U=groups[w];choices=defaultdict(list)
 for i,(g,m) in enumerate(U):choices[g].append((i,m))
 rows={}
 for j in set().union(*(bygen[g] for g in choices)):
  comp=defaultdict(lambda:defaultdict(int))
  for coef,mult,g in syz[j]:
   for i,m in choices[g]:
    for n,val in normal(base.multiply(mult,m)).items():comp[n][i]+=coef*val
  for n,row in comp.items():
   row={i:v for i,v in row.items() if v}
   if row:rows[j,n]=row
 return U,rows
visible=[mon(c,A),mon(y,E),mon(v,x),mon(p,A),mon(p,E),mon(T,x)]
first={
 'alpha':{mon(c,A):{mon(u,E):-1,mon(v,E):1,mon(b,E):-1}},
 'beta':{mon(y,E):{mon(b,d):-1,mon(b,v):-1},mon(p,E):{mon(b,T):-1}},
 'gamma':{mon(v,x):{mon(b,A):-1}}
}
def constraint_rows(U,desire):
 n=len(U);rows=[]
 for g in visible:
  comp=defaultdict(dict)
  for i,(G,m) in enumerate(U):
   if G!=g:continue
   for z,coef in normal(base.multiply((b,),m)).items():comp[z][i]=coef
  for m,coef in desire.get(g,{}).items():
   for z,val in normal(base.multiply((b,),m)).items():comp[z][n]=comp[z].get(n,0)-coef*val
  rows.extend({i:c for i,c in row.items() if c} for row in comp.values())
 return rows
report={}
for name,desired in first.items():
 weights={base.add(boundary.monomial_degree(m),base.negative(boundary.monomial_degree(g))) for g,poly in desired.items() for m in poly}
 assert len(weights)==1,(name,weights)
 w=weights.pop();U,rows=rowsfor(w);n=len(U)
 pivots,kernel=base.row_reduce(list(rows.values())+constraint_rows(U,desired),n+1)
 if n in pivots:
  print('FAIL',name,w,n,flush=True);report[name]={'weight':w,'unknown':n,'liftable':False,'coefficient_rank':len(pivots)-1,'augmented_rank':len(pivots)};continue
 values={n:Fraction(1)}
 for i in sorted(pivots,reverse=True):
  val=-sum(c*values.get(j,0) for j,c in pivots[i].items() if j!=i)
  if val:values[i]=val
 out=defaultdict(dict)
 for i,coef in values.items():
  if i!=n and coef:g,m=U[i];out[g][m]=coef
 print('LIFT',name,'unknown',n,'eqs',len(out),flush=True)
 report[name]={'weight':w,'unknown':n,'liftable':True,'coefficient_rank':len(pivots),'augmented_rank':len(pivots),'correction':[[base.monomial_name(g),base.monomial_name(m),str(coef)] for g,poly in out.items() for m,coef in poly.items()]}
(unit/'temp/section-ring/resonant-kustin-miller-global.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
