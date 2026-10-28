# Abelian surface descent in the genus-two branch

Date: 2026-10-28. Status: complete surface arguments at the stated hypotheses, awaiting independent review.

## The surface obstruction

The [genus-two exclusion](kernel-genus-two-exclusion.md) reduces a possible ordinary curve-family quotient to a surface birational to an abelian surface. The needed obstruction is the following elementary statement.

**Theorem.** Let \(S\) be a complex abelian surface containing a smooth integral curve \(\Theta\) of genus two. If \(M\) is a nef line bundle with
\[
M\Theta=2,
\tag{1}
\]
then
\[
h^0(S,M)\le1.
\tag{2}
\]

In particular, sections of \(M\) cannot restrict to a basepoint-free positive-degree linear system on \(\Theta\). This includes the case \(M^2=0\); it is not sufficient to check only principal-polarization line bundles.

### The principal curve

Adjunction gives \(\Theta^2=2\). Every irreducible curve \(C\) on an abelian surface has \(C^2\ge0\): its normalization has genus at least one because an abelian variety contains no rational curve, and
\[
C^2=2p_a(C)-2\ge0.
\]
Thus \(\Theta\) is nef. If \(\Theta C=0\) for a nonzero effective curve, the Hodge index theorem and \(\Theta^2>0\) would give \(C^2<0\). Hence \(\Theta\) is ample. It is a principal polarization because its square is two.

For the elementary abelian-variety inputs, see [Milne, *Abelian Varieties*, v2.0, I, Corollary 1.2 and Proposition 3.9][milne]: a morphism between abelian varieties is a translation of a homomorphism, and every morphism from a rational curve to an abelian variety is constant. These imply, in particular, that a smooth elliptic curve on \(S\) is a translate of an elliptic subgroup.

### Positive square

Hodge index and (1) imply
\[
0\le M^2\le\frac{(M\Theta)^2}{\Theta^2}=2.
\tag{3}
\]
Riemann–Roch on an abelian surface shows that \(M^2\) is even. Hence \(M^2=0\) or \(2\).

If \(M^2=2\), the same absence of negative curves and the Hodge index theorem show that \(M\) is ample. Kodaira vanishing and Riemann–Roch give
\[
h^0(S,M)=\chi(S,M)=\frac{M^2}{2}=1.
\tag{4}
\]

### Square zero

Suppose \(M^2=0\). If \(M\) has no section, (2) holds. Otherwise choose a nonzero effective divisor
\[
D=\sum_i m_iC_i\in|M|.
\]
Every \(C_i^2\) and every intersection of distinct \(C_i\)'s is nonnegative. Since \(D^2=0\), all these terms vanish.

Adjunction now gives \(p_a(C_i)=1\). The normalization has genus at least one, so its delta invariant is zero: each \(C_i\) is a smooth elliptic curve. The zero pairwise intersections force them to be translates of the same elliptic subgroup \(E\subset S\). Indeed, two different elliptic subgroup directions generate \(S\), and any translates then have positive intersection.

Let
\[
q:S\longrightarrow B=S/E
\]
be the elliptic quotient. The divisor \(D\) is the pullback of a positive effective divisor \(Z\) on \(B\). Set \(k=\deg Z=\sum_i m_i\). Since \(q\) has connected fibers,
\[
M\simeq q^*\mathcal O_B(Z),\qquad
h^0(S,M)=h^0(B,\mathcal O_B(Z))=k.
\tag{5}
\]

The restriction \(q|_\Theta:\Theta\to B\) is a nonconstant finite morphism of degree \(\Theta E\). Degree one is impossible: a degree-one finite morphism between smooth curves is an isomorphism, whereas their genera are two and one. Therefore
\[
\Theta E\ge2.
\tag{6}
\]
Combining (1), (5), and (6) gives
\[
2=M\Theta=k(\Theta E)\ge2k.
\]
Hence \(k=1\), and (2) follows. This proves the theorem without invoking a classification of decomposable principal polarizations. \(\square\)

## Descent through surface blowdowns

The obstruction persists on a smooth surface birational to \(S\), provided the genus-two curve avoids the exceptional locus.

**Lemma.** Let \(\pi:F\to S\) be a birational morphism between smooth projective surfaces, let \(N\) be a nef line bundle on \(F\), and let \(D\subset F\) be a smooth curve disjoint from the exceptional locus. Write \(\Theta=\pi(D)\) and \(M=\pi_*N\) as a divisor class. Then \(M\) is an actual nef line bundle on \(S\),
\[
M\Theta=ND,\qquad
h^0(F,N)\le h^0(S,M).
\tag{7}
\]

**Proof.** Factor \(\pi\) into point blowups and argue one step at a time. For one blowup, with exceptional curve \(E\), write
\[
N=\pi^*M-aE,\qquad a=NE\ge0.
\tag{8}
\]
The coefficient is an integer. For every curve \(C\subset S\), with strict transform \(\widetilde C\),
\[
MC=N\widetilde C+a\,\operatorname{mult}_pC\ge0,
\tag{9}
\]
so \(M\) is nef. Equation (8) also gives an injection of section spaces
\[
H^0(F,N)\hookrightarrow H^0(F,\pi^*M)=H^0(S,M).
\tag{10}
\]
When \(D\) avoids the exceptional locus, its intersection with the effective difference in (8) is zero. This gives the equality in (7). Iteration proves the lemma. \(\square\)

