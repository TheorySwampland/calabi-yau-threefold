"""Exact finite-field certificate on the primary k=9 Tonoli graph family.

The ten fixed columns are coefficients of
  (u,v,w) tensor (u^2,uv,uw,v^2,vw,w^2,0).
The six extra columns are specified integer tensors, generated once from a seed.
No smoothness or full-section-ring deformation conclusion is inferred here.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import random
import time

import numpy as np


DEST = Path(__file__).resolve().parent
PRIME = 32003
SEED = 20261028


def echelon(matrix, prime=PRIME):
    """Return row echelon matrix, pivot columns and original pivot-row labels."""
    mat = np.asarray(matrix, dtype=np.int64).copy() % prime
    rows, cols = mat.shape
    row_labels = list(range(rows))
    pivots = []
    pivot_labels = []
    row = 0
    for col in range(cols):
        candidates = np.flatnonzero(mat[row:, col])
        if candidates.size == 0:
            continue
        chosen = row + int(candidates[0])
        if chosen != row:
            mat[[row, chosen], :] = mat[[chosen, row], :]
            row_labels[row], row_labels[chosen] = row_labels[chosen], row_labels[row]
        inv = pow(int(mat[row, col]), -1, prime)
        mat[row, col:] = mat[row, col:] * inv % prime
        lower = np.flatnonzero(mat[row + 1 :, col]) + row + 1
        for start in range(0, len(lower), 128):
            batch = lower[start : start + 128]
            mat[batch, col:] = (
                mat[batch, col:]
                - mat[batch, col, None] * mat[row, col:][None, :]
            ) % prime
        pivots.append(col)
        pivot_labels.append(row_labels[row])
        row += 1
        if row == rows:
            break
    return mat, pivots, pivot_labels


def kernel(matrix, prime=PRIME):
    echelon_mat, pivots, pivot_labels = echelon(matrix, prime)
    free = [j for j in range(echelon_mat.shape[1]) if j not in pivots]
    basis = np.zeros((echelon_mat.shape[1], len(free)), dtype=np.int64)
    for j, col in enumerate(free):
        basis[col, j] = 1
    for row in reversed(range(len(pivots))):
        col = pivots[row]
        basis[col, :] = -(echelon_mat[row, col + 1 :] @ basis[col + 1 :, :]) % prime
    assert np.all((np.asarray(matrix, dtype=np.int64) @ basis) % prime == 0)
    return basis, pivots, pivot_labels, free


def rank(matrix):
    return len(echelon(matrix)[1])


def graph_tensor():
    quadrics = [(2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
    cubics = [(3, 0, 0), (2, 1, 0), (2, 0, 1), (1, 2, 0), (1, 1, 1),
              (1, 0, 2), (0, 3, 0), (0, 2, 1), (0, 1, 2), (0, 0, 3)]
    tensor = np.zeros((7, 3, 16), dtype=np.int64)
    for row in range(3):
        for variable, quadric in enumerate(quadrics):
            exponent = list(quadric)
            exponent[row] += 1
            column = cubics.index(tuple(exponent))
            tensor[variable, row, column] = 1
    rng = random.Random(SEED)
    for variable in range(7):
        for row in range(3):
            for column in range(10, 16):
                tensor[variable, row, column] = rng.randrange(-5, 6)
    return tensor


QUADRATIC_MONOMIAL = [(i, j) for i in range(7) for j in range(i, 7)]
SKEW_PAIR = [(i, j) for i in range(16) for j in range(i + 1, 16)]


def module_degree_two(tensor):
    matrix = np.zeros((3 * 28, 16 * 7), dtype=np.int64)
    monomial_index = {pair: i for i, pair in enumerate(QUADRATIC_MONOMIAL)}
    for column in range(16):
        for multiplier in range(7):
            for variable in range(7):
                monomial = monomial_index[tuple(sorted((variable, multiplier)))]
                for row in range(3):
                    matrix[28 * row + monomial, 7 * column + multiplier] += tensor[variable, row, column]
    return matrix


def skew_linear_operator(tensor):
    matrix = np.zeros((28 * 3 * 16, 7 * 120), dtype=np.int64)
    monomial_index = {pair: i for i, pair in enumerate(QUADRATIC_MONOMIAL)}
    for sigma_variable in range(7):
        for pair_index, (i, j) in enumerate(SKEW_PAIR):
            column = sigma_variable * 120 + pair_index
            for m_variable in range(7):
                monomial = monomial_index[tuple(sorted((m_variable, sigma_variable)))]
                for row in range(3):
                    matrix[(monomial * 3 + row) * 16 + j, column] += tensor[m_variable, row, i]
                    matrix[(monomial * 3 + row) * 16 + i, column] -= tensor[m_variable, row, j]
    return matrix


def unpack_sigma(vector):
    result = np.zeros((7, 16, 16), dtype=np.int64)
    for variable in range(7):
        for pair_index, (i, j) in enumerate(SKEW_PAIR):
            value = int(vector[variable * 120 + pair_index])
            result[variable, i, j] = value
            result[variable, j, i] = -value
    return result % PRIME


def negative_operator(tensor, sigma):
    matrix = np.zeros((7 * 3 * 16, 3 * 16 + 120), dtype=np.int64)
    for row in range(3):
        for entry in range(16):
            column = row * 16 + entry
            for variable in range(7):
                for target in range(16):
                    matrix[(variable * 3 + row) * 16 + target, column] = sigma[variable, entry, target]
    for pair_index, (i, j) in enumerate(SKEW_PAIR):
        column = 48 + pair_index
        for variable in range(7):
            for row in range(3):
                matrix[(variable * 3 + row) * 16 + j, column] = tensor[variable, row, i]
                matrix[(variable * 3 + row) * 16 + i, column] = -tensor[variable, row, j]
    return matrix


def main():
    started = time.monotonic()
    tensor = graph_tensor()
    tensor_rank = rank(tensor.reshape(21, 16))
    quadratic_rank = rank(module_degree_two(tensor))
    print(f"M tensor rank: {tensor_rank}; degree-two module map rank: {quadratic_rank}/84", flush=True)
    operator = skew_linear_operator(tensor)
    basis, pivots, pivot_rows, free = kernel(operator)
    print(f"Skew-linear section operator: {operator.shape}, rank {len(pivots)}, kernel {basis.shape[1]}", flush=True)
    coefficients = np.arange(1, basis.shape[1] + 1, dtype=np.int64)
    sigma_vector = basis @ coefficients % PRIME
    sigma = unpack_sigma(sigma_vector)
    negative = negative_operator(tensor, sigma)
    negative_basis, negative_pivots, negative_rows, negative_free = kernel(negative)
    translations = np.zeros((168, 7), dtype=np.int64)
    for variable in range(7):
        translations[:48, variable] = tensor[variable].reshape(48)
        translations[48:, variable] = [sigma[variable, i, j] for i, j in SKEW_PAIR]
    assert np.all(negative @ translations % PRIME == 0)
    translation_rank = rank(translations)
    print(f"Negative operator: {negative.shape}, rank {len(negative_pivots)}, kernel {negative_basis.shape[1]}; translations {translation_rank}", flush=True)
    certificate = {
        "source": "Kapustka--Kapustka, arXiv:1310.0774v5, Theorem 1.1, k=9 graph family",
        "prime": PRIME,
        "seed": SEED,
        "M_coeff": tensor.tolist(),
        "M_tensor_rank": tensor_rank,
        "M_degree_two_rank": quadratic_rank,
        "skew_pair": SKEW_PAIR,
        "sigma_kernel_rank": len(pivots),
        "sigma_kernel_free_columns": free,
        "sigma_kernel_pivot_columns": pivots,
        "sigma_kernel_pivot_original_rows": pivot_rows,
        "sigma_kernel_combination": coefficients.tolist(),
        "sigma_vector_mod_p": sigma_vector.tolist(),
        "negative_rank": len(negative_pivots),
        "negative_kernel_dimension": negative_basis.shape[1],
        "negative_pivot_columns": negative_pivots,
        "negative_pivot_original_rows": negative_rows,
        "translation_rank": translation_rank,
        "elapsed_seconds": time.monotonic() - started,
        "scope": "Exact finite-field linear algebra only; smoothness, characteristic-zero lifting, and full section-ring T1 require separate arguments."
    }
    target = DEST / "negative-kernel-certificate.json"
    target.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"Certificate SHA256: {hashlib.sha256(target.read_bytes()).hexdigest()}", flush=True)
    print(f"Elapsed: {certificate['elapsed_seconds']:.2f} seconds", flush=True)


if __name__ == "__main__":
    main()
