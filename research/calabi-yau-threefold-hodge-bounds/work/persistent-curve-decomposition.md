# Persistent curve decomposition

## Result

The arithmetic contribution of the pure singular curve is bounded in the full canonical residual case, including nonreduced curves and nonsimple exceptional points. This note leaves the punctual term uncontrolled. The later [Serre target budget](serre-target-budget.md) bounds it at fixed ample Chern pairing using the previously available Euler estimate; the unpolarized sign comparison remains open.

Let \(X\) be a smooth simply connected projective threefold with \(K_X\simeq\mathcal O_X\). Let \(\mathcal F\) be the residual canonical codimension-one foliation with

\[
N_{\mathcal F}=K_{\mathcal F}=N=\mathcal O_X(kD),
\qquad
k>0,\quad
D\text{ nef},\quad
\nu(D)=1,\quad
\kappa(D)=-\infty,\quad
c_2(X)D=0.
\]

Let \(Z\) be its singular scheme and write

\[
0\longrightarrow U_Z\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_C\longrightarrow0,
\qquad
\lambda=\operatorname{length}U_Z,
\]

where \(C\) is the pure one-dimensional scheme. For an ample Cartier divisor \(H\), put \(c=c_2(X)H\).

There are canonically defined subcurves

\[
C=P\cup R
\]

with the following properties.

* \(P\ne\varnothing\) is Cohen–Macaulay and contains the complete generic scheme structure of every generically Kupka component.
* \(R\) is reduced and consists of the generic holomorphic-division components. It may be empty.
* \(W=P\cap R\) is a finite scheme.
* There is a finite sheaf \(Q_P\) with

\[
0\longrightarrow\mathcal O_P
\longrightarrow\omega_P\otimes N^{-1}|_P
\longrightarrow Q_P\longrightarrow0.
\tag{1}
\]

Writing \(w=\operatorname{length}W\) and \(q=\operatorname{length}Q_P\), one obtains the exact identities

\[
q=-2\chi(\mathcal O_P)\ge0,
\qquad
\chi(\mathcal O_C)=\chi(\mathcal O_R)-w-\frac q2,
\tag{2}
\]

\[
\boxed{
e(X)=q+2w-2\chi(\mathcal O_R)-\lambda.
}
\tag{3}
\]

In particular,

\[
\boxed{
\chi(\mathcal O_C)\le c-1,
\qquad
h^{2,1}(X)-h^{1,1}(X)\le c-1+\frac{\lambda}{2}.
}
\tag{4}
\]

If \(\lambda=0\), this gives \(h^{2,1}(X)\le h^{1,1}(X)+c-1\) without a simple-singularity or reduced-curve assumption. If \(\lambda>0\), the earlier strict curve-degree budget improves the second inequality to

\[
h^{2,1}(X)-h^{1,1}(X)\le c-2+\frac{\lambda}{2}.
\tag{5}
\]

These are complete derived statements, pending independent review. They do not bound \(\lambda\), force every component to be generically Kupka, or prove unrestricted Hodge boundedness.

## Input from the persistent class

The existing [Persistent Kupka curve](persistent-kupka-curve.md) gives

\[
0\ne\sigma\in H^0(C,\omega_C\otimes N^{-1}|_C),
\qquad
N[C]=0,
\tag{6}
\]

where \(C\) and \(\omega_C\) are Cohen–Macaulay and pure of dimension one. It also gives a generic dichotomy on each irreducible component:

* At a Kupka generic point, the transverse singular ideal is a complete intersection \((A,B)\). The coefficient \(\delta=B_x-A_y\) is a unit, so \(\sigma\) generates the dualizing module at that generic point. The transverse complete intersection may be nonreduced.
* At a non-Kupka generic point, canonicity makes the transverse linear part invertible with trace zero. The ideal is the reduced ideal \((x,y)\), and holomorphic division gives \(\sigma=0\) at that generic point.

