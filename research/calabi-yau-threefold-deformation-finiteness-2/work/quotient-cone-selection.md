# Quotient selection at bounded Chern degree

Date: 2026-10-28.

## Status

Free quotients of a bounded collection of strict CY3s admit actual ample integral line bundles of uniformly bounded second-Chern degree. This follows from an exact norm identity and does not require bounded displacement of the source polarization. Combined with the [finite quotient numerical-data theorem](quotient-numerical-data.md), it gives a new boundedness criterion expressed entirely in the quotient cubic and Chern tensors.

In quotient Picard rank two, the criterion is an explicit sign test for two univariate polynomials. It applies with no rank restriction on the covering threefold and no simple-connectedness assumption on the quotient. In the remaining rank-two case, an unbounded minimum nef-big cube would force the selected ample rays to approach the rational line \(c_2=0\) in one fixed numerical marking. Attainment of that limit in an actual nef cone is not proved.

These arguments are complete at their stated scope and await independent review. The note does not identify a finite list of cubic and Chern tensors with a finite list of deformation classes without the additional cone estimate.

## Input

Let \(\mathcal B\) be an algebraically bounded collection of members of the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md), and let

\[
\mathcal Q(\mathcal B)=\{Y/G:Y\in\mathcal B,\ G\subset\operatorname{Aut}(Y)\text{ finite and free}\}.
\]

The existing [finite-cover note](finite-cover-descent.md) supplies the uniform bound on \(|G|\) and the fact that these quotients remain strict CY3s. The [numerical-data note](quotient-numerical-data.md) supplies finitely many triples

\[
(\Lambda,F,c),\qquad F(D)=D^3,\quad c(D)=c_2(X)D
\tag{1}
\]

for all the quotients. These unchanged results are used directly.

Choose finitely many smooth projective source families with relative ample line bundles \(H\). The numbers \(H^3\) and \(c_2(Y)H\) take finitely many values. This is a choice of bounded source presentations, not an assumption that every automorphism preserves \(H\).

## Norm Chern identity

**Proposition 1.** For a free quotient \(p:Y\to X\) of degree \(n\), and any line bundle \(H\) on \(Y\),

\[
\boxed{c_2(X)\operatorname{Nm}_p(H)=c_2(Y)H.}
\tag{2}
\]

If \(H\) is ample, the norm is an ample integral line bundle on \(X\).

**Proof.** Write \(L=\operatorname{Nm}_p(H)\). Étaleness gives \(p^*c_2(X)=c_2(Y)\), and the norm formula gives \(p^*L\equiv\sum_{g\in G}g^*H\). Therefore

\[
\begin{aligned}
n\,c_2(X)L
&=c_2(Y)p^*L\\
&=\sum_{g\in G}c_2(Y)g^*H\\
&=n\,c_2(Y)H.
\end{aligned}
\]

Cancel \(n\). The ampleness assertion follows from ampleness of the tensor product of the transforms of \(H\), followed by descent under a finite surjective map. ∎

Thus the selected ample norm bundles satisfy a common bound

\[
0\le c_2(X)L\le C_{\mathcal B}.
\tag{3}
\]

When \(c_2(Y)H=0\), Miyaoka nonnegativity forces the numerical Chern functional to vanish; equivalently, the Ricci-flat Chern–Weil identity makes \(Y\) a flat quotient of an abelian threefold. Its free quotients remain in that already classified type-A sector. For the remaining members, the selected Chern degrees are positive integers, and (3) becomes

\[
1\le c(L)\le C_{\mathcal B}.
\tag{4}
\]

Equation (2) does not by itself bound \(L^3\). Even on one variety, adding nef Chern-zero classes can preserve Chern degree while increasing volume. An [actual finite-group averaging example](equivariant-orbit-selector.md) also has bounded orbit-sum Chern degree and unbounded orbit-sum cube; that action is not free and is not a counterexample to the present quotient theorem. The subsequent criterion specifies when the fixed quotient tensors exclude that escape.

## Positive-index slice

Let \(B\) denote the symmetric trilinear form associated with \(F\). Define

\[
\mathcal P(F)=\{v\in\Lambda_{\mathbb R}:F(v)>0,\ B(v,-,-)\text{ has signature }(1,r-1)\},
\qquad r=\operatorname{rank}\Lambda.
\]

Every ample class lies in \(\mathcal P(F)\) by the Hodge index theorem. For \(c\ne0\), put

\[
V(F,c)=\sup\{F(v):v\in\mathcal P(F),\ c(v)=1\},
\tag{5}
\]

