"""Exact finite certificates for the two unbounded sphere constructions.

Run with: uv run --no-project python <this-file>
The induction and smoothability proof are in the companion Markdown note.
No external package or filesystem write is used by this script.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, prod


def closure(facets):
    return {
        frozenset(face)
        for facet in facets
        for size in range(len(facet) + 1)
        for face in combinations(sorted(facet), size)
    }


def join(left, right):
    return {a | b for a in left for b in right}


def stellar(facets, face, vertex):
    face = frozenset(face)
    assert any(face <= facet for facet in facets)
    answer = {facet for facet in facets if not face <= facet}
    for facet in facets:
        if face <= facet:
            for old_vertex in face:
                answer.add((facet - {old_vertex}) | {vertex})
    return answer


def link(facets, face):
    face = frozenset(face)
    return closure({facet - face for facet in facets if face <= facet})


def h_vector(facets):
    faces = closure(facets)
    dimension = max(map(len, facets))
    f = [sum(len(face) == size for face in faces) for size in range(dimension + 1)]
    return [
        sum((-1) ** (k - i) * comb(dimension - i, k - i) * f[i]
            for i in range(k + 1))
        for k in range(dimension + 1)
    ]


def minimal_nonfaces(facets):
    faces = closure(facets)
    vertices = sorted(set().union(*facets))
    # A minimal nonface has at most dim(complex)+2 vertices.
    answer = []
    for size in range(2, max(map(len, facets)) + 2):
        for candidate in combinations(vertices, size):
            candidate = frozenset(candidate)
            if candidate not in faces and all(
                candidate - {v} in faces for v in candidate
            ):
                answer.append(candidate)
    return answer


def check_moment_fiber(facets):
    """One distinct rational point per facet in the fiber (1,0,0,0)."""
    points = set()
    for facet in sorted(facets, key=lambda f: sorted(f)):
        weight = {
            j: prod(Fraction(-k, j - k) for k in facet if k != j)
            for j in facet
        }
        assert all(weight.values())
        assert [sum(weight[j] * j**r for j in facet) for r in range(4)] == [1, 0, 0, 0]
        points.add(tuple(sorted(weight.items())))
    assert len(points) == len(facets)


def first_seed():
    facets = {frozenset(face) for face in combinations(range(1, 5), 3)}
    for vertex in range(5, 15):
        chosen = min(facets, key=lambda f: sorted(f))
        facets = stellar(facets, chosen, vertex)
    assert h_vector(facets) == [1, 11, 11, 1]
    poles = {frozenset({15}), frozenset({16})}
    sphere = join(facets, poles)
    return sphere, (15, 14)


def cycle(start, length):
    return {
        frozenset({start + i, start + (i + 1) % length})
        for i in range(length)
    }


def second_seed():
    return join(cycle(1, 8), cycle(9, 8)), (1, 9)


def cyclic_four_sphere(number_of_vertices):
    edges = cycle(1, number_of_vertices)
    return {a | b for a in edges for b in edges if not a & b}


def first_cyclic_seed():
    return cyclic_four_sphere(9), (2, 4)


def second_cyclic_seed():
    return cyclic_four_sphere(11), (2, 5)


def certify(name, seed, middle, max_generator_degree, initial_b=12, number_of_steps=8):
    facets, edge = seed()
    initial_link = link(facets, edge)
    for step in range(number_of_steps + 1):
        b = initial_b + step
        h = h_vector(facets)
        assert h == [1, b, middle(b), b, 1]
        assert len(set().union(*facets)) == b + 4
        assert len(facets) == sum(h)
        missing = minimal_nonfaces(facets)
        degrees = sorted({len(face) for face in missing})
        assert max(degrees) <= max_generator_degree
        assert link(facets, edge) == initial_link
        check_moment_fiber(facets)
        print(name, "b=", b, "h=", h, "facet=", len(facets),
              "minimal_nonface_degree=", degrees)
        new_vertex = b + 5
        facets = stellar(facets, edge, new_vertex)
        edge = (edge[0], new_vertex)


certify("first", first_seed, lambda b: b + 10, 3)
certify("second", second_seed, lambda b: 2 * b + 14, 2)
certify("first_cyclic", first_cyclic_seed, lambda b: b + 10, 3, initial_b=5)
certify("second_cyclic", second_cyclic_seed, lambda b: 2 * b + 14, 3, initial_b=7)
print("ALL COMBINATORIAL AND RATIONAL FIBER ASSERTIONS PASSED")
