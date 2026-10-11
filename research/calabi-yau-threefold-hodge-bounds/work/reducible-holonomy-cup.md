# Reducible holonomy and the relative cup product

Date: 2026-10-12.

Status: conditional deductions with proofs. The condition is the established real, cup-compatible realization of relative cohomology in the degree-two cohomology of a smooth projective Calabi–Yau threefold. These deductions do not construct a toric degeneration or prove that an arbitrary local system is geometrically realizable.

## Setup

Let \(M\) be a connected compact oriented three-manifold with nonempty boundary, and let \(L\) be a real local system of rank three with trivial determinant. Put

\[
V=H^1(M,\partial M;L),\qquad n=\dim_{\mathbb R}V,
\qquad
\mu:\operatorname{Sym}^2V\longrightarrow
H^2(M,\partial M;\wedge^2L).
\]

The product is symmetric because both the degree-one cohomological factors and the coefficient wedge change sign upon interchange. Assume that a real linear map

\[
\eta:V\longrightarrow H^{1,1}(X;\mathbb R),
\qquad u=\dim\ker\eta,
\]

is compatible with this cup product. For an ample class \(H\), write

\[
q_H(a,b)=\int_X\eta(a)\eta(b)H
=\ell_H(\mu(a,b)).
\]

The Hodge index theorem gives the ambient form signature \((1,h^{1,1}(X)-1)\). In particular, a real subspace of \(V\) on which the full product \(\mu\) vanishes has image of dimension at most one. The [polarized cup note](polarized-cup-rank.md) supplies the general factorization, trace comparison, and necessary signature condition used here.

For the scalar signature assertions, the displayed factorization includes the geometric period comparison: orient \(M\) and normalize the flat determinant volume by the geometric trace, so that for the absolute class \(\kappa_M\in H^1(M;L)\) representing the polarization functional,

\[
q_H(a,b)=\left\langle
a\smile r(b)\smile\kappa_M,[M,\partial M]
\right\rangle_{\det L},
\]

where \(r:H^1(M,\partial M;L)\to H^1(M;L)\). This comparison is a hypothesis supplied by the geometric realization, not a consequence of \(\det L=1\) for an arbitrary local system. On connected \(M\), changing the determinant convention changes the coefficient normalization by a nonzero scalar. It does not imply that the polarization evaluates nontrivially on every coefficient subsystem: the scalar \(s_H\) below can still be zero. The cup-zero assertions do not depend on the sign or scale of this normalization.

