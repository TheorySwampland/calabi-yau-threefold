"""New boundary charts for the apex-u scroll fiber.

Evaluate all full equations in two explicit Laurent complete intersections.
The inverse elimination is given in flag-resonant-double-surface.md.
Run with uv run python <path-to-this-file>. Standard library only.
"""

import importlib.util
import json
from collections import defaultdict
from pathlib import Path


spec = importlib.util.spec_from_file_location(
    "boundary", Path(__file__).with_name("flag-resonant-scroll-boundary-calculation.py")
)
boundary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(boundary)
base, scroll = boundary.base, boundary.scroll
zero = (0,) * 6


class Laurent:
    """Integer Laurent polynomials modulo two squarefree products."""

    forbidden = ()

    def __init__(self, terms):
        self.terms = {m: c for m, c in terms.items()
                      if c and not any(m[i] > 0 and m[j] > 0
                                       for i, j in self.forbidden)}

    def __add__(self, other):
        if isinstance(other, int):
            other = Laurent({zero: other})
        out = defaultdict(int, self.terms)
        for m, c in other.terms.items():
            out[m] += c
        return Laurent(out)

    __radd__ = __add__

    def __neg__(self):
        return Laurent({m: -c for m, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, int):
            other = Laurent({zero: other})
        out = defaultdict(int)
        for m, c in self.terms.items():
            for n, d in other.terms.items():
                out[tuple(a + b for a, b in zip(m, n))] += c * d
        return Laurent(out)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if exponent < 0:
            assert len(self.terms) == 1
            m, c = next(iter(self.terms.items()))
            assert c == 1 and all(m[i] == 0 for i in range(2, 6))
            return Laurent({tuple(exponent * a for a in m): 1})
        out = Laurent({zero: 1})
        for _ in range(exponent):
            out *= self
        return out


def variable(index):
    return Laurent({tuple(int(i == index) for i in range(6)): 1})


def test_chart(name):
    # The first two coordinates are units in both charts.
    Laurent.forbidden = ((2, 4), (3, 5))
    A, X, U, P, W, Z = [variable(i) for i in range(6)]
    image = {v: Laurent({}) for v in base.vertices}
    image[boundary.u] = U
    image[boundary.x] = X
    image[scroll.path[0]] = Z
    if name == "a*x":
        image[boundary.a] = A
        image[boundary.p] = P
        image[boundary.y] = (W + A * P) * X**-1
        image[boundary.T] = U * P * X**-1
        image[boundary.v] = U * P**2 * X**-2
        image[boundary.q] = U**2 * P * X**-2
        image[boundary.d] = A * U * P * X**-2
        image[boundary.c] = U**2 * (1 - P**2 * X**-2) * A**-1
        image[boundary.b] = U * P * (1 - P**2 * X**-2) * A**-1
    else:
        assert name == "c*x"
        image[boundary.c] = A
        image[boundary.b] = P
        image[6] = W
        image[boundary.p] = U * P * A**-1
        image[boundary.T] = U**2 * P * A**-1 * X**-1
        image[boundary.q] = U**3 * P * A**-1 * X**-2
        image[boundary.v] = U**3 * P**2 * A**-2 * X**-2
        image[boundary.a] = U**2 * A**-1 - U**4 * P**2 * A**-3 * X**-2
        image[boundary.d] = U**4 * P * A**-2 * X**-2 - U**6 * P**3 * A**-4 * X**-4
        image[boundary.y] = U**3 * P * A**-2 * X**-1 - U**5 * P**3 * A**-4 * X**-3

    def evaluate(monomial):
        out = Laurent({zero: 1})
        for v in monomial:
            out *= image[v]
        return out

    failure = []
    for generator in base.generators:
        remainder = evaluate(generator)
        for coefficient, target in boundary.tail.get(generator, []):
            remainder -= coefficient * evaluate(target)
        if remainder.terms:
            failure.append(base.monomial_name(generator))
    assert not failure, (name, failure)
    return {"chart": name, "equation_count": len(base.generators), "failure": failure}


if __name__ == "__main__":
    print(json.dumps([test_chart("a*x"), test_chart("c*x")], indent=2))
