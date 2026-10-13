# A bounded branch divisor for the characteristic cover

Date: 2026-10-14. Status: a coarse global bound for a divisor containing the branch locus of any cover selected by the two principal symbols. The construction permits a nonreduced generic complete intersection and arbitrary special fibers. It does not control the singularity of the resulting foliation or prove bounded primitive degree.

Subsequent result (2026-10-14): [finite-characteristic termination](primitive-characteristic-termination.md) bounds the primitive coprime-symbol branch without controlling the characteristic foliation. The branch estimate below is a separate refinement and is not an assumption of that bound.

## Setting

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\), and let \(H\) be very ample. Suppose

\[
q\in H^0(X,\operatorname{Sym}^2T_X\otimes A),
\qquad
r\in H^0(X,\operatorname{Sym}^mT_X\otimes B),
\]

where \(c_1(A)=aH\) and \(c_1(B)=bH\) numerically. Assume the generic quadratic has rank three and does not divide \(r\). Their common zero scheme in the generic cotangent plane is a complete intersection of length \(n=2m\).

Let \(L/\mathbf C(X)\) be the residue field of any reduced point of that generic scheme, and let \(p:Y\to X\) be the normalization in \(L\). Write \(e=[L:\mathbf C(X)]\le2m\).

Then there is an effective divisor \(\Delta\) such that \(p\) is étale over \(X\setminus\Delta\) and

\[
\boxed{
\Delta\equiv
\bigl(e(e-1)+1\bigr)(am+2b+8m)H.
}
\tag{1}
\]

The actual branch support may be strictly smaller. Torsion factors in \(A\) and \(B\) do not change this numerical statement.

## A global projection and its resultant

Very ampleness gives global generation of \(\Omega_X^1(2H)\): it is a quotient of the restriction of the globally generated bundle \(\Omega_{\mathbf P^N}^1(2)\). Since \(K_X\) is trivial,

\[
T_X(4H)\simeq\bigwedge^2\bigl(\Omega_X^1(2H)\bigr)
\]

is globally generated.

Choose global sections \(u,v\) of \(T_X(4H)\) such that their linear forms on the generic cotangent plane have no common zero on the finite scheme's support, \(u\) is nonzero at every point of that support, and the ratio \(v/u\) separates its distinct geometric points. These conditions are nonempty open conditions on two linear forms over the function field. Global generation and the infinitude of \(\mathbf C\) allow such a choice among global sections.

Form the homogeneous resultant of the three ternary forms

\[
R(t)=\operatorname{Res}(q,r,tu-v).
\tag{2}
\]

The resultant of degrees \(2,m,1\) is homogeneous of degrees \(m,2,2m\), respectively, in their three sets of coefficients. Its determinant-of-frame factor is trivial because \(\det T_X\) is trivial. Consequently

\[
R(t)=s\,t^{2m}+\cdots
\]

is a polynomial with coefficients in the line bundle

\[
\mathcal L=A^m\otimes B^2\otimes H^{8m},
\qquad
c_1(\mathcal L)=(am+2b+8m)H.
\tag{3}
\]

The leading coefficient \(s=\operatorname{Res}(q,r,u)\) is nonzero. Let \(D=(s=0)\). Over \(X\setminus D\), the polynomial \(R/s\) is monic with regular coefficients. Its roots are the values of \(v/u\), repeated according to the lengths of the generic complete-intersection points.

Because the projection separates geometric points, a root belonging to the chosen residue field generates that field. Let \(F(t)\in\mathbf C(X)[t]\) be its monic irreducible polynomial, of degree \(e\). Characteristic zero makes \(F\) separable. It divides \(R/s\), even if the latter has repeated factors.

## Pole control

Fix any prime divisor \(E\subset X\), and write \(d_E=\operatorname{ord}_E(D)\). Every nonleading coefficient of \(R/s\) has valuation at least \(-d_E\).

Every root \(\alpha\) therefore has valuation at least \(-d_E\), in an extension of this divisorial valuation. Indeed, if \(v(\alpha)<-d_E\), the leading term \(\alpha^{2m}\) has strictly smaller valuation than every other term of the monic equation, which is impossible.

The coefficient of \(t^{e-j}\) in \(F\), being an elementary symmetric polynomial in a subset of these roots, has valuation at least \(-j d_E\). Thus it has poles bounded by \(jD\). This also proves directly that all coefficients of \(F\) are regular on \(X\setminus D\).

The discriminant

\[
\delta=\operatorname{disc}(F)\in\mathbf C(X)^*
\]

is the product of the squared differences of its roots. There are \(e(e-1)/2\) differences, so

\[
\operatorname{div}(\delta)+e(e-1)D\ge0.
\tag{4}
\]

Equivalently, \(s^{e(e-1)}\delta\) is a nonzero global section of \(\mathcal L^{e(e-1)}\). Denote its effective zero divisor by \(G\), and set

\[
\Delta=D+G.
\]

Its numerical class is exactly (1).

On \(X\setminus\Delta\), the monic polynomial \(F\) has regular coefficients and invertible discriminant. Its algebra is finite étale, and hence normal. It therefore agrees with the normalization defining \(p\) on this open set. This proves the branch assertion.

The proof only uses the generic complete intersection to construct (2). A positive-dimensional special fiber, a nonnormal global intersection, or a repeated generic factor does not enter the normalization argument.

## Constant from a bounded operator twist

For the application to second-jet defect, \(r\) is the principal symbol of the additional global differential operator. If its target line bundle is numerically \(MH\), then \(b=M-1\).

The currently derived operator bounds give \(m\le8\), \(b\le1664\) when \(a=1\), and \(m\le5\), \(b\le325\) when \(a=2\). Using \(e\le2m\), formula (1) gives the coarse bounds

\[
\boxed{
\Delta\equiv \delta_H H,\qquad
\delta_H\le
\begin{cases}
819400,&a=1,\\
63700,&a=2.
\end{cases}}
\tag{5}
\]

For example, in the first case \(am+2b+8m\le3400\) and \(e(e-1)+1\le241\). In the second these bounds are \(700\) and \(91\).

These constants concern the branch-containing divisor's coefficient relative to \(H\); its intersection degree against \(H^2\) still grows with \(H^3\). The result removes the absence of a bounded divisor class for the finite characteristic cover. It does not make that cover étale over all of \(X\), and it does not bound the singularities of its extended null foliation.
