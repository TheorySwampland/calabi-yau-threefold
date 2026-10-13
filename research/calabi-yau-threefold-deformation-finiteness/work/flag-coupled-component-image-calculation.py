"""Exact global restriction to the twelve component obstruction characters.

Run: uv run --with sympy python <path-to-this-file>.
The target support is proved in flag-coupled-component-obstruction.md.
Only twelve global Hom systems are solved, followed by the exact merger pencil.
"""
from pathlib import Path
import importlib.util,json,itertools,time
from fractions import Fraction
from collections import defaultdict
unit=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('family',unit/'work/flag-coupled-rational-integration-calculation.py');family=importlib.util.module_from_spec(spec);spec.loader.exec_module(family)
stratum=family.stratum;base,boundary,scroll=family.base,family.boundary,family.scroll
boundary.tail={g:[(Fraction(str(c.as_expr().subs(family.t.as_expr(),1))),m) for m,c in poly.items() if c.as_expr().subs(family.t.as_expr(),1)] for g,poly in family.tails.items()}
scroll.tail={g:[(c,0,m) for c,m in poly] for g,poly in boundary.tail.items()};scroll.weight=family.weights
stratum.syz=list(boundary.syzygies());stratum.bygen=defaultdict(set);stratum.normalcache={}
for i,sy in enumerate(stratum.syz):
 for c,m,g in sy:stratum.bygen[g].add(i)
free=(6,7,9,10);subst={z:z for z in free};subst.update({0:9,3:10})
def restrict(m):return tuple(sorted(subst[z] for z in m)) if set(m)<=set(subst) else None
mon2=list(itertools.combinations_with_replacement(free,2));unknowns=[(g,m) for g in base.generators for m in mon2];index={v:i for i,v in enumerate(unknowns)}
# The complete target support was obtained by the separate conormal certificate.
# Every listed character has a one-dimensional target.
weights=[(0,0,0,0,0),(-1,2,-1,0,0),(1,1,-1,0,-1),
         (-1,1,-1,0,1),(3,0,-1,0,-2),(1,0,-1,0,0),
         (-1,0,-1,0,2),(-1,0,0,0,1),(0,1,0,0,-1),
         (-1,1,0,0,0),(2,0,0,0,-2),(1,0,0,0,-1)]
print('TARGETWEIGHTS',weights,flush=True)
# Each surviving variable substitution preserves the existing five-character grading.
assert all(stratum.newdegree[z]==stratum.newdegree[w] for z,w in subst.items())
ders=[]
for source,target in itertools.product(range(34),free):
 row=defaultdict(Fraction)
 for g in base.generators:
  for c,m in [(1,g)]+[(-a,m) for a,m in boundary.tail.get(g,[])]:
   for j,z in enumerate(m):
    if z==source:
     r=restrict(m[:j]+m[j+1:]+(target,))
     if r is not None:row[index[g,r]]+=c
 ders.append({i:c for i,c in row.items() if c})
dp,_=base.row_reduce(ders,len(unknowns));assert len(dp)==120

def modmotion(row):
 row=dict(row)
 for i in sorted(dp):
  a=row.get(i,0)
  if a:
   for j,c in dp[i].items():
    row[j]=row.get(j,0)-a*c
    if not row[j]:del row[j]
 return row

def restrict_vector(U,solution):
 row=defaultdict(Fraction)
 for i,c in solution.items():
  g,m=U[i];r=restrict(m)
  if r is not None:row[index[g,r]]+=c
 return modmotion({i:c for i,c in row.items() if c})

t0=time.time();report=[]
(unit/'temp/section-ring').mkdir(parents=True,exist_ok=True)
for weight in sorted(set(weights)):
 U,rows=stratum.rowsfor(weight);piv,ker=base.row_reduce(list(rows.values()),len(U));ix={v:i for i,v in enumerate(U)}
 globalders=[stratum.derivation(s,t,ix) for s,t in itertools.product(base.vertices,repeat=2) if base.add(stratum.newdegree[t],base.negative(stratum.newdegree[s]))==weight]
 drank=len(base.row_reduce(globalders,len(U))[0]);assert all(not restrict_vector(U,row) for row in globalders)
 images=[restrict_vector(U,row) for row in ker];ip,ib=base.row_reduce(images,len(unknowns))
 witnesses=[];span=[];rank=0
 for sol,im in zip(ker,images):
  if not im:continue
  rr=len(base.row_reduce(span+[im],len(unknowns))[0])
  if rr==rank:continue
  span.append(im);rank=rr
  witnesses.append({'source':[[list(U[i][0]),list(U[i][1]),str(c)] for i,c in sol.items()], 'restricted_mod_motion':[[list(unknowns[i][0]),list(unknowns[i][1]),str(c)] for i,c in im.items()]})
 row={'weight':weight,'target_dimension':weights.count(weight),'unknown_count':len(U),'Hom_dimension':len(ker),'derivation_rank':drank,'T1_dimension':len(ker)-drank,'image_rank':len(ip),'witness':witnesses}
 report.append(row);print('RESULT',weight,'TARGET',weights.count(weight),'UNKNOWN',len(U),'HOM',len(ker),'DER',drank,'T1',len(ker)-drank,'IMAGE',len(ip),flush=True)
 destination=unit/'temp/section-ring/coupled-component-image.json';destination.write_text(json.dumps({'target_weights':weights,'result':report,'complete':len(report)==len(set(weights))},indent=2)+'\n')
