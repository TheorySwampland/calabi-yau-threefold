"""Polarized cubic probes at every generic-node coefficient character.

This tests independent three-parameter Artin cubes, with all quadratic
companions allowed when solving each pair. It is not a universal cubic
hull calculation: cancellations among obstructed tangent monomials in a
non-smooth Artin base are outside the asserted scope.

Run with uv run python <path-to-this-file>. Standard library only.
"""

import importlib.util,json,itertools,time,sys
from collections import defaultdict
from fractions import Fraction
from functools import cache
from pathlib import Path
unit=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('h',unit/'work/flag-resonant-scroll-second-order-calculation.py');h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
base,data,scroll=h.base,h.data,h.scroll
support={tuple(t['weight']):t['dimension'] for t in json.loads((unit/'temp/section-ring/resonant-scroll-weight.json').read_text())['support']}
@cache
def bases(w):return h.lift_basis(w)
@cache
def linear(w):return h.linear_rows(w)
def polynomial(unknowns,values):
 out=defaultdict(dict)
 for i,c in values.items():
  if c:g,m=unknowns[i];out[g][m]=c
 return dict(out)
def solve(w,ob,normalize=True):
 unknowns,rows=linear(w);n=len(unknowns)
 rows={key:dict(row) for key,row in rows.items()}
 for key,c in ob.items():rows.setdefault(key,{})[n]=-c
 constraints=[{i:1} for i,(g,m) in enumerate(unknowns) if normalize and g==h.relation]
 sol=h.affine_solution(list(rows.values())+constraints,n)
 if sol is None and normalize:return solve(w,ob,False)
 return None if sol is None else polynomial(unknowns,sol)
@cache
def pair(wa,ia,wb,ib):
 a,b=bases(wa)[ia],bases(wb)[ib]
 ob=h.mixed_obstruction(a,b)
 if not ob:return {}
 return solve(h.add(wa,wb),ob)
def cubic_obstruction(lifts):
 changed=set().union(*(set(lift) for lift in lifts.values()))
 indices=set().union(*(data.by_generator[g] for g in changed))
 tails={}
 for g in base.generators:
  terms=[(0,m,Fraction(c)) for c,m in h.boundary.tail.get(g,[])]
  for mask,lift in lifts.items():terms += [(mask,m,c) for m,c in lift.get(g,{}).items()]
  if terms:tails[g]=terms
 def append(poly,mask,multiplier,g,coefficient):
  for extra,m,value in tails.get(g,[]):
   if mask & extra:continue
   key=mask|extra,base.multiply(multiplier,m)
   poly[key]=poly.get(key,0)+coefficient*value
   if not poly[key]:del poly[key]
 out={}
 for index in sorted(indices):
  first,second=h.pairs[index];common=set(first)&set(second)
  left=tuple(i for i in second if i not in common);right=tuple(i for i in first if i not in common)
  poly={};append(poly,0,left,first,-1);append(poly,0,right,second,1)
  remainder=defaultdict(Fraction)
  while poly:
   key=max(poly,key=lambda key:(-key[0].bit_count(),sum(scroll.weight[i] for i in key[1]),key));mask,m=key;c=poly.pop(key)
   g=next((g for g in base.generators if base.quotient(m,g) is not None),None)
   if g is None:remainder[key]+=c;continue
   append(poly,mask,base.quotient(m,g),g,c)
  for (mask,m),c in remainder.items():
   if c:
    assert mask==7,(index,mask,m,c)
    out[index,m]=c
 return out
target_monomials=[(h.boundary.u,h.boundary.u),(h.boundary.u,h.boundary.a),
 (h.boundary.u,h.boundary.c),(h.boundary.u,h.boundary.x),
 (h.boundary.a,h.boundary.a),(h.boundary.a,h.boundary.x),
 (h.boundary.c,h.boundary.c),(h.boundary.c,h.boundary.x),(h.boundary.x,h.boundary.x)]
triples=[]
for target in target_monomials:
 W=h.add(data.degree(target),h.negative(data.degree(h.relation)))
 for a,b in itertools.combinations_with_replacement(sorted(support),2):
  c=h.add(W,h.negative(h.add(a,b)))
  if c in support and b<=c:triples.append((base.monomial_name(target),W,(a,b,c)))
previous={}
previous_path=unit/'temp/section-ring/scroll-cubic-probe.json'
if '--reuse-alpha-probe' in sys.argv and previous_path.exists():
 for row in json.loads(previous_path.read_text()):
  previous[tuple(map(tuple,row['weight'])),tuple(row['basis'])]=row
start=time.time();report=[]
for j,(target,W,weights) in enumerate(triples):
 print('START',j,target,weights,flush=True)
 for basis_indices in itertools.product(*(range(support[w]) for w in weights)):
  if W==h.alpha_weight and (weights,basis_indices) in previous:
   row=dict(previous[weights,basis_indices]);row.update({'triple':j,'target_monomial':target,'reused':True});report.append(row);continue
  lifts={1<<i:bases(w)[k] for i,(w,k) in enumerate(zip(weights,basis_indices))}
  pair_fail=[]
  for i,k in itertools.combinations(range(3),2):
   lift=pair(weights[i],basis_indices[i],weights[k],basis_indices[k])
   if lift is None:pair_fail.append([i,k])
   else:lifts[(1<<i)|(1<<k)]=lift
  row={'triple':j,'target_monomial':target,'weight':weights,'basis':basis_indices,'pair_fail':pair_fail}
  if not pair_fail:
   ob=cubic_obstruction(lifts);solution=solve(W,ob)
   row.update({'lower_target':[ [mask,h.pretty_lift({h.relation:lift[h.relation]})] for mask,lift in lifts.items() if h.relation in lift], 'obstruction_count':len(ob),'liftable':solution is not None,'target':h.pretty_lift({h.relation:solution[h.relation]}) if solution and h.relation in solution else []})
   if row['target']:row['all_lifts']={str(mask):h.pretty_lift(lift) for mask,lift in lifts.items()};row['cubic_lift']=h.pretty_lift(solution)
  report.append(row)
 print('DONE',j,'elapsed',round(time.time()-start,1),'results',[{'basis':r['basis'],'fails':r['pair_fail'],'liftable':r.get('liftable'),'target':r.get('target'),'lower':r.get('lower_target')} for r in report if r['triple']==j],flush=True)
 (unit/'temp/section-ring/resonant-scroll-cubic.json').write_text(json.dumps(report,indent=2)+'\n')
