"""Finite direct cubic source, adjoint subtraction, and cached normalization.

Run with uv run --no-project --with sympy python <path> --stage <stage>.
Stages: direct, adjoint, normalize, project, all. Accepted source traces, adjoints,
negative-character representatives, and zero-head quotient caches are inputs.
No Hom system is solved and no previous family certificate is executed.
"""

import argparse
import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
output = unit / "temp/section-ring"
files = {
    "direct": "coupled-union-cubic-direct.json",
    "adjoint": "coupled-union-cubic-raw-source.json",
    "normalized": "coupled-union-cubic-normalized.json",
    "cache": "coupled-union-cubic-cache-reduced.json",
    "classification": "coupled-union-cubic-cache-classification.json",
    "pruned": "coupled-union-cubic-pruned.json",
    "projected": "coupled-union-cubic-final-source.json",
}


def read(name):
    return json.loads((output / files.get(name, name)).read_text())


def write(name, value):
    output.mkdir(parents=True, exist_ok=True)
    (output / files.get(name, name)).write_text(json.dumps(value, indent=2) + "\n")


def clean(polynomial):
    return {key: coefficient for key, coefficient in polynomial.items() if coefficient}


def weight_text(weight):
    return "[" + ",".join(map(str, weight)) + "]"


class Engine:
    def __init__(self):
        spec = importlib.util.spec_from_file_location(
            "family", unit / "work/flag-coupled-rational-integration-calculation.py"
        )
        family = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(family)
        self.s, self.base = family.stratum, family.base
        self.tail = {
            g: [(Fraction(str(c.as_expr().subs(family.t.as_expr(), 1))), m)
                for m, c in terms.items() if c.as_expr().subs(family.t.as_expr(), 1)]
            for g, terms in family.tails.items()
        }
        self.weights = family.weights
        s = self.s
        self.z = s.scroll.path
        self.outer = {s.B, s.C, s.E, *self.z}
        self.names = {getattr(s, name): name for name in
                      ["u", "v", "a", "b", "c", "d", "p", "q", "x", "y", "T", "A", "B", "C", "E"]}
        self.names.update({z: f"z{i}" for i, z in enumerate(self.z)})
        self.inverse = {name: variable for variable, name in self.names.items()}
        self.heads = self.mon(s.x, self.z[1]), self.mon(s.x, self.z[18])
        self.targets = [
            ("A", (2, 0, 0, -1, -1), self.mon(s.u, s.u, self.z[1]), Fraction(1, 2)),
            ("B", (0, 0, 0, -1, 1), self.mon(s.A, s.A, self.z[1]), Fraction(-1)),
            ("C", (1, 0, 0, -1, 0), self.mon(s.u, s.a, self.z[1]), Fraction(1, 2)),
        ]
        self.by_degree = defaultdict(list)
        for monomial in self.base.standard2:
            self.by_degree[self.degree(monomial)].append(monomial)
        self.normal_cache, self.trace_cache, self.terminal_cache = {}, {}, {}

    @staticmethod
    def mon(*variables):
        return tuple(sorted(variables))

    def pretty(self, monomial):
        return "*".join(self.names[v] for v in monomial)

    def decode(self, text):
        return self.mon(*(self.inverse[name] for name in text.split("*"))) if text else ()

    def degree(self, monomial):
        return self.s.boundary.monomial_degree(monomial)

    def slot_weight(self, slot):
        head, monomial = slot
        return self.base.add(self.degree(monomial), self.base.negative(self.degree(head)))

    def allowed(self, head, monomial):
        return not self.outer.intersection(head) or self.outer.intersection(monomial)

    def trace(self, polynomial):
        polynomial = dict(polynomial)
        remainder, instructions = defaultdict(Fraction), defaultdict(Fraction)
        while polynomial:
            monomial = max(polynomial, key=lambda m: (sum(self.weights[v] for v in m), m))
            coefficient = polynomial.pop(monomial)
            head = next((g for g in self.base.generators
                         if self.base.quotient(monomial, g) is not None), None)
            if head is None:
                remainder[monomial] += coefficient
                continue
            multiplier = self.base.quotient(monomial, head)
            instructions[head, multiplier] += coefficient
            for value, term in self.tail.get(head, []):
                key = self.base.multiply(multiplier, term)
                polynomial[key] = polynomial.get(key, 0) + coefficient * value
                if not polynomial[key]:
                    del polynomial[key]
        return clean(remainder), clean(instructions)

    def normal(self, monomial):
        if monomial not in self.normal_cache:
            self.normal_cache[monomial] = self.trace({monomial: Fraction(1)})[0]
        return self.normal_cache[monomial]

    def steps(self, monomial):
        if monomial not in self.trace_cache:
            self.trace_cache[monomial] = self.trace({monomial: Fraction(1)})[1]
        return self.trace_cache[monomial]

    def terminal(self, target, multiplier):
        key = target, multiplier
        if key not in self.terminal_cache:
            needed = self.base.add(self.degree(target), self.base.negative(self.degree(multiplier)))
            self.terminal_cache[key] = clean({
                m: self.normal(self.base.multiply(multiplier, m)).get(target, 0)
                for m in self.by_degree[needed]
            })
        return self.terminal_cache[key]

    def from_instructions(self, instructions, target, normalization=Fraction(1)):
        polynomial = defaultdict(Fraction)
        for (head, multiplier), first_coefficient in instructions.items():
            for first_tail in self.base.standard2:
                if not self.allowed(head, first_tail):
                    continue
                for (second_head, second_multiplier), second_coefficient in self.steps(
                    self.base.multiply(multiplier, first_tail)
                ).items():
                    for second_tail, terminal_coefficient in self.terminal(target, second_multiplier).items():
                        if self.allowed(second_head, second_tail):
                            key = tuple(sorted(((head, first_tail), (second_head, second_tail))))
                            polynomial[key] += normalization * first_coefficient * second_coefficient * terminal_coefficient
        return clean(polynomial)

    def serialize(self, polynomial):
        return [[[[self.pretty(g), self.pretty(m)] for g, m in key], str(c)]
                for key, c in sorted(polynomial.items()) if c]

    def unserialize(self, polynomial):
        return {tuple((self.decode(g), self.decode(m)) for g, m in key): Fraction(c)
                for key, c in polynomial}

    def head_representatives(self):
        s, mon, z = self.s, self.mon, self.z
        first, last = self.heads
        result = []
        for label, variable, weight in [
            ("chi_B", s.B, (15, 1, -16, -1, 1)),
            ("chi_C", s.C, (16, 1, -16, -1, 0)),
            ("chi_E", s.E, (17, 1, -16, -1, -1)),
        ]:
            result.append((label, weight, {first: {mon(variable, z[0]): Fraction(1)}}))
        for label, variable, following, weight in [
            ("coupled_B", s.B, s.C, (-1, 1, 0, -1, 1)),
            ("coupled_C", s.C, s.E, (0, 1, 0, -1, 0)),
        ]:
            result.append((label, weight, {
                last: {mon(variable, s.v): Fraction(1), mon(variable, s.b): Fraction(-1)},
                mon(s.b, z[18]): {mon(following, s.v): Fraction(1)},
                mon(s.v, z[18]): {mon(following, s.v): Fraction(1), mon(following, s.d): Fraction(-1)},
            }))
        result.append(("kappa_y", (17, 0, -16, -1, 0), {first: {mon(s.y, z[0]): Fraction(1)}}))
        kappa_A = {first: {mon(s.A, z[0]): Fraction(1)}, mon(z[0], z[2]): {mon(s.u, z[0]): Fraction(-1)}}
        for j in range(3, 19):
            kappa_A[mon(z[1], z[j])] = {mon(s.u, z[j - 1]): Fraction(1)}
        result.append(("kappa_A", (17, 0, -16, -1, 0), kappa_A))
        return result


