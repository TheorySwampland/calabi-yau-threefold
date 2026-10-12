"""Full targeted a3*a5 image on the resonant s=1 fiber.

Run with uv run python <path-to-this-file>. Standard library only.
The temporary copy completed this new-fiber calculation in under 0.1s.
It does not rerun the 549-pair flatness certificate.
"""

import importlib.util
import json
from collections import defaultdict
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "resonant", unit / "work/flag-resonant-continuation-calculation.py"
)
resonant = importlib.util.module_from_spec(spec)
spec.loader.exec_module(resonant)
base = resonant.base
u, v, a, b, c, d, x, y, p, q, t = (
    resonant.u, resonant.v, resonant.a, resonant.b, resonant.c,
    resonant.d, resonant.x, resonant.y, resonant.p, resonant.q, resonant.T,
)
left, middle, right = 3, 4, 5
relation = (left, right)
tails = {
    g: [(coefficient, monomial) for coefficient, _, monomial in terms]
    for g, terms in resonant.tail.items()
}


def normal_form(monomial):
    polynomial = {monomial: 1}
    remainder = defaultdict(int)
    while polynomial:
        term = max(polynomial, key=lambda m: (sum(resonant.weight[i] for i in m), m))
        coefficient = polynomial.pop(term)
        divisor = next((g for g in base.generators if base.quotient(term, g) is not None), None)
        if divisor is None:
            remainder[term] += coefficient
            continue
        multiplier = base.quotient(term, divisor)
        for value, target in tails.get(divisor, []):
            key = base.multiply(multiplier, target)
            polynomial[key] = polynomial.get(key, 0) + coefficient * value
            if not polynomial[key]:
                del polynomial[key]
    return {m: value for m, value in remainder.items() if value}


independent = [i for i in base.vertices if i not in (v, b, c, d, q, x, y, t)]
degree = {i: tuple(int(i == j) for j in independent) for i in independent}
add, negative = base.add, base.negative
degree[v] = degree[t] = degree[u]
degree[b] = add(degree[u], degree[p], negative(degree[a]))
degree[c] = add(degree[u], degree[u], negative(degree[a]))
degree[d] = add(degree[u], degree[a], negative(degree[p]))
degree[q] = add(degree[u], degree[u], negative(degree[p]))
degree[x], degree[y] = degree[p], degree[a]


def monomial_degree(monomial):
    return add(*(degree[i] for i in monomial))


# Since neither endpoint occurs in a changed equation, (a3,a5)_2 is
# spanned by precisely the standard monomials visibly containing one.
targets = [m for m in base.standard2 if left not in m and right not in m]
groups = defaultdict(list)
for target in targets:
    groups[monomial_degree(target)].append(target)
annihilators = sorted({
    other for endpoint in relation for other in base.vertices
    if other not in relation and tuple(sorted((endpoint, other))) in base.genset
})


def solve_image():
    result = []
    for degree_key, monomials in groups.items():
        components = defaultdict(lambda: defaultdict(int))
        for index, monomial in enumerate(monomials):
            for variable in annihilators:
                for target, value in normal_form(base.multiply((variable,), monomial)).items():
                    components[(variable, target)][index] += value
        rows = [dict(row) for row in components.values()]
        pivots, solutions = base.row_reduce(rows, len(monomials))
        result.append({
            "target": [base.monomial_name(m) for m in monomials],
            "unknown_count": len(monomials),
            "rank": len(pivots),
            "image": [
                [[base.monomial_name(monomials[i]), str(value)] for i, value in sorted(solution.items())]
                for solution in solutions
            ],
        })
    return result


if __name__ == "__main__":
    result = solve_image()
    summary = {
        "fiber": "resonant s=1",
        "relation": base.monomial_name(relation),
        "quotient_target_count": len(targets),
        "character_count": len(groups),
        "maximum_unknown_count": max(map(len, groups.values())),
        "annihilator": [base.variable_name(i) for i in annihilators],
        "image_basis": [image for entry in result for image in entry["image"]],
    }
    print(json.dumps(summary, indent=2))
    output = unit / "temp/section-ring/resonant-exterior-image.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({"summary": summary, "character": result}, indent=2) + "\n")
