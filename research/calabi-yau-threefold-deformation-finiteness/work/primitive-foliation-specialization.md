# Primitive specialization along a foliation

Date: 2026-10-13. Status: a proved specialization lemma and a conditional degree bound, together with an explicit obstruction to deriving the needed hypothesis from characteristic support. The example is a rational differential system, not a Calabi–Yau example.

Subsequent result (2026-10-14): [finite-characteristic termination](primitive-characteristic-termination.md) supplies a different global mechanism and bounds the primitive coprime-symbol branch without a bounded tangential connection. The specialization lemma and affine obstruction below remain valid; their missing tangential-rank hypothesis is no longer needed for that degree bound.

## Specialization lemma

Let \(X\) be a smooth projective threefold with

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],\qquad H\text{ ample},
\]

and let \(V\subset H^0(X,H)\) be a finite-dimensional complex vector space. Let \(\pi:Y\dashrightarrow X\) be a dominant generically finite rational map from an integral projective variety, and put \(L=\mathbf C(Y)\). Choose a rational trivialization of \(\pi^*H\), so pullbacks of members of \(V\) are elements of \(L\). Their ranks over intermediate fields do not depend on the choice of trivialization.

**Lemma.** If \(K\subset L\) is a subfield containing \(\mathbf C\), of transcendence degree one over \(\mathbf C\), and

\[
r=\dim_K(K\cdot\pi^*V),
\]

then

\[
\boxed{\dim_{\mathbf C}V\le r+1.}
\tag{1}
\]

**Proof.** Choose a nonconstant \(f\in K\). The relative algebraic closure \(\overline K\) of \(\mathbf C(f)\) in the finitely generated field \(L\) is finite over \(\mathbf C(f)\). Since \(K\) is algebraic over \(\mathbf C(f)\), it lies in \(\overline K\). Enlarging the coefficient field to \(\overline K\) can only decrease \(r\). This field is the function field of a smooth projective curve \(C\). Resolve the rational maps to obtain a smooth projective model of \(Y\) with morphisms \(\pi:Y\to X\) and \(g:Y\to C\). Because \(\overline K\) is relatively algebraically closed in \(L\), a general fiber \(F_c\) is irreducible. It meets the locus on which \(\pi\) is finite, and its image is a prime divisor \(D_c\subset X\).

Choose an \(\overline K\)-basis among the pullback sections. Each original section is their linear combination with coefficients in \(\mathbf C(C)\). For a general \(c\), all these coefficients specialize, so the restriction of \(V\) to \(F_c\) has complex dimension at most \(r\). Its kernel is exactly

\[
H^0(X,H-D_c)\cap V.
\]

Write \(D_c\equiv kH\). Effectivity and primitivity imply \(k\ge1\). If \(k>1\), then \(H-D_c\) has negative ample degree and no section. If \(k=1\), it is numerically trivial; a nonzero section has no zero divisor, trivializes the line bundle, and spans its entire section space. Thus the restriction kernel has dimension at most one. The rank-nullity formula proves (1). This argument also shows why exceptional divisors of the chosen resolution cause no problem: a general fiber meets the finite locus. \(\square\)

No bound on the degree or ramification of \(\pi\) is used. The additive one is necessary: a pencil in \(|H|\), with first integral the ratio of two generating sections, has complex dimension two and rank one over its first-integral field.

## A sufficient partial-connection hypothesis

Suppose a rank-two rational integrable distribution \(\mathcal F\) is defined on \(Y\). Let

\[
K=\{f\in L:\delta f=0\text{ for every rational vector field }\delta\in\mathcal F\}
\]

be its constant field. Then \(\operatorname{trdeg}_{\mathbf C}K\le1\): differentials of elements of \(K\) lie in the one-dimensional annihilator of \(\mathcal F\). If this transcendence degree is zero, \(K=\mathbf C\). If it is one, choose a nonconstant \(f\in K\). Every element of \(L\) algebraic over \(\mathbf C(f)\) is annihilated by the distribution, by differentiating its minimal polynomial. Therefore \(K\) equals the relative algebraic closure of \(\mathbf C(f)\) in \(L\), and is a curve function field as used above.

Here is a precise additional hypothesis that would bound the primitive degree. Suppose there are:

* A rank-\(R\) vector space \(M\) over \(L\), with a flat rational partial connection along \(\mathcal F\).
* An \(L\)-linear scalar projection \(\lambda:M\to L\), whose image on horizontal vectors contains all the rational functions representing \(\pi^*V\).

For instance, an actual finite-rank scalar differential system involving only derivatives tangent to \(\mathcal F\) supplies such a module through its dual, with projection given by evaluation on the order-zero generator. A compatible rational jet lift with scalar projection is another sufficient formulation. A merely complex-linear injection of \(V\) into some horizontal space is not the stated hypothesis.

