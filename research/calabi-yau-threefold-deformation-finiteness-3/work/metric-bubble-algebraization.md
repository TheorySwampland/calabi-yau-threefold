# Shrinking metric bubble and affine contraction

Date: 2026-11-01. Status: new conditional structural deduction from period quantization and a recent ordinary literature input; awaiting independent review. This does not establish analytic realization of the original compact metric limit.

## Result

Every smooth complete noncompact bubble at a shrinking scale of a bounded-diameter, unit-volume, Picard-one strict CY threefold sequence has Euclidean volume growth and contains no compact complex surface. The theorem of Sun–Zhang cited below therefore gives it a projective crepant morphism to a normal affine threefold with fibers of dimension at most one. This morphism is semismall; if the affine target has only isolated singularities, it is small.

No assumption that the primitive degrees tend to infinity is needed for this shrinking-scale statement. The exclusion of compact surfaces follows from the inverse fourth power of the shrinking scale itself. This differs from the macroscopic [projective-limit argument](metric-projective-limit.md), where large primitive degree supplies the diverging period spacing.

## Setting and source

Let \(X_i\) belong to the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), with \(\rho(X_i)=1\). Let \(H_i\) be the primitive positive numerical divisor class, \(d_i=H_i^3\), and equip \(X_i\) with its Ricci-flat metric satisfying

\[
[\omega_i]=d_i^{-1/3}c_1(H_i),\qquad
\int_{X_i}\omega_i^3=1,\qquad
\operatorname{diam}(X_i,g_i)\le D.
\tag{1}
\]

Suppose \(r_i\to0\), choose base points \(p_i\), and assume that

\[
(X_i,r_i^{-2}g_i,p_i,J_i)\longrightarrow(B,g_B,p,J_B)
\tag{2}
\]

is smooth pointed Kähler convergence to a **smooth complete noncompact** manifold. In particular, every compact subset of \(B\) has smooth convergence embeddings into the rescaled \(X_i\). Write \(\Omega\) for its Kähler form. Existence of such a smooth complete bubble is part of the hypothesis; a singular GH blow-up is not silently substituted.

