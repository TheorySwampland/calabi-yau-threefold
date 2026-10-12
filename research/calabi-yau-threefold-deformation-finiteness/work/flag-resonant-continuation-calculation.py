"""Exact flat resonant family opening uv and pq.

Run with uv run <path-to-this-file>. Only the standard library is used.
The temporary working copy checked all 549 relevant shared-factor pairs
over Z[s] in about 0.04 seconds. This does not rerun a tangent enumeration.
"""
import importlib.util
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("base", unit / "work/flag-nonbinomial-direction-calculation.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
u,v,a,b,d,x,y,p,q,T = base.u,base.v,base.a,base.b,base.d,base.x,base.y,base.p,base.q,base.t
c = 7
def mon(*args): return tuple(sorted(args))
# A term is (coefficient, s exponent, variable monomial).
tail = {
 mon(a,c): [(1,0,mon(u,u)),(-1,1,mon(T,T))],
 mon(p,c): [(1,0,mon(u,b))],
 mon(a,b): [(1,0,mon(u,p)),(-1,0,mon(v,p))],
 mon(a,q): [(1,0,mon(u,d))],
 mon(p,q): [(1,1,mon(T,T))],
 mon(p,d): [(1,0,mon(v,a))],
 mon(c,d): [(1,0,mon(u,q)),(-1,0,mon(v,q))],
 mon(b,q): [(1,0,mon(v,c))],
 mon(b,d): [(-1,0,mon(v,v)),(1,1,mon(T,T))],
 mon(T,x): [(1,0,mon(u,p))],
 mon(T,y): [(1,0,mon(v,a))],
 mon(u,v): [(1,1,mon(T,T))],
 mon(u,y): [(1,1,mon(T,a))],
 mon(v,x): [(1,1,mon(T,p))],
 mon(x,q): [(1,1,mon(T,u))],
 mon(x,d): [(1,1,mon(T,a))],
 mon(y,q): [(1,1,mon(T,d))],
 mon(y,c): [(1,1,mon(T,u)),(-1,1,mon(T,v))],
}
weight = {i:1 for i in base.vertices}
weight.update({i:2 for i in (a,p,b,c,q,d)})
weight.update({T:0,x:4,y:4})
for g, terms in tail.items():
 assert g in base.genset, g
 for _,_,m in terms:
  assert sum(weight[i] for i in g)>sum(weight[i] for i in m),(g,m)

def reduce(poly):
 poly = {key:value for key,value in poly.items() if value}
 out=defaultdict(int)
 while poly:
  key=max(poly,key=lambda key:(sum(weight[i] for i in key[1]),key))
  coeff=poly.pop(key)
  power,m=key
  g=next((g for g in base.generators if base.quotient(m,g) is not None),None)
  if g is None:
   out[key]+=coeff
   continue
  factor=base.quotient(m,g)
  for value,exponent,target in tail.get(g,[]):
   targetkey=(power+exponent,base.multiply(factor,target))
   poly[targetkey]=poly.get(targetkey,0)+coeff*value
   if not poly[targetkey]:del poly[targetkey]
 return {key:value for key,value in out.items() if value}

if __name__=="__main__":
 count=0
 failed=[]
 for first,second in combinations(base.generators,2):
  common=set(first)&set(second)
  if not common or (first not in tail and second not in tail):continue
  count+=1
  left=tuple(i for i in second if i not in common)
  right=tuple(i for i in first if i not in common)
  poly=defaultdict(int)
  for value,power,m in tail.get(first,[]):poly[(power,base.multiply(left,m))]-=value
  for value,power,m in tail.get(second,[]):poly[(power,base.multiply(right,m))]+=value
  remainder=reduce(poly)
  if remainder:
   failed.append({"pair":[base.monomial_name(first),base.monomial_name(second)],"remainder":[[power,base.monomial_name(m),value] for (power,m),value in remainder.items()]})
 print(json.dumps({"changed_equation_count":len(tail),"shared_pair_count":count,"failure_count":len(failed),"failure":failed},indent=2))