def direct_stage(engine):
    previous = read("coupled-union-cubic-source.json")
    terminal_report = []
    for label, weight, target, normalization in engine.targets:
        for variable in engine.base.vertices:
            terms = engine.terminal(target, (variable,))
            if terms:
                terminal_report.append({"target": label, "multiplier": engine.pretty((variable,)),
                                        "tails": [[engine.pretty(m), str(c)] for m, c in terms.items()]})
    report = []
    for seed in previous:
        instructions = {(engine.decode(g), engine.decode(mult)): Fraction(c)
                        for g, mult, c in seed["central_reduction"]}
        for label, weight, target, normalization in engine.targets:
            polynomial = engine.from_instructions(instructions, target, normalization)
            slots = set().union(*(set(key) for key in polynomial)) if polynomial else set()
            report.append({
                "seed": seed["name"], "target": label, "seed_weight": seed["weight"],
                "remaining_weight": engine.base.add(weight, engine.base.negative(tuple(seed["weight"]))),
                "monomial_count": len(polynomial), "slot_count": len(slots),
                "head_count": len({g for g, m in slots}),
                "heads": [engine.pretty(g) for g in sorted({g for g, m in slots})],
                "polynomial": engine.serialize(polynomial),
            })
    assert len(terminal_report) == 14
    assert sum(row["monomial_count"] for row in report) == 2868
    write("direct", {"terminal": terminal_report, "direct": report,
                     "central_trace_count": len(engine.trace_cache)})
    print("Direct source: 14 terminal channels and 2868 quadratic coefficient monomials.")


