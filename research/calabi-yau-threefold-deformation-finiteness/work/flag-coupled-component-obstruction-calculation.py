"""The degree-zero obstruction for the P3 component at integrated t=1.

Run: uv run --with sympy python <path-to-this-file>.
Only a conormal presentation over k[b,c,x,E] is computed; no R-resolution.
"""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path
import importlib.util
import json

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "family", unit / "work/flag-coupled-rational-integration-calculation.py"
)
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
base, boundary, scroll = family.base, family.boundary, family.scroll
boundary.tail = {
    g: [(Fraction(str(coefficient.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, coefficient in poly.items()
        if coefficient.as_expr().subs(family.t.as_expr(), 1)]
    for g, poly in family.tails.items()
}
scroll.weight = family.weights
syzygies = list(boundary.syzygies())

# (u,a,y,A,B,C,E,c,v,b,x)=(z0,...,z10); d=z30,p=z31,q=z32,T=z33.
# D is u=b, A=x, all coordinates except b,c,x,E equal to zero.
free = (6, 7, 9, 10)
substitution = {z: z for z in free}
substitution.update({0: 9, 3: 10})


def restrict(monomial):
    if set(monomial) <= set(substitution):
        return tuple(sorted(substitution[z] for z in monomial))
    return None


@cache
def normal(monomial):
    divisor = next((g for g in base.generators
                    if base.quotient(monomial, g) is not None), None)
    if divisor is None:
        return {monomial: Fraction(1)}
    multiplier = base.quotient(monomial, divisor)
    out = defaultdict(Fraction)
    for coefficient, target in boundary.tail.get(divisor, []):
        for term, value in normal(base.multiply(multiplier, target)).items():
            out[term] += coefficient * value
    return {term: value for term, value in out.items() if value}


# h=bcxE is a nonzero global annihilator of all thirty generators of J.
h = tuple(sorted(free))
assert normal(h) == {h: Fraction(1)}
component_relations = [((0, 1), (9, -1)), ((3, 1), (10, -1))]
component_relations += [((z, 1),) for z in range(34) if z not in substitution]
assert len(component_relations) == 30
for relation in component_relations:
    out = defaultdict(Fraction)
    for z, coefficient in relation:
        for term, value in normal(base.multiply(h, (z,))).items():
            out[term] += coefficient * value
    assert not any(out.values())

monomials = list(combinations_with_replacement(free, 2))
unknowns = [(g, m) for g in base.generators for m in monomials]
index = {value: i for i, value in enumerate(unknowns)}
rows = []
for syzygy in syzygies:
    coefficients = defaultdict(Fraction)
    for coefficient, multiplier, generator in syzygy:
        restricted = restrict(multiplier)
        if restricted is not None:
            coefficients[generator, restricted] += coefficient
    components = defaultdict(dict)
    for (generator, multiplier), coefficient in coefficients.items():
        if not coefficient:
            continue
        for monomial in monomials:
            target = base.multiply(multiplier, monomial)
            i = index[generator, monomial]
            components[target][i] = components[target].get(i, 0) + coefficient
    rows.extend({i: coefficient for i, coefficient in row.items() if coefficient}
                for row in components.values())

pivots, hom_basis = base.row_reduce(rows, len(unknowns))
print("CONORMAL", len(unknowns), len(rows), len(pivots), len(hom_basis), flush=True)

# Restrict the 34*4 ambient linear coordinate derivations to D.
derivations = []
for source in range(34):
    for target in free:
        row = defaultdict(Fraction)
        for generator in base.generators:
            terms = [(1, generator)] + [(-coefficient, monomial)
                     for coefficient, monomial in boundary.tail.get(generator, [])]
            for coefficient, monomial in terms:
                for j, z in enumerate(monomial):
                    if z != source:
                        continue
                    restricted = restrict(monomial[:j] + monomial[j + 1:] + (target,))
                    if restricted is not None:
                        row[index[generator, restricted]] += coefficient
        derivations.append({i: coefficient for i, coefficient in row.items() if coefficient})

derivation_pivots, _ = base.row_reduce(derivations, len(unknowns))
derivation_rank = len(derivation_pivots)
quotient_basis = []
span = derivations[:]
for solution in hom_basis:
    row = dict(solution)
    for i in sorted(derivation_pivots):
        coefficient = row.get(i, 0)
        if coefficient:
            for j, value in derivation_pivots[i].items():
                row[j] = row.get(j, 0) - coefficient * value
                if not row[j]:
                    del row[j]
    if not row:
        continue
    quotient_basis.append(solution)
    span.append(solution)
    derivation_pivots, _ = base.row_reduce(span, len(unknowns))

assert (len(hom_basis), derivation_rank, len(quotient_basis)) == (132, 120, 12)
report = {
    "coefficient_field": "Q", "component": "u=b,A=x; free b,c,x,E",
    "conductor_generator": "bcxE", "annihilated_linear_generators": 30,
    "shared_factor_syzygy_count": len(syzygies), "unknown_count": len(unknowns),
    "row_count": len(rows), "conormal_rank": len(pivots),
    "Hom_S_I_M_degree_zero": len(hom_basis), "component_motion_rank": derivation_rank,
    "Ext1_R_M_M_degree_zero": 0, "Ext2_R_M_M_degree_zero": len(quotient_basis),
    "quotient_basis": [
        [[list(unknowns[i][0]), list(unknowns[i][1]), str(coefficient)]
         for i, coefficient in sorted(solution.items())]
        for solution in quotient_basis
    ],
}
destination = unit / "temp/section-ring/coupled-component-obstruction.json"
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({key: value for key, value in report.items() if key != "quotient_basis"}, indent=2))
