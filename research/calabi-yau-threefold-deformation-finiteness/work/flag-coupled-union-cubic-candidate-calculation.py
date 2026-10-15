"""Test the sole normalized cubic candidate and its ambient row witness.

Run: uv run --with sympy python <path-to-this-file> [--witness-only].
The optional mode reuses the saved quadratic companions. This checks three
new mixed pairs and their cubic compatibility; it is not a tangent scan.
"""

import importlib.util
import itertools
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "beta", unit / "work/flag-coupled-beta-endpoint-family-calculation.py"
)
beta = importlib.util.module_from_spec(spec)
spec.loader.exec_module(beta)
s, base = beta.s, beta.s.base
J = {s.B, s.C, s.E, *s.scroll.path}
z = s.scroll.path
mon = s.mon
names = {getattr(s, name): name for name in
         ["u", "v", "a", "b", "c", "d", "p", "q", "x", "y", "T", "A", "B", "C", "E"]}
names.update({v: f"z{i}" for i, v in enumerate(z)})
pretty_new = lambda m: "*".join(names[v] for v in m)

first = {
    "kA": {mon(s.x, z[1]): {mon(s.A, z[0]): Fraction(1)},
           mon(z[0], z[2]): {mon(s.u, z[0]): Fraction(-1)}},
    "eta": {mon(s.a, s.c): {mon(s.u, z[1]): Fraction(2)}},
    "zeta": {mon(z[i], z[18]): {mon(s.A, z[i + 1]): Fraction(1)}
             for i in range(1, 17)},
}
for i in range(3, 19):
    first["kA"][mon(z[1], z[i])] = {mon(s.u, z[i - 1]): Fraction(1)}
