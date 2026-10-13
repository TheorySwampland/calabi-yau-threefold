"""The epsilon exterior family and two mixed second-order projections.

Run: uv run --no-project --with sympy python <path-to-this-file>
Only the epsilon tangent character, two mixed-character companion systems,
and the new exact three-parameter family are computed. No full tangent scan
or previous alpha/endpoint-family check is executed.
"""

import ast
import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "closed_family", unit / "work/flag-coupled-rational-integration-calculation.py"
)
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s = family.stratum
base = s.base
s.boundary.tail = {
    g: [(Fraction(str(c.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, c in polynomial.items() if c.as_expr().subs(family.t.as_expr(), 1)]
    for g, polynomial in family.tails.items()
}
s.scroll.tail = {g: [(c, 0, m) for c, m in terms]
                 for g, terms in s.boundary.tail.items()}
s.scroll.weight = family.weights
s.syz = list(s.boundary.syzygies())
s.bygen = defaultdict(set)
s.normalcache = {}
for i, syzygy in enumerate(s.syz):
    for coefficient, multiplier, generator in syzygy:
        s.bygen[generator].add(i)

epsilon = (-1, 0, 0, 0, 1)
report = s.hom_basis(epsilon)
assert tuple(report[k] for k in (
    "unknown_count", "Hom_dimension", "derivation_rank", "T1_dimension"
)) == (680, 45, 37, 8)
eps = [s.decode(row) for row in report["basis"]]
assert eps[0] == {
    s.mon(s.A, s.C): {s.mon(s.x, s.B): 1},
    s.mon(s.A, s.E): {s.mon(s.x, s.C): 1},
}
print("epsilon: 680 coefficients, Hom dimension 45, derivation rank 37, T1 dimension 8.", flush=True)

# Determine which quotient classes admit representatives supported only on
# heads containing a long-path coordinate, after an ambient derivation.
unknowns, _ = s.rowsfor(epsilon)
index = {key: i for i, key in enumerate(unknowns)}
derpairs = [(a, b) for a, b in product(base.vertices, repeat=2)
            if base.add(s.newdegree[b], base.negative(s.newdegree[a])) == epsilon]
derivatives = [s.derivation(a, b, index) for a, b in derpairs]
vectors = [{index[g, m]: c for g, terms in f.items() for m, c in terms.items()}
           for f in eps]
path = set(range(11, 30))
core_rows = []
for k, (head, monomial) in enumerate(unknowns):
    if path.intersection(head):
        continue
    row = {j: f.get(k, 0) for j, f in enumerate(derivatives)}
    row.update({len(derivatives) + j: -f.get(k, 0) for j, f in enumerate(vectors)})
    row = {j: c for j, c in row.items() if c}
    if row:
        core_rows.append(row)
core_pivots, _ = base.row_reduce(core_rows, len(derivatives) + 8)
core_obstructions = [
    {j - len(derivatives): c for j, c in row.items()}
    for i, row in sorted(core_pivots.items()) if i >= len(derivatives)
]
assert len(core_obstructions) == 5
assert set().union(*(set(row) for row in core_obstructions)) == {0, 2, 3, 4, 7}

# These three representatives move only the apex of the long scroll.
motions = [
    {s.A: Fraction(1), s.x: Fraction(-1), s.y: Fraction(1, 2)},
    {s.a: Fraction(-1)},
    {s.y: Fraction(-1)},
]
exterior = []
normalized = list(eps)
for label, motion in zip((1, 5, 6), motions):
    outside = defaultdict(Fraction, vectors[label])
    for variable, coefficient in motion.items():
        for k, c in s.derivation(s.u, variable, index).items():
            outside[k] -= coefficient * c
    outside = {k: c for k, c in outside.items() if c}
    polynomial = defaultdict(dict)
    for k, c in outside.items():
        head, monomial = unknowns[k]
        polynomial[head][monomial] = c
    expected = {}
    for z in range(13, 30):
        assert s.boundary.tail[s.mon(11, z)] == [(Fraction(1), s.mon(s.u, z - 1))]
        terms = defaultdict(Fraction)
        for variable, coefficient in motion.items():
            for monomial, c in s.normal(s.mon(variable, z - 1)).items():
                terms[monomial] += coefficient * c
        expected[s.mon(11, z)] = {m: c for m, c in terms.items() if c}
    assert dict(polynomial) == expected
    exterior.append(expected)
    normalized[label] = expected
print("The pure exterior subspace is exactly span(e1,e5,e6).", flush=True)


def mixed(left, right):
    """The ab S-pair coefficient over Q[a,b]/(a^2,b^2)."""
    tails = {h: [(0, m, Fraction(c)) for c, m in terms]
             for h, terms in s.boundary.tail.items()}
    for bit, polynomial in [(1, left), (2, right)]:
        for head, terms in polynomial.items():
            for monomial, coefficient in terms.items():
                tails.setdefault(head, []).append((bit, monomial, coefficient))
    indices = set().union(*(s.bygen[h] for h in set(left) | set(right)))
    result = {}

    def append(polynomial, bit, multiplier, head, coefficient):
        for newbit, monomial, c in tails.get(head, []):
            if bit & newbit:
                continue
            key = (bit | newbit, base.multiply(multiplier, monomial))
            polynomial[key] = polynomial.get(key, 0) + coefficient * c
            if not polynomial[key]:
                del polynomial[key]

    for i in sorted(indices):
        head1, head2 = s.pairs[i]
        common = set(head1) & set(head2)
        left_multiplier = tuple(z for z in head2 if z not in common)
        right_multiplier = tuple(z for z in head1 if z not in common)
        polynomial = {}
        append(polynomial, 0, left_multiplier, head1, -1)
        append(polynomial, 0, right_multiplier, head2, 1)
        remainder = defaultdict(Fraction)
        while polynomial:
            key = max(polynomial, key=lambda k: (
                -k[0].bit_count(), sum(s.scroll.weight[z] for z in k[1]), k
            ))
            coefficient = polynomial.pop(key)
            bit, monomial = key
            head = next((h for h in base.generators
                         if base.quotient(monomial, h) is not None), None)
            if head is None:
                remainder[bit, monomial] += coefficient
            else:
                append(polynomial, bit, base.quotient(monomial, head), head, coefficient)
        assert all(bit == 3 or not c for (bit, m), c in remainder.items())
        result.update({(i, m): c for (bit, m), c in remainder.items() if bit == 3 and c})
    return result


def project(weight, columns):
    unknowns, rows = s.rowsfor(weight)
    n = len(unknowns)
    hom_dimension = n - len(base.row_reduce(list(rows.values()), n)[0])
    augmented = {key: dict(row) for key, row in rows.items()}
    for j, column in enumerate(columns):
        for key, coefficient in column.items():
            augmented.setdefault(key, {})[n + j] = -coefficient
    pivots, _ = base.row_reduce(list(augmented.values()), n + len(columns))
    obstruction = [{j - n: c for j, c in row.items()}
                   for i, row in sorted(pivots.items()) if i >= n]
    return n, hom_dimension, obstruction


t0 = {s.mon(s.B, s.E): {s.mon(s.C, 11): Fraction(1)}}
t0_columns = [mixed(e, t0) for e in eps]
t0_projection = project((0, -1, 1, 0, 0), t0_columns)
assert t0_projection == (37, 1, [{0: Fraction(1)}]), t0_projection
print("epsilon x t0 has precisely the obstruction t0*xi0=0.", flush=True)

# Read the already retained alpha representatives without executing their
# earlier pure-character or exact-family certificate.
tree = ast.parse((unit / "work/flag-coupled-alpha-slice-calculation.py").read_text())
alpha_rows = next(ast.literal_eval(node.value) for node in tree.body
                  if isinstance(node, ast.Assign)
                  and any(isinstance(target, ast.Name) and target.id == "first_rows"
                          for target in node.targets))
alphas = [s.decode(row) for row in alpha_rows]
alpha_columns = [mixed(a, e) for a in alphas for e in normalized]
alpha_projection = project((-2, 1, 0, 0, 1), alpha_columns)
assert alpha_projection == (258, 15, []), alpha_projection
assert all(not alpha_columns[8 * i + j] for i in range(3) for j in (1, 5, 6))
print("All 24 alpha x epsilon mixed classes vanish; the 9 exterior pairs have zero residual.", flush=True)

# Exact polynomial family with three independent parameters. A monomial
# order makes every central or newly added tail smaller than its head.
zero = (0, 0, 0)
tails = {g: [(zero, m, Fraction(c)) for c, m in terms]
         for g, terms in s.boundary.tail.items()}
for i, polynomial in enumerate(exterior):
    exponent = tuple(int(j == i) for j in range(3))
    for head, terms in polynomial.items():
        for monomial, coefficient in terms.items():
            tails.setdefault(head, []).append((exponent, monomial, coefficient))
weights = {z: s.scroll.weight[z] - 100 * s.newdegree[z][4] + 500 for z in base.vertices}
assert min(weights.values()) > 0
assert all(sum(weights[z] for z in head) > sum(weights[z] for z in monomial)
           for head, terms in tails.items() for exponent, monomial, c in terms)


def add_exponents(left, right):
    return tuple(a + b for a, b in zip(left, right))


@cache
def normal(monomial):
    head = next((g for g in base.generators if base.quotient(monomial, g) is not None), None)
    if head is None:
        return {(zero, monomial): Fraction(1)}
    result = defaultdict(Fraction)
    multiplier = base.quotient(monomial, head)
    for exponent, term, coefficient in tails.get(head, []):
        for (power, standard), c in normal(base.multiply(multiplier, term)).items():
            result[add_exponents(exponent, power), standard] += coefficient * c
    return {key: c for key, c in result.items() if c}


maximum_parameter_degree = 0
for head1, head2 in s.pairs:
    common = set(head1) & set(head2)
    left_multiplier = tuple(z for z in head2 if z not in common)
    right_multiplier = tuple(z for z in head1 if z not in common)
    result = defaultdict(Fraction)
    for head, multiplier, sign in [(head1, left_multiplier, -1), (head2, right_multiplier, 1)]:
        for exponent, term, coefficient in tails.get(head, []):
            for (power, standard), c in normal(base.multiply(multiplier, term)).items():
                combined = add_exponents(exponent, power)
                result[combined, standard] += sign * coefficient * c
                maximum_parameter_degree = max(maximum_parameter_degree, sum(combined))
    assert not any(result.values()), (head1, head2, result)
assert len(s.pairs) == 6821
assert maximum_parameter_degree == 1
for z in path:
    assert s.mon(s.b, z) in base.generators
    assert not tails.get(s.mon(s.b, z))
assert all(path.intersection(m) for polynomial in exterior for terms in polynomial.values() for m in terms)
print("The exact exterior family passes all 6821 S-pairs; its entire b-chart is constant.", flush=True)

# The proposed degree-49 character escape does not escape the local weight
# barrier: all four generating tangent characters have nonnegative pairing.
chi = (17, 1, -16, -1, -1)
tau = (1, -1, 1, 0, -1)
alpha = (-1, 1, 0, 0, 0)
escape = tuple(chi[i] + 16 * tau[i] + 15 * alpha[i] + 17 * epsilon[i] for i in range(5))
cocharacter = (0, 1, 1, -15, 0)
pair = lambda weight: sum(a * b for a, b in zip(cocharacter, weight))
assert escape == (1, 0, 0, -1, 0)
assert [pair(weight) for weight in (chi, tau, alpha, epsilon)] == [0, 0, 1, 0]
assert pair(escape) == 15

output = unit / "temp/epsilon-sector-certificate.json"
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(json.dumps({
    "epsilon": report,
    "core_obstruction": [{str(j): str(c) for j, c in row.items()} for row in core_obstructions],
    "exterior_basis_indices": [1, 5, 6],
    "exterior_representatives": [s.pretty(f) for f in exterior],
    "t0_mixed_residual_count": [len(c) for c in t0_columns],
    "t0_obstruction": "t0*xi0",
    "alpha_mixed_residual_count": [len(c) for c in alpha_columns],
    "alpha_mixed_obstruction_rank": 0,
    "exact_exterior_S_pair_count": len(s.pairs),
    "exact_exterior_maximum_parameter_degree": maximum_parameter_degree,
    "cocharacter": cocharacter,
    "degree_49_character": escape,
}, indent=2) + "\n")
print("The degree-49 character sector satisfies the all-order local factor barrier.", flush=True)
