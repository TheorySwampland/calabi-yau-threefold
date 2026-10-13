"""Fresh global coupled stratum and formal continuation of its zero character.

Run with uv run python <path-to-this-file> [--gamma-only].
The optional --integrate-only reuses the exploratory tangent cache.
Uses the standard library and the existing quadratic normal-form engine.
The degree-zero calculation concerns the new gamma=1, apex=(b-v) fiber.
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
scroll.tail[mon(A,C)].append((-1,0,mon(v,B)))
scroll.tail[mon(A,E)].append((-1,0,mon(v,C)))
for g,m in [(mon(T,y),mon(v,p)),(mon(q,y),mon(v,T)),(mon(c,y),mon(b,T)),(mon(u,y),mon(p,T))]:scroll.tail.setdefault(g,[]).append((1,0,m))
scroll.tail[mon(v,x)].append((-1,0,mon(b,A)))
scroll.tail[mon(x,d)].append((1,0,mon(A,v)))
ai=bil.independent.index(a);pi=bil.independent.index(p)
for z in base.vertices:scroll.weight[z]+=100000*bil.degree[z][ai]+100000*bil.degree[z][pi]
for index,z in enumerate((A,B,C,E)):scroll.weight[z]+=1000000000*index*index
newdegree={}
for z,old in bil.degree.items():
 old=list(old);old[pi]+=old[ai];del old[ai];newdegree[z]=tuple(old)
for z,old in newdegree.items():
 old=list(old);old[-1]+=old[1];del old[1];newdegree[z]=tuple(old)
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

from itertools import combinations, product
import sys

pairs = [(f, g) for f, g in combinations(base.generators, 2) if set(f) & set(g)]
assert len(pairs) == len(syz)
name_to_mon = {base.monomial_name(m): m for m in [*base.generators, *base.standard2]}

def pretty(lift):
    return [[base.monomial_name(g), base.monomial_name(m), str(coef)]
            for g, poly in lift.items() for m, coef in poly.items() if coef]


def decode(entries):
    out = defaultdict(dict)
    for generator, monomial, coefficient in entries:
        out[name_to_mon[generator]][name_to_mon[monomial]] = Fraction(coefficient)
    return dict(out)


def derivation(source, target, index):
    out = defaultdict(int)
    for g in base.generators:
        terms = [(1, g)] + [(-coefficient, m) for coefficient, m in boundary.tail.get(g, [])]
        for coefficient, m in terms:
            for j, z in enumerate(m):
                if z != source:
                    continue
                for n, value in normal(base.multiply(m[:j] + m[j + 1:], (target,))).items():
                    out[index[g, n]] += coefficient * value
    return {i: coefficient for i, coefficient in out.items() if coefficient}


def hom_basis(weight):
    unknowns, rows = rowsfor(weight)
    n = len(unknowns)
    index = {key: i for i, key in enumerate(unknowns)}
    pivots, kernel = base.row_reduce(list(rows.values()), n)
    derivatives = [derivation(source, target, index)
                   for source, target in product(base.vertices, repeat=2)
                   if base.add(newdegree[target], base.negative(newdegree[source])) == weight]
    derivative_pivots, _ = base.row_reduce(derivatives, n)
    derivative_rank = len(derivative_pivots)
    span, chosen = list(derivatives), []
    for solution in kernel:
        row = dict(solution)
        for i in sorted(derivative_pivots):
            coefficient = row.get(i, 0)
            if not coefficient:
                continue
            for j, value in derivative_pivots[i].items():
                row[j] = row.get(j, 0) - coefficient * value
                if not row[j]:
                    del row[j]
        if not row:
            continue
        polynomial = defaultdict(dict)
        for i, coefficient in solution.items():
            g, m = unknowns[i]
            polynomial[g][m] = coefficient
        chosen.append(dict(polynomial))
        span.append(solution)
        derivative_pivots, _ = base.row_reduce(span, n)
    target = {(-1, 1, 0, 0, 0): (mon(c, A), mon(b, E)),
              (2, -1, 0, 0, -1): (mon(y, E), mon(b, v))}.get(weight)
    coefficient_test = {}
    if target is not None:
        coordinate = index[target]
        coefficient_test = {"single_coefficient_zero_on_Hom":
                            all(not solution.get(coordinate, 0) for solution in kernel),
                            "single_coefficient": [base.monomial_name(m) for m in target]}
        assert coefficient_test["single_coefficient_zero_on_Hom"]
    return {**coefficient_test, "weight": weight, "unknown_count": n, "Hom_dimension": len(kernel),
            "derivation_rank": derivative_rank, "T1_dimension": len(chosen),
            "basis": [pretty(lift) for lift in chosen]}


def remainders(lifts, truncation):
    tails = {g: [(0, m, Fraction(coef)) for coef, m in ts]
             for g, ts in boundary.tail.items()}
    for power, lift in lifts.items():
        for g, poly in lift.items():
            tails.setdefault(g, []).extend((power, m, coef) for m, coef in poly.items())
    changed = set().union(*(set(lift) for lift in lifts.values())) if lifts else set()
    indices = set().union(*(bygen[g] for g in changed)) if changed else range(len(pairs))
    output = {}
    def append(poly, power, multiplier, generator, coefficient):
        for exponent, target, value in tails.get(generator, []):
            if power + exponent > truncation:
                continue
            key = power + exponent, base.multiply(multiplier, target)
            poly[key] = poly.get(key, 0) + coefficient * value
            if not poly[key]:
                del poly[key]
    for index in sorted(indices):
        first, second = pairs[index]
        common = set(first) & set(second)
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        poly = {}
        append(poly, 0, left, first, -1)
        append(poly, 0, right, second, 1)
        out = defaultdict(Fraction)
        while poly:
            key = max(poly, key=lambda key: (-key[0], sum(scroll.weight[z] for z in key[1]), key))
            coefficient = poly.pop(key)
            power, m = key
            generator = next((g for g in base.generators if base.quotient(m, g) is not None), None)
            if generator is None:
                out[power, m] += coefficient
                continue
            append(poly, power, base.quotient(m, generator), generator, coefficient)
        for (power, m), coefficient in out.items():
            if coefficient:
                output[index, power, m] = coefficient
    return output


def integrate(lift, maximum=3):
    unknowns, rows = rowsfor((0, 0, 0, 0, 0))
    n = len(unknowns)
    lifts = {1: lift}
    report = []
    assert not remainders(lifts, 1)
    for order in range(2, maximum + 1):
        remainder = remainders(lifts, order)
        assert all(power == order for _, power, _ in remainder), remainder
        combined = {key: dict(row) for key, row in rows.items()}
        for (index, power, m), coefficient in remainder.items():
            combined.setdefault((index, m), {})[n] = -coefficient
        pivots, _ = base.row_reduce(list(combined.values()), n + 1)
        row = {"order": order, "obstruction_entry_count": len(remainder),
               "liftable": n not in pivots}
        report.append(row)
        print("ORDER", order, "ENTRIES", len(remainder), "LIFTABLE", n not in pivots, flush=True)
        if n in pivots:
            break
        values = {n: Fraction(1)}
        for i in sorted(pivots, reverse=True):
            coefficient = -sum(value * values.get(j, 0) for j, value in pivots[i].items() if j != i)
            if coefficient:
                values[i] = coefficient
        correction = defaultdict(dict)
        for i, coefficient in values.items():
            if i != n and coefficient:
                g, m = unknowns[i]
                correction[g][m] = coefficient
        lifts[order] = dict(correction)
        row["correction"] = pretty(correction)
        assert not remainders(lifts, order)
    return report, lifts


def gamma_certificate():
    # Only the two gamma tails receive positive parameter degree.
    parameterized = {}
    for g, terms in boundary.tail.items():
        parameterized[g] = []
        for coefficient, m in terms:
            exponent = int((g, coefficient, m) in (
                (mon(v, x), -1, mon(b, A)),
                (mon(x, d), 1, mon(A, v))))
            parameterized[g].append((exponent, m, coefficient))
    for first, second in pairs:
        common = set(first) & set(second)
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        poly = {}
        def append(power, multiplier, generator, coefficient):
            for exponent, target, value in parameterized.get(generator, []):
                key = power + exponent, base.multiply(multiplier, target)
                poly[key] = poly.get(key, 0) + coefficient * value
                if not poly[key]:
                    del poly[key]
        append(0, left, first, -1)
        append(0, right, second, 1)
        while poly:
            key = max(poly, key=lambda key: (sum(scroll.weight[z] for z in key[1]), key))
            coefficient = poly.pop(key)
            power, m = key
            generator = next((g for g in base.generators if base.quotient(m, g) is not None), None)
            assert generator is not None, (first, second, power, m, coefficient)
            append(power, base.quotient(m, generator), generator, coefficient)
    return {"coefficient_ring": "Z[g]", "shared_factor_pair_count": len(pairs), "failure_count": 0}


if __name__ == "__main__":
    if "--gamma-only" in sys.argv:
        result = gamma_certificate()
        print(json.dumps(result, indent=2))
        (unit / "temp/section-ring/coupled-global-gamma.json").write_text(json.dumps(result, indent=2) + "\n")
        raise SystemExit(0)
    destination = unit / "temp/section-ring/coupled-global-stratum.json"
    if "--integrate-only" in sys.argv:
        old = json.loads((unit / "temp/section-ring/scroll-gamma-hom-probe.json").read_text())
        hom = [{"name": r["name"], "weight": r["weight"], "unknown_count": r["unknown"],
                "Hom_dimension": r["Homdim"], "derivation_rank": r["DerRank"],
                "T1_dimension": r["T1dim"], "basis": r["basis"]} for r in old]
    else:
        hom = []
        for name, weight in [("zero", (0, 0, 0, 0, 0)), ("alpha", (-1, 1, 0, 0, 0)),
                             ("beta", (2, -1, 0, 0, -1))]:
            result = hom_basis(weight)
            result["name"] = name
            hom.append(result)
            print(name, result["Hom_dimension"], result["derivation_rank"], result["T1_dimension"], flush=True)
    initial = decode(hom[0]["basis"][2])
    integration, lifts = integrate(initial)
    report = {"hom": hom, "zero_basis_index": 2, "integration": integration}
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print("WROTE", destination, flush=True)
