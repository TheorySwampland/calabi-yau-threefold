"""Exact three-parameter continuation suggested by a cubic hull triple.

Run with uv run python <path-to-this-file>. Standard library only.
Only old pairs whose reductions encounter a changed equation are checked.
"""

import importlib.util
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "boundary", unit / "work/flag-resonant-scroll-boundary-calculation.py"
)
boundary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(boundary)
base, scroll = boundary.base, boundary.scroll
u, v, a, b, c, d, p, q, x, y, T = (boundary.u, boundary.v, boundary.a, boundary.b, boundary.c,
                                  boundary.d, boundary.p, boundary.q, boundary.x, boundary.y, boundary.T)
path = scroll.path
mon = lambda *variables: tuple(sorted(variables))
tail = {g: [(value, (0, 0, 0), target) for value, _, target in terms] for g, terms in scroll.tail.items()}
change = defaultdict(list)


def add(generator, coefficient, exponent, target):
    change[generator].append((coefficient, exponent, target))


add(mon(a, q), 1, (1, 0, 0), mon(path[-1], d))
add(mon(a, c), 1, (1, 0, 0), mon(u, path[-1]))
for vertex in (y, 3, 4, 5, 6):
    add(mon(u, vertex), -1, (1, 0, 0), mon(vertex, path[-1]))
for generator, target in ((mon(y, T), mon(v, p)), (mon(y, q), mon(v, T)),
                          (mon(y, c), mon(b, T)), (mon(u, y), mon(p, T))):
    add(generator, 1, (0, 1, 0), target)
for i in range(1, 17):
    add(mon(path[i], path[-1]), 1, (0, 0, 1), mon(y, path[i + 1]))
for j in range(2, 18):
    add(mon(path[0], path[j]), 1, (1, 0, 1), mon(y, path[j]))
for generator, terms in change.items():
    tail.setdefault(generator, []).extend(terms)
functional = (100000, 100000, 0, 0, 0, 0, 300000, 0, 0)
weight = {variable: scroll.weight[variable] + sum(a * b for a, b in zip(functional, boundary.degree[variable]))
          for variable in base.vertices}
for generator, terms in tail.items():
    assert all(sum(weight[v] for v in generator) > sum(weight[v] for v in target) for _, _, target in terms)
pairs = [(f, g) for f, g in combinations(base.generators, 2) if set(f) & set(g)]
syzygies = list(boundary.syzygies())
indices = [i for i, syzygy in enumerate(syzygies) if any(g in change for _, _, g in syzygy)]


def reduce(poly):
    out = defaultdict(int)
    while poly:
        key = max(poly, key=lambda key: (sum(weight[v] for v in key[1]), key))
        coefficient = poly.pop(key)
        exponent, monomial = key
        generator = next((g for g in base.generators if base.quotient(monomial, g) is not None), None)
        if generator is None:
            out[key] += coefficient
            continue
        multiplier = base.quotient(monomial, generator)
        for value, extra, target in tail.get(generator, []):
            target_key = tuple(a + b for a, b in zip(exponent, extra)), base.multiply(multiplier, target)
            poly[target_key] = poly.get(target_key, 0) + coefficient * value
            if not poly[target_key]:
                del poly[target_key]
    return {key: value for key, value in out.items() if value}


if __name__ == "__main__":
    failure = []
    for index in indices:
        first, second = pairs[index]
        common = set(first) & set(second)
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        poly = defaultdict(int)
        for coefficient, exponent, target in tail.get(first, []):
            poly[exponent, base.multiply(left, target)] -= coefficient
        for coefficient, exponent, target in tail.get(second, []):
            poly[exponent, base.multiply(right, target)] += coefficient
        remainder = reduce({key: value for key, value in poly.items() if value})
        if remainder:
            failure.append({"pair": [base.monomial_name(first), base.monomial_name(second)],
                            "remainder": [[exponent, base.monomial_name(m), value] for (exponent, m), value in remainder.items()]})
    print(json.dumps({"changed_equation_count": len(change), "affected_pair_count": len(indices),
                      "failure_count": len(failure), "failure": failure}, indent=2))
    assert not failure
