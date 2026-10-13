"""Exact escape-character slice and opposite-character quadratic companions.

Run: uv run --with sympy python <this-file>.
Only two specified characters and their zero-character companion space are solved.
"""
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
import importlib.util
import json

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "family", unit / "work/flag-coupled-rational-integration-calculation.py")
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
stratum = family.stratum
base, boundary, scroll = family.base, family.boundary, family.scroll
boundary.tail = {
    g: [(Fraction(str(c.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, c in poly.items() if c.as_expr().subs(family.t.as_expr(), 1)]
    for g, poly in family.tails.items()}
scroll.tail = {g: [(c, 0, m) for c, m in poly]
               for g, poly in boundary.tail.items()}
scroll.weight = family.weights
stratum.syz = list(boundary.syzygies())
stratum.bygen = defaultdict(set)
stratum.normalcache = {}
for i, syzygy in enumerate(stratum.syz):
    for coefficient, multiplier, generator in syzygy:
        stratum.bygen[generator].add(i)

weight = (-1, 1, -1, 0, 1)
opposite = tuple(-value for value in weight)
slots = {order: len(stratum.groups.get(tuple(order * v for v in weight), []))
         for order in (1, 2, 3)}
assert slots == {1: 159, 2: 0, 3: 0}
assert set(degree[1] for degree in stratum.newdegree.values()) == {0, 1}
hom = stratum.hom_basis(weight)
assert (hom["Hom_dimension"], hom["derivation_rank"], hom["T1_dimension"]) == (3, 1, 2)
positive = [stratum.decode(row) for row in hom["basis"]]


def combine(*vectors):
    out = defaultdict(lambda: defaultdict(Fraction))
    for vector in vectors:
        for generator, polynomial in vector.items():
            for monomial, coefficient in polynomial.items():
                out[generator][monomial] += coefficient
    return {g: {m: c for m, c in poly.items() if c}
            for g, poly in out.items() if any(poly.values())}


positive_report = {"weight": weight, "slot_count": slots, "tangent": hom,
                   "pencil_check": []}
for first, second in [(1, 0), (0, 1), (1, 1), (1, -1)]:
    vectors = [{g: {m: scalar * c for m, c in poly.items()}
                for g, poly in vector.items()}
               for scalar, vector in zip((first, second), positive)]
    remainder = stratum.remainders({1: combine(*vectors)}, 3)
    assert not remainder
    positive_report["pencil_check"].append({"coefficient": [first, second],
                                            "remainder": []})
print("PURE_CHARACTER", slots, "FOUR_PENCILS_PASS", flush=True)

negative_report = stratum.hom_basis(opposite)
negative = [stratum.decode(row) for row in negative_report["basis"]]
assert len(negative) == 2
pure = [stratum.remainders({1: vector}, 2) for vector in negative]
assert not any(pure)
mixed = []
for i, left in enumerate(positive):
    for j, right in enumerate(negative):
        remainder = stratum.remainders({1: combine(left, right)}, 2)
        assert all(order == 2 for _, order, _ in remainder)
        mixed.append(remainder)
assert [len(row) for row in mixed] == [27, 2, 0, 0]

unknowns, rows = stratum.rowsfor((0, 0, 0, 0, 0))
n = len(unknowns)
augmented = {key: dict(row) for key, row in rows.items()}
for k, remainder in enumerate(mixed):
    for (index, order, monomial), coefficient in remainder.items():
        augmented.setdefault((index, monomial), {})[n + k] = -coefficient
pivots, kernel = base.row_reduce(list(augmented.values()), n + len(mixed))
assert all(pivot < n for pivot in pivots)
companions = []
for k in range(len(mixed)):
    values = {n + k: Fraction(1)}
    for i in sorted(pivots, reverse=True):
        c = -sum(value * values.get(j, 0) for j, value in pivots[i].items() if j != i)
        if c:
            values[i] = c
    correction = defaultdict(dict)
    for i, c in values.items():
        if i < n:
            g, m = unknowns[i]
            correction[g][m] = c
    companions.append(stratum.pretty(correction))
mixed_report = {
    "positive_weight": weight, "negative_tangent": negative_report,
    "negative_pure_quadratic_remainder_count": [len(row) for row in pure],
    "mixed_remainder_count": [len(row) for row in mixed],
    "mixed_compatibility_relation": [], "mixed_companion": companions}
report = {"pure_character_slice": positive_report,
          "opposite_character_second_order": mixed_report}
destination = unit / "temp/section-ring/coupled-component-character.json"
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(json.dumps(report, indent=2) + "\n")
print("MIXED_SECOND_ORDER", [len(row) for row in mixed], "ALL_LIFTABLE", flush=True)
