"""Certify the degree-zero tangent lifting map at Delta_30.

Run with uv run <path-to-this-file>. Only the Python standard library is used.
The calculation enumerates monomial T1 classes and checks the complete
shared-factor syzygy set of the stellar fourfold extension.
"""

import importlib.util
import json
from itertools import combinations, combinations_with_replacement
from pathlib import Path


def load_flag_module():
    path = Path(__file__).with_name("low-chern-flag-calculation.py")
    spec = importlib.util.spec_from_file_location("flag_construction", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def enumerate_weights(vertices, faces, generators):
    nonneighbor = {
        i: {j for j in vertices if i != j and frozenset((i, j)) not in faces}
        for i in vertices
    }
    result = []
    for i, j in generators:
        tests = (nonneighbor[i] | nonneighbor[j]) - {i, j}
        allowed = [vertex for vertex in vertices if vertex not in (i, j)]
        for a, b in combinations_with_replacement(allowed, 2):
            if frozenset((a, b)) not in faces:
                continue
            if all(frozenset((a, b, k)) not in faces for k in tests):
                result.append(((i, j), (a, b)))
    return result


def main():
    flag = load_flag_module()
    facets, _ = flag.construct(30)
    faces = flag.all_faces(facets)
    vertices = sorted(set().union(*facets))
    u, v, new_vertex, auxiliary = 0, 8, 33, 34
    special = (u, v)
    generators = [pair for pair in combinations(vertices, 2) if frozenset(pair) not in faces]
    generator_set = set(generators)
    monomial_generators = [pair for pair in generators if pair != special]
    weights = enumerate_weights(vertices, faces, generators)

    def normal_form(monomial):
        monomial = list(monomial)
        while u in monomial and v in monomial:
            monomial.remove(u)
            monomial.remove(v)
            monomial.extend((auxiliary, new_vertex))
        if any(a in monomial and b in monomial for a, b in monomial_generators):
            return None
        return tuple(sorted(monomial))

    def vanishes(terms):
        coefficients = {}
        for coefficient, monomial in terms:
            key = normal_form(monomial)
            if key is not None:
                coefficients[key] = coefficients.get(key, 0) + coefficient
        return not any(coefficients.values())

    # Schreyer syzygies for monomial pairs and for uv-zT versus uw or vw.
    syzygies = []
    for first, second in combinations(monomial_generators, 2):
        common = set(first) & set(second)
        if common:
            first_multiplier = tuple(x for x in second if x not in common)
            second_multiplier = tuple(x for x in first if x not in common)
            syzygies.append(((1, first_multiplier, first), (-1, second_multiplier, second)))
    for endpoint, opposite in ((u, v), (v, u)):
        for outside in vertices:
            old_generator = tuple(sorted((endpoint, outside)))
            if old_generator == special or old_generator not in generator_set:
                continue
            new_generator = tuple(sorted((new_vertex, outside)))
            assert new_generator in generator_set
            syzygies.append((
                (1, (outside,), special),
                (-1, (opposite,), old_generator),
                (1, (auxiliary,), new_generator),
            ))

    negative_new_vertex = []
    for generator, target in weights:
        correction = {generator: target}
        if new_vertex in generator:
            outside = next(x for x in generator if x != new_vertex)
            endpoint = next(x for x in (u, v) if x in target)
            opposite = v if endpoint == u else u
            remaining = list(target)
            remaining.remove(endpoint)
            second_generator = tuple(sorted((opposite, outside)))
            assert second_generator in generator_set
            correction[second_generator] = (auxiliary, remaining[0])
            negative_new_vertex.append({"generator": generator, "target": target})
        for syzygy in syzygies:
            terms = [
                (coefficient, multiplier + correction[relation])
                for coefficient, multiplier, relation in syzygy
                if relation in correction
            ]
            assert vanishes(terms), (generator, target, syzygy, terms)

    assert len(weights) == 398
    assert len(negative_new_vertex) == 8
    print(json.dumps({
        "stage": 30,
        "tangent_weight_count": len(weights),
        "negative_new_vertex_weight_count": len(negative_new_vertex),
        "lift_failure_count": 0,
        "negative_new_vertex_weight": negative_new_vertex,
    }, indent=2))


if __name__ == "__main__":
    main()
