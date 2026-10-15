"""Trace the seven detecting sources and their quadratic-companion dependence.

Run: uv run --with sympy python <path-to-this-file> [--adjoint-only].
This performs central reductions of seven cubic source polynomials and their
first variations. It does not solve tangent systems or test S-pairs.
The adjoint-only mode reuses the saved trace and verifies five row witnesses
on the three previously accepted complementary character matrices.
"""

import importlib.util
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "family", unit / "work/flag-coupled-rational-integration-calculation.py"
)
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s, base = family.stratum, family.base
tail = {
    g: [(Fraction(str(c.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, c in terms.items() if c.as_expr().subs(family.t.as_expr(), 1)]
    for g, terms in family.tails.items()
}
mon = lambda *variables: tuple(sorted(variables))
z = s.scroll.path
outer = {s.B, s.C, s.E, *z}
names = {getattr(s, name): name for name in
         ["u", "v", "a", "b", "c", "d", "p", "q", "x", "y", "T", "A", "B", "C", "E"]}
names.update({v: f"z{i}" for i, v in enumerate(z)})
pretty = lambda m: "*".join(names[v] for v in m)
h1, h18 = mon(s.x, z[1]), mon(s.x, z[18])
weights = family.weights


def clean(poly):
    return {m: c for m, c in poly.items() if c}


def trace(poly):
    poly = dict(poly)
    result = defaultdict(Fraction)
    steps = defaultdict(Fraction)
    while poly:
        m = max(poly, key=lambda m: (sum(weights[v] for v in m), m))
        coefficient = poly.pop(m)
        g = next((g for g in base.generators if base.quotient(m, g) is not None), None)
        if g is None:
            result[m] += coefficient
            continue
        multiplier = base.quotient(m, g)
        steps[g, multiplier] += coefficient
        for c, n in tail.get(g, []):
            target = base.multiply(multiplier, n)
            poly[target] = poly.get(target, 0) + coefficient * c
            if not poly[target]:
                del poly[target]
    return clean(result), clean(steps)


normal_cache = {}


def normal(m):
    if m not in normal_cache:
        normal_cache[m] = trace({m: Fraction(1)})[0]
    return normal_cache[m]


def source(lift):
    result = defaultdict(Fraction)
    for g, multiplier, sign in [(h18, (z[1],), 1), (h1, (z[18],), -1)]:
        for m, c in lift.get(g, {}).items():
            result[base.multiply(multiplier, m)] += sign * c
    return clean(result)


def first_normal_variation(poly, lift):
    result = defaultdict(Fraction)
    for (g, multiplier), coefficient in trace(poly)[1].items():
        for m, c in lift.get(g, {}).items():
            for n, value in normal(base.multiply(multiplier, m)).items():
                result[n] += coefficient * c * value
    return clean(result)


representatives = []
for label, variable, weight in [
    ("chi_B", s.B, (15, 1, -16, -1, 1)),
    ("chi_C", s.C, (16, 1, -16, -1, 0)),
    ("chi_E", s.E, (17, 1, -16, -1, -1)),
]:
    representatives.append((label, weight, {h1: {mon(variable, z[0]): Fraction(1)}}))
for label, variable, following, weight in [
    ("coupled_B", s.B, s.C, (-1, 1, 0, -1, 1)),
    ("coupled_C", s.C, s.E, (0, 1, 0, -1, 0)),
]:
    lift = {
        h18: {mon(variable, s.v): Fraction(1), mon(variable, s.b): Fraction(-1)},
        mon(s.b, z[18]): {mon(following, s.v): Fraction(1)},
        mon(s.v, z[18]): {mon(following, s.v): Fraction(1), mon(following, s.d): Fraction(-1)},
    }
    representatives.append((label, weight, lift))
representatives.append(("kappa_y", (17, 0, -16, -1, 0),
                        {h1: {mon(s.y, z[0]): Fraction(1)}}))
kappa_A = {h1: {mon(s.A, z[0]): Fraction(1)},
           mon(z[0], z[2]): {mon(s.u, z[0]): Fraction(-1)}}
for j in range(3, 19):
    kappa_A[mon(z[1], z[j])] = {mon(s.u, z[j - 1]): Fraction(1)}
representatives.append(("kappa_A", (17, 0, -16, -1, 0), kappa_A))
targets = [
    ("A", (2, 0, 0, -1, -1), mon(s.u, s.u, z[1]), Fraction(1, 2)),
    ("B", (0, 0, 0, -1, 1), mon(s.A, s.A, z[1]), Fraction(-1)),
    ("C", (1, 0, 0, -1, 0), mon(s.u, s.a, z[1]), Fraction(1, 2)),
]


def adjoint_witnesses():
    previous = json.loads((unit / "temp/section-ring/coupled-union-cubic-source.json").read_text())
    s.boundary.tail = tail
    s.scroll.tail = {g: [(c, 0, m) for c, m in terms] for g, terms in tail.items()}
    s.scroll.weight = weights
    s.normalcache = {}
    s.syz = list(s.boundary.syzygies())
    s.bygen = defaultdict(set)
    for i, syzygy in enumerate(s.syz):
        for coefficient, multiplier, g in syzygy:
            s.bygen[g].add(i)
    name_to_mon = {pretty(m): m for m in [*base.generators, *base.standard2]}
    systems = {}
    result = []

    def add_scaled(target, source, scale):
        for i, value in source.items():
            target[i] = target.get(i, 0) + scale * value
            if not target[i]:
                del target[i]

    for entry in previous:
        for target in entry["target"]:
            if not target["D_a"]:
                continue
            weight = tuple(target["companion_weight"])
            if weight not in systems:
                unknowns, hom_rows = s.rowsfor(weight)
                allowed = {i for i, (g, m) in enumerate(unknowns)
                           if not outer.intersection(g) or outer.intersection(m)}
                # d is the derivative of the remainder, the NEGATIVE of Hom rows.
                rows = {key: {i: -Fraction(c) for i, c in row.items() if i in allowed}
                        for key, row in hom_rows.items()}
                rows = {key: row for key, row in rows.items() if row}
                systems[weight] = unknowns, rows
            unknowns, rows = systems[weight]
            index = {slot: i for i, slot in enumerate(unknowns)}
            functional = {index[name_to_mon[g], name_to_mon[m]]: Fraction(c)
                          for g, m, c in target["D_a"]}
            witness = None
            # Prefer an individual exact row when one exists.
            for key, row in sorted(rows.items(), key=lambda item: (len(item[1]), item[0])):
                if row.keys() != functional.keys():
                    continue
                first = next(iter(row))
                scale = functional[first] / row[first]
                if all(functional[i] == scale * row[i] for i in row):
                    witness = {key: scale}
                    break
            if witness is None:
                pivots = {}
                for key, original in sorted(rows.items(), key=lambda item: (len(item[1]), item[0])):
                    row, expression = dict(original), {key: Fraction(1)}
                    while row:
                        pivot = min(row)
                        if pivot not in pivots:
                            scale = row[pivot]
                            row = {i: c / scale for i, c in row.items()}
                            expression = {i: c / scale for i, c in expression.items()}
                            pivots[pivot] = row, expression
                            break
                        previous_row, previous_expression = pivots[pivot]
                        scale = row[pivot]
                        add_scaled(row, previous_row, -scale)
                        add_scaled(expression, previous_expression, -scale)
                remaining, witness = dict(functional), {}
                while remaining:
                    pivot = min(remaining)
                    assert pivot in pivots
                    row, expression = pivots[pivot]
                    scale = remaining[pivot]
                    add_scaled(remaining, row, -scale)
                    add_scaled(witness, expression, scale)
            reproduced = {}
            for key, coefficient in witness.items():
                add_scaled(reproduced, rows[key], coefficient)
            assert reproduced == functional
            item = {
                "name": entry["name"], "target": target["target"], "weight": weight,
                "global_coefficient_count": len(unknowns),
                "functional": target["D_a"],
                "adjoint": [
                    {"pair_index": key[0], "pair": [pretty(g) for g in s.pairs[key[0]]],
                     "output": pretty(key[1]), "coefficient": str(coefficient),
                     "d_row": [[pretty(unknowns[i][0]), pretty(unknowns[i][1]), str(c)]
                               for i, c in rows[key].items()]}
                    for key, coefficient in witness.items()
                ],
            }
            result.append(item)
            print("ADJOINT", json.dumps(item), flush=True)
    assert len(result) == 5
    (unit / "temp/section-ring/coupled-union-cubic-adjoint.json").write_text(
        json.dumps(result, indent=2) + "\n")


if "--adjoint-only" in sys.argv:
    adjoint_witnesses()
    raise SystemExit(0)

report = []
for label, weight, lift in representatives:
    polynomial = source(lift)
    remainder, steps = trace(polynomial)
    assert not remainder
    entry = {
        "name": label, "weight": weight,
        "source": [[pretty(m), str(c)] for m, c in polynomial.items()],
        "central_reduction": [[pretty(g), pretty(multiplier), str(c)]
                              for (g, multiplier), c in steps.items()],
        "target": [],
    }
    for target_name, target_weight, output, normalization in targets:
        companion_weight = base.add(target_weight, base.negative(weight))
        second_part = defaultdict(Fraction)
        # N_1(b) G(a): only generators touched by the central reduction matter.
        for (g, multiplier), coefficient in steps.items():
            for m in base.standard2:
                if outer.intersection(g) and not outer.intersection(m):
                    continue
                if base.add(s.boundary.monomial_degree(m),
                            base.negative(s.boundary.monomial_degree(g))) != companion_weight:
                    continue
                value = normal(base.multiply(multiplier, m)).get(output, 0)
                if value:
                    second_part[g, m] += normalization * coefficient * value
        first_part = defaultdict(Fraction)
        # N_1(a) G(b): here b enters only on the two detecting heads.
        for g in (h1, h18):
            for m in base.standard2:
                if not outer.intersection(m):
                    continue
                if base.add(s.boundary.monomial_degree(m),
                            base.negative(s.boundary.monomial_degree(g))) != companion_weight:
                    continue
                value = first_normal_variation(source({g: {m: Fraction(1)}}), lift).get(output, 0)
                if value:
                    first_part[g, m] += normalization * value
        combined = defaultdict(Fraction, second_part)
        for slot, coefficient in first_part.items():
            combined[slot] += coefficient
        combined = clean(combined)
        serialize = lambda values: [[pretty(g), pretty(m), str(c)]
                                     for (g, m), c in values.items() if c]
        target_entry = {
            "target": target_name, "companion_weight": companion_weight,
            "N1_a_G_b": serialize(first_part),
            "N1_b_G_a": serialize(second_part),
            "D_a": serialize(combined),
            "non_head_slot_count": sum(g not in (h1, h18) for g, m in combined),
        }
        entry["target"].append(target_entry)
        print("DEPENDENCE", label, target_name, json.dumps(target_entry), flush=True)
    report.append(entry)
    print("TRACE", label, json.dumps(entry["central_reduction"]), flush=True)

(unit / "temp/section-ring/coupled-union-cubic-source.json").write_text(
    json.dumps(report, indent=2) + "\n")
