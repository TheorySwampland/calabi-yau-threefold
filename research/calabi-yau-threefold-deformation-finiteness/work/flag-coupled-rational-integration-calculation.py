"""Closed algebraic integration of the 44-term global tangent.

Run: uv run --with sympy python <path-to-this-file> [--tangent]
The coefficient ring is Z[t, (1+t)^-1]. All quadratic heads stay monic.
No exploratory JSON or previous finite-order calculation is needed.
"""

import importlib.util
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from sympy.polys.domains import QQ
from sympy.polys.fields import field

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "stratum", unit / "work/flag-coupled-global-stratum-calculation.py"
)
stratum = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stratum)
base, boundary, scroll = stratum.base, stratum.boundary, stratum.scroll
u, v, a, b, c, d, p, q, x, y, T = [getattr(stratum, z) for z in
                                  ("u", "v", "a", "b", "c", "d", "p", "q", "x", "y", "T")]
A, B, C, E = stratum.A, stratum.B, stratum.C, stratum.E
mon = stratum.mon
K, t = field("t", QQ)
tails = {g: {m: K(coefficient) for coefficient, m in terms}
         for g, terms in boundary.tail.items()}
closed_tail = {}
closed_tail[mon(a, c)] = {
    mon(u, u): K(1),
    mon(T, T): (t - 1)/(t + 1),
    mon(u, b): -t,
    mon(v, b): t**2/(t + 1),
    mon(v, v): -t**2/(t**2 + 2*t + 1),
}
closed_tail[mon(c, p)] = {
    mon(u, b): K(1),
    mon(b, b): -t,
    mon(v, b): t/(t + 1),
}
closed_tail[mon(a, b)] = {
    mon(u, p): K(1),
    mon(v, p): -1/(t + 1),
}
closed_tail[mon(a, q)] = {
    mon(u, d): K(1),
    mon(T, T): -t,
    mon(v, d): t/(t + 1),
    mon(v, v): t,
    mon(v, b): -t**2,
}
closed_tail[mon(c, d)] = {
    mon(u, q): K(1),
    mon(v, q): -1/(t + 1),
}
closed_tail[mon(b, d)] = {
    mon(v, v): K(-1),
    mon(T, T): K(1),
    mon(v, b): t,
}
closed_tail[mon(u, v)] = {
    mon(T, T): K(1),
    mon(v, b): t,
    mon(v, v): -t/(t + 1),
}
closed_tail[mon(u, y)] = {
    mon(a, T): K(1),
    mon(p, T): K(1),
    mon(y, b): t,
    mon(y, v): -t/(t + 1),
}
closed_tail[mon(v, x)] = {
    mon(p, T): 1/(t + 1),
    mon(A, b): K(-1),
    mon(b, x): t,
}
closed_tail[mon(y, c)] = {
    mon(u, T): K(1),
    mon(v, T): -1/(t + 1),
    mon(b, T): K(1),
}
closed_tail[mon(A, C)] = {
    mon(B, b): K(1),
    mon(B, v): K(-1),
    mon(C, x): t,
}
closed_tail[mon(A, E)] = {
    mon(C, b): K(1),
    mon(C, v): K(-1),
    mon(E, x): t,
}
closed_tail[mon(A, T)] = {
    mon(v, p): -t/(t + 1),
    mon(a, v): -t/(t + 1),
    mon(u, p): t,
}
closed_tail[mon(A, q)] = {
    mon(d, T): -t/(t + 1),
    mon(v, T): -t/(t + 1),
    mon(u, T): t,
}
closed_tail[mon(A, p)] = {
    mon(x, p): t,
    mon(y, p): -t/(t + 1),
}
closed_tail[mon(A, c)] = {
    mon(b, T): -t/(t + 1),
    mon(v, T): t/(t**2 + 2*t + 1),
    mon(c, x): t,
    mon(u, T): -t/(t + 1),
}
closed_tail[mon(a, A)] = {
    mon(a, x): t,
    mon(a, y): -t/(t + 1),
}
closed_tail[mon(u, E)] = {
    mon(E, b): t,
    mon(E, v): -t/(t + 1),
}
closed_tail[mon(u, C)] = {
    mon(C, b): t,
    mon(C, v): -t/(t + 1),
}
closed_tail[mon(u, B)] = {
    mon(B, b): t,
    mon(B, v): -t/(t + 1),
}
closed_tail[mon(u, A)] = {
    mon(p, T): -t/(t**2 + 2*t + 1),
    mon(A, b): t/(t + 1),
    mon(A, v): -t/(t + 1),
    mon(a, T): -t/(t + 1),
    mon(u, x): t,
    mon(b, x): -t**2/(t + 1),
}

