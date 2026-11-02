# Gauss map and the rationally empty supporting dual patch

Date: 2026-11-01. Status: new deductions awaiting independent review. The ten-variable existence theorem is an ordinary new preprint input. The result produces full Hessian rank and a rationally empty real patch of the dual variety; it does not establish a localized counting asymptotic or a rank-nine bound.

## Result

Let \(Z\) be an accessible canonical core with \(n=\rho(Z)\ge10\), let \(F\) be its intersection cubic, and put

\[
Y=\{F=0\}\subset\mathbf P^{n-1}_{\mathbf Q}.
\]

Write \(Y^*\subset(\mathbf P^{n-1})^*\) for the projective dual and

\[
\gamma:Y_{\mathrm{sm}}\longrightarrow Y^*,
\qquad [x]\longmapsto[\nabla F(x)]
\]

for the Gauss map. Then:

* \(Y(\mathbf Q)\) is Zariski dense, although it contains no rational projective line.
* The dual has dimension \(n-2\), and \(\gamma\) is birational over \(\mathbf Q\).
* The Hessian of \(F\) has full rank \(n\) on a dense open subset of \(Y\). Every smooth real open patch of the actual projectivized nef boundary meets this subset and the common birational smooth locus of the two Gauss maps.
* There is a nonempty smooth real open patch \(\mathcal O\subset Y^*(\mathbf R)\), consisting of supporting hyperplane directions of the nef cone, such that
  \[
  \boxed{\mathcal O\cap Y^*(\mathbf Q)=\varnothing.}
  \tag{1}
  \]

A smaller compact subset of \(\mathcal O\) has positive projective distance from every rational point of the entire dual variety. This gives geometric exclusion of stationary directions for rational frequencies on the dual, when the real support is chosen sufficiently small. The low-oscillation arithmetic estimate remains unresolved.

## Rational point and Zariski density

The factor-sector bounds in [core-cubic-rank.md](core-cubic-rank.md) make \(Y\) geometrically integral and nonconical in the present range. The same note excludes rational singular points. The new [null-line theorem](core-null-line.md) gives

\[
Y\text{ contains no projective line defined over }\mathbf Q
\qquad(n\ge9).
\tag{2}
\]

