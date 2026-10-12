"""Bounded monic Buchberger check over Z[delta,sigma,rho,tau]."""

from itertools import combinations
import json


VARIABLE = ("u", "v", "a", "b", "c", "d", "p", "q", "delta", "sigma", "rho", "tau")
WEIGHT = (1, 1, 2, 2, 2, 2, 2, 2)


def monomial(word):
    result = [0] * len(VARIABLE)
    for name in word.split():
        result[VARIABLE.index(name)] += 1
    return tuple(result)


def polynomial(*terms):
    return {monomial(word): coefficient for coefficient, word in terms}


def add(target, source, multiplier, coefficient):
    for exponent, value in source.items():
        key = tuple(x + y for x, y in zip(exponent, multiplier))
        target[key] = target.get(key, 0) + coefficient * value
        if not target[key]:
            del target[key]


def order(exponent):
    return sum(x * w for x, w in zip(exponent[:8], WEIGHT)), exponent[:8], exponent[8:]


RELATION = [
    ("ac", polynomial((1, "a c"), (1, "rho tau u u"))),
    ("pc", polynomial((1, "p c"), (1, "rho tau u b"))),
    ("ab", polynomial((1, "a b"), (-1, "u p"), (1, "delta sigma v p"))),
    ("aq", polynomial((1, "a q"), (-1, "tau u d"))),
    ("pq", polynomial((1, "p q"))),
    ("pd", polynomial((1, "p d"), (-1, "v a"))),
    ("cd", polynomial((1, "c d"), (1, "rho u q"), (1, "sigma v q"))),
    ("bq", polynomial((1, "b q"), (-1, "delta v c"))),
    ("bd", polynomial((1, "b d"), (1, "delta sigma v v"))),
    ("uv", polynomial((1, "u v"))),
]
LEADING = [max(poly, key=order) for _, poly in RELATION]
assert all(poly[lead] == 1 and not any(lead[8:]) for (_, poly), lead in zip(RELATION, LEADING))


def reduce_polynomial(poly):
    poly = dict(poly)
    remainder = {}
    while poly:
        term = max(poly, key=order)
        for (_, relation), leading in zip(RELATION, LEADING):
            if all(x >= y for x, y in zip(term, leading)):
                multiplier = tuple(x - y for x, y in zip(term, leading))
                add(poly, relation, multiplier, -poly[term])
                break
        else:
            remainder[term] = poly.pop(term)
    return remainder


checked = []
for i, j in combinations(range(len(RELATION)), 2):
    lcm = tuple(max(x, y) for x, y in zip(LEADING[i], LEADING[j]))
    pair = {}
    add(pair, RELATION[i][1], tuple(x - y for x, y in zip(lcm, LEADING[i])), 1)
    add(pair, RELATION[j][1], tuple(x - y for x, y in zip(lcm, LEADING[j])), -1)
    remainder = reduce_polynomial(pair)
    assert not remainder, (RELATION[i][0], RELATION[j][0], remainder)
    checked.append([RELATION[i][0], RELATION[j][0]])

print(json.dumps({"coefficient_ring": "Z[delta,sigma,rho,tau]", "relation_count": len(RELATION), "pair_count": len(checked), "all_remainders_zero": True, "pairs": checked}, indent=2))
