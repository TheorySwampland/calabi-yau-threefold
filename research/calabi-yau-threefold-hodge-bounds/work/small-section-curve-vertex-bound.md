# A small-section bound for a reduced curve vertex

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\operatorname{Pic}(X)=\mathbb Z[H]\), where \(H\) is primitive and very ample. Suppose its complete embedding lies on a rank-six quadric, the entire scheme-theoretic vertex intersection is a nonempty **reduced locally complete-intersection curve** \(C\), and

\[
c:=c_2(X)H\ge2d,\qquad d:=H^3.
\tag{1}
\]

The curve may be singular, reducible and disconnected. There are no additional isolated or embedded vertex components. Let \(E,F\) be the two rank-two spinor hulls, and put

\[
s=HC,\qquad
q=\min\{h^0(X,E),h^0(X,F)\}-4.
\tag{2}
\]

Then \(q\) is a nonnegative integer and

\[
\boxed{s\le11+2q,\qquad H^3\le147+24q.}
\tag{3}
\]

In particular, if either hull has exactly its four canonical global sections, then

\[
\boxed{HC\le11,\qquad H^3\le147,
\qquad h^{1,1}(X)+h^{2,1}(X)\le5586.}
\tag{4}
\]

Vanishing of the global section space of either complementary curve cokernel is one sufficient condition for (4), but is not required. If both hulls have exactly four sections, the stronger inequality is

\[
\boxed{d+3s\le48.}
\tag{5}
\]

This gives a bound for a reducible or disconnected vertex without an integral-curve multiplication estimate. It also identifies a necessary feature of any unbounded sequence within this reduced lci scope: **both** spinor hull section dimensions must tend to infinity. It does not bound those dimensions in general.

The local and projection inputs are the new [integral lci curve calculation](integral-lci-curve-vertex-degree-bound.md) and the accepted [canonical-section theorem](clean-vertex-canonical-section-bound.md). Their extension to a disconnected reduced curve is spelled out below. The [very-ample Hodge estimate](polarized-bound.md) gives the last inequality in (4). These are research deductions pending independent review; the original absolute Hodge-sum problem remains unresolved.

## Structure without connectedness

The lci Plücker normal form uses only that the vertex ideal is locally a regular sequence \((a,b)\). It therefore applies at every point of the present \(C\), including a singular point or an intersection of irreducible components. As in the linked calculation, both hulls are locally free, their determinants are \(H\), and their canonical maps give

\[
0\longrightarrow F^*\longrightarrow\mathcal O_X^4
\longrightarrow E\longrightarrow i_*A\longrightarrow0,
\]

\[
0\longrightarrow E^*\longrightarrow\mathcal O_X^4
\longrightarrow F\longrightarrow i_*B\longrightarrow0,
\qquad A\otimes B\simeq\omega_C.
\tag{6}
\]

Here \(A,B\) are invertible sheaves on \(C\). The bundles

\[
H|_C\otimes A^{-1},\qquad H|_C\otimes B^{-1}
\tag{7}
\]

are globally generated. These are local and sheaf-theoretic assertions and do not require connectedness.

For completeness, connectedness also does not enter the needed projection argument. On the blow-up of the reduced lci curve, every exceptional fiber over \(C\) is a projective line mapped with degree one by the moving line bundle \(L\). The blow-up is normal: it is locally a hypersurface, and its possible singular locus lies over the finite singular set of the reduced curve and has dimension at most one. Resolve it for the canonical-section argument.

If the projection image had dimension two, some exceptional component would dominate that image; otherwise a general complete fiber curve would avoid the entire exceptional divisor and contradict ampleness of \(H\). One dominating component supplies a one-parameter family of lines covering the integral image. The ruling argument from the smooth-curve theorem gives a rational map to that parameter curve. A hyperplane containing two general ruling lines would then pull back to a section of the primitive \(H\) containing two distinct fiber divisors, which is impossible. Images of dimension at most one are excluded by the same primitive-divisor observation. Thus the projection image has dimension three.

The stable-hull and four-canonical-section proofs now apply. No dual section exists, since a fixed kernel vector would put the three-dimensional image in a spinor plane. A saturated line subbundle of a hull must have nonpositive \(H\)-degree, by generic generation and primitivity; hence both hulls are stable and have no subpencil. The pulled-back spinor bundles have the same tautological intersection inputs as in the lci note. The only parity alternative in the canonical-section argument is excluded by a generic exceptional line \(\ell\) with \(L\ell=1\). Consequently, if \(E',F'\) denote the canonical image sheaves,

