# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Reproduce a coherent cube triangulation with a high-valence triangle.

Run ``uv run smoothing-zappatic-search.py /tmp/zappatic-candidate.json``.
The default seed 621 reproduces the saved certificate. Pass ``--seed N``
to try another seed. SciPy proposes tetrahedra; the adjacent certificate
script independently verifies the entire result with integer arithmetic.
"""

import argparse
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.spatial import ConvexHull


def candidate(seed):
    points = [point for point in product((-1, 0, 1), repeat=4) if any(point)]
    index = {point: i for i, point in enumerate(points)}
    random_height = np.random.default_rng(seed).normal(size=80)
    tetrahedra = []
    for fixed in range(4):
        axes = [axis for axis in range(4) if axis != fixed]
        for sign in (-1, 1):
            for minimum in product((-1, 0), repeat=3):
                ids, coordinates = [], []
                for offset in product((0, 1), repeat=3):
                    point = [0] * 4
                    point[fixed] = sign
                    for local, axis in enumerate(axes):
                        point[axis] = minimum[local] + offset[local]
                    ids.append(index[tuple(point)])
                    coordinates.append(offset)
                coordinates = np.array(coordinates)
                hull = ConvexHull(np.c_[coordinates, random_height[ids]])
                lower = [face for face, equation in zip(hull.simplices, hull.equations)
                         if equation[-2] < -1e-9]
                assert len(lower) == 6, "A unit cube does not have six tetrahedra."
                tetrahedra.extend(tuple(sorted(ids[j] for j in face)) for face in lower)
    edges = Counter(edge for tet in tetrahedra for edge in combinations(tet, 2))
    triangles = dict.fromkeys(face for tet in tetrahedra for face in combinations(tet, 3))
    bad = [face for face in triangles if all(edges[edge] >= 5 for edge in combinations(face, 2))]
    assert bad, "This triangulation has no triangle with all edge valences at least five."
    return {
        "description": "Regular unimodular triangulation of the boundary of [-1,1]^4.",
        "point_order": "Lexicographic {-1,0,1}^4, with (0,0,0,0) omitted.",
        "search_seed": seed,
        "rounding_scale": 18,
        "points": points,
        "integer_perturbation": np.rint(18 * random_height).astype(int).tolist(),
        "quadratic_coefficient": 10000,
        "origin_depth": 1000000,
        "tetrahedra": tetrahedra,
        "witness_triangle": bad[0],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seed", type=int, default=621)
    arguments = parser.parse_args()
    data = candidate(arguments.seed)
    verify = runpy.run_path(str(Path(__file__).with_name("smoothing-zappatic-certificate.py")))["verify"]
    result = verify(data)
    arguments.output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(result, indent=2))