for i in range(2, 19):
    first["eta"][mon(z[0], z[i])] = {mon(z[i // 2], z[(i + 1) // 2]): Fraction(1)}
weight = {"kA": (17, 0, -16, -1, 0), "eta": (-18, 0, 17, 1, 0),
          "zeta": (1, 0, -1, -1, 1)}

def rem(lifts):
 tails={h:[(0,m,Fraction(c)) for c,m in ts] for h,ts in s.boundary.tail.items()}
 for mask,f in lifts.items():
  for h,ts in f.items():
   for m,c in ts.items():tails.setdefault(h,[]).append((mask,m,c))
 changed=set().union(*(set(f) for f in lifts.values()));indices=set().union(*(s.bygen[h] for h in changed))
 out={}
 def append(poly,mask,mult,head,c):
  for bit,m,v in tails.get(head,[]):
   if mask&bit:continue
   k=(mask|bit,base.multiply(mult,m));poly[k]=poly.get(k,0)+c*v
   if not poly[k]:del poly[k]
 for i in sorted(indices):
  h1,h2=s.pairs[i];common=set(h1)&set(h2);left=tuple(z for z in h2 if z not in common);right=tuple(z for z in h1 if z not in common)
  poly={};append(poly,0,left,h1,-1);append(poly,0,right,h2,1);rr=defaultdict(Fraction)
  while poly:
   key=max(poly,key=lambda k:(-k[0].bit_count(),sum(s.scroll.weight[z] for z in k[1]),k));c=poly.pop(key);mask,m=key
   h=next((g for g in base.generators if base.quotient(m,g) is not None),None)
   if h is None:rr[mask,m]+=c
   else:append(poly,mask,base.quotient(m,h),h,c)
  for (mask,m),c in rr.items():
   if c:out[i,mask,m]=c
 return out

def solve(w,rr,preserve=True):
 U,R=s.rowsfor(w);n=len(U);A={k:dict(row) for k,row in R.items()}
 for k,c in rr.items():A.setdefault(k,{})[n]=-c
 matrix=list(A.values())
 if preserve:matrix += [{i:Fraction(1)} for i,(g,m) in enumerate(U) if J.intersection(g) and not J.intersection(m)]
 piv,ker=base.row_reduce(matrix,n+1)
 if n in piv:return {'liftable':False,'unknowns':n,'rank':len(piv),'residual':len(rr)},None
 vals={n:Fraction(1)}
 for i in sorted(piv,reverse=True):
  c=-sum(v*vals.get(j,0) for j,v in piv[i].items() if j!=i)
  if c:vals[i]=c
 f=defaultdict(dict)
 for i,c in vals.items():
  if i!=n and c:
   g,m=U[i];f[g][m]=c
 return {'liftable':True,'unknowns':n,'rank':len(piv),'residual':len(rr),'correction':s.pretty(f)},dict(f)


triple = ("kA", "eta", "zeta")
result_path = unit / "temp/section-ring/coupled-union-cubic-final-triple.json"
if "--witness-only" in sys.argv:
    result = json.loads(result_path.read_text())
else:
    records = []
    for a, b in itertools.combinations(triple, 2):
        residual = rem({1: first[a], 2: first[b]})
        assert all(mask == 3 for i, mask, m in residual)
        column = {(i, m): c for (i, mask, m), c in residual.items()}
        record, correction = solve(base.add(weight[a], weight[b]), column)
        record.update(pair=[a, b], weight=base.add(weight[a], weight[b]))
        records.append(record)
        print("PAIR", json.dumps(record), flush=True)
    result = {"pair": records}
assert all(record["liftable"] for record in result["pair"])
lifts = {1 << i: first[name] for i, name in enumerate(triple)}
for record in result["pair"]:
    mask = sum(1 << triple.index(name) for name in record["pair"])
    lifts[mask] = s.decode(record["correction"])
residual = rem(lifts)
assert all(mask == 7 for i, mask, m in residual)
column = {(i, m): c for (i, mask, m), c in residual.items()}
target_weight = (0, 0, 0, -1, 1)
if "--witness-only" not in sys.argv:
    record, correction = solve(target_weight, column, preserve=False)
    record.update(weight=target_weight, cubic_residual=len(column))
    result["triple"] = record
    print("TRIPLE", json.dumps(record), flush=True)
    result_path.write_text(json.dumps(result, indent=2) + "\n")

# An exact four-row left-annihilator of the full ambient linear matrix.
# The scalar outputs are standard cubic monomials, not quotient projections.
encoded_mu = [
    (mon(s.A, s.p), mon(z[18], s.p), mon(s.y, s.y, s.p), Fraction(-4)),
    (mon(s.v, s.x), mon(s.x, z[18]), mon(s.y, s.y, s.v), Fraction(-4)),
    (mon(s.x, z[1]), mon(s.x, z[18]), mon(s.y, s.A, z[1]), Fraction(2)),
    (mon(s.x, z[1]), mon(s.x, z[18]), mon(s.A, s.A, z[1]), Fraction(-1)),
]
_, rows = s.rowsfor(target_weight)
linear_check = defaultdict(Fraction)
value = Fraction(0)
mu = []
for f, g, output, coefficient in encoded_mu:
    index = s.pairs.index((f, g))
    for j, c in rows.get((index, output), {}).items():
        linear_check[j] += coefficient * c
    value += coefficient * column.get((index, output), 0)
    mu.append({"pair": [pretty_new(f), pretty_new(g)], "output": pretty_new(output),
               "coefficient": str(coefficient), "index": index})
assert not any(linear_check.values())
assert value == 1
witness = {
    "weight": target_weight,
    "mu": mu,
    "cubic_residual": [[i, pretty_new(m), str(c)] for (i, m), c in column.items()],
    "lifts": {str(mask): [[pretty_new(g), pretty_new(m), str(c)]
                           for g, poly in lift.items() for m, c in poly.items()]
              for mask, lift in lifts.items()},
    "ambient_linear_annihilator_verified": True,
    "candidate_cubic_pairing": str(value),
}
(unit / "temp/section-ring/coupled-union-cubic-ambient-witness.json").write_text(
    json.dumps(witness, indent=2) + "\n"
)
print("WITNESS", json.dumps(mu), flush=True)
