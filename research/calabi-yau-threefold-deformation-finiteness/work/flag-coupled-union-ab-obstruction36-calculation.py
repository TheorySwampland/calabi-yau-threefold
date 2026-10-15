"""Four exact syzygy functionals for the actual chi family's AB source.

Run: uv run --no-project --with sympy python <path>.
Only the specified coefficient rows are computed, with every quadratic
companion allowed. The accepted family is an input, not recertified here.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "actual_chi", unit / "work/flag-coupled-union-chi-family-calculation.py")
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s, base, mon, z = family.s, family.base, family.mon, family.z
zero = (0, 0, 0, 0, 0)
rho_power = (0, 0, 0, 1, 0)
delta_power = (1, 1, 1, 0, 0)
tails = defaultdict(list)
for head, terms in family.accepted_tails().items():
    tails[head].extend(((*power, 0), term, value)
                       for power, term, value in terms)
for head, terms in family.chi_tails().items():
    tails[head].extend(((*power, 1), term, value)
                       for power, term, value in terms)


def add(out, key, value):
    if value:
        out[key] = out.get(key, Fraction(0)) + value
        if not out[key]:
            del out[key]


def plus(first, second):
    return tuple(a + b for a, b in zip(first, second))


@lru_cache(None)
def selected_coefficient(term, target):
    """Exact parameter polynomial of one standard normal-form coefficient."""
    head = next((head for head in base.generators
                 if base.quotient(term, head) is not None), None)
    if head is None:
        return {zero: Fraction(1)} if term == target else {}
    multiplier = base.quotient(term, head)
    out = {}
    for power, tail, value in tails.get(head, []):
        for extra, coefficient in selected_coefficient(
                base.multiply(multiplier, tail), target).items():
            add(out, plus(power, extra), value * coefficient)
    return out


def check_polynomial_syzygy(syzygy):
    result = {}
    for power, multiplier, head, value in syzygy:
        assert head in base.generators
        add(result, (power, base.multiply(multiplier, head)), value)
        for extra, tail, coefficient in tails.get(head, []):
            add(result, (plus(power, extra), base.multiply(multiplier, tail)),
                -value * coefficient)
    assert not result, result


H, Y, PAC = mon(s.y, s.B), mon(s.y, s.C), mon(s.A, s.C)
Kb, Kv, Kd = (mon(variable, z[0]) for variable in (s.b, s.v, s.d))
F18 = mon(z[0], z[18])
assert not tails[Kb] and not tails[Kv] and not tails[Kd]
syzygies = {
    "attachment": [
        (zero, (s.C,), H, Fraction(1)),
        (zero, (s.B,), Y, Fraction(-1)),
        (rho_power, (z[0],), Y, Fraction(1, 2)),
        (rho_power, (z[0],), PAC, Fraction(1)),
        (rho_power, (s.B,), Kb, Fraction(1)),
        (rho_power, (s.B,), Kv, Fraction(-1)),
    ],
    "proportional_bd": [
        (zero, (s.b,), Kd, Fraction(1)),
        (zero, (s.d,), Kb, Fraction(-1)),
    ],
    "proportional_vd": [
        (zero, (s.v,), Kd, Fraction(1)),
        (zero, (s.d,), Kv, Fraction(-1)),
    ],
    "opposite_scroll": [
        (zero, (z[18],), Kd, Fraction(1)),
        (zero, (s.d,), F18, Fraction(-1)),
    ],
}
for power, term, value in tails[F18]:
    variable = next(variable for variable in term if variable in z[:18])
    head = mon(s.d, variable)
    assert head in base.generators and not tails[head]
    multiplier = base.quotient(term, (variable,))
    syzygies["opposite_scroll"].append((power, multiplier, head, -value))

targets = {
    "attachment": mon(s.A, s.B, s.B),
    "proportional_bd": mon(s.A, s.B, s.d),
    "proportional_vd": mon(s.A, s.B, s.d),
    "opposite_scroll": mon(s.B, z[18], z[18]),
}


def coefficient_row(syzygy, target):
    result = {}
    for power, multiplier, head, value in syzygy:
        for quadratic in base.standard2:
            for extra, coefficient in selected_coefficient(
                    base.multiply(multiplier, quadratic), target).items():
                add(result, (head, quadratic, plus(power, extra)),
                    value * coefficient)
    return result


def encoded(row):
    return [[family.pretty(head), family.pretty(quadratic), power, str(value)]
            for (head, quadratic, power), value in sorted(row.items())]


def main():
    rows = {}
    for name, syzygy in syzygies.items():
        check_polynomial_syzygy(syzygy)
        row = coefficient_row(syzygy, targets[name])
        rows[name] = row
        print("EXACT_ROW", name, json.dumps(encoded(row)), flush=True)

    AB, Bz18 = mon(s.A, s.B), mon(s.B, z[18])
    expected = {
        "attachment": {
            (Y, AB, zero): Fraction(-1),
            (Kb, AB, rho_power): Fraction(1),
            (Kv, AB, rho_power): Fraction(-1),
        },
        "proportional_bd": {(Kb, AB, zero): Fraction(-1)},
        "proportional_vd": {
            (Kd, Bz18, delta_power): Fraction(1),
            (Kv, AB, zero): Fraction(-1),
        },
        "opposite_scroll": {(Kd, Bz18, zero): Fraction(1)},
    }
    assert rows == expected
    combined = {}
    for name, factor, value in (
            ("attachment", zero, 1),
            ("proportional_bd", rho_power, 1),
            ("proportional_vd", rho_power, -1),
            ("opposite_scroll", plus(rho_power, delta_power), 1)):
        for (head, quadratic, power), coefficient in rows[name].items():
            add(combined, (head, quadratic, plus(power, factor)), value * coefficient)
    assert combined == {(Y, AB, zero): Fraction(-1)}
    report = {
        "scope": "Four actual global syzygies; every quadratic companion; unspecialized parameters.",
        "base": "Q[r,s,t,rho,chi]",
        "quadratic_companions_per_head": len(base.standard2),
        "polynomial_syzygies_checked": len(syzygies),
        "opposite_scroll_syzygy_terms": len(syzygies["opposite_scroll"]),
        "rows": {name: encoded(row) for name, row in rows.items()},
        "combined_row": encoded(combined),
        "recursive_coefficient_entries": selected_coefficient.cache_info().currsize,
        "conclusion": "For every full degree-zero global tangent h, [h(yC)]_(AB)=0.",
    }
    target = unit / "temp/section-ring/coupled-union-ab-obstruction36.json"
    target.write_text(json.dumps(report, indent=2) + "\n")
    print("AB_GLOBAL_OBSTRUCTION", json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