with supremum zero when the set is empty.

**Theorem 2.** The subcollection of \(\mathcal Q(\mathcal B)\) whose numerical triples satisfy \(V(F,c)<\infty\) is algebraically bounded.

**Proof.** There are only finitely many quotient triples. Let \(V_0\) be the maximum of their finite values (5) in the stated subcollection. For the ample norm selector \(L\), positive scaling preserves the Hodge signature and

\[
\frac{L}{c(L)}\in\mathcal P(F)\cap\{c=1\}.
\]

Consequently

\[
\boxed{L^3\le V_0\,c(L)^3\le V_0C_{\mathcal B}^3.}
\tag{6}
\]

Apply Martinelli–Schreieder–Tasin, Corollary 10, to this bound on integral ample, hence nef-big, divisors. Finite smooth projective stratification gives the exact deformation-finiteness conclusion of the problem. ∎

A sufficient condition for (5) is that \(c\) be strictly positive on the nonzero closure of every connected component of \(\mathcal P(F)\) that meets \(c>0\). Indeed, its minimum on the intersection of that closure with a unit sphere is positive; the slice \(c=1\) is then bounded. There are finitely many such components because the signature and cubic conditions are semialgebraic.

This is a condition on the full positive-index cone, which can be checked without knowing the actual nef cone. It is sufficient rather than necessary for boundedness of the quotients. Failure may reflect numerical directions that no relevant ample cone reaches.

## Exact binary test

In rank two, (5) has an elementary exact test. Choose a nonzero rational vector \(v\in\ker c\), and a rational \(u\) with \(c(u)=1\). Write a vector as \(xv+zu\), so that \(c=z\), and express the cubic as

\[
F(x,z)=a x^3+3b x^2z+3d xz^2+e z^3.
\tag{7}
\]

On the Chern slice \(z=1\), put

\[
\begin{aligned}
f(t)&=a t^3+3b t^2+3d t+e,\\
h(t)&=(ad-b^2)t^2+(ae-bd)t+(be-d^2).
\end{aligned}
\tag{8}
\]

The determinant of the Hessian of \(F\) at \((t,1)\) is \(36h(t)\). In two variables, the Hodge signature is therefore equivalent to \(h(t)<0\). Hence

\[
V(F,c)=\sup\{f(t):f(t)>0,\ h(t)<0\}.
\tag{9}
\]

The cubic cannot be a pure cube, since its Hessian is nondegenerate at an actual ample class.

**Proposition 3.** For an actual rank-two quotient triple with \(c\ne0\), the following table is an exact criterion for finiteness of (9).

| Coefficient case | Condition for \(V(F,c)<\infty\) |
| --- | --- |
| \(a\ne0\), \(ad-b^2\ne0\) | \(ad-b^2>0\). |
| \(a\ne0\), \(ad-b^2=0\) | \(a(ae-bd)>0\). |
| \(a=0\), \(b\ne0\) | \(b<0\). |
| \(a=b=0\) | Never; here \(d\ne0\), and \(V(F,c)=\infty\). |

**Proof.** The set \(S=\{t:f(t)>0,h(t)<0\}\) is a finite union of intervals. Neither polynomial is identically zero in an actual rank-two triple. Moreover, \(f\) is nonconstant; otherwise (7) would be a pure cube. Thus \(f\) is bounded above on \(S\) exactly when \(S\) has no unbounded end: on an unbounded end where a nonconstant polynomial is eventually positive, that polynomial tends to positive infinity.

If \(a\ne0\), the cubic \(f\) is positive at exactly one of the two ends. When \(ad-b^2\ne0\), \(h\) has the same eventual sign at both ends, namely the sign of \(ad-b^2\). This proves the first row. If \(ad-b^2=0\), then \(ae-bd\ne0\): otherwise substituting \(d=b^2/a\) and \(e=b^3/a^2\) would make \(F=a(x+(b/a)z)^3\). At the end where \(f>0\), the eventual sign of the linear polynomial \(h\) is the sign of \(a(ae-bd)\). This gives the second row.

If \(a=0\), \(b\ne0\), the leading coefficient of \(h\) is \(-b^2<0\), while the leading coefficient of \(f\) is \(3b\). Both ends are excluded precisely when \(b<0\). Finally, when \(a=b=0\), nondegeneracy forces \(d\ne0\), and \(h=-d^2<0\) while \(f=3dt+e\) is positive at one unbounded end. ∎

In a finite case, a bound in (9) can be obtained from the finitely many roots of \(f\) and \(h\), and the critical points of \(f\) in the bounded feasible intervals. No geometric cone classification is needed for this sufficient quotient-boundedness result.

