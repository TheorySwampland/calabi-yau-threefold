"""Exact global constraints on the complete double-locus opening projection.

The accepted actual family and batch-37 projection are inputs. This helper
checks specified exact syzygies and the full 19-dimensional target space.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import sympy as sp

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "actual_chi", unit / "work/flag-coupled-union-chi-family-calculation.py")
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s, base, mon, z = family.s, family.base, family.mon, family.z
r, ss, t, rho, chi, w = sp.symbols("r s t rho chi w")
parameters = (r, ss, t, rho)
variables = {v: sp.Symbol(family.pretty((v,))) for v in base.vertices}
symbols = tuple(variables.values())
tails = defaultdict(lambda: defaultdict(lambda: sp.Integer(0)))
literal_tails = defaultdict(list)
for multiplier, source in ((1, family.accepted_tails()), (chi, family.chi_tails())):
    for head, terms in source.items():
        for power, term, value in terms:
            tails[head][term] += (multiplier * sp.Rational(value)
                                 * sp.prod(p**n for p, n in zip(parameters, power)))
            literal_tails[head].append(((*power, int(multiplier == chi)), term, value))


def product(term):
    return sp.prod(variables[v] for v in term)


def equation(head):
    assert head in base.generators
    return sp.expand(product(head) - sum(value * product(term)
                                        for term, value in tails[head].items()))


def endpoint_constraints():
    b, v, d, A, y, E, a, T = [variables[getattr(s, name)]
                              for name in ("b", "v", "d", "A", "y", "E", "a", "T")]
    Z0, Z18 = variables[z[0]], variables[z[18]]
    Kb, Kv, Kd, Kp, KT = [equation(mon(getattr(s, name), z[0]))
                          for name in ("b", "v", "d", "p", "T")]
    Fb18, Fv18 = equation(mon(s.b, z[18])), equation(mon(s.v, z[18]))
    delta, eta = r * ss * t, ss * t * chi
    identities = {
        "b_endpoint": Z0 * Fb18 - Z18 * Kb
        + delta * (T * Kp / 2 - A * Kv + y * Kb / 2 - y * Kv / 2)
        + eta * E * Kb,
        "v_endpoint": Z0 * Fv18 - Z18 * Kv
        + delta * (A * Kd - A * Kv + y * Kd / 2 - a * KT)
        + eta * E * Kv,
    }
    assert all(sp.expand(value) == 0 for value in identities.values())
    path = [sp.Integer(1)] + [
        sp.expand(r * (r * ss)**(i - 1) * w * (w - 1)**(i - 1))
        for i in range(1, 19)]
    assert [sp.degree(polynomial, w) for polynomial in path] == list(range(19))
    leading = [sp.Poly(polynomial, w).LC() for polynomial in path]
    assert leading == [sp.Integer(1)] + [r * (r * ss)**(i - 1) for i in range(1, 19)]
    high_matrix = sp.Matrix([
        [sp.Poly(path[18] * path[j], w).coeff_monomial(w**degree)
         for j in range(1, 19)]
        for degree in range(19, 37)])
    assert all(high_matrix[row, col] == 0
               for row in range(18) for col in range(row))
    determinant = sp.factor(sp.prod(high_matrix[i, i] for i in range(18)))
    assert determinant == r**495 * ss**459
    report = {
        "exact_endpoint_syzygies": len(identities),
        "target_dimension": len(path),
        "target_polynomials": [str(polynomial) for polynomial in path],
        "high_coefficient_matrix_shape": list(high_matrix.shape),
        "high_coefficient_determinant": str(determinant),
        "consequence": "The B-linear restrictions of h(bz0), h(vz0) to Sigma_X are constant in w.",
        "pending": "Combine the constant target with the complete remaining global constraint.",
    }
    print("ENDPOINT_TARGET_COMPRESSION", report["target_dimension"],
          "HIGH_MATRIX_DETERMINANT", determinant, flush=True)
    return report


def opening_compatibility():
    """Check every first-order relation of the actual family for one cochain."""
    zero = (0, 0, 0, 0, 0)
    rho_power = (0, 0, 0, 1, 0)
    correction = {
        mon(s.A, s.C): [(zero, mon(s.B, s.B), Fraction(1)),
                       (rho_power, mon(s.B, z[0]), Fraction(-1, 2))],
        mon(s.A, s.E): [(zero, mon(s.B, s.C), Fraction(1)),
                       (rho_power, mon(s.C, z[0]), Fraction(-1, 2))],
        mon(s.y, s.C): [(rho_power, mon(s.B, z[0]), Fraction(1))],
        mon(s.y, s.E): [(rho_power, mon(s.C, z[0]), Fraction(1))],
    }

    def add(out, key, value):
        if value:
            out[key] = out.get(key, Fraction(0)) + value
            if not out[key]:
                del out[key]

    def plus(first, second):
        return tuple(a + b for a, b in zip(first, second))

    @lru_cache(None)
    def head_of(term):
        return next((head for head in base.generators
                     if base.quotient(term, head) is not None), None)

    @lru_cache(None)
    def can_change(term):
        head = head_of(term)
        if head is None:
            return False
        if head in correction:
            return True
        multiplier = base.quotient(term, head)
        return any(can_change(base.multiply(multiplier, tail))
                   for power, tail, value in literal_tails.get(head, []))

    @lru_cache(None)
    def normal(term, theta_degree):
        if theta_degree < 0 or (theta_degree > 0 and not can_change(term)):
            return {}
        head = head_of(term)
        if head is None:
            return {(zero, term): Fraction(1)} if theta_degree == 0 else {}
        multiplier = base.quotient(term, head)
        out = {}
        for bit, source in ((0, literal_tails), (1, correction)):
            if bit > theta_degree:
                continue
            for power, tail, value in source.get(head, []):
                for (extra, standard), coefficient in normal(
                        base.multiply(multiplier, tail), theta_degree - bit).items():
                    add(out, (plus(power, extra), standard), value * coefficient)
        return out

    pairs = {}
    selected = []
    for index, (first, second) in enumerate(s.pairs):
        common = set(first) & set(second)
        left = tuple(v for v in second if v not in common)
        right = tuple(v for v in first if v not in common)
        terms = [(first, left, -1), (second, right, 1)]
        pairs[index] = terms
        if any(head in correction or any(
                can_change(base.multiply(multiplier, tail))
                for power, tail, value in literal_tails.get(head, []))
               for head, multiplier, sign in terms):
            selected.append(index)

    def remainders(indices, theta_degree):
        residual = []
        for index in indices:
            out = {}
            for head, multiplier, sign in pairs[index]:
                for bit, source in ((0, literal_tails), (1, correction)):
                    if bit > theta_degree:
                        continue
                    for power, tail, value in source.get(head, []):
                        for (extra, standard), coefficient in normal(
                                base.multiply(multiplier, tail), theta_degree - bit).items():
                            add(out, (plus(power, extra), standard),
                                sign * value * coefficient)
            residual.extend([index, [family.pretty(g) for g, m, sign in pairs[index]],
                             power, family.pretty(term), str(value)]
                            for (power, term), value in out.items())
        return residual

    first = remainders(selected, 1)
    report = {
        "scope": "Only positive theta coefficients; the accepted five-parameter certificate is an input.",
        "first_order_selected_pairs": len(selected),
        "first_order_unchanged_pairs": len(s.pairs) - len(selected),
        "first_order_remainder_count": len(first),
        "first_order_remainders": first,
        "correction": [[family.pretty(head), power, family.pretty(term), str(value)]
                       for head, terms in correction.items()
                       for power, term, value in terms],
    }
    print("ACTUAL_OPENING_FIRST_ORDER", len(selected), "SELECTED_PAIRS",
          "REMAINDERS", len(first), flush=True)
    if first:
        print("FIRST_NEW_FAILURE", json.dumps(first[0]), flush=True)
        return report

    bound_cache, active = {}, set()

    def theta_bound(term):
        if term in bound_cache:
            return bound_cache[term]
        if term in active:
            raise ValueError("A theta reduction cycle requires a separate termination argument")
        head = head_of(term)
        if head is None:
            return 0
        active.add(term)
        multiplier = base.quotient(term, head)
        result = max((bit + theta_bound(base.multiply(multiplier, tail))
                      for bit, source in ((0, literal_tails), (1, correction))
                      for power, tail, value in source.get(head, [])), default=0)
        active.remove(term)
        bound_cache[term] = result
        return result

    selected_by_degree = defaultdict(list)
    try:
        for index in selected:
            bound = max((bit + theta_bound(base.multiply(multiplier, tail))
                         for head, multiplier, sign in pairs[index]
                         for bit, source in ((0, literal_tails), (1, correction))
                         for power, tail, value in source.get(head, [])), default=0)
            for degree in range(2, bound + 1):
                selected_by_degree[degree].append(index)
    except ValueError as error:
        report["higher_order_bound_status"] = str(error)
        return report
    report["maximum_theta_insertions"] = max(selected_by_degree, default=1)
    report["higher_order"] = {}
    for degree, indices in selected_by_degree.items():
        residual = remainders(indices, degree)
        report["higher_order"][degree] = {
            "selected_pairs": len(indices), "remainder_count": len(residual),
            "remainders": residual,
        }
        print("ACTUAL_OPENING_HIGHER_ORDER", degree,
              "SELECTED_PAIRS", len(indices), "REMAINDERS", len(residual), flush=True)
    report["normal_cache_entries"] = normal.cache_info().currsize
    report["theta_bound_entries"] = len(bound_cache)
    return report


if __name__ == "__main__":
    report = {"projection_constraints": endpoint_constraints(),
              "opening_compatibility": opening_compatibility()}
    target = unit / "temp/section-ring/coupled-union-double-locus-image37.json"
    target.write_text(json.dumps(report, indent=2) + "\n")