\[
h^0(E')=h^0(F')=4.
\tag{8}
\]

None of these steps uses \(h^0(\mathcal O_C)=1\).

## Cohomology and the asymmetric section estimate

Since the hulls are bundles, the two exact sequences (6), equation (8), and \(H^1(\mathcal O_X)=0\) give

\[
H^1(E^*)=H^1(F^*)=0.
\]

Serre duality, together with the absence of dual sections, gives

\[
H^2(E)=H^2(F)=H^3(E)=H^3(F)=0.
\tag{9}
\]

Their Chern-character calculation only uses the cycle \([C]\) and the Euler characteristics of \(A,B\). It is unchanged for a disconnected curve and yields

\[
\chi(E)+\chi(F)=\frac{c-d+3s}{6}.
\tag{10}
\]

Set

\[
r_H=h^0(X,H)=\frac{2d+c}{12}.
\]

For either hull \(G\), the no-subpencil determinant map has no nonzero decomposable element in its kernel. The projective dimension estimate against the Grassmannian therefore gives

\[
h^0(G)\le\frac{r_H+3}{2}.
\tag{11}
\]

Interchange \(E,F\) so that \(h^0(E)=4+q\). Using (9), retain this exact section count for \(E\) and use (11) only for \(F\). Then

\[
\frac{c-d+3s}{6}
\le h^0(E)+h^0(F)
\le4+q+\frac{r_H+3}{2}.
\]

Substituting \(r_H\) and clearing denominators gives

\[
\boxed{3(c-2d)+12s\le132+24q.}
\tag{12}
\]

The Chern assumption in (1) proves the first inequality in (3). This is stronger than applying (11) symmetrically when one hull has few sections.

## A section estimate on every component

Let \(C_1,\ldots,C_t\) be the irreducible components of the reduced curve, and let \(\nu_j:\widetilde C_j\to C_j\) be their normalizations. Put

\[
s_j=\deg\nu_j^*H>0,
\qquad\sum_j s_j=s.
\]

Each \(s_j\) is a positive integer, so \(t\le s\). Global generation in (7) gives

\[
\deg\nu_j^*B\le s_j.
\]

On a smooth projective integral curve, a line bundle of degree \(a\) has at most \(\max\{a+1,0\}\) sections. For \(a<0\) it has no section; for \(a\ge0\), successively imposing vanishing at \(a+1\) distinct points proves the estimate. Since \(C\) is reduced and \(B\) is invertible, restriction to the normalizations is injective. Therefore

\[
\boxed{
h^0(C,B)\le\sum_{j=1}^t h^0(\widetilde C_j,\nu_j^*B)
\le\sum_{j=1}^t(s_j+1)
=s+t\le2s.
}
\tag{13}
\]

This bound includes sections supported on individual components. It does not assume nonzero products of sections of \(A\) and \(B\), and it does not replace the arithmetic genus by a geometric genus.

The second sequence in (6) and (8) give \(h^0(F)\le4+h^0(B)\). Combining this with (9)–(10), (13), and \(h^0(E)=4+q\), we obtain

\[
\frac{d+3s}{6}
\le\frac{c-d+3s}{6}
\le8+q+2s.
\]

Thus

\[
d\le48+9s+6q
\le48+9(11+2q)+6q
=147+24q.
\tag{14}
\]

This proves (3)–(4). If both hulls have four sections, (9)–(10) immediately give (5). If \(h^0(A)=0\), the first sequence of (6) implies \(h^0(E)=4\), and similarly for \(B,F\), proving the stated sufficient condition.

## Consequence and remaining problem

The integral lci curve theorem gives the stronger unconditional degree bound \(123\) in its own scope. The present estimate addresses the reducible and disconnected case without a bound for the complementary multiplication defect. It also applies when both cokernel line bundles have sections, provided one hull has only its four canonical sections.

Quantitatively, (3) forces

\[
\min\{h^0(E),h^0(F)\}
\ge4+\max\left\{0,\left\lceil\frac{d-147}{24}\right\rceil\right\}.
\tag{15}
\]

These extra hull sections are actual global sections on \(X\), which makes them available for the separate four-section reselection mechanism. It remains to show that they remove every difficult curve component, or to control the components where the full global evaluation still has rank one. A growing value of \(q\) is a necessary condition for unbounded degree here, not a constructed sequence.

Nonreduced or non-lci curves, additional isolated vertex components, and the general existence of a suitable low-rank quadric are outside this argument. No new computation was required and no unchanged calculation was rerun.
