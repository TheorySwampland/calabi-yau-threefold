"""Detecting-head image and vanishing of every quadratic union source.

Run: uv run --with sympy python <path-to-this-file>
The 41 accepted character results below are retained without recomputation.
Only the remaining 266 detecting-head systems and three complements are solved.
This does not enumerate the full global tangent space.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "beta", unit / "work/flag-coupled-beta-endpoint-family-calculation.py")
beta = importlib.util.module_from_spec(spec)
spec.loader.exec_module(beta)
s = beta.s
heads = {s.mon(s.x, 12), s.mon(s.x, 29)}

# These 40 zero Hom spaces were already computed in the negative/tilted/
# complementary support work. The 41st retained result is the known chi class.
cached_zero = {(k, 0, -k, 1, -1) for k in range(9, 18)}
cached_zero |= {(k, 1, -k, 0, -1) for k in range(9, 18)}
cached_zero |= {(k + 2, 0, -k, 0, -2) for k in range(10, 18)}
cached_zero |= {(k, 2, -17, -1, 16 - k) for k in range(13, 18)}
cached_zero |= {
    (19, 1, -17, -1, -2), (4, 0, 0, -1, -3), (21, 0, -17, -1, -3),
    (16, 1, -17, 0, 0), (15, 1, -17, 0, 1),
    (15, 1, -16, 0, 0), (14, 1, -16, 0, 1),
    (18, 0, -17, 0, -1), (18, 1, -17, -1, -1)}
chi_weight = (17, 1, -16, -1, -1)
assert len(cached_zero) == 40


def subtract(target, source, coefficient):
    for i, value in source.items():
        target[i] = target.get(i, 0) - coefficient * value
        if not target[i]:
            del target[i]


def detecting_image(weight):
    unknowns = s.groups[weight]
    n = len(unknowns)
    index = {key: i for i, key in enumerate(unknowns)}
    selected = {i for i, (g, m) in enumerate(unknowns) if g in heads}
    cached = weight in cached_zero or weight == chi_weight
    if weight in cached_zero:
        return {"weight": weight, "unknowns": n, "Homdim": 0, "Derrank": 0,
                "cached": True, "head_slots": len(selected), "image": []}
    if weight == chi_weight:
        kernel = [{index[s.mon(s.x, 12), s.mon(s.E, 11)]: Fraction(1)}]
        hom_dimension = 1
    else:
        _, rows = s.rowsfor(weight)
        _, kernel = s.base.row_reduce(list(rows.values()), n)
        hom_dimension = len(kernel)
    derivatives = [
        s.derivation(a, b, index) for a, b in product(s.base.vertices, repeat=2)
        if s.base.add(s.newdegree[b], s.base.negative(s.newdegree[a])) == weight]
    derivation_rank = len(s.base.row_reduce(derivatives, n)[0])
    pivots = {}

    def insert(lift):
        lift = {i: Fraction(c) for i, c in lift.items()}
        projected = {i: c for i, c in lift.items() if i in selected}
        for i in sorted(pivots):
            c = projected.get(i, 0)
            if c:
                head_row, full_row = pivots[i]
                subtract(projected, head_row, c)
                subtract(lift, full_row, c)
        if not projected:
            return None
        i = min(projected)
        c = projected[i]
        projected = {j: value / c for j, value in projected.items()}
        lift = {j: value / c for j, value in lift.items()}
        pivots[i] = projected, lift
        polynomial = defaultdict(dict)
        for j, value in lift.items():
            g, m = unknowns[j]
            polynomial[g][m] = value
        return s.pretty(dict(polynomial))

    for derivative in derivatives:
        insert(derivative)
    derivation_image_rank = len(pivots)
    chosen = []
    for row in kernel:
        representative = insert(row)
        if representative is not None:
            chosen.append(representative)
    return {"weight": weight, "unknowns": n, "Homdim": hom_dimension,
            "Derrank": derivation_rank, "cached": cached,
            "head_slots": len(selected), "derivation_image_rank": derivation_image_rank,
            "image": chosen}


def calculate():
    wanted = sorted(
        (w for w, slots in s.groups.items() if any(g in heads for g, m in slots)),
        key=lambda w: (len(s.groups[w]), w))
    assert len(wanted) == 307
    assert cached_zero | {chi_weight} <= set(wanted)
    assert sum(len(s.groups[w]) for w in wanted) == 23579
    report = []
    for i, weight in enumerate(wanted, 1):
        row = detecting_image(weight)
        report.append(row)
        if row["image"]:
            print("HEAD_IMAGE", json.dumps(row), flush=True)
        if i % 40 == 0:
            print("PROGRESS", i, len(wanted), flush=True)
    assert sum(row["cached"] for row in report) == 41
    assert sum(row["unknowns"] for row in report if not row["cached"]) == 23169
    image = {tuple(row["weight"]): row for row in report if row["image"]}
    expected = {
        (17, 1, -16, -1, -1): (18, 1, 0, 1),
        (16, 1, -16, -1, 0): (112, 3, 1, 1),
        (15, 1, -16, -1, 1): (119, 3, 1, 1),
        (0, 1, 0, -1, 0): (96, 2, 1, 1),
        (-1, 1, 0, -1, 1): (100, 2, 1, 1),
        (17, 0, -16, -1, 0): (212, 8, 6, 2)}
    assert set(image) == set(expected)
    for weight, dimensions in expected.items():
        row = image[weight]
        assert (row["unknowns"], row["Homdim"], row["Derrank"],
                len(row["image"])) == dimensions

    discarded = {s.B, s.C, s.E, *range(11, 30)}
    for row in image.values():
        for entries in row["image"]:
            polynomial = s.decode(entries)
            assert all(discarded.intersection(m)
                       for terms in polynomial.values() for m in terms)

    negative = {(2 - j, -1, j, 1, -2) for j in range(1, 18)}
    negative |= {(1 - j, -1, j, 1, -1) for j in range(1, 18)}
    negative |= {(2, -1, 1, 0, -2), (1, -1, 1, 0, -1),
                 (2, -1, 0, 1, -2), (1, -1, 0, 1, -1)}
    negative_complements = {
        s.base.add(t, s.base.negative(w))
        for t in beta.targets for w in image if w[1] == 1}
    assert len(negative_complements) == 9
    assert not negative_complements.intersection(negative)

    zero_complements = sorted({
        s.base.add(t, s.base.negative(w))
        for t in beta.targets for w in image if w[1] == 0})
    assert zero_complements == [(-17, 0, 16, 0, 1), (-16, 0, 16, 0, 0),
                                (-15, 0, 16, 0, -1)]
    complement_results = [beta.quotient_basis(w) for w in zero_complements]
    assert [(r["unknowns"], r["Homdim"], r["Derrank"])
            for r in complement_results] == [(26, 0, 0), (106, 2, 2), (14, 0, 0)]
    assert not any(r["basis"] for r in complement_results)
    return {"detecting_image": report,
            "negative_complements": sorted(negative_complements),
            "zero_complements": complement_results,
            "quadratic_union_source_vanishes": True}


if __name__ == "__main__":
    result = calculate()
    output = unit / "temp/section-ring"
    output.mkdir(parents=True, exist_ok=True)
    (output / "coupled-quadratic-union-persistence.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print("All global quadratic union sources vanish.")
