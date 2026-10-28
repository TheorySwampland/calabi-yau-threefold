# Primitive cone and Fano extension

Author: Lacia. Date: 2026-10-28. Status: a general persistence theorem for negative deformations, an actual primitive counterexample to negative smoothability, and a canonical Fano cap for that same example; independent review pending.

## Result

Negative-weight deformation supplies an exact algebraic extension mechanism, but smooth and canonical targets must be distinguished.

For a smooth strict polarized Calabi–Yau threefold \((X,H)\), the [graded extension note](primitive-cone-graded-extension.md) proves that an actual strictly negative-weight smoothing of the full ring \(R(X,H)\) is equivalent to a smooth projective ample extension \(X\subset W\) with normal bundle \(H\). Such an extension is automatically anticanonical Fano. More generally, an actual negative deformation to a klt affine fiber is equivalent to an anticanonical extension in a canonical Gorenstein Fano fourfold, smooth near \(X\), with the same normal bundle. In both cases

\[
-K_W=X,\qquad N_{X/W}=H,\qquad (-K_W)^4=H^3.
\tag{1}
\]

There exists a simply connected smooth strict threefold with \(\operatorname{Pic}(X)=\mathbf Z[H]\) and \(H^3=44\) for which the primitive cone has **no strictly negative-weight smoothing**. It is a smooth double cover of a suitable prime Fano threefold \(V_{22}\). The obstruction follows from a general finite-free persistence theorem proved below, rather than from checking a finite collection of extension formats.

The same degree-44 example nevertheless has an explicit **canonical Gorenstein Fano cap** with two canonical singularities. Thus it refutes universal negative smoothability and universal smooth Fano extension, but it is not an obstruction to universal canonical Fano production. The latter would already be sufficient for a boundedness argument through BAB.

The [nonextension note](primitive-cone-nonextension.md) gives the complete source chain for the actual \(V_{22}\) and its double cover, including the exact quadratic-syzygy hypothesis. No claim about arbitrary mixed-weight smoothing is made here.

## Negative graded family

Work over \(\mathbf C\). A connected positively graded ring has degree-zero part \(\mathbf C\) and no negative-degree part. Write

\[
T^1_S(M)=\operatorname{Ext}^1_S(L_{S/\mathbf C},M),
\qquad T^1_S=T^1_S(S).
\]

Here \(L_{S/\mathbf C}\) is the cotangent complex, and the subscript on \(T^1_S(M)_q\) denotes the degree of a homogeneous homomorphism.

An actual negative graded deformation of a connected positively graded ring \(R\) means a finitely generated connected positively graded base \(A\), together with a finitely generated nonnegatively graded \(A\)-algebra \(\mathscr R\), flat over \(A\), and a marked graded identification

\[
\mathscr R/A_+\mathscr R\simeq R.
\tag{2}
\]

All base parameters have strictly positive weight. Their corresponding tangent-deformation weights are negative. This is the strictly negative part of the equivariant deformation problem; weight-zero parameters are fixed at the original boundary. Positive total weights are essential in the algebraization argument below.

For an isolated cone singularity, Pinkham's compatible versal construction produces this algebraic setting on its negative part: bounded total degree makes the relevant formal homogeneous equations polynomial. The exact source and its distinction from nonpositive deformations are recorded in the graded extension note. Merely exhibiting a nonzero negative tangent vector does not exhibit a smooth fiber.

## Finite-free persistence theorem

**Theorem.** Let \(S\subset R\) be finitely generated connected positively graded \(\mathbf C\)-algebras. Suppose that \(R\) is a finite free graded \(S\)-module with homogeneous basis degrees \(b_j\geq0\):

\[
R\simeq\bigoplus_{j=1}^r S(-b_j),\qquad r>0.
\tag{3}
\]

Assume

\[
T^1_S(q)=0\qquad(q<0).
\tag{4}
\]

Every actual negative graded deformation (2) admits a graded homomorphism

\[
S\otimes_{\mathbf C}A\longrightarrow\mathscr R
\tag{5}
\]

lifting the given central \(S\)-algebra structure, and under this homomorphism

\[
\mathscr R\simeq\bigoplus_{j=1}^r
(S\otimes_{\mathbf C}A)(-b_j)
\tag{6}
\]

