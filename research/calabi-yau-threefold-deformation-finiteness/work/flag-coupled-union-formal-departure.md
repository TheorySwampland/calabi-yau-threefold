# A reduced polynomial family leaving the retained union

Date: 2026-10-16. Status: exact polynomial deformation over \(\mathbf Q[r,s,t]\), an actual diagonal formal arc, and a nonzero retained-union obstruction on the reduced deformation base. The generic fiber of this particular family remains reducible and singular.

## Result

The [third-order Artin departure](flag-coupled-union-cubic-departure.md) extends to a flat homogeneous family

\[
\mathscr R/\mathbf Q[r,s,t]
\]

with the central Hilbert function. Its equations have 453 nonzero tail terms in 55 parameter monomials, of maximum total parameter degree 35. The [exact certificate](flag-coupled-union-unsquared-family-calculation.py) reduces all 6821 overlapping critical pairs to zero **without truncating parameter powers**.

Put \(B=\mathbf Q[[r,s,t]]\). The completed locus in this family on which the retained degree-23 quotient \(N=R/J\) lifts is precisely

\[
\boxed{\ \operatorname{Spf} B/(rst).\ }
\tag{1}
\]

In particular, the diagonal substitution \(r=s=t=\tau\) gives a flat algebraic family over \(\mathbf Q[\tau]\) and a formal arc over \(\mathbf Q[[\tau]]\) along which the retained quotient does not lift. Its first nonzero obstruction is \(\tau^3\).

This is a reduced-base and formal-arc result, stronger than the square-zero-parameter example. It is not a smoothing result: the [geometry calculation](flag-coupled-union-departure-geometry.md) proves that this family's generic fiber has at least five global irreducible components and a persistent singular section.

The same calculation identifies an actual global component merger. A cubic cone over \(S(1,2)\) inside the retained union and a complementary endpoint \(\mathbf P^3\), meeting in \(\mathbf P^2\), deform into the smooth quartic scroll \(S(1,1,2)\) when \(rst\ne0\). Thus the failure of the retained quotient has a concrete geometric explanation even though the whole threefold remains reducible.

## Construction beyond the Artin base

The first-order directions are

\[
r\kappa_A+s\eta+t\bigl(\zeta_A+\tfrac12\zeta_y\bigr).
\]

Their definitions and the \(rs,st,rst\) corrections are the explicit tables in the Artin-departure note. The three new self-quadratic checks have zero residual, so the \(r^2,s^2,t^2\) companions are zero. Ordinary powers must still be retained at higher orders.

All further corrections involve only \(r,s\), and all their tails lie in \((z_0,\ldots,z_{17})\). They occur on heads \(z_0z_j\) and \(xz_j\). The following alternating formulas, together with the unchanged \(t,st,rst\) terms of the Artin construction, specify the entire family. Entries are added to the central tails, and overlapping entries are summed.

| Parameter monomial | Head | Tail | Range |
| --- | --- | --- | --- |
| \(r^n s^{n+1}\) | \(z_0z_j\) | \((-1)^n z_{\lfloor(j-n)/2\rfloor}z_{\lceil(j-n)/2\rceil}\) | \(0\le n\le16,\ n+2\le j\le18\) |
| \(r^{n+1}s^n\) | \(xz_{n+1}\) | \((-1)^nAz_0\) | \(0\le n\le17\) |
| \(r^{n+1}s^n\) | \(z_0z_{n+2}\) | \((-1)^{n+1}uz_0\) | \(0\le n\le16\) |
| \(r^ns^n\) | \(z_0z_{n+1}\) | \((-1)^nz_0z_1\) | \(1\le n\le17\) |
| \(r^ns^n\) | \(z_0z_{n+2}\) | \((-1)^nuz_1\) | \(1\le n\le16\) |
| \(r^ns^n\) | \(xz_j\) | \((-1)^{n-1}Az_{j-n}\) | \(1\le n\le17,\ n+1\le j\le18\) |

The remaining \(r,s\) entries are \(z_1z_j\mapsto r uz_{j-1}\), \(3\le j\le18\), and \(ac\mapsto2su z_1\). The highest-degree entry is \(xz_{18}\mapsto-r^{18}s^{17}Az_0\). No additional \(t\)-containing correction is needed.

The ordinary recurrence constructed these coefficients through degree 35. Its next residual was zero. That finite-jet observation was followed by an untruncated polynomial reduction, rather than being used as an all-order conclusion on its own.

## Exact flatness and termination

Let \(\deg(v)\) be the accepted residual degree of an original variable, and set

