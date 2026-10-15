"""An actual third-order deformation which does not carry the retained union.

Run: uv run --with sympy python <path-to-this-file>.
The coefficient ring is Q[r,s,t]/(r^2,s^2,t^2). Bit masks encode its eight
standard monomials. This checks all 6821 overlapping critical pairs of the
new family and the nonzero cubic union obstruction before its ambient lift.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "beta", unit / "work/flag-coupled-beta-endpoint-family-calculation.py"
)
beta = importlib.util.module_from_spec(spec)
spec.loader.exec_module(beta)
s, base = beta.s, beta.s.base
z, mon = s.scroll.path, s.mon
J = {s.B, s.C, s.E, *z}
names = {getattr(s, name): name for name in
         ["u", "v", "a", "b", "c", "d", "p", "q", "x", "y", "T", "A", "B", "C", "E"]}
names.update({v: f"z{i}" for i, v in enumerate(z)})
pretty = lambda m: "*".join(names[v] for v in m)
lifts = {mask: defaultdict(dict) for mask in range(1, 8)}


def put(mask, head, tail, coefficient=1):
    lifts[mask][head][tail] = Fraction(coefficient)


# r: kappa_A.
put(1, mon(s.x, z[1]), mon(s.A, z[0]))
put(1, mon(z[0], z[2]), mon(s.u, z[0]), -1)
for i in range(3, 19):
    put(1, mon(z[1], z[i]), mon(s.u, z[i - 1]))

# s: eta, the visible quotient direction of weight (-18,0,17,1,0).
put(2, mon(s.a, s.c), mon(s.u, z[1]), 2)
for i in range(2, 19):
    put(2, mon(z[0], z[i]), mon(z[i // 2], z[(i + 1) // 2]))

# t: zeta_A + (1/2) zeta_y.
for i in range(1, 17):
    put(4, mon(z[i], z[18]), mon(s.A, z[i + 1]))
    put(4, mon(z[i], z[18]), mon(s.y, z[i + 1]), Fraction(1, 2))

# rs and st companions; the rt companion is zero.
put(3, mon(z[0], z[3]), mon(s.u, z[1]), -1)
put(3, mon(z[0], z[2]), mon(z[0], z[1]), -1)
for i in range(2, 19):
    put(3, mon(s.x, z[i]), mon(s.A, z[i - 1]))
put(6, mon(z[0], z[18]), mon(s.A, z[1]))
put(6, mon(z[0], z[18]), mon(s.y, z[1]), Fraction(1, 2))

# The ambient rst correction. Its tails outside J are essential.
for i in range(1, 17):
    put(7, mon(z[i], z[18]), mon(s.y, z[i]), Fraction(1, 2))
put(7, mon(z[0], z[18]), mon(s.A, z[0]), -1)
put(7, mon(s.x, z[18]), mon(s.A, s.x), -1)
put(7, mon(s.x, z[18]), mon(s.A, s.A))
put(7, mon(s.x, z[18]), mon(s.y, s.A), Fraction(1, 2))
put(7, mon(s.b, z[18]), mon(s.p, s.T), Fraction(1, 2))
put(7, mon(s.b, z[18]), mon(s.A, s.v), -1)
put(7, mon(s.b, z[18]), mon(s.y, s.b), Fraction(1, 2))
put(7, mon(s.b, z[18]), mon(s.y, s.v), Fraction(-1, 2))
put(7, mon(s.v, z[18]), mon(s.A, s.d))
put(7, mon(s.v, z[18]), mon(s.A, s.v), -1)
put(7, mon(s.v, z[18]), mon(s.y, s.d), Fraction(1, 2))
put(7, mon(s.v, z[18]), mon(s.a, s.T), -1)


def critical_remainders(corrections):
    tails = {g: [(0, m, Fraction(c)) for c, m in terms]
             for g, terms in s.boundary.tail.items()}
    for mask, correction in corrections.items():
        for g, terms in correction.items():
            for m, c in terms.items():
                tails.setdefault(g, []).append((mask, m, c))

    def append(poly, mask, multiplier, head, coefficient):
        for added_mask, m, c in tails.get(head, []):
            if mask & added_mask:
                continue
            key = mask | added_mask, base.multiply(multiplier, m)
            poly[key] = poly.get(key, 0) + coefficient * c
            if not poly[key]:
                del poly[key]

    output = {}
    for index, (f, g) in enumerate(s.pairs):
        common = set(f) & set(g)
        left = tuple(v for v in g if v not in common)
        right = tuple(v for v in f if v not in common)
        poly = {}
        append(poly, 0, left, f, -1)
        append(poly, 0, right, g, 1)
        remainder = defaultdict(Fraction)
        while poly:
            key = max(poly, key=lambda item: (
                -item[0].bit_count(), sum(s.scroll.weight[v] for v in item[1]), item
            ))
            coefficient = poly.pop(key)
            mask, m = key
            head = next((h for h in base.generators
                         if base.quotient(m, h) is not None), None)
            if head is None:
                remainder[mask, m] += coefficient
            else:
                append(poly, mask, base.quotient(m, head), head, coefficient)
        for (mask, m), coefficient in remainder.items():
            if coefficient:
                output[index, mask, m] = coefficient
    return output


assert len(s.pairs) == 6821
assert all(len(g) == len(m) == 2 and m in base.standard2
           for correction in lifts.values() for g, terms in correction.items() for m in terms)
assert all(not J.intersection(g) or J.intersection(m)
           for mask, correction in lifts.items() if mask != 7
           for g, terms in correction.items() for m in terms)

# At fixed parameter mask, the accepted central order decreases; every
# noncentral substitution raises parameter degree, which is at most three.
complete = critical_remainders(lifts)
assert not complete
lower = critical_remainders({mask: correction for mask, correction in lifts.items() if mask != 7})
assert all(mask == 7 for index, mask, m in lower)
detecting_pair = s.pairs.index((mon(s.x, z[1]), mon(s.x, z[18])))
sources = {
    "A": Fraction(1, 2) * lower.get((detecting_pair, 7, mon(s.u, s.u, z[1])), 0),
    "B": -lower.get((detecting_pair, 7, mon(s.A, s.A, z[1])), 0),
    "C": Fraction(1, 2) * lower.get((detecting_pair, 7, mon(s.u, s.a, z[1])), 0),
}
assert sources == {"A": 0, "B": 1, "C": 0}
fourth = lower.get((detecting_pair, 7, mon(s.y, s.A, z[1])), 0)
assert fourth == Fraction(-1, 2)

report = {
    "base": "Q[r,s,t]/(r^2,s^2,t^2)",
    "parameter_masks": {"1": "r", "2": "s", "3": "rs", "4": "t",
                        "5": "rt", "6": "st", "7": "rst"},
    "overlapping_critical_pair_count": len(s.pairs),
    "full_family_remainder_count": len(complete),
    "without_cubic_remainder_count": len(lower),
    "union_cubic_sources": {name: str(value) for name, value in sources.items()},
    "fourth_output_yAz1": str(fourth),
    "lift_term_counts": {str(mask): sum(len(terms) for terms in correction.values())
                         for mask, correction in lifts.items()},
    "lifts": {str(mask): [[pretty(g), pretty(m), str(c)]
                           for g, terms in correction.items() for m, c in terms.items()]
              for mask, correction in lifts.items()},
}
(unit / "temp/section-ring/coupled-union-cubic-departure.json").write_text(
    json.dumps(report, indent=2) + "\n"
)
print("DEPARTURE", json.dumps({key: value for key, value in report.items() if key != "lifts"}), flush=True)