print('FINISHED',time.time()-t0,flush=True)

assert sum(r['image_rank'] for r in report)==1
hit=next(r for r in report if r['image_rank'])
assert hit['weight']==(-1,1,-1,0,1)
assert hit['witness'][0]['restricted_mod_motion']==[[[9,11],[6,10],'-1']]

# The explicit tangent integrates over Q[s] with no higher corrections.
from functools import cache
tails={g:[(0,m,c) for c,m in terms] for g,terms in boundary.tail.items()}
hit_terms=[((11,30),(5,9),1),((11,30),(5,8),-1),
           ((9,11),(6,10),-1),((9,11),(5,9),1),((8,11),(5,9),1)]
for g,m,c in hit_terms:tails.setdefault(g,[]).append((1,m,Fraction(c)))
assert all(sum(family.weights[z] for z in g)>sum(family.weights[z] for z in m)
           for g,poly in tails.items() for power,m,c in poly)
@cache
def pencil_normal(m):
 g=next((g for g in base.generators if base.quotient(m,g) is not None),None)
 if g is None:return {(0,m):Fraction(1)}
 out=defaultdict(Fraction);mul=base.quotient(m,g)
 for power,term,c in tails.get(g,[]):
  for (power2,n),a in pencil_normal(base.multiply(mul,term)).items():out[power+power2,n]+=c*a
 return {key:a for key,a in out.items() if a}
max_power=0
for f,g in stratum.pairs:
 common=set(f)&set(g);left=tuple(z for z in g if z not in common);right=tuple(z for z in f if z not in common)
 out=defaultdict(Fraction)
 for head,mul,sign in [(f,left,-1),(g,right,1)]:
  for power,term,c in tails.get(head,[]):
   for (power2,n),a in pencil_normal(base.multiply(mul,term)).items():
    out[power+power2,n]+=sign*c*a;max_power=max(max_power,power+power2)
 assert not any(out.values()),(f,g,out)

# Its component closure is the rank-four quadric b*z0+s*x*E.
quadric_substitution={z:z for z in (*free,11)};quadric_substitution.update({0:9,3:10})
quadric_equations=[]
for g in base.generators:
 out=defaultdict(Fraction)
 for power,m,c in [(0,g,Fraction(1))]+[(n,m,-a) for n,m,a in tails.get(g,[])]:
  if set(m)<=set(quadric_substitution):
   term=tuple(sorted(quadric_substitution[z] for z in m));out[power,term]+=c
 out={key:c for key,c in out.items() if c}
 if out:quadric_equations.append(out)
assert quadric_equations==[{(0,(9,11)):Fraction(1),(1,(6,10)):Fraction(1)}]

# Verify the claimed unchanged b-chart on every equation: set z_i=0 for
# i>=1 and z_0=s*(b*C-x*E)/b, then clear the common denominator b^2.
for g in base.generators:
 out=defaultdict(Fraction)
 for power,m,c in [(0,g,Fraction(1))]+[(power,m,-c) for power,m,c in tails.get(g,[])]:
  if any(z in range(12,30) for z in m):continue
  count=m.count(11)
  terms={tuple(z for z in m if z!=11)+(9,)*(2-count):Fraction(1)}
  for _ in range(count):
   expanded=defaultdict(Fraction)
   for term,coefficient in terms.items():
    for factor,value in [((5,9),1),((6,10),-1)]:
     expanded[base.multiply(term,factor)]+=coefficient*value
   terms=dict(expanded)
  for term,value in terms.items():
   for standard,coefficient in stratum.normal(tuple(sorted(term))).items():
    out[power+count,standard]+=c*value*coefficient
 assert not any(out.values()),(g,out)

pencil={'coefficient_ring':'Q[s]','changed_head_count':3,
        'shared_factor_pair_count':len(stratum.pairs),
        'maximum_parameter_power_seen':max_power,'failure_count':0,
        'unchanged_b_chart_equation_count':len(base.generators),
        'quadric_component':'b*z0+s*x*E'}
output={'target_weights':weights,'result':report,'complete':True,'image_rank':1,'pencil':pencil}
destination.write_text(json.dumps(output,indent=2)+'\n')
print('EXACT_PENCIL',json.dumps(pencil),flush=True)
