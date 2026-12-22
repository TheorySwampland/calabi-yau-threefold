# Divisorial contraction and the integral pullback lattice

Date: 2026-10-28. Status: deductions with complete arguments at the stated scope, awaiting independent review.

## Result

Let \(f:X\to Z\) be a projective birational contraction from a smooth strict projective CY threefold to a normal variety. Write

\[
\Lambda=N^1(X)_{\mathbf Z},\qquad
F(D)=D^3,\qquad B(D_1,D_2,D_3)=D_1D_2D_3.
\]

The numerical pullback of the target's actual Cartier lattice is saturated:

\[
\boxed{
f^*N^1(Z)_{\mathbf Z}
=\Lambda\cap f^*N^1(Z)_{\mathbf R}.
}
\tag{1}
\]

Thus there is no additional target Cartier-index choice once the real contraction subspace is known in this smooth crepant birational setting. This statement concerns Cartier divisor pullback, not the primitivity of a contracted curve class or torsion in the target's third cohomology.

For primitive divisorial contractions there are two further conclusions.

* A type-II exceptional prime determines a nonzero-cube rank-one Hessian direction of \(F\). A fixed integral cubic has at most \(\rho(X)\) such projective directions. Consequently its type-II target Cartier cubics form a finite list, even before taking an arithmetic symmetry quotient.
* A type-III exceptional prime \(E\) with \(E^3=0\) supplies an integral involution preserving \(F\), whose fixed lattice is exactly the target pullback lattice. Borel's arithmetic finite-subgroup theorem then gives finitely many target Cartier cubics up to the integral stabilizer of \(F\).

The type-III statement uses the actual generic ruling degree \(-E\cdot C\in\{1,2\}\). It does not use a bound for \(c_2(X)E\), smoothness of the whole image curve, or a global conic-bundle classification over that image. In particular the [type-III Euler correction](../../calabi-yau-threefold-deformation-finiteness/work/general-type-iii-euler-correction.md) is respected.

## Exact Cartier descent

The following form of descent is useful beyond divisorial contractions.

**Lemma.** Let \(f:X\to Z\) be a projective birational morphism of normal complex varieties, with \(X\) smooth and \(K_X\) numerically trivial over \(Z\). Every Cartier divisor numerically trivial over \(Z\) is the pullback of a Cartier divisor on \(Z\).

**Proof.** Let \(D\) be such a divisor. It is \(f\)-nef, and \(D-K_X\) is \(f\)-nef and \(f\)-big. Here bigness over a birational base is automatic: the generic fiber is a point. Equivalently, after adding the pullback of a sufficiently positive base divisor, any fixed divisor on \(X\) is big. The pair \((X,0)\) is klt, so there are no additional log-bigness conditions on lc centers.

The relative base-point-free theorem gives

\[
\mathcal O_X(mD)\text{ is }f\text{-generated for every }m\gg0.
\tag{2}
\]

