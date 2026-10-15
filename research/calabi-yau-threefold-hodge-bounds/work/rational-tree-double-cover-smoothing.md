# A compact smoothing with a rational-tree A1 locus

Status: new construction and proof, pending independent review. The construction gives an actual projective smoothing and a positive-gain statement for every smoothing of its central threefold. It does not classify arbitrary rational trees or either arithmetic-genus-one case.

## Result

There exists a projective crepant contraction \(X\to Y\), with \(X\) a smooth projective strict Calabi–Yau threefold, such that:

* The reduced singular locus \(C\) is a rational tree consisting of five smooth rational components: one central component meeting four pairwise disjoint leaves.
* Along the smooth stratum of \(C\), the singularity is transverse A1. At its four nodes the analytic equation is \(xy=z^2w^2\). There are no other singularities.
* The Hodge numbers of \(X\) are \((h^{1,1},h^{2,1})=(7,39)\), while \(\rho(Y)=2\) and \(\rho(X/Y)=5\).
* The variety \(Y\) has an actual projective smoothing to a smooth strict Calabi–Yau threefold.
* For every actual smoothing \(Z\) of this same \(Y\), including any other smoothing component,

\[
\boxed{\ell+G=6,\qquad
G=\rho(Z)-1\ge1,\qquad \ell\le5.}
\tag{1}
\]

Thus a universal assertion that a rational-tree singular locus is unsmoothable is false in this category. The example also shows why a rational leaf on which every first-order section of \(\omega_C^2\) vanishes cannot simply be removed from an all-order smoothing analysis.

The construction does not determine \(\rho(Z)\). In particular, no exact gain-one or Hodge pair \((2,40)\) is asserted for the smoothing target.

## A quartic K3 surface with five lines

Choose five lines in \(\mathbb P^3\): a line \(L\), and four mutually disjoint lines \(L_1,\ldots,L_4\) meeting \(L\) transversely at distinct points. They can be chosen so that their union

\[
C=L+L_1+L_2+L_3+L_4
\tag{2}
\]

lies on a smooth quartic surface \(S\), and so that \(\mathcal I_C(4)\) is globally generated. A concrete existence certificate is given at the end of this note; it verifies \(H^1(\mathcal I_C(3))=0\). The other vanishings for Castelnuovo–Mumford 4-regularity follow from the normalization sequence of the rational tree. Global generation then gives Bertini away from \(C\), and general conormal coefficients give smoothness along \(C\), including its four nodes.

Let \(H\) be the hyperplane class on \(S\). Each of the five lines has self-intersection \(-2\); the only mutual intersections are \(L\cdot L_i=1\). Consequently,

\[
H^2=4,\qquad H\cdot C=5,\qquad C^2=-2,
\qquad p_a(C)=0.
\tag{3}
\]

Define

\[
F=2L+L_1+L_2+L_3+L_4.
\tag{4}
\]