The primary classification is [Loray–Pereira–Touzet, Propositions 3.3 and 3.5, pp. 6–8](https://arxiv.org/pdf/1107.1538). The nonzero global class is obtained from [Massri–Molinuevo–Quallbrunn, Proposition 3.8](https://arxiv.org/pdf/1909.00724) and \(H^1(X,N^{-1})=0\), as explained in the preceding note. Those results are used here without reproving them.

The distinction between a generic generator and an arbitrary nonzero element of a nonreduced dualizing module is essential. The generator assertion is supplied by the Kupka condition.

## The subcurve selected by the class

Let

\[
J=\operatorname{Ann}_{\mathcal O_C}(\sigma),
\qquad
\mathcal O_P=\mathcal O_C/J.
\tag{7}
\]

Multiplication by \(\sigma\) identifies \(\mathcal O_P\) with its image in \(\omega_C\otimes N^{-1}\). Since this target is pure of dimension one, \(\mathcal O_P\) has no nonzero subsheaf supported at finitely many points. Thus \(P\) is a pure Cohen–Macaulay curve. It is nonempty by (6).

At a Kupka generic point, \(\sigma\) generates the dualizing module, so it has zero annihilator. Therefore \(P\) has exactly the same generic local ring as \(C\) there, including its nilpotents and multiplicity. At a non-Kupka generic point, \(\sigma=0\), so \(P\) is absent.

Let \(R\) be the reduced union of the remaining irreducible components of \(C\), namely those of generic holomorphic-division type. Give \(R\) the reduced induced scheme structure. The canonical classification ensures that its generic local rings agree with those of \(C\). In particular, no transverse nonreduced multiplicity is discarded on this side of the decomposition.

Consider the natural map

\[
\mathcal O_C\longrightarrow\mathcal O_P\oplus\mathcal O_R.
\tag{8}
\]

It is injective at every generic point, by the preceding description. Its kernel therefore has finite support. Purity of \(\mathcal O_C\) makes that kernel zero. This proves the scheme-theoretic union \(C=P\cup R\).

There are no common one-dimensional components. Hence \(W=P\cap R\) is finite, and the ordinary union sequence gives

\[
0\longrightarrow\mathcal O_C
\longrightarrow\mathcal O_P\oplus\mathcal O_R
\longrightarrow\mathcal O_W
\longrightarrow0.
\tag{9}
\]

This argument controls the full scheme at the exceptional points. It does not assume that \(C\) is the disjoint union of its generic transverse products, nor that its components meet transversely.

## Duality on the selected subcurve

For the closed immersion \(i:P\hookrightarrow C\), finite duality gives

\[
i_*\omega_P
\simeq
\mathcal H om_{\mathcal O_C}(i_*\mathcal O_P,\omega_C).
\tag{10}
\]

This formula holds without assuming that \(C\) or \(P\) is Gorenstein; see [Stacks Project, Lemma 53.4.5](https://stacks.math.columbia.edu/tag/0E31). It can also be read directly from the characterization of a dualizing module: for a coherent sheaf \(F\) on \(P\), adjunction and curve duality identify

\[
\operatorname{Hom}_P
\bigl(F,\mathcal H om_C(\mathcal O_P,\omega_C)\bigr)
\simeq H^1(P,F)^*.
\]

By definition of \(J\), the section \(\sigma\) is annihilated by the ideal of \(P\). Therefore (10), tensored with \(N^{-1}\), regards it as a section

\[
\sigma_P\in H^0(P,\omega_P\otimes N^{-1}|_P).
\tag{11}
\]

It is a generator at every generic point of \(P\), since all those points are Kupka and \(P\) agrees with \(C\) there. Multiplication by \(\sigma_P\) has kernel of finite support, hence zero by purity of \(\mathcal O_P\). Its cokernel has finite support. This proves (1).

Nefness of \(N\) and \(N[C]=0\) imply that \(N\) has degree zero on every irreducible component of \(C\). Since \([P]\) is an effective subcycle of \([C]\), one has \(N[P]=0\).

Serre duality and the degree formula for a line bundle on a proper, possibly nonreduced curve now give

\[
\chi(\omega_P\otimes N^{-1}|_P)
=-\chi(N|_P)
=-\chi(\mathcal O_P).
\tag{12}
\]

For these statements in exactly this generality, see [Stacks Project, Remark 53.4.3](https://stacks.math.columbia.edu/tag/0E31) and [Section 53.5, formulas 53.5.0.1–53.5.0.4](https://stacks.math.columbia.edu/tag/0B5B). The intersection \(N[P]\) includes the generic scheme multiplicities.

Taking Euler characteristics in (1) proves \(q=-2\chi(\mathcal O_P)\). Taking them in (9) gives the second identity in (2). Finally, the established foliation identity

\[
e(X)=-2\chi(\mathcal O_C)-\lambda
\]

gives (3).

## Curve budget

Since \(R\) is reduced and projective over \(\mathbf C\),

\[
\chi(\mathcal O_R)
=b_0(R)-h^1(R,\mathcal O_R)
\le b_0(R),
\tag{13}
\]

where \(b_0(R)\) is the number of connected components. Use \(b_0(\varnothing)=0\). If \(r_R\) is the number of irreducible components, then

\[
b_0(R)\le r_R\le H[R].
\]

Moreover \([C]=[P]+[R]\), and the nonempty effective curve \(P\) has \(H[P]\ge1\). Equations (2) and (13) therefore give the more precise inequality

\[
\chi(\mathcal O_C)
\le b_0(R)-w-\frac q2
\le H[C]-H[P]-w-\frac q2.
\tag{14}
\]

The existing Chern budget is \(H[C]\le c_2(X)H=c\); see [Foliation Chern defect](foliation-chern-defect.md). Thus \(\chi(\mathcal O_C)\le c-1\), proving (4).

When \(\lambda>0\), that same note proves \(H[C]\le c-1\): equality in the original Chern budget would make the foliation tangent sheaf locally free and force \(\lambda=0\). Combining this stricter budget with \(H[P]\ge1\) gives \(\chi(\mathcal O_C)\le c-2\), proving (5).

The degree bound counts actual components and multiplicities. It does not require a very ample polarization or a genus bound for arbitrary multiple structures.

## Remaining obstruction

If \(R=\varnothing\), this specializes to the earlier formula \(e=q-\lambda\). The new decomposition allows \(R\ne\varnothing\) and isolates its entire contribution in a reduced curve. Thus proving that all generic components are Kupka is no longer necessary merely to bound \(\chi(\mathcal O_C)\).

The unresolved quantitative term is \(\lambda\). An upper bound for it in terms of the polarization data would now produce a Hodge-difference bound without further control of the nonreduced pure curve. The sharper Euler-sign question requires

\[
\lambda\le q+2w-2\chi(\mathcal O_R),
\]

which is not proved here. Neither all-power line-bundle acyclicity nor the existence of \(\sigma\) has yet supplied that punctual comparison.
