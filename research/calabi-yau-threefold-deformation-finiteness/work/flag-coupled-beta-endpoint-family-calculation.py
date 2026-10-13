"""Positive/negative E-character pairing and an exact six-parameter family.

Run: uv run --with sympy python <path-to-this-file>
Use --support-only for the 76 new complementary character systems. This
retains the accepted 38 negative-E weights and does not repeat their scan.
"""

import argparse
import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "family", unit / "work/flag-coupled-rational-integration-calculation.py")
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s = family.stratum
specialized = {
    g: [(Fraction(str(c.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, c in polynomial.items() if c.as_expr().subs(family.t.as_expr(), 1)]
    for g, polynomial in family.tails.items()}
s.boundary.tail = specialized
s.scroll.tail = {g: [(c, 0, m) for c, m in terms] for g, terms in specialized.items()}
s.scroll.weight = family.weights
s.syz = list(s.boundary.syzygies())
s.bygen = defaultdict(set)
s.normalcache = {}
for i, syzygy in enumerate(s.syz):
    for coefficient, multiplier, generator in syzygy:
        s.bygen[generator].add(i)

targets = {(2, 0, 0, -1, -1), (0, 0, 0, -1, 1), (1, 0, 0, -1, 0)}
beta_weights = [(-1, 1, -1, -1, 2), (0, 1, -1, -1, 1), (1, 1, -1, -1, 0)]


def quotient_basis(weight):
    unknowns, rows = s.rowsfor(weight)
    n = len(unknowns)
    index = {key: i for i, key in enumerate(unknowns)}
    _, kernel = s.base.row_reduce(list(rows.values()), n)
    derivatives = [
        s.derivation(a, b, index) for a, b in product(s.base.vertices, repeat=2)
        if s.base.add(s.newdegree[b], s.base.negative(s.newdegree[a])) == weight]
    pivots, _ = s.base.row_reduce(derivatives, n)
    derivation_rank = len(pivots)
    span = list(derivatives)
    chosen = []
    for solution in kernel:
        row = dict(solution)
        for i in sorted(pivots):
            c = row.get(i, 0)
            if c:
                for j, value in pivots[i].items():
                    row[j] = row.get(j, 0) - c * value
                    if not row[j]:
                        del row[j]
        if not row:
            continue
        polynomial = defaultdict(dict)
        for i, c in solution.items():
            g, m = unknowns[i]
            polynomial[g][m] = c
        chosen.append(s.pretty(dict(polynomial)))
        span.append(solution)
        pivots, _ = s.base.row_reduce(span, n)
    return {"weight": weight, "unknowns": n, "Homdim": len(kernel),
            "Derrank": derivation_rank, "basis": chosen}


def complementary_support():
    # The previously established 38 negative-E support characters, in closed form.
    negative = {(2 - j, -1, j, 1, -2) for j in range(1, 18)}
    negative |= {(1 - j, -1, j, 1, -1) for j in range(1, 18)}
    negative |= {(2, -1, 1, 0, -2), (1, -1, 1, 0, -1),
                 (2, -1, 0, 1, -2), (1, -1, 0, 1, -1)}
    assert len(negative) == 38
    weights = {s.base.add(t, s.base.negative(w)) for t in targets for w in negative}
    report = []
    for weight in sorted(weights):
        if weight not in s.groups:
            report.append({"weight": weight, "unknowns": 0, "Homdim": 0,
                           "Derrank": 0, "basis": []})
        else:
            report.append(quotient_basis(weight))
    assert len(report) == 76
    assert sum(bool(row["unknowns"]) for row in report) == 71
    assert sum(row["unknowns"] for row in report) == 1536
    nonzero = [row for row in report if row["basis"]]
    assert [tuple(row["weight"]) for row in nonzero] == beta_weights
    assert [(row["unknowns"], row["Homdim"], row["Derrank"])
            for row in nonzero] == [(114, 2, 1), (119, 2, 1), (112, 2, 1)]
    return report


def exact_family():
    z0, z1, z18 = 11, 12, 29
    beta = [{s.mon(z, z18): {s.mon(variable, z + 1): Fraction(1)}
             for z in range(z1, z18 - 1)} for variable in [s.B, s.C, s.E]]
    r0 = s.decode([["a2*a4", "a3*b3", "1"], ["a2*a4", "b2*b3", "-1"],
                   ["a2*a4", "a2*b3", "1/2"]])
    s0 = {s.mon(s.a, s.E): {s.mon(s.u, z0): Fraction(1)},
          s.mon(s.u, s.E): {s.mon(s.c, z0): Fraction(1)}}
    t0 = {s.mon(s.B, s.E): {s.mon(s.C, z0): Fraction(1)}}
    first = beta + [r0, s0, t0]
    zero = (0,) * 6
    tails = {g: [(zero, m, c) for c, m in terms] for g, terms in specialized.items()}
    new = []
    for i, polynomial in enumerate(first):
        exponent = list(zero)
        exponent[i] = 1
        new.append((tuple(exponent), polynomial))
    exponent = list(zero)
    exponent[2] = exponent[4] = 1
    companion = {s.mon(z, z18): {s.mon(s.c, z): Fraction(-1)}
                 for z in range(z1, z18 - 1)}
    new.append((tuple(exponent), companion))
    for exponent, polynomial in new:
        for g, terms in polynomial.items():
            for m, c in terms.items():
                tails.setdefault(g, []).append((exponent, m, c))

    weights = {z: s.scroll.weight[z] + 30 * s.newdegree[z][1]
               + 31 * s.newdegree[z][3] for z in s.base.vertices}
    assert min(weights.values()) == 1
    assert min(sum(weights[z] for z in g) - sum(weights[z] for z in m)
               for g, terms in tails.items() for exponent, m, c in terms) == 1

    @cache
    def normal(m):
        g = next((g for g in s.base.generators if s.base.quotient(m, g) is not None), None)
        if g is None:
            return {(zero, m): Fraction(1)}
        out = defaultdict(Fraction)
        multiplier = s.base.quotient(m, g)
        for exponent, term, coefficient in tails.get(g, []):
            for (exponent2, standard), value in normal(s.base.multiply(multiplier, term)).items():
                power = tuple(a + b for a, b in zip(exponent, exponent2))
                out[power, standard] += coefficient * value
        return {key: value for key, value in out.items() if value}

    maximum = 0
    for f, g in s.pairs:
        common = set(f) & set(g)
        left = tuple(z for z in g if z not in common)
        right = tuple(z for z in f if z not in common)
        out = defaultdict(Fraction)
        for head, multiplier, sign in [(f, left, -1), (g, right, 1)]:
            for exponent, term, coefficient in tails.get(head, []):
                for (exponent2, standard), value in normal(s.base.multiply(multiplier, term)).items():
                    power = tuple(a + b for a, b in zip(exponent, exponent2))
                    out[power, standard] += sign * coefficient * value
                    maximum = max(maximum, sum(power))
        assert not any(out.values()), (f, g, out)
    assert maximum == 2

    path = set(range(z0, z18 + 1))
    for z in path:
        assert not specialized.get(s.mon(s.b, z))
        assert all(s.mon(s.b, z) not in polynomial for _, polynomial in new)
    assert all(path.intersection(m)
               for _, polynomial in new for terms in polynomial.values() for m in terms)
    assert all(s.mon(s.x, z) not in polynomial
               for z in [z1, z18] for _, polynomial in new)
    return {"parameter_order": ["BetaB", "BetaC", "BetaE", "R", "S", "T"],
            "shared_pair_count": len(s.pairs), "failure_count": 0,
            "maximum_parameter_degree": maximum,
            "minimum_variable_weight": min(weights.values()),
            "minimum_rewrite_decrease": 1, "constant_b_chart": True,
            "quadratic_companion": s.pretty(companion)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--support-only", action="store_true")
    args = parser.parse_args()
    result = complementary_support() if args.support_only else exact_family()
    output = unit / "temp/section-ring"
    output.mkdir(parents=True, exist_ok=True)
    name = "coupled-beta-endpoint-support.json" if args.support_only else "coupled-beta-endpoint-family.json"
    (output / name).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result if not args.support_only else {
        "character_count": len(result), "nonzero": [r for r in result if r["basis"]]}))