Then \(F^2=0\), and \(F\) has intersection zero with every component of its support. Its intersection with every other irreducible curve is nonnegative, so \(F\) is nef. A nonzero nef square-zero divisor on a K3 surface is a multiple of an elliptic pencil. Here the displayed divisor is connected and has multiplicity one on each leaf, which rules out a multiple of a fiber. Hence \(|F|\) is an elliptic pencil and the divisor (4) is an \(I_0^*\) fiber. The required square-zero linear-system theorem is [Huybrechts, Chapter 2, Proposition 3.10](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

For each leaf, \(2C\cdot L_i=-2\). Therefore every effective member of \(|2C|\) contains all four leaves. Removing them leaves exactly \(F\), so

\[
|2C|=L_1+L_2+L_3+L_4+|F|.
\tag{5}
\]

A general member of (5) is the disjoint union of the four leaves and a smooth elliptic fiber \(F_t\). In particular it is a smooth, disconnected curve. This is the decisive feature of the construction: the reduced rational tree \(C\) does not move, but its double has a smoothing as a divisor.

Adjunction and \(p_a(C)=0\) give

\[
h^0(S,\mathcal O_S(C))=1,
\qquad
h^1(S,\mathcal O_S(C))=0,
\qquad
h^0(S,\mathcal O_S(2C))=2.
\tag{6}
\]

For the first assertion use \(0\to\mathcal O_S\to\mathcal O_S(C)\to\omega_C\to0\); the second then follows from K3 Riemann–Roch, and the third from (5).

## The threefold base

The line bundle \(\mathcal O_S(4H-C)\) is globally generated: it is the quotient of \(\mathcal I_C(4)\) on \(S\). Its square is positive, so a general member

\[
\Gamma\in|4H-C|
\]

is a smooth irreducible curve. Choose it transverse to the five lines and away from their four nodes. Its invariants are

\[
\deg\Gamma=11,\qquad
\Gamma^2=22,\qquad g(\Gamma)=12.
\tag{7}
\]

Let

\[
\beta:B=\operatorname{Bl}_\Gamma\mathbb P^3\longrightarrow\mathbb P^3.
\]

The strict transform of \(S\), still denoted \(S\), is isomorphic to the original K3 surface because \(\Gamma\) is Cartier on \(S\). The blowup formula gives

\[
S\sim-K_B,
\qquad
\mathcal O_S(S)\simeq\mathcal O_S(C).
\tag{8}
\]

Since \(B\) is rational, \(H^1(\mathcal O_B)=H^2(\mathcal O_B)=0\). Equations (6) and the restriction sequence for \(S\subset B\) imply

\[
h^0(B,\mathcal O_B(S))=2,
\qquad H^1(B,\mathcal O_B(S))=0.
\tag{9}
\]

Thus \(|-K_B|\) is a pencil whose scheme-theoretic base locus is the reduced curve \(C\). General members of this pencil are smooth quartic K3 surfaces.

The restriction map

\[
H^0(B,\mathcal O_B(2S))\longrightarrow H^0(S,\mathcal O_S(2C))
\tag{10}
\]

is surjective by (9), and \(h^0(B,\mathcal O_B(2S))=4\). The base locus of \(|2S|\) is exactly the four leaves: the section defining \(2S\) puts the base locus inside \(S\), and the surjection (10) together with (5) identifies it there.

A general divisor \(D\in|2S|\) is smooth. Bertini proves this away from the four leaves. Along a leaf, choose \(D\) whose restriction to \(S\) is

\[
D|_S=L_1+L_2+L_3+L_4+F_t
\]

with \(F_t\) smooth and disjoint from the leaves. The restriction has multiplicity exactly one along each leaf, with a nowhere-zero transverse derivative on \(S\). Therefore \(D\) is smooth at every point of every leaf, including the point where that leaf meets \(L\). No unproved global smoothing of a local germ enters this argument.

## The singular double cover and its smoothing

Take two distinct smooth members \(S_0,S_\infty\in|S|\), and let

\[
Y\longrightarrow B
\]

be the double cover branched along \(D_0=S_0+S_\infty\). Its branch line bundle is \(\mathcal O_B(S)\), so \(\omega_Y\simeq\mathcal O_Y\). The branch components meet exactly in \(C\).

At a smooth point of \(C\), the cover has equation \(u^2=ab\), giving transverse A1. At a node, take a local equation \(x=0\) for \(S_0\). Since their intersection on \(S_0\) is a node, after analytic coordinates a local equation of \(S_\infty\) has the form

\[
a(x,z,w)x+zw=0,
\qquad a(0,0,0)\ne0.
\]

Absorb a square root of the unit \(a\) into coordinates. Completing the square in the double-cover equation reduces it analytically to

\[
xy=z^2w^2.
\tag{11}
\]

The cover has no singularity outside \(C\). These local hypersurfaces are normal, Gorenstein, and canonical.

Choose a smooth \(D_1\in|2S|\) as above and a pencil joining \(D_0\) to \(D_1\). The corresponding double covers form a flat projective family: their structure algebra over \(B\) is always

\[
\mathcal O_B\oplus\mathcal O_B(-S),
\]

with multiplication varying through the branch section. A sufficiently small punctured disc around \(D_0\) has smooth branch divisor, hence smooth double cover \(Z\). The double-cover canonical formula gives \(K_Z=0\), and

\[
H^i(Z,\mathcal O_Z)
=H^i(B,\mathcal O_B)\oplus H^i(B,\mathcal O_B(K_B))=0
\quad(i=1,2)
\]

by rationality and Serre duality. Thus this is an actual projective smoothing to strict Calabi–Yau threefolds.

## A projective crepant resolution

Resolve the base pencil on \(B\) by first blowing up the central line \(L\), then the strict transforms of the four leaves. All five centers are smooth rational curves. The leaves become disjoint after the first blowup.

This sequence resolves the pencil scheme-theoretically. At a node of \(C\), its ideal has local form \((x,zw)\). Blowing up \((x,z)\) leaves in one chart the residual ideal \((a,w)\), where \(x=za\); blowing up the strict transform of the other branch resolves it. Away from the nodes, one blowup of the smooth base curve suffices. Denote the resulting smooth rational threefold by \(B'\). Then

\[
\pi:B'\longrightarrow\mathbb P^1,
\qquad
-K_{B'}\sim\pi^*\mathcal O_{\mathbb P^1}(1),
\qquad
\rho(B')=7.
\tag{12}
\]

Take the degree-two map \(\mathbb P^1\to\mathbb P^1\) branched at the two regular values corresponding to \(S_0,S_\infty\), and form its base change

\[
X=B'\times_{\mathbb P^1}\mathbb P^1.
\tag{13}
\]

The threefold \(X\) is smooth: over the two branch points the K3 fibration is smooth, while elsewhere the base change is étale. Equivalently it is the smooth double cover of \(B'\) branched in two disjoint smooth anticanonical fibers. It is a strict Calabi–Yau threefold by the same double-cover argument as for \(Z\).

The natural map \(X\to Y\) is projective and birational. Both canonical bundles are trivial and the double-cover construction subtracts precisely twice each exceptional divisor from the branch divisor; hence the map is crepant. There is one irreducible exceptional divisor over each component of \(C\), giving five exceptional divisors in total.

## Picard rank of the resolution

First, every fiber of \(\pi\) is irreducible and reduced. To see this, observe that \(\Gamma\) lies on no cubic surface. A cubic containing \(\Gamma\) would cut on the original K3 surface a residual effective divisor of class

\[
3H-\Gamma=C-H.
\]

That class has hyperplane degree one and square \(-8\). An effective degree-one divisor on a smooth quartic is a line and has square \(-2\), a contradiction. Thus \(\Gamma\) lies on no surface of degree at most three. Every quartic containing this irreducible curve is consequently irreducible and reduced. The blowups of the base curve introduce no vertical divisor: the pencil has multiplicity exactly one at the generic point of every center. Hence its fibers on \(B'\) remain irreducible and reduced.

For a projective K3 fibration over \(\mathbb P^1\) with smooth total space and irreducible fibers, one has

\[
b_2(\text{total space})
=1+\dim H^2(\text{general K3 fiber},\mathbb Q)^{\mathrm{mon}}.
\tag{14}
\]

Indeed, remove the finitely many singular values. Over the remaining affine curve, Leray and \(H^1(\mathrm{K3},\mathbb Q)=0\) identify degree-two cohomology with the monodromy invariants. The global invariant cycle theorem makes restriction from the compact total space surjective onto these invariants. Its kernel is generated by the irreducible components of the deleted fibers; with irreducible fibers that kernel has rank one. The invariant-cycle input is [Deligne, Théorie de Hodge II, §4.1](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf).

The quadratic base change (13) does not change the monodromy image. Remove both branch values as well as the singular values from the base. A small loop around either branch value has trivial K3 monodromy but changes the parity character of the double cover. Multiplying an arbitrary loop by such a loop puts it in the covering subgroup without changing its monodromy. The image of the covering subgroup is therefore the full original monodromy image.

The base-changed fibers are still irreducible. Applying (14) to \(B'\) and \(X\) gives

\[
b_2(X)=b_2(B')=7,
\qquad h^{1,1}(X)=7.
\tag{15}
\]

The five exceptional divisors are independent modulo pullbacks from \(Y\): intersecting them with their five generic contracted fiber classes gives the diagonal matrix with entries \(-2\). Thus \(\rho(Y)\le7-5=2\). Pullback from the finite map \(Y\to B\) injects the two-dimensional rational Picard group of \(B\), giving the reverse inequality. Therefore

\[
\rho(Y)=2,\qquad\rho(X/Y)=5.
\tag{16}
\]

## Euler characteristic and gain

The blowup formula and (7) give

\[
\chi(B)=4+\chi(\Gamma)=4+(2-24)=-18,
\qquad
\chi(B')=-18+5\cdot2=-8.
\]

Since (13) is a double cover branched along two smooth K3 fibers,

\[
\chi(X)=2\chi(B')-2\cdot24=-64.
\tag{17}
\]

Together with (15), this gives \(h^{2,1}(X)=39\).

For the explicit smoothing one can independently compute the branch-surface Euler characteristic. Put \(A=-K_B=S\). Then

\[
A^3=C^2=-2,
\qquad A\cdot c_2(B)=24\chi(\mathcal O_B)=24.
\]

A smooth \(D\in|2A|\) has

\[
\chi(D)=2A\cdot c_2(B)+4A^3=40,
\qquad
\chi(Z)=2\chi(B)-\chi(D)=-76.
\tag{18}
\]

Thus \(\chi(X)-\chi(Z)=12\), in agreement with the intrinsic formula for \(p=0,\delta=4\).

For any other actual smoothing of this \(Y\), the accepted [intrinsic nodal-A1 calculation](nodal-a1-curve-intrinsic-cost.md) gives the same Euler difference and \(\ell+G=6\). Since line bundles on \(Y\) extend and their rational classes inject into those of a smooth fiber,

\[
\rho(Z)\ge\rho(Y)=2.
\]

Equations (15), (17), and (18) then give, on every smoothing component,

\[
(h^{1,1}(Z),h^{2,1}(Z))=(\rho(Z),\rho(Z)+38),
\qquad
G=\rho(Z)-1\ge1.
\tag{19}
\]

This proves (1). The existence proof uses the double-cover family; the statement for every smoothing uses the intrinsic Euler identity and the actual relative Picard rank.

## Why first-order leaf vanishing does not obstruct this family

For a rational component incident to \(d\) branches,

\[
\omega_C^2|_{\mathbb P^1}\simeq\mathcal O_{\mathbb P^1}(2d-4).
\]

It has degree \(-2\) on each leaf in this example. Every global section of \(\omega_C^2\) therefore vanishes on all four leaves. On the central component it has degree four and must vanish at the four attachment points, so

\[
h^0(\omega_C^2)=1.
\tag{20}
\]

This is also the quotient of the two-dimensional space \(H^0(S,\mathcal O_S(2C))\) by the one-dimensional space \(H^0(S,\mathcal O_S(C))\). The new branch direction from (5) supplies exactly this section.

Although the first-order curve-smoothing section vanishes on a leaf, the full double-cover deformation smooths the threefold there. Locally, a term such as

\[
xy=z^2w^2+taz+O(t^2),\qquad a\ne0,
\]

has zero first-order A1 smoothing class along the branch \(z=0\), away from the crossing. Completing the square in the transverse coordinate gives a nonzero second-order discriminant proportional to \(-t^2a^2/w^2\). The globally constructed family realizes this higher-order effect. Thus first-order leaf vanishing cannot be promoted to all-order persistence without controlling the neighboring branch and the nonlinear terms.

This countermechanism concerns rational trees with sufficient branching. It leaves open whether a chain, or a more restricted tree, has an all-order obstruction, and it does not resolve the arithmetic-genus-one equality cases.

## Exact line-arrangement certificate

In homogeneous coordinates \((x_0,x_1,x_2,x_3)\), take

\[
L=\langle(0,0,1,0),(0,0,0,1)\rangle,
\qquad
L_{i+1}=\langle(0,0,1,i),(1,i^2,0,i^3)\rangle
\quad(0\le i\le3).
\tag{21}
\]

Their four points on \(L\) are distinct. For two different indices, the determinant of the four spanning vectors is nonzero because both \(i-j\) and \(i^2-j^2\) are nonzero, so the leaves are disjoint.

The restriction matrix for cubic forms has 20 columns, indexed by \((a,b,c,3-a-b-c)\) with the nested increasing loops \(0\le a\le3\), \(0\le b\le3-a\), \(0\le c\le3-a-b\). Its rows are the four coefficients of \(s^{3-j}t^j\), \(j=0,1,2,3\), on each line in the order \(L,L_1,\ldots,L_4\). The entry for a monomial is the corresponding coefficient after substituting \(sp+tq\), using the spanning vectors in (21).

Exact rational elimination gives rank 16, which is \(h^0(C,\mathcal O_C(3))=5\cdot4-4\). A nonzero minor, with zero-based indices, has row list

```text
[3, 2, 1, 0, 9, 10, 11, 13, 14, 17, 18, 15, 5, 6, 19, 7]
```

and column list

```text
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 14, 17, 18, 19].
```

Its determinant is \(134369280\). This proves surjectivity of cubic restriction and \(H^1(\mathcal I_C(3))=0\). The calculation used Python rational arithmetic through `uv run`; it is an existence certificate for the chosen configuration, not a numerical smoothness assumption for the resulting threefold.
