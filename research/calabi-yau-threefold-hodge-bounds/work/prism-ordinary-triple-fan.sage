"""Exact coherent partial/full fan certificate for the ordinary-triple prism.

Run with Sage. This computes new fan data; it does not repeat Hodge checks or
certify the anticanonical hypersurface's analytic/global smoothness.
"""

from sage.all import *
from itertools import combinations
from random import Random
import json
import sys


INEQ = [(1, 0, 0, 0, -1), (1, 0, 0, 0, 1), (1, 1, 0, 0, -1),
        (1, -1, 0, 0, 0), (1, 0, 1, 0, -1), (1, 0, 0, 1, -1),
        (1, 0, -1, -1, 0)]
P = Polyhedron(ieqs=INEQ, base_ring=QQ)
rays = sorted(tuple(ZZ(x) for x in p) for p in P.integral_points()
              if any(row[0] + sum(row[j + 1]*p[j] for j in range(4)) == 0
                     for row in INEQ))
facet = [tuple(i for i, p in enumerate(rays)
               if row[0] + sum(row[j + 1]*p[j] for j in range(4)) == 0)
         for row in INEQ]
top = set(facet[0])
index = {p: i for i, p in enumerate(rays)}
rng = Random(int(26001))
scale = ZZ(10)^9
noise = [0 if i in top else ZZ(rng.randrange(1000001))
         for i in range(len(rays))]
weight = []
for i, (a, b, c, h) in enumerate(rays):
    q = (2*a - 1)^2 + (2*b - 1)^2 + (2*c - 1)^2 + 4*(h - 1)^2
    weight.append(scale*q + noise[i])
refinement_scale = ZZ(10)^6
fine_weight = [refinement_scale*weight[i] + (p[0]*(p[1] + 2*p[2]) if i in top else 0)
               for i, p in enumerate(rays)]


def lower_cells(weights):
    result = []
    for fi, ids in enumerate(facet):
        lift = [rays[i] + (weights[i],) for i in ids]
        hull = Polyhedron(vertices=lift, base_ring=QQ)
        if hull.dimension() == 3:
            cells = [tuple(ids)]
        else:
            assert hull.dimension() == 4
            cells = []
            for inequality in hull.inequality_generator():
                row = tuple(inequality)
                if row[-1] > 0:
                    cell = tuple(i for i in ids
                                 if row[0] + sum(row[j + 1]*rays[i][j] for j in range(4))
                                 + row[-1]*weights[i] == 0)
                    cells.append(cell)
        result.append(sorted(set(cells)))
    return result


def support_vector(cell, weights):
    for basis in combinations(cell, 4):
        mat = matrix(QQ, [rays[i] for i in basis])
        if mat.det() != 0:
            answer = mat.solve_right(vector(QQ, [weights[i] for i in basis]))
            assert all(vector(QQ, rays[i])*answer == weights[i] for i in cell)
            return answer
    raise AssertionError("Maximal cell is not full dimensional")


def coherence_certificate(cells, weights):
    bound = QQ(0)
    for fi, group in enumerate(cells):
        normal = vector(QQ, [-x for x in INEQ[fi][1:]])
        for cell in group:
            linear = support_vector(cell, weights)
            for i, p in enumerate(rays):
                gap = 1 - normal*vector(QQ, p)
                excess = linear*vector(QQ, p) - weights[i]
                if gap == 0:
                    assert excess <= 0
                    assert (excess == 0) == (i in cell)
                else:
                    assert gap > 0
                    bound = max(bound, excess/gap)
    delta = QQ(1)/(ceil(bound) + 1)
    # The strict inequality delta*excess < gap is the global facet separation.
    assert delta*bound < 1
    return str(delta), str(bound)


def faces_of_cells(cells):
    all_faces = {1: set(), 2: set(), 3: set(), 4: set()}
    for group in cells:
        for cell in group:
            poly = Polyhedron(vertices=[rays[i] for i in cell], base_ring=QQ)
            for dimension in range(4):
                for face in poly.faces(dimension):
                    ids = tuple(sorted(index[tuple(v)] for v in face.vertices()))
                    all_faces[dimension + 1].add(ids)
    return all_faces


