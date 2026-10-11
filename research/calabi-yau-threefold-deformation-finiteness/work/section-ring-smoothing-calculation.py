"""Explore mixed cup products of the two cross-block joining parameters."""

from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import importlib.util
import json


SOURCE = Path(__file__).with_name("section-ring-local-calculation.py")
SPEC = importlib.util.spec_from_file_location("local_calculation", SOURCE)
LOCAL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LOCAL)


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def minus(a, b):
    return tuple(x - y for x, y in zip(a, b))


def join(a, b):
    return tuple(max(x, y) for x, y in zip(a, b))


def divides(a, b):
    return all(x <= y for x, y in zip(a, b))


def build(n):
    facets = LOCAL.cs(LOCAL.cyclic(n), LOCAL.cyclic(n))
    faces = LOCAL.faces(facets)
    vertices = sorted(set().union(*facets))
    count = len(vertices)
    nonfaces = []
    for size in range(2, 6):
        for entry in combinations(vertices, size):
            support = frozenset(entry)
            if support not in faces and all(support - {v} in faces for v in support):
                nonfaces.append(tuple(int(v in support) for v in vertices))
    degrees = []
    for a in sorted((f for f in faces if len(f) in (1, 2)), key=lambda f: (len(f), tuple(sorted(f)))):
        for b in LOCAL.B(LOCAL.link(facets, a)):
            for exponents in product(range(1, len(b) + 1), repeat=len(a)):
                if sum(exponents) != len(b):
                    continue
                c = dict(zip(sorted(a), exponents))
                c.update({v: -1 for v in b})
                degrees.append(tuple(c.get(v, 0) for v in vertices))
    return faces, nonfaces, degrees, count


def nonzero(monomial, faces):
    return min(monomial) >= 0 and frozenset(i for i, e in enumerate(monomial) if e) in faces


def representation(degree, ideal, faces):
    return {i: plus(g, degree) for i, g in enumerate(ideal) if nonzero(plus(g, degree), faces)}


def describe(degree):
    return {i: e for i, e in enumerate(degree) if e}


def reduce_system(equations, variables):
    pivots = {}
    for coefficients, value, witness in equations:
        row = {i: Fraction(c) for i, c in coefficients.items() if c}
        value = Fraction(value)
        while row:
            pivot = min(row)
            if pivot in pivots:
                old, old_value = pivots[pivot]
                coefficient = row[pivot]
                for i, c in old.items():
                    row[i] = row.get(i, 0) - coefficient * c
                    if row[i] == 0:
                        del row[i]
                value -= coefficient * old_value
            else:
                coefficient = row[pivot]
                row = {i: c / coefficient for i, c in row.items()}
                value /= coefficient
                pivots[pivot] = (row, value)
                break
        if not row and value:
            return {"obstructed": True, "inconsistent_syzygy": witness}
    solution = {v: Fraction(0) for v in variables}
    for pivot in sorted(pivots, reverse=True):
        row, value = pivots[pivot]
        solution[pivot] = value - sum(c * solution[i] for i, c in row.items() if i != pivot)
    return {
        "obstructed": False,
        "solution": {i: str(c) for i, c in solution.items() if c},
        "free_count": len(variables) - len(pivots),
    }


def mixed(c, d, ideal, faces):
    phi_c = representation(c, ideal, faces)
    phi_d = representation(d, ideal, faces)
    total = plus(c, d)
    psi = representation(total, ideal, faces)
    equations = []
    for i, j in combinations(range(len(ideal)), 2):
        common = join(ideal[i], ideal[j])
        target = plus(common, total)
        if not nonzero(target, faces):
            continue
        coefficient = {}
        if i in psi:
            coefficient[i] = 1
        if j in psi:
            coefficient[j] = -1
        rhs = 0
        for first, second, degree in ((phi_c, phi_d, c), (phi_d, phi_c, d)):
            first_coefficient = int(i in first) - int(j in first)
            if not first_coefficient:
                continue
            intermediate = plus(common, degree)
            divisor = next((h for h, g in enumerate(ideal) if divides(g, intermediate)), None)
            if divisor is None:
                raise RuntimeError(("not a first-order homomorphism", c, d, i, j, intermediate))
            if divisor in second:
                rhs += first_coefficient
        if coefficient or rhs:
            equations.append((coefficient, rhs, [i, j]))
    result = reduce_system(equations, psi)
    result["correction"] = {
        i: {"generator": describe(ideal[i]), "monomial": describe(monomial)}
        for i, monomial in psi.items()
    }
    return result


def main(n=7):
    faces, ideal, degrees, count = build(n)
    joining = [c for c in degrees if any(sum(g) == 2 for i, g in enumerate(ideal) if i in representation(c, ideal, faces))]
    quartic = next(i for i, g in enumerate(ideal) if sum(g) == 4)
    quartic_classes = [c for c in degrees if quartic in representation(c, ideal, faces)]
    result = {
        "n": n,
        "vertices": count,
        "minimal_generator_count": len(ideal),
        "T1_count": len(degrees),
        "joining": [describe(c) for c in joining],
        "joining_pair": mixed(*joining, ideal, faces),
        "joining_quartic_mix": [
            {"joining": describe(c), "quartic": describe(d), **mixed(c, d, ideal, faces)}
            for c in joining for d in quartic_classes
        ],
        "all_joining_mix": [
            {
                "joining": describe(c),
                "obstructed_partner": [describe(d) for d in degrees if mixed(c, d, ideal, faces)["obstructed"]],
            }
            for c in joining
        ],
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    import sys
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
