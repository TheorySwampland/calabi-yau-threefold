# Excess-two small contraction with minimal exceptional fiber

Date: 2026-10-14.

Status: new deduction, pending review. This argument excludes general exceptional fiber dimension \(r+1\) for the component swept by minimal lifts. The later [joining-line argument](excess-two-small-contraction-exclusion.md) excludes the entire higher-degree small branch under its stated hypotheses.

## Setup

Work over \(\mathbb C\). Let \(Y\) be a smooth Fano manifold with \(\operatorname{Pic}(Y)=\mathbb ZM\), \(\dim Y=n=r+3\ge11\), and let \(E\) be an ample vector bundle of rank \(r\) with \(\det E=-K_Y\). Let \(\mathcal H\) be a minimal covering family of rational curves of anticanonical degree

\[
\ell=r+2=n-1.
\]

Put \(Z=\mathbb P_Y(E)\), with quotient convention, projection \(\pi\), and tautological class \(\xi\). Assume the established comparison divisor supports the second elementary contraction \(\varphi:Z\to T\). Thus

\[
\dim Z=2r+2,\qquad -K_Z=r\xi,\qquad l(\varphi)=r,
\]

and every minimal lift of a member of \(\mathcal H\), of \(\xi\)-degree one, is contracted by \(\varphi\). Also assume that \(\varphi\) is small and that \(\pi\) is finite on its fibers. These are hypotheses inherited from the current excess-two branch.

A general member \(f:\mathbb P^1\to Y\) of \(\mathcal H\) has one of the splitting types

\[
f^*E\simeq
\mathcal O(3)\oplus\mathcal O(1)^{\oplus(r-1)}
\quad\text{or}\quad
\mathcal O(2)^{\oplus2}\oplus\mathcal O(1)^{\oplus(r-2)}.
\]

The minimal quotients over the general member form an irreducible projective space. Take the resulting irreducible family of minimal lifts, and denote its closed evaluation locus by \(A\). It dominates \(Y\). At a general \(y\), the intersection \(A\cap\pi^{-1}(y)\) contains a linear space of dimension at least \(r-3\). Hence \(\dim A\ge n+r-3=2r\). Since \(A\subset\operatorname{Exc}(\varphi)\) and \(\varphi\) is small, equality holds and \(A\) is an irreducible exceptional component of codimension two. This also excludes the first splitting type for the general member: that type would give \(\dim A\ge2r+1\).

## Exclusion

**Proposition.** In this setup, the general fiber of \(A\to\varphi(A)\) cannot have dimension \(r+1\).

Assume otherwise, and write \(B=\varphi(A)\). Then \(\dim B=r-1\), and

\[
2\dim A-\dim B=4r-(r-1)=3r+1=\dim Z+l(\varphi)-1.
\]

This is the equality case of the fiber-locus inequality.

Höring–Novelli, *Mori contractions of maximal length*, Lemma 2.2, applies to a proper birational \(K\)-negative morphism from a smooth quasi-projective variety; elementary contraction is not needed for this lemma. It proves that the normalization of an irreducible component \(F\) of a general fiber of \(A\to B\) is projective space. The last step of its proof also identifies the pulled-back anticanonical polarization. Here it gives

\[
\nu:\mathbb P^{r+1}\longrightarrow F,
\qquad -\nu^*K_Z\equiv r\mathcal O_{\mathbb P^{r+1}}(1),
\qquad \nu^*\xi\simeq\mathcal O_{\mathbb P^{r+1}}(1).
\]