Consequently, if \(S\) is abelian, \(\Theta\) is smooth of genus two, and \(ND=2\), then
\[
h^0(F,N)\le1.
\tag{11}
\]
No extension of a rational threefold fibration to a morphism on its original model is needed for this surface statement.

## Why the curve avoids the minimal-model exceptional locus

The following standard calculation records the exact input needed in applying the preceding lemma.

Let \(F\) be a smooth projective surface with \(\kappa(F)\ge0\), and let \(D\subset F\) be a smooth integral curve with
\[
D^2=2,\qquad K_FD=0.
\tag{12}
\]
The curve \(D\) is nef and big: it intersects every other irreducible curve nonnegatively, and its square is positive. For a minimal-model morphism \(\pi:F\to S\),
\[
K_F=\pi^*K_S+\sum_i a_iE_i,\qquad a_i>0,
\tag{13}
\]
and \(K_S\) is nef. Every term in (13) has nonnegative intersection with \(D\). Equation (12) forces
\[
DE_i=0\quad\text{for all }i,\qquad
D\pi^*K_S=0.
\tag{14}
\]
Thus \(D\) is disjoint from every exceptional curve. Its image \(\Theta\) remains smooth and has square two.

The Hodge index theorem on \(S\), applied to the nef class \(K_S\) orthogonal to the big nef \(\Theta\), gives \(K_S\equiv0\). If \(p_g(F)>0\), the minimal surface is K3 or abelian. The [main genus-two argument](kernel-genus-two-exclusion.md) supplies the surface \(F\), proves \(K_F\) effective by restricting the resolution discrepancy divisor, and excludes the K3 case using the actual source parameterization. That effectivity gives both \(\kappa(F)\ge0\) and \(p_g(F)>0\). The present note only needs the resulting abelian case, for which (11) applies.

## Application to the supplied gradient system

At the distinguished common point the retained actual package has
\[
\mathcal O_Y^{\oplus3}\twoheadrightarrow I_{B_0}\otimes L,
\qquad
L\text{ nef and big},\qquad
\operatorname{codim}_Y B_0=2.
\tag{15}
\]
Thus the three sections of \(L\) generate it outside \(B_0\).

A general ordinary transposed curve \(D_x\) avoids \(B_0\). Indeed the original evaluation \(r:\mathcal Z\to Y\) is flat of relative dimension one, so
\[
\dim r^{-1}(B_0)\le2.
\]
Its proper image under \(q:\mathcal Z\to X\) has dimension at most two. A general source point lies outside that image. This argument uses the actual flat incidence, rather than a generic-intersection assertion about arbitrary curves.

In the \(b=1\) branch,
\[
L D_x=2.
\tag{16}
\]
The sections from (15) therefore restrict to a basepoint-free linear system of degree two on \(D_x\). Its image in \(H^0(D_x,L|_{D_x})\) has dimension at least two: a one-dimensional positive-degree system has zeros and cannot be basepoint free.

Suppose the surface reduction places this \(D_x\) on a smooth \(F\), disjoint from the resolution and minimal-model exceptional loci, with minimal abelian surface \(S\). Set \(N=L|_F\), using pullback if \(F\) is a resolved fiber. It is nef, and \(ND_x=2\). All the gradient restrictions factor through \(H^0(F,N)\), so they give
\[
h^0(F,N)\ge2.
\tag{17}
\]
But (11) gives \(h^0(F,N)\le1\), a contradiction.

This excludes the residual abelian surface branch once the stated surface reduction has been established. In particular it excludes the actual morphism-to-abelian-surface alternative isolated in [the closed Chow quotient note](kernel-quotient-fiber.md), where no resolution is needed. The main genus-two note applies the same obstruction to the ordinary generic quotient without assuming that its rational map extends on \(Y\).

## Relation to a relative Fourier–Mukai argument

No claim that the full ideal kernel is relative over the quotient base is used. The kernel triangle is
\[
I_{\mathcal Z}\longrightarrow\mathcal O_{X\times Y}
\longrightarrow\mathcal O_{\mathcal Z}.
\tag{18}
\]
Even when the ordinary incidence \(\mathcal Z\) lies over equal base points, the constant middle term has support on the whole product. Thus an equivalence with kernel \(I_{\mathcal Z}\) cannot simply be restricted to generic abelian fibers as though it had relative support.

On the generic fiber, the theta incidence does identify the curve parameter with the appropriate Picard torsor. That geometric observation does not remove the constant term in (18), produce a base-linear equivalence on the whole threefold, or prove extension of the source rational map. The section-count obstruction above avoids all three additional assertions.

## Scope

The abelian degree-two theorem and the surface descent lemma are unconditional elementary surface results over \(\mathbf C\). Their application retains the actual common-point gradient system, flat incidence, and the supplied nef \(L\). No new general Fourier–Mukai partner-finiteness theorem or unrestricted CY3 deformation-finiteness theorem is asserted.

[milne]: https://www.jmilne.org/math/CourseNotes/AV.pdf
