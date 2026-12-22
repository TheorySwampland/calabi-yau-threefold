# The shared curve class and simultaneous common-point bounds

Date: 2026-10-28. Status: new deductions at the retained actual-kernel scope, awaiting independent review. The quantitative theorem below requires \(b\ge2\); the genus-two case is kept separate.

## Result

Retain the actual nodal ideal-kernel equivalence and bounded parameter sector of [the source-presentation theorem][source]. Its ordinary transposed curves \(D_x\subset Y\) have common numerical class \(\gamma\), arithmetic genus \(b+1\), and

\[
H\gamma=d\le K,\qquad 1\le b\le49,
\tag{1}
\]

in the supplied bounded family of parameter polarizations \((Y,H)\). The parameter space of these curves is an open subset of the three-dimensional source \(X\), and its map to the Hilbert scheme is an open immersion.

**Theorem.** If \(b\ge2\), then for every real nef divisor class \(A\) on \(Y\),

\[
\boxed{A^3\le8(A\gamma)^3,\qquad
H^2A\le18(H\gamma)^2(A\gamma).}
\tag{2}
\]

In particular \(\gamma\) is strictly positive on every nonzero real nef class, with a uniform quantitative comparison in the original \(H\)-marking.

Every common point \(x\) of the original family, including one whose gradient degeneracy scheme is not codimension two, has a nef line bundle \(L_x\) satisfying

\[
L_x\gamma=2b.
\tag{3}
\]

Thus, for \(b\ge2\),

\[
\boxed{H^2L_x\le36bK^2.}
\tag{4}
\]

