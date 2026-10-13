"""New B-path scroll continuation of the resonant fiber.

Run with uv run python <path-to-this-file>. Standard library only.
Only shared pairs involving a new scroll equation are checked.
"""

import importlib.util
import json
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "resonant", unit / "work/flag-resonant-continuation-calculation.py"
)
resonant = importlib.util.module_from_spec(spec)
spec.loader.exec_module(resonant)
base = resonant.base
u = resonant.u
apex_name = next((arg.split("=", 1)[1] for arg in sys.argv if arg.startswith("--apex=")), "u")
apex = {"u": resonant.u, "a": resonant.a, "c": resonant.c, "y": resonant.y}[apex_name]
path = list(range(11, 30))  # z_i=b_(i+3), 0<=i<=18.
weight = dict(resonant.weight)
height = {v: 0 for v in base.vertices}
height.update({v: i * i for i, v in enumerate(path)})
weight.update({v: 100 * height[v] + resonant.weight[v] for v in path})
tail = {
    g: [(value, 0, target) for value, _, target in terms]
    for g, terms in resonant.tail.items()
}
scroll = {}
for i, j in combinations(range(len(path)), 2):
    if j == i + 1:
        continue
    g = tuple(sorted((path[i], path[j])))
    if i == 0:
        target = tuple(sorted((apex, path[j - 1])))
    else:
        target = tuple(sorted((path[(i + j) // 2], path[(i + j + 1) // 2])))
    power = sum(height[v] for v in g) - sum(height[v] for v in target)
    assert power > 0
    assert sum(weight[v] for v in g) > sum(weight[v] for v in target)
    assert g in base.genset and g not in tail
    scroll[g] = [(1, power, target)]
tail.update(scroll)


def reduce_polynomial(poly):
    poly = {key: value for key, value in poly.items() if value}
    out = defaultdict(int)
    while poly:
        key = max(poly, key=lambda key: (sum(weight[i] for i in key[1]), key))
        coefficient = poly.pop(key)
        power, monomial = key
        generator = next((g for g in base.generators if base.quotient(monomial, g) is not None), None)
        if generator is None:
            out[key] += coefficient
            continue
        multiplier = base.quotient(monomial, generator)
        for value, exponent, target in tail.get(generator, []):
            target_key = power + exponent, base.multiply(multiplier, target)
            poly[target_key] = poly.get(target_key, 0) + coefficient * value
            if not poly[target_key]:
                del poly[target_key]
    return {key: value for key, value in out.items() if value}


def normal_form(monomial):
    out = defaultdict(int)
    for (_, target), value in reduce_polynomial({(0, monomial): 1}).items():
        out[target] += value
    return {m: v for m, v in out.items() if v}


if __name__ == "__main__":
    count = 0
    failure = []
    for first, second in combinations(base.generators, 2):
        if first not in scroll and second not in scroll:
            continue
        common = set(first) & set(second)
        if not common:
            continue
        count += 1
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        poly = defaultdict(int)
        for value, power, monomial in tail.get(first, []):
            poly[power, base.multiply(left, monomial)] -= value
        for value, power, monomial in tail.get(second, []):
            poly[power, base.multiply(right, monomial)] += value
        remainder = reduce_polynomial(poly)
        if remainder:
            failure.append({"pair": [base.monomial_name(first), base.monomial_name(second)],
                            "remainder": [[power, base.monomial_name(m), value]
                                          for (power, m), value in remainder.items()]})
    print(json.dumps({"apex": apex_name, "new_scroll_equation_count": len(scroll), "new_shared_pair_count": count,
                      "failure_count": len(failure), "failure": failure}, indent=2))
    assert not failure
