# Primitive cone and link realization

Author: Lacia. Date: 2026-10-28. Status: an integral link calculation and an actual smoothable, non-lci primitive cone; independent review pending. No unrestricted degree bound or infinite family is claimed.

## Result

Let \(X\) be a simply connected smooth strict projective Calabi–Yau threefold with \(\operatorname{Pic}(X)=\mathbf Z[H]\), where \(H\) is ample. Put

\[
d=H^3,\qquad T=\operatorname{Tor}H_2(X,\mathbf Z),\qquad
C=\operatorname{Spec}\bigoplus_{m\geq0}H^0(X,mH),
\]

and let \(L\) be the seven-dimensional link of the vertex of the four-dimensional cone \(C\). Then

\[
\pi_1(L)=0,\qquad \pi_2(L)\simeq T,\qquad
\left|\operatorname{Tor}H^4(L,\mathbf Z)\right|=d|T|^2.
\tag{1}
\]

Thus the link is 2-connected precisely when \(T=0\). Simple connectivity and Picard rank one of \(X\) do not by themselves remove \(T\). In the torsion-free case,

\[
H^4(L,\mathbf Z)\simeq\mathbf Z^{b_3(X)}\oplus\mathbf Z/d.
\tag{2}
\]

There is an actual torsion-free example with \(d=42\) whose primitive cone is smoothable and whose link admits a Stein filling, although the cone is not a local complete intersection. Take a general codimension-seven linear section of \(\operatorname{Gr}(2,7)\). Its primitive degree-one cone has embedding dimension at least \(14\), whereas a log-canonical lci fourfold germ has embedding dimension at most \(8\).

This example excludes three proposed ways of automatically entering the bounded lci class: torsion-free integral homology, 2-connectivity of the link, and smoothability or Stein fillability of the primitive cone. The complementary [singularity note](primitive-link-singularity.md) proves the conditional bound \(d\leq47\) for the lci class and shows that replacing lci by Mather–Jacobian log-canonicity does not enlarge that class here. The [contact note](primitive-link-contact.md) identifies the distinct obstruction to replacing the cone by a klt singularity with the same cooriented contact link.

## Integral topology of the link

The punctured full section-ring cone is the multiplicative line-bundle torsor over \(X\). This holds without degree-one generation of its ring. Consequently \(L\) is the unit circle bundle of \(H^{-1}\), with Euler class \(H\) or \(-H\) according to the circle-orientation convention. The sign has no effect on the calculations below.

The strict Calabi–Yau vanishings and the exponential sequence identify

\[
H^2(X,\mathbf Z)=\operatorname{Pic}(X)=\mathbf Z[H].
\]

Since \(X\) is simply connected, the universal coefficient theorem and Poincaré duality give group decompositions

\[
\begin{aligned}
H_2(X,\mathbf Z)&\simeq\mathbf Z\oplus T,\\
H^4(X,\mathbf Z)&\simeq\mathbf Z\oplus T,\\
H^3(X,\mathbf Z)&\simeq\mathbf Z^{b_3(X)}\oplus T^\vee,
\end{aligned}
\tag{3}
\]

where \(T^\vee=\operatorname{Hom}(T,\mathbf Q/\mathbf Z)\). Splittings are not canonical, and the torsion dual is retained rather than silently identified with \(T\).

Hurewicz identifies \(\pi_2(X)\) with \(H_2(X,\mathbf Z)\). The connecting map in the homotopy sequence of the circle bundle is evaluation against its Euler class:

\[
\pi_2(X)\simeq\mathbf Z\oplus T
\xrightarrow{\langle H,-\rangle}\mathbf Z.
\]

Primitivity of \(H\) makes this map surjective, with kernel \(T\). The homotopy sequence therefore proves the first two assertions of (1).

For degree four, the integral Gysin sequence is

\[
0\longrightarrow
G:=H^4(X,\mathbf Z)/\mathbf ZH^2
\longrightarrow H^4(L,\mathbf Z)
\longrightarrow H^3(X,\mathbf Z)
\longrightarrow0.
\tag{4}
\]

Indeed, \(H^5(X,\mathbf Z)=0\), and cup product with \(H\) embeds \(H^2(X,\mathbf Z)\) into \(H^4(X,\mathbf Z)\). Choose a free generator \(\alpha\) of \(H^4(X,\mathbf Z)/T\) with \(\int_XH\alpha=1\). The class \(H^2\) has the form \((d,\tau)\) in a splitting of (3), for some \(\tau\in T\). Hence

\[
G\simeq(\mathbf Z\oplus T)/\langle(d,\tau)\rangle,
\qquad |G|=d|T|.
\tag{5}
\]

One must keep the second torsion contribution in (4). The inverse image of \(T^\vee\subset H^3(X,\mathbf Z)\) is finite, so it is exactly the torsion subgroup of \(H^4(L,\mathbf Z)\). Consequently

\[
0\longrightarrow G
\longrightarrow\operatorname{Tor}H^4(L,\mathbf Z)
\longrightarrow T^\vee\longrightarrow0.
\tag{6}
\]

Taking orders proves the last equality of (1). The extension in (6) need not split. When \(T=0\), its kernel is \(\mathbf Z/d\), and the remaining free quotient in (4) splits as an abelian group, proving (2).

These calculations measure an invariant of an already existing cone. Arbitrary finite groups or linking forms satisfying (4)–(6) have not been asserted to arise from Calabi–Yau cones.

## A smoothable non-lci primitive cone