For illustration, numerical forms

\[
F(x,y)=\alpha xy(x+y),\qquad c(x,y)=\beta(x+y),\qquad \alpha,\beta>0,
\]

satisfy

\[
V(F,c)\le\frac{\alpha}{4\beta^3}.
\]

Indeed, \(c=1\) fixes \(x+y=1/\beta\); \(F>0\) forces \(x,y>0\), and \(xy\le(x+y)^2/4\). This illustrates a numerical criterion; no construction ensemble is imposed on the quotient threefold.

## Rational escape in rank two

**Corollary 4.** Suppose a sequence of rank-two quotients \(X_i\in\mathcal Q(\mathcal B)\) has \(\eta(X_i)\to\infty\), where \(\eta\) is minimum integral nef-big cube. After passing to a subsequence and identifying their numerical triples with one fixed triple, the ample norm selectors \(L_i\) approach one of the two rays in the rational line \(\ker c\).

**Proof.** The quotient triples take finitely many values. The selected positive Chern degrees also take finitely many integer values, so pass to a subsequence with \(c(L_i)=k\). In the coordinates above,

\[
L_i/k=u+t_iv.
\]

Since \(F(L_i)\ge\eta(X_i)\to\infty\), the parameters \(t_i\) are unbounded. Passing to an end, their normalized rays converge to \(v\) or \(-v\). The sign conditions of the infinite rows in Proposition 3 describe the permitted ends. ∎

This is a statement in a fixed numerical marking across a sequence of quotients. The ample cones belong to different varieties. Closedness of the nef cone on any one variety does **not** make the limiting rational class nef on that variety.

The cubic coefficients separate the possible attainment mechanisms:

* If \(a=0\), \(b>0\), the limiting class has cube zero and nonzero square. If it were nef on an actual member, the accepted numerical-semiampleness theorem would yield a genus-one fibration, placing that member in the bounded fibered sector.
* If \(a=b=0\), the limiting class has square zero. Nef attainment would yield a surface fibration; its zero Chern degree forces the smooth generic surface fiber to be abelian rather than K3.
* If \(a\ne0\), the relevant oriented limiting class has positive cube and zero Chern degree. Nef attainment would yield a birational Chern-zero contraction. This is a different geometric step from producing a lower-dimensional fibration.

No attainment assertion follows from the present proof. The point is that the remaining rank-two escape has a rational Chern-zero direction, rather than an unspecified irrational boundary direction.

## Relation to fixed-data boundedness

The argument above bypasses the simple-connectedness hypothesis of Wilson's rank-two fixed-data theorem in the coefficient cases of Proposition 3, because the actual norm bundle supplies the extra bounded Chern degree. It does not extend Wilson's theorem to every nonsimply-connected strict CY3.

A separate exploration, [Wilson extension](quotient-wilson-extension.md), examines that broader route. The essential issue is whether the generic persistent contraction package, including the required bound for rigid non-movable exceptional primes during directed flops, remains available in the needed scope. The old unit's withdrawn bound for arbitrary Type-III contractions is not used in this note.

The [equivariant cubic-stabilizer theorem](equivariant-cubic-selection.md) and Theorem 2 are different sufficient mechanisms. The former bounds all transformed source polarizations when the source stabilizer is finite. The latter allows infinite source stabilizers and uses a bounded Chern degree on the quotient plus its finite numerical tensors. Neither replaces actual automorphism conjugacy by ambient arithmetic conjugacy.

## Source

* [Finite-cover descent](finite-cover-descent.md) and [finite quotient numerical data](quotient-numerical-data.md): the retained bounded-source input and arithmetic numerical reduction.
* Martinelli–Schreieder–Tasin, [October 1, 2018 author manuscript](https://www.mathematik.uni-muenchen.de/~schreied/MinModBdd.pdf), Corollary 10: converts (6) into algebraic boundedness.
* Wilson, [arXiv:1706.01268v8](https://arxiv.org/pdf/1706.01268v8), April 25, 2023, Theorem 0.3 and §1: fixed-data context and the positive-index cone. Its simply-connected theorem is not applied directly to the quotients.
* [Numerical Semiampleness of Nef Adjoint Divisors](../input/openai/numerical-semiampleness/sections/introduction.tex), October 3, 2026, Corollary `cor:cy`, pinned by [input authority](../input/README.md): used only in the conditional nef-attainment observations.

The exact norm Chern identity, the slice criterion, the binary coefficient test, and the rational-escape deduction are proved in this note.
