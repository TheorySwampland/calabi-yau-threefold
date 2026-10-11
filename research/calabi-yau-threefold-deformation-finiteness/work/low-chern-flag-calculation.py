"""Construct flag 3-spheres with h=(1,n,4n+16,n,1) for every n >= 29.

Run with: uv run <path-to-this-file> [--n <integer>] [--show-facets]
Only Python's standard library is used. Vertex labels are integers.
"""

import argparse
import json
from itertools import combinations
from math import comb


def join_cycles(a, b):
    return {
        frozenset((i, (i + 1) % a, a + j, a + (j + 1) % b))
        for i in range(a)
        for j in range(b)
    }


def all_faces(facets):
    faces = {frozenset()}
    for facet in facets:
        for size in range(1, len(facet) + 1):
            faces.update(map(frozenset, combinations(facet, size)))
    return faces


def edge_link(facets, edge):
    return {face - edge for face in all_faces(facets) if edge <= face}


def cycle_length(link):
    vertices = {next(iter(face)) for face in link if len(face) == 1}
    edges = [face for face in link if len(face) == 2]
    assert vertices and all(len(face) <= 2 for face in link)
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    assert all(len(neighbor) == 2 for neighbor in adjacency.values())
    seen = set()
    pending = [min(vertices)]
    while pending:
        vertex = pending.pop()
        if vertex not in seen:
            seen.add(vertex)
            pending.extend(adjacency[vertex] - seen)
    assert seen == vertices
    return len(vertices)


def subdivide_edge(facets, edge, new_vertex):
    assert edge in all_faces(facets)
    assert new_vertex not in set().union(*facets)
    result = set()
    for facet in facets:
        if not edge <= facet:
            result.add(facet)
        else:
            for endpoint in edge:
                result.add((facet - {endpoint}) | {new_vertex})
    return result


def is_flag(faces):
    vertices = sorted(next(iter(face)) for face in faces if len(face) == 1)
    adjacency = {vertex: set() for vertex in vertices}
    for face in faces:
        if len(face) == 2:
            left, right = face
            adjacency[left].add(right)
            adjacency[right].add(left)

    def check_clique(clique, candidates):
        if frozenset(clique) not in faces:
            return False
        for index, vertex in enumerate(candidates):
            later = [other for other in candidates[index + 1:] if other in adjacency[vertex]]
            if not check_clique(clique + [vertex], later):
                return False
        return True

    return check_clique([], vertices)


def statistics(facets, distinguished_edge, stage, subdivided_link_length=None):
    faces = all_faces(facets)
    f = [sum(len(face) == size for face in faces) for size in range(5)]
    h = [
        sum((-1) ** (degree - size) * comb(4 - size, degree - size) * f[size]
            for size in range(degree + 1))
        for degree in range(5)
    ]
    flag = is_flag(faces)
    assert flag
    # Original vertices a3,a5,b5,b7 retain an induced square, witnessing failure of N2.
    induced_square = (
        all(frozenset((a, b)) in faces for a in (3, 5) for b in (13, 15))
        and frozenset((3, 5)) not in faces
        and frozenset((13, 15)) not in faces
    )
    assert induced_square
    return {
        "stage": stage,
        "f_vector": f[1:],
        "h_vector": h,
        "flag": flag,
        "induced_square": induced_square,
        "distinguished_edge": sorted(distinguished_edge),
        "distinguished_link_length": cycle_length(edge_link(facets, distinguished_edge)),
        "subdivided_link_length": subdivided_link_length,
    }


def construct(n):
    if n < 29:
        raise ValueError("This construction requires n >= 29.")
    facets = join_cycles(8, 23)
    distinguished = frozenset((0, 8))
    records = [statistics(facets, distinguished, "join")]
    for index, edge in enumerate((frozenset((1, 9)), frozenset((7, 30))), start=1):
        length = cycle_length(edge_link(facets, edge))
        assert length == 4
        new_vertex = max(set().union(*facets)) + 1
        facets = subdivide_edge(facets, edge, new_vertex)
        records.append(statistics(facets, distinguished, f"preparation {index}", length))
    assert records[-1]["h_vector"] == [1, 29, 132, 29, 1]
    assert records[-1]["distinguished_link_length"] == 6
    for current_n in range(30, n + 1):
        length = cycle_length(edge_link(facets, distinguished))
        assert length == 6
        new_vertex = max(set().union(*facets)) + 1
        facets = subdivide_edge(facets, distinguished, new_vertex)
        distinguished = frozenset((0, new_vertex))
        records.append(statistics(facets, distinguished, f"recurrence n={current_n}", length))
        assert records[-1]["h_vector"] == [1, current_n, 4 * current_n + 16, current_n, 1]
        assert records[-1]["distinguished_link_length"] == 6
    return facets, records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=32)
    parser.add_argument("--show-facets", action="store_true")
    args = parser.parse_args()
    facets, records = construct(args.n)
    result = {"n": args.n, "step": records}
    if args.show_facets:
        result["facet"] = sorted(sorted(facet) for facet in facets)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
