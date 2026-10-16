# Degree bound for a smooth curve vertex

Batch-forty-two extension: the [integral lci theorem](integral-lci-curve-vertex-degree-bound.md) allows singular reduced integral curves with the same degree bound 123. The [global-section theorem](global-section-quadric-regeneration.md) extends this bound to rank-five starting quadrics and constructs finite rank-six vertices whenever an extra hull section exists. The separate [small-section bound](small-section-curve-vertex-bound.md) treats arbitrary reduced lci curves, including reducible and disconnected ones, with d≤147+24q.

## Result and correction

Let X be a smooth strict projective Calabi–Yau threefold with Pic(X)=ZH, where H is primitive and very ample. Suppose a rank-six quadric contains its complete embedding and its entire scheme-theoretic vertex intersection is one nonempty smooth connected curve C. If c₂(X)H≥2H³, then

\[
\boxed{H^3\le123.}
\tag{1}
\]

No projection-dimension or four-canonical-section assumption is needed. The projection has three-dimensional image, and both pulled-back spinor bundles have exactly four global sections.

This corrects an unnecessarily restrictive caveat in [the preceding curve-defect note](smooth-vertex-curve-spinor-defect.md). Its statement that the primitive ruling argument requires a finite indeterminacy locus was incorrect. The actual argument uses a hyperplane containing two generic fibre divisors, and explicitly permits curves in the indeterminacy locus. Its local normal form, defect sequences and numerical identities remain valid. The new arguments below remove both extra global hypotheses and combine the resulting identities with slope stability and a mixed-intersection inequality.

The bound is not optimized. With the accepted [very-ample Hodge estimate](polarized-bound.md), this subclass has Hodge sum at most 38·123=4674. General nonreduced or reducible curve vertices, residual points and existence of a suitable low-rank quadric remain outside this theorem. These deductions await separate independent review.

## Setup and local input

Write

\[
d=H^3,\qquad c=c_2(X)H,\qquad s=HC>0,\qquad g=g(C).
\]

Let π:Y=Bl_C X→X, let Z be the exceptional divisor, and put

\[
\overline H=\pi^*H,\qquad L=\overline H-Z.
\tag{2}
\]

The six nonvertex coordinates generate I_C(H). Thus L is globally generated and gives a morphism f:Y→Q⁴⊂P⁵. Its image T is integral and nondegenerate. The blowup is smooth, and every fibre of Z→C maps isomorphically to a line: L has degree one on that P¹, and the six sections generate it.

The local Plücker congruence in the curve-defect note gives (a,b,0,0,0,0), with (a,b)=I_C locally. In particular the spinor hulls E,F on X are locally free of rank two, have determinant H, and fit into

\[
0\longrightarrow F^*\longrightarrow\mathcal O_X^4
\longrightarrow E\longrightarrow i_*A\longrightarrow0,
\]

\[
0\longrightarrow E^*\longrightarrow\mathcal O_X^4
\longrightarrow F\longrightarrow i_*B\longrightarrow0,
\qquad A\otimes B\simeq\omega_C.
\tag{3}
\]

Here i:C↪X and A,B are line bundles. The bundles H|_C⊗A⁻¹ and H|_C⊗B⁻¹ are globally generated. Consequently

\[
\deg A,\deg B\le s.
\tag{4}
\]

Put α=c₂(E)H, β=c₂(F)H and ε=χ(C,A). The same exact sequences give

\[
\alpha+\beta=d-s,\qquad \beta-\alpha=2\epsilon,
\qquad
\chi(E)+\chi(F)=\frac{c-d+3s}{6}.
\tag{5}
\]

The blowup identities are

\[
V:=L^3=d-3s+2g-2,\qquad
b:=L^2Z=2s-2g+2,
\qquad d=V+s+b.
\tag{6}
\]

## The image cannot be a surface

We first recall the primitive fibre-divisor observation. Suppose a rational map from X to a curve has two distinct nonzero general fibre divisors D₁,D₂. A nonzero section of H cannot vanish on both: each effective prime component on X is a positive integral multiple of H, so the divisor of that section could not have class H. This statement uses the map only at the generic points of D₁,D₂. An indeterminacy curve causes no problem.

