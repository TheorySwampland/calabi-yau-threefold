"""Three union-obstruction functionals and their single-row global witnesses.

Run: uv run --with sympy python <path-to-this-file>.
Only the three previously identified target characters are examined.
No full projected-character or global-tangent scan is performed.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "family", unit / "work/flag-coupled-rational-integration-calculation.py"
)
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s, base = family.stratum, family.base
s.boundary.tail = {
    g: [(Fraction(str(c.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, c in terms.items() if c.as_expr().subs(family.t.as_expr(), 1)]
    for g, terms in family.tails.items()
}
s.scroll.tail = {g: [(c, 0, m) for c, m in terms]
                 for g, terms in s.boundary.tail.items()}
s.scroll.weight = family.weights
s.normalcache = {}
s.syz = list(s.boundary.syzygies())
s.bygen = defaultdict(set)
for i, syzygy in enumerate(s.syz):
    for coefficient, multiplier, generator in syzygy:
        s.bygen[generator].add(i)

outer = {4, 5, 6, *range(11, 30)}
core = set(base.vertices) - outer
marked = [g for g in base.generators if outer.intersection(g)]
marked_set = set(marked)
outside = [m for m in base.standard2 if not outer.intersection(m)]
mixed_pairs = {i for i, (f, g) in enumerate(s.pairs) if outer.intersection(f + g)}
mon = lambda *variables: tuple(sorted(variables))
u, a, A, x = s.u, s.a, s.A, s.x
endpoint = s.scroll.path[-1]
source = mon(x, endpoint)


def normal(monomial):
    if outer.intersection(monomial):
        return {}
    return s.normal(monomial)


def reduced(vector, pivots):
    result = dict(vector)
    for i, row in sorted(pivots.items()):
        coefficient = result.get(i, 0)
        if coefficient:
            for j, value in row.items():
                result[j] = result.get(j, 0) - coefficient * value
                if not result[j]:
                    del result[j]
    return result


names = {getattr(s, name): name for name in
         ["u", "v", "a", "b", "c", "d", "p", "q", "x", "y", "T", "A", "B", "C", "E"]}
names.update({z: f"z{i}" for i, z in enumerate(s.scroll.path)})
pretty = lambda m: "*".join(names[z] for z in m)
report = []
for weight, detecting_monomial, normalization in [
    ((2, 0, 0, -1, -1), mon(u, u), Fraction(1, 2)),
    ((0, 0, 0, -1, 1), mon(A, A), Fraction(-1)),
    ((1, 0, 0, -1, 0), mon(u, a), Fraction(1, 2)),
]:
    unknowns = [(g, m) for g in marked for m in outside
                if base.add(s.boundary.monomial_degree(m),
                            base.negative(s.boundary.monomial_degree(g))) == weight]
    index = {value: i for i, value in enumerate(unknowns)}
    choices = defaultdict(list)
    for i, (g, m) in enumerate(unknowns):
        choices[g].append((i, m))
    rows = []
    for j in set().union(*(s.bygen[g] for g in choices)) & mixed_pairs:
        components = defaultdict(lambda: defaultdict(Fraction))
        for coefficient, multiplier, g in s.syz[j]:
            for i, m in choices[g]:
                for term, value in normal(base.multiply(multiplier, m)).items():
                    components[term][i] += coefficient * value
        rows.extend({i: c for i, c in row.items() if c} for row in components.values())
    _, kernel = base.row_reduce(rows, len(unknowns))

    translations = []
    for discarded in outer:
        for retained in core:
            if base.add(s.newdegree[retained], base.negative(s.newdegree[discarded])) != weight:
                continue
            vector = defaultdict(Fraction)
            for g in marked:
                for coefficient, term in [(1, g)] + [(-c, m) for c, m in s.boundary.tail.get(g, [])]:
                    for j, z in enumerate(term):
                        if z == discarded:
                            for m, value in normal(base.multiply(term[:j] + term[j + 1:], (retained,))).items():
                                vector[index[g, m]] += coefficient * value
            translations.append({i: c for i, c in vector.items() if c})
    pivots, _ = base.row_reduce(translations, len(unknowns))
    detecting_index = index[source, detecting_monomial]
    assert all(not vector.get(detecting_index) for vector in translations)
    representative = next(vector for vector in kernel if reduced(vector, pivots))
    assert normalization * representative[detecting_index] == 1
    # Previously established dimension one; here verify this explicit functional
    # has exactly the translation subspace as its kernel in the target kernel.
    assert len(kernel) == len(pivots) + 1

    global_unknowns, global_rows = s.rowsfor(weight)
    global_index = {value: i for i, value in enumerate(global_unknowns)}
    witnesses = []
    # One fixed interior coordinate suffices. Near the far endpoint, the
    # corresponding row can contain additional unknowns and is not used.
    for i, z in [(1, s.scroll.path[1])]:
        pair = (mon(x, z), source)
        pair_index = s.pairs.index(pair)
        target = base.multiply(detecting_monomial, (z,))
        expected = {global_index[source, detecting_monomial]: Fraction(-1)}
        assert global_rows[pair_index, target] == expected, (weight, i, global_rows[pair_index, target], expected)
        assert s.syz[pair_index] == [(1, (endpoint,), pair[0]), (-1, (z,), source)]
        witnesses.append({"path_index": i, "pair_index": pair_index,
                          "output_monomial": pretty(target)})
    result = {
        "weight": weight, "source": pretty(source),
        "detecting_monomial": pretty(detecting_monomial),
        "normalization": str(normalization),
        "representative": [[pretty(g), pretty(m), str(c)]
                           for j, c in representative.items() for g, m in [unknowns[j]]],
        "singleton_global_row_count": len(witnesses), "witness": witnesses,
    }
    report.append(result)
    print("FUNCTIONAL", json.dumps({k: v for k, v in result.items()
                                     if k not in {"representative", "witness"}}), flush=True)

(unit / "temp/section-ring/coupled-union-functional.json").write_text(
    json.dumps(report, indent=2) + "\n")
