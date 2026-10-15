"""Explicit global lifts for 26 cubic union-target products.

Run: uv run --no-project --with sympy python <path-to-this-file>
The retained tangent representatives are used directly. Reductions are exact
over Q[a,b,c]/(a^2,b^2,c^2); no tangent-support scan or old family certificate
is executed. The 35 lower-pair lifts and 26 cubic lifts were first computed
in the two constituent calculations recorded in the accompanying note.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "beta", unit / "work/flag-coupled-beta-endpoint-family-calculation.py"
)
beta = importlib.util.module_from_spec(spec)
spec.loader.exec_module(beta)
s, base = beta.s, beta.s.base
discarded = {s.B, s.C, s.E, *range(11, 30)}
first = {}

first["kY"] = {s.mon(s.x, 12): {s.mon(s.y, 11): Fraction(1)}}
first["kA"] = {
    s.mon(s.x, 12): {s.mon(s.A, 11): Fraction(1)},
    s.mon(11, 13): {s.mon(s.u, 11): Fraction(-1)},
}
for z in range(14, 30):
    first["kA"][s.mon(12, z)] = {s.mon(s.u, z - 1): Fraction(1)}
for name, variable in [("bB", s.B), ("bC", s.C), ("bE", s.E)]:
    first[name] = {s.mon(z, 29): {s.mon(variable, z + 1): Fraction(1)}
                   for z in range(12, 28)}
for name, variable, successor in [("dC", s.C, s.E), ("dB", s.B, s.C)]:
    first[name] = {
        s.mon(s.x, 29): {s.mon(variable, s.v): Fraction(1),
                        s.mon(variable, s.b): Fraction(-1)},
        s.mon(s.b, 29): {s.mon(successor, s.v): Fraction(1)},
        s.mon(s.v, 29): {s.mon(successor, s.v): Fraction(1),
                        s.mon(successor, s.d): Fraction(-1)},
    }
for endpoint, z in [(1, 12), (2, 13)]:
    wz = defaultdict(Fraction)
    for variable, coefficient in [(s.A, 1), (s.x, -1), (s.y, Fraction(1, 2))]:
        for monomial, value in s.normal(s.mon(variable, z)).items():
            wz[monomial] += coefficient * value
    first[f"r{endpoint}"] = {s.mon(s.y, s.B): {m: c for m, c in wz.items() if c}}
    first[f"s{endpoint}"] = {
        s.mon(s.a, s.E): {s.mon(s.u, z): Fraction(1)},
        s.mon(s.u, s.E): {s.mon(s.c, z): Fraction(1)},
    }
    first[f"t{endpoint}"] = {s.mon(s.B, s.E): {s.mon(s.C, z): Fraction(1)}}


def character(polynomial):
    head = next(iter(polynomial))
    monomial = next(iter(polynomial[head]))
    return base.add(s.boundary.monomial_degree(monomial),
                    base.negative(s.boundary.monomial_degree(head)))


def remainder(lifts):
    """Full changed-head S-pair remainder with squarefree parameter masks."""
    tails = {head: [(0, monomial, Fraction(c)) for c, monomial in terms]
             for head, terms in s.boundary.tail.items()}
    for mask, polynomial in lifts.items():
        for head, terms in polynomial.items():
            for monomial, coefficient in terms.items():
                tails.setdefault(head, []).append((mask, monomial, coefficient))
    changed = set().union(*(set(f) for f in lifts.values()))
    indices = set().union(*(s.bygen[head] for head in changed))
    output = {}

    def append(polynomial, mask, multiplier, head, coefficient):
        for bit, monomial, value in tails.get(head, []):
            if mask & bit:
                continue
            key = mask | bit, base.multiply(multiplier, monomial)
            polynomial[key] = polynomial.get(key, 0) + coefficient * value
            if not polynomial[key]:
                del polynomial[key]

    for index in sorted(indices):
        head1, head2 = s.pairs[index]
        common = set(head1) & set(head2)
        left = tuple(z for z in head2 if z not in common)
        right = tuple(z for z in head1 if z not in common)
        polynomial = {}
        append(polynomial, 0, left, head1, -1)
        append(polynomial, 0, right, head2, 1)
        reduced = defaultdict(Fraction)
        while polynomial:
            key = max(polynomial, key=lambda k: (
                -k[0].bit_count(), sum(s.scroll.weight[z] for z in k[1]), k
            ))
            coefficient = polynomial.pop(key)
            mask, monomial = key
            head = next((g for g in base.generators
                         if base.quotient(monomial, g) is not None), None)
            if head is None:
                reduced[mask, monomial] += coefficient
            else:
                append(polynomial, mask, base.quotient(monomial, head), head, coefficient)
        output.update({(index, mask, m): c for (mask, m), c in reduced.items() if c})
    return output


def preserves_union(polynomial):
    return all(not discarded.intersection(head) or discarded.intersection(monomial)
               for head, terms in polynomial.items() for monomial in terms)


pair_companion = {
    tuple(sorted(("kY", "r1"))): {s.mon(s.y, s.B): {s.mon(s.y, 11): Fraction(-1)}},
    tuple(sorted(("kA", "r1"))): {s.mon(s.y, s.B): {s.mon(s.A, 11): Fraction(-1)}},
    tuple(sorted(("bE", "s1"))): {s.mon(11, 29): {s.mon(s.c, 12): Fraction(1)}},
}
cubic_companion = {
    s.mon(z, 29): {s.mon(s.c, z): Fraction(-1)} for z in [11, *range(13, 28)]
}
assert all(preserves_union(f) for f in [*first.values(), *pair_companion.values(), cubic_companion])

targets = {
    "wA": ((2, 0, 0, -1, -1), s.mon(s.u, s.u, 12)),
    "wB": ((0, 0, 0, -1, 1), s.mon(s.A, s.A, 12)),
    "wC": ((1, 0, 0, -1, 0), s.mon(s.u, s.a, 12)),
}
beta_pairs = [("bB", "s1", "wB"), ("bB", "t1", "wB"),
              ("bB", "r1", "wC"), ("bC", "s1", "wC"),
              ("bC", "t1", "wC"), ("bC", "r1", "wA"),
              ("bE", "s1", "wA"), ("bE", "t1", "wA")]
coupled_pairs = [("dC", "s2", "wA"), ("dC", "t2", "wA"),
                 ("dB", "r2", "wA"), ("dB", "s2", "wC"),
                 ("dB", "t2", "wC")]
triples = [(k, positive, negative, target)
           for k in ("kY", "kA")
           for positive, negative, target in beta_pairs + coupled_pairs]
needed_pairs = sorted({tuple(sorted(pair)) for triple in triples
                       for pair in combinations(triple[:3], 2)})
assert len(needed_pairs) == 35
pair_report = []
for left, right in needed_pairs:
    lifts = {1: first[left], 2: first[right]}
    raw = remainder(lifts)
    assert all(mask == 3 for index, mask, monomial in raw)
    companion = pair_companion.get((left, right), {})
    assert bool(raw) == bool(companion), (left, right, raw)
    if companion:
        lifts[3] = companion
        assert not remainder(lifts), (left, right)
    pair_report.append({"pair": [left, right], "residual_count": len(raw),
                        "companion": s.pretty(companion)})

detecting_pair = s.pairs.index((s.mon(s.x, 12), s.mon(s.x, 29)))
triple_report = []
for kappa, positive, negative, target in triples:
    names = (kappa, positive, negative)
    weight, output_monomial = targets[target]
    assert base.add(*(character(first[name]) for name in names)) == weight
    lifts = {1 << i: first[name] for i, name in enumerate(names)}
    for i, j in combinations(range(3), 2):
        companion = pair_companion.get(tuple(sorted((names[i], names[j]))), {})
        if companion:
            lifts[(1 << i) | (1 << j)] = companion
    raw = remainder(lifts)
    assert all(mask == 7 for index, mask, monomial in raw), names
    source = raw.get((detecting_pair, 7, output_monomial), 0)
    assert source == 0, (names, source)
    exceptional = names == ("kA", "bE", "s1")
    assert len(raw) == (34 if exceptional else 0), (names, len(raw))
    if exceptional:
        lifts[7] = cubic_companion
        assert not remainder(lifts), names
    triple_report.append({"triple": names, "target": target, "source": str(source),
                          "cubic_residual_count": len(raw),
                          "companion": s.pretty(cubic_companion) if exceptional else []})

# The target E, z18, and z0 coordinates force K=1 and
# 15*B + 16*D + N1 = 16, with B+D=N1+N2. Enumerate the now bounded
# integer possibilities only, not tangent characters or Hom systems.
patterns = [(B, D, N1, N2) for B in range(2) for D in range(2)
            for N1 in range(17) for N2 in range(3)
            if B + D == N1 + N2 and 15 * B + 16 * D + N1 == 16]
assert patterns == [(0, 1, 0, 1), (1, 0, 1, 0)]
assert len(triples) == 26
output = unit / "temp/section-ring/coupled-kappa-cubic.json"
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(json.dumps({
    "representatives": {name: s.pretty(f) for name, f in first.items()},
    "pair": pair_report, "triple": triple_report,
    "target_count_patterns": patterns,
}, indent=2) + "\n")
print("35 lower pairs lift preserving J; all 26 cubic union sources vanish.")
print("Only kA*betaE*s1 needs a cubic companion, which also preserves J.")
print("Every union-target monomial in this 13-direction sector has degree three.")
