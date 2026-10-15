"""One exact path-syzygy coefficient at the actual five-parameter family.

Run with uv run --no-project --with sympy python <path>.
The accepted family is an input. No critical-pair or tangent system is rerun.
"""

import importlib.util
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import sympy as sp

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "chi_family", unit / "work/flag-coupled-union-chi-family-calculation.py")
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s, base, mon, z = family.s, family.base, family.mon, family.z
zero = (0, 0, 0, 0, 0)
tails = defaultdict(list)
for head, terms in family.accepted_tails().items():
    tails[head].extend(((*power, 0), term, value)
                       for power, term, value in terms)
for head, terms in family.chi_tails().items():
    tails[head].extend(((*power, 1), term, value)
                       for power, term, value in terms)
target = mon(s.E, z[18], z[18])


def check_retained_quadrics():
    rho_power = (0, 0, 0, 1, 0)
    expected = {
        mon(s.y, s.B): {
            (rho_power, mon(s.A, z[0])): Fraction(1),
            (rho_power, mon(s.x, z[0])): Fraction(-1),
            (rho_power, mon(s.y, z[0])): Fraction(1, 2),
        },
        mon(s.y, s.C): {},
        mon(s.y, s.E): {},
        mon(s.B, s.E): {(zero, mon(s.C, s.C)): Fraction(1)},
        mon(s.b, z[0]): {},
        mon(s.v, z[0]): {},
        mon(s.A, s.C): {
            (zero, mon(s.x, s.C)): Fraction(1),
            (zero, mon(s.b, s.B)): Fraction(1),
            (zero, mon(s.v, s.B)): Fraction(-1),
        },
        mon(s.A, s.E): {
            (zero, mon(s.x, s.E)): Fraction(1),
            (zero, mon(s.b, s.C)): Fraction(1),
            (zero, mon(s.v, s.C)): Fraction(-1),
        },
    }
    for head, required in expected.items():
        actual = defaultdict(Fraction)
        for power, tail, value in tails.get(head, []):
            actual[power, tail] += value
        assert head in base.generators
        assert {key: value for key, value in actual.items() if value} == required
    print("ACTUAL_QUADRICS_CHECKED", len(expected), flush=True)


@lru_cache(None)
def selected_coefficient(term):
    """Exact polynomial coefficient of E*z18^2, retaining all parameters."""
    head = next((g for g in base.generators
                 if base.quotient(term, g) is not None), None)
    if head is None:
        return {zero: Fraction(1)} if term == target else {}
    multiplier = base.quotient(term, head)
    out = defaultdict(Fraction)
    for power, tail, value in tails.get(head, []):
        for extra, coefficient in selected_coefficient(
                base.multiply(multiplier, tail)).items():
            out[tuple(a + b for a, b in zip(power, extra))] += value * coefficient
    return {power: value for power, value in out.items() if value}


def coefficient_rows():
    rows = {}
    for label, variable in (("y", s.y), ("C", s.C),
                            ("z0", z[0]), ("E", s.E)):
        row = {term: selected_coefficient(base.multiply((variable,), term))
               for term in base.standard2}
        row = {term: value for term, value in row.items() if value}
        rows[label] = row
        print("COEFFICIENT_ROW", label,
              [(family.pretty(term), [(power, str(value))
                                     for power, value in polynomial.items()])
               for term, polynomial in row.items()], flush=True)
    assert rows["y"] == rows["C"] == rows["z0"] == {}
    assert rows["E"] == {mon(z[18], z[18]): {zero: Fraction(1)}}
    print("FULL_QUADRATIC_COMPANIONS", len(base.standard2),
          "MULTIPLIERS", len(rows),
          "RECURSIVE_MONOMIALS", selected_coefficient.cache_info().currsize,
          flush=True)


def polynomial_identities():
    b, v, d, L, B, C, E, y, z0, rho = sp.symbols(
        "b v d L B C E y z0 rho")
    ell = b - v
    H, J, Y = y * B - rho * L * z0, y * E, y * C
    F, G, Q = L * C - ell * B, L * E - ell * C, B * E - C**2
    K, Kv = b * z0, v * z0
    assert sp.expand(b * ell**2 * H - b * L**2 * J
                     + b * y * ell * F + b * y * L * G
                     + rho * ell**2 * L * K) == 0
    assert sp.expand(y * Q - E * H + C * Y - rho * z0 * G
                     - rho * C * (K - Kv)) == 0

    alpha, beta, q, tau, delta = sp.symbols("alpha beta q tau delta")
    chart = {
        b: alpha**2 * q,
        v: alpha * (alpha - beta) * q,
        d: beta * (alpha - beta) * q,
        L: alpha * (beta - alpha) * tau,
    }
    endpoint = delta * beta * (beta - alpha) * tau
    h0, q0 = endpoint / delta, (ell - d).subs(chart)
    assert sp.expand(ell.subs(chart) * h0 - chart[L] * q0) == 0
    for hH, hJ in ((chart[L]**2, ell.subs(chart)**2),
                  (chart[L] * h0, ell.subs(chart) * q0),
                  (h0**2, q0**2)):
        assert sp.expand(ell.subs(chart)**2 * hH - chart[L]**2 * hJ) == 0
    print("EXACT_POLYNOMIAL_IDENTITIES", 6, flush=True)


if __name__ == "__main__":
    check_retained_quadrics()
    polynomial_identities()
    coefficient_rows()
