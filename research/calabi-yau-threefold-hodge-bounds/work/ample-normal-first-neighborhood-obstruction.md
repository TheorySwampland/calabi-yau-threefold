# Ample normal bundle and first-neighborhood obstruction

Date: 2026-10-14.

Status: sourced obstruction criterion and new elementary deductions. This note isolates necessary conditions for a fixed embedding to be a vector-bundle zero locus. It does not construct a CY₃ embedding with nonzero primitive obstruction, and does not prove a realization theorem.

## Setup

Let \(i:X\hookrightarrow Y\) be a smooth regular embedding of codimension \(r\) between smooth complex projective varieties. Write
\[
N=N_{X/Y},\qquad C=N^\vee=I/I^2,\qquad
X_m=(X,\mathcal O_Y/I^{m+1}).
\]
The case of interest has \(X\) a strict CY₃ and \(N\) ample. If \(X=Z(s)\) for a regular section of a rank-\(r\) bundle \(\mathcal E\) on \(Y\), then \(N\simeq i^*\mathcal E\). In particular, \(N\) extends to every \(X_m\).

## Primary criterion

Let
\[
\eta\in\operatorname{Ext}^1_X(\Omega_X^1,C)
\]
be the conormal-sequence class. For a vector bundle \(V\), put
\[
\alpha_V=(\operatorname{id}_V\otimes\eta)\circ\operatorname{At}(V)
\in H^2(X,\operatorname{End}(V)\otimes C).
\]
[Arinkin–Căldăraru, Theorem 0.7 and Proposition 2.10](https://people.math.wisc.edu/~caldararu/publications/GenHKR.pdf#page=2) identify the following equivalent conditions:

* \(N\) extends as a vector bundle to \(X_1\).
* \(\alpha_N=0\), equivalently \(\alpha_C=0\).
* The derived self-intersection is formal:
    \[
    Li^*i_*\mathcal O_X
    \simeq
    \bigoplus_{q=0}^{r}\Lambda^q C[q]
    \]
    as a commutative algebra object.

Their [Proposition 2.14](https://people.math.wisc.edu/~caldararu/publications/GenHKR.pdf#page=20) gives the sharper location
\[
\alpha_C\in H^2(X,N\otimes\Lambda^2N^\vee)
\subset H^2(X,\operatorname{End}(C)\otimes C).
\]
Theorem 0.7 applies in characteristic zero; the paper also treats lci embeddings and characteristic larger than the codimension. Smoothness and characteristic zero suffice here.

For a zero locus, the displayed formality also follows directly by restricting its Koszul resolution: every differential becomes zero on \(X\). Thus a nonzero \(\alpha_C\) rules out every rank-\(r\) defining bundle for this particular embedding, whether ample or otherwise.

This criterion concerns first-order extension, rather than global extension to \(Y\), an extension of the ideal map, or ampleness of a defining bundle. Its vanishing does not supply any of those conclusions.

## Calabi–Yau trace reduction

The following is a deduction from the criterion and adjunction.

Assume \(K_X\simeq\mathcal O_X\). Adjunction gives
\[
\det N\simeq K_Y^{-1}|_X,\qquad
\det C\simeq K_Y|_X.
\]
Consequently \(\det C\) already extends to \(Y\). Naturality of the Atiyah class under determinant gives
\[
\operatorname{tr}(\alpha_C)=\alpha_{\det C}=0
\quad\text{in }H^2(X,C).
\]
Equivalently, the contraction component of the alternating obstruction vanishes.

To make this reduction explicit, define
\[
c:N\otimes\Lambda^2N^\vee\longrightarrow N^\vee,
\qquad
c(v\otimes(a\wedge b))=a(v)b-b(v)a.
\]
For \(r\ge2\), the canonical map
\[
s:N^\vee\longrightarrow N\otimes\Lambda^2N^\vee,
\qquad
s(\lambda)=\sum_j e_j\otimes(e_j^\vee\wedge\lambda)
\]
satisfies \(c\circ s=(r-1)\operatorname{id}\). Hence
\[
N\otimes\Lambda^2N^\vee
\simeq N^\vee\oplus\mathcal K_N,
\qquad
\mathcal K_N=\ker c.
\]
On the alternating summand, contraction agrees with trace up to the harmless nonzero scalar and sign determined by the convention for antisymmetrization. Therefore
\[
\boxed{\alpha_C\in H^2(X,\mathcal K_N).}
\]
The kernel has rank \(r(r-2)(r+1)/2\). For \(r=2\), contraction is an isomorphism, so extension of \(\det N\) already kills the entire first obstruction. This agrees with the codimension-two picture discussed in [the Serre-construction note](serre-construction-ampleness-gap.md), without asserting global existence from this local calculation. For every \(r\ge3\), a nonzero-rank kernel remains. The higher-codimension obstruction remaining here is precisely its trace-free component. The vanishings \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\) are not needed for this trace reduction.

For \(r=3\),
\[
\Lambda^2N^\vee\simeq N\otimes(\det N)^{-1}.
\]
The contraction kills the symmetric factor in
\[
N\otimes N\otimes(\det N)^{-1}
=
\bigl(\operatorname{Sym}^2N\oplus\Lambda^2N\bigr)
\otimes(\det N)^{-1},
\]
and identifies the alternating factor with \(N^\vee\). Thus
\[
\boxed{\mathcal K_N\simeq
\operatorname{Sym}^2N\otimes(\det N)^{-1}}
\quad(r=3).
\]
On a CY₃, Serre duality rewrites the relevant group as
\[
H^2(X,\mathcal K_N)^\vee
\simeq
H^1(X,\mathcal K_N^\vee).
\]
In rank three the latter coefficient is
\(\operatorname{Sym}^2N^\vee\otimes\det N\).
Neither expression is an ample bundle merely because \(N\) is ample.

## A nonvanishing group with ample normal bundle

This example only disproves a blanket group-vanishing claim from “CY₃ plus ample normal bundle.” It has Picard rank two on \(X\), a non-Fano ambient variety, and actual obstruction class zero.

Let \(X\) be a smooth bicubic hypersurface in
\[
P=\mathbb P^2\times\mathbb P^2.
\]
Adjunction and
\[
0\longrightarrow\mathcal O_P(-3,-3)
\longrightarrow\mathcal O_P
\longrightarrow\mathcal O_X
\longrightarrow0
\]
give \(K_X\simeq\mathcal O_X\), \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\), and \(h^3(\mathcal O_X)=1\). The Lefschetz theorem gives \(\rho(X)=2\).

