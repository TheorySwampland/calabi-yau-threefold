"""Determinant witnesses and compatibility for the two recorded linear systems."""

import hashlib
import json
from pathlib import Path

import numpy as np

from negative_kernel import (
    PRIME, QUADRATIC_MONOMIAL, SKEW_PAIR, echelon,
    module_degree_two, negative_operator, skew_linear_operator, unpack_sigma,
)


DEST = Path(__file__).resolve().parent
negative_data = json.loads((DEST / "negative-kernel-certificate.json").read_text())
untwisted_data = json.loads((DEST / "untwisted-kernel-certificate.json").read_text())
tensor = np.asarray(negative_data["M_coeff"], dtype=np.int64)
sigma = unpack_sigma(negative_data["sigma_vector_mod_p"])


def determinant_mod_prime(matrix):
    mat = np.asarray(matrix, dtype=np.int64).copy() % PRIME
    assert mat.shape[0] == mat.shape[1]
    det = 1
    for col in range(mat.shape[0]):
        candidates = np.flatnonzero(mat[col:, col])
        if candidates.size == 0:
            return 0
        chosen = col + int(candidates[0])
        if chosen != col:
            mat[[col, chosen]] = mat[[chosen, col]]
            det = -det
        pivot = int(mat[col, col])
        det = det * pivot % PRIME
        mat[col, col:] = mat[col, col:] * pow(pivot, -1, PRIME) % PRIME
        lower = np.flatnonzero(mat[col + 1 :, col]) + col + 1
        for start in range(0, len(lower), 128):
            batch = lower[start : start + 128]
            mat[batch, col:] = (mat[batch, col:] - mat[batch, col, None] * mat[col, col:]) % PRIME
    return det % PRIME


def witness(matrix, columns=None, rows=None):
    if columns is None:
        _, columns, rows = echelon(matrix)
    minor = matrix[np.ix_(rows, columns)]
    det = determinant_mod_prime(minor)
    assert det != 0
    return {"rank_lower_bound": len(columns), "rows": rows, "columns": columns, "determinant_mod_prime": det}


monomial_index = {pair: i for i, pair in enumerate(QUADRATIC_MONOMIAL)}
n_operator = np.zeros((1344, 336), dtype=np.int64)
for n_variable in range(7):
    for row in range(3):
        for entry in range(16):
            column = (n_variable * 3 + row) * 16 + entry
            for sigma_variable in range(7):
                monomial = monomial_index[tuple(sorted((n_variable, sigma_variable)))]
                n_operator[(monomial * 3 + row) * 16 : (monomial * 3 + row + 1) * 16, column] += sigma[sigma_variable, entry, :]
skew_operator = skew_linear_operator(tensor)
pair_operator = np.hstack((n_operator, skew_operator))
negative = negative_operator(tensor, sigma)

gauge = np.zeros((1176, 265), dtype=np.int64)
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

translations = np.zeros((168, 7), dtype=np.int64)
for variable in range(7):
    translations[:48, variable] = tensor[variable].reshape(48)
    translations[48:, variable] = [sigma[variable, i, j] for i, j in SKEW_PAIR]

cubics = [(i, j, k) for i in range(7) for j in range(i, 7) for k in range(j, 7)]
cubic_index = {monomial: i for i, monomial in enumerate(cubics)}
row_pair = [(i, j) for i in range(3) for j in range(i, 3)]
row_pair_index = {pair: i for i, pair in enumerate(row_pair)}
next_differential = np.zeros((6 * 84, 48 * 28), dtype=np.int64)
for monomial_index_value, monomial in enumerate(QUADRATIC_MONOMIAL):
    for row in range(3):
        for target in range(16):
            column = (monomial_index_value * 3 + row) * 16 + target
            for variable in range(7):
                cube = cubic_index[tuple(sorted((*monomial, variable)))]
                for other in range(3):
                    pair = row_pair_index[tuple(sorted((row, other)))]
                    next_differential[pair * 84 + cube, column] += tensor[variable, other, target]

assert np.all(pair_operator @ gauge % PRIME == 0)
assert np.all(negative @ translations % PRIME == 0)
assert np.all(next_differential @ pair_operator % PRIME == 0)

certificate = {
    "prime": PRIME,
    "input_negative_certificate_sha256": hashlib.sha256((DEST / "negative-kernel-certificate.json").read_bytes()).hexdigest(),
    "tensor": witness(tensor.reshape(21, 16)),
    "degree_two_module": witness(module_degree_two(tensor)),
    "skew_section": witness(skew_operator, negative_data["sigma_kernel_pivot_columns"], negative_data["sigma_kernel_pivot_original_rows"]),
    "negative": witness(negative, negative_data["negative_pivot_columns"], negative_data["negative_pivot_original_rows"]),
    "translation": witness(translations),
    "untwisted": witness(pair_operator, untwisted_data["pair_pivot_columns"], untwisted_data["pair_pivot_original_rows"]),
    "gauge": witness(gauge),
    "next_differential": witness(next_differential),
    "checked_identities": ["L_negative * translation = 0", "L_untwisted * gauge = 0", "d_next * L_untwisted = 0"],
    "rational_lift": {
        "fixed_M": "Use the integer tensor M_coeff in negative-kernel-certificate.json.",
        "section_free_coordinates": "Use sigma_kernel_free_columns, with values sigma_kernel_combination = (1,...,9).",
        "section_pivot_coordinates": "Let K be the integer skew-section matrix, I=sigma_kernel_pivot_original_rows and J=sigma_kernel_pivot_columns. Set sigma_J = - inverse(K[I,J]) * K[I,F] * (1,...,9)^t over Q.",
        "rank_upper_bound_input": "Kapustka--Kapustka Theorem1.1 and Example3.6 give generic section-kernel dimension9 on the irreducible fixed-Veronese graph family. Thus all 832-minors of its universal integer K vanish identically."
    },
    "scope": "Minor certificates give exact ranks and an explicit rational lift formula; the chosen numerical Pfaffian fiber is not claimed smooth. Actual smooth members are obtained by intersection of nonempty opens in the primary irreducible graph family."
}
(DEST / "exact-minor-certificate.json").write_text(json.dumps(certificate, indent=2) + "\n")
for name in ("tensor", "degree_two_module", "skew_section", "negative", "translation", "untwisted", "gauge", "next_differential"):
    data = certificate[name]
    print(f"{name}: {data['rank_lower_bound']} x {data['rank_lower_bound']} minor determinant = {data['determinant_mod_prime']} mod {PRIME}", flush=True)