In the toric localization application, the established loss is \(u=h^0(P,E_{\mathrm{loc}})\le 2b_0(P')\le c\). The symbol \(E_{\mathrm{loc}}\) denotes that localization sheaf and is unrelated to the rank-two subsystem \(E\subset L\) used below. Every bound here concerns \(n=\dim V\); substitution into a Hodge-number estimate still uses the established localization formula and its correction term.

## Invariant line

**Proposition.** If \(R\subset L\) is a real flat subsystem of rank one, then the coefficient inclusion induces an injection

\[
H^1(M,\partial M;R)\hookrightarrow V,
\]

whose image has identically zero pairwise cup product. Consequently

\[
\dim H^1(M,\partial M;R)\le u+1.
\]

**Proof.** For every local system \(Q\), \(H^0(M,\partial M;Q)=0\): a global parallel section vanishing on the nonempty boundary vanishes everywhere. Apply the long exact coefficient sequence to \(0\to R\to L\to L/R\to0\); the zero group \(H^0(M,\partial M;L/R)\) gives the stated injection. Naturality of cup products makes the product of two classes from \(R\) factor through \(\wedge^2R=0\). Their realized image is therefore totally isotropic for the Hodge form and has dimension at most one. Its realization kernel has dimension at most \(u\). \(\square\)

This proposition is specifically about a real line. A complex eigenline that is exchanged with another eigenline by conjugation does not by itself give a real totally isotropic subspace of the asserted dimension.

## Split character

**Proposition.** Suppose \(L=R_1\oplus\cdots\oplus R_k\) is a direct sum of real rank-one local systems. Let \(s\) be the number of summands with nonzero \(H^1(M,\partial M;R_i)\). Then

\[
n\le u+s\le u+k.
\]

**Proof.** Cohomology respects this direct sum. Each summand has realized image of dimension at most one by the invariant-line proposition, so the image of their sum has dimension at most \(s\). Thus \(n=u+\dim\eta(V)\le u+s\). This uses the single realization kernel only once. \(\square\)

For a knot exterior \(M=S^3\setminus\nu K\), a real rank-one character factors through the meridional abelianization \(\pi_1(M)\to\mathbb Z\). Write \(R_\lambda\) for the character sending a meridian to \(\lambda\in\mathbb R^*\). The two elementary vanishing statements are

\[
H^1(M,\partial M;R_1)=0,
\qquad
H^*(M;R_{-1})=H^*(M,\partial M;R_{-1})=0.
\]

The first follows from Poincaré–Lefschetz duality and \(H_2(M;\mathbb R)=0\). For the second, a Seifert matrix \(S\) presents the Alexander module by \(tS-S^{\mathsf T}\); this presentation is stated in [Friedl–Powell, Introduction](https://friedl.app.uni-regensburg.de/papers/blanchfield-pairing-for-knots_121315-untwisted.pdf). Since \(S-S^{\mathsf T}\) is the unimodular intersection matrix of a Seifert surface,

\[
\Delta_K(-1)\equiv\Delta_K(1)\equiv1\pmod2.
\]

Hence \(\Delta_K(-1)\ne0\). Specialization at \(t=-1\) has no \(H_0\) contribution because \(t-1\) is invertible there, and the Alexander presentation gives zero \(H_1\). Absolute \(H^0\) vanishes, absolute \(H^3\) vanishes because the boundary is nonempty, and Euler characteristic then gives \(H^2=0\). The boundary torus is acyclic because its meridian acts by \(-1\), giving relative acyclicity as well.

For \(\lambda\ne1\), the boundary is likewise acyclic and the relative degree-one dimension is the Alexander nullity at \(\lambda\). The possible inversion from coefficient conventions does not change that nullity: the matrices \(\lambda^{-1}S-S^{\mathsf T}\) and \(\lambda S-S^{\mathsf T}\) have equal nullity, because

\[
\lambda^{-1}S-S^{\mathsf T}
=-\lambda^{-1}(\lambda S-S^{\mathsf T})^{\mathsf T}.
\]

Thus an invariant real eigenline bounds the corresponding Alexander nullity by \(u+1\). More strongly, in the reciprocal real split case

\[
L=R_1\oplus R_\lambda\oplus R_{\lambda^{-1}},
\qquad n\le u+2.
\]

If all rank-one summands are integral rank-one local systems, every meridian eigenvalue is \(1\) or \(-1\), and \(V=0\). A real splitting of an integral higher-rank representation need not be an integral rank-one splitting, so this last conclusion has the extra integral-summand hypothesis.

## Integral invariant plane

Assume from now on that \(M\) is a knot exterior and that an integral rank-three determinant-one local system \(L_{\mathbb Z}\) has a monodromy-invariant rational plane. Its intersection with \(L_{\mathbb Z}\) is saturated; after extension of scalars it gives an exact sequence

\[
0\longrightarrow E\longrightarrow L
\longrightarrow R_\chi\longrightarrow0,
\qquad \chi\in\{1,-1\}.
\]

Here \(\chi\) records the meridian action on the integral rank-one quotient. Since \(\det L=1\), \(\det E=R_{\chi^{-1}}=R_\chi\). The relative long exact coefficient sequence and the vanishing above give an **isomorphism**

\[
H^1(M,\partial M;E)\xrightarrow{\sim}V.
\]

Injectivity uses \(H^0(M,\partial M;R_\chi)=0\); surjectivity uses \(H^1(M,\partial M;R_\chi)=0\). No splitting of the extension is needed.

**Proposition.** If \(\chi=-1\), then \(\mu(V,V)=0\), and therefore

\[
n\le u+1.
\]

**Proof.** After the preceding identification, the product factors through

\[
H^2(M,\partial M;\wedge^2E)
=H^2(M,\partial M;R_{-1})=0.
\]

Apply the real cup-zero bound. \(\square\)

If the meridian of \(L\) is unipotent, its action on every rank-one quotient is \(+1\). Thus the \(\chi=-1\) proposition is a complete obstruction for that algebraic case, but that case does not occur under the unipotent-meridian hypothesis.

## Trivial quotient and scalar form

Suppose instead that \(\chi=1\). Choose a parallel volume form on \(E\). Since

\[
H^2(M,\partial M;\det E)
\cong H^2(M,\partial M;\mathbb R)\cong\mathbb R,
\]

the \(E\)-valued cup product defines a real symmetric scalar form \(b\) on \(V\cong H^1(M,\partial M;E)\). Its inclusion into \(H^2(M,\partial M;\wedge^2L)\) may be zero. In either case there is a scalar \(s_H\in\mathbb R\) such that

\[
q_H=s_H b.
\]

The following necessary conditions are exact consequences of this factorization and the Lorentz signature.

* If \(s_H=0\), then \(n\le u+1\).
* If \(s_H\ne0\), then

    \[
    \min\{i_+(b),i_-(b)\}\le1,
    \qquad
    u\le\operatorname{nullity}(b)\le u+1.
    \]

* If \(s_Hb\) has a positive vector, its nullity is exactly \(u\).

Indeed, the radical of the pulled-back form consists of \(\ker\eta\) together with the inverse image of the radical of the restricted ambient Hodge form. A restriction of a Lorentz form has radical dimension at most one; if it contains a positive vector, that restriction is nondegenerate. These are signature restrictions, not a uniform bound on \(n\) when \(b\) has a large definite part.

The determinant triple product on \(V\) is identically zero in this invariant-plane case, since every class comes from \(E\) and \(\wedge^3E=0\). This cubic vanishing does **not** imply that \(b\), the full relative product, or \(q_H\) vanishes.

## Compact rotation criterion

Suppose, in addition to the trivial quotient, that the holonomy of \(E\) preserves a positive-definite inner product and its orientation. Then \(E\) has a parallel complex structure \(J\) preserving its volume form. It induces \(J^2=-1\) on \(V\), and naturality gives

\[
b(Ja,Jb)=b(a,b).
\]

Therefore both positive and negative indices of \(b\), as well as its nullity, are even. If \(s_H\ne0\), the preceding minimum-index bound forces \(b\) to be semidefinite. More precisely, \(q_H=s_Hb\) must be negative semidefinite, because a nonzero positive index would be at least two. Its even nullity must be one of \(u,u+1\).

Thus a mixed-sign scalar form \(b\) excludes the proposed realization whenever \(s_H\ne0\). If \(s_H=0\), the separate bound \(n\le u+1\) already applies. In particular, for a candidate with \(n>u+1\), mixed signature is an unconditional obstruction under the stated realization and compact-rotation hypotheses. A large definite \(b\) is not excluded by this argument.

This criterion concerns the actual cup form \(b\). It does not identify \(b\) with a Levine–Tristram signature jump or with a specialized Blanchfield form. [Nosaka, *Twisted cohomology pairings of knots I*](https://arxiv.org/abs/1602.01129) supplies a diagrammatic method for bilinear twisted cup pairings; an identification with a particular linking or signature form requires its own comparison argument.

## Orthogonal meridian limitation

**Lemma.** A nontrivial rank-one transvection \(T=I+v\otimes\alpha\), with \(\alpha(v)=0\), cannot preserve a nondegenerate symmetric real bilinear form \(g\).

**Proof.** Put \(\beta=g(v,-)\). Preservation of \(g\) gives

\[
\alpha(x)\beta(y)+\beta(x)\alpha(y)
+g(v,v)\alpha(x)\alpha(y)=0
\]

for every \(x,y\). Taking \(x\in\ker\alpha\) and \(\alpha(y)=1\) shows that \(\beta\) vanishes on \(\ker\alpha\), hence \(\beta=t\alpha\). Then \(g(v,v)=t\alpha(v)=0\), and the displayed identity implies \(2t\alpha(x)\alpha(y)=0\), so \(t=0\). Therefore \(v\) lies in the radical of \(g\), a contradiction. \(\square\)

Consequently, a rank-three orthogonal-monodromy argument does not treat a knot meridian that is a nontrivial simple toric shear of rank one. Nontrivial unipotents in \(SO(2,1)\) have a different Jordan type, with rank-two \(T-I\).

If integral monodromy preserves a positive-definite form, its image is finite: a discrete integral matrix group intersects a compact orthogonal group in finitely many elements. A unipotent meridian in such a group is the identity. A knot group is normally generated by a meridian, so the entire representation is then trivial and \(V=0\). The compact-rotation signature criterion is therefore useful for broader algebraic candidates, but supplies no nontrivial compact integral candidate with unipotent knot meridian.

## Remaining gap

The results apply to prime and hyperbolic knot exteriors without any connected-sum or separating-sphere hypothesis. They bound real split-character growth and the integral invariant-plane case with sign quotient, and they give a scalar signature test in the trivial-quotient case. They do not bound a large definite scalar cup form for an \(SL_2(\mathbb R)\) subsystem, nor arbitrary irreducible \(SL_3(\mathbb Z)\) holonomy.

Determinant one provides \(\wedge^2L\cong L^*\); it does not provide an invariant symmetric form on \(L\). A Hermitian twisted Blanchfield argument therefore needs additional self-duality or unitary structure. This is an explicit input in [Powell, *Twisted Blanchfield pairings and symmetric chain complexes*](https://arxiv.org/abs/1605.06800), and cannot be inferred from the determinant condition alone.