\[
\ell=(0,0,-2,33,30),\qquad
\omega(v)=31+\ell(\deg v),\qquad
\omega(r)=\omega(s)=\omega(t)=1.
\]

The original variable weights range from 1 to 91. Every tail replacement preserves this positive total weight. A noncentral replacement increases parameter degree; at fixed parameter degree, the accepted central reduction order decreases. Hence reduction terminates without discarding any ordinary parameter power.

All 6821 overlapping critical pairs reduce to zero over \(\mathbf Q[r,s,t]\). Relatively prime heads satisfy the monic product criterion. The retained central standard monomials therefore form a free basis over \(\mathbf Q[r,s,t]\) in each ordinary homogeneous degree. This proves the asserted flatness and Hilbert function.

The support bounds are larger than the achieved family: quadratic corrections can have parameter degree up to 66, and critical-pair residuals can have degree up to 97. The [finite-sector analysis](flag-coupled-unsquared-finite-base.md) explains those distinct bounds. The untruncated check handles every possible residual, including those above the last correction degree.

## The formal quotient locus is exactly \(rst=0\)

Let \(\mathfrak a_B\subset B\) define the completed retained-quotient locus. Its existence as a closed formal subscheme follows from the accepted [formal quotient description](flag-coupled-union-formal-locus.md), using \(\operatorname{Hom}_R(J,N)=0\).

Every tail outside \(J\) on a head meeting \(J\) is multiplied by \(rst\). After imposing \(rst=0\), the fixed ideal \(J\) defines the constant flat quotient \(N\otimes B/(rst)\). Thus

\[
\mathfrak a_B\subset(rst).
\tag{2}
\]

The [unrestricted cubic-source formula](flag-coupled-union-cubic-direct.md) is

\[
(U_{3,A},U_{3,B},U_{3,C})=(0,\kappa_A\eta\zeta_A,0).
\]

On the present first-order directions this becomes \((0,rst,0)\). The added repeated-parameter corrections preserve \(J\) and do not remove that intrinsic obstruction. Consequently \(\mathfrak a_B\) contains an element

\[
f=rst+O(\mathfrak m_B^4).
\]

By (2), \(f=rst\,u\), where \(u\equiv1\pmod{\mathfrak m_B}\) is a unit. Hence \((rst)\subset\mathfrak a_B\), proving (1).

Along the diagonal, the pulled-back ideal is therefore exactly \((\tau^3)\). A moving flat quotient along the arc would restrict to one modulo \(\tau^4\), where its obstruction is already nonzero. Changing the moving linear ideal cannot avoid this: the quotient through second order is unique and the cubic source is its intrinsic extension obstruction.

## Consequence for the reduced deformation base

The formal arc supplies a map from an ambient versal deformation base to \(\mathbf Q[[\tau]]\). Some element of its retained-quotient ideal maps to \(\tau^3+O(\tau^4)\ne0\). Since \(\mathbf Q[[\tau]]\) is reduced, that element is not nilpotent. The retained-union locus is therefore a proper locus even on the reduced deformation base.

The particular fixed degree-23 union is thus not an all-order obstruction to global homogeneous deformation. The persistent reducible \(b\)-chart shows why this conclusion does not imply that the generic threefold becomes integral or smooth.

## Reproduction and provenance

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-unsquared-family-calculation.py
~~~

The untruncated check completed in about two seconds. Its output is retained in <code>temp/section-ring/coupled-union-ordinary-exact.json</code>; the final closed formulas and provenance are in <code>temp/section-ring/coupled-union-unsquared-family.json</code>. Promotion compared the closed formulas exactly with the already executed recurrence. The successful all-pair check was not repeated merely to promote the certificate.

## Thirty-third-batch continuation

The [parameter-torus calculation](flag-coupled-union-torus-strata.md) trivializes this family on each coordinate stratum: all fibers with \(rst\ne0\) are polarized-isomorphic, and there are at most eight fiber types. The [zero-endpoint chart](flag-coupled-union-zero-chart.md) has exactly nine components; together with the five disjoint b-open components this gives at least fourteen global components. A new [free four-parameter extension](flag-coupled-union-r0-family.md), adding only \(yB=\rho(A-x+y/2)z_0\), merges two of the nine. Its generic fiber still has at least thirteen global components and a specified three-branch node. The [negative-character secondary map](flag-coupled-union-negative-secondary.md) vanishes on the stated sixty-dimensional first-tangent sector at the central b-germ. The opposite [R18 extension](flag-coupled-union-r18-extension.md) has a nonzero ambient quartic obstruction for every allowed lower companion over the fixed three-parameter face. None is an unrestricted nonsmoothing theorem.
