"""Exact Lie-algebra certificates for the determinant and Schoen examples.

Run with: uv run --with sympy python quotient-solvable.py
"""

import sympy as sp


def stabilizer_lie_basis(polynomial, chern_row, coordinates):
    """Solve dF(Ax)=0 and cA=0 over the rationals."""
    rank = len(coordinates)
    entries = sp.symbols(f"a:{rank * rank}")
    matrix = sp.Matrix(rank, rank, entries)
    gradient = sp.Matrix([sp.diff(polynomial, x) for x in coordinates])
    derivative = (gradient.T * matrix * coordinates)[0]
    equations = sp.Poly(derivative, *coordinates).coeffs()
    equations += list(chern_row * matrix)
    coefficient_matrix, _ = sp.linear_eq_to_matrix(equations, entries)
    return [
        sp.Matrix(rank, rank, vector)
        for vector in coefficient_matrix.nullspace()
    ]


def derived_dimensions(basis):
    """Return dimensions until zero or a nonzero derived algebra stabilizes."""
    dimensions = [len(basis)]
    if not basis:
        return dimensions
    rank = basis[0].rows
    while basis:
        columns = [
            (left * right - right * left).reshape(rank * rank, 1)
            for index, left in enumerate(basis)
            for right in basis[index + 1 :]
        ]
        basis = (
            [
                sp.Matrix(rank, rank, vector)
                for vector in sp.Matrix.hstack(*columns).columnspace()
            ]
            if columns
            else []
        )
        dimensions.append(len(basis))
        if dimensions[-1] == dimensions[-2]:
            break
    return dimensions


def main():
    x, y, z, u, v, w = sp.symbols("x y z u v w")
    coordinates = sp.Matrix([x, y, z, u, v, w])
    cubic = 6 * (x * y * z + 2 * u * v * w - x * w**2 - y * v**2 - z * u**2)
    chern = sp.Matrix([[12, 12, 0, 0, 0, 0]])
    basis = stabilizer_lie_basis(cubic, chern, coordinates)
    dimensions = derived_dimensions(basis)
    assert dimensions == [3, 2, 0]
    print("Lie dimension:", len(basis))
    print("Derived dimensions:", dimensions)
    for index, matrix in enumerate(basis):
        print(f"Basis {index}:", matrix)
    identity = {x: 1, y: 1, z: 1, u: 0, v: 0, w: 0}
    eigenvalues = sp.hessian(cubic, coordinates).subs(identity).eigenvals()
    assert eigenvalues == {12: 1, -6: 2, -12: 3}
    print("Hessian eigenvalues at identity:", eigenvalues)

    # A real linear change makes the two positive E8 forms sums of squares.
    # This computes the stabilizer dimension, without replacing the actual
    # Schoen integral lattice by the coordinate lattice used here.
    a, b, base = sp.symbols("a b base")
    first = sp.symbols("first:8")
    second = sp.symbols("second:8")
    schoen_coordinates = sp.Matrix([a, b, base, *first, *second])
    schoen_cubic = 3 * (
        a * b * base
        - b * sum(value**2 for value in first)
        - a * sum(value**2 for value in second)
    )
    schoen_basis = stabilizer_lie_basis(
        schoen_cubic, sp.Matrix([[12, 12] + [0] * 17]), schoen_coordinates
    )
    assert len(schoen_basis) == 72
    print("Schoen real-normal-form Lie dimension:", len(schoen_basis))


if __name__ == "__main__":
    main()
