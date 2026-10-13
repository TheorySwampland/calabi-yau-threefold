# Degree of a rank-one ample extension

## Result

Let \(X\) be a smooth strict complex projective Calabi–Yau threefold with \(\rho(X)=1\), and suppose that \(X\) is an ample Cartier divisor on a normal projective fourfold \(Y\). Put \(H=\mathcal O_Y(X)|_X\). The ample-extension theorem in [ample-fourfold-extension.md](ample-fourfold-extension.md) gives the canonical Fano or generalized-cone alternative. The following strengthens its canonical branch:

\[
\boxed{Y\text{ is }\mathbf Q\text{-factorial},\quad \rho(Y)=1,\quad H^3\le1024.}
\tag{1}
\]

Write \(H\equiv rL\), where \(L\) is the positive primitive generator of the free part of \(\operatorname{NS}(X)\), and put \(d=L^3\). Then

\[
\boxed{r\le10.}
\tag{2}
\]

In particular, an ample extension with normal class divisible by at least eleven is a generalized cone. The cutoff ten is attained by a smooth degree-ten hypersurface in \(\mathbf P(1,1,1,2,5)\). If \(H\) is primitive, the stronger bound is \(H^3\le625\).

This is an explicit consequence for actual extensions, not an assertion that arbitrary rank-one Calabi–Yau threefolds have nonconical extensions. The new class-group argument and its application below are pending independent review.

## Class-group restriction

The previous extension theorem proves that \(Y\) is Gorenstein, \(-K_Y\sim X\), and \(Y\) is smooth near \(X\). Its singular locus is finite. We prove

\[
\operatorname{Cl}(Y)\longrightarrow\operatorname{Pic}(X)
\quad\text{is injective}.
\tag{3}
\]

Let \(A=\mathcal O_Y(X)\), and let \(F\) be a rank-one reflexive sheaf on \(Y\). It is invertible near \(X\). First,

\[
H^1(Y,F\otimes A^{-n})=0\qquad(n\gg0).
\tag{4}
\]

