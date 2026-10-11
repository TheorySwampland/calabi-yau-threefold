# Section-ring obstruction and singular construction

The subsequent [projective smoothing obstruction](smoothing-obstruction.md) proves that the exact connected-sum family below is projectively smoothable only for \(r\le8\). The singular algebra remains valid, but its unbounded tail cannot provide the hoped-for smooth counterexample; the finite smaller cases remain open.

Date: 2026-10-12. Scope: the strict smooth projective Calabi–Yau threefold of [the numerical route](numerical-route.md), with an ample line bundle \(H\). This note tests whether section-ring realizability can bound the primitive ample cube in Picard rank one.

## Result

Section-ring constraints do not bound degree: an explicit infinite family of reduced, arithmetically Gorenstein projective threefolds with trivial dualizing sheaf realizes

\[
H^3=210+42r,\qquad P_H(n)=(35+7r)n^3+n,\qquad r\geq0.
\]

If a member has a projective Calabi–Yau smoothing, its hyperplane bundle automatically extends and remains very ample, and the smoothing has \(c_2\cdot H=12\); see [the polarization-extension argument](smoothing-picard.md#extension-of-the-polarization). These are actual singular schemes, not merely integer solutions of Riemann–Roch. No smoothability or Picard-rank-one assertion is established for this family.

There is also an exact obstruction to the simplest smaller construction: the seven-vertex twice-stacked sphere has all the expected ring properties, but its general deformation retains an ordinary double point. Therefore Gorensteinness, a valid Hilbert function, and even an unobstructed global deformation space do not suffice for smoothing.

## Normal generation

Write \(d=H^3\) and \(e=c_2(X)\cdot H\). The **full section ring**

\[
R(X,H)=\bigoplus_{n\geq0}H^0(X,nH)
\]

is Cohen–Macaulay and Gorenstein with canonical module \(R\): Kodaira vanishing, Serre duality and the strict Calabi–Yau vanishings give \(H^1(X,nH)=H^2(X,nH)=0\) for every integer \(n\); the graded canonical module is obtained from \(H^0(X,K_X+nH)\).

However, **very ampleness does not imply normal generation**. Unless multiplication from degree one is surjective, \(R\) is not the homogeneous coordinate ring of the embedding by \(|H|\). Consequently the standard-graded Artinian Gorenstein inequalities cannot be imposed merely from very ampleness. This distinction agrees with [Schenck–Stillman–Yuan, §1](https://arxiv.org/abs/2011.10871), which explicitly assumes projective normality. For example, smooth degree-15 Calabi–Yau threefolds in \(\mathbf P^6\) exist by [Tonoli's construction](https://doi.org/10.1090/S1056-3911-03-00371-0), and are linearly normal by [Kapustka–Kapustka, Proposition 2.1](https://arxiv.org/abs/1306.5628). Their full ring has numerator \((1,3,7,3,1)\); a standard Artinian algebra with three degree-one generators cannot have degree-two dimension seven. Thus these embeddings are not projectively normal.

There is an elementary way to recover a fixed normally generated multiple. Let \(A\) be any ample bundle and \(B=10A\), very ample by the theorem already sourced in the numerical-route note. The sheaf \(\mathcal O_X\) is 4-regular for the embedding by \(B\), since

\[
H^1(X,3B)=H^2(X,2B)=H^3(X,B)=0.
\]

Castelnuovo–Mumford regularity gives surjective products \(H^0(kB)\otimes H^0(B)\to H^0((k+1)B)\) for \(k\geq4\). Iterating four times and grouping the four degree-one factors proves normal generation of \(4B=40A\). Any section-ring argument for arbitrary ample primitive \(A\) can therefore work with \(40A\), provided it retains \(H^3=40^3A^3\) and does not confuse \(H\) with a primitive class.

## Numerical shape

Direct summation of Riemann–Roch gives, whether or not \(R\) is standard graded,

\[
\operatorname{Hilb}_{R}(t)
=\frac{1+ct+bt^2+ct^3+t^4}{(1-t)^4},
\]

\[
c=\frac d6+\frac e{12}-4=h^0(H)-4,
\qquad b=\frac{2d}{3}-\frac e6+6,
\]

and hence

\[
d=2+2c+b,\qquad e=8c+44-2b.
\]

When \(R\) is generated in degree one, a regular sequence of four general linear forms yields an Artinian Gorenstein algebra with Hilbert function \((1,c,b,c,1)\). In particular \(b\leq\binom{c+1}{2}\).

When \(H\) is very ample, smooth geometry additionally imposes \(b\geq c\), without a restriction on codimension: a general \(S\in|H|\) is canonically embedded, has \(p_g(S)=h^0(H)-1=c+3\), and satisfies Castelnuovo's surface inequality \(K_S^2\geq3p_g(S)-7\). Thus \(d\geq3c+2\). Equivalently this follows from [Kwak–Park, Theorem B](https://arxiv.org/abs/1510.03358), which gives \(d\geq3\operatorname{codim}(X)+2\) for a smooth non-uniruled threefold. Combining \(e\geq0\) with the formulas only gives \(b\leq4c+22\); all these bounds allow \(c\to\infty\).

For the formal ray in the numerical-route note, \(d=6k,e=12\), the numerator is

\[
(1,k-3,4k+4,k-3,1).
\]

For \(k\geq14\), it even satisfies the SI condition: the first half-difference is \((1,k-4,3k+7)\), and

\[
3k+7\leq\binom{k-3}{2}.
\]

The following explicit construction avoids relying on a general realization theorem for SI sequences.

## Explicit singular family

Let \(C_n\) denote the boundary complex of the cyclic four-dimensional polytope with \(n\geq5\) vertices. Its tetrahedral facets are unions of two disjoint edges in a cyclically ordered \(n\)-gon. There are \(n(n-3)/2\) such facets, every pair of vertices is an edge, and direct conversion from its face numbers gives

\[
h(C_n)=\left(1,n-4,\binom{n-3}{2},n-4,1\right).
\]

For two triangulated 3-spheres, form their connected sum by deleting one tetrahedral facet from each and identifying their four boundary vertices. This is again a triangulated 3-sphere. If the input \(h\)-vectors are \((1,c_i,b_i,c_i,1)\), the result has

\[
h(K_1\#K_2)=(1,c_1+c_2,b_1+b_2,c_1+c_2,1).
\]

Indeed vertex and edge counts obey \(f_0=f_{0,1}+f_{0,2}-4\) and \(f_1=f_{1,1}+f_{1,2}-6\); substituting \(h_1=f_0-4\) and \(h_2=f_1-3f_0+6\) proves the formula. The tetrahedron count drops by two. For the algebraic connected-sum interpretation, see [Matsumura–Moore, Theorem 3.5](https://arxiv.org/abs/1112.0157).

Take

\[
K_r=C_{12}\#C_{12}\#C_{12}\#C_{12}
\#\underbrace{C_{11}\#\cdots\#C_{11}}_{r\text{ copies}}.
\]

Since \(h(C_{12})=(1,8,36,8,1)\) and \(h(C_{11})=(1,7,28,7,1)\),

\[
h(K_r)=(1,32+7r,144+28r,32+7r,1).
\]

The ring \(R_r=\mathbf C[x_v:v\in K_r]/I_{K_r}\), where \(I_{K_r}\) is generated by squarefree nonfaces, is reduced and standard graded. The sphere condition makes it Gorenstein of dimension four, with canonical module \(R_r\). Consequently \(Z_r=\operatorname{Proj}R_r\subset\mathbf P^{35+7r}\) is a reduced union of \(210+42r\) coordinate \(\mathbf P^3\)'s, has trivial dualizing sheaf and \(H^1(\mathcal O_{Z_r})=H^2(\mathcal O_{Z_r})=0\). These sphere-to-scheme facts and their smoothing consequence are given in [Christophersen–Ilten, §1.1 and Proposition 2.1](https://arxiv.org/abs/1102.4521).

Its Hilbert polynomial is exactly

\[
P_{Z_r}(n)=(35+7r)n^3+n.
\]

Thus this infinite family realizes a subsequence \(k=35+7r\) of the earlier arithmetic ray at the level of actual reduced projectively Gorenstein schemes. It does not assign a Chern class to the singular scheme: the number 12 here is the \(c_2\cdot H\) that any smooth Calabi–Yau smoothing would have by its unchanged Hilbert polynomial.

The direct facet calculation in [section-ring-calculation.py](section-ring-calculation.py), executed with `uv run`, gives:

| \(r\) | \(f_0\) | \(f_1\) | \(f_2\) | \(f_3=d\) | \(h_1\) | \(h_2\) |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 36 | 246 | 420 | 210 | 32 | 144 |
| 1 | 43 | 295 | 504 | 252 | 39 | 172 |
| 2 | 50 | 344 | 588 | 294 | 46 | 200 |
| 3 | 57 | 393 | 672 | 336 | 53 | 228 |

Every triangular face in these calculations belongs to exactly two tetrahedra. The all-\(r\) proof is the connected-sum formula, rather than extrapolation from the table.

## Exact failure of simple stacking

Start instead with the boundary of a four-simplex and repeatedly subdivide a tetrahedral facet by a new vertex. The resulting stacked spheres have \(h=(1,c,c,c,1)\) and degree \(3c+2\). The first two cases smooth to a quintic and a \((2,4)\) complete intersection. The next case, \(c=3\), fails.

[Fausk, Theorem 3.3.2 and §3.4](https://arxiv.org/abs/1205.4871) computes the versal deformation of that seven-vertex sphere, whose ideal can be written

\[
I=(x_5x_7,x_4x_7,x_4x_6,x_1x_2x_3x_6,x_1x_2x_3x_5).
\]

Every general deformation is given by the principal Pfaffians of a skew matrix

\[
M=\begin{pmatrix}
0&g_1&g_2&\ell_1&\ell_2\\
-g_1&0&g_3&\ell_3&\ell_4\\
-g_2&-g_3&0&\ell_5&\ell_6\\
-\ell_1&-\ell_3&-\ell_5&0&0\\
-\ell_2&-\ell_4&-\ell_6&0&0
\end{pmatrix},
\]

where the \(g_i\) are cubic and the \(\ell_i\) are linear. The Pfaffian generators have degrees \((2,2,2,4,4)\) and the resolution's final shift is 7, so the missing matrix entry would have degree \(7-4-4=-1\); its zero is forced. The three quadratic Pfaffians impose rank at most one on a \(2\times3\) matrix of linear forms. Its projective variety is the cone over \(\mathbf P^1\times\mathbf P^2\). The two remaining Pfaffians force the Calabi–Yau threefold through the cone vertex; generically it is an ordinary double point there. Fausk proves that these are versal deformations, so the original scheme is nonsmoothable.

The local node itself admits a smoothing. Its parameter cannot be induced by the available global deformation: Fausk also computes the global-to-local map to the node's \(T^1\) as zero. This is a precise global smoothing obstruction, rather than failure of Hilbert-function integrality. It prevents an inductive argument that assumes each additional stacking can preserve smoothness; it does not establish nonsmoothability of every larger stacked sphere or of the separate family \(K_r\).

## Construction limit

The familiar fixed-format constructions do not provide an unbounded sequence. For a complete intersection in \(\mathbf P^{c+3}\), adjunction gives \(\sum_i(d_i-1)=4\), so after eliminating linear equations \(c\leq4\). The all-linear \(7\times7\) Pfaffian case has degree 14. The degree-21 Huneke–Ulrich construction in \(\mathbf P^8\) has numerator \((1,5,9,5,1)\), hence \(c_2\cdot H=66\); [Schenck–Stillman–Yuan, §3.1](https://arxiv.org/abs/2011.10871) obtains it from the six quadratic entries of \(Yx\) and the cubic Pfaffian of a \(6\times6\) skew matrix \(Y\), followed by twelve general linear sections of its fifteen-dimensional projective variety. Increasing the matrix size changes regularity and does not keep a Calabi–Yau threefold in this construction.

The recent [Kapustka–Rampazzo–Samal preprint, §§1–2](https://arxiv.org/abs/2609.20704) identifies the degree-21 family and a degree-33 Grassmannian family as Picard-rank-one families with \(h^{2,1}=52\). Their distinct degrees illustrate why a fixed Hodge pair does not identify the integral cubic, but provide two examples rather than an unbounded family. The word “last” in that paper concerns a proposed list of double-mirror pairs, not a theorem classifying all rank-one Calabi–Yau threefolds.

## Remaining geometric question

For the explicit \(Z_r\), the missing assertions are the existence of a component of the deformation space meeting the smooth locus and the Picard rank of its smooth member. Ring-theoretic Gorenstein realizability has now been separated from these assertions by an actual construction.

The smoothing's Hodge numbers also obey a useful necessary condition from the new [Kanazawa preprint, version 2, Theorem 5.3](https://arxiv.org/html/2609.17513v2). For very ample \(H\), that result implies \(e_{\mathrm{top}}+6(c_2\cdot H)>0\) whenever \(c_2\cdot H>0\). In this family any rank-one smoothing would therefore satisfy

\[
2-2h^{2,1}>-72,\qquad h^{2,1}\leq36.
\]

This is a cited external geometric constraint, not a consequence of the Stanley–Reisner calculation. It permits unbounded degree but forces a putative rank-one smoothing to have uniformly small abstract deformation dimension.

The [specialization calculation](smoothing-topology.md) adds the lower bound \(h^{2,1}\ge1\): every projective CY smoothing of a triangulated-3-sphere central fiber has maximal nilpotent monodromy after finite base change. It also identifies \(\rho-1\) with the dimension of degree-two vanishing cycles. Thus the rank-one range is precisely restricted to \(1\le h^{2,1}\le36\) by the currently established inequalities, without an existence claim for any value in that range.

The affine chart at a coordinate vertex \(v\) of \(Z_r\) is the Stanley–Reisner affine scheme of \(\operatorname{link}_{K_r}(v)\): setting \(x_v=1\) kills nonneighbors, while the surviving nonfaces are exactly the nonfaces of the link. The subsequent [local calculation](section-ring-local.md) proves that every such link is a stacked 2-sphere and explicitly smooths its affine scheme to \((\mathbf C^*)^3\). Thus unrestricted local nonsmoothability cannot exclude this family. Those particular torus families cannot themselves glue into a smooth projective CY family: one torus chart would make its smooth fiber rational, contradicting the existence of a holomorphic top form; see [the gluing obstruction](toric-chart-obstruction.md). This does not exclude other affine deformations.

The first-order global-to-local image has only nonpositive cotangent degrees, but the [explicit all-order projective family](section-ring-global.md) produces a nonzero positive local class at second order. Hence polarization does not impose the proposed all-order nonpositive restriction. A smoothing argument must instead determine which compatible combinations of local parameters yield an everywhere smooth projective fiber. General-cone results for smooth K3 surfaces cannot be transferred to these reducible vertex-link schemes without an additional argument.

That particular all-order family retains monomial equations and has [no integral fiber](section-ring-global.md#persistent-monomial). More generally, any actual smoothing of \(Z_r\) would have a nonterminal total space along a specified double plane, by [first-order vanishing](smoothing-topology.md#forced-thickness-on-one-double-surface). The [smoothable cube counterexample](smoothing-zappatic.md) shows why this cannot be promoted to nonsmoothability through the unweighted Zappatic inequality.

For the smaller connected sum \(C_6\#C_6\), a [compatible determinantal family](section-ring-compatibility.md) does remove the monomials and the gluing quartic simultaneously, and smooths to four quadrics in \(\mathbf P^7\). The construction does not iterate to the large cyclic blocks. For \(K_r\), the [affine monodromy argument](smoothing-affine.md) instead proves \(r\le8\) under the stated Gross–Siebert degeneration hypotheses with the original unit-tetrahedron strata. This is an all-order restriction within that subclass, not an obstruction to arbitrary projective smoothings.

The next [Huneke–Ulrich construction](section-ring-hu.md) gives an actual projective smoothing of \(C_6\#C_7\), with degree 21, \(c_2H=66\), and Hodge numbers \((1,52)\). Its finite saturation certificates permit a higher-order perturbation into the smooth format. The [general unprojection presentation](section-ring-unprojection.md) provides an algebraic continuation, but a compatible deformation of its center and Hom generator is still needed for further smooth fibers.

There are also two precise constraints on a hypothetical smoothing. Its very ample class with \(c_2\cdot H=12\) [forces finite fundamental group](quotient-polarization.md), independently of Picard number. Its Picard number is given by the [total-space divisor-class criterion](smoothing-picard.md#exact-divisor-class-criterion). The central equality \(\operatorname{Pic}(Z_r)=\mathbf Z[H]\) is insufficient: the same note constructs a different Stanley–Reisner 3-sphere whose central Picard group is \(\mathbf Z\), but which smooths to a CY with Picard number four.

If the smooth fiber has rank one, the [integral specialization calculation](smoothing-integral.md) further forces the image of \(c_2\) in degree-four vanishing cycles to have order divisible by \(7(r+5)/\gcd(r+5,2)\). This holds even for a divisible hyperplane class. Actual Veronese-quintic SR smoothings have unbounded analogous torsion, so this necessary condition needs additional geometric input before it can exclude the candidate sequence.

Primitivity can be removed as an additional arithmetic issue on a subsequence: if \(r=p-5\) for any prime \(p\geq5\), \(p\ne7\), then \(d=42p\) is squarefree. Any smooth fiber with this polarization has primitive \(H\), since divisibility \(H=mA\), \(m>1\), would require \(m^3\mid d\). This does **not** prove that its Picard number is one. If Picard-rank-one smoothings exist for infinitely many such \(r\), they refute the input finiteness proposition by the primitive-degree invariant. No such smoothings have been produced here.

There are now [quadratic Koszul singular realizations](low-chern-ring.md) of the same low-Chern numerical ray, so imposing those algebraic properties does not exclude it. The [toric face calculation](toric-polarization.md) excludes an inherited anticanonical realization from any reflexive four-polytope. In contrast, an [actual rigid quotient threefold](low-chern-polarization.md) has very ample degree tending to infinity with Chern intersection twelve. That example has rank four and supplies no new deformation class; rigidity prevents it from smoothing these sphere schemes. A general degree bound based only on the Chern intersection is therefore unavailable.

The [order-32 four-quadric quotient](rank-one-quotient.md) also realizes a smooth, normally generated rank-one point on the low-Chern ray, with degree \(108\) and \(h^{2,1}=3\). Its embedding class is three times a primitive class of cube four. It gives neither a degree in the \(210+42r\) sequence nor an unbounded primitive-degree family.
