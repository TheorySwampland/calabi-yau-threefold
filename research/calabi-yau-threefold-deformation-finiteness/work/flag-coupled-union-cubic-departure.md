# An actual third-order deformation without the retained union

Date: 2026-10-16. Status: an explicit flat homogeneous deformation over a nonreduced Artin base, with a nonzero third-order obstruction to carrying the retained degree-23 union. Unrestricted third-order persistence fails. The accepted unrestricted second-order persistence theorem remains valid.

## Result and scope

Let \(R\) be the integrated ring, let

\[
J=(B,C,E,z_0,\ldots,z_{18})\subset R,
\qquad N=R/J,
\]

and set

\[
D=\mathbf Q[r,s,t]/(r^2,s^2,t^2).
\tag{1}
\]

There is a flat homogeneous deformation \(\mathscr R/D\) of \(R\), with its unchanged graded Hilbert function, for which \(N\) has no flat quotient lift. In particular, no moving linear ideal carries the retained union in this deformation.

The base has vector-space basis

\[
1,r,s,t,rs,rt,st,rst.
\]

Thus \(\mathfrak m_D^4=0\) and \(rst\ne0\). This is a deformation over a **nonreduced Artin base**. It is not a formal arc, a deformation over a reduced base, or a smoothing with an integral generic fiber. It does not settle whether the relevant component can disappear along an actual formal arc.

## Convention for the equations

Write the accepted central monic equations as \(g-h_g\), where \(g\) runs through the quadratic heads. Every table below specifies an additive correction to the tail \(h_g\). An omitted entry is zero. With the notation below, the new equations are

\[
g-h_g-r\kappa_g-s\eta_g-t\zeta_g
-rs\beta_g-st\delta_g-rst\gamma_g.
\tag{2}
\]

The parameters have ordinary homogeneous degree zero. The tables therefore retain quadratic homogeneous equations in the original variables.

Put

\[
W=A+\frac12y.
\]

The three first-order directions are the accepted \(\kappa_A\), the new visible direction \(\eta\), and

\[
\zeta=\zeta_A+\frac12\zeta_y.
\tag{3}
\]

Their residual characters are respectively

\[
(17,0,-16,-1,0),\qquad
(-18,0,17,1,0),\qquad
(1,0,-1,-1,1).
\]

## Explicit corrections

The first-order tails are

| Direction | Head | Tail |
| --- | --- | --- |
| \(\kappa\) | \(xz_1\) | \(Az_0\) |
| \(\kappa\) | \(z_0z_2\) | \(-uz_0\) |
| \(\kappa\) | \(z_1z_i\), \(3\le i\le18\) | \(uz_{i-1}\) |
| \(\eta\) | \(ac\) | \(2uz_1\) |
| \(\eta\) | \(z_0z_i\), \(2\le i\le18\) | \(z_{\lfloor i/2\rfloor}z_{\lceil i/2\rceil}\) |
| \(\zeta\) | \(z_iz_{18}\), \(1\le i\le16\) | \(Wz_{i+1}\) |

The quadratic companions are

| Parameter | Head | Tail |
| --- | --- | --- |
| \(rs\) | \(z_0z_3\) | \(-uz_1\) |
| \(rs\) | \(z_0z_2\) | \(-z_0z_1\) |
| \(rs\) | \(xz_i\), \(2\le i\le18\) | \(Az_{i-1}\) |
| \(st\) | \(z_0z_{18}\) | \(Wz_1\) |

The \(rt\) companion is zero. Every correction through parameter degree two preserves \(J\), and the induced quotient is the constant quotient \(N\) over \(D/\mathfrak m_D^3\).

The cubic correction is

| Head | \(rst\)-tail \(\gamma_g\) |
| --- | --- |
| \(z_iz_{18}\), \(1\le i\le16\) | \(\tfrac12 yz_i\) |
| \(z_0z_{18}\) | \(-Az_0\) |
| \(xz_{18}\) | \(A(W-x)\) |
| \(bz_{18}\) | \(\tfrac12pT-Wv+\tfrac12yb\) |
| \(vz_{18}\) | \(Wd-Av-aT\) |

Expanded in standard quadratic monomials, these give 18, 18, and 32 linear tail terms, 19 and 2 nonzero quadratic companion terms, and 28 cubic terms. The cubic tails on \(xz_{18},bz_{18},vz_{18}\) contain terms outside \(J\).

## Flatness certificate

The [executable certificate](flag-coupled-union-cubic-departure-calculation.py) constructs (2) directly from these formulas. It does not require the intermediate candidate or feature-image JSON records.