def adjoint_stage(engine):
    direct = read("direct")
    adjoint = read("coupled-union-cubic-adjoint.json")
    row_cache, report = {}, []

    def quadratic_row(first, second, target):
        common = set(first) & set(second)
        left = tuple(v for v in second if v not in common)
        right = tuple(v for v in first if v not in common)
        central = defaultdict(Fraction)
        for head, multiplier, sign in [(first, left, -1), (second, right, 1)]:
            for coefficient, monomial in engine.tail.get(head, []):
                central[engine.base.multiply(multiplier, monomial)] += sign * coefficient
        residue, instructions = engine.trace(clean(central))
        assert not residue
        instructions = defaultdict(Fraction, instructions)
        instructions[first, left] -= 1
        instructions[second, right] += 1
        instructions = clean(instructions)
        return engine.from_instructions(instructions, target), instructions

    for entry in direct["direct"]:
        direct_polynomial = engine.unserialize(entry["polynomial"])
        matches = [row for row in adjoint if row["name"] == entry["seed"] and row["target"] == entry["target"]]
        correction = defaultdict(Fraction)
        if matches:
            assert len(matches) == 1
            for witness in matches[0]["adjoint"]:
                first, second = map(engine.decode, witness["pair"])
                target = engine.decode(witness["output"])
                key = first, second, target
                if key not in row_cache:
                    row_cache[key] = quadratic_row(first, second, target)
                for monomial, coefficient in row_cache[key][0].items():
                    correction[monomial] += Fraction(witness["coefficient"]) * coefficient
        correction = clean(correction)
        remaining = defaultdict(Fraction, direct_polynomial)
        for monomial, coefficient in correction.items():
            remaining[monomial] -= coefficient
        remaining = clean(remaining)
        slots = set().union(*(set(key) for key in remaining)) if remaining else set()
        characters = {engine.slot_weight(slot) for slot in slots}
        character_pairs = {tuple(sorted((engine.slot_weight(a), engine.slot_weight(b)))) for a, b in remaining}
        report.append({
            "seed": entry["seed"], "target": entry["target"],
            "Q_term_count": len(direct_polynomial), "lambdaB_term_count": len(correction),
            "remaining_term_count": len(remaining), "remaining_slot_count": len(slots),
            "remaining_head_count": len({g for g, m in slots}),
            "remaining_character_count": len(characters),
            "remaining_character_pair_count": len(character_pairs),
            "characters": sorted(characters), "character_pairs": sorted(character_pairs),
            "lambdaB": engine.serialize(correction), "remaining": engine.serialize(remaining),
        })
    assert len(row_cache) == 7
    write("adjoint", {
        "row": [{"pair": [engine.pretty(first), engine.pretty(second)], "output": engine.pretty(target),
                 "polynomial": engine.serialize(polynomial),
                 "instructions": [[engine.pretty(g), engine.pretty(mult), str(c)]
                                  for (g, mult), c in instructions.items()]}
                for (first, second, target), (polynomial, instructions) in row_cache.items()],
        "result": report,
    })
    print("Subtracted the five accepted adjoints, including N2(S0) and N1(S1).")


