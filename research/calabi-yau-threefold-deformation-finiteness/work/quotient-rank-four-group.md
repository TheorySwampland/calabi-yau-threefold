# A rank-four stabilizer criterion

Date: 2026-10-12. Status: derived numerical theorem and geometric consequence, with proofs below; independent review remains pending.

The quotient criterion can be verified for a broad class of rank-four covering lattices without a cone conjecture. In particular, it holds whenever the second Chern form does not divide the intersection cubic. The only case left by this argument is a cubic equal to the Chern form times a quadratic form whose restriction to the Chern hyperplane has signature \((1,2)\).

## Numerical theorem

Let \(\Lambda\) be a rank-four lattice, \(V=\Lambda_{\mathbb Q}\), \(0\ne c\in V^*\), and \(F\in\operatorname{Sym}^3V^*\). Suppose
\[
\det\operatorname{Hess}F(a)\ne0
\quad\text{for some }a\in V_{\mathbb R}.
\tag{1}
\]
Write
\[
H=\{g\in\operatorname{GL}(V):F\circ g=F,\ c\circ g=c\}.
\tag{2}
\]

**Theorem.** The following assertions hold.

* If \(c\) does not divide \(F\), then \(H^\circ\) is solvable.
* If \(F=cQ\) and \(q:=Q|_{\ker c}\) is degenerate, then \(H^\circ\) is solvable.
* If \(F=cQ\) and \(q\) is nondegenerate, then \(H\) is isomorphic over \(\mathbb Q\) to the orthogonal group \(O(q)\). In particular, if \(q\) is definite over \(\mathbb R\), every subgroup of \(H(\mathbb Q)\cap\operatorname{GL}(\Lambda)\) is finite.

In the first two cases every integral subgroup of \(H\) is virtually polycyclic, and hence has finitely many conjugacy classes of finite subgroups. The conclusion applies to a subgroup preserving an additional cone, regardless of whether that subgroup is arithmetic.

### The Levi representation

Work first over \(\mathbb C\). Choose a Levi subgroup of the connected linear algebraic group \(H^\circ_{\mathbb C}\), and let \(S\) be the connected semisimple derived subgroup of that Levi subgroup. If \(S=1\), the Levi subgroup is a torus and \(H^\circ_{\mathbb C}\), hence \(H^\circ\), is solvable.

Suppose \(S\ne1\). The representation of \(S\) on \(V_{\mathbb C}\) is faithful. Since \(S\) fixes \(c\), complete reducibility gives an \(S\)-equivariant splitting
\[
V_{\mathbb C}=\mathbb C e\oplus W,\qquad
c(e)=1,\qquad W=\ker c.
\tag{3}
\]
The action on the first summand is trivial. The action on the three-dimensional space \(W\) is faithful.

The possible nontrivial faithful semisimple actions on a three-dimensional complex vector space are the following, allowing an isogeny in the notation.

| Semisimple Lie algebra | Representation on \(W\) |
| --- | --- |
| \(\mathfrak{sl}_2\) | \(\operatorname{Sym}^2\mathbb C^2\) |
| \(\mathfrak{sl}_2\) | \(\mathbb C^2\oplus\mathbb C\) |
| \(\mathfrak{sl}_3\) | \(\mathbb C^3\) or its dual |

For completeness, complete reducibility leaves either a two-dimensional nontrivial summand and a trivial summand, or an irreducible three-dimensional summand. The only semisimple algebra with a faithful two-dimensional module is \(\mathfrak{sl}_2\). An irreducible three-dimensional module can have only one nontrivial simple factor: dimensions multiply for a tensor product of simple-factor modules, and every nontrivial factor has dimension at least two. The simple complex Lie algebras with a nontrivial module of dimension at most three are \(\mathfrak{sl}_2,\mathfrak{sl}_3\); their modules of the required dimensions are precisely those in the table. These are the elementary low-dimensional cases of the highest-weight classification.

In the second row, the only polynomial invariants on the standard \(\mathbb C^2\) are constants: \(\mathrm{SL}_2\) acts transitively on its nonzero vectors. The invariant cubic \(F\) therefore depends only on the two trivial coordinates. Its Hessian has a constant kernel of dimension at least two, contradicting (1).

In the third row, the only polynomial invariants on the standard or dual \(\mathbb C^3\) are likewise constants. Then \(F\) depends only on \(c\), again contradicting (1).

Consequently only the first row is possible. The image of \(S\) is \(\mathrm{SO}_3(\mathbb C)\) on \(W\). Its invariant polynomials on \(W\) form \(\mathbb C[q_0]\), where \(q_0\) is a nondegenerate quadratic form. One can see this directly from transitivity on every nonzero level of \(q_0\); polynomial invariance then gives the stated invariant ring.

Using \(t=c\) in (3), an invariant homogeneous cubic has the form
\[
F(t,w)=\alpha t^3+\beta t q_0(w).
\tag{4}
\]
The coefficient \(\beta\) is nonzero, since otherwise the Hessian is degenerate everywhere. Thus \(c\) divides \(F\), and the restriction of \(F/c\) to \(\ker c\) is nondegenerate.

These conclusions descend to \(\mathbb Q\): divisibility by the rational linear form \(c\) is equivalent to vanishing of \(F\) on its rational hyperplane, and degeneracy of the restricted quadratic is unchanged by scalar extension. Taking contrapositives proves the first two assertions.

### The nondegenerate quadratic case

