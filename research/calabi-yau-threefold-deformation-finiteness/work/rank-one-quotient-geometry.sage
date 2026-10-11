"""Exact geometry for the (32, 2) free quotient of four diagonal quadrics.

Run with:
    sage research/calabi-yau-threefold-deformation-finiteness/work/rank-one-quotient-geometry.sage

Coordinates are x0,...,x7. The generators are CICY 7861, symmetry 22,
from the Constantin--Gray--Lukas dataset, originating in Braun's free
quotient classification:
https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/CicyQuotients/cicyquotients.m
https://arxiv.org/abs/1003.3235

The chosen parameters are (1, 2, 3, 5). Every calculation is exact.
"""

from itertools import combinations
from sage.all import *


def coefficient_matrix(forms, variables):
    """Rows give the coefficients of linear coordinate substitutions."""
    return matrix(QQ, [[f.monomial_coefficient(x) for x in variables]
                       for f in forms])


def maximal_minor_count(M):
    """Assert that every maximal minor is nonzero; return their count."""
    count = 0
    for columns in combinations(range(M.ncols()), M.nrows()):
        assert M.matrix_from_columns(columns).det() != 0, columns
        count += 1
    return count


def main():
    R = PolynomialRing(QQ, 'x', 8)
    x = R.gens()
    images_A = (-x[1], x[0], -x[3], x[2], x[5], x[4], x[7], x[6])
    images_B = (x[2], -x[3], x[0], x[1], x[6], -x[7], x[4], x[5])
    A = coefficient_matrix(images_A, x)
    B = coefficient_matrix(images_B, x)
    group = MatrixGroup([A, B])
    assert group.order() == 64
    group_id = tuple(ZZ(n) for n in group.gap().IdGroup())
    assert group_id == (64, 23)
    scalars = [g for g in group if g.matrix().is_scalar()]
    scalar_values = sorted(g.matrix()[0, 0] for g in scalars)
    assert scalar_values == [-1, 1]
    scalar_subgroup = group.subgroup(scalars)
    quotient = group.gap().FactorGroup(scalar_subgroup.gap())
    quotient_id = tuple(ZZ(n) for n in quotient.IdGroup())
    assert quotient_id == (32, 2)
    print('GL group: order 64, GAP (64, 23); scalar kernel: {-I, I}; quotient: GAP (32, 2).', flush=True)

    H = matrix(QQ, [[1, 1, 1, 1],
                    [1, -1, -1, 1],
                    [1, 1, -1, -1],
                    [1, -1, 1, -1]])
    C = H.augment(diagonal_matrix(QQ, [1, 2, 3, 5]) * H)
    quadrics = list(C * vector([v*v for v in x]))
    rho_A = diagonal_matrix(QQ, [1, -1, 1, -1])
    rho_B = diagonal_matrix(QQ, [1, -1, -1, 1])
    for images, generator, rho in [(images_A, A, rho_A),
                                    (images_B, B, rho_B)]:
        assert vector([q(*images) for q in quadrics]) == rho * vector(quadrics)
        # For the complete-intersection residue, the multiplier is
        # det(generator)/det(rho). Equality also fixes its inverse.
        assert generator.det() == rho.det() == 1
    section = sum(x[k]*x[k] for k in range(4, 8))
    assert section(*images_A) == section
    assert section(*images_B) == section
    print('Quadric semi-invariance and section invariance: exact; both residue multipliers: 1.', flush=True)

    # For a diagonal complete intersection, nonzero maximal coefficient
    # minors force the Jacobian to have full rank at every projective point.
    count_Y = maximal_minor_count(C)
    D = C.stack(matrix(QQ, [[0, 0, 0, 0, 1, 1, 1, 1]]))
    count_S = maximal_minor_count(D)
    assert count_Y == 70 and count_S == 56
    print('Smooth Y: all 70 maximal 4 x 4 minors nonzero.', flush=True)
    print('Smooth section S: all 56 maximal 5 x 5 minors nonzero.', flush=True)

    # Projective fixed points are precisely the projectivized eigenspaces.
    # Representatives are taken modulo the scalar subgroup {I, -I}.
    representatives = []
    seen = set()
    for g in group:
        M = g.matrix()
        key = tuple(M.list())
        if not M.is_scalar() and key not in seen:
            representatives.append(M)
            seen.add(key)
            seen.add(tuple((-M).list()))
    assert len(representatives) == 31
    F = CyclotomicField(8)
    eigenspace_count = 0
    for index, M in enumerate(representatives):
        spaces = M.change_ring(F).eigenspaces_right()
        assert sum(space.dimension() for eigenvalue, space in spaces) == 8, index
        for eigenvalue, space in spaces:
            T = PolynomialRing(F, 'y', space.dimension())
            y = T.gens()
            coordinates = list(space.basis_matrix().transpose() * vector(y))
            restrictions = [q(*coordinates) for q in quadrics]
            ideal = T.ideal(restrictions)
            # This homogeneous ideal contains only the affine origin over
            # the algebraic closure exactly when its dimension is zero.
            assert ideal.dimension() == 0, (index, eigenvalue, space.dimension())
            eigenspace_count += 1
    assert eigenspace_count == 110
    print('Free action: all 110 eigenspaces of 31 nonidentity projective elements avoid Y.', flush=True)
    print('PASS: the fixed parameter quotient and its invariant section are smooth; O_Y(2) descends and the holomorphic three-form is invariant.', flush=True)


if __name__ == '__main__':
    main()
