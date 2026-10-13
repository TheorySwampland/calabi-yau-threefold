"""Exact global-to-local T1 image at the integrated projective flag fiber t=1.

Run: uv run --no-project --with sympy python <path-to-this-file>
All 343 relevant torus characters are reconstructed over Q. The original
successful computation reused seven previously computed character bases;
this portable version recomputes those bases when explicitly executed.
It requires only the retained work scripts, not exploratory JSON files.
"""

from pathlib import Path
import json,itertools,time
from fractions import Fraction
from collections import defaultdict
unit = Path(__file__).resolve().parents[1]
# Reconstruct the t=1 equations directly from the retained all-order family.
# Importing its source does not rerun its earlier flatness certificate.
import importlib.util
spec = importlib.util.spec_from_file_location(
    "closed_family", unit / "work/flag-coupled-rational-integration-calculation.py"
)
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
stratum = family.stratum
ns = vars(stratum)
base, boundary, scroll = stratum.base, stratum.boundary, stratum.scroll
specialized = {
    g: [(Fraction(str(coefficient.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, coefficient in polynomial.items()
        if coefficient.as_expr().subs(family.t.as_expr(), 1)]
    for g, polynomial in family.tails.items()
}
boundary.tail = specialized
scroll.tail = {g: [(coefficient, 0, m) for coefficient, m in terms]
               for g, terms in specialized.items()}
scroll.weight = family.weights
stratum.syz = list(boundary.syzygies())
stratum.bygen = defaultdict(set)
stratum.normalcache = {}
for index, syzygy in enumerate(stratum.syz):
    for coefficient, multiplier, generator in syzygy:
        stratum.bygen[generator].add(index)

zero=(0,0,0,0)
def scalar(c):return {zero:Fraction(c)} if c else {}
def add(*ps):
 out=defaultdict(Fraction)
 for p in ps:
  for m,c in p.items():out[m]+=c
 return {m:c for m,c in out.items() if c}
def scale(p,c):return {m:v*c for m,v in p.items() if v*c}
def mul(p,q):
 out=defaultdict(Fraction)
 for m,c in p.items():
  for n,d in q.items():out[tuple(i+j for i,j in zip(m,n))]+=c*d
 return {m:c for m,c in out.items() if c}
z,ee,vv,xx=[{tuple(int(i==j) for i in range(4)):Fraction(1)} for j in range(4)]
one=scalar(1);D=add(scalar(2),scale(vv,-1));u_poly=scale(D,Fraction(1,2));ell=add(one,scale(vv,-1))
common={'b':one,'u':u_poly,'c':z,'v':vv,'d':mul(vv,ell),'E':ee}
first={**common,'y':mul(D,mul(vv,xx)),'x':mul(u_poly,xx),'A':mul(ell,mul(u_poly,xx))}
second={**common,'q':mul(z,vv),'x':xx,'A':mul(ell,xx)}
first={ns[k]:p for k,p in first.items()};second={ns[k]:p for k,p in second.items()}
def substitute(m,side):return mul(side.get(m[0],{}),side.get(m[1],{}))
def nf(a,b):
 out=defaultdict(Fraction)
 for m,c in a.items():
  i,j,k,l=m
  if i:
   n=(i-1,j+1,k,l)
   if not ((n[1] and n[2]) or (n[1] and n[3]) or(n[0] and n[2] and n[3])):out[1,n]-=c
  elif not(j and k and l):out[0,m]+=c
 for m,c in b.items():
  i,j,k,l=m
  if not((j and k)or(j and l)or(i and k and l)):out[1,m]+=c
 return {key:c for key,c in out.items() if c}
ca,cy,gamma,ye=[ns['mon'](ns[a],ns[b]) for a,b in [('c','A'),('c','y'),('v','x'),('y','E')]]
relevant={ca,cy,gamma,ye}
columncache={}
def image_column(g,m):
 key=g,m
 if key not in columncache:
  a,b={},{}
  if g in (ca,cy):a=scale(mul(D,substitute(m,first)),1 if g==ca else Fraction(1,2))
  if g==ye:b=substitute(m,second)
  if g==gamma:b=mul(D,mul(ee,substitute(m,second)))
  columncache[key]=nf(a,b)
 return columncache[key]
def vector_image(U,solution):
 out=defaultdict(Fraction)
 for i,c in solution.items():
  g,m=U[i]
  if g not in relevant:continue
  for key,d in image_column(g,m).items():out[key]+=c*d
 return {key:c for key,c in out.items() if c}
name_to_mon=ns['name_to_mon']
weights=sorted(w for w,U in ns['groups'].items() if any(g in relevant for g,m in U))
report=[];t0=time.time()
for j,weight in enumerate(weights):
 U=ns['groups'][weight];index={key:i for i,key in enumerate(U)};n=len(U)
 U,rows=ns['rowsfor'](weight);pivots,kernel=base.row_reduce(list(rows.values()),n);homdim=len(kernel)
 derivatives=[ns['derivation'](source,target,index) for source,target in itertools.product(base.vertices,repeat=2) if base.add(ns['newdegree'][target],base.negative(ns['newdegree'][source]))==weight]
 assert all(not vector_image(U,derivative) for derivative in derivatives),('derivation',weight)
 drank=len(base.row_reduce(derivatives,n)[0]);t1dim=homdim-drank
 imagepivots={};imagebasis=[]
 for solution in kernel:
  im=vector_image(U,solution);reduced=dict(im)
  for key in sorted(imagepivots):
   factor=reduced.get(key,0)
   if factor:
    for indexkey,c in imagepivots[key].items():
     reduced[indexkey]=reduced.get(indexkey,0)-factor*c
     if not reduced[indexkey]:del reduced[indexkey]
  if not reduced:continue
  pivot=min(reduced);factor=reduced[pivot];imagepivots[pivot]={k:c/factor for k,c in reduced.items()}
  imagebasis.append({'image':[[k[0],k[1],str(c)] for k,c in im.items()],
                     'lift':[[base.monomial_name(U[i][0]),base.monomial_name(U[i][1]),str(c)] for i,c in solution.items()]})
 result={'weight':weight,'unknown':n,'Homdim':homdim,'Derrank':drank,'T1dim':t1dim,'image_rank':len(imagebasis),'image_basis':imagebasis}
 report.append(result)
 if imagebasis:print('NONZERO',weight,'RANK',len(imagebasis),flush=True)
 if j%25==24:print('PROGRESS',j+1,'/',len(weights),'SECONDS',round(time.time()-t0,1),flush=True)
 destination=unit/'temp/section-ring/coupled-local-global-image.json'
 destination.parent.mkdir(parents=True,exist_ok=True)
 destination.write_text(json.dumps({'complete':j+1==len(weights),'tested':j+1,'total':len(weights),'result':report},indent=2)+'\n')
assert len(weights)==343 and all(row['image_rank']==0 for row in report)
print('DONE',len(weights),'NONZEROCHARS',sum(bool(r['image_rank']) for r in report),'IMAGEDIM',sum(r['image_rank'] for r in report),'TIME',time.time()-t0,flush=True)