Let

\[
G_0=\operatorname{Gr}(2,7)\subset\mathbf P^{20},\qquad
Y=G_0\cap\mathbf P^{14},\qquad
X=Y\cap\mathbf P^{13},
\tag{7}
\]

with a general nested choice of linear subspaces. Bertini makes \(Y\) and \(X\) smooth of dimensions four and three. Write \(A=\mathcal O_Y(1)\) and \(H=A|_X\).

The Plücker Grassmannian satisfies \(K_{G_0}=-7\mathcal O_{G_0}(1)\). Adjunction therefore gives

\[
-K_Y=A,\qquad X\in|A|,\qquad K_X=0.
\tag{8}
\]

Integral and homotopy Lefschetz, applied through the smooth hyperplane tower down to dimension three, identify \(\pi_1(X)=0\) and \(H_2(X,\mathbf Z)\simeq H_2(G_0,\mathbf Z)=\mathbf Z\). They also identify the primitive Plücker class with the generator of \(H^2(X,\mathbf Z)\). Thus \(H\) is the primitive ample generator, not a higher Veronese polarization. The degree-two Hodge structure inherited from the Grassmannian is of type \((1,1)\), so \(H^2(X,\mathcal O_X)=0\); simple connectivity gives \(H^1(X,\mathcal O_X)=0\). In particular \(X\) is strict and \(T=0\).

The standard degree and Chern computation is

\[
H^3=42,\qquad c_2(X)H=84,\qquad
\chi_{\mathrm{top}}(X)=-98,\qquad h^{2,1}(X)=50.
\tag{9}
\]

These values, with this exact Grassmannian construction, are recorded in [Hosono–Konishi, *Higher genus Gromov–Witten invariants of the Grassmannian, and the Pfaffian Calabi–Yau threefolds*, §2.1, equation (2.1)](https://arxiv.org/pdf/0704.2928). The topology and smoothing deductions below use (7)–(9), not a numerical candidate for an unconstructed threefold.

Riemann–Roch and Kodaira vanishing give

\[
h^0(X,H)=\frac{42}{6}+\frac{84}{12}=14.
\tag{10}
\]

Every degree-one element is indecomposable in the positively graded section ring. Therefore the embedding dimension of its vertex is at least \(14\). The cone is log canonical by the discrepancy calculation in the singularity note. Since any four-dimensional log-canonical lci germ has embedding dimension at most \(8\), this primitive cone is not lci. No classification of its equations is needed for this conclusion.

## The actual smoothing

Let \(s\in H^0(Y,A)\) cut out \(X\), and put

\[
B=\bigoplus_{m\geq0}H^0(Y,mA).
\]

For every \(m\geq0\), the restriction sequence

\[
0\longrightarrow\mathcal O_Y((m-1)A)
\xrightarrow{\cdot s}\mathcal O_Y(mA)
\longrightarrow\mathcal O_X(mH)\longrightarrow0
\tag{11}
\]

is surjective on global sections. For \(m\geq1\), the relevant \(H^1\)-vanishing follows from Kodaira, because \((m-1)A=K_Y+mA\). For \(m=0\), Serre duality and \(H^3(Y,\mathcal O_Y)=0\) give \(H^1(Y,-A)=H^1(Y,K_Y)=0\). Consequently

\[
B/(s)\simeq R(X,H).
\tag{12}
\]

The degree-one element \(s\) defines

\[
\operatorname{Spec}B\longrightarrow\mathbf A^1.
\tag{13}
\]

This map is flat: \(B\) is a domain and is torsion free over \(\mathbf C[s]\). Its central fiber is the primitive cone of \(X\), while

\[
\operatorname{Spec}(B/(s-1))\simeq Y\setminus X.
\tag{14}
\]

The right side is a smooth affine fourfold. Scaling by the grading identifies every nonzero fiber with it. Thus (13) is an actual negative-weight smoothing of the primitive cone, with no passage to a multiple of \(H\).

A compact Milnor fiber gives a Stein filling of its contact link. Equivalently, the homogeneous family identifies its completion with the affine complement in (14); the ordinary small-boundary contact identification comes from the smooth deformation away from the isolated central vertex. This is not a claim that every non-lci cone or every null-Sasakian contact link is Stein fillable.

The integral result now specializes to

\[
\pi_1(L)=\pi_2(L)=0,\qquad
H^4(L,\mathbf Z)\simeq\mathbf Z^{102}\oplus\mathbf Z/42.
\tag{15}
\]

The positive normal disk bundle of \(X\subset Y\) caps this filling back to the actual projective Fano fourfold \(Y\), whose anticanonical degree is \((-K_Y)^4=42\). Therefore the conditional symplectic cap construction in the contact note is realized here inside algebraic geometry. The example does not supply an algebraic cap for an arbitrary primitive link.

## Scope of the obstruction

The link invariant retains the primitive cube but does not bound it. The lci condition gives a genuine conditional bound, yet the degree-42 construction shows that even torsion-free, 2-connected, smoothable and Stein-fillable primitive cones can lie outside that condition.

Conversely, a contact identification with a klt cone is a different request from filling the link by a smooth affine fourfold. The contact obstruction in the companion note applies to the former. The smoothing (13) realizes the latter and causes no conflict with it.

No universal primitive-cone smoothing theorem, universal algebraic Fano cap, or bound for all actual primitive null-Sasakian links is obtained. Such a statement would require an additional geometric restriction beyond the homotopy, filling and singularity implications settled here.
