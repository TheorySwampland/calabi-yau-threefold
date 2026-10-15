# The complementary component excludes a four-conifold carrier

Date: 2026-10-16. Batch 32. Status: a proved exclusion using the actual exterior's complementary component. It eliminates both positive-energy carriers left by the [four-conifold reduction](period-exterior-four-conifold-carrier.md), including arbitrary transported vanishing vectors and parameter-dependent changes of marking.

## Statement

Consider an actual stable degeneration of the exterior with its original six markings: the mixed node \(K\), the MUM marking \(T\), and four conifolds. Suppose one pinched simple curve separates all four conifolds from \(K,T\). Let the exact conifold-side tuple along the sequence have transported integral vectors

\[
V_j=(v_{1,j}\ v_{2,j}\ v_{3,j}\ v_{4,j}),
\qquad
B_j=\tau_{v_{1,j}}\tau_{v_{2,j}}\tau_{v_{3,j}}\tau_{v_{4,j}}.
\tag{1}
\]

Then

\[
\boxed{\det V_j=0\text{ for all sufficiently large }j.}
\tag{2}
\]

Every limiting component on the conifold side consequently has zero outer Higgs arrow. The complementary component has zero outer arrow as well. Therefore this cut cannot occur in a sequence whose exterior retains outer energy bounded below by a positive constant.

The separating curves and all transport words may vary with \(j\). No assumption that the transported vectors share the fixed vector of the unbraided exterior tuple is made.

## Complementary component

The complementary side has precisely three marked ends: \(K,T\), and the new boundary. It has no further stable subdivision. Indeed, a stable genus-zero tree with three marked ends has only one component.

Use the independently normalized component convergence for this complementary component. Its limiting peripheral tuple, after a choice of compatible paths and cyclic order, is

\[
(K_\infty,T_\infty,B_\infty),
\qquad K_\infty T_\infty B_\infty=I.
\tag{3}
\]

Reversing the convention for the new boundary replaces \(B_\infty\) by its inverse and does not change the argument about eigenvalue one.

The [exterior \(K\)-component theorem](period-exterior-k-zero-outer.md) gives \(\alpha=0\) on this component. Its real flat bundle therefore splits as

\[
\mathbb V_\infty=U\oplus M,
\tag{4}
\]

where \(U\) is the unitary outer rank-two subsystem of Hodge type \((3,0)+(0,3)\), and \(M\) is the middle rank-two subsystem of type \((2,1)+(1,2)\).

The original MUM characteristic polynomial is unipotent and remains so in the component limit. A unitary unipotent operator is the identity. Hence

\[
T_\infty|_U=I.
\tag{5}
\]

At the original mixed node, the negative rank-one unipotent part must disappear in a pure polarized component. Thus \(K_\infty\) is finite, with spectrum

\[
1,1,\zeta_6,\zeta_6^{-1},
\qquad \zeta_6=e^{2\pi i/6}.
\tag{6}
\]

Its real nontrivial eigenplane has dimension two. Since both real rank-two summands in (4) are invariant, this plane lies wholly in \(U\) or wholly in \(M\).

If it lies in \(U\), then \(K_\infty|_M=I\), and (3) makes \(B_\infty|_M=(T_\infty|_M)^{-1}\), a unipotent operator. If it lies in \(M\), then \(K_\infty|_U=I\), and (3) and (5) give \(B_\infty|_U=I\). In either case,

\[
\boxed{\det(B_\infty-I)=0.}
\tag{7}
\]

This handles both possible finite-plane Hodge assignments at \(K\).

## Integral determinant transfer

The [four-transvection identity](period-exterior-four-conifold-carrier.md#branch-group-and-determinant) holds even when the four vectors are dependent:

\[
\det(B_j-I)=(\det V_j)^2\in\mathbf Z_{\ge0}.
\tag{8}
\]

For completeness, expansion gives \(B_j-I=V_jM_jV_j^tJ\), where \(M_j\) is upper triangular with diagonal entries one. Taking determinants proves (8).

The complementary component's normalization conjugates the exact boundary matrices \(B_j\) into a convergent sequence with limit \(B_\infty\). Determinants are conjugation invariant, so (7) gives

\[
(\det V_j)^2=\det(B_j-I)\longrightarrow0.
\tag{9}
\]

A sequence of nonnegative integers tending to zero is eventually zero. This proves (2). No upper bound on \(\det V_j\), finite cyclotomic classification, or integral basis for the limiting representation is needed.

For sufficiently large \(j\), the exact conifold branch group fixes a nonzero vector in \(\operatorname{span}(v_{1,j},\ldots,v_{4,j})^\perp\). Every component subgroup on this side is a subgroup of that branch group, up to conjugacy. The fixed-vector property survives independent component normalization, and the [fixed-vector lemma](period-component-energy.md#fixed-vector-lemma) makes every such component's outer arrow zero. This allows arbitrary additional stable components and internal braids on the conifold side.

Finally, [outer-energy conservation](period-component-energy.md#stable-source-metric-and-energy-conservation) gives zero total limiting outer energy on the exterior: its complementary component and all components on the conifold side have zero outer arrow. This proves the stated exclusion whenever positive exterior outer energy is required.

## Scope

This argument uses the actual complementary markings \(K,T\) and the established theorem for the component containing \(K\). An abstract five-punctured system generated by four independent positive transvections and an inverse boundary product is not excluded without this complementary realization.

Neither surviving rank pattern \((4,1,1,1,1)\) nor \((4,1,3)\) from the preceding reduction can therefore occur as a positive-outer carrier in this actual four-conifold branch. The reduction's seven boundary characteristic polynomials require no separate case analysis.

No rigidity statement is used. In particular, the earlier equality \(H^1_{\mathrm{par}}(V)=0\) is not interpreted as vanishing of adjoint deformation cohomology. This note does not exclude branches containing the original MUM marking together with conifolds, and does not by itself prove a bound for the full family.
