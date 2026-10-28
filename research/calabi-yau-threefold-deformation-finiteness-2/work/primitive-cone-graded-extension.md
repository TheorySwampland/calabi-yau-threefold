# Negative cone smoothing and primitive ample extension

Date: 2026-10-28. Status: an exact algebraic compactification theorem and its converse, with hypotheses separated from the conditional deformation-functor result. The deductions await independent review.

## The precise smoothing condition

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and let \(H\) be an ample line bundle. Retain the full section ring in its original grading,

\[
R=R(X,H)=\bigoplus_{m\ge0}H^0(X,mH).
\]

An **algebraic negative-weight smoothing** here means a finite-type connected positively graded \(\mathbf C\)-algebra \(A\), together with a homogeneous element \(t\) of degree \(w>0\), such that

\[
A\text{ is flat over }\mathbf C[t],\qquad
A/(t)\simeq R\text{ as graded algebras},\qquad
F:=\operatorname{Spec}A/(t-1)\text{ is smooth}.
\tag{1}
\]

The grading extends the given grading of \(R\). Consequently deformation terms containing \(t\) have lower degree in the original cone variables. Condition (1) requires an actual smoothing, not merely a nonzero negative component of \(T^1\).

**Theorem.** The following are equivalent:

1. The full section cone has a smoothing satisfying (1).
2. There is a smooth projective fourfold \(Y\) containing \(X\) as an ample Cartier divisor \(D\), with \(N_{D/Y}\simeq H\).
3. There is a smooth Fano fourfold \(Y\) containing \(X\) as a smooth anticanonical divisor, with \((-K_Y)|_X\simeq H\).

The construction preserves the original integral polarization:

\[
-K_Y=D,\qquad N_{D/Y}=H,\qquad (-K_Y)^4=H^3.
\tag{2}
\]

If \(\operatorname{Pic}(X)=\mathbf Z[H]\), then \(\operatorname{Pic}(Y)=\mathbf Z[D]\); in particular the resulting Fano fourfold has primitive anticanonical class. Neither normal generation of \(H\) nor degree-one generation of \(R\) is assumed.

**Canonical version.** Replacing “\(F\) is smooth” in (1) by “\(F\) is klt” is equivalent to an extension by a canonical Gorenstein Fano fourfold \(Y\), smooth near its ample anticanonical divisor \(X\), with normal bundle \(H\). In this setting the affine fiber is automatically Gorenstein, so klt and canonical are equivalent. The identities (2) remain valid.

When \(\operatorname{Pic}(X)=\mathbf Z[H]\), the canonical version also has \(\operatorname{Pic}(Y)=\mathbf Z[D]\). The injective part of SGA 2 XII 3.6 applies to the Cohen–Macaulay ambient variety, and its image contains the generator \(H\).

## A parameter of degree one

Given (1), make the finite base change \(t=z^w\) and put

\[
B=A\otimes_{\mathbf C[t]}\mathbf C[z]
=A[z]/(t-z^w),\qquad\deg z=1.
\tag{3}
\]

Then \(B/(z)=R\), \(z\) is a nonzerodivisor, and

\[
B/(z-1)=A/(t-1).
\tag{4}
\]

Set

\[
Y=\operatorname{Proj}B,\qquad
D=\operatorname{Proj}B/(z)=X.
\tag{5}
\]

The degree-one localization gives the exact open chart

\[
Y\setminus D
=\operatorname{Spec}(B[z^{-1}])_0
\simeq\operatorname{Spec}B/(z-1)=F.
\tag{6}
\]

No finite quotient appears in (6).

Choose homogeneous generators \(x_i\) of \(R\), of degrees \(a_i\), and lift them to \(B\). Together with \(z\) they generate \(B\): reduce a homogeneous element modulo \(z\), express its reduction in the \(x_i\), and induct on the degree of the remaining quotient by \(z\). Thus (5) embeds in \(\mathbf P(a_1,\ldots,a_N,1)\).