def substitute(polynomial, substitution):
    result = defaultdict(Fraction)
    for monomial, coefficient in polynomial:
        for choices in product(*(substitution[variable].items() for variable in monomial)):
            key = tuple(sorted(variable for variable, value in choices))
            value = Fraction(coefficient)
            for variable, factor in choices:
                value *= factor
            result[key] += value
    return clean(result)


def polynomial_report(target, polynomial, features, unknown_kind):
    used = set().union(*(set(key) for key in polynomial)) if polynomial else set()
    unknown = {variable for variable in used if features[variable]["kind"] == unknown_kind}
    return {"target": target, "term_count": len(polynomial), "feature_count": len(used),
            "unknown_feature_count": len(unknown),
            "unknown_character_count": len({tuple(features[v]["weight"]) for v in unknown}),
            "polynomial": [[key, str(c)] for key, c in sorted(polynomial.items())]}


def retain_features(reports, features):
    used = set().union(*(set(key) for row in reports for key, c in row["polynomial"])) if any(
        row["polynomial"] for row in reports
    ) else set()
    return {variable: feature for variable, feature in features.items() if variable in used}


def character_features(features, kind):
    result = defaultdict(list)
    for variable, feature in features.items():
        if feature["kind"] == kind:
            result[tuple(feature["weight"])].append(variable)
    return [[weight, sorted(variables)] for weight, variables in sorted(result.items())]