If T were a curve, two general points of T would lie in a hyperplane of P⁵ not containing T, since T is nondegenerate. Pullback of that hyperplane would contradict this observation. A zero-dimensional T is also excluded by independence of the six sections. Thus dim T≥2.

Suppose dim T=2. The exceptional surface Z must dominate T. Otherwise, over a general point of T outside f(Z), there is a complete fibre curve Γ disjoint from Z. It satisfies LΓ=0, hence H̄Γ=0 by (2), whereas π is an isomorphism off Z and H is ample. This is impossible.

The lines f(Z_p), for p∈C, consequently form a one-dimensional family covering T. Let D be the normalization of their reduced parameter curve in the Grassmannian of lines of P⁵. Distinct points of D parametrize distinct lines. A general point of the nonplane surface T lies on exactly one line of this family.

Here is an elementary justification of the last assertion. If two distinct family members passed through a general point, the locus of intersecting distinct pairs would dominate the two-dimensional product D×D. Every general pair of family lines would therefore intersect. A family of pairwise intersecting projective lines is either contained in a plane or passes through a fixed point: choose two intersecting lines; any third line not through their intersection lies in their spanning plane, and then every further line lies in that plane as well. The plane alternative contradicts nondegeneracy of T. In the concurrent alternative, a point other than the common vertex lies on only one of the lines. Both alternatives contradict two lines through a general point.

The unique line therefore defines a dominant rational map T⇢D. Composing with X⇢T gives a rational map from X to D with surface fibres. Choose two distinct general ruling lines. Their linear span has dimension at most three, so a hyperplane of P⁵ contains both but not T. Its pullback is a nonzero section of H containing the two corresponding general fibre divisors. The primitive observation is again a contradiction.

We have proved

\[
\boxed{\dim T=3.}
\tag{7}
\]

Since T is a divisor of degree k in Q⁴ and f has generic degree e, one has V=2ke. Nondegeneracy excludes k=1, whence

\[
V\ge4.
\tag{8}
\]

## Stability and the four sections

There is no global section of E* or F*. Their inclusions in O_X⁴ would make such a section a fixed vector in every universal kernel, placing T in a maximal plane of Q⁴, contrary to (7).

In fact E and F are slope-stable for H. A saturated rank-one subsheaf of either bundle is reflexive, hence O_X(aH). Its quotient is torsion-free of rank one, with double dual O_X((1−a)H). The four canonical sections generically generate the bundle, and hence this quotient, so a≤1. If a=1, the quotient has a nonzero constant section inside O_X and is therefore O_X; this would give a nonzero section of the dual bundle. Thus a≤0 for every saturated line subsheaf. Its slope is strictly below d/2.

The characteristic-zero Bogomolov inequality now gives

\[
\boxed{\alpha\ge\frac d4,\qquad
\beta\ge\frac d4,\qquad s\le\frac d2.}
\tag{9}
\]