as a module. In particular every fiber is a faithful finite free \(S\)-algebra of rank \(r\). If the vertex of \(\operatorname{Spec}S\) is singular, no fiber of (2) is smooth, and this also obstructs a smoothing of the original vertex germ in the negative deformation locus.

### Formal lifting of the map

Finite freeness gives an exact graded coefficient calculation:

\[
T^1_S(R)_q
\simeq\bigoplus_{j=1}^r T^1_S(q-b_j)=0
\qquad(q<0).
\tag{7}
\]

For \(n\geq1\), put \(A_n=A/A_+^n\) and \(\mathscr R_n=\mathscr R/A_+^n\mathscr R\). Start with \(S\to\mathscr R_1=R\). The map \(\mathscr R_{n+1}\to\mathscr R_n\) has square-zero kernel

\[
R\otimes_{\mathbf C}J_n,
\qquad J_n=A_+^n/A_+^{n+1},
\tag{8}
\]

by flatness over \(A\). Its \(S\)-module structure is the original one, because \(A_+J_n=0\).

The obstruction to lifting a ring map through a square-zero extension is its class in \(T^1_S(R\otimes J_n)\); see the explicit equation-lifting description in [Stacks Project, Example 98.22.4](https://stacks.math.columbia.edu/tag/07YI). In the graded problem, only total degree zero occurs. Every homogeneous component of \(J_n\) has positive degree, so this obstruction uses only the negative components in (7). It vanishes. Thus the map from \(S\) lifts compatibly to every \(\mathscr R_n\).

### Algebraization by degree

This construction initially gives a compatible formal map. It gives an actual map for a separate, elementary reason. If \(m\geq0\), then

\[
(A_+^n\mathscr R)_m=0\qquad(n>m),
\tag{9}
\]

because every positive base weight is at least one and \(\mathscr R\) has no negative-degree part.

Choose finitely many homogeneous generators of \(S\). The image of a generator of degree \(m\) stabilizes in the actual vector space \(\mathscr R_m\) once \(n>m\). Its defining relations also stabilize in their fixed degrees and hold exactly, since they hold in every quotient. This gives an actual homogeneous map \(S\to\mathscr R\). Together with the existing map from \(A\), it gives (5). No approximation theorem, analytic convergence assertion, or change of grading is being substituted for this argument.

### Retention of the free basis

Lift the basis in (3) to homogeneous elements \(\widetilde e_j\in\mathscr R_{b_j}\). They define an \(S\otimes A\)-module map

\[
F:=\bigoplus_j(S\otimes A)(-b_j)
\longrightarrow\mathscr R.
\tag{10}
\]

It is surjective. Indeed, match a homogeneous element modulo \(A_+\), using the central basis. Its remainder belongs to \(A_+\mathscr R\), where each coefficient from \(A_+\) lowers the degree of the remaining \(\mathscr R\)-factor. Induction on that degree gives a lift using the same basis.

Let \(K\) be the kernel of (10). Tensoring with \(A/A_+\) remains exact on the left because \(\mathscr R\) is \(A\)-flat. The resulting central map is exactly the basis isomorphism (3), so

\[
K/A_+K=0.
\]

The module \(K\) is bounded below in degree. Graded Nakayama, or the same degree induction, gives \(K=0\). This proves (6).

### Singularity at the retained base point

For every closed point \(a\in\operatorname{Spec}A\), equation (6) makes \(\mathscr R_a\) a nonzero free \(S\)-module of rank \(r\). The map \(S\to\mathscr R_a\) is therefore faithfully flat, not just finite or dominant.

Let \(\mathfrak m=S_+\), and choose any point \(\mathfrak q\) of \(\mathscr R_a\) over \(\mathfrak m\). Such a point exists by faithful flatness. Then

\[
S_{\mathfrak m}\longrightarrow(\mathscr R_a)_{\mathfrak q}
\]

is a flat local homomorphism and hence faithfully flat. If the target were regular, regularity descent would make \(S_{\mathfrak m}\) regular; see [Stacks Project, Lemma 10.164.4](https://stacks.math.columbia.edu/tag/07NG). Therefore every point over the singular base vertex is singular.

These singularities do not escape the original germ. The closed subscheme \(\operatorname{Spec}(\mathscr R/S_+\mathscr R)\) is finite flat of rank \(r\) over \(\operatorname{Spec}A\). Its central algebra \(R/S_+R\) is finite-dimensional and connected positively graded, so its support is the original vertex alone. After shrinking an analytic representative of the deformation base, its nonempty fibers remain in any prescribed neighborhood of that vertex. This proves the local assertion and completes the theorem.

## The primitive degree-44 application

The nonextension note constructs an actual prime Fano threefold \(Y=V_{22}\), with \(A=-K_Y\), such that

\[
S=R(Y,A),\qquad T^1_S(q)=0\quad(q<0).
\tag{11}
\]

The weight \(-1\) vanishing is \(H^{2,1}(Y)=0\). The lower-weight vanishing uses quadratic generation, linear generation of the full first-syzygy module, and **at least two independent minimal quadrics**. The last condition excludes the quadric-hypersurface exception. The companion gives both the geometric source of these hypotheses and the direct polynomial-syzygy proof of the vanishing.

Choose a smooth branch divisor \(B\in|2A|\), cut out by \(f\in S_2\), and form its double cover \(\pi:X\to Y\). The source chain in the companion proves that \(X\) is smooth, strict, simply connected and has Picard rank one. The polarization \(H=\pi^*A\) satisfies

\[
H^3=44.
\]

It is primitive integrally: if \(H=kH_0\) in the torsion-free Picard group, then \(k^3\mid44\), forcing \(k=1\). Projection formula gives the full primitive ring

\[
R(X,H)=S[w]/(w^2-f),\qquad\deg w=1,
\qquad R=S\oplus S(-1).
\tag{12}
\]

The ring \(S\) is singular at its vertex. Equations (11)–(12) meet every hypothesis of the persistence theorem. Hence the primitive cone of this actual simply connected threefold admits no strictly negative-weight smoothing. By the exact extension equivalence, there is no smooth projective ample extension with normal bundle \(H\), and in particular no smooth anticanonical Fano fourfold extension with that normal bundle.

This argument does not assume that \(\operatorname{Tor}H_2(X,\mathbf Z)\) vanishes. The torsion group remains as in the integral link calculation; neither Picard rank one nor simple connectivity is used to discard it.

### A concrete normal form

For this double cover, the persistence theorem is more explicit. Using the retained basis \(1,w\), every negative graded family has, after a homogeneous change of the lifted \(w\), the form

\[
\mathscr R\simeq
(S\otimes A)[w]/(w^2-f-\ell-c),
\qquad
\ell\in S_1\otimes A_1,\quad c\in A_2.
\tag{13}
\]

To see this, express \(w^2\) in the free basis. Its coefficient of \(w\) has degree one and is zero centrally, so it lies in \(A_1\); completing the square removes it. The remaining degree-two coefficient differs from \(f\) by exactly the terms displayed in (13).

Over the fixed vertex of \(S\), the fiber equation is \(w^2=c(a)\). If \(c(a)\ne0\), there are two points, each étale-locally a copy of the singular base cone. If \(c(a)=0\), the point remains singular by the local flatness argument. This displays the obstruction without identifying absence of smoothing with absence of deformations.

## A canonical cap for the same example

The one-parameter family

\[
\mathscr U_t=
\operatorname{Spec}S[w]/(w^2-f-t),\qquad\deg t=2,
\tag{14}
\]

is an actual negative deformation. For \(t\ne0\), its only singularities are the two points over the vertex, with \(w=\pm\sqrt t\).

Indeed, the base cone is smooth off its vertex. Away from the branch locus the cover is étale. On the branch locus, \(w=0\) and \(f=-t\ne0\); the Euler derivation satisfies \(E(f)=2f\), so \(df\ne0\) there. Thus the cover is smooth off the two stated points. At those points \(2w\ne0\), so each germ is étale-locally the base cone.

The base cone is Gorenstein canonical. Its resolution by \(\operatorname{Tot}(A^{-1})\) has

\[
K_{\operatorname{Tot}(A^{-1})}
=p^*(K_Y+A)=0,
\]

and the exceptional zero section has discrepancy zero. The resolution is crepant and smooth; all further exceptional discrepancies are nonnegative. Consequently the two singularities in (14) are canonical, hence klt.

Give \(z\) degree one and define

\[
W=\operatorname{Proj}
S[w,z]/(w^2-f-z^2).
\tag{15}
\]

The divisor \((z=0)\) is precisely \(X\). The degree-one normalization in the graded extension theorem shows that \(W\) is canonical Gorenstein Fano, smooth along \(X\), with

\[
-K_W=X,\qquad N_{X/W}=H,\qquad(-K_W)^4=44.
\tag{16}
\]

Its only singularities are the two canonical points in the chart \(z\ne0\). This is an actual algebraic cap of the original primitive polarization. It is not a smooth cap, and it is not a new singularity having the same contact link as the original vertex. The frozen contact obstruction therefore causes no conflict.

The same positive construction works for a cyclic cover in general. Suppose a smooth polarized Fano threefold satisfies \(-K_Y=(r-1)aA\), with \(r\ge2\) and \(a>0\), and a smooth Calabi–Yau cyclic cover has full ring

\[
R(X,\pi^*A)=S[w]/(w^r-f),\qquad
\deg w=a,\quad f\in S_{ra}.
\]

Then \(w^r-f=t\) has \(r\) canonical base-cone singularities for \(t\ne0\), and the degree-one compactification

\[
\operatorname{Proj}S[w,z]/(w^r-f-z^{ra})
\tag{17}
\]

is a canonical Gorenstein Fano cap with normal bundle \(\pi^*A\). The Euler argument above proves smoothness away from those points. This construction does not require negative rigidity of \(S\); that condition was needed only to exclude smooth fibers for the degree-44 example.

## Why this persistence obstruction stops at smoothness

There is a structural limitation on trying to reuse the same construction with a non-klt smooth-base cone. Suppose \(S\) and \(R\) in (3) are Gorenstein, with canonical shifts \(a(S)\) and \(a(R)=0\). Finite-map duality gives

\[
\operatorname{Hom}_S(R,S)(a(S))\simeq R.
\tag{18}
\]

The homogeneous basis-degree multiset is therefore invariant under

\[
b\longmapsto-a(S)-b.
\tag{19}
\]

Its minimum is zero, with the unit giving the sole degree-zero basis vector. Hence its maximum is \(-a(S)\). If the extension has rank greater than one, that maximum is positive, so

\[
a(S)<0.
\tag{20}
\]

When \(S\) is the full section ring of a smooth polarized threefold, (20) makes that base Fano; its cone is klt. Thus the present connected Gorenstein finite-free construction cannot obtain a persistent non-klt smooth-base cone while keeping the covering ring Calabi–Yau. This explains why the degree-44 obstruction permits the canonical cap (15).

## The remaining canonical-production question

A canonical Gorenstein Fano fourfold is \(1\)-log canonical. Therefore [Birkar's BAB theorem](https://arxiv.org/abs/1609.05543) bounds its anticanonical volume in dimension four. For a cap satisfying (1), this bounds the original primitive cube \(H^3\). The bounded Fano family together with its anticanonical divisors also gives a bounded family of the smooth Calabi–Yau boundaries that actually occur this way.

The unresolved universal step is consequently weaker than smoothability:

> Does every simply connected strict Calabi–Yau threefold with primitive ample generator admit an actual strictly negative deformation of its full section cone to a klt fiber, equivalently a canonical Gorenstein anticanonical Fano cap with that normal bundle?

No answer to this statement is obtained. The degree-44 example lies on its positive side, although it has no negative smoothing. The retained high-Veronese all-conical obstruction concerns a different polarization and does not answer this primitive question.

Nor has an arbitrary smoothing been reduced to this negative locus. The Coughlan–Sano projective lifting theorem requires vanishing of positive tangent weights, and its weight-zero directions may move the polarized boundary. General normal Gorenstein cones can have affine smoothings without projective-cone smoothings; the canonical-surface example in [Coughlan–Sano, Example 2.4](https://epiga.episciences.org/5053/pdf#page=4) establishes that the unrestricted implication is false outside the Calabi–Yau-base case. No mixed-weight conclusion for the degree-44 primitive cone is inferred from it.

The original unrestricted deformation-finiteness problem remains open in this packet. The new distinction is exact: smooth-cap production fails for an actual primitive simply connected example, whereas canonical-cap production survives and remains a possible general boundedness route.
