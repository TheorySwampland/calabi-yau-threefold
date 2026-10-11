"""Exact combinatorial and polynomial calculation for section-ring-global.md.

Only the Python standard library is used. The output checks the relevant
monomial Groebner criterion and the actual localized polynomial family;
it does not compute a versal base or claim to smooth the projective scheme.
"""

from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, combinations_with_replacement, product
from math import comb
from pathlib import Path
import json


local_path = Path(__file__).with_name("section-ring-local-calculation.py")
local_spec = spec_from_file_location("section_ring_local", local_path)
local = module_from_spec(local_spec)
local_spec.loader.exec_module(local)


def degree_zero(facets):
    vertices = sorted(set().union(*facets))
    size = max(vertices) + 1
    support_list = []
    for vertex in vertices:
        support = frozenset((vertex,))
        support_list.append((support, local.B(local.link(facets, support))))
    for support in local.faces(facets):
        if len(support) == 2 and len(set().union(*local.link(facets, support))) <= 4:
            support_list.append((support, local.B(local.link(facets, support))))
    result = []
    for positive, negatives in support_list:
        for negative in negatives:
            for exponents in product(range(1, len(negative) + 1), repeat=len(positive)):
                if sum(exponents) != len(negative):
                    continue
                monomial = dict(zip(sorted(positive), exponents))
                degree = tuple(monomial.get(v, 0) - (v in negative) for v in range(size))
                result.append({
                    "a": monomial,
                    "b": sorted(negative),
                    "c": degree,
                    "transverse_weight": sum(degree[2:]),
                })
    return sorted(result, key=lambda item: (tuple(item["a"].items()), item["b"]))


def weight_summary(facets):
    source = degree_zero(facets)
    cycle = local.link(facets, frozenset((0, 1)))
    vertices = set().union(*cycle)
    neighbors = {
        vertex: set().union(*(facet - {vertex} for facet in cycle if vertex in facet))
        for vertex in vertices
    }
    targets = {
        tuple(power if j == i else -1 if j in neighbors[i] else 0
              for j in range(2, len(source[0]["c"]))): (i, power)
        for i in vertices
        for power in range(3, 9)
    }
    pair = []
    for first, second in combinations_with_replacement(source, 2):
        degree = tuple(a + b for a, b in zip(first["c"][2:], second["c"][2:]))
        if degree in targets:
            pair.append({
                "target": targets[degree],
                "first": {"a": first["a"], "b": first["b"]},
                "second": {"a": second["a"], "b": second["b"]},
            })
    return {
        "source_count": len(source),
        "transverse_weight_count": dict(Counter(item["transverse_weight"] for item in source)),
        "positive_pair": pair,
    }


def minimal_nonface(facets):
    face_set = local.faces(facets)
    vertices = sorted(set().union(*facets))
    result = []
    for size in range(2, max(map(len, facets)) + 2):
        for support in map(frozenset, combinations(vertices, size)):
            if support not in face_set and all(support - {v} in face_set for v in support):
                result.append(support)
    return result


def common_coordinate_check(facets, generators, a, b, coordinate=0):
    """Check every nonzero coefficient of a Buchberger S-polynomial.

    Both deformations have coordinate 0 in the negative support. Thus an
    S-polynomial residual has no x_0. Membership in the monomial ideal is
    then membership in the unchanged subideal, so no higher correction
    arises during reduction.
    """
    assert coordinate in b and coordinate not in a
    face_set = local.faces(facets)
    residual_count = 0
    failure = []
    for first, second in combinations(generators, 2):
        if (b <= first) != (b <= second):
            residual_count += 1
            support = ((first | second) - b) | set(a)
            assert coordinate not in support
            if support in face_set:
                failure.append([sorted(first), sorted(second), sorted(support)])
    return {"residual_count": residual_count, "failure": failure}


def add_term(polynomial, exponent, coefficient):
    exponent = tuple(exponent)
    polynomial[exponent] = polynomial.get(exponent, 0) + coefficient
    if polynomial[exponent] == 0:
        del polynomial[exponent]


