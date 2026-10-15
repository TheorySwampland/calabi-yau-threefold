"""Exact eight-parameter family and its cubic union-target sector.

Run: uv run --with sympy python <path-to-this-file>
Use --tangent-only for the new core-beta character (382 coefficients).
The exact family uses polynomial parameters, without truncation.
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
    "beta", unit / "work/flag-coupled-beta-endpoint-family-calculation.py")
beta = importlib.util.module_from_spec(spec)
spec.loader.exec_module(beta)
s = beta.s

names = ["chiB", "chiC", "chiE", "betaY", "betaA", "r1", "s1", "t1"]
characters = [
    (15, 1, -16, -1, 1), (16, 1, -16, -1, 0), (17, 1, -16, -1, -1),
    (1, 0, -1, -1, 1), (1, 0, -1, -1, 1),
    (-15, -1, 17, 1, -2), (-16, -1, 17, 1, -1), (-16, -1, 17, 1, -1)]


def exact_family():
    zero = (0,) * len(names)
    first = [
        {s.mon(s.x, 12): {s.mon(variable, 11): Fraction(1)}}
        for variable in [s.B, s.C, s.E]]
    first += [
        {s.mon(z, 29): {s.mon(variable, z + 1): Fraction(1)}
         for z in range(12, 28)} for variable in [s.y, s.A]]
    first += [
        {s.mon(s.y, s.B): {s.mon(s.A, 12): Fraction(1),
                           s.mon(s.y, 12): Fraction(1, 2)}},
        {s.mon(s.a, s.E): {s.mon(s.u, 12): Fraction(1)},
         s.mon(s.u, s.E): {s.mon(s.c, 12): Fraction(1)}},
        {s.mon(s.B, s.E): {s.mon(s.C, 12): Fraction(1)}}]
    new = []

    def add(indices, polynomial):
        exponent = tuple(int(i in indices) for i in range(len(names)))
        new.append((exponent, polynomial))

    for i, polynomial in enumerate(first):
        add([i], polynomial)
    for i, variable in enumerate([s.B, s.C, s.E]):
        add([i, 5], {s.mon(s.y, s.B): {s.mon(variable, 11): Fraction(-1)}})
    add([2, 6], {s.mon(s.x, z): {s.mon(s.c, z - 1): Fraction(1)}
                 for z in range(13, 30)})
    add([2, 4, 6], {s.mon(z, 29): {s.mon(s.c, z): Fraction(-1)}
                    for z in range(12, 28)})

    tails = {g: [(zero, m, Fraction(c)) for c, m in terms]
             for g, terms in s.boundary.tail.items()}
    for exponent, polynomial in new:
        for g, terms in polynomial.items():
            for m, c in terms.items():
                tails.setdefault(g, []).append((exponent, m, c))
    cocharacter = (103, 300, 90, 392, 110)
    weights = {
        z: s.scroll.weight[z] + 500
        + sum(a * b for a, b in zip(cocharacter, s.newdegree[z]))
        for z in s.base.vertices}
    minimum_decrease = min(
        sum(weights[z] for z in g) - sum(weights[z] for z in m)
        for g, terms in tails.items() for exponent, m, c in terms)
    assert min(weights.values()) == 597
    assert minimum_decrease == 1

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
    assert maximum == 5

    path = set(range(11, 30))
    for z in path:
        assert not s.boundary.tail.get(s.mon(s.b, z))
        assert all(s.mon(s.b, z) not in polynomial for _, polynomial in new)
    assert all(path.intersection(m)
               for _, polynomial in new for terms in polynomial.values() for m in terms)

    triples = []
    for i, j, k in product(range(3), range(3, 5), range(5, 8)):
        weight = tuple(characters[i][a] + characters[j][a] + characters[k][a]
                       for a in range(5))
        if weight in beta.targets:
            triples.append({"indices": [i, j, k], "names": [names[i], names[j], names[k]],
                            "weight": weight})
    assert len(triples) == 16
    return {"parameter_names": names, "critical_pair_count": len(s.pairs),
            "failure_count": 0, "maximum_encountered_parameter_degree": maximum,
            "minimum_variable_weight": min(weights.values()),
            "minimum_rewrite_decrease": minimum_decrease, "constant_b_chart": True,
            "union_target_triples": triples,
            "higher_corrections": [{"exponent": exponent, "correction": s.pretty(polynomial)}
                                   for exponent, polynomial in new if sum(exponent) > 1]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tangent-only", action="store_true")
    args = parser.parse_args()
    if args.tangent_only:
        result = beta.quotient_basis((1, 0, -1, -1, 1))
        assert (result["unknowns"], result["Homdim"], result["Derrank"],
                len(result["basis"])) == (382, 7, 5, 2)
    else:
        result = exact_family()
    output = unit / "temp/section-ring"
    output.mkdir(parents=True, exist_ok=True)
    name = "coupled-core-beta.json" if args.tangent_only else "coupled-chi-beta-cubic.json"
    (output / name).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))