partial = lower_cells(weight)
full = lower_cells(fine_weight)
assert all(set(c).issubset(set(d)) for fi, group in enumerate(full)
           for c in group for d in [next(d for d in partial[fi] if set(c).issubset(set(d)))])
assert all(len(c) == 4 for group in full for c in group)
assert partial[0] == [tuple(facet[0])]
assert len(full[0]) == 3
assert all(abs(matrix(ZZ, [rays[i] for i in c]).det()) == 1 for c in full[0])
assert set(i for group in partial for cell in group for i in cell) == set(range(len(rays)))

partial_faces = faces_of_cells(partial)
full_faces = faces_of_cells(full)
bad_partial = {}
for dimension in (1, 2, 3):
    bad_partial[dimension] = []
    for cell in sorted(partial_faces[dimension]):
        if len(cell) != dimension:
            bad_partial[dimension].append(cell)
        else:
            mat = matrix(ZZ, [rays[i] for i in cell])
            elementary = [x for x in mat.elementary_divisors() if x != 0]
            if elementary != [1]*dimension:
                bad_partial[dimension].append(cell)
    for cell in full_faces[dimension]:
        assert len(cell) == dimension
        mat = matrix(ZZ, [rays[i] for i in cell])
        assert [x for x in mat.elementary_divisors() if x != 0] == [1]*dimension
assert bad_partial[1] == [] and bad_partial[2] == []
assert len(bad_partial[3]) == 3
assert all(len(c) == 4 and set(c).issubset(top) for c in bad_partial[3])
for fi, group in enumerate(partial):
    for cell in group:
        if len(cell) != 4:
            if fi == 0:
                assert set(cell) == top
            else:
                assert len(cell) == 5 and len(set(cell) - top) == 1
                assert tuple(sorted(set(cell) & top)) in bad_partial[3]

partial_delta, partial_bound = coherence_certificate(partial, weight)
full_delta, full_bound = coherence_certificate(full, fine_weight)
data = {
    "ray": [[int(x) for x in p] for p in rays],
    "facet_ray_index": [[int(x) for x in ids] for ids in facet],
    "partial_weight": [int(x) for x in weight],
    "full_weight": [int(x) for x in fine_weight],
    "partial_delta": partial_delta, "partial_separation_bound": partial_bound,
    "full_delta": full_delta, "full_separation_bound": full_bound,
    "partial_maximal_cone_by_original_facet": partial,
    "full_maximal_cone_by_original_facet": full,
    "partial_singular_three_cone": bad_partial[3],
    "partial_cone_count": {str(k): len(v) for k, v in partial_faces.items()},
    "full_cone_count": {str(k): len(v) for k, v in full_faces.items()},
    "partial_nonsimplicial_maximal_cone": [c for g in partial for c in g if len(c) > 4],
    "full_maximal_determinant_count": {}
}
for group in full:
    for cell in group:
        determinant = str(abs(matrix(ZZ, [rays[i] for i in cell]).det()))
        data["full_maximal_determinant_count"][determinant] = (
            data["full_maximal_determinant_count"].get(determinant, 0) + 1)
destination = sys.argv[1] if len(sys.argv) > 1 else "/tmp/prism-ordinary-triple-fan-certificate.json"
with open(destination, "w") as stream:
    json.dump(data, stream, indent=int(2), default=int)
print("Exact fan certificate:", destination)
print("Partial cone counts:", data["partial_cone_count"])
print("Full cone counts:", data["full_cone_count"])
print("Partial singular 3-cones:", bad_partial[3])
print("Nonsimplicial maximal cones:", data["partial_nonsimplicial_maximal_cone"])
print("Full determinant counts:", data["full_maximal_determinant_count"])
print("Coherence deltas:", partial_delta, full_delta)
