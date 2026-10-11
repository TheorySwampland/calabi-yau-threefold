"""Record the new first-order syzygy test for the fixed-a0 flag sequence.

Run with uv run <path-to-this-file>. This uses the existing facet operations,
without repeating their Hilbert-series or flagness checks. The calculation
was first run inline for n=29,...,32; no further run was needed for promotion.
"""

import importlib.util
from itertools import combinations
from pathlib import Path


source = Path(__file__).with_name("low-chern-flag-calculation.py")
spec = importlib.util.spec_from_file_location("flag", source)
flag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(flag)

facets = flag.join_cycles(8, 23)
for edge, vertex in [(frozenset((1, 9)), 31), (frozenset((7, 30)), 32)]:
    facets = flag.subdivide_edge(facets, edge, vertex)

distinguished = frozenset((0, 8))
for n in range(29, 33):
    vertices = set().union(*facets)
    edges = {frozenset(pair) for facet in facets for pair in combinations(facet, 2)}
    link_edges = {facet - distinguished for facet in facets if distinguished <= facet}
    link_vertices = set().union(*link_edges)
    adjacency = {
        vertex: set().union(*(edge - {vertex} for edge in link_edges if vertex in edge))
        for vertex in link_vertices
    }
    print("n", n, "edge", sorted(distinguished), "link", sorted(map(sorted, link_edges)))
    for middle in sorted(link_vertices):
        negative = adjacency[middle]
        for endpoint in sorted(distinguished):
            positive = {endpoint, middle}
            witness = []
            for factor in negative:
                for outside in sorted(vertices - negative):
                    if (
                        frozenset((factor, outside)) not in edges
                        and len({factor, outside}) == 2
                        and all(
                            frozenset(pair) in edges
                            for pair in combinations(positive | {outside}, 2)
                        )
                    ):
                        witness.append((factor, outside))
            print(
                "middle", middle, "negative", sorted(negative),
                "end", endpoint, "lift", not witness, "witness", witness[:2],
            )
    new_vertex = max(vertices) + 1
    facets = flag.subdivide_edge(facets, distinguished, new_vertex)
    distinguished = frozenset((0, new_vertex))