Take the ample rank-three bundle
\[
N=\mathcal O_X(3,2)\oplus
\mathcal O_X(3,1)^{\oplus2}.
\]
Its determinant is \(\mathcal O_X(9,4)\), and
\[
\mathcal K_N=
\mathcal O_X(-3,0)\oplus
\mathcal O_X(-3,-1)^{\oplus2}\oplus
\mathcal O_X(-3,-2)^{\oplus3}.
\]
The hypersurface sequence
\[
0\longrightarrow\mathcal O_P(-6,-3)
\longrightarrow\mathcal O_P(-3,0)
\longrightarrow\mathcal O_X(-3,0)
\longrightarrow0
\]
and Künneth give
\[
H^2(P,\mathcal O_P(-6,-3))
=H^3(P,\mathcal O_P(-6,-3))=0,
\qquad
H^2(P,\mathcal O_P(-3,0))\simeq\mathbb C.
\]
Therefore
\[
h^2(X,\mathcal O_X(-3,0))=1,
\qquad
H^2(X,\mathcal K_N)\ne0.
\]
The same calculation gives zero \(H^2\) for the other two line-bundle types, so in fact \(h^2(X,\mathcal K_N)=1\).

This \(N\) is an actual ample normal bundle. In the quotient convention, let
\[
p:Y=\mathbb P_X(\mathcal O_X\oplus N^\vee)\longrightarrow X
\]
and use the section defined by the quotient onto \(\mathcal O_X\). Its normal bundle is
\[
\operatorname{Hom}(N^\vee,\mathcal O_X)\simeq N.
\]
The retraction \(p\) splits the conormal sequence, so \(\eta=0\) and \(\alpha_C=0\). Also \(N\) extends as \(p^*N\). This sixfold is not Fano: \(H^3(Y,\mathcal O_Y)\simeq H^3(X,\mathcal O_X)\simeq\mathbb C\), whereas Kodaira vanishing would give zero for a smooth Fano variety.

There is an even stronger limitation on this example: its actual first obstruction vanishes for every embedding realizing this normal bundle. Each line-bundle summand has extension obstruction in \(H^2(X,N^\vee)\), which is zero by Serre duality and Kodaira vanishing for its negative ample summands. Extending the three line bundles separately extends \(N\). Thus the nonzero primitive cohomology group here does not produce a nonzero class under a different choice of embedding with this same \(N\).

Thus the example leaves open the possibility that additional Picard-one or Fano hypotheses kill the actual class. It also leaves open actual nonvanishing for an ample-normal CY₃ immersion.

## Higher formal extension

[Griffiths, Proposition 1.1, printed page 371](https://publications.ias.edu/sites/default/files/extensionproblemcomplexanalysisII.pdf#page=7) places the obstruction to extending a chosen bundle \(V_{m-1}\) from \(X_{m-1}\) to \(X_m\) in
\[
H^2\bigl(X,\operatorname{End}(V)\otimes
\operatorname{Sym}^mN^\vee\bigr),
\qquad V=V_{m-1}|_X.
\]
His Proposition 1.4 places the corresponding ambiguity in \(H^1\) of the same coefficient. The obstruction depends on the chosen previous extension; vanishing of the whole group is sufficient, rather than necessary.

For each fixed ample \(N\) on a CY₃, these groups vanish for \(m\gg0\). Indeed, for \(V=N\), Serre duality gives
\[
\begin{aligned}
H^2(\operatorname{End}N\otimes\operatorname{Sym}^mN^\vee)^\vee
&\simeq H^1(\operatorname{End}N\otimes\operatorname{Sym}^mN),\\
H^1(\operatorname{End}N\otimes\operatorname{Sym}^mN^\vee)^\vee
&\simeq H^2(\operatorname{End}N\otimes\operatorname{Sym}^mN).
\end{aligned}
\]
For \(q:\mathbb P_X(N)\to X\), these are higher cohomology groups of
\[
q^*\operatorname{End}N\otimes\mathcal O_{\mathbb P(N)}(m),
\]
using \(q_*\mathcal O(m)=\operatorname{Sym}^mN\) and the vanishing of its higher direct images for \(m\ge0\). Serre vanishing applies because \(\mathcal O_{\mathbb P(N)}(1)\) is ample.

Consequently, only finitely many stages can obstruct a compatible formal extension for any fixed \((X,N)\). This gives no uniform stage bound across CY₃s. Passing from a formal bundle to a bundle on all of \(Y\), constructing a section with zero scheme exactly \(X\), and proving that bundle ample remain separate problems.
