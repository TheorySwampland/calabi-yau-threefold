# Singular Green overlap gives a common closed current

Date: 2026-10-14. Status: a new derived bridge from singular trace overlap to a global closed common subcurrent. The inputs are the De Philippis–Rindler wave-cone theorem, the Eremenko–Gabrielov tangency theorem, and the accepted quantitative Green graph approximation. Distinct purely singular Green currents have mutually singular traces. Combined with the Green Lebesgue dichotomy and the one-point continuous quotient, this excludes every singular Green current. Independent review remains pending.

## Setting and result

Work in the accepted residual Calabi–Yau threefold. Fix a Kähler form \(h\), and use a smooth positive volume measure \(\mu\) to define absolute continuity and singularity. For a positive \((1,1)\)-current \(T\), write

\[
\sigma_T=T\wedge h^2.
\tag{1}
\]

An actual Green current \(U_\alpha\) has Hölder potentials, is laminar by hypersurfaces, and satisfies

\[
U_\alpha^2=0,\qquad [U_\alpha]=\alpha,
\tag{2}
\]

where \(\alpha\) is a nonzero future-null class in the Lorentz space \(W\). Normalize its bilinear form by

\[
vw=B(v,w)c_2(X),\qquad v,w\in W,
\tag{3}
\]

so \(B\) has signature \((1,2)\). For distinct Green rays \(\alpha,\beta\), one has \(B(\alpha,\beta)>0\).

