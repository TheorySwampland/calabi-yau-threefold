"""Exact integration of the new alpha-character exterior bend.

Run with uv run python <path-to-this-file>. Standard library only.
Only pairs whose old syzygy uses a newly changed equation are checked.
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
path, d, y = scroll.path, boundary.d, boundary.y
tail = {g: [(value, 0, target) for value, _, target in terms] for g, terms in scroll.tail.items()}
bend = {tuple(sorted((d, path[i]))): [(1, 1, tuple(sorted((y, path[i + 1]))))]
        for i in range(1, 18)}
tail.update(bend)
weight = {v: scroll.weight[v] + 10000 * boundary.degree[v][boundary.independent.index(path[0])]
          for v in base.vertices}
for generator, terms in tail.items():
    assert all(sum(weight[v] for v in generator) > sum(weight[v] for v in target) for _, _, target in terms)
pairs = [(f, g) for f, g in combinations(base.generators, 2) if set(f) & set(g)]
syzygies = list(boundary.syzygies())
indices = [i for i, syzygy in enumerate(syzygies) if any(g in bend for _, _, g in syzygy)]


def reduce(poly):
    out = defaultdict(int)
    while poly:
        key = max(poly, key=lambda key: (sum(weight[v] for v in key[1]), key))
        coefficient = poly.pop(key)
        power, monomial = key
        generator = next((g for g in base.generators if base.quotient(monomial, g) is not None), None)
        if generator is None:
            out[key] += coefficient
            continue
        multiplier = base.quotient(monomial, generator)
        for value, exponent, target in tail.get(generator, []):
            key = power + exponent, base.multiply(multiplier, target)
            poly[key] = poly.get(key, 0) + coefficient * value
            if not poly[key]:
                del poly[key]
    return {key: value for key, value in out.items() if value}


if __name__ == "__main__":
    failure = []
    for index in indices:
        first, second = pairs[index]
        common = set(first) & set(second)
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        poly = defaultdict(int)
        for value, power, target in tail.get(first, []):
            poly[power, base.multiply(left, target)] -= value
        for value, power, target in tail.get(second, []):
            poly[power, base.multiply(right, target)] += value
        remainder = reduce({key: value for key, value in poly.items() if value})
        if remainder:
            failure.append({"pair": [base.monomial_name(first), base.monomial_name(second)],
                            "remainder": [[power, base.monomial_name(m), value] for (power, m), value in remainder.items()]})
    print(json.dumps({"new_bend_equation_count": len(bend), "affected_pair_count": len(indices),
                      "failure_count": len(failure), "failure": failure}, indent=2))
    assert not failure
