"""New Batch 33 trace and residue certificate; no earlier certificate is run."""

from itertools import product

import sympy as sp


a, b, c, x, y, z = sp.symbols("a b c x y z")
omega = sp.Matrix(
    [
        [0, a, -c, x],
        [-a, 0, b, y],
        [c, -b, 0, z],
        [-x, -y, -z, 0],
    ]
)
identity = sp.eye(4)
transvection = []
for index in range(4):
    vector = identity[:, index]
    transvection.append(identity + vector * vector.T * omega)

triple = transvection[0] * transvection[1] * transvection[2]
total = triple * transvection[3]
markov = a * a + b * b + c * c - a * b * c
last_term = x * x + y * y + z * z + a * x * y + (a * b - c) * x * z + b * y * z
pfaffian = a * z + c * y + b * x

assert sp.expand(sp.trace(triple) - (4 - markov)) == 0
assert sp.expand(sp.trace(total) - (4 - markov - last_term)) == 0
assert sp.factor((total - identity).det() - pfaffian**2) == 0

markov_mod_three = [
    values
    for values in product(range(3), repeat=3)
    if (values[0] ** 2 + values[1] ** 2 + values[2] ** 2 - values[0] * values[1] * values[2]) % 3 == 0
]
assert markov_mod_three == [(0, 0, 0)]

parity_cases = []
for aa, bb, cc, xx, yy, zz in product(range(2), repeat=6):
    if (aa + bb + cc - aa * bb * cc) % 2:
        continue
    if (aa * zz + cc * yy + bb * xx) % 2 != 1:
        continue
    residue = xx + yy + zz + aa * xx * yy + (aa * bb + cc) * xx * zz + bb * yy * zz
    assert residue % 2 == 1
    parity_cases.append((aa, bb, cc, xx, yy, zz))

assert len(parity_cases) == 16
print("New trace identities, Markov mod 3, and all 16 relevant parity cases pass.")