tails.update(closed_tail)
weights = {0: 4, 1: 9, 2: 10, 3: 11, 4: 1, 5: 1, 6: 2, 7: 1, 8: 3, 9: 1, 10: 10, 11: 21, 12: 137, 13: 121, 14: 106, 15: 92, 16: 79, 17: 67, 18: 56, 19: 46, 20: 37, 21: 29, 22: 22, 23: 16, 24: 11, 25: 7, 26: 4, 27: 2, 28: 1, 29: 1, 30: 8, 31: 5, 32: 4, 33: 3}
assert all(sum(weights[z] for z in g) > sum(weights[z] for z in m)
           for g, poly in tails.items() for m in poly)
cache = {}


def normal(m):
    if m in cache:
        return cache[m]
    divisor = next((g for g in base.generators if base.quotient(m, g) is not None), None)
    if divisor is None:
        out = {m: K.one}
    else:
        multiplier = base.quotient(m, divisor)
        out = {}
        for target, coefficient in tails.get(divisor, {}).items():
            for n, value in normal(base.multiply(multiplier, target)).items():
                out[n] = out.get(n, K.zero) + coefficient * value
        out = {n: coefficient for n, coefficient in out.items() if coefficient}
    cache[m] = out
    return out


def certificate():
    for first, second in stratum.pairs:
        common = set(first) & set(second)
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        out = {}
        for generator, multiplier, sign in [(first, left, -1), (second, right, 1)]:
            for m, coefficient in tails.get(generator, {}).items():
                for n, value in normal(base.multiply(multiplier, m)).items():
                    out[n] = out.get(n, K.zero) + sign * coefficient * value
        out = {m: coefficient for m, coefficient in out.items() if coefficient}
        assert not out, (first, second, out)
    return {"coefficient_ring": "Z[t,1/(1+t)]", "changed_equation_count": len(closed_tail),
            "shared_factor_pair_count": len(stratum.pairs), "failure_count": 0,
            "weights": weights}


def tangent_test():
    # A new fiber, t=1: test both constant terms in the local complete intersection.
    parameter = Fraction(1)
    specialized = {g: [(Fraction(str(coefficient.as_expr().subs(t.as_expr(), 1))), m)
                       for m, coefficient in poly.items()
                       if coefficient.as_expr().subs(t.as_expr(), 1)]
                   for g, poly in tails.items()}
    boundary.tail = specialized
    scroll.tail = {g: [(coefficient, 0, m) for coefficient, m in terms]
                   for g, terms in specialized.items()}
    scroll.weight = weights
    stratum.syz = list(boundary.syzygies())
    stratum.bygen = defaultdict(set)
    stratum.normalcache = {}
    for index, syzygy in enumerate(stratum.syz):
        for coefficient, multiplier, generator in syzygy:
            stratum.bygen[generator].add(index)
    report = []
    for name, weight in [("first", (0, 0, 0, 0, 0)),
                         ("second", (2, -1, 0, 0, -1))]:
        unknowns, rows = stratum.rowsfor(weight)
        n = len(unknowns)
        pivots, kernel = base.row_reduce(list(rows.values()), n)
        index = {key: i for i, key in enumerate(unknowns)}
        derivatives = [stratum.derivation(source, target, index)
                       for source in base.vertices for target in base.vertices
                       if base.add(stratum.newdegree[target], base.negative(stratum.newdegree[source])) == weight]
        derivative_pivots, _ = base.row_reduce(derivatives, n)
        images = []
        curve_images = []
        V, curve_v = field("curve_v", QQ)
        curve_coordinates = {b: V.one, u: 1 - curve_v / 2,
                             v: curve_v, d: curve_v - curve_v**2}
        for solution in kernel:
            value = Fraction(0)
            for i, coefficient in solution.items():
                g, m = unknowns[i]
                if not set(m) <= {u, b}:
                    continue
                factor = ((int(g == mon(c, A)) + Fraction(1, 2) * int(g == mon(c, y)))
                          if name == "first" else int(g == mon(y, E)))
                value += coefficient * factor
            if value:
                images.append(str(value))
            if name == "first":
                curve_value = V.zero
                for i, coefficient in solution.items():
                    g, m = unknowns[i]
                    factor = int(g == mon(c, A)) + Fraction(1, 2) * int(g == mon(c, y))
                    curve_value += (V(coefficient * factor)
                                    * curve_coordinates.get(m[0], V.zero)
                                    * curve_coordinates.get(m[1], V.zero))
                if curve_value:
                    curve_images.append(str(curve_value))
        assert not images
        assert not curve_images
        report.append({"name": name, "weight": weight, "unknown_count": n,
                       "Hom_dimension": len(kernel), "derivation_rank": len(derivative_pivots),
                       "T1_dimension": len(kernel) - len(derivative_pivots),
                       "local_constant_image": images, "first_v_curve_image": curve_images})
    return {"parameter": 1, "moving_section": {"b": 1, "u": 1}, "tangent": report}


if __name__ == "__main__":
    tangent = "--tangent" in sys.argv
    report = tangent_test() if tangent else certificate()
    filename = "coupled-integrated-tangent.json" if tangent else "coupled-rational-integration.json"
    destination = unit / "temp/section-ring" / filename
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