We use the all-sufficiently-large-integers conclusion, not merely one unspecified divisible subsequence. An explicit source is [Fujino, *Effective base point free theorem for log canonical pairs—Kollár type theorem*, Theorem 1.3](https://www.math.nagoya-u.ac.jp/~fujino/effective5.pdf), version 2008-11-30. Its Theorem 2.2.4 also gives a dimension-only generated multiple, but that weaker assertion is unnecessary here.

For a generated multiple, the evaluation map defines a projective morphism over \(Z\), with \(\mathcal O_X(mD)\) the pullback of the tautological bundle. Its image \(T\to Z\) has zero-dimensional fibers. Indeed, a curve in the image of an \(f\)-fiber would be dominated by a curve in that projective fiber, on which \(mD\) would have positive degree; this contradicts numerical triviality. Thus \(T\to Z\) is finite. It is birational, since \(f\) is birational, and \(T\) is integral. Normality of \(Z\) makes this finite birational map an isomorphism. Hence

\[
\mathcal O_X(mD)\simeq f^*A_m
\tag{3}
\]

for a line bundle \(A_m\) on \(Z\). Apply (3) to two consecutive sufficiently large integers. Their quotient shows

\[
\mathcal O_X(D)\simeq f^*(A_{m+1}\otimes A_m^{-1}).
\]

This proves the lemma. \(\square\)

For (1), every integral numerical class in the real pullback subspace has a Cartier representative numerically trivial on all contracted curves. The lemma descends that representative. Conversely every pullback class is relatively numerically trivial. Pullback is injective on numerical classes, since curves on \(Z\) can be dominated by curves upstairs, and its image is therefore exactly the saturated lattice in (1).

This does not assert that every Weil divisor on \(Z\) is Cartier, nor that \(Z\) is locally factorial. It only identifies the Cartier classes whose numerical pullbacks are integral on this resolution. The target torsion detected by the predecessor's nodal contraction calculation is a different invariant.

## Type-II identity

Assume now that \(f\) is primitive, with exceptional prime \(E\) mapping to a point. Put

\[
P=f^*N^1(Z)_{\mathbf R},\qquad \dim P=\rho(X)-1.
\]

Every member of \(P\) restricts numerically trivially to \(E\). Hence

\[
B(E,P,\Lambda_{\mathbf R})=0.
\tag{4}
\]

Exceptional negativity and relative Picard rank one make \(-E\) relatively ample. In particular

\[
E^3=(-E|_E)^2>0.
\tag{5}
\]

Thus the symmetric bilinear form \(B_E=B(E,-,-)\) has rank exactly one, and

\[
P=\operatorname{rad}B_E,
\qquad
f^*N^1(Z)_{\mathbf Z}=\Lambda\cap\operatorname{rad}B_E.
\tag{6}
\]

No classification of the possibly singular or nonnormal exceptional del Pezzo surface is used in (4)–(6).

**Linear-algebra lemma.** If a real cubic \(F\) has nondegenerate Hessian somewhere, then the set of projective directions \([e]\) satisfying

\[
\operatorname{rank}B_e=1,\qquad F(e)\ne0
\tag{7}
\]

has cardinality at most \(\dim V\).

**Proof.** The map \(e\mapsto B_e\) is injective: if \(B_e=0\), then \(B_h(e,-)=0\) for a point \(h\) with nondegenerate Hessian, so \(e=0\). Write \(B_e=a\ell^2\) and \(B_{e'}=a'\ell'^2\). If the directions of \(e,e'\) are distinct, injectivity makes \(\ell,\ell'\) nonproportional. Symmetry gives

\[
a\ell(e')\ell=B(e,e',-)=a'\ell'(e)\ell'.
\]

Both coefficients must vanish. Hence \(B(e,e,e')=0\) for distinct directions. Any finite list of such vectors is linearly independent: apply \(B(e_i,e_i,-)\) to a linear relation, and use \(F(e_i)\ne0\). There can be at most \(\dim V\) directions. \(\square\)

The ample Hodge index theorem gives the required nondegenerate Hessian on \(X\). The finitely many directions (7) determine finitely many rational hyperplanes (6). Equation (1) then determines the target Cartier lattice exactly, and its cubic is the restriction of \(F\). This proves the type-II target-data finiteness statement for any finite list of source cubics. No bound on the divisibility of \([E]\) or on \(E^3\) is needed.

There is a further geometric distinction useful for the chamber argument. For every \(h\in P\), equation (4) gives

\[
B_h(E,-)=0.
\tag{8}
\]

Thus a type-II wall lies in the Hessian-degenerate locus of \(F\). Such a wall cannot meet the open domain where \(F>0\) and the Hessian has nondegenerate Lorentz signature.

## Type-III identity and the ruling index

Suppose instead that \(E\) maps to an integral curve, which may be singular. For the same pullback hyperplane \(P\), restriction of two pullback divisors to \(E\) comes from a curve, so

\[
B(E,P,P)=0.
\tag{9}
\]

The form \(B_E\) has rank exactly two. Rank at most two follows from (9), since \(P\) has codimension one. For an ample Cartier class \(A\) on \(Z\), the class \(h=f^*A\) belongs to \(P\) and satisfies \(E^2h<0\): its restriction to \(E\) is positive in the base direction, whereas \(-E\) has positive degree on the generic contracted fiber. Thus \(B_E(E,h)\ne0\), so rank one is impossible.

The generic ruling supplies a stronger integral fact. There is an integral rational curve \(C\) in a general exceptional fiber with

\[
-E\cdot C=q,\qquad q\in\{1,2\}.
\tag{10}
\]

Only this generic assertion is used. It follows from the generic transverse Du Val resolution: one global exceptional prime gives one monodromy orbit on the exceptional Dynkin diagram. A connected ADE diagram with transitive vertex action is \(A_1\) or \(A_2\). In the first case the reduced exceptional divisor meets its sole component with degree \(-2\); in the second, the sum of the two components meets either component with degree \(-1\). This argument takes place over the smooth generic locus of the image and makes no assertion about its singular points.

The same degree statement is retained explicitly in the pinned cache: [degree-one conic normalization, §7, equation (O21)](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/type-iii-conic-normalization.md) and [degree-two ruling setup, §1](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/type-iii-smooth-image.md). No later conductor compensation or Chern lower bound is imported.

Let \(\ell\in\Lambda^*\) be the primitive integral functional annihilating \(P\), positive on the contracted ray. Since \([C]\) pairs integrally with every Cartier divisor, \([C]=m\ell\) numerically for an integer \(m\ge1\). Equation (10) gives

\[
m\ell(E)=-q.
\]

Consequently

\[
\delta=-\ell(E)\in\{1,2\},\qquad m\le2,
\qquad
\boxed{[\Lambda:(\Lambda\cap P)+\mathbf ZE]=\delta\le2.}
\tag{11}
\]

This is an actual ruling-index constraint. The index in (11) measures adjoining \(E\) to the saturated target lattice; it is not a failure of target Cartier descent in (1). General small contractions need not have the ruling bound (10).

## Integral reflection at zero exceptional cube

Define

\[
r_E(D)=D-\frac{2\ell(D)}{\ell(E)}E.
\tag{12}
\]

By (11), this is an integral lattice involution. It fixes \(P\) pointwise and negates \(E\). Decompose \(D=p+tE\), where

\[
p\in P,\qquad t=\ell(D)/\ell(E).
\]

Equation (9) gives

\[
F(p+tE)=F(p)+3t^2B(p,E,E)+t^3E^3.
\]

Therefore the exact cubic defect is

\[
\boxed{F(r_ED)-F(D)=-2E^3\left(\frac{\ell(D)}{\ell(E)}\right)^3.}
\tag{13}
\]

In particular, \(E^3=0\) makes \(r_E\) an integral symmetry of \(F\), with

\[
\boxed{f^*N^1(Z)_{\mathbf Z}=\Lambda^{r_E}.}
\tag{14}
\]

Let \(\Gamma_F\) be the full integral stabilizer of \(F\). It is the arithmetic integral subgroup of a linear algebraic group over \(\mathbf Q\). Borel's finite-subgroup theorem, in [Platonov–Rapinchuk, Theorem 4.3](https://uva.theopenscholar.com/files/andrei-rapinchuk/files/agnt_english.pdf), gives finitely many \(\Gamma_F\)-conjugacy classes of order-two subgroups. The relevant statement and its use without geometric conjugacy are also recorded in [quotient numerical data](quotient-numerical-data.md#arithmetic-finite-subgroup-input).

Each order-two subgroup has a unique nonidentity element. Thus there are finitely many conjugacy classes of \(r_E\), and consequently finitely many fixed lattices (14) with their restricted cubics, up to \(\Gamma_F\). This proves the asserted zero-cube type-III target-data finiteness.

The reflection is not asserted to be induced by an automorphism, monodromy, or a smooth deformation. It need not preserve \(c_2\):

\[
c_2(r_ED)-c_2(D)
=-\frac{2\ell(D)}{\ell(E)}c_2E.
\tag{15}
\]

If \(c_2E=0\) as an additional hypothesis, the same argument works with the cubic-and-Chern stabilizer and preserves the restricted Chern functional as well. The condition \(E^3=0\) alone does not imply this: the corrected identity is \(2E^3+c_2E=12(1-p_a(f(E)))\).

## Higher-dimensional contraction face

Two extensions clarify the scope of the preceding primitive calculation.

First, suppose a big-nef face is cut out locally by finitely many zero-cube type-III walls, and contains a class \(h\) for which \(F(h)>0\) and \(B_h\) is nondegenerate of signature \((1,r-1)\). The associated reflections all fix \(h\). Every such reflection preserves the positive-definite form

\[
Q_h(u,v)=\frac{2B(h,h,u)B(h,h,v)}{F(h)}-B(h,u,v).
\tag{16}
\]

Hence the integral group \(W\) they generate is finite. If their wall hyperplanes cut out precisely the pullback subspace of the contraction, (1) gives

\[
f^*N^1(Z)_{\mathbf Z}=\Lambda^W.
\tag{17}
\]

Borel finiteness then controls these higher-codimension target lattices too. This is an explicit criterion; it does not assume that a face containing point-divisorial or small walls satisfies it. Point-divisorial walls force the degeneracy in (8).

Second, suppose the entire exceptional locus of a possibly nonprimitive contraction consists of divisors \(E_1,\ldots,E_s\), all mapped to points. Then

\[
\boxed{
f^*N^1(Z)_{\mathbf Z}
=\Lambda\cap\bigcap_i\operatorname{rad}B_{E_i}.
}
\tag{18}
\]

One inclusion follows by restriction to the point fibers. Conversely, for a class \(D\) on the right, choose an ample class \(A\) on \(X\). On a resolution of the normalization of each \(E_i\), the pullback \(d\) of \(D|_{E_i}\) satisfies \(d^2=d\cdot a=0\), where \(a\) is the pullback of \(A|_{E_i}\) and \(a^2>0\). The surface Hodge index theorem forces \(d\equiv0\). Thus \(D\) has degree zero on all curves in every \(E_i\), and these contain all the contracted curves. Apply (1).

Individual \(B_{E_i}\) in (18) need not have rank one. That rank-one statement requires a primitive contraction of the individual divisor on the original smooth source. Accordingly, (18) is an exact lattice identity, not an automatic finiteness theorem for arbitrary multiprime point fibers.

## Remaining sector

The zero-cube reflection provides an arithmetic symmetry usable in a chamber arrangement, even when no geometric automorphism realizes it. Type-II walls are instead intrinsically finite and lie on the Hessian-degenerate boundary. These are the precise inputs supplied to the parent contraction-wall route.

For type III with \(E^3\ne0\), equation (13) gives a nonzero rank-one cubic defect. The reflection remains integral but leaves the cubic stabilizer, so the arithmetic finite-subgroup argument no longer applies. Neither the ruling-index bound nor exact Cartier descent controls this defect or produces a bounded polarization on its target.

Finite target cubics also do not, by themselves, control which target classes are nef. An induction through singular targets needs its own bounded-selector argument and must account for any small contractions or later nonsmooth sources. No unrestricted deformation-finiteness conclusion is made here.