The space \(M^{\nabla}\) of horizontal vectors has dimension at most \(R\) over \(K\). Indeed, a minimal \(L\)-linear relation among \(K\)-independent horizontal vectors, normalized to have last coefficient one, differentiates to a shorter relation. Minimality makes all its coefficients constant, contradicting \(K\)-independence. Thus \(K\)-independent horizontal vectors are \(L\)-independent.

The scalar projection is \(K\)-linear on horizontal vectors. Consequently

\[
\dim_K(K\cdot\pi^*V)\le R.
\]

If \(K=\mathbf C\), this gives \(\dim_{\mathbf C}V\le R\). Otherwise (1) gives

\[
\boxed{\dim_{\mathbf C}V\le R+1.}
\tag{2}
\]

In the Calabi–Yau setting of [the second-jet defect](primitive-second-jet-defect.md), take \(V=H^0(X,H)\) and \(c_2(X)H=12\). Riemann–Roch and Kodaira vanishing give \(\dim V=H^3/6+1\), so the stated additional hypothesis yields

\[
\boxed{H^3\le6R.}
\tag{3}
\]

Thus primitivity does provide the proposed bridge once a uniformly bounded partial-connection rank has been proved. No such rank bound follows from the characteristic information currently available.

## A single-characteristic-line countermodel

Work over \(L=\mathbf C(x,y,t)\), and consider the constant-coefficient operators

\[
P=\partial_x\partial_t-\partial_y^2,
\qquad
Q=\partial_x^3-\partial_t^2.
\tag{4}
\]

The quadratic symbol \(q=\xi_x\xi_t-\xi_y^2\) has rank three, while \(\sigma_3(Q)=\xi_x^3\) is not divisible by \(q\). The operator orders are two and three, within the bounds in [the prolongation argument](primitive-prolongation-obstruction.md).

Set

\[
u_n=[z^n]\exp(z^4x+z^5y+z^6t).
\tag{5}
\]

Every \(u_n\) is a polynomial solution of both operators: applying \(P\) or \(Q\) to the generating series multiplies it by \(z^{10}-z^{10}\) or \(z^{12}-z^{12}\), respectively. Moreover,

\[
\deg_xu_{4n}=n,
\qquad [x^n]u_{4n}=\frac1{n!}.
\]

Hence the functions \(u_{4n}\) are linearly independent over \(\mathbf C(t)\), the constant field of the rank-two foliation \(\ker(dt)\). Its leafwise solution rank is infinite.

The characteristic support is exactly the single conormal line \(L\,dt\), not a larger set. To check this including all differential consequences, normal ordering gives a filtered \(L\)-linear identification

\[
\frac{\mathscr D_L}{\mathscr D_LP+\mathscr D_LQ}
\simeq
L\otimes_{\mathbf C}
\frac{\mathbf C[A,B,C]}{(AC-B^2,A^3-C^2)}.
\tag{6}
\]

Indeed, right multiplication by either constant-coefficient operator becomes ordinary multiplication by its polynomial, even when the left multiplier has arbitrary rational coefficients. This is a filtered vector-space identification; no assertion that normal ordering is a ring isomorphism is needed.

The initial forms \(AC-B^2\) and \(A^3\) force the characteristic support inside \(A=B=0\). Conversely, every element of the displayed ideal vanishes under \((A,B,C)=(z^4,z^5,z^6)\). Among monomials of total degree at most \(d\), the monomial \(C^d\) uniquely has maximal substituted degree \(6d\). Its coefficient in a relation of degree \(d\) must therefore vanish. Every initial form vanishes on \(A=B=0\), proving the reverse inclusion.

The example also retains precisely the second-jet defect under consideration. Derivatives of the generating series through order two multiply it by

\[
1,z^4,z^5,z^6,z^8,z^9,z^{10},z^{10},z^{11},z^{12}.
\]

There are exactly nine distinct multipliers. For any \(N\ge12\), the finite-dimensional space \(V_N=\operatorname{span}_{\mathbf C}\{u_0,\ldots,u_N\}\) has second-jet evaluation of rank nine at every point of affine three-space: use the nine coefficient indices displayed above, ordered increasingly, to obtain a triangular matrix with diagonal entries one. First-jet evaluation has rank four. The spaces \(V_N\) have unbounded dimension and unbounded rank over \(\mathbf C(t)\).

This is not a polarized Calabi–Yau counterexample and does not contradict the specialization lemma. It proves that even a single integrable characteristic line, an order-two full-rank quadratic equation, an independent order-three equation, and everywhere rank-nine second jets do not imply the bounded tangential rank needed for (2). The uncontrolled terms are concretely visible in \(Q\): the transverse derivative \(\partial_t^2\) feeds arbitrarily high tangential polynomial degree through \(\partial_x^3\).

## Remaining requirement

The first-integral specialization argument survives generically finite covers and singular rational foliations. What remains is a global geometric mechanism forcing a bounded-rank tangential differential system, or another restriction excluding the behavior in (4)–(6) for complete primitive ample section spaces on a Calabi–Yau threefold. The characteristic support and its finite multiplicity alone do not supply this mechanism.