[Bonolis–Browning–Glas–Wang, *The Artin–Davenport conjecture on cubic forms*, arXiv:2610.08226v2, main theorem](https://arxiv.org/html/2610.08226v2#S1), revised 2026-10-14, supplies a nonzero rational zero of every cubic in at least ten variables. Applied after clearing denominators, it gives \(Y(\mathbf Q)\ne\varnothing\). This input is used only for existence, with no claim about the real component containing that point.

The rational point is smooth because \(Y\) has no rational singular point. [Kollár, *Unirationality of cubic hypersurfaces*, Theorem 2 in the arXiv version](https://arxiv.org/pdf/math/0005146#page=1) applies to an irreducible cubic of dimension at least two over a perfect field, provided it is not a cone. It gives unirationality from a rational point; the theorem includes the possibly singular case. A dominant rational parametrization over \(\mathbf Q\) makes \(Y(\mathbf Q)\) Zariski dense, since rational points are Zariski dense in affine or projective space.

This density permits a rational point to be chosen in any specified nonempty Zariski-open subset of \(Y\). It does not put a rational point in a prescribed real open subset.

## Linear Gauss fiber and rational descent

The projective differential-geometric inputs are [Griffiths–Harris, *Algebraic geometry and local differential geometry*, Annales scientifiques de l'École Normale Supérieure 12 (1979), (2.10), printed pp. 388–389](https://www.numdam.org/article/ASENS_1979_4_12_3_355_0.pdf#page=35), and [§3(b), (3.12)–(3.14), printed p. 397](https://www.numdam.org/article/ASENS_1979_4_12_3_355_0.pdf#page=44). On the constant-rank smooth locus, a Gauss fiber is open in a projective linear space. Their duality calculation identifies its closure with the annihilator of the tangent space to the dual. In the zero-defect case the calculation explicitly makes the dual Gauss map the inverse.

Let

\[
\delta=(n-2)-\dim Y^*
\]

be the generic fiber dimension. Choose a rational point \([x]\in Y_{\mathrm{sm}}\) in the nonempty Zariski-open locus where the generic fiber description applies and \(\lambda:=\gamma([x])\) is smooth on \(Y^*\). This is possible by the preceding density. The normal direction \(\lambda\) is rational.

If \(\widehat{Y^*}\) denotes the affine cone over the dual and \(\widetilde\lambda\) is a nonzero rational representative, biduality identifies the closure of the Gauss fiber with

\[
L_\lambda
=\mathbf P\!\left(
\bigl(T_{\widetilde\lambda}\widehat{Y^*}\bigr)^\perp
\right)
\subset Y.
\tag{3}
\]

It has projective dimension \(\delta\). The tangent space in (3) is defined by rational linear equations: both the dual variety and its chosen smooth point are defined over \(\mathbf Q\). Thus \(L_\lambda\) is a projective linear space defined over \(\mathbf Q\), rather than merely a Galois-conjugate collection of geometric linear spaces.

If \(\delta>0\), this space contains a rational projective line, contradicting (2). Therefore

\[
\boxed{\delta=0,\qquad \dim Y^*=n-2.}
\tag{4}
\]

The dual is now a hypersurface. The same duality calculation gives a rational inverse to \(\gamma\), namely the Gauss map of \(Y^*\). More explicitly, choose a rational homogeneous defining equation \(G\) of the geometrically integral dual hypersurface. On suitable nonempty smooth open subsets,

\[
\gamma^{-1}([\lambda])=[\nabla G(\lambda)].
\tag{5}
\]

The two maps and their inverse identities are defined over \(\mathbf Q\); hence \(\gamma\) is birational over \(\mathbf Q\).

## Full Hessian rank

There is a direct identity relating the Gauss differential to the full affine Hessian. Work over a characteristic-zero extension field \(k\). At a nonzero smooth zero \(x\) of \(F\), put

\[
g=\nabla F(x),\qquad B=\operatorname{Hess}F(x).
\]

Euler's identities give

\[
Bx=2g,\qquad g\cdot x=0.
\tag{6}
\]

Since \(B\) is symmetric, every vector \(w\in\ker B\) lies in \(g^\perp\). The projective tangent and Gauss differential are

\[
T_{[x]}Y=g^\perp/kx,
\qquad
d\gamma_{[x]}([v])=[Bv]\pmod{kg},
\]

with the same formulas over any extension field. If \(Bv=cg\), subtracting \((c/2)x\) puts \(v\) in \(\ker B\). Conversely every vector in \(\ker B\) gives an element of the differential kernel. Since \(x\notin\ker B\), this identifies

\[
\ker d\gamma_{[x]}\simeq\ker B,
\qquad
\dim\ker d\gamma_{[x]}=n-\operatorname{rank}B.
\tag{7}
\]

Characteristic zero makes the generic differential rank equal to the dimension of the image. Equations (4) and (7) therefore give

\[
\boxed{\det\operatorname{Hess}F|_Y\not\equiv0.}
\tag{8}
\]

Thus the conclusion is full Hessian rank \(n\), rather than merely rank at least \(n-1\). It concerns a dense open subset of the cubic; no assertion that every boundary point has full rank is needed.

## Supporting dual patch

The retained core geometry supplies a nonempty smooth real open patch of \(Y\) whose representatives lie on the actual nef boundary. Every smooth real open patch of a geometrically integral variety is Zariski dense. We may therefore choose a boundary point \([p]\) inside the full-Hessian-rank locus and the common birational smooth open subset from (5).

Shrink around it to a real open boundary patch \(\mathcal U\) on which \(\gamma\) and its inverse identify \(\mathcal U\) with a real open patch

\[
\mathcal O=\gamma(\mathcal U)\subset Y^*_{\mathrm{sm}}(\mathbf R).
\tag{9}
\]

At a smooth point of the boundary of a convex cone, the tangent hyperplane is supporting. Here it is the hyperplane with normal \(\nabla F(p)\), because the actual local boundary is the smooth zero sheet of \(F\). The appropriate sign of this functional is nonnegative on the nef cone. Thus (9) consists of supporting directions.

If \([\lambda]\in\mathcal O\) were rational, formula (5) would make \(\gamma^{-1}([\lambda])\) a rational point of \(\mathcal U\). One sign of a rational representative would then be a nonzero rational nef boundary class. The core condition excludes this. This proves (1).

Fix any metric on real projective space and a compact subset \(\mathcal O_0\subset\mathcal O\). The set \(Y^*(\mathbf R)\setminus\mathcal O\) is closed in compact projective space and is disjoint from \(\mathcal O_0\). Consequently

\[
\operatorname{dist}\bigl(\mathcal O_0,Y^*(\mathbf Q)\bigr)
\ge
\operatorname{dist}\bigl(\mathcal O_0,Y^*(\mathbf R)\setminus\mathcal O\bigr)
>0.
\tag{10}
\]

If the latter set is empty, there are no rational dual points and the assertion is vacuous. In the present situation the birational map and rational-point density also show that rational dual points exist elsewhere.

In particular, take a sufficiently small ambient projective neighborhood of \(\gamma([p])\) whose intersection with the dual lies in \(\mathcal O\). Continuity of the gradient permits a sufficiently small affine neighborhood of a nonzero representative \(p\), with compact closure, on which all gradient directions remain a positive projective distance from \(Y^*(\mathbf Q)\). Hence no rational frequency lying on the dual can be parallel to a gradient on that support. This is a uniform geometric separation statement, including for nearby support points off \(\{F=0\}\).

## Scope

The proof uses the ten-variable theorem to obtain one rational point, then uses unirationality only for Zariski density. It does not assume real density of rational points. The absence of rational projective lines turns that Zariski density into nondefectivity, and biduality transfers the actual boundary obstruction to a real patch of the dual.

The resulting support separation is useful for oscillatory terms whose stationary equation requires a rational dual frequency parallel to the gradient. It does not supply cancellation in the low-oscillation range, where absence of a stationary point alone need not give a useful power saving. No complete localization of the Bonolis–Browning–Glas–Wang argument, no bound \(\rho(Z)\le9\), and no ample Cartier degree bound follow here.
