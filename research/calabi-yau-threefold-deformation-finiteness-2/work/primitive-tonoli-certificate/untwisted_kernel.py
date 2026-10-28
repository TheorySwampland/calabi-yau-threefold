"""Untwisted pair-deformation linear algebra for the recorded k=9 sample."""

import json
from pathlib import Path

import numpy as np

from negative_kernel import PRIME, QUADRATIC_MONOMIAL, SKEW_PAIR, kernel, rank, skew_linear_operator, unpack_sigma


DEST = Path(__file__).resolve().parent
sample = json.loads((DEST / "negative-kernel-certificate.json").read_text())
tensor = np.asarray(sample["M_coeff"], dtype=np.int64)
sigma = unpack_sigma(sample["sigma_vector_mod_p"])
monomial_index = {pair: i for i, pair in enumerate(QUADRATIC_MONOMIAL)}

n_operator = np.zeros((28 * 3 * 16, 7 * 3 * 16), dtype=np.int64)
for n_variable in range(7):
    for row in range(3):
        for entry in range(16):
            column = (n_variable * 3 + row) * 16 + entry
            for sigma_variable in range(7):
                monomial = monomial_index[tuple(sorted((n_variable, sigma_variable)))]
                for target in range(16):
                    n_operator[(monomial * 3 + row) * 16 + target, column] += sigma[sigma_variable, entry, target]

operator = np.hstack((n_operator, skew_linear_operator(tensor)))
basis, pivots, pivot_rows, free = kernel(operator)
print(f"Untwisted pair operator: {operator.shape}, rank {len(pivots)}, kernel {basis.shape[1]}", flush=True)

gauge = np.zeros((1176, 256 + 9), dtype=np.int64)
for a in range(16):
    for b in range(16):
        column = a * 16 + b
        for variable in range(7):
            n_value = np.zeros((3, 16), dtype=np.int64)
            n_value[:, b] = -tensor[variable, :, a]
            gauge[variable * 48 : (variable + 1) * 48, column] = n_value.reshape(48)
            b_value = np.zeros((16, 16), dtype=np.int64)
            b_value[a, :] += sigma[variable, b, :]
            b_value[:, a] += sigma[variable, :, b]
            gauge[336 + variable * 120 : 336 + (variable + 1) * 120, column] = [b_value[i, j] for i, j in SKEW_PAIR]
for a in range(3):
    for b in range(3):
        column = 256 + a * 3 + b
        for variable in range(7):
            n_value = np.zeros((3, 16), dtype=np.int64)
            n_value[a, :] = tensor[variable, b, :]
            gauge[variable * 48 : (variable + 1) * 48, column] = n_value.reshape(48)

assert np.all(operator @ gauge % PRIME == 0)
gauge_rank = rank(gauge)
print(f"Gauge operator rank: {gauge_rank}/265; pair-kernel quotient dimension: {basis.shape[1] - gauge_rank}", flush=True)

result = {
    "prime": PRIME,
    "pair_operator_shape": operator.shape,
    "pair_operator_rank": len(pivots),
    "pair_kernel_dimension": basis.shape[1],
    "pair_pivot_columns": pivots,
    "pair_pivot_original_rows": pivot_rows,
    "gauge_rank": gauge_rank,
    "pair_quotient_dimension": basis.shape[1] - gauge_rank,
    "scope": "Exact pair-deformation linear algebra; identifying this quotient with H0 of the embedded normal bundle requires a separate cohomology argument."
}
(DEST / "untwisted-kernel-certificate.json").write_text(json.dumps(result, indent=2) + "\n")
