# High-rank cubic approximation and contraction accumulation

Date: 2026-10-12. Scope: the real-to-rational nef boundary step in the high-Picard alternative. This note gives deductions from primary sources and an explicit formal obstruction. It does not prove the unrestricted Hodge bound, does not assert a new literature theorem, and does not claim a Calabi–Yau realization of the formal cone.

Scope updated: 2026-10-27. The arithmetic and wall-accumulation arguments are unchanged. The [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) supplies the missing growth input for every primitive type-III divisor. The resulting Chern-sector finiteness closes the strictly Chern-positive branch. Restoring the finite-wall input also restores the previously recorded [paired-prime elimination](chern-null-paired-elimination.md), which closes the simply connected high-rank no-small-contraction branch without strict Chern positivity.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(V=N^1(X)_{\mathbb R}\), and put

\[
n=\rho(X),\qquad C=\operatorname{Nef}(X),\qquad F(D)=D^3,\qquad c(D)=c_2(X)D.
\]

The main deductions are the following.

* For \(n\ge19\), rational points of \(F=0\) are dense near every nonzero smooth real point of \(F=0\). This assertion applies to the actual intersection cubic, including its reducible case. Its nonconicality follows from the Hodge index theorem. Wilson already used the corresponding density statement for \(n>19\) in 1989; the point here is to make its precise application and limitation explicit.
* Suppose \(n\ge19\), \(X\) has no proper algebraic fibre space structure, and \(0\ne\alpha\in C\) satisfies \(F(\alpha)=0\) and \(c(\alpha)>0\). Then every neighbourhood of the ray of \(\alpha\) meets infinitely many distinct walls of primitive birational contractions. In particular, local finiteness of those walls at even one such point would force a rational nef class with zero cube and positive Chern pairing, hence a proper fibration.
* Consequently, assume \(n>40\), there is no small extremal contraction, and \(c>0\) on all of \(C\setminus\{0\}\). Then \(X\) has a proper algebraic fibration. Otherwise the preceding accumulation argument would give infinitely many birational walls, contradicting the [Chern-sector finiteness theorem](chern-sector-contraction-finiteness.md) for every primitive divisorial contraction.
* More generally, for simply connected \(X\), the already recorded [polyhedral and paired-prime reduction](chern-null-polyhedral-reduction.md#completion-of-the-high-rank-branch) gives a proper fibration whenever \(n>40\) and there is no small extremal contraction. Its restored finite-wall input is the complete numerical bridge; its divisorial induction does not use an exhaustive smooth-centre classification.

These consequences use actual contraction geometry in addition to the numerical bridge. Strict positivity on the entire nef cone is not known to follow from high rank or from the target sequence; the last consequence handles the Chern-null case through the prior finite-cone induction. Small contractions and bounded-rank growth of the third Betti number remain separate.

## Arithmetic input

The additional hypothesis that the **projective intersection cubic is smooth** gives finiteness of every primitive type-III contraction on fixed $X$ by [smooth-cubic-type-iii-finiteness.md](smooth-cubic-type-iii-finiteness.md). Its original arithmetic proof covers normal divisors, including Du Val surfaces and elliptic base; the complete numerical bridge adds the unrestricted argument through a nef square-zero limit. No strict Chern positivity is needed for that cubic criterion. Smoothness of $X$ does not imply smoothness of its projective intersection cubic.

The [reducible-cubic theorem](reducible-cubic-contraction-finiteness.md) retains its separate proof under strict Chern positivity: relative vanishing over a possibly singular centre gives $c_2(X)E=12(1-p_a(C))\le12$ when $E^3=0$, so all type-III divisors are finite. More generally, [singular-cubic-type-iii-finiteness.md](singular-cubic-type-iii-finiteness.md) now forces a real nef low-rank singular point from any infinite type-III family, without strict Chern positivity. [Linear Hessian component finiteness](linear-hessian-contraction-finiteness.md) and [conic Hessian accumulation](conic-hessian-accumulation.md) retain their more specific normal-divisor arguments. Under global strict Chern positivity, the [sector theorem](chern-sector-contraction-finiteness.md) excludes every infinite type-III family regardless of the intersection cubic.

Write \(T(A,B,D)=ABD\), so \(F(D)=T(D,D,D)\). If a vector \(v\in V_{\mathbb C}\) satisfies \(D_vF\equiv0\), polarization gives \(T(v,-,-)=0\). For an ample class \(H\), the form \(T(H,-,-)\) is nondegenerate on \(N^1(X)\); therefore \(v=0\). Thus the intersection cubic is nonconical, also after extension of scalars. A cubic obtained by adding unused variables to a low-dimensional arithmetic counterexample cannot be the intersection cubic of a smooth projective threefold.

If \(F\) is geometrically integral, [Swarbrick Jones, *Weak approximation for cubic hypersurfaces of large dimension*, Theorem A, p. 1355](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-p.pdf) gives weak approximation on its smooth locus for \(n\ge19\). In particular, rational zeros approximate any prescribed smooth real zero, with its orientation fixed in a small affine neighbourhood.

Here is the reducible case, so geometric integrality need not be an additional assumption for the claimed real density. If a cubic irreducible over \(\mathbb Q\) becomes reducible over \(\overline{\mathbb Q}\), its geometric irreducible factors must be three conjugate linear forms. Their common kernel would make the cubic conical for \(n>3\). Consequently, in our rank range, geometric reducibility implies a factorization

\[
F=\ell Q\quad\text{over }\mathbb Q,
\]

with \(\ell\) linear and \(Q\) quadratic. A product of three linear forms, including a repeated factor, is again excluded by nonconicality. In particular, \(F\) is geometrically reduced.

Let \(A_Q\) be the symmetric matrix of \(Q\). The Hessian of \(F\) at an ample class \(H\) is a nonzero multiple of \(\ell(H)A_Q\), plus a matrix of rank at most two. Since this Hessian is nondegenerate,

\[
\operatorname{rank}(Q)\ge n-2\ge17.
\]

Rational points are dense on the rational hyperplane \(\ell=0\). A smooth real point on the other component lies on \(Q=0\) outside its vertex and outside \(\ell=0\), so the nondegenerate quotient of \(Q\) is indefinite. Its rank is at least five. The standard Hasse–Minkowski/Meyer consequence gives a smooth rational point, and projection from that point makes the quadric rational. Its smooth rational points are therefore dense in its smooth real locus. These quadratic facts are stated in the same [Jones paper, pp. 1353 and 1356](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-p.pdf). This completes the density proof for every intersection cubic in the rank range.

The historical version is explicit in [Wilson, *Calabi–Yau manifolds with large Picard number*, Invent. Math. 98 (1989), p. 143](https://gdz.sub.uni-goettingen.de/fulltext/PPN356556735_0098/00000149?_format=xml): the intersection cubic is nonconical by Hodge index, and its arithmetic treatment includes arbitrary cubics when \(\rho>19\). This note does not claim that the arithmetic observation is new.

## A local geometric criterion

The following elementary lemma isolates a sufficient condition which is weaker than global rational polyhedrality.

**Local face lemma.** Suppose the nef cone is locally rational polyhedral near a nonzero class \(\alpha\in C\) with \(\alpha^3=0\). Then arbitrarily close to \(\alpha\) there is a nonzero rational nef class \(\beta\) with \(\beta^3=0\). If \(c(\alpha)>0\), choose \(\beta\) with \(c(\beta)>0\). If \(\alpha^2\not\equiv0\), choose \(\beta^2\not\equiv0\) as well.

To prove this, use finitely many rational linear inequalities describing \(C\) near \(\alpha\), and let \(L\) be the rational linear subspace on which the inequalities active at \(\alpha\) vanish. A rational \(\beta\in L\) sufficiently close to \(\alpha\) satisfies the inactive inequalities strictly, hence is nef. For sufficiently small \(\varepsilon>0\),

\[
\delta=\alpha-\varepsilon\beta
\]

is also nef: the active equalities persist, and the other inequalities remain strict. All mixed intersections of nef classes are nonnegative. Expanding the cube gives

\[
0=\alpha^3=\delta^3+3\varepsilon\delta^2\beta
 +3\varepsilon^2\delta\beta^2+\varepsilon^3\beta^3,
\]

so \(\beta^3=0\). The final assertions follow by openness.

A rational nef class with positive Chern pairing is semiample, in numerical dimension one as well as two. See [Liu–Svaldi, *Rational curves and strictly nef divisors on Calabi–Yau threefolds*, Lemma 2.2](https://ems.press/content/serial-article-files/26684), or the rational-nef statement in the introduction of Oguiso–Peternell cited below. Thus the local face lemma produces an actual fibration when the Chern pairing is positive. It requires rational polyhedrality at the nonbig boundary itself; Wilson's local polyhedrality away from \(F=0\) does not supply that hypothesis.

## Why a nonfibred boundary forces infinitely many walls

Assume \(n\ge19\), no proper fibration exists, and \(\alpha\ne0\) is nef with \(F(\alpha)=0\) and \(c(\alpha)>0\). Work in a small conical neighbourhood \(U\) of \(\alpha\) on which \(c>0\).

First, big nef boundary points are dense in \(\partial C\cap U\). Otherwise there is a nonempty relatively open patch of \(\partial C\cap U\) contained in \(F=0\). The boundary of a full-dimensional convex cone is locally a Lipschitz hypersurface. Since \(F\) is reduced, its singular locus has real dimension at most \(n-2\). Hence that boundary patch contains a smooth point of \(F=0\). Around such a point, invariance of domain makes the patch relatively open in the smooth cubic hypersurface. Arithmetic density then supplies a nonzero rational nef class with zero cube and positive Chern pairing. Semiampleness supplies a proper fibration, contrary to the assumption.

Next suppose only finitely many distinct birational contraction walls meet a sufficiently small neighbourhood of \(\alpha\). Big nef boundary points lie on their rational supporting hyperplanes, by local rational polyhedrality and the contraction theorem for big nef faces. Density makes the entire local boundary lie on this same finite union of hyperplanes. A full-dimensional convex cone with this property is locally the intersection of the corresponding supporting halfspaces. For example, if it omitted a nearby point of the interior of that intersection, a segment from a nearby ample point to the omitted point would cross the boundary away from every listed hyperplane, which is impossible.

Thus \(C\) would be locally rational polyhedral at \(\alpha\). The local face lemma again produces a proper fibration. This proves that infinitely many distinct birational walls meet every neighbourhood of the ray.

The standard big-boundary input is stated in [Nikulin–Shokurov, *Diagram Method for 3-Folds*, §4.1, pp. 34–35](https://arxiv.org/pdf/alg-geom/9401010v2): the nef cone is locally rational polyhedral away from the intersection cubic, and its big faces are contractible. Their Theorem 0.1 supplies a nonzero real nef cubic-zero class when \(\rho>40\) and no small extremal ray exists.

This argument needs only \(c(\alpha)>0\) locally. It does not claim that positive pairing alone makes a real class effective, and it does not apply to the known fibred example in [simply-connected-real-nef.md](simply-connected-real-nef.md), because that example already has proper fibrations.

## Consequence under global Chern positivity

Now assume \(c(D)>0\) for every nonzero nef \(D\). The primary finiteness inputs in [Oguiso–Peternell, *Calabi–Yau threefolds with positive second Chern class*](https://archive.intlpress.com/site/pub/files/_fulltext/journals/cag/1998/0006/0001/CAG-1998-0006-0001-a005.pdf) are:

* Main Theorem 1, p. 154: finitely many proper algebraic fibre space structures.
* Proposition 4.1, p. 163: finitely many primitive type-II contractions, even without global Chern positivity.
* Lemma 4.2 and Proposition 4.4, pp. 164–165: bounded \(c_2(X)E\) and bounded nef value of \(E\) imply finiteness; the nef values are bounded for normal exceptional divisors.
* Remark 4.5 and Proposition 4.6, pp. 165–166: the base genera are bounded on fixed \(X\), and smooth relatively minimal type-III exceptional divisors occur only finitely often. The following remark explicitly reduces finiteness for all smooth \(E\) to bounding \(b_2(E)\).

Combine these with the preceding section. If \(\rho>40\), no small contraction exists, and no proper fibration exists, the real class supplied by Nikulin–Shokurov has positive Chern pairing. It is approached by infinitely many primitive birational walls. Type I is absent and type II is finite, so infinitely many type-III contractions would remain. The [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) and [Chern-sector theorem](chern-sector-contraction-finiteness.md) make all type-III contractions finite under the present strict positivity hypothesis. This contradiction proves the fibration consequence.

For completeness, the numerical content of the smooth case is transparent. Let \(E\to B\) be a smooth exceptional conic bundle, with \(g=g(B)\) and \(N\) singular fibres. Then

\[
E^3=K_E^2=8(1-g)-N,\qquad
e(E)=4(1-g)+N,\qquad b_2(E)=2+N.
\]

Adjunction and the tangent sequence give

\[
c_2(X)E=e(E)-K_E^2=4(g-1)+2N.
\]

Thus bounded \(N\), together with the fixed-source genus bound, would bound the Chern pairings and give finiteness by Lemma 4.2 and Proposition 4.4. These formulas explain the smooth-conic complexity that the original partial finiteness result left uncontrolled. The restored all-type-III finiteness now bounds \(N\) on this fixed strictly Chern-positive \(X\), without a separate discriminant-degree hypothesis.

All bounds here may depend on the individual \(X\); no uniform bound across varieties is needed for the fibration deduction. The finiteness result controls primitive divisorial contractions on a smooth fixed source and does not establish finiteness of small contractions or of all birational models.

## An additional restriction on a geometrically integral cubic

There is a related statement without assuming the absence of fibrations. Suppose \(F\) is geometrically integral, \(n\ge19\), and \(c>0\) globally. Then \(C\cap\{F=0\}\) has empty relative interior in the smooth real cubic locus.

Indeed, every rational point in a hypothetical open patch is semiample. There are only finitely many proper fibrations \(f_j:X\to B_j\), by Main Theorem 1 above. Each such rational class belongs to the rational linear subspace

\[
L_j=f_j^*N^1(B_j)_{\mathbb R},
\]

on which \(F\) vanishes identically. Arithmetic density would place the entire open patch in the finite union of these linear subspaces. A nonempty smooth real open patch of a geometrically integral cubic is Zariski dense in it, and an irreducible cubic cannot be contained in a finite union of proper linear subspaces. This is a contradiction.

Thus the particular strategy of finding a wall-free open cubic patch inside the nef cone cannot work in this globally strictly positive setting. The existing fibre-space finiteness theorem itself excludes such a patch. Rational nef points may still occur on lower-dimensional rational faces.

## Formal high-rank obstruction

Here is an explicit model showing why the arithmetic theorem, global Chern positivity, Hodge signature, and local rational polyhedrality away from the cubic do not by themselves eliminate wall accumulation. The rank can be arbitrarily large, and the projective cubic is smooth. This strengthens the rank-two limitation in [strict-chern-cone-gap.md](strict-chern-cone-gap.md); it does not represent contraction geometry on a variety.

Fix \(n\ge3\), write the lattice coordinates as \((x,y,z_1,\ldots,z_{n-2})\), and define

\[
T(v_1,v_2,v_3)=3x_1x_2x_3
-6\left(y_1y_2y_3+\sum_jz_{j,1}z_{j,2}z_{j,3}\right),
\]

\[
F(x,y,z)=3x^3-6y^3-6\sum_jz_j^3,\qquad c(x,y,z)=6x.
\]

Put \(r=\sqrt[3]{2}\), and for every integer \(m\ge1\) set

\[
x_m=\frac{\lfloor100\cdot4^m r\rfloor+101}{100\cdot4^m},
\qquad u_m=2^{-m},\qquad t_m=x_m-r.
\]

Then \(x_m\) and \(u_m\) are rational and

\[
4^{-m}<t_m<\frac{101}{100}4^{-m}.
\]

Define a continuous function \(g:[r,x_1]\to\mathbb R_{\ge0}\) by \(g(r)=0\), \(g(x_m)=u_m\), and linear interpolation on each interval \([x_{m+1},x_m]\). Its slopes \(a_m\) obey

\[
\frac{25}{38}\,2^m<a_m<\frac{200}{299}\,2^m.
\]

In particular, the slopes increase strictly as one moves towards \(r\), so \(g\) is concave. Since \(u_m<\sqrt{t_m}\), concavity of the square-root function gives

\[
0\le g(x)\le\sqrt{x-r}.
\]

Let \(\mathcal C\) be the cone on the compact convex set

\[
\mathcal B=\left\{(x,1,z):
r\le x\le x_1,\quad z_j\ge0,\quad\sum_jz_j\le g(x)\right\}.
\]

This is a closed, pointed, full-dimensional convex cone. All its nonzero points have \(x>0\), so \(c\) is strictly positive on its entire nonzero part, and its bounded Chern slices are compact.

For a point of \(\mathcal B\) with \(t=x-r>0\), one has \(t<1\) and

\[
x^3-2-2\sum_jz_j^3
\ge3r^2t-2g(x)^3
\ge3r^2t-2t^{3/2}>0.
\]

At \(t=0\), all \(z_j=0\). Therefore

\[
\boxed{\mathcal C\cap\{F=0\}
=\mathbb R_{\ge0}(r,1,0,\ldots,0).}
\]

The unique nonzero null ray is irrational. Its square as a trilinear class is nonzero because \(T(\alpha,\alpha,-)=(3r^2,-6,0,\ldots,0)\).

The model satisfies the further numerical properties below.

* The projective cubic is smooth over \(\mathbb C\), because its partial derivatives vanish simultaneously only at the origin. For \(n\ge3\) it is geometrically integral.
* For every lattice vector, the Riemann–Roch expression is integral:

\[
\frac{F(x,y,z)}6+\frac{c(x,y,z)}{12}
=\frac{x^3+x}{2}-y^3-\sum_jz_j^3\in\mathbb Z.
\]

* For every interior \(H\in\mathcal C\), all its coordinates are positive. The matrix of \(T(H,-,-)\) is

\[
\operatorname{diag}(3H_x,-6H_y,-6H_{z_1},\ldots,-6H_{z_{n-2}}),
\]

so the Hodge signature is \((1,n-1)\).
* All mixed triple intersections of classes of \(\mathcal C\) are nonnegative. Indeed, writing \(w=(y,z)\), the cone satisfies \(x^3\ge2\lVert w\rVert_3^3\); Hölder's inequality gives \(\sum_jw_{1j}w_{2j}w_{3j}\le x_1x_2x_3/2\).
* The cone is locally rational polyhedral away from its null ray. The supporting lines of the piecewise linear concave graph of \(g\) have rational coefficients. On any interval bounded away from \(r\), only finitely many of their inequalities are relevant. Together with \(z_j\ge0\) and \(x\le x_1y\), these give finitely many rational linear inequalities locally. At the null ray infinitely many rational walls accumulate.
* Any lattice automorphism group preserving \(\mathcal C\) and \(c\) is finite: the orbit of each chosen integral interior basis vector lies in a compact Chern slice with finitely many lattice points.

For \(n\ge19\), arithmetic approximation applies to this smooth cubic. Its rational points are dense near \(\alpha\), yet every nonzero rational point of \(\mathcal C\) has strictly positive cube. Thus even the strongest relevant arithmetic density is compatible with complete failure to find a rational nef-null direction in the designated cone.

The construction deliberately does not furnish exceptional divisors, curve classes satisfying the full contraction classification, or a complex Calabi–Yau realization. Those are precisely the additional geometric inputs needed to rule it out. In particular, an assertion about the absence of small contractions cannot be assigned to this formal cone without constructing actual contractions.

## Remaining question

Arithmetic approximation alone does not prevent infinitely many walls from approaching the nonbig nef boundary, as the formal example demonstrates. The complete numerical bridge supplies the additional divisorial geometry: under strict Chern positivity all primitive divisorial walls are finite, and with no small contraction the wall-accumulation contradiction gives a fibration.

Without strict Chern positivity, a nonfibred smooth source still has finitely many primitive divisorial walls by [the infinite-contraction fibration theorem](infinite-contraction-fibration.md) and the complete bridge. For simply connected $X$ with no small contraction, the [polyhedral reduction](chern-null-polyhedral-reduction.md) and nonbig-facet theorem make every Mori extremal ray an actual divisorial contraction in rank greater than forty. The previously recorded [paired-prime elimination](chern-null-paired-elimination.md) then excludes every nonzero nef nonbig class, contradicting the rank theorem. Thus the entire simply connected high-rank no-small-contraction branch is closed, as recorded before the finite-wall scope repair. This restoration supplies no general numerical-dimension-one abundance theorem and does not discard small walls or control bounded-Picard-rank growth with Euler characteristic tending to minus infinity.

Status: complete deductions and explicit formal construction as written, pending independent review. No repository summary was changed and no commit was made in this task.