See [Lemma 2.2 and its proof, journal PDF pp. 6–7](https://math.univ-cotedazur.fr/~hoering/articles/a18-relative-cms.pdf#page=6). Normality of the original fiber is not required below.

Set \(g=\pi\circ\nu:\mathbb P^{r+1}\to Y\). This is finite onto its image, and its differential is injective on a dense open subset. Choose a general minimal-lift curve and a general marked point on it. They lie in a general fiber component \(F\) and in the locus where \(\nu\) is an isomorphism and \(dg\) is injective. Since the lift has \(\xi\)-degree one, its strict transform under \(\nu\) is a line.

Let \(u\in\mathbb P^{r+1}\) be the marked point and \(y=g(u)\). The lines through \(u\) form \(\mathbb P^r\). Their tangent directions map to the linear subspace

\[
\mathbb P(dg_u(T_u\mathbb P^{r+1}))\subset\mathbb P(T_yY).
\]

The images of nearby lines remain members of \(\mathcal H\): the original projected curve is a general free member of \(\mathcal H\), so its point in the normalized space of rational curves is smooth and belongs locally to that component alone. Also, no projected line is a multiple cover of a rational curve of smaller degree. Indeed, every rational curve on \(Y\) has anticanonical degree at least \(r\), by ampleness and the determinant of \(E\), whereas a projected line counted with its mapping degree has anticanonical degree \(r+2<2r\).

Consequently a nonempty open subset of the displayed linear \(\mathbb P^r\) consists of tangent directions to members of \(\mathcal H\), and its closure is contained in the variety of minimal rational tangents \(\mathcal C_y\). Every component of \(\mathcal C_y\) has dimension \(\ell-2=r\). Thus the component containing the chosen general tangent direction is precisely this linear \(\mathbb P^r\).

This conclusion holds for every component of \(\mathcal C_y\) at general \(y\). To justify this genericity point, the universal family of minimal lifts dominates the universal family of \(\mathcal H\). The good open locus used above is dense. Its image contains a dense open subset of the latter universal family. Over a general \(y\), the complement has dimension strictly less than the dimension \(r\) of each component of \(\mathcal H_y\), so it contains no such component. Each component therefore has a general tangent direction obtained by the construction.

Hwang, *Deformation of holomorphic maps onto Fano manifolds of second and fourth Betti numbers 1*, Theorem 1.5, says that a Picard-one Fano \(n\)-fold whose VMRT is a union of linear subspaces of dimension greater than \((n-1)/2\) is \(\mathbb P^n\). This statement has **no fourth-Betti-number hypothesis**; that additional hypothesis is used for the separate main theorem. Here

\[
r>\frac{r+2}{2}=\frac{n-1}{2},
\]

so \(Y\simeq\mathbb P^n\). This contradicts the minimal covering anticanonical degree \(\ell=n-1\), since on \(\mathbb P^n\) that degree is \(n+1\). See [Theorem 1.5, printed p. 817, and Section 2](https://www.numdam.org/article/AIF_2007__57_3_815_0.pdf#page=4). This proves the proposition.

## Fiber classification under the available Cartier polarization

There is a stronger geometric statement than the normalization result in this particular setting. Andreatta–Wiśniewski, *On contractions of smooth varieties*, Section 5.8 and Corollary 5.8.1, treats a good birational contraction from a smooth \(q\)-fold supported by \(K+(q-3)H\), with \(H\) relatively ample, and an isolated fiber of dimension \(q-2\). For \(q\ge5\), the fiber is \(\mathbb P^{q-2}\) and its normal bundle is \(\mathcal O(-1)^{\oplus2}\). See [the primary theorem, PDF p. 48](https://arxiv.org/pdf/alg-geom/9605013#page=48).

To apply it here, choose \(r-1\) general target hyperplanes first. Their pullbacks cut a smooth subvariety \(Z'\subset Z\), by the basepoint-free form of Bertini. The resulting target slice meets \(B\) in finitely many general points. Near such a point \(b\), the induced contraction on \(Z'\) has an isolated fiber of dimension \(r+1\), and

\[
\dim Z'=r+3,\qquad K_{Z'}+r\xi|_{Z'}\sim0
\]

locally over the target. Taking \(q=r+3\) in the theorem gives

\[
F\simeq\mathbb P^{r+1},
\qquad \xi|_F\simeq\mathcal O(1),
\qquad N_{F/Z'}\simeq\mathcal O(-1)^{\oplus2}.
\]

The full normal bundle has additional trivial directions along the exceptional image:

\[
N_{F/Z}\simeq
\mathcal O(-1)^{\oplus2}\oplus\mathcal O^{\oplus(r-1)}.
\]

Indeed, \(N_{Z'/Z}|_F\simeq\mathcal O^{r-1}\), and the normal sequence splits because \(H^1(\mathbb P^{r+1},\mathcal O(-1))=0\). Choosing the general target hyperplanes before selecting \(b\) is essential: Bertini with a prescribed fiber as base locus would not justify smoothness along that fiber.

## Remaining scope

The contradiction does not use \(d=M\cdot C>1\); it excludes the minimal exceptional fiber dimension whenever the stated excess-two small-contraction hypotheses hold. It makes no claim about general exceptional fiber dimension \(r+2\), for which the equality theorem no longer applies. The separate exclusion of dimension \(r+3=n\) in the \(d>1\) branch is not reproved here.

For \(d>1\), the later [joining-line argument](excess-two-small-contraction-exclusion.md) bypasses this fiber classification and excludes all small contractions in the stated branch. The following records the scope of the classification route on its own.

For the remaining dimension \(r+2\), [Occhetta, *Small contractions of smooth varieties*, Theorem 4.1, printed p. 132](https://msp.org/pjm/2003/208-1/pjm-v208-n1-p09-p.pdf#page=10), applies directly to the original contraction. Its conclusion is that the polarized normalization has Fujita \(\Delta\)-genus zero, or is singular and has a desingularization that is a \(\mathbb P^{r+1}\)-bundle over a smooth curve. Rational singularities of the original fiber component exclude the latter possibility. The sharper projective-space-or-quadric conclusion in Proposition 5.1.2 assumes a smooth fiber and an elementary contraction; its normal-bundle refinement in Theorem 5.1 additionally assumes relative generation. None of these additional hypotheses has been established here, and relative Picard rank one should not be assumed to survive a target slice.