Indeed, projective duality on the Gorenstein fourfold identifies the dual of this group with \(\operatorname{Ext}^3_Y(F,\omega_Y\otimes A^n)\). At every closed point the local ring has dimension four and \(F\) has depth at least two. Local duality therefore gives \(\mathcal E xt^3_Y(F,\omega_Y)=0\). For large \(n\), Serre vanishing kills every positive-cohomological-degree term in the local-to-global Ext spectral sequence, and the remaining degree-three sheaf Ext is zero. This proves (4). The exact duality statements used are [Stacks Project, Lemma 48.27.1](https://stacks.math.columbia.edu/tag/0FVV) and [Lemma 47.18.4](https://stacks.math.columbia.edu/tag/0AAK); the shift by four is the Gorenstein dimension.

Suppose now that \(F|_X\simeq\mathcal O_X\). For every positive integer \(j\), Kodaira vanishing and Serre duality give

\[
H^1(X,\mathcal O_X(-jH))=0.
\tag{5}
\]

The units sequence for successive infinitesimal neighborhoods of \(X\) has additive kernel \(\mathcal O_X(-jH)\). Thus its Picard restriction is injective. Inductively \(F|_{nX}\) is trivial for every \(n\). Choose \(n\) large enough for (4). The sequence

\[
0\longrightarrow F(-nX)\longrightarrow F\longrightarrow F|_{nX}\longrightarrow0
\]

lifts a trivializing section to a global section of \(F\), nonvanishing along \(X\). Its Weil zero divisor is effective and disjoint from \(X\). Every prime divisor on the projective fourfold meets the ample divisor \(X\), so this Weil zero divisor is empty. Rank-one reflexive sheaves on a normal variety are determined by their Weil divisor classes; consequently \(F\simeq\mathcal O_Y\). This proves (3). No algebraization theorem for formal meromorphic functions is needed.

Since \(H^1(X,\mathcal O_X)=0\), the group \(\operatorname{Pic}(X)\) is finitely generated, of rank one. Its subgroup \(\operatorname{Cl}(Y)\) has rank one because it contains the ample class \(A\). Every Weil divisor is therefore rationally proportional to \(A\); clearing its torsion class makes a multiple linearly equivalent to a Cartier divisor. Hence \(Y\) is \(\mathbf Q\)-factorial. The Cartier subgroup has rank one and contains an ample class, giving \(\rho(Y)=1\).

## Explicit volume

In the nonconical branch all hypotheses of [Bie–Yu, *Anticanonical volumes of terminal and canonical Gorenstein Fano fourfolds*, Theorem 1.3, arXiv:2610.09419v1](https://arxiv.org/pdf/2610.09419v1#page=2) now hold: \(Y\) is a \(\mathbf Q\)-factorial canonical Gorenstein Fano fourfold with Picard number one, and its primitive Weil class is Cartier outside the finite singular locus. That theorem gives

\[
H^3=X^4=(-K_Y)^4\le1024.
\tag{6}
\]

If \(Y\) is terminal, their Theorem 1.1 instead gives \(H^3\le648\). The universal constant in (6) is attained by the smooth anticanonical degree-eight hypersurface in \(\mathbf P(1,1,1,1,4)\), which avoids the unique ambient singular point.

Since \(d\) is a positive integer, \(r^3d\le1024\) proves (2). Their Table 5 on printed page 25 gives index-specific improvements. Let \(B\) generate the free part of \(\operatorname{Cl}(Y)\), with positive sign, and write

\[
-K_Y\sim_{\mathbf Q}qB,\qquad B|_X\equiv mL.
\]

Then \(r=qm\), where \(q,m\) are positive integers. Combining Table 5 with (6), the relevant upper volume bounds for \(q=1,\ldots,10\) are

\[
(625,1024,783,1024,1024,1024,686,1024,729,1000).
\]

Maximizing over positive divisors \(q\mid r\), and taking the integer part after dividing by \(r^3\), gives:

| Normal multiplicity \(r\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Upper bound for \(L^3\) | 625 | 128 | 29 | 16 | 8 | 4 | 2 | 2 | 1 | 1 |

This table supplies necessary inequalities; it is not a classification or an existence assertion for its entries.

## Sharp normal multiplicity

Consider

\[
Y=\mathbf P(1,1,1,2,5),\qquad
X=\{x_0^{10}+x_1^{10}+x_2^{10}+y^5+z^2=0\}.
\tag{7}
\]

The only singular points of \(Y\) are the weight-two and weight-five coordinate points. Their quotient types are respectively \(\tfrac12(1,1,1,1)\) and \(\tfrac15(1,1,1,2)\). All nonidentity ages are at least one: they are \(2\) at the first point and \(1,2,2,3\) at the second. Thus \(Y\) is canonical. The sum of the weights is ten, divisible by every weight, so \(-K_Y=\mathcal O_Y(10)\) is Cartier and ample.

The polynomial in (7) has no critical point off the origin on its affine cone, and \(X\) avoids both ambient singular points. Hence \(X\) is smooth. Weighted adjunction gives \(K_X\simeq\mathcal O_X\), while weighted Lefschetz gives \(h^{1,0}(X)=h^{2,0}(X)=0\) and \(h^{1,1}(X)=1\). These formulas apply to this quasismooth hypersurface; see [Dolgachev, *Weighted projective varieties*, §3.3 and Theorem 4.2.2 with its corollary](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/weighted82.pdf#page=31).

The restriction \(L=\mathcal O_Y(1)|_X\) is an ample line bundle, because the ambient singular locus is disjoint from \(X\), and

\[
L^3=\frac{10}{1\cdot1\cdot1\cdot2\cdot5}=1.
\]

It is primitive: any numerical divisibility by an integer greater than one would contradict this integral intersection number. Therefore the normal bundle has class \(H=10L\), and \(H^3=1000\). This verifies that the bound on normal multiplicity is sharp, independently of sharpness of the volume bound.

## Remaining obstruction

The ambient \(\mathbf Q\)-factoriality required by the explicit Fano bound has been supplied, rather than assumed. The missing step for the universal Hodge problem remains the existence of a controlled nonconical extension, or a different presentation, for arbitrary rank-one Calabi–Yau threefolds. The generalized cone is available for every ample polarization and does not impose (6).
