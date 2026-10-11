from itertools import combinations
from math import comb
import json


def cyclic(n):
    edges = [frozenset((i, (i + 1) % n)) for i in range(n)]
    return {a | b for a, b in combinations(edges, 2) if a.isdisjoint(b)}


def connected_sum(left, right):
    f = min(left, key=lambda x: tuple(sorted(x)))
    g = min(right, key=lambda x: tuple(sorted(x)))
    mapping = dict(zip(sorted(g), sorted(f)))
    next_vertex = max(set().union(*left)) + 1
    for vertex in sorted(set().union(*right) - g):
        mapping[vertex] = next_vertex
        next_vertex += 1
    return (left - {f}) | {frozenset(mapping[v] for v in face) for face in right - {g}}


def invariant(facets):
    f = [1] + [len({face for facet in facets for face in combinations(sorted(facet), k)}) for k in range(1, 5)]
    h = [sum((-1) ** (j - i) * comb(4 - i, 4 - j) * f[i] for i in range(j + 1)) for j in range(5)]
    triangle_incidence = {}
    for facet in facets:
        for triangle in combinations(sorted(facet), 3):
            triangle_incidence[triangle] = triangle_incidence.get(triangle, 0) + 1
    return {'f': f, 'h': h, 'degree': len(facets), 'formal_c2_H': 12 * f[1] - 2 * len(facets), 'triangle_incidence': sorted(set(triangle_incidence.values()))}


base = cyclic(12)
for _ in range(3):
    base = connected_sum(base, cyclic(12))
output = []
for r in range(4):
    data = invariant(base)
    data['r'] = r
    data['matches_formula'] = data['h'] == [1, 32 + 7*r, 144 + 28*r, 32 + 7*r, 1]
    output.append(data)
    base = connected_sum(base, cyclic(11))
print(json.dumps(output, indent=2))
