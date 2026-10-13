# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Compare the integral cubic and c2 of all (4,31) three-block successors.

Run with ``uv run work/schoen-three-block-invariant.py`` from the unit.
All arithmetic and finite-field enumeration are exact.

For three smoothable blocks one has a_i,b_i >= 2, sum(a)=sum(b)=9,
and sum(a_i*b_i)=27. Ordered tuples encode the i<j cross-flop phase.
The integral basis is (H_A,H_B,T_1,T_2), setting t_3=0.

The comparison uses the cubic tensor content, the c2 content, and
N_5 = #{v in F_5^4 : (c2/gcd(c2))(v)=0 and v^3=0}.
An integral isomorphism of the cubic/c2 pairs preserves all three.
The geometric formulas and the integral basis justification are recorded in
schoen-three-block-flag-host.md and its subsequent comparison note.
"""

from itertools import product
from math import factorial, gcd

import sympy as sp


X, Y, T, U = sp.symbols("x y t u")
VARIABLE = (X, Y, T, U)
R, S, Z = sp.symbols("r s z")
KERNEL_VARIABLE = (R, S, Z)
PRIME = 5


def cubic_tensor_content(cubic):
    """Recover integral symmetric tensor entries from monomial coefficients."""
    entry = []
    for exponent, coefficient in sp.Poly(cubic, *VARIABLE).terms():
        multiplicity = factorial(3)
        for power in exponent:
            multiplicity //= factorial(power)
        assert int(coefficient) % multiplicity == 0
        entry.append(int(coefficient) // multiplicity)
    return gcd(*entry)


def primitive_covector(c2):
    content = gcd(*c2)
    return tuple(value // content for value in c2)


def polynomial_terms(polynomial, variable):
    return [
        (exponent, int(coefficient))
        for exponent, coefficient in sp.Poly(polynomial, *variable).terms()
    ]


def evaluate_modulo(term, point, prime):
    value = 0
    for exponent, coefficient in term:
        monomial = coefficient
        for coordinate, power in zip(point, exponent):
            monomial *= pow(coordinate, power, prime)
        value += monomial
    return value % prime


def kernel_histogram(cubic, c2, prime):
    """Histogram of the cubic on the three-dimensional kernel over F_prime."""
    covector = tuple(value % prime for value in primitive_covector(c2))
    pivot = next(index for index, value in enumerate(covector) if value)
    free = [index for index in range(4) if index != pivot]
    inverse = pow(covector[pivot], -1, prime)
    term = polynomial_terms(cubic, VARIABLE)
    histogram = [0] * prime
    for coordinate in product(range(prime), repeat=3):
        point = [0] * 4
        for index, value in zip(free, coordinate):
            point[index] = value
        point[pivot] = (
            -sum(covector[index] * point[index] for index in free) * inverse
        ) % prime
        histogram[evaluate_modulo(term, point, prime)] += 1
    assert sum(histogram) == prime**3
    return tuple(histogram)


def host_pair():
    """Compute intersections directly in the ambient projective product."""
    h, v, eta, u = sp.symbols("H V eta U")
    ambient = (h, v, eta, u)
    equation = (v + eta, u + h + v, u + eta + v, eta + 2 * h)
    fundamental = sp.prod(equation)

    def integrate(polynomial):
        return sp.Poly(sp.expand(polynomial * fundamental), *ambient).coeff_monomial(
            h**2 * v**2 * eta**2 * u
        )

    divisor = X * h + Y * v + T * eta + U * u
    cubic = sp.expand(integrate(divisor**3))
    # The first Chern classes cancel because sum(equation)=-K_ambient.
    ambient_c2 = (
        3 * h**2 + 3 * v**2 + 3 * eta**2
        + 9 * h * v + 9 * h * eta + 9 * v * eta
        + 6 * u * (h + v + eta)
    )
    normal_c2 = sum(
        equation[i] * equation[j] for i in range(4) for j in range(i + 1, 4)
    )
    c2 = tuple(int(integrate((ambient_c2 - normal_c2) * d)) for d in ambient)
    assert c2 == (36, 36, 36, 24)
    return cubic, c2


def block_pair(a, b):
    t = (T, U, 0)
    square_a = X**2 - sum(a[i] * t[i] ** 2 for i in range(3))
    square_b = Y**2 - sum(b[i] * t[i] ** 2 for i in range(3))
    degree_a = 3 * X - sum(a[i] * t[i] for i in range(3))
    degree_b = 3 * Y + sum(b[i] * t[i] for i in range(3))
    correction = sum(
        a[i] * b[j] * (t[i] - t[j]) ** 3
        for i in range(3) for j in range(i + 1, 3)
    )
    cubic = sp.expand(3 * (square_a * degree_b + degree_a * square_b) - correction)
    c2 = (36, 36) + tuple(
        12 * (b[k] - a[k])
        + 2 * (
            sum(a[k] * b[j] for j in range(k + 1, 3))
            - sum(a[i] * b[k] for i in range(k))
        )
        for k in range(2)
    )
    return cubic, c2


def print_kernel(label, cubic, c2, basis, complement):
    """Print an exact saturated-kernel cubic and a small count certificate."""
    matrix = sp.Matrix.hstack(sp.Matrix(complement), sp.Matrix(basis))
    covector = sp.Matrix([primitive_covector(c2)])
    assert abs(matrix.det()) == 1
    assert covector * matrix == sp.Matrix([[1, 0, 0, 0]])
    substitution = dict(zip(VARIABLE, sp.Matrix(basis) * sp.Matrix(KERNEL_VARIABLE)))
    restricted = sp.expand(cubic.subs(substitution, simultaneous=True))
    # Q=C|ker(lambda)/3 has integral polynomial coefficients here. Since 3
    # is invertible modulo 5, C and Q have exactly the same modular zeros.
    quotient = sp.Poly(restricted / 3, *KERNEL_VARIABLE)
    assert all(coefficient.is_Integer for coefficient in quotient.coeffs())
    quotient = quotient.as_expr()
    term = polynomial_terms(quotient, KERNEL_VARIABLE)
    slice_count = tuple(
        sum(
            evaluate_modulo(term, (r, s, z), PRIME) == 0
            for r, s in product(range(PRIME), repeat=2)
        )
        for z in range(PRIME)
    )
    histogram = kernel_histogram(cubic, c2, PRIME)
    assert sum(slice_count) == histogram[0]
    print(f"\n{label}")
    print(f"  C = {cubic}")
    print(f"  c2 = {c2}; primitive lambda = {primitive_covector(c2)}")
    print(f"  kernel basis columns = {sp.Matrix(basis).tolist()}")
    print(f"  complement q = {complement}; det[q|K] = {matrix.det()}")
    print(f"  Q(r,s,z) = C|K/3 = {quotient}")
    print(f"  Q mod 5 = {sp.Poly(quotient, *KERNEL_VARIABLE, modulus=5).as_expr()}")
    print(f"  zeros with z=0,1,2,3,4: {slice_count}")
    print(f"  histogram for C mod 5, values 0,1,2,3,4: {histogram}")
    print(f"  projective zero count: {(histogram[0] - 1) // (PRIME - 1)}")


def main():
    host_cubic, host_c2 = host_pair()
    host_content = cubic_tensor_content(host_cubic)
    host_c2_content = gcd(*host_c2)
    host_count = kernel_histogram(host_cubic, host_c2, PRIME)[0]
    print("Host CICY 6013:")
    print(f"  tensor content={host_content}, c2 content={host_c2_content}, N5={host_count}")
    print("\nAll ordered block candidates (t3=0; i<j cross-flop orientation):")
    print(" a          b          c2                    tensor  c2gcd  N5   content match")
    triples = [
        a for a in product(range(2, 6), repeat=3) if sum(a) == 9
    ]
    candidate = [
        (a, b) for a in triples for b in triples
        if sum(a[i] * b[i] for i in range(3)) == 27
    ]
    survivor = []
    for a, b in candidate:
        cubic, c2 = block_pair(a, b)
        content = cubic_tensor_content(cubic)
        c2_content = gcd(*c2)
        zero_count = kernel_histogram(cubic, c2, PRIME)[0]
        matches = (content, c2_content) == (host_content, host_c2_content)
        if matches:
            survivor.append((a, b))
        print(
            f" {str(a):10} {str(b):10} {str(c2):22}"
            f" {content:6} {c2_content:6} {zero_count:4}   {matches}"
        )
    assert len(candidate) == 31
    assert survivor == [((2, 2, 5), (3, 3, 3)), ((3, 3, 3), (5, 2, 2))]
    print(f"\nOrdered case count: {len(candidate)}")
    print(f"Content survivors: {survivor}")

    host_basis = [[-1, -1, 2], [1, 0, 0], [0, 1, 0], [0, 0, -3]]
    print_kernel("Host", host_cubic, host_c2, host_basis, (1, 0, 0, -1))

    a, b = survivor[0]
    cubic, c2 = block_pair(a, b)
    basis = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [-3, -3, -3]]
    print_kernel(f"Candidate {a}, {b}", cubic, c2, basis, (0, 0, 0, 1))

    a, b = survivor[1]
    cubic, c2 = block_pair(a, b)
    basis = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [3, 3, 4]]
    print_kernel(f"Candidate {a}, {b}", cubic, c2, basis, (0, 0, 0, -1))

    assert host_count == 49
    assert all(kernel_histogram(*block_pair(a, b), PRIME)[0] == 25 for a, b in survivor)
    print("\nConclusion: all 31 ordered candidates are distinguished from the host.")
    print("This compares cubic/c2 pairs; it does not rule out a subsequent flop.")


if __name__ == "__main__":
    main()