The full-section-ring hypothesis supplies the essential Cartier property. At every point of \(X\), the degrees of its nonzero homogeneous coordinates have greatest common divisor one. Otherwise all sections of \(mH\) would vanish at that point for every \(m\) coprime to this divisor, contrary to global generation of all sufficiently large powers. This is the argument of [Coughlan–Sano, *Smoothing cones over K3 surfaces*, Lemma 5.1](https://epiga.episciences.org/5053/pdf#page=7), stated there for an arbitrary smooth projective base and ample line bundle.

Hence the weighted quotient is free along \(X\), its ambient space is smooth there, and \(\mathcal O_Y(1)\) is invertible near \(D\). On the complement it is trivialized by \(z\). It is therefore an ample line bundle on all of \(Y\), with

\[
\mathcal O_Y(D)=\mathcal O_Y(1),\qquad
\mathcal O_Y(1)|_D=H.
\tag{7}
\]

The divisor \(D\) is Cartier because \(z\) is regular. A local ring whose quotient by a regular element is a regular local ring is itself regular. Since \(D=X\) is smooth, \(Y\) is smooth along \(D\); (6) makes it smooth everywhere.

For completeness, the graded algebras in this argument are domains. If \(A/(t)=R\) is a domain and \(t\) is regular, any putative product of two nonzero elements equal to zero contradicts the product of their nonzero leading \(t\)-adic terms. Their \(t\)-adic orders are finite by positive grading. The same reasoning applies to \(B\).

## The canonical class

The [primitive ring calculation](primitive-ring-realization.md#primitive-finite-presentation) gives that \(R\) is Cohen–Macaulay and Gorenstein, with \(\omega_R\simeq R\). Lifting a homogeneous parameter sequence of \(R\) and adjoining the regular element \(z\) proves that \(B\) is Cohen–Macaulay. The canonical-module identity for a regular element of degree one gives

\[
\omega_B/z\omega_B\simeq R(-1).
\]

Lift the indicated generator and apply graded Nakayama. Since \(z\) is also regular on the canonical module, the resulting map \(B(-1)\to\omega_B\) has both zero cokernel and zero kernel. Thus

\[
\omega_B\simeq B(-1),\qquad
\omega_Y\simeq\mathcal O_Y(-1)=\mathcal O_Y(-D).
\tag{8}
\]

This proves that \(Y\) is Fano and establishes (2).

There is also a direct explanation for why condition 2 already implies condition 3, without starting from a smoothing. For a smooth ample extension, restriction gives

\[
\operatorname{Pic}(Y)\xrightarrow{\ \sim\ }\operatorname{Pic}(X).
\tag{9}
\]

One exact source is [SGA 2, Exposé XII, Corollary 3.6, retypeset printed p. 121](https://arxiv.org/pdf/math/0511279v1#page=129). Its required vanishings \(H^i(X,\mathcal O_X(-nH))=0\) for \(i=1,2\) and \(n>0\) follow by Kodaira vanishing and Serre duality; the ambient local rings are regular. Adjunction gives \((K_Y+D)|_X=K_X=0\). Injectivity in (9) forces \(K_Y+D=0\). When \(\operatorname{Pic}(X)=\mathbf Z[H]\), (7) and (9) prove primitivity as well.

## The converse smoothing

Suppose \(X=D\in|-K_Y|\) on a smooth Fano fourfold and \(D|_X=H\). Put

\[
B=R(Y,D),\qquad z\in H^0(Y,D)
\]

for the section cutting out \(X\). For every \(m\ge1\), Kodaira vanishing gives

\[
H^1(Y,\mathcal O_Y((m-1)D))
=H^1(Y,\mathcal O_Y(K_Y+mD))=0.
\]

The divisor sequence therefore yields

\[
B/(z)\simeq R(X,H)
\tag{10}
\]

in the original grading. The ring \(B\) is a domain and torsion free, hence flat, over \(\mathbf C[z]\). Its fiber at \(z=1\) is the smooth affine complement \(Y\setminus X\). This proves condition 1, with parameter degree one.

The converse is the usual sweeping-out construction. The forward direction above establishes precisely the additional Cartier and smoothness assertions needed for the primitive full ring.

The same converse works for a canonical Gorenstein Fano fourfold \(Y\), smooth near a smooth anticanonical \(X\). Canonical singularities are klt and Cohen–Macaulay, and Kawamata–Viehweg vanishing replaces Kodaira vanishing in the displayed calculation. Therefore (10) still holds and \(B/(z-1)\) is the canonical open complement \(Y\setminus X\). Positive and negative twist vanishing, using duality for the negative twists, also gives the Cohen–Macaulay full section ring. This constructs an actual negative deformation with klt affine fiber; it is not claimed to be a smoothing when the complement is singular.

## What happens before the base change

It is important to distinguish \(Y=\operatorname{Proj}B\) from

\[
V=\operatorname{Proj}A,\qquad D_V=(t=0).
\]

The original grading gives

\[
V\setminus D_V\simeq F/\boldsymbol\mu_w,\qquad
N_{D_V/V}\simeq H^{\otimes w}.
\tag{11}
\]

Here \(\boldsymbol\mu_w\) acts on \(F\) through the inherited grading. Along \(D_V\), the same full-ring argument gives trivial stabilizers; away from \(D_V\), the section \(t\) trivializes \(\mathcal O_V(w)\). Thus \(D_V\) is still Cartier and ample. The regular-element canonical formula now reads

\[
\omega_A\simeq A(-w),\qquad
\omega_V\simeq\mathcal O_V(-w)=\mathcal O_V(-D_V).
\tag{12}
\]

When \(F\) is smooth, \(V\) is smooth near the boundary and has finite quotient singularities on its complement. These are klt; (12) makes \(V\) Gorenstein, hence canonical. So direct projectivization gives a Gorenstein canonical Fano fourfold, potentially singular, with

\[
(-K_V)^4=w^3H^3.
\tag{13}
\]

The finite cyclic morphism \(Y\to V\) induced by (3) has degree \(w\), restricts to the identity on \(X\), and pulls back \(D_V\) to \(wD\). Its purpose is to restore the boundary normal bundle \(H\) and the actual smooth affine fiber. The base change can make the first-order Kodaira–Spencer map vanish; it does not imply \(T^1_R(-1)\ne0\).

More generally, the degree-one construction has no new singularity along \(X\), and its complement is exactly \(F\). The canonical-module calculation (8) does not require smoothness of \(F\). Thus if \(F\) is klt, the compactification is Gorenstein and klt, hence canonical; this proves the forward implication in the canonical version. A normal canonical \(F\) gives the same result. If \(F\) is merely normal log canonical, the result is the corresponding Gorenstein log-canonical anticanonical compactification. Smoothness cannot be inferred in these cases.

In the present full-ring Cartier setting there is no need to weaken the smooth-smoothing conclusion to an orbifold or merely rational Cartier boundary. Such weakening can occur if one instead uses a rational polarization, a partial ring, or a quotient retaining nontrivial boundary stabilizers; those are different hypotheses.

## The Pinkham scope

[Pinkham, *Deformations of algebraic varieties with \(G_m\) action*, Astérisque 20 (1974), Proposition 2.3 and the homogenization in Theorem 4.2](https://www.numdam.org/item/AST_1974__20__1_0.pdf), supplies the equivariant formal deformation construction. A coordinate dual to \(T^1_R(-b)\) has positive weight \(b\).

On the strictly negative part, all retained parameter weights are positive and the weight-zero parameters are fixed. Homogeneous formal equations of fixed total degree in positive-weight variables have finitely many monomials, so this restricted construction is algebraic. Flatness follows from the homogeneous lifted relations, equivalently from formal flatness at the contracted origin and the invariant open flat locus. An actual smoothing point \((a_i)\) on this base gives the orbit curve

\[
u_i=a_i z^{b_i},\qquad \deg z=1.
\tag{14}
\]

Pullback gives (1) directly. A smoothing of the germ along such an orbit cannot have additional singular points on its algebraic affine fiber: their positive-weight orbits would approach the original vertex and contradict the germ smoothing. Thus the exact algebraic condition covers genuinely realized strict negative-weight smoothings. A negative tangent vector alone does not supply the required smoothing point.

A different statement is [Coughlan–Sano, Proposition 5.2(i)](https://epiga.episciences.org/5053/pdf#page=7): if \(T^1_R(k)=0\) for every \(k>0\), the restriction from weighted projective-cone deformations to affine-cone deformations is formally smooth. This is conditional and permits weight-zero deformations of the polarized boundary. It does not assert that every cone satisfies this vanishing, that every smoothing is strictly negative, or that an arbitrary lifted smoothing fixes the original \(X\).

Finally, (2) places all primitive polarizations admitting the specified smoothing, or its klt-fiber version, within a uniform degree bound. Smooth and canonical Gorenstein Fano fourfolds are \(1\)-lc, so [Birkar, arXiv:1609.05543v2, Theorem 1.1](https://arxiv.org/pdf/1609.05543v2#page=2), applies with dimension four and \(\epsilon=1\). A merely log-canonical fiber does not supply this positive discrepancy bound. No universal existence of a negative-weight smoothing, negative deformation to a klt fiber, or ample extension is proved here.