def normalize_stage(engine):
    s, mon = engine.s, engine.mon
    features, seed_parameter = {}, {}
    negative, head_map = defaultdict(dict), defaultdict(dict)
    for label, weight, lift in engine.head_representatives():
        index = int(label == "kappa_A")
        variable = "head:" + weight_text(weight) + ":" + str(index)
        seed_parameter[label] = variable
        features[variable] = {"kind": "head", "label": label, "weight": weight, "basis_index": index,
                              "representative": [[engine.pretty(g), engine.pretty(m), str(c)]
                                                 for g, terms in lift.items() for m, c in terms.items()]}
        for head in engine.heads:
            for tail, coefficient in lift.get(head, {}).items():
                head_map[head, tail][variable] = coefficient
    for j, z in enumerate(engine.z):
        wz = defaultdict(Fraction)
        for variable, coefficient in [(s.A, 1), (s.x, -1), (s.y, Fraction(1, 2))]:
            for m, value in engine.normal(mon(variable, z)).items():
                wz[m] += coefficient * value
        representatives = [
            ("r", 0, {mon(s.y, s.B): clean(wz)}),
            ("s", 0, {mon(s.a, s.E): {mon(s.u, z): Fraction(1)}, mon(s.u, s.E): {mon(s.c, z): Fraction(1)}}),
            ("t", 1, {mon(s.B, s.E): {mon(s.C, z): Fraction(1)}}),
        ]
        for label, index, lift in representatives:
            head = next(iter(lift))
            tail = next(iter(lift[head]))
            weight = engine.slot_weight((head, tail))
            variable = "negative:" + weight_text(weight) + ":" + str(index)
            features[variable] = {"kind": "negative", "label": f"{label}{j}", "weight": weight,
                                  "basis_index": index,
                                  "representative": [[engine.pretty(g), engine.pretty(m), str(c)]
                                                     for g, terms in lift.items() for m, c in terms.items()]}
            for g, terms in lift.items():
                for m, coefficient in terms.items():
                    negative[g, m][variable] = coefficient
    indices, slot_substitution = {}, {}

    def slot_image(slot):
        if slot not in slot_substitution:
            weight = engine.slot_weight(slot)
            head, tail = slot
            if weight[1] < 0:
                slot_substitution[slot] = dict(negative.get(slot, {}))
            elif head in engine.heads:
                slot_substitution[slot] = dict(head_map.get(slot, {}))
            else:
                if weight not in indices:
                    indices[weight] = {entry: i for i, entry in enumerate(s.groups[weight])}
                index = indices[weight][slot]
                variable = "cochain:" + weight_text(weight) + ":" + str(index)
                features[variable] = {"kind": "cochain", "weight": weight, "slot_index": index,
                                      "head": engine.pretty(head), "tail": engine.pretty(tail)}
                slot_substitution[slot] = {variable: Fraction(1)}
        return slot_substitution[slot]

    combined = {target: defaultdict(Fraction) for target in ("A", "B", "C")}
    by_seed = []
    for row in read("adjoint")["result"]:
        polynomial = defaultdict(Fraction)
        for pair, coefficient in row["remaining"]:
            (g1, m1), (g2, m2) = pair
            left = slot_image((engine.decode(g1), engine.decode(m1)))
            right = slot_image((engine.decode(g2), engine.decode(m2)))
            for a, x in left.items():
                for b, y in right.items():
                    polynomial[tuple(sorted((a, b)))] += Fraction(coefficient) * x * y
        polynomial = clean(polynomial)
        record = polynomial_report(row["target"], polynomial, features, "cochain")
        record["seed"] = row["seed"]
        by_seed.append(record)
        for key, coefficient in polynomial.items():
            combined[row["target"]][tuple(sorted((seed_parameter[row["seed"]], *key)))] += coefficient
    normalized = [polynomial_report(target, clean(polynomial), features, "cochain")
                  for target, polynomial in combined.items()]
    used_features = retain_features(normalized, features)
    # Retain all seven head representatives to supply their non-head contributions.
    used_features.update({v: f for v, f in features.items() if f["kind"] == "head"})
    write("normalized", {"feature": used_features, "by_seed": by_seed, "combined": normalized,
                         "cochain_character_features": character_features(used_features, "cochain")})
    assert [row["term_count"] for row in normalized] == [1309, 419, 1589]

    # Every full non-head coefficient is HEAD CONTRIBUTION + ZERO-HEAD PART.
    # The accepted export gives the whole normalized zero-head quotient in
    # 113 characters, with 30 basis vectors in 15 of them and zero elsewhere.
    plan = read("coupled-union-zero-head-basis-plan.json")
    basis = read("coupled-union-zero-head-basis.json")
    covered = {tuple(row["weight"]): row["quotient_dimension"] for row in plan["character"]}
    positive_zero = (-2, 1, -1, -1, 3)
    retained = json.loads((unit / "temp/transverse-local/union-pair-support.json").read_text())
    assert any(tuple(row["weight"]) == positive_zero and row["Homdim"] == 0 for row in retained)
    covered[positive_zero] = 0
    full_head, full_zero = defaultdict(dict), defaultdict(dict)
    for variable, feature in used_features.items():
        if feature["kind"] == "head":
            for head, tail, coefficient in feature["representative"]:
                full_head[head, tail][variable] = Fraction(coefficient)
    features = dict(used_features)
    for row in basis["character"]:
        weight = tuple(row["weight"])
        assert len(row["quotient_basis"]) == covered[weight]
        for index, representative in enumerate(row["quotient_basis"]):
            variable = "zero:" + weight_text(weight) + ":" + str(index)
            features[variable] = {"kind": "zero", "weight": weight, "basis_index": index,
                                  "representative": representative}
            for head, tail, coefficient in representative:
                full_zero[head, tail][variable] = Fraction(coefficient)
    substitution = {}
    for variable, feature in used_features.items():
        if feature["kind"] != "cochain":
            substitution[variable] = {variable: Fraction(1)}
            continue
        weight = tuple(feature["weight"])
        slot = feature["head"], feature["tail"]
        expression = defaultdict(Fraction, full_head.get(slot, {}))
        if weight in covered:
            for basis_variable, coefficient in full_zero.get(slot, {}).items():
                expression[basis_variable] += coefficient
        else:
            new_variable = variable.replace("cochain:", "zero-cochain:", 1)
            expression[new_variable] += 1
            features[new_variable] = {**feature, "kind": "zero-cochain"}
        substitution[variable] = clean(expression)
    cache_reduced = [polynomial_report(row["target"], substitute(row["polynomial"], substitution),
                                      features, "zero-cochain") for row in normalized]
    features = retain_features(cache_reduced, features)
    unknown = character_features(features, "zero-cochain")
    write("cache", {"feature": features, "combined": cache_reduced, "unknown_character_features": unknown})
    assert [row["term_count"] for row in cache_reduced] == [781, 212, 974]

    # Read accepted dimensions; this performs no new linear algebra.
    known = {}
    for relative in ["temp/section-ring/integrated-full-image.json",
                     "temp/transverse-local/detecting-head-image.json",
                     "temp/transverse-local/union-pair-support.json",
                     "temp/transverse-local/negative-support.json"]:
        data = json.loads((unit / relative).read_text())
        rows = data.get("result", data) if isinstance(data, dict) else data
        for row in rows:
            weight = tuple(row["weight"])
            dimension = row.get("T1dim", row.get("Homdim", 0) - row.get("Derrank", 0))
            if weight in known:
                assert known[weight]["dimension"] == dimension
            known[weight] = {"dimension": dimension, "source": relative}
    unknown_weights = [tuple(weight) for weight, variables in unknown]
    zero_weights = [w for w in unknown_weights if w in known and known[w]["dimension"] == 0]
    positive_weights = [w for w in unknown_weights if w in known and known[w]["dimension"] > 0]
    uncached = [w for w in unknown_weights if w not in known]
    write("classification", {"zero": [[w, known[w]] for w in zero_weights],
                             "positive": [[w, known[w]] for w in positive_weights], "uncached": uncached})
    assert (len(zero_weights), len(positive_weights), len(uncached)) == (63, 4, 82)
    # Kappa has two global quotient classes and detecting-image dimension two.
    # Its normalized zero-head quotient is therefore zero; its head terms
    # were already included above and are not deleted here.
    excluded = set(zero_weights) | {(17, 0, -16, -1, 0)}
    removed = {v for v, f in features.items()
               if f["kind"] == "zero-cochain" and tuple(f["weight"]) in excluded}
    pruned = []
    for row in cache_reduced:
        polynomial = {tuple(key): Fraction(c) for key, c in row["polynomial"]
                      if not set(key).intersection(removed)}
        pruned.append(polynomial_report(row["target"], polynomial, features, "zero-cochain"))
    features = retain_features(pruned, features)
    pending = character_features(features, "zero-cochain")
    assert [row["term_count"] for row in pruned] == [4, 51, 2]
    assert len(pending) == 48 and sum(len(variables) for weight, variables in pending) == 70
    write("pruned", {"feature": features, "combined": pruned,
                     "unknown_character_features": pending, "cached_zero_exclusions": sorted(excluded)})
    print("Cached normalization leaves A:4, B:51, C:2 terms and 70 features in 48 E0 characters.")


