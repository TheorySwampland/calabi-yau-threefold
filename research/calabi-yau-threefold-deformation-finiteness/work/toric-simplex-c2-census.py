"""Exact c2.H calculation on the complete Kreuzer--Skarke v05 file.

Run from the repository root with::

    uv run python research/calabi-yau-threefold-deformation-finiteness/work/toric-simplex-c2-census.py

Uses only the Python standard library.
The data file in the unit's ``temp/`` directory comes from
https://quark.itp.tuwien.ac.at/~kreuzer/V/v05.gz .
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import gzip
import json
from math import gcd
from pathlib import Path
import re


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    result = Fraction(1)
    for i in range(len(a)):
        pivot = next(j for j in range(i, len(a)) if a[j][i])
        if pivot != i:
            a[pivot], a[i] = a[i], a[pivot]
            result = -result
        entry = a[i][i]
        result *= entry
        for j in range(i + 1, len(a)):
            ratio = a[j][i] / entry
            for k in range(i + 1, len(a)):
                a[j][k] -= ratio * a[i][k]
    assert result.denominator == 1
    return int(result)


def solve(matrix, rhs):
    a = [[Fraction(x) for x in row] + [Fraction(b)]
         for row, b in zip(matrix, rhs)]
    for i in range(len(a)):
        pivot = next(j for j in range(i, len(a)) if a[j][i])
        a[pivot], a[i] = a[i], a[pivot]
        scale = a[i][i]
        a[i] = [x / scale for x in a[i]]
        for j in range(len(a)):
            if j != i:
                scale = a[j][i]
                a[j] = [x - scale * y for x, y in zip(a[j], a[i])]
    return [row[-1] for row in a]


def norm_area(vertices):
    first, second, third = vertices
    a = [x - z for x, z in zip(second, first)]
    b = [x - z for x, z in zip(third, first)]
    return gcd(*(a[i] * b[j] - a[j] * b[i]
                 for i, j in combinations(range(4), 2)))


def parse(lines):
    index = 0
    result = []
    while index < len(lines):
        header = lines[index]
        match = re.fullmatch(
            r"([45]) ([45])\s+M:(\d+) 5 N:(\d+) 5 H:(\d+),(\d+) \[(-?\d+)\]",
            header,
        )
        if match is None:
            assert header.startswith("#NF:") or header.strip().startswith("done ")
            index += 1
            continue
        nrow, ncol, points, dual_points, h11, h21, euler = map(int, match.groups())
        assert sorted((nrow, ncol)) == [4, 5]
        matrix = [list(map(int, row.split())) for row in lines[index + 1:index + 1 + nrow]]
        assert all(len(row) == ncol for row in matrix)
        vertices = [list(v) for v in zip(*matrix)] if nrow == 4 else matrix
        result.append(dict(header=header, vertices=vertices, points=points,
                           dual_points=dual_points, h11=h11, h21=h21, euler=euler))
        index += nrow + 1
    advertised = next(int(line.split(":")[1]) for line in lines if line.startswith("#NF:"))
    assert len(result) == advertised == 1561
    return result


def invariants(record):
    vertices = record["vertices"]
    volume = abs(determinant([[vertices[j][k] - vertices[0][k]
                               for j in range(1, 5)] for k in range(4)]))
    dual = []
    for omitted in range(5):
        vertex = solve([vertices[j] for j in range(5) if j != omitted], [-1] * 4)
        assert all(x.denominator == 1 for x in vertex)
        vertex = list(map(int, vertex))
        assert all(sum(x * y for x, y in zip(vertex, v)) >= -1 for v in vertices)
        dual.append(vertex)
    terms = []
    for triangle in combinations(range(5), 3):
        first, second = [j for j in range(5) if j not in triangle]
        length = gcd(*(x - y for x, y in zip(dual[first], dual[second])))
        area = norm_area([vertices[j] for j in triangle])
        assert area >= 1 and length >= 1
        terms.append(dict(triangle=triangle, area=area, dual_length=length,
                          product=area * length))
    face_sum = sum(term["product"] for term in terms)
    rr_value = 12 * (record["points"] - 1) - 2 * volume
    assert face_sum == rr_value, record
    return dict(**record, volume=volume, c2_H=face_sum, face_term=terms)


def main():
    source = Path(__file__).parent.parent / "temp" / "toric-simplex-v05.gz"
    raw = source.read_bytes()
    records = [invariants(record) for record in parse(gzip.decompress(raw).decode().splitlines())]
    distribution = Counter(record["c2_H"] for record in records)
    result = dict(
        source="https://quark.itp.tuwien.ac.at/~kreuzer/V/v05.gz",
        source_bytes=len(raw), source_sha256=sha256(raw).hexdigest(),
        record_count=len(records),
        arithmetic="Exact integers and fractions; no floating-point calculation.",
        face_formula="sum over ten triangles: normalized area * dual edge lattice length",
        rr_formula="12 * (point_count - 1) - 2 * normalized 4-volume",
        face_rr_agreement_count=len(records),
        c2_12_count=distribution[12],
        c2_distribution=dict(sorted(distribution.items())),
        c2_at_most_24=[record for record in records if record["c2_H"] <= 24],
    )
    target = Path(__file__).with_name("toric-simplex-c2-census.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "source_sha256", "record_count", "face_rr_agreement_count", "c2_12_count"
    )}, indent=2))
    print("c2 <= 24:", [(r["c2_H"], r["volume"], r["points"])
                          for r in result["c2_at_most_24"]])


if __name__ == "__main__":
    main()