def translate(polynomial, size, left, right, center):
    """Set x0=1, x1=u, x_left=X_left+s*u*z, x_right=X_right+t*z^2."""
    result = {}
    for exponent, coefficient in polynomial.items():
        for first in range(exponent[left] + 1):
            for second in range(exponent[right] + 1):
                shifted = list(exponent)
                shifted[0] = 0
                shifted[left] -= first
                shifted[right] -= second
                shifted[1] += first
                shifted[size] += first
                shifted[size + 1] += second
                shifted[center] += first + 2 * second
                factor = comb(exponent[left], first) * comb(exponent[right], second)
                add_term(result, shifted, coefficient * factor)
    return result


def normal_form(polynomial, size, left, right, center, nonedge):
    """Reduce by q=X_left*X_right-s*t*u*z^3 and the other cycle nonedges."""
    result = {}
    target = frozenset((left, right))
    for exponent, coefficient in polynomial.items():
        reduced = list(exponent)
        power = min(reduced[left], reduced[right])
        reduced[left] -= power
        reduced[right] -= power
        reduced[1] += power
        reduced[size] += power
        reduced[size + 1] += power
        reduced[center] += 3 * power
        support = {v for v in range(2, size) if reduced[v]}
        if any(pair != target and pair <= support for pair in nonedge):
            continue
        add_term(result, reduced, coefficient)
    return result


def chart_check(facets, center):
    size = max(set().union(*facets)) + 1
    edge = frozenset((0, 1))
    cycle = local.link(facets, edge)
    cycle_vertices = set().union(*cycle)
    neighbors = set().union(*(facet - {center} for facet in cycle if center in facet))
    left, right = sorted(neighbors)
    assert left == 2
    first_a, first_b = {1: 1, center: 1}, frozenset((0, left))
    second_a, second_b = {center: 2}, frozenset((0, right))
    assert first_b in local.B(local.link(facets, frozenset(first_a)))
    assert second_b in local.B(local.link(facets, frozenset(second_a)))
    generators = minimal_nonface(facets)
    assert frozenset((0, left, right)) in generators
    nonedge = {
        pair for pair in map(frozenset, combinations(sorted(cycle_vertices), 2))
        if pair not in cycle
    }
    first_check = common_coordinate_check(facets, generators, first_a, first_b)
    second_check = common_coordinate_check(facets, generators, second_a, second_b)
    assert not first_check["failure"] and not second_check["failure"]
    failures = []
    for generator in generators:
        polynomial = {}
        exponent = [int(v in generator) for v in range(size)] + [0, 0]
        add_term(polynomial, exponent, 1)
        for parameter, a, b in ((size, first_a, first_b), (size + 1, second_a, second_b)):
            if b <= generator:
                correction = [int(v in generator - b) + a.get(v, 0) for v in range(size)] + [0, 0]
                correction[parameter] = 1
                add_term(polynomial, correction, -1)
        shifted = translate(polynomial, size, left, right, center)
        remainder = normal_form(shifted, size, left, right, center, nonedge)
        if remainder:
            failures.append({"generator": sorted(generator), "remainder": repr(remainder)})
    # Every local nonedge has a global generator lift using only the edge
    # coordinates as additional factors. This is used in the reverse
    # inclusion proof in the note; x1=u is invertible on this chart.
    lifted_pair = {generator - edge for generator in generators if len(generator - edge) == 2}
    assert nonedge <= lifted_pair
    assert not failures
    return {
        "vertex_count": size,
        "cycle_size": len(cycle_vertices),
        "center": center,
        "neighbor": [left, right],
        "generator_count": len(generators),
        "generator_degree_count": dict(Counter(map(len, generators))),
        "first_B_member": True,
        "second_B_member": True,
        "first_S_polynomial": first_check,
        "second_S_polynomial": second_check,
        "translated_global_relation_count": len(generators),
        "translated_relation_failure": failures,
        "local_nonedge_count": len(nonedge),
        "every_local_nonedge_has_global_lift": nonedge <= lifted_pair,
        "changed_local_equation": f"X{left}*X{right} - s*t*u*x{center}^3",
    }


if __name__ == "__main__":
    facets = local.cyclic(12)
    for _ in range(3):
        facets = local.cs(facets, local.cyclic(12))
    print(json.dumps({
        "K0_weight": weight_summary(facets),
        "K0_family": chart_check(facets, 27),
        "C6_family": chart_check(local.cyclic(6), 5),
    }, indent=2))