The ordinary literature input is Sun–Zhang, [*On complete Ricci–flat Kähler manifolds*, arXiv:2610.29891v1](https://arxiv.org/html/2610.29891v1), dated 2026-10-21, Theorem 1.1. For a smooth complete Ricci-flat Kähler manifold with Euclidean volume growth, the polynomial-growth function ring is finitely generated and gives a projective crepant resolution

\[
\pi:B\longrightarrow A=\operatorname{Spec}R(B)
\tag{3}
\]

of a normal affine variety, without assuming \([\Omega]\) rational. This ordinary source does not have the special authority assigned to the three supplied manuscripts.

## Euclidean volume growth

The total Riemannian volume in (1) is \(1/6\). Bishop–Gromov comparison, using a radius \(D+1\) ball containing each whole \(X_i\), gives a constant \(v=v(D)>0\) such that

\[
\operatorname{Vol}_{g_i} B_{g_i}(x,s)\ge v s^6
\qquad(0<s\le D+1).
\tag{4}
\]

For any fixed \(R>0\), eventually \(r_iR\le D+1\). Rescaling (4) and passing to (2) gives

\[
\operatorname{Vol}_{g_B} B_{g_B}(p,R)\ge vR^6.
\tag{5}
\]

The Euclidean upper bound follows from nonnegative Ricci curvature. Thus \(B\) has Euclidean volume growth. The shrinking hypothesis is essential here: rescaling by merely bounded-above positive factors would not convert the compact source estimate into (5) for every radius.

## Four-period exclusion

For any compact integral four-cycle \(C\) in \(B\), let \(C_i\) be its image under a convergence embedding. The strict cohomology vanishings and Poincaré duality give

\[
[C_i]=m_i\operatorname{PD}(H_i)+\text{torsion},
\qquad m_i\in\mathbf Z.
\]

Consequently the inherited four-period formula becomes, at the scale in (2),

\[
\int_{C_i}(r_i^{-2}\omega_i)^2
=m_i\frac{d_i^{1/3}}{r_i^4}.
\tag{6}
\]

Its left side converges to the finite number \(\int_C\Omega^2\). Since \(d_i\) is a positive integer and \(r_i\to0\), the nonzero spacing on the right tends to infinity. Thus \(m_i=0\) for all sufficiently large \(i\), and

\[
\int_C\Omega^2=0.
\tag{7}
\]

The transported cycle \(C_i\) is then torsion, so \(\langle c_2(X_i),[C_i]\rangle=0\). Smooth convergence of complex structures identifies the complex tangent bundle over the fixed compact support up to homotopy. Hence the limiting second-Chern pairing also vanishes. Since real homology is spanned by integral cycles, these facts imply

\[
[\Omega^2]=0\in H^4(B,\mathbf R),
\qquad c_2(B)=0\in H^4(B,\mathbf R).
\tag{8}
\]

Equation (8) does not assert that \(\Omega\) is exact or that the curvature vanishes. If \(B\) contained a compact complex surface, its fundamental four-cycle would have strictly positive \(\Omega^2\)-period by Kähler positivity, contradicting (7). Singular or reducible compact surfaces are also excluded, component by component.

## Semismall affine contraction

Apply Sun–Zhang to obtain (3). A fiber of \(\pi\) is compact and projective. A fiber of dimension at least two would contain a compact complex surface, which the preceding argument excludes. Thus every fiber has dimension at most one.

Because \(\pi\) is a proper birational morphism to a normal threefold, it is an isomorphism over the generic point of every prime divisor of \(A\). The locus of positive-dimensional fibers therefore has dimension at most one. Together with the absence of two-dimensional fibers, this gives

\[
\dim\{a\in A:\dim\pi^{-1}(a)\ge k\}\le3-2k
\qquad(k\ge1),
\tag{9}
\]

which is precisely semismallness. If \(A\) has only isolated singularities, the crepant resolution is an isomorphism over its smooth locus, so the one-dimensional fibers occur only over finitely many points. The inequality for \(k=1\) is then strict, and \(\pi\) is small.

One cannot conclude smallness in general. The product of the [Eguchi–Hanson resolution](https://homes.luddy.indiana.edu/hansona/papers/EguchiHanson-AnnPhys1979.pdf) with \(\mathbf C\) is a smooth complete Ricci-flat Kähler threefold with Euclidean volume growth and morphism

\[
T^*\mathbf P^1\times\mathbf C
\longrightarrow(\mathbf C^2/\{\pm1\})\times\mathbf C.
\]

Its exceptional divisor \(\mathbf P^1\times\mathbf C\) is noncompact and maps onto the singular affine line; its fibers are curves. This satisfies the structural restriction above. The example is used only to delimit that restriction; no claim is made that it occurs as a bubble of a compact Picard-one family under consideration.

## The remaining local estimate

Algebraicity of complete bubbles does not identify an actual neighborhood in the original compact limit. Sun–Zhang's §5.1, Question 5.1 leaves the local weighted estimate for unpolarized two-sided-Ricci GH limits open, identifying it as a route to analytic structure and unique tangent cones.

Their Theorems 2.4–2.5 obtain global weighted solvability from compact-support coercivity using completeness and operator-domain density. A metric ball has an outer boundary; the same density statement or a substitute boundary estimate is an additional requirement. Merely importing the cone estimate is insufficient.

The rank-one condition does not supply local exactness of \(\omega_i\): periods on two-cycles are multiples of \(d_i^{-1/3}\), which may be arbitrarily small and nonzero. A finite or trivial local fundamental group also need not kill \(H^2\), as the exceptional sphere in Eguchi–Hanson illustrates. Nor can the global vanishing \(H^1(X_i,\mathcal O)=0\) alone produce nonconstant local holomorphic limits by a global correction. For a smooth global function \(f\) on compact \(X_i\), any solution of \(\bar\partial u=\bar\partial f\) has \(f-u\) globally holomorphic and hence constant; a useful local correction needs more control than global solvability.

There is also a quantitative obstruction to replacing small periods by a small uniform curvature correction. If a neighborhood contains a compact holomorphic curve \(C\) and a real two-form \(\beta\) satisfies \(\omega-\beta=d\theta\), then

\[
\int_C\beta=\int_C\omega=\operatorname{Area}_g(C),
\qquad
\sup_C|\beta|_{\rm comass,g}\ge1.
\tag{10}
\]

The first identity is Stokes' theorem; the second follows by bounding the integral by comass times area. Thus a correction making the Kähler form exact cannot be uniformly \(o(1)\) in its own metric, even when the curve area tends to zero. This only excludes that potential-producing shortcut. It does not exclude the weighted integral coercivity sought in the source.

Thus the new source supplies an algebraic description of smooth complete shrinking bubbles and the structural restriction (9), while leaving the actual-neighborhood realization needed by the global metric route unresolved. No uniform diameter, finite bubble tree, compactification of the original GH limit, or universal degree bound follows from this note.
