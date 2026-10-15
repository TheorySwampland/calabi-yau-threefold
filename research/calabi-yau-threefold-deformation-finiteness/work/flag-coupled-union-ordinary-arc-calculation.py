"""Ordinary parameter tests for the three cubic-departure directions.

Run: uv run --with sympy python <path-to-this-file>.
The accepted mixed companions are read from the explicit departure table.
This engine retains repeated parameter powers, truncating by total degree.
"""

import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
definitions = unit / "work/flag-coupled-union-cubic-departure-calculation.py"
scope = {"__file__": str(definitions), "__name__": "departure_definitions"}
exec(definitions.read_text().split("\nassert len(s.pairs)")[0], scope)
s, base = scope["s"], scope["base"]
pretty, J = scope["pretty"], scope["J"]
old_lifts = scope["lifts"]
zero = (0, 0, 0)
weights = [(17, 0, -16, -1, 0), (-18, 0, 17, 1, 0), (1, 0, -1, -1, 1)]
labels = ["kappa_A", "eta", "zeta_W"]


def remainder(corrections, order, only_degree=None, all_pairs=False):
    tails = {g: [(zero, m, Fraction(c)) for c, m in terms]
             for g, terms in s.boundary.tail.items()}
    for exponent, correction in corrections.items():
        for g, terms in correction.items():
            for m, c in terms.items():
                if c:
                    tails.setdefault(g, []).append((exponent, m, c))

    def append(poly, exponent, multiplier, head, coefficient):
        for added, m, c in tails.get(head, []):
            combined = tuple(a + b for a, b in zip(exponent, added))
            if order is not None and sum(combined) > order:
                continue
            key = combined, base.multiply(multiplier, m)
            poly[key] = poly.get(key, 0) + coefficient * c
            if not poly[key]:
                del poly[key]

    output = {}
    changed = set().union(*(set(correction) for correction in corrections.values()))
    pair_indices = set().union(*(s.bygen[g] for g in changed))
    if all_pairs:
        pair_indices = range(len(s.pairs))
    for index in sorted(pair_indices):
        f, g = s.pairs[index]
        common = set(f) & set(g)
        left = tuple(v for v in g if v not in common)
        right = tuple(v for v in f if v not in common)
        poly = {}
        append(poly, zero, left, f, -1)
        append(poly, zero, right, g, 1)
        residual = defaultdict(Fraction)
        while poly:
            key = max(poly, key=lambda item: (
                -sum(item[0]), sum(s.scroll.weight[v] for v in item[1]), item))
            coefficient = poly.pop(key)
            exponent, m = key
            head = next((h for h in base.generators
                         if base.quotient(m, h) is not None), None)
            if head is None:
                residual[exponent, m] += coefficient
            else:
                append(poly, exponent, base.quotient(m, head), head, coefficient)
        for (exponent, m), coefficient in residual.items():
            if coefficient and (only_degree is None or sum(exponent) == only_degree):
                output[index, exponent, m] = coefficient
    return output


def encode(correction):
    return [[pretty(g), pretty(m), str(c)]
            for g, terms in correction.items() for m, c in terms.items() if c]


def solve(weight, residual, preserve=True):
    unknowns, rows = s.rowsfor(weight)
    n = len(unknowns)
    augmented = {key: dict(row) for key, row in rows.items()}
    for key, c in residual.items():
        augmented.setdefault(key, {})[n] = -c
    matrix = list(augmented.values())
    if preserve:
        matrix += [{i: Fraction(1)} for i, (g, m) in enumerate(unknowns)
                   if J.intersection(g) and not J.intersection(m)]
    pivots, _ = base.row_reduce(matrix, n + 1)
    result = {"weight": weight, "unknowns": n, "rank": len(pivots),
              "residual_count": len(residual), "preserve_J": preserve}
    if n in pivots:
        result["liftable"] = False
        return result, None
    values = {n: Fraction(1)}
    for i in sorted(pivots, reverse=True):
        coefficient = -sum(c * values.get(j, 0) for j, c in pivots[i].items() if j != i)
        if coefficient:
            values[i] = coefficient
    correction = defaultdict(dict)
    for i, c in values.items():
        if i != n and c:
            g, m = unknowns[i]
            correction[g][m] = c
    result.update(liftable=True, correction=encode(correction))
    return result, dict(correction)


if __name__ == "__main__":
    records = []
    self_lifts = {}
    for i, (label, weight) in enumerate(zip(labels, weights)):
        exponent = tuple(int(j == i) for j in range(3))
        residual = remainder({exponent: old_lifts[1 << i]}, 2)
        assert all(e == tuple(2 * a for a in exponent) for _, e, _ in residual)
        column = {(index, m): c for (index, _, m), c in residual.items()}
        record, correction = solve(tuple(2 * a for a in weight), column)
        record["direction"] = label
        records.append(record)
        self_lifts[tuple(2 * a for a in exponent)] = correction
        print("SELF", json.dumps(record), flush=True)
    output = {"self_quadratic": records}
    (unit / "temp/section-ring/coupled-union-ordinary-self.json").write_text(
        json.dumps(output, indent=2) + "\n")
