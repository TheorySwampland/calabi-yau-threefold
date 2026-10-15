"""Exact polynomial family over Q[r,s,t] leaving the retained union.

Run: uv run --with sympy python <path-to-this-file> [--compare-saved].
Default: construct the closed finite tail formulas and reduce all 6821
critical pairs without truncation. The optional promotion check compares
these formulas with the already executed ordinary-parameter recurrence;
it does not repeat the critical-pair calculation.
"""

import importlib.util
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "central", unit / "work/flag-coupled-beta-endpoint-family-calculation.py")
central = importlib.util.module_from_spec(spec)
spec.loader.exec_module(central)
s, base = central.s, central.s.base
z, mon = s.scroll.path, s.mon
zero = (0, 0, 0)
names = {getattr(s, name): name for name in
         ["u", "v", "a", "b", "c", "d", "p", "q", "x", "y", "T", "A", "B", "C", "E"]}
names.update({variable: f"z{i}" for i, variable in enumerate(z)})
pretty = lambda m: "*".join(names[v] for v in m)


def closed_family():
    """Additive tail corrections, indexed by ordinary exponents of r,s,t."""
    corrections = defaultdict(lambda: defaultdict(dict))

    def put(exponent, head, tail, coefficient=1):
        terms = corrections[exponent][head]
        terms[tail] = terms.get(tail, Fraction(0)) + Fraction(coefficient)
        if not terms[tail]:
            del terms[tail]

    # The kappa relations not included in the two alternating chains below.
    for j in range(3, 19):
        put((1, 0, 0), mon(z[1], z[j]), mon(s.u, z[j - 1]))
    put((0, 1, 0), mon(s.a, s.c), mon(s.u, z[1]), 2)

    # s times the balanced scroll terms, followed by their finite rs shifts.
    for n in range(17):
        for j in range(n + 2, 19):
            k = j - n
            put((n, n + 1, 0), mon(z[0], z[j]),
                mon(z[k // 2], z[(k + 1) // 2]), (-1) ** n)

    # The two diagonal chains; n=0 supplies the remaining kappa tails.
    for n in range(18):
        put((n + 1, n, 0), mon(s.x, z[n + 1]), mon(s.A, z[0]), (-1) ** n)
        if n + 2 <= 18:
            put((n + 1, n, 0), mon(z[0], z[n + 2]),
                mon(s.u, z[0]), (-1) ** (n + 1))
    for n in range(1, 18):
        put((n, n, 0), mon(z[0], z[n + 1]), mon(z[0], z[1]), (-1) ** n)
        if n + 2 <= 18:
            put((n, n, 0), mon(z[0], z[n + 2]), mon(s.u, z[1]), (-1) ** n)
        for j in range(n + 1, 19):
            put((n, n, 0), mon(s.x, z[j]), mon(s.A, z[j - n]), (-1) ** (n - 1))

    # t: zeta_W, where W=A+y/2; st and rst are the accepted mixed companions.
    for j in range(1, 17):
        put((0, 0, 1), mon(z[j], z[18]), mon(s.A, z[j + 1]))
        put((0, 0, 1), mon(z[j], z[18]), mon(s.y, z[j + 1]), Fraction(1, 2))
    put((0, 1, 1), mon(z[0], z[18]), mon(s.A, z[1]))
    put((0, 1, 1), mon(z[0], z[18]), mon(s.y, z[1]), Fraction(1, 2))
    for j in range(1, 17):
        put((1, 1, 1), mon(z[j], z[18]), mon(s.y, z[j]), Fraction(1, 2))
    put((1, 1, 1), mon(z[0], z[18]), mon(s.A, z[0]), -1)
    put((1, 1, 1), mon(s.x, z[18]), mon(s.A, s.x), -1)
    put((1, 1, 1), mon(s.x, z[18]), mon(s.A, s.A))
    put((1, 1, 1), mon(s.x, z[18]), mon(s.y, s.A), Fraction(1, 2))
    put((1, 1, 1), mon(s.b, z[18]), mon(s.p, s.T), Fraction(1, 2))
    put((1, 1, 1), mon(s.b, z[18]), mon(s.A, s.v), -1)
    put((1, 1, 1), mon(s.b, z[18]), mon(s.y, s.b), Fraction(1, 2))
    put((1, 1, 1), mon(s.b, z[18]), mon(s.y, s.v), Fraction(-1, 2))
    put((1, 1, 1), mon(s.v, z[18]), mon(s.A, s.d))
    put((1, 1, 1), mon(s.v, z[18]), mon(s.A, s.v), -1)
    put((1, 1, 1), mon(s.v, z[18]), mon(s.y, s.d), Fraction(1, 2))
    put((1, 1, 1), mon(s.v, z[18]), mon(s.a, s.T), -1)
    return {exponent: dict(lift) for exponent, lift in corrections.items()}


def critical_remainders(corrections):
    """Untruncated polynomial reduction; repeated parameters never vanish."""
    tails = {g: [(zero, m, Fraction(c)) for c, m in terms]
             for g, terms in s.boundary.tail.items()}
    for exponent, lift in corrections.items():
        for g, terms in lift.items():
            for m, c in terms.items():
                tails.setdefault(g, []).append((exponent, m, c))

    def append(poly, exponent, multiplier, head, coefficient):
        for added, m, c in tails.get(head, []):
            combined = tuple(a + b for a, b in zip(exponent, added))
            key = combined, base.multiply(multiplier, m)
            poly[key] = poly.get(key, 0) + coefficient * c
            if not poly[key]:
                del poly[key]

    output = {}
    for index, (f, g) in enumerate(s.pairs):
        common = set(f) & set(g)
        left = tuple(v for v in g if v not in common)
        right = tuple(v for v in f if v not in common)
        poly = {}
        append(poly, zero, left, f, -1)
        append(poly, zero, right, g, 1)
        remainder = defaultdict(Fraction)
        while poly:
            key = max(poly, key=lambda item: (
                -sum(item[0]), sum(s.scroll.weight[v] for v in item[1]), item))
            coefficient = poly.pop(key)
            exponent, m = key
            head = next((h for h in base.generators
                         if base.quotient(m, h) is not None), None)
            if head is None:
                remainder[exponent, m] += coefficient
            else:
                append(poly, exponent, base.quotient(m, head), head, coefficient)
        for (exponent, m), coefficient in remainder.items():
            if coefficient:
                output[index, exponent, m] = coefficient
    return output


def encode(corrections):
    return [{"exponent": exponent,
             "correction": [[pretty(g), pretty(m), str(c)]
                            for g, terms in sorted(lift.items()) for m, c in sorted(terms.items())]}
            for exponent, lift in sorted(corrections.items())]


if __name__ == "__main__":
    corrections = closed_family()
    ell = (0, 0, -2, 33, 30)
    variable_weight = {v: 31 + sum(a * b for a, b in zip(ell, s.newdegree[v]))
                       for v in base.vertices}
    assert min(variable_weight.values()) == 1
    assert max(variable_weight.values()) == 91
    for exponent, lift in corrections.items():
        for g, terms in lift.items():
            for m in terms:
                assert len(g) == len(m) == 2 and m in base.standard2
                assert sum(variable_weight[v] for v in g) == (
                    sum(exponent) + sum(variable_weight[v] for v in m))

    # Positive total weight bounds parameter degree. At fixed parameter
    # degree every central reduction decreases the accepted central order;
    # every other reduction increases parameter degree. This proves
    # termination without discarding any parameter monomial.
    if "--compare-saved" in sys.argv:
        previous = json.loads((unit / "temp/section-ring/coupled-union-ordinary-progress.json").read_text())
        canonical = lambda rows: {tuple(row["exponent"]): sorted(row["correction"]) for row in rows}
        assert canonical(encode(corrections)) == canonical(previous["lifts"])
        report = json.loads((unit / "temp/section-ring/coupled-union-ordinary-exact.json").read_text())
        report["exact_reduction_provenance"] = "coupled-union-ordinary-exact.json"
        report["closed_formula_matches_executed_lifts"] = True
    else:
        residual = critical_remainders(corrections)
        assert not residual
        report = {"base": "Q[r,s,t]", "critical_pair_count": len(s.pairs),
                  "remainder_count": len(residual)}
    report.update(parameter_exponent_count=len(corrections),
                  tail_term_count=sum(len(terms) for lift in corrections.values() for terms in lift.values()),
                  maximum_parameter_degree=max(map(sum, corrections)),
                  maximum_parameter_powers=[max(e[i] for e in corrections) for i in range(3)],
                  variable_weight_range=[1, 91], parameter_weights=[1, 1, 1],
                  lifts=encode(corrections))
    (unit / "temp/section-ring/coupled-union-unsquared-family.json").write_text(
        json.dumps(report, indent=2) + "\n")
    print("UNSQUARED_FAMILY", json.dumps({k: v for k, v in report.items() if k != "lifts"}), flush=True)
