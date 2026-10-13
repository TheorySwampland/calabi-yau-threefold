"""Canonical annihilator and complete first-order obstruction target of the union.

Run: uv run --with sympy python <path-to-this-file> [--annihilator-only].
The full run solves 300 projected characters and exactly three global systems.
For the small core/boundary resolutions, run the accompanying .m2 certificate.
"""
import importlib.util
import itertools
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
(unit / "temp/section-ring").mkdir(parents=True, exist_ok=True)
spec = importlib.util.spec_from_file_location(
    "family", unit / "work/flag-coupled-rational-integration-calculation.py"
)
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s, base = family.stratum, family.base
s.boundary.tail = {
    g: [(Fraction(str(c.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, c in terms.items() if c.as_expr().subs(family.t.as_expr(), 1)]
    for g, terms in family.tails.items()
}
s.scroll.tail = {g: [(c, 0, m) for c, m in terms]
                 for g, terms in s.boundary.tail.items()}
s.scroll.weight = family.weights
s.normalcache = {}
s.syz = list(s.boundary.syzygies())
s.bygen = defaultdict(set)
for i, syzygy in enumerate(s.syz):
    for coefficient, multiplier, generator in syzygy:
        s.bygen[generator].add(i)

outer = {4, 5, 6, *range(11, 30)}
core = set(base.vertices) - outer
annihilators = [(31,), (33,), (2, 9), (2, 8)]  # p,T,by,vy
for monomial in annihilators:
    for z in outer:
        assert not s.normal(tuple(sorted((*monomial, z))))
quadratic_index = {m: i for i, m in enumerate(base.standard2)}
linear_products = [
    {quadratic_index[m]: c for m, c in s.normal(tuple(sorted((source, z)))).items()}
    for source in (31, 33) for z in base.vertices
]
rank = len(base.row_reduce(linear_products, len(quadratic_index))[0])
added = [{quadratic_index[tuple(sorted(m))]: Fraction(1)} for m in annihilators[2:]]
assert len(base.row_reduce(linear_products + added, len(quadratic_index))[0]) == rank + 2
annihilator_report = {
    "generators": ["p", "T", "by", "vy"],
    "annihilated_linear_generators": len(outer),
    "new_minimal_quadratic_generator_count": 2,
}
print("ANNIHILATOR", json.dumps(annihilator_report), flush=True)
if "--annihilator-only" in sys.argv:
    (unit / "temp/section-ring/coupled-union-annihilator.json").write_text(
        json.dumps(annihilator_report, indent=2) + "\n")
    raise SystemExit(0)

marked = [g for g in base.generators if outer.intersection(g)]
marked_set = set(marked)
outside = [m for m in base.standard2 if not outer.intersection(m)]
mixed_pairs = {i for i, (f, g) in enumerate(s.pairs) if outer.intersection(f + g)}
assert (len(marked), len(outside), len(mixed_pairs)) == (305, 54, 6741)
assert all(outer.intersection(m) for g in marked for _, m in s.boundary.tail.get(g, []))
for i in mixed_pairs:
    assert all(g in marked_set or outer.intersection(multiplier)
               for _, multiplier, g in s.syz[i])

groups = defaultdict(list)
for g in marked:
    for m in outside:
        weight = base.add(s.boundary.monomial_degree(m),
                          base.negative(s.boundary.monomial_degree(g)))
        groups[weight].append((g, m))
assert len(groups) == 300


def normal(monomial):
    if outer.intersection(monomial):
        return {}
    return {m: c for m, c in s.normal(monomial).items() if not outer.intersection(m)}


def projected_rows(weight):
    unknowns = groups[weight]
    choices = defaultdict(list)
    for i, (g, m) in enumerate(unknowns):
        choices[g].append((i, m))
    rows = []
    indices = set().union(*(s.bygen[g] for g in choices)) & mixed_pairs
    for j in indices:
        components = defaultdict(lambda: defaultdict(Fraction))
        for c, multiplier, g in s.syz[j]:
            if outer.intersection(multiplier):
                continue
            for i, m in choices[g]:
                for term, coefficient in normal(base.multiply(multiplier, m)).items():
                    components[term][i] += c * coefficient
        rows.extend({i: c for i, c in row.items() if c} for row in components.values())
    return unknowns, rows


def translation(source, target, index):
    result = defaultdict(Fraction)
    for g in marked:
        for c, m in [(1, g)] + [(-c, m) for c, m in s.boundary.tail.get(g, [])]:
            for j, z in enumerate(m):
                if z == source:
                    for term, coefficient in normal(base.multiply(m[:j] + m[j + 1:], (target,))).items():
                        result[index[g, term]] += c * coefficient
    return {i: c for i, c in result.items() if c}


report = []
for weight in sorted(groups):
    unknowns, rows = projected_rows(weight)
    index = {value: i for i, value in enumerate(unknowns)}
    _, kernel = base.row_reduce(rows, len(unknowns))
    translations = [translation(a, b, index) for a in outer for b in core
                    if base.add(s.newdegree[b], base.negative(s.newdegree[a])) == weight]
    pivots, _ = base.row_reduce(translations, len(unknowns))
    row = {"weight": weight, "unknown_count": len(unknowns),
           "projected_Hom_dimension": len(kernel), "translation_rank": len(pivots),
           "target_dimension": len(kernel) - len(pivots)}
    if row["target_dimension"]:
        U, global_rows = s.rowsfor(weight)
        _, global_kernel = base.row_reduce(list(global_rows.values()), len(U))
        global_index = {value: i for i, value in enumerate(U)}
        derivatives = [s.derivation(a, b, global_index)
                       for a, b in itertools.product(base.vertices, repeat=2)
                       if base.add(s.newdegree[b], base.negative(s.newdegree[a])) == weight]
        derivative_rank = len(base.row_reduce(derivatives, len(U))[0])
        images = []
        for solution in global_kernel:
            residual = {index[g, m]: c for i, c in solution.items()
                        for g, m in [U[i]] if g in marked_set and not outer.intersection(m)}
            for i in sorted(pivots):
                c = residual.get(i, 0)
                if c:
                    for j, value in pivots[i].items():
                        residual[j] = residual.get(j, 0) - c * value
                        if not residual[j]:
                            del residual[j]
            images.append(residual)
        image_rank = len(base.row_reduce(images, len(unknowns))[0])
        row.update({"global_unknown_count": len(U), "global_Hom_dimension": len(global_kernel),
                    "global_derivation_rank": derivative_rank,
                    "global_T1_dimension": len(global_kernel) - derivative_rank,
                    "global_image_rank": image_rank})
        print("TARGET", json.dumps(row), flush=True)
    report.append(row)

expected = {(2, 0, 0, -1, -1), (0, 0, 0, -1, 1), (1, 0, 0, -1, 0)}
assert {tuple(r["weight"]) for r in report if r["target_dimension"]} == expected
assert sum(r["target_dimension"] for r in report) == 3
assert all(r.get("global_image_rank", 0) == 0 for r in report)
output = {"annihilator": annihilator_report, "projected_character_count": len(report),
          "target_dimension": 3, "global_image_rank": 0, "result": report}
(unit / "temp/section-ring/coupled-union-obstruction.json").write_text(
    json.dumps(output, indent=2) + "\n")
print("The three-dimensional projected target has zero actual global first-order image.")