The [quantitative approximation](quotient-null-transversality.md#quantitative-graph-approximation) supplies cellwise positive closed uniformly laminar subcurrents \(U_{r,Q}\le U\) with total trace-mass defect \(O(r^2)\). Finite translated grid families provide partitions of unity whose first derivatives are \(O(r^{-1})\), as used in [saturated restriction](quotient-null-mixed-lamination.md#a-saturated-restriction-is-closed).

**Theorem.** If two actual Green currents \(U,V\) are purely singular, their greatest common positive order-zero subcurrent is closed. If their Green rays are distinct, that common subcurrent is zero, and

\[
\boxed{\sigma_U\perp\sigma_V.}
\tag{4}
\]

The order-zero minimum is defined below. It is distinct from a Bedford–Taylor wedge product.

## The singular polar has rank one

[De Philippis–Rindler, *On the structure of \(\mathscr A\)-free measures and applications*, Theorem 1.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v184-n3-p10-p.pdf#page=2) states that the polar of the singular part of an \(\mathscr A\)-free vector-valued Radon measure belongs almost everywhere to the wave cone of the constant-coefficient differential operator \(\mathscr A\).

Apply this in a holomorphic coordinate chart to a closed positive \((1,1)\)-current, regarded as a real two-form with measure coefficients. The operator is the exterior derivative, whose symbol, up to a nonzero scalar, is

\[
\mathscr A(\xi)A=\xi\wedge A.
\tag{5}
\]

For a nonzero real covector \(\xi\), the equation \(\xi\wedge A=0\) for a real two-form is equivalent to

\[
A=\xi\wedge\eta
\tag{6}
\]

for some real covector \(\eta\). Thus the wave cone consists of decomposable real two-forms, together with zero. A nonzero positive form of type \((1,1)\) that is decomposable as a real two-form has complex Hermitian rank one: in unitary coordinates its nonnegative Hermitian eigenvalues can have at most one nonzero member, since a decomposable two-form has real rank two.

Consequently, if \(T\) is purely singular, the density of \(T\) relative to \(\sigma_T\) has Hermitian rank one at \(\sigma_T\)-almost every point. Passing from total variation in the cited theorem to the positive trace in (1) changes the density only by a positive scalar.

For two purely singular closed positive currents, apply this to \(T=U+V\). Put \(m=\sigma_U+\sigma_V\). There is a measurable positive rank-one density \(A\), normalized to have \(h\)-trace one, and nonnegative functions \(f,g\), with \(f+g=1\), such that

\[
U=fA\,m,\qquad V=gA\,m.
\tag{7}
\]

Indeed positive matrix summands of a rank-one positive matrix are scalar multiples of that matrix. Define

\[
U\sqcap V:=\min\{f,g\}A\,m.
\tag{8}
\]

This is the greatest positive order-zero current dominated by both \(U\) and \(V\). Any such dominated current has the same rank-one polar and a scalar density bounded by \(f\) and \(g\). This characterization shows that (8) is independent of the chosen coordinates and Kähler trace. Its trace is the ordinary scalar measure minimum \(\sigma_U\wedge_{\min}\sigma_V\).

At this stage, (8) need not be closed merely from its definition. The next two steps prove closedness using the laminar geometry and the approximation rate.

## A local minimum is a transverse measure minimum

**Lemma.** Let \(A_1,A_2\) be positive closed uniformly laminar hypersurface currents on an open set, and suppose both are purely singular. Then \(A_1\sqcap A_2\) is closed locally. It is given by the minimum of the two transverse measures on their common hypersurface plaques.

**Proof.** On smaller uniform graph boxes, the supported plaque families have continuous dependence in the compact-open topology. At points where the two plaque directions are distinct, they remain distinct after shrinking. The rank-one statement for \(A_1+A_2\) then makes the common trace zero there.

Near a point where the directions agree, take a common holomorphic graph coordinate system and shrink the box. Both families are disjoint graphs over the same bidisk. Write

\[
A_1=\int[H_a]\,d\nu_1(a),\qquad
A_2=\int[K_b]\,d\nu_2(b).
\tag{9}
\]

The scalar minimum \(S=A_1\sqcap A_2\) is dominated by each factor. Its trace therefore has an absolutely continuous conditional density with respect to hypersurface volume on almost every plaque \(H_a\). At \(S\)-almost every point, (7) also says that the tangent hyperplanes of the two plaques agree.

Fix \(H_a\), viewed as a holomorphic map from its base bidisk. [Eremenko–Gabrielov, *Tangencies between holomorphic maps and holomorphic laminations*, Theorem](https://www.math.purdue.edu/~gabriea/laminations.pdf#page=1) says that this map is tangent to only finitely many leaves of the codimension-one lamination \(\{K_b\}\) on any compact subset of its domain. A countable compact exhaustion gives at most countably many tangent plaques. Their proof uses disjoint holomorphic graphs and continuous dependence, so it applies to the supported graph families in (9).

If \(H_a\) is not identical to a plaque \(K_b\), every such intersection \(H_a\cap K_b\) is a proper analytic subset of \(H_a\). It has zero hypersurface volume. Hence the tangency locus has zero conditional \(S\)-mass on \(H_a\), unless \(H_a\) is a common plaque. Fubini proves that \(S\) is carried entirely by common plaques.

Normalize parameters by the graph value at a fixed base point. The common parameter set \(C\) is Borel: equality of two graphs is equality of their values on a countable dense subset of the base. On \(C\), the two graph parametrizations agree. Thus

\[
\boxed{
S=\int_C[H_a]\,d\bigl((\nu_1|_C)\wedge_{\min}(\nu_2|_C)\bigr)(a).
}
\tag{10}
\]

To check the equality, dominate both transverse measures by their sum. Their Radon–Nikodym densities are constant along a plaque; the same positive hypersurface-volume factor occurs in both trace measures. Taking the trace minimum therefore takes exactly the minimum of those transverse densities.

The transverse weight in (10) is constant on every whole plaque. The integration current of each graph is closed inside the box, so (10) is closed. These local descriptions agree because (8) is intrinsic. \(\square\)

The tangency theorem is the additional geometric step: equality of singular polar directions alone would not make an arbitrary measurable minimum closed.

## The approximation rate makes the global minimum closed

Let \(U,V\) be purely singular actual Green currents and put \(S=U\sqcap V\). Choose the graph approximations and finite translated-grid partitions for both currents on a chart. The grids need not coincide. Multiply their partition functions; the resulting cutoffs have bounded overlap, derivative \(O(r^{-1})\), and support in intersections of the corresponding cells.

On such an intersection, denote the two approximants by \(U_{r,Q}\) and \(V_{r,R}\), and set

\[
S_{r,Q,R}=U_{r,Q}\sqcap V_{r,R}.
\tag{11}
\]

The approximants are purely singular by domination. They are closed and uniformly laminar on their cells, so the local lemma makes (11) closed on the intersection.

All four currents \(U,V,U_{r,Q},V_{r,R}\) have scalar densities in the common rank-one polar of \(U+V\). The elementary inequality for scalar minima gives

\[
0\le S-S_{r,Q,R}
\le (U-U_{r,Q})+(V-V_{r,R})
\tag{12}
\]

on the intersection. Bounded overlap and the two \(O(r^2)\) graph-defect estimates therefore give an \(O(r^2)\) total defect for (11), on the supports of the product cutoffs \(\chi_{r,Q,R}\).

For a compactly supported smooth test form \(\zeta\), local closedness yields

\[
\begin{aligned}
\langle S,d\zeta\rangle
&=\sum_{Q,R}\langle S,d(\chi_{r,Q,R}\zeta)\rangle\\
&=\sum_{Q,R}\langle S-S_{r,Q,R},
                          d(\chi_{r,Q,R}\zeta)\rangle.
\end{aligned}
\tag{13}
\]

The absolute value of the right side is \(O_\zeta(r^2+r)\), by (12) and the cutoff derivative bound. It tends to zero. Thus \(S\) is closed in every chart and hence globally.

This argument does not extend a single local common plaque by zero. It constructs the intrinsic global measure minimum and proves its closedness by quantitative local approximation.

## Distinct Green rays have no common closed subcurrent

**Lemma.** Let \(U_i,U_j\) have distinct Green rays. Any positive closed current \(S\) satisfying

\[
0\le S\le U_i,\qquad 0\le S\le U_j
\tag{14}
\]

vanishes.

**Proof.** Domination by \(U_i\) gives \(S\) locally bounded potentials: local psh potentials of \(S\) and \(U_i-S\) sum, up to a pluriharmonic function, to a bounded potential of \(U_i\); local upper bounds for either summand give lower bounds for the other. Thus all following products are bounded-potential Bedford–Taylor products.

Positivity and (2) imply

\[
0\le S\wedge U_i\le U_i^2=0,\qquad
0\le S\wedge U_j\le U_j^2=0,
\qquad S^2=0.
\tag{15}
\]

Also \(S\wedge U_i\wedge U_j=0\). Since

\[
[U_i\wedge U_j]=B(\alpha_i,\alpha_j)c_2(X),
\qquad B(\alpha_i,\alpha_j)>0,
\]

this gives \(c_2(X)\cdot[S]=0\), so \(s=[S]\in W\). Equations (3) and (15) give

\[
B(s,\alpha_i)=B(s,\alpha_j)=0,\qquad B(s,s)=0.
\tag{16}
\]

The orthogonal complement of two distinct future-null vectors in a Lorentz three-space is a negative-definite line. It contains no nonzero vector of square zero. Hence \(s=0\). Positivity and \(\int_XS\wedge h^2=0\) now imply \(S=0\). \(\square\)

Apply this lemma to the closed minimum in (13). Its trace minimum vanishes, proving (4). In particular, any finite family of distinct purely singular Green currents is linearly independent as currents, because its nonzero positive traces are pairwise mutually singular.

Using the [individual Green Lebesgue dichotomy](quotient-null-green-lebesgue.md#global-closedness-and-dynamical-purity), there is a stronger consequence that does not require \(Q\) to be a point. In any finite linear relation among distinct actual Green currents, the coefficient of every purely singular member is zero. Indeed, taking singular trace parts leaves a linear relation among pairwise mutually singular nonzero positive measures, whose coefficients must all vanish. Thus a singular Green current cannot lie in the linear span of other distinct Green currents.

## The one-point quotient excludes a singular Green current

Assume \(Q\) is a point. The [one-point theorem](quotient-null-potential-quotient.md#the-one-point-alternative) gives a linear map \(L:W\to\{\text{closed currents}\}\), with

\[
L(\alpha)=U_\alpha
\tag{17}
\]

for every actual Green ray, and infinitely many such rays on the projective null conic. The [Green Lebesgue dichotomy](quotient-null-green-lebesgue.md#global-closedness-and-dynamical-purity) says each actual Green current is either absolutely continuous or purely singular.

Choose any four distinct Green rays in their cyclic order on the future-null conic. Normalize them into one affine ellipse section of the future cone. The diagonals of the resulting convex quadrilateral meet in their interiors. Consequently there are strictly positive coefficients such that

\[
a\alpha_1+b\alpha_3=c\alpha_2+d\alpha_4.
\]

Applying \(L\) gives the equality of currents

\[
\boxed{aU_1+bU_3=cU_2+dU_4.}
\tag{18}
\]

Take the singular parts of their trace measures with respect to \(\mu\). By the dichotomy, each term is either its entire trace or zero. By (4), the traces of the distinct singular currents that occur are pairwise mutually singular. A nonzero positive sum of some of these measures cannot equal a positive sum of a disjoint collection of them. Therefore every singular term in (18) vanishes.

Any prescribed actual Green ray can be included among four distinct rays. Thus

\[
\boxed{\text{If }Q\text{ is a point, every actual Green current is absolutely continuous.}}
\tag{19}
\]

This argument also directly excludes the all-singular alternative of the common-type corollary in the Lebesgue note. It does not need that corollary: the individual dichotomy is enough.

## Scope

The conclusion concerns coefficient measures of the actual Green currents. Combined with the geometric product argument in [the Lebesgue note](quotient-null-green-lebesgue.md#absolute-continuity-of-a-green-pair-product), it makes their mixed products and the common Green square absolutely continuous in the one-point case.

No positive lower bound on those densities, smoothness, or holomorphic extension of the measured kernel is obtained. In particular, (19) does not identify the bounded canonical current \(\mathsf P_D\) with \(L(D)\); the [envelope continuity problem](quotient-null-envelope-gap.md) remains separate.
