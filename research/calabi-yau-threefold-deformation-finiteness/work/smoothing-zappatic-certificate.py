"""Verify the regular unimodular cube triangulation using integer arithmetic.

Run with ``uv run smoothing-zappatic-certificate.py``. No dependency is needed.
The JSON beside this script contains the exact lifting and all tetrahedra.
"""

from collections import Counter
from itertools import combinations, permutations, product
import json
from math import prod
from pathlib import Path
import sys


def determinant(matrix):
    size = len(matrix)
    total = 0
    for perm in permutations(range(size)):
        inversions = sum(perm[i] > perm[j] for i in range(size) for j in range(i + 1, size))
        total += (-1) ** inversions * prod(matrix[i][perm[i]] for i in range(size))
    return total


def verify(data):
    points = [tuple(point) for point in data["points"]]
    assert points == [point for point in product((-1, 0, 1), repeat=4) if any(point)]
    tetrahedra = [tuple(tet) for tet in data["tetrahedra"]]
    assert len(set(tetrahedra)) == len(tetrahedra) == 384
    assert all(tuple(sorted(tet)) == tet and len(set(tet)) == 4 for tet in tetrahedra)
    assert set(index for tet in tetrahedra for index in tet) == set(range(80))
    perturbation = data["integer_perturbation"]
    assert len(perturbation) == 80 and all(type(value) is int for value in perturbation)
    coefficient, depth = data["quadratic_coefficient"], data["origin_depth"]
    heights = [coefficient * sum(value * value for value in point) + shift
               for point, shift in zip(points, perturbation)]
    minimum_gap = None
    inequality_count = 0
    for tet in tetrahedra:
        matrix = [points[index] for index in tet]
        assert any(all(point[axis] == sign for point in matrix)
                   for axis in range(4) for sign in (-1, 1))
        det = determinant(matrix)
        assert abs(det) == 1
        rhs = [heights[index] + depth for index in tet]
        alpha = []
        for column in range(4):
            replaced = [list(row) for row in matrix]
            for row in range(4):
                replaced[row][column] = rhs[row]
            alpha.append(determinant(replaced) // det)
        for index, point in enumerate(points):
            gap = heights[index] + depth - sum(x * a for x, a in zip(point, alpha))
            if index in tet:
                assert gap == 0
            else:
                assert gap > 0, (tet, index, gap)
                inequality_count += 1
                minimum_gap = gap if minimum_gap is None else min(minimum_gap, gap)
    edges = Counter(edge for tet in tetrahedra for edge in combinations(tet, 2))
    triangles = Counter(face for tet in tetrahedra for face in combinations(tet, 3))
    assert set(triangles.values()) == {2}
    bad = [face for face in triangles if all(edges[edge] >= 5 for edge in combinations(face, 2))]
    witness = tuple(data["witness_triangle"])
    assert witness in bad
    witness_tetrahedra = sorted(tet for tet in tetrahedra if set(witness).issubset(tet))
    assert witness == (3, 12, 13)
    assert witness_tetrahedra == [(3, 6, 12, 13), (3, 9, 12, 13)]
    assert tuple(a + b for a, b in zip(points[6], points[9])) == tuple(
        a + b for a, b in zip(points[3], points[12]))
    transverse_order = heights[6] + heights[9] - heights[3] - heights[12]
    assert transverse_order == 19965
    result = {
        "f_vector": [80, len(edges), len(triangles), len(tetrahedra)],
        "unimodular_simplex_count": len(tetrahedra),
        "strict_inequality_count": inequality_count,
        "minimum_gap": minimum_gap,
        "edge_valence_histogram": dict(sorted(Counter(edges.values()).items())),
        "bad_triangle_count": len(bad),
        "witness_vertex_index": witness,
        "witness_point": [points[index] for index in witness],
        "witness_edge_valence": [edges[edge] for edge in combinations(witness, 2)],
        "witness_tetrahedron": witness_tetrahedra,
        "witness_transverse_order": transverse_order,
    }
    if "expected" in data:
        for key, value in data["expected"].items():
            assert result[key] == value, (key, result[key], value)
    return result


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("smoothing-zappatic-data.json")
    print(json.dumps(verify(json.loads(path.read_text())), indent=2))