The version needed here is [Langer, *On boundedness of semistable sheaves*, Theorem 3.13, p. 11](https://ems.press/content/serial-article-files/26645#page=11), applied to rank two with both polarization divisors equal to H. Its discriminant is 4c₂−c₁².

Let 𝒜,𝒝 be the two pulled-back spinor bundles on Y. The [canonical-section argument](clean-vertex-canonical-section-bound.md#tautological-image) applies, with the following inputs checked in this setting.

* Their sections inject into the sections of E,F. Stability excludes a subpencil, so the determinant span of any n-dimensional section space has dimension at least 2n−3.
* For either bundle, c₁=L and c₂L=V/2. Its tautological class ξ therefore has ξ⁴=0 and ξ³p*L=V/2>0. Its tautological image is a nondegenerate threefold.
* The accepted Segre line-family argument says that n≥5 would produce either a curve of ruling planes or a smooth quadric threefold. In the first case, the Plücker span has dimension at least six, and a hyperplane containing two general ruling planes pulls back to a section of H containing two distinct generic fibre divisors. The observation above excludes it, including with a curve base.
* In the smooth-quadric case the Plücker line bundle is O_P³(2), forcing L divisible by two. But Pic(Y)=Z[H̄]⊕Z[Z] and L=H̄−Z, so this is impossible.

These are precisely the two exclusions in the existing argument; neither requires a finite base scheme. The canonical sections are independent, and consequently

\[
h^0(Y,\mathcal A)=h^0(Y,\mathcal B)=4.
\tag{10}
\]

If E′,F′ are the canonical image sheaves on X, then E′⊂π_*𝒜 and F′⊂π_*𝒝: their defining canonical maps lift to the pulled-back bundles and agree away from C. Thus h⁰(E′)=h⁰(F′)=4 as well. The proof uses the accepted Segre argument, not a new classification assertion.

## The two numerical alternatives

Cohomology of (3), (10) and Serre duality give H²(E)=H²(F)=H³(E)=H³(F)=0. Hence

\[
\frac{c-d+3s}{6}
\le8+h^0(A)+h^0(B).
\tag{11}
\]

The no-subpencil determinant estimate also gives h⁰(E)+h⁰(F)≤h⁰(H)+3. Combining this with (5), Riemann–Roch h⁰(H)=(2d+c)/12 and c≥2d gives

\[
c\le4d-6s+36,\qquad d\ge3s-18.
\tag{12}
\]

If both A and B have a nonzero section, their product AB=ω_C and the absence of zero products give h⁰(A)+h⁰(B)≤g+1. Equations (11)–(12) yield

\[
d+3s\le6g+54,\qquad b=2s-2g+2\le26.
\tag{13}
\]

If one section space vanishes, interchange E,F and A,B so that h⁰(A)=0. Then ε=χ(A)=−h⁰(B), and (4) gives h⁰(B)≤s−g+1. Equation (11) yields both

\[
d+3s\le48-6\epsilon,
\qquad d\le3s+54-6g.
\tag{14}
\]

These are the preceding curve-defect alternatives, now without extra hypotheses.

## Bounding the original degree

The divisors H̄ and L are nef and big on the smooth Y. The mixed-intersection inequality gives

\[
(\overline H L^2)^2\ge(\overline H^2L)L^3.
\]

Since H̄L²=d−s=V+b and H̄²L=d, this becomes

\[
\boxed{d\le V+2b+\frac{b^2}{V},\qquad
s\le b+\frac{b^2}{V}.}
\tag{15}
\]

Only the usual Hodge-index inequality is needed: first replace L by an ample rational approximation, restrict H̄ and L to a smooth surface in a large multiple of that class, apply the surface index theorem, and pass to the limit.

Suppose first that both A,B have sections. We have 0≤b≤26, because L is nef and Z is effective. From g=s+1−b/2, the first inequality of (13) reads d≤3s+60−3b. Substituting d=V+s+b and then (15) gives

\[
V^2+2bV-60V-2b^2\le0.
\tag{16}
\]

If V>60, its left side is V(V−60)+2b(V−b)>0, since b≤26. Therefore V≤60. Also (9) and d=V+s+b imply d≤2(V+b).

For V≤26 this gives d≤104. For 26≤V≤60, (15) and b≤26 give

\[
d\le V+52+\frac{676}{V}
\le60+52+\frac{676}{60}
=\frac{1849}{15}<124.
\tag{17}
\]

The middle inequality follows because the displayed function is nondecreasing for V≥26. Since d is an integer, d≤123 in this case.

Finally suppose h⁰(A)=0. By (5) and β≥d/4,

\[
\epsilon=\beta-\frac{d-s}{2}
\ge-\frac d4+\frac s2.
\]

The first inequality of (14) therefore gives s≤d/12+8. The second gives

\[
d\le3s+54-6g
\le\frac d4+78-6g,
\qquad
\boxed{d\le104-8g\le104.}
\tag{18}
\]

This also includes the possibility that neither A nor B has a section. Equations (17)–(18) prove (1).

## Scope

The theorem requires the full vertex scheme to be one smooth connected curve. Smoothness supplies a smooth blowup with line rulings and locally free spinor hulls; connectedness supplies the integral-curve multiplication estimate used in (13). The proof does not handle a nonreduced curve, a singular curve, several components or an added isolated vertex scheme by silently deleting their defect terms.

The argument corrects the prior four-section caveat, establishes the missing projection dimension, and closes the smooth connected curve-base degree problem under the stated Picard and Chern assumptions. It does not prove that a general target threefold has such a quadric, or settle the original absolute Hodge-sum proposition. No new computation was needed and no unchanged calculation was rerun.