def project_stage():
    """Apply the separately computed 48-character feature quotient cache."""
    previous = read("pruned")
    image = read("coupled-union-cubic-feature-image.json")
    features = dict(previous["feature"])
    substitution = {}
    for variable, feature in features.items():
        if feature["kind"] == "zero-cochain":
            substitution[variable] = {
                parameter: Fraction(coefficient)
                for parameter, coefficient in image["feature_substitution"][variable]
            }
        else:
            substitution[variable] = {variable: Fraction(1)}
    features.update({variable: {**feature, "kind": "zero-extra"}
                     for variable, feature in image["new_parameters"].items()})
    result = [polynomial_report(row["target"], substitute(row["polynomial"], substitution),
                                features, "zero-cochain") for row in previous["combined"]]
    expected = sorted(["head:[17,0,-16,-1,0]:1", "zero-extra:[-18,0,17,1,0]:0",
                       "zero:[1,0,-1,-1,1]:1"])
    assert [row["term_count"] for row in result] == [0, 1, 0]
    assert result[1]["polynomial"] == [[tuple(expected), "1"]]
    write("projected", {"feature": retain_features(result, features), "combined": result,
                        "quadratic_base_ideal_reduction_performed": False})
    print("Projected source: U_A=U_C=0, U_B=kappa_A*mu*zeta_A; ambient I2 membership remains separate.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=["direct", "adjoint", "normalize", "project", "all"], default="all")
    arguments = parser.parse_args()
    engine = Engine()
    if arguments.stage in ("direct", "all"):
        direct_stage(engine)
    if arguments.stage in ("adjoint", "all"):
        adjoint_stage(engine)
    if arguments.stage in ("normalize", "all"):
        normalize_stage(engine)
    if arguments.stage in ("project", "all"):
        project_stage()
