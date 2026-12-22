# Rank-two wall provenance

Date: 2026-10-28. Scope: targeted retrieval for the proposed type-III supporting-volume bound from a fixed integral binary cubic. This is not a proof audit. The two earlier provenance maps remain frozen. The input authority and predecessor evidence status are unchanged.

## Retrieval result

No exact predecessor was located for the following current mechanism: choose a primitive nef-big supporting class \(P\), exceptional prime \(E\), and lattice determinant \(\delta=|\det(P,E)|\in\{1,2\}\); use \(P^2E=0\) to remove the \(x^2y\) term; deduce

\[
P^3\mid\delta^6\operatorname{Disc}(F)
\]

when the discriminant is nonzero; and handle the repeated-factor case through \(F=a u^2v\), orthogonality and bounded determinant. In particular, the targeted search did not find the stated \(64|\operatorname{Disc}(F)|\) bound or the finite-supporting-ray argument in the zero-discriminant case.

These are descriptions of the live proposed deduction, not a certification here of its geometric hypotheses or arithmetic proof.

The live lead subsequently sharpened the arithmetic formulation to \(\mathfrak d(F)=\operatorname{Disc}(F)/27\), with \(P^3\mid\delta^6\mathfrak d(F)\) and \(P^3\le64|\mathfrak d(F)|\). In the repeated-factor case the reported explicit bound is \((32/27)|a\det(u,v)^3|\). No exact earlier match was located for these sharper formulations either.

## Retained generic-conic input

The pinned cache [type-iii-conductor.md][conductor], “The generic conic and the Stein base,” proves a directly relevant input for an actual primitive projective crepant divisor-to-curve contraction from a smooth projective \(K\)-trivial threefold. With reduced integral image curve \(C\), its generic exceptional fiber is an integral Gorenstein genus-zero curve over \(K=\mathbf C(C)\), with

\[
H^0(E_\eta,\mathcal O)=K,
\qquad H^1(E_\eta,\mathcal O)=0.
\]

It is a smooth conic or an integral rank-two conic splitting into two lines over a quadratic extension. A rank-one nonreduced conic is excluded by integrality. The argument permits nonnormal \(E\) and singular \(C\); it makes no assertion that every special fiber is a conic.

For degree-two Stein type, equation (N9) gives \(M\cdot F=-1\), where \(M\) is the pullback of \(E|_E\) and \(F\) is a general normalized ruling fiber. The smooth generic conic in degree one has canonical degree \(-2\). The cache [type-iii-smooth-image.md][smooth-image], setup in §1, further records that each degree-two ruling fiber maps isomorphically to an embedded smooth rational curve with \(E\cdot F=-1\).

This generic-fiber input is retained and independent of the withdrawn universal lower bound for \(c_2E\). No explicit predecessor inference from it to the current rank-two determinant bound \(\delta\le2\) was located.

## Distinct earlier calculation

* [formal-rank-two-fan.md][formal-fan], “Discriminant,” already states the standard transformation law \(\operatorname{Disc}(F\circ g)=\det(g)^6\operatorname{Disc}(F)\). It uses the law to distinguish the infinitely many cubics in its formal flop fan, not to bound a type-III supporting class for one fixed cubic.
* [general-integral-endpoint-selection.md][integral-endpoint], “A geometric wall-degree bound from a containing surface,” equation (24) and its rank-two consequence, bounds a supporting cube using a smooth surface containing an actual \((-1,-1)\)-curve. The bound depends on the curve degree, the containing multiple and the particular endpoint data. It is a small-contraction argument and explicitly does not supply a uniform source-volume bound.
* [quotient-family.md][quotient-family], “Completion of the rank-two argument,” uses the fixed cubic together with the second-Chern form and a fundamental-group-order bound through its retained Wilson argument. It is not the current cubic-only type-III supporting-volume statement.

The exact retained generic-conic input and these distinctions were sent to `general_existence_input`. No source/status file or prior map was edited, and no commit was made.

[conductor]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/type-iii-conductor.md
[smooth-image]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/type-iii-smooth-image.md
[formal-fan]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/formal-rank-two-fan.md
[integral-endpoint]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-integral-endpoint-selection.md
[quotient-family]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/quotient-family.md