All common-point complexes are consequently bounded in the original parameter frame by the Quot argument of [the whole-point-family note](point-object-moduli.md#all-common-point-complexes-are-bounded). This addresses simultaneous displacement, rather than bounding each \((Y,L_x)\) after a separately chosen automorphism.

The theorem does not bound the divisorial supports at noncommon points. The remaining point-object issue for \(b\ge2\) is the low-dimensional tangent-image sector identified in [the excess-fiber note](source-excess-fiber.md). The case \(b=1\) is not included in (2)–(4).

## The two projections retain different roles

Write \(p:\mathcal Z\to X\) for the transposed projection and \(e:\mathcal Z\to Y\) for the original flat family. The latter is flat with connected reduced nodal curve fibers \(C_y\), smooth in general, at every parameter \(y\).

The companion [quotient-fiber note](kernel-quotient-fiber.md) proves that a general transposed curve is smooth and integral. Its argument uses normality of the integral lci incidence fourfold and the three-dimensional Hilbert tangent space; it does not add smoothness of the transposed family as a new hypothesis.

Shrink to a nonempty open \(T\subset X\) such that

\[
p:\mathcal Z_T\to T
\]

is a smooth projective family of smooth integral curves. We can also arrange that \(e\) is smooth on all of \(\mathcal Z_T\). Indeed, the relative singular locus of the original nodal family is proper with finite fibers over its discriminant in \(Y\), so its dimension is at most two. Its proper image in the three-dimensional \(X\) can be removed.

For general \(y\in Y\),

\[
e^{-1}(y)\cap\mathcal Z_T=C_y\cap T
\tag{5}
\]

is a nonempty open subset of a smooth integral curve. This controls the family of transposed curves through \(y\). It is stronger than merely specifying a covering collection of curve cycles.

One other consequence of flatness will be used. For every fixed closed subset \(W\subset Y\) of codimension at least two,

\[
\dim e^{-1}(W)\le\dim W+1\le2.
\tag{6}
\]

Its image in \(X\) is proper. Hence a general \(D_x\) avoids \(W\) entirely. In particular, it avoids the indeterminacy locus of any fixed rational map from \(Y\).

## Ordinary two-step chains

This section concerns chains made from the smooth integral curves parameterized by \(T\). It does not replace them by boundary cycles of a compactified Chow family.

For general \(y\), let \(V_y\) be the closure of the union of the \(D_x\)'s through \(y\). By (5), the incidence defining this union is integral of dimension two. Its image cannot be a curve: otherwise the positive-dimensional family of smooth integral \(D_x\)'s through \(y\) would consist of the same curve, contradicting the injective Hilbert parameterization. Therefore

\[
V_y\text{ is an integral surface.}
\tag{7}
\]

Let the ordinary two-step relation be formed by allowing an intermediate point general in \(V_y\), and then another curve from \(T\). Either this relation dominates \(Y\times Y\), or the general reachable surface is already a generic equivalence class.

Here is the latter assertion explicitly. Over a dense open of the intermediate-point space, the fibers in (5) are integral. The main component of the two-step incidence is therefore integral. If its image is not all of \(Y\times Y\), its general fiber over the first point has dimension two, since it contains the first-step surface. For a general intermediate point \(z\in V_y\), it follows that \(V_z=V_y\). Thus the algebraic family of reduced surfaces \(V_y\) defines a rational map

\[
q:Y\dashrightarrow B
\tag{8}
\]

with one-dimensional image and these surfaces as general fibers. The required generic quotient is supplied by [Lehmann, *On Eckl's pseudo-effective reduction map*, Theorem 3.1](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/psefreduction.pdf): the parameter map is flat with irreducible fibers, and evaluation is open. Both hypotheses hold for the chosen \(\mathcal Z_T\). Equivalently one can use the rational map to the Chow space of the generic reduced images \(V_y\). The image is not a point, since \(y\in V_y\) and one fixed surface cannot contain a dense open of \(Y\). No properness or almost-holomorphicity of (8) is claimed.

**Lemma.** If (8) occurs, then \(b=1\).

**Proof.** The general \(D_x\) is contained in a general fiber of (8). By (6), it avoids the indeterminacy locus. Shrinking the open domain and the base, the morphism \(q\) is smooth near the whole general \(D_x\). Its parameter value defines a dominant rational map \(T\dashrightarrow B\), regular and submersive at a general \(x\).

Let \(F\) denote the fiber surface near \(D=D_x\). Since \(q\) is smooth there, its normal line along \(D\) is trivial. Adjunction and \(K_Y=0\) give

\[
0\longrightarrow\omega_D
\longrightarrow N_{D/Y}
\longrightarrow\mathcal O_D\longrightarrow0.
\tag{9}
\]

The map \(H^0(N_{D/Y})\to H^0(\mathcal O_D)\) is surjective: under the Hilbert Kodaira–Spencer isomorphism its value on an actual parameter direction is the nonzero derivative of \(T\to B\). Since the point-family equivalence gives \(h^0(N_{D/Y})=3\), (9) yields

\[
3=h^0(\omega_D)+1=g(D)+1=b+2.
\tag{10}
\]

Hence \(b=1\). \(\square\)

Consequently, when \(b\ge2\), two ordinary smooth integral curves connect a general ordered pair of points of \(Y\), through the dominant component of the ordinary chain incidence. This is the chain statement needed below.

The distinction from the closed Chow relation matters. Special boundary cycles can connect generic surface leaves through a bad locus even when ordinary two-step reach remains a surface. Equation (10), rather than an assertion that compactified chain-connectivity automatically bounds ordinary chain length, excludes that possibility for \(b\ge2\).

## Multiplicity propagation along one smooth moving curve

The following lemma is independent of the Calabi–Yau assumptions.

**Lemma.** Let \(p:U\to T\) be a smooth projective family of smooth integral curves, and let \(e:U\to Y\) be a smooth evaluation map to a smooth variety. Let \(M\) be a line bundle on \(Y\), and assume its degree on every family curve is \(\delta\ge0\). If a section \(s\in H^0(Y,M)\) vanishes to order at least \(N\) at a point \(y\) of a family curve \(D\), then it vanishes to order at least \(N-\delta\) at every point of \(D\), whenever this integer is positive.

**Proof.** Let \(t\in T\) parameterize \(D\), and work over a neighborhood of \(t\). Put \(I=p^*\mathfrak m_t\), the ideal of the fiber. We prove inductively that

\[
e^*s\in I^j e^*M\qquad(0\le j\le N-\delta).
\tag{11}
\]

Given the assertion for \(j\), its leading coefficient along the fiber is a global section of

\[
M|_D\otimes\operatorname{Sym}^j(T_t^*T).
\tag{12}
\]

Choose a basis of the finite-dimensional symmetric-power factor. At the marked point over \(y\), each resulting section of \(M|_D\) vanishes to order at least \(N-j\). This follows in local smooth coordinates: every monomial of total degree below \(N\) in the pulled-back section is zero, so a coefficient of base degree \(j\) has fiber-coordinate order at least \(N-j\).

If \(j<N-\delta\), that order is greater than \(\deg M|_D=\delta\). A nonzero section on the smooth integral curve cannot have that many zeros at one point. All coefficients (12) vanish, proving the next step in (11).

Thus the pulled-back section vanishes to order at least \(N-\delta\) at every point of the fiber. A smooth evaluation map preserves the order of a function or a local section after choosing a local trivialization: its completed local ring is a formal power-series extension of the target completed local ring. The same lower bound therefore holds on \(Y\). \(\square\)

The lemma uses smooth integral moving fibers and the conormal filtration of an actual smooth family. It is not an argument for arbitrary connected reducible cycles. For example, a fixed negative component on a Hirzebruch surface can connect moving fibers while defeating a naive degree-to-volume bound; such a cycle has neither the integral-fiber zero estimate nor the family filtration used in (12).

## Volume and mixed intersection

Assume \(b\ge2\). Let \(A\) be integral nef and big, and set \(\delta=A\gamma\). Suppose \(A^3>8\delta^3\). Choose a real \(a\) with

\[
2\delta<a<(A^3)^{1/3}.
\]

Asymptotic Riemann–Roch and nef-big vanishing, or the volume asymptotic alone, give a nonzero section of \(mA\) vanishing to order at least \(N_m>2m\delta\) at a general point for sufficiently large \(m\). Indeed the dimension of sections exceeds the length \(\binom{N_m+2}{3}\) of the point jets, with \(N_m/m\to a\).

Apply the preceding lemma successively along the two ordinary curves in the dominant chain family. The multiplicity loses at most \(m\delta\) on each step. The section must therefore vanish at a general endpoint, and hence identically on \(Y\), a contradiction. This proves

\[
A^3\le8(A\gamma)^3.
\tag{13}
\]

For nef nonbig classes the inequality is immediate. Clearing denominators proves it for rational nef classes, and ample rational approximation proves it for every real nef class.

Write \(k=H\gamma>0\) and \(\delta=A\gamma\). For \(t>0\), mixed nef intersections and (13) give

\[
3tH^2A\le(H+tA)^3\le8(k+t\delta)^3.
\tag{14}
\]

If \(\delta>0\), choose \(t=k/(2\delta)\); then

\[
H^2A\le18k^2\delta.
\tag{15}
\]

If \(\delta=0\), let \(t\to\infty\) in (14). It gives \(H^2A=0\), so the nef class \(A\) is zero. Equations (13) and (15) prove (2), including quantitative strict positivity.

## Every common point has the same curve degree

Let \(x\) be any common point. Its Koszul object has

\[
\mathcal H^{-1}(A_x)=L_x^{-1},\qquad
\mathcal H^0(A_x)=E_x,\qquad
\operatorname{rk}E_x=2,\quad c_1(E_x)=-L_x.
\tag{16}
\]

The gradient-and-node argument in [the torsion-line calculation](source-point-object.md#the-torsion-line-and-its-nef-companion), applied to the whole section \(Y\to\mathcal Z\), proves that \(L_x\) is nef. A gradient minor is nonzero along any curve not contained in the node-at-\(x\) locus, while the nondegenerate node Hessian trivializes its square on the reduced node locus. The argument does not require the maximal-minor scheme to be codimension two.

The numerical class of the perfect point family is constant. At ordinary points it is the class of \(I_D\), so

\[
\operatorname{ch}_1(A_x)=0,\quad
\operatorname{ch}_2(A_x)=-\gamma,\quad
\operatorname{ch}_3(A_x)=b.
\tag{17}
\]

Since \([A_x]=[E_x]-[L_x^{-1}]\), the degree-two identity gives \(c_2(E_x)=\gamma\). A rank-two vector bundle has third Chern class zero. Hence

\[
\operatorname{ch}_3(A_x)
=\frac{-L_x^3+3L_x\gamma}{6}
-\frac{-L_x^3}{6}
=\frac12L_x\gamma.
\tag{18}
\]

This proves (3) at every common point. Applying (15) proves (4).

The effective determinant and the injection \(E_x\hookrightarrow\mathcal O_Y^3\) are also available at every common point. Thus (4), the fixed class (17), and relative Quot boundedness control all \(E_x\), all \(L_x^{-1}\), and all their degree-two extension cones. The argument is exactly the fixed-frame construction in [point-object moduli](point-object-moduli.md), now with its required degree bound supplied for \(b\ge2\).

## The remaining genus-two and noncommon boundary

For \(b=1\), equation (10) permits a rational surface-leaf quotient. The two-step argument cannot then be used without further information. The companion [quotient-fiber note](kernel-quotient-fiber.md) still proves that a nonzero nef class annihilating \(\gamma\) must come from an actual abelian-surface fibration; thus \(\gamma\) is strictly positive on the nef cone of a nonfibered \(Y\). This gives compactness of its nef slice on each fixed \(Y\), but the present note supplies no uniform compactness constant over all bounded target families in that case.

For \(b\ge2\), every common-point object is bounded. The [componentwise nonpencil theorem](source-excess-fiber.md) independently bounds all noncommon objects whose tangent system has two-dimensional image on every reduced divisorial component. The remaining noncommon possibilities have a pencil or zero-dimensional tangent image on at least one component. Equation (2) controls nef classes on \(Y\); it does not itself control the generally nonnef support divisor of such a component.

No unrestricted kernel existence, universal primitive-volume bound, or finiteness of arbitrary smooth birational models is asserted.

[source]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md
