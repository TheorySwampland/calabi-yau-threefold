"""Reproduce the four local calculations recorded in section-ring-local.md.

The functions and driver are promoted from the already executed exploration
calculation. The B shortcut applies to the manifold links used here; it is not
an algorithm for arbitrary simplicial complexes.
"""

from collections import defaultdict
from itertools import combinations, product
import json


def cyclic(n):
    edges = [frozenset((i, (i + 1) % n)) for i in range(n)]
    return {a | b for a, b in combinations(edges, 2) if a.isdisjoint(b)}


def cs(left, right):
    f = min(left, key=lambda x: tuple(sorted(x)))
    g = min(right, key=lambda x: tuple(sorted(x)))
    mapping = dict(zip(sorted(g), sorted(f)))
    next_vertex = max(set().union(*left)) + 1
    for vertex in sorted(set().union(*right) - g):
        mapping[vertex] = next_vertex
        next_vertex += 1
    return (left - {f}) | {
        frozenset(mapping[vertex] for vertex in facet)
        for facet in right - {g}
    }


def faces(facets):
    return {
        frozenset(face)
        for facet in facets
        for size in range(len(facet) + 1)
        for face in combinations(sorted(facet), size)
    }


def link(facets, support):
    return {facet - support for facet in facets if support <= facet}


def B(facets):
    face_set = faces(facets)
    vertices = set().union(*facets)
    result = []
    for size in range(2, min(len(vertices), max(map(len, facets)) + 1) + 1):
        # AC Proposition 4.7: a 2-sphere with >5 vertices only has pairs in B.
        if size > 2 and len(vertices) > 5:
            continue
        for support in map(frozenset, combinations(sorted(vertices), size)):
            if all(
                (facet | support) - {vertex} in face_set
                for facet in facets
                for vertex in support
            ):
                result.append(support)
    return result


def run(complex_facets):
    vertices = sorted(set().union(*complex_facets))
    edge = frozenset((0, 1))
    cycle = link(complex_facets, edge)
    cycle_vertices = set().union(*cycle)
    neighbors = {
        vertex: set().union(*(facet - {vertex} for facet in cycle if vertex in facet))
        for vertex in cycle_vertices
    }
    vertex_B = {
        vertex: B(link(complex_facets, frozenset((vertex,))))
        for vertex in vertices
    }
    edge_B = {
        support: B(link(complex_facets, support))
        for support in faces(complex_facets)
        if len(support) == 2
        and len(set().union(*link(complex_facets, support))) <= 4
    }
    generators = []
    support_list = [
        (frozenset((vertex,)), negative_supports)
        for vertex, negative_supports in vertex_B.items()
    ] + list(edge_B.items())
    for positive, negative_supports in support_list:
        for negative in negative_supports:
            for exponents in product(range(1, len(negative) + 1), repeat=len(positive)):
                if sum(exponents) != len(negative):
                    continue
                monomial = dict(zip(sorted(positive), exponents))
                transverse_positive = set(positive) - edge
                transverse_negative = negative - edge
                if len(transverse_positive) == 1:
                    vertex = next(iter(transverse_positive))
                    if vertex in cycle_vertices and transverse_negative == neighbors[vertex]:
                        generators.append({
                            "i": vertex,
                            "degree": 2 - monomial[vertex],
                            "a": monomial,
                            "b": sorted(negative),
                        })
    return {
        "edge_cycle": len(cycle_vertices),
        "cycle_edges": sorted(map(sorted, cycle)),
        "vertex_B": {
            vertex: [sorted(support) for support in supports]
            for vertex, supports in vertex_B.items()
            if supports
        },
        "local_generators": generators,
    }


def summarize(complex_facets, r):
    grouped = defaultdict(list)
    for vertex in sorted(set().union(*complex_facets)):
        vertex_link = link(complex_facets, frozenset((vertex,)))
        face_set = faces(vertex_link)
        f_vector = tuple(sum(len(face) == size for face in face_set) for size in (1, 2, 3))
        supports = B(vertex_link)
        grouped[(f_vector, len(supports))].append(vertex)
    result = run(complex_facets)
    cycle_vertices = set().union(*link(complex_facets, frozenset((0, 1))))
    generators = result["local_generators"]
    result.update({
        "r": r,
        "vertex_link_group": [
            {"f": f_vector, "B_size": count, "vertex": vertices}
            for (f_vector, count), vertices in grouped.items()
        ],
        "missing_degree_0": sorted(
            cycle_vertices - {item["i"] for item in generators if item["degree"] == 0}
        ),
        "missing_degree_1": sorted(
            cycle_vertices - {item["i"] for item in generators if item["degree"] == 1}
        ),
        "other_degree": sorted({item["degree"] for item in generators} - {0, 1}),
    })
    return result


if __name__ == "__main__":
    complex_facets = cyclic(12)
    for _ in range(3):
        complex_facets = cs(complex_facets, cyclic(12))
    output = []
    for r in range(4):
        output.append(summarize(complex_facets, r))
        complex_facets = cs(complex_facets, cyclic(11))
    print(json.dumps(output, indent=2))