It uses the eight standard monomials of \(D\), represented by bit masks. Products with a repeated parameter vanish. At fixed parameter degree, reduction uses the accepted decreasing central monomial order; a noncentral substitution strictly increases parameter degree, which is at most three. Reduction therefore terminates.

The certificate reduces **all 6821 overlapping critical pairs** for the new equations. Every coefficient in every parameter degree from zero through three is zero. Pairs with relatively prime heads satisfy the monic product criterion. Consequently the same standard monomials as at the central fiber form a \(D\)-basis in every homogeneous degree. This proves flatness and the unchanged Hilbert function.

The executed output is

| Check | Result |
| --- | ---: |
| Overlapping critical pairs | 6821 |
| Nonzero remainders for the complete family | 0 |
| Nonzero scalar residuals after omitting only the cubic correction | 70 |
| Parameter degree of every residual in the last row | 3 |

The last two rows verify that the cubic correction is solving an actual compatibility problem.

## Why the retained union cannot lift

The complete [unrestricted cubic-source calculation](flag-coupled-union-cubic-direct.md) gives, on its fixed tangent section,

\[
(U_{3,A},U_{3,B},U_{3,C})
=(0,\kappa_A\eta\zeta_A,0).
\tag{4}
\]

The first-order direction (3) has \(\zeta_A\)-coefficient one. Therefore its specialization to (2) is

\[
\boxed{\ (U_{3,A},U_{3,B},U_{3,C})=(0,rst,0),\qquad rst\ne0\text{ in }D.\ }
\tag{5}
\]

The new certificate also computes this directly, without substituting the final feature polynomial. Omit only \(rst\gamma\) from (2), and reduce the detecting pair \((xz_1,xz_{18})\). With the accepted normalizations \((\tfrac12,-1,\tfrac12)\), its coefficients at \(u^2z_1,A^2z_1,uaz_1\) are exactly \((0,1,0)\) times \(rst\). Its coefficient at \(yAz_1\) is \(-\tfrac12rst\).

The [cubic-source obstruction formula](flag-coupled-union-cubic-source.md) identifies these three normalized coordinates with the obstruction to extending the retained quotient once it has been straightened through order two. They are independent of the chosen quadratic companion modulo the ambient quadratic relations. All ambient relations hold in the explicit flat family, so the nonzero value (5) is an obstruction on an actual base, not an arbitrary cubic tail.

The accepted vanishing \(\operatorname{Hom}_R(J,N)=0\) makes the quotient through order two unique. A hypothetical flat quotient over \(D\) must restrict to that quotient; straightening its moving linear ideal would then require the obstruction (5) to vanish. This is impossible. The cubic correction in the table solves the ambient equations, but no choice of cubic correction or moving ideal can make the retained quotient lift.

## Why the mixed direction is needed

The unmixed triple \(\kappa_A,\eta,\zeta_A\) has all three quadratic companions but is ambient-obstructed at cubic order. It therefore does not itself furnish a departure. The [candidate calculation](flag-coupled-union-cubic-candidate-calculation.py) records that failure and a four-row ambient obstruction witness.

Adding \(\tfrac12\zeta_y\) changes the ambient cubic compatibility while leaving the union-source value in (5) unchanged. The explicit cubic correction above resolves all ambient residuals. Thus the conclusion uses the flat family (2), rather than the nonzero source of the unmixed, obstructed triple.

In the [formal retained-quotient locus](flag-coupled-union-formal-locus.md), this example shows that the ideal cutting out quotient persistence has a nonzero cubic initial part. Its containment in \(\mathfrak m^3\), established by unrestricted second-order persistence, remains valid; containment in \(\mathfrak m^4\) fails.

## Reproduction

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-cubic-departure-calculation.py
~~~

The executed certificate completed in about two seconds and saved the full tail tables and all reported counts to <code>temp/section-ring/coupled-union-cubic-departure.json</code>. The verification concerns this new Artin family; no previously accepted family certificate was rerun.

## Thirty-second-batch continuation

The Artin family has now been extended to a [free polynomial family](flag-coupled-unsquared-finite-base.md). Its [completed retained-quotient locus](flag-coupled-union-formal-departure.md) is exactly \(rst=0\), so an actual diagonal polynomial arc loses the union at cubic order. The [departure geometry](flag-coupled-union-departure-geometry.md) identifies a cubic-cone/endpoint merger into a smooth quartic scroll, while proving that the whole fiber still has at least five components and is singular. This upgrades the reduced-base and formal-arc scope of the present example without providing a full smoothing.
