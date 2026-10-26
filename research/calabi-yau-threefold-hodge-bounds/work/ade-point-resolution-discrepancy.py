"""Check the ADE coefficient used in the ambient point-resolution bound.

Run with:
    uv run python research/calabi-yau-threefold-hodge-bounds/work/ade-point-resolution-discrepancy.py

The A and D inequalities have closed-form proofs in the accompanying note.
The finite checks below supplement those proofs and compute the E table exactly.
"""

from fractions import Fraction


def cartan(size, edge):
    matrix = [[2 * int(i == j) for j in range(size)] for i in range(size)]
    for i, j in edge:
        matrix[i][j] = matrix[j][i] = -1
    return matrix


def inverse(matrix):
    size = len(matrix)
    row = [
        [Fraction(value) for value in values]
        + [Fraction(int(i == j)) for j in range(size)]
        for i, values in enumerate(matrix)
    ]
    for i in range(size):
        pivot = next(j for j in range(i, size) if row[j][i])
        row[i], row[pivot] = row[pivot], row[i]
        scale = row[i][i]
        row[i] = [value / scale for value in row[i]]
        for j in range(size):
            if j != i:
                scale = row[j][i]
                row[j] = [x - scale * y for x, y in zip(row[j], row[i])]
    return [values[size:] for values in row]


def fundamental_cycle(matrix):
    size = len(matrix)
    coefficient = [1] * size
    while True:
        product = [
            sum(matrix[i][j] * coefficient[j] for j in range(size))
            for i in range(size)
        ]
        index = next((i for i, value in enumerate(product) if value < 0), None)
        if index is None:
            return coefficient, product
        coefficient[index] += 1


def total_point_cycle(matrix):
    coefficient, product = fundamental_cycle(matrix)
    zero = {i for i, value in enumerate(product) if value == 0}
    total = coefficient[:]
    while zero:
        component = {zero.pop()}
        pending = list(component)
        while pending:
            i = pending.pop()
            for j in list(zero):
                if matrix[i][j] < 0:
                    zero.remove(j)
                    component.add(j)
                    pending.append(j)
        component = sorted(component)
        submatrix = [[matrix[i][j] for j in component] for i in component]
        for i, value in zip(component, total_point_cycle(submatrix)):
            total[i] += value
    return total


def exceptional_cartan(arm_length):
    edge = []
    size = 1
    for length in arm_length:
        previous = 0
        for _ in range(length):
            edge.append((previous, size))
            previous = size
            size += 1
    return cartan(size, edge)


def main():
    for size in range(1, 33):
        matrix = cartan(size, [(i, i + 1) for i in range(size - 1)])
        coefficient = total_point_cycle(matrix)
        expected = [min(i, size + 1 - i) for i in range(1, size + 1)]
        assert coefficient == expected
        diagonal = [Fraction(i * (size + 1 - i), size + 1) for i in range(1, size + 1)]
        assert all(t <= 2 * d for t, d in zip(coefficient, diagonal))

    for size in range(4, 33):
        edge = [(i, i + 1) for i in range(size - 3)]
        edge += [(size - 3, size - 2), (size - 3, size - 1)]
        matrix = cartan(size, edge)
        coefficient = total_point_cycle(matrix)
        expected = [2 * ((i + 1) // 2) for i in range(1, size - 1)]
        expected += [size // 2, size // 2]
        assert coefficient == expected
        diagonal = list(map(Fraction, range(1, size - 1)))
        diagonal += [Fraction(size, 4), Fraction(size, 4)]
        assert all(t <= 2 * d for t, d in zip(coefficient, diagonal))

    for name, arm_length in [
        ("E6", (2, 2, 1)),
        ("E7", (3, 2, 1)),
        ("E8", (4, 2, 1)),
    ]:
        matrix = exceptional_cartan(arm_length)
        coefficient = total_point_cycle(matrix)
        gram = inverse(matrix)
        diagonal = [gram[i][i] for i in range(len(matrix))]
        assert all(t <= 2 * d for t, d in zip(coefficient, diagonal))
        print(name, "T =", coefficient, "inverse diagonal =", list(map(str, diagonal)))

    print("A1..A32, D4..D32, and E6,E7,E8: T_i <= 2 (A^-1)_ii verified.")
    assert Fraction(24, 5) + Fraction(96, 730) < 5
    print("The fixed-component multiplicity bound is at most four for V >= 730.")


if __name__ == "__main__":
    main()
