# Canonical reduction inside a smooth quadric

Date: 2026-10-23. Status: a complete pointed-hyperplane proof that every normal intersection of two quadrics in a smooth quadric fourfold is canonical; and an intrinsic exclusion of finite nonempty non-klt loci for normal quadric-cubic intersections in the same ambient quadric. These deductions remain subject to independent review. Nonnormal targets and normal quadric-cubic targets with a non-klt curve remain outside the conclusion.

## Setting

Work over \(\mathbf C\). Let

\[
Q=Q^4\subset\mathbf P^5
\]

be a smooth quadric, and let \(T\subset Q\) be an integral divisor cut out by a degree-\(A\) hypersurface, where \(A=2\) or \(3\). Write \(h=\mathcal O_T(1)\). When \(T\) is normal, it is a Gorenstein Fano threefold, with

\[
-K_T=(4-A)h.
\tag{1}
\]

The arguments below depend only on this embedded target. They require no signed boundary, conductor estimate, finite generation hypothesis, or rational connectedness assumption.

## A cone cannot lie nondegenerately in a smooth quadric

**Lemma.** Let \(V\subset\mathbf P^N\) be a projective variety covered by lines through one point \(v\in V\). If a quadric \(Q'\) contains \(V\) and is smooth at \(v\), then

\[
V\subset T_vQ'.
\tag{2}
\]

In particular, a nondegenerate projective cone cannot be contained in a smooth quadric.

**Proof.** Write the quadric as \(q=0\), with associated symmetric bilinear form \(B_q\). If the line joining \([v]\) to \([w]\) is contained in \(Q'\), then \(q(v)=q(w)=B_q(v,w)=0\). The last equation places the line in the tangent hyperplane \(B_q(v,-)=0\). The covering lines therefore place all of \(V\) there. Smoothness at \(v\) makes this a proper hyperplane. \(\square\)

## Every normal intersection of two quadrics is canonical

**Theorem.** If \(A=2\) and \(T\) is normal, then \(T\) has canonical singularities everywhere.

**Proof.** Fix an arbitrary point \(p\in T\). Choose a sufficiently general hyperplane \(H\subset\mathbf P^5\) through \(p\). It can simultaneously satisfy the following conditions:

* \(Q_H=Q\cap H\) is a smooth quadric threefold;
* \(H\) contains no curve component of \(\operatorname{Sing}T\);
* \(S=T\cap H\) is smooth outside \((\operatorname{Sing}T\cap H)\cup\{p\}\).

The first two are open conditions on the hyperplanes through \(p\); the third follows from Bertini on the smooth locus of \(T\), since the hyperplanes through \(p\) have no other base point. Normality of the threefold gives \(\dim\operatorname{Sing}T\le1\). Consequently \(S\) is smooth outside finitely many points.

The surface \(S\subset H\simeq\mathbf P^4\) is a complete intersection of two quadrics. It is Cohen–Macaulay, so the preceding regularity in codimension one and Serre's criterion imply that \(S\) is normal. Its Koszul resolution gives

\[
H^0(S,\mathcal O_S)=\mathbf C,
\qquad
H^0(\mathbf P^4,\mathcal I_S(1))=0.
\tag{3}
\]

Thus \(S\) is connected, hence integral because it is normal, and it is nondegenerate in \(\mathbf P^4\). Adjunction gives

\[
-K_S=\mathcal O_S(1),
\qquad
K_S^2=4.
\tag{4}
\]

The classification of normal Gorenstein del Pezzo surfaces says that \(S\) is canonical, or its minimal resolution is a ruled surface \(\pi:Z=\mathbf P_E(\mathcal O_E\oplus\mathcal L)\to E\) over a smooth elliptic curve, with \(\deg\mathcal L<0\), and the resolution \(\mu:Z\to S\) contracts the negative section \(E_0\). This is Hidaka–Watanabe, Theorem 2.2, restated precisely in [Bernasconi–Martin, Proposition 2.9](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/bounding-geometrically-integral-del-pezzo-surfaces/9FCDDEAB54D232BE1CE78FE2B57C0BC7#sec2). The cone conclusion also follows from the surface case of [Ishii's cone proposition, pp. 335–336](https://www.numdam.org/item/CM_1991__77_3_335_0.pdf#page=2).

Suppose the second case occurs. Since \(E_0\) is the only exceptional curve, write \(K_Z=\mu^*K_S+aE_0\). Adjunction to the elliptic curve gives \(K_ZE_0=-E_0^2\), while \(\mu^*K_SE_0=0\), so \(a=-1\). A ruling fiber \(F\simeq\mathbf P^1\) satisfies \(K_ZF=-2\) and \(E_0F=1\). Therefore

\[
\mu^*(-K_S)F=-(K_Z+E_0)F=1.
\tag{5}
\]

In the embedding (4), each ruling fiber consequently maps to a line. Every such line passes through \(v=\mu(E_0)\), and these lines cover \(S\). Applying (2) to the smooth quadric \(Q_H\subset\mathbf P^4\) yields \(S\subset T_vQ_H\), contradicting (3). The second case is impossible, so \(S\) is canonical, equivalently Du Val, and in particular klt.

The divisor \(S\subset T\) is normal and Cartier, and \(K_T+S\) is Cartier. Inversion of adjunction gives that \((T,S)\) is plt near \(S\); see [Kollár–Mori, Theorem 5.50(1), Chapter 5](https://www.cambridge.org/core/books/abs/birational-geometry-of-algebraic-varieties/singularities-of-the-minimal-model-program/12C833582BD42D6DFD60633A794D37C8). Removing the effective boundary gives that \(T\) is klt near \(p\). Its discrepancies are integers because \(K_T\) is Cartier, so klt is canonical here. Since \(p\) was arbitrary, the conclusion holds everywhere. \(\square\)

The choice of a hyperplane through each prescribed point is essential to the argument. A single unrestricted general hyperplane would miss isolated non-klt points and would only control the generic point of each singular curve.

## No finite nonempty non-klt locus

**Proposition.** Suppose \(A=2\) or \(3\) and \(T\) is normal. Its non-klt locus cannot be finite and nonempty. In particular, if a normal \((2,3)\) complete intersection in \(Q\) is not canonical, its non-klt locus contains a curve.

**Proof.** For a normal Gorenstein variety over \(\mathbf C\), rational singularities are equivalent to canonical singularities; canonical and klt singularities agree because the discrepancies are integers. Thus the nonrational and non-klt loci agree here.

Assume this locus is finite and nonempty. [Ishii, Theorem, p. 336](https://www.numdam.org/item/CM_1991__77_3_335_0.pdf#page=3), identifies \(T\) with the contraction of the negative section \(E\) in a bundle

\[
\pi:Y=\mathbf P_B(\mathcal O_B\oplus\mathcal L)\longrightarrow B,
\qquad \mu:Y\longrightarrow T,
\tag{6}
\]

where \(\mathcal L\) is ample and \(B\) is a normal K3 surface. The K3 alternative follows from the Gorenstein hypothesis in part (ii) of Ishii's theorem; its other quasi-Gorenstein alternative is an abelian surface. The negative section is contracted to one point \(v\).

Over the smooth locus of \(B\), adjunction to \(E\), using \(K_B\sim0\), gives

\[
K_Y=\mu^*K_T-E.
\tag{7}
\]

For a general ruling fiber \(F\simeq\mathbf P^1\), equations (1) and (7) imply

\[
1=\mu^*(-K_T)F=(4-A)\mu^*hF.
\tag{8}
\]

If \(A=2\), this contradicts the integrality of the degree of the Cartier bundle \(\mu^*h\) on \(F\).

If \(A=3\), equation (8) says that the ruling fibers map to lines in the given \(h\)-embedding \(T\subset\mathbf P^5\). The lines pass through \(v\) and cover a dense subset of \(T\). Hence (2) puts \(T\) in the tangent hyperplane to \(Q\) at \(v\), which contradicts the nondegeneracy of the complete intersection \(T\). This proves the proposition. \(\square\)

This consequence uses the given projective embedding to exclude Ishii's cone directly. It does not need a separate argument that a resolution of \(T\) is rationally connected. The stronger theorem in the preceding section already excludes every non-klt locus when \(A=2\).

## Limit of a Fano type replacement

A projective birational modification cannot turn a remaining normal non-klt target into a Fano type source over that target. More precisely, if \(g:W\to T\) is a surjective morphism of normal projective varieties and \(W\) is of Fano type, then \(T\) is of Fano type by [Gongyo–Okawa–Sannai–Takagi, Corollary 5.5](https://arxiv.org/pdf/1201.1133#page=20). Since \(K_T\) is Cartier, Fano type would make \(T\) klt, contrary to the remaining hypothesis.

Consequently, within the normal Fano sector \(A=2,3\), the remaining non-klt branch is a \((2,3)\) target with a non-klt curve. A proof for that branch must use its actual geometry, a valid log-canonical finite-generation result, or another mechanism; a global Fano type modification over the same target cannot supply the missing argument. No claim about the nonnormal branch or normal noncanonical targets with \(A\ge4\) is made here. In particular, the present argument does not control a signed boundary's bounded nonplane remainder on a target with \(A\ge4\).