Assume \(F=cQ\), with \(q=Q|_{\ker c}\) nondegenerate. Since every element of \(H\) fixes \(c\), the equation \(F\circ g=F\) is equivalent to \(Q\circ g=Q\).

Choose rational coordinates \(t=c\) and \(w\in\ker c\). Write
\[
Q(t,w)=q(w)+2t\ell(w)+b t^2.
\tag{5}
\]
Nondegeneracy of \(q\) permits a rational translation \(w'=w+t v\) completing the square:
\[
Q(t,w')=q(w')+\delta t^2.
\tag{6}
\]
A linear transformation fixing \(t\) has the form
\[
(t,w')\longmapsto(t,A w'+t u).
\tag{7}
\]
Preservation of (6) first gives \(A\in O(q)\); its mixed term then gives \(q(Aw',u)=0\) for every \(w'\), so \(u=0\). Conversely every \(A\in O(q)\) defines a transformation preserving \(F,c\). This proves \(H\simeq O(q)\), including when \(\delta=0\).

If \(q\) is definite, \(H(\mathbb R)\) is compact. A compact set contains only finitely many integral matrices in a fixed lattice basis, giving the asserted finiteness.

### Integral subgroups in the solvable case

If \(H^\circ\) is solvable and \(\Gamma\subseteq H(\mathbb Q)\cap\operatorname{GL}(\Lambda)\), then \(\Gamma\cap H^\circ\) is a solvable subgroup of \(\operatorname{GL}(\Lambda)\), of finite index in \(\Gamma\). Malcev's theorem makes it polycyclic; no finite-generation assumption on the original subgroup is required.

Virtually polycyclic groups have finitely many conjugacy classes of finite subgroups. Both this group-theoretic statement and the precise primary reference for Malcev's theorem are proved or recorded in [quotient-solvable.md](quotient-solvable.md). The property is being obtained for the actual integral subgroup \(\Gamma\); it is not inferred from the same property for a larger arithmetic group.

## Calabi–Yau consequence

Fix a smooth deformation class of simply connected projective strict Calabi–Yau threefolds with Picard number four. Set
\[
\Lambda=H^2(Y,\mathbb Z),\qquad
F(v)=v^3,\qquad
c(v)=c_2(Y)\cdot v.
\tag{8}
\]
These data are constant under parallel transport. The form \(c\) is nonzero and is strictly positive on ample classes. At an ample class \(a\), the Hodge index theorem gives
\[
\operatorname{Hess}F(a)
\quad\text{signature }(1,3).
\tag{9}
\]
In particular, (1) holds.

If \(F=cQ\), then on \(W=\ker c\),
\[
\operatorname{Hess}F(a)|_W=2c(a)\,Q|_W.
\tag{10}
\]
Because \(c(a)>0\), the quadratic \(q=Q|_W\) has at most one positive direction. When \(q\) is nondegenerate, its signature is therefore either
\[
(0,3)\quad\text{or}\quad(1,2).
\tag{11}
\]
The first case is definite and has finite integral stabilizer. The second case has a noncompact orthogonal stabilizer and remains outside the present criterion.

**Corollary.** All members and all finite free strict Calabi–Yau quotients of the fixed covering deformation class are algebraically bounded whenever at least one of the following holds:

* \(c\) does not divide \(F\).
* \(F=cQ\) and \(Q|_{\ker c}\) is degenerate.
* \(F=cQ\) and \(Q|_{\ker c}\) is negative definite.

Indeed, let \(C\) be the common very-general nef cone and let
\[
\Gamma(C,F,c)=
\{g\in\operatorname{GL}(\Lambda):
gC=C,\ F\circ g=F,\ c\circ g=c\}.
\tag{12}
\]
The numerical theorem gives finite-subgroup conjugacy finiteness for this precise group. Theorem B of [quotient-cone-action.md](quotient-cone-action.md#result) then supplies invariant ample classes of bounded invariants and bounded quotient families. Theorem A of that note includes all covering members. A finite collection of covering deformation classes satisfying the criterion gives a finite union of such bounding families.

The same deduction works for any fixed strict covering deformation class with \(c\ne0\), including torsion in the Picard group, by the free-action order bound in that note. Simply connected covers are the case needed for the original quotient reduction.

## Scope of the remaining case

The residual rank-four form is exactly
\[
F=cQ,\qquad
\operatorname{signature}(Q|_{\ker c})=(1,2).
\tag{13}
\]
The full rational stabilizer is an orthogonal group of a ternary Lorentzian form. Its integral arithmetic subgroup has finitely many conjugacy classes of finite subgroups, but an arbitrary subgroup preserving a further cone need not inherit that property. This is precisely why the general arithmetic-group theorem does not already settle (13).

This note neither constructs a Calabi–Yau family realizing an obstruction in (13) nor asserts that the residual cone stabilizer has infinitely many finite-subgroup conjugacy classes. It isolates the case where an additional geometric argument is still needed. No finiteness of the number of simply connected rank-four covering deformation classes is proved.

As a comparison with the literature, [Kanazawa–Wilson, *Trilinear forms and Chern classes of Calabi–Yau threefolds*, §4, Proposition 4.1](https://arxiv.org/pdf/1201.3266) analyzes linear-times-quadratic intersection cubics and constrains the rank and signature of the quadratic factor. The stabilizer classification above is a separate derivation that also treats every cubic not divisible by the specified Chern form, including singular irreducible cubics.
