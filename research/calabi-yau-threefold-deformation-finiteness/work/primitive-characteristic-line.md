# Cutting a rational characteristic line

Date: 2026-10-14. Status: an order-five line-cut argument using the actual annihilator spaces. A first determinant estimate gives order eight; the negative maximal slope associated with the second quadratic factor improves this to five. It requires no saturation assumption on a selected homogeneous ideal and permits new equations divisible by the line factor at intermediate orders.

## Result

Let \(X\) be a smooth projective threefold over \(\mathbf C\), and suppose

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ ample},
\qquad c_1(T_X)\equiv0.
\]

Assume \(T_X\) is slope-stable with respect to \(H\), and that \(\Omega_X^1\) is slope-semistable. Over characteristic zero, the latter property implies slope semistability of its symmetric powers. The proof uses these powers only through degree seven. In the primitive low-Chern Calabi–Yau setting, the stronger symmetric-power stability used in [the characteristic norm lemma](primitive-characteristic-norm.md) supplies these hypotheses.

Let \(0\ne V\subset H^0(X,H)\), put \(L=\mathbf C(X)\), and trivialize \(H\) rationally. Let \(I\) be the left ideal of differential operators over \(L\) annihilating the functions representing every section in \(V\). Suppose a second-order operator in \(I\) has principal symbol

\[
q=\ell h\in\operatorname{Sym}^2T_{X,\eta},
\qquad 0\ne\ell,h\in T_{X,\eta}.
\]

Then

\[
\boxed{\text{Some operator in }I\text{ of order at most }5
\text{ has principal symbol not divisible by }\ell.}
\tag{1}
\]

If \(I\) contains two second-order operators with symbols \(\ell h_1,\ell h_2\), where \(h_1,h_2\) are linearly independent, the same order bound

\[
\boxed{5.}
\tag{2}
\]

has a simpler proof using only the rank of the contraction quotient, without the maximal-slope refinement.

All factorizations here are over \(L\). The line factor need not extend as a nowhere-vanishing global vector field. The relevant global object is its saturated line subsheaf of \(T_X\).

## The actual inverse space

Write

\[
S=\operatorname{Sym}_L T_{X,\eta},
\qquad B=\operatorname{gr}I\subset S.
\]

For each \(j\ge0\), set

\[
E_j=\operatorname{im}\left[V\otimes\mathcal O_X\longrightarrow J^j(H)\right],
\qquad
F_j=\ker(E_j\longrightarrow E_{j-1}),
\]

with \(E_{-1}=0\). Truncation \(E_j\to E_{j-1}\) is surjective. The sheaf \(E_j\) is torsion-free and globally generated, while the principal-part filtration gives

\[
F_j\subset\operatorname{Sym}^j\Omega_X^1\otimes H.
\tag{3}
\]

Let \(G_j\subset\operatorname{Sym}^j\Omega_X^1\) be the unique saturated extension of the generic inverse space \((B_j)^\perp\). Filtered differential evaluation identifies

\[
F_{j,\eta}=G_{j,\eta}\otimes H_\eta.
\]

Indeed, a homogeneous order-\(j\) functional vanishes on the kernel of jet truncation exactly when lower-order terms can complete it to an annihilator. Saturation therefore gives an inclusion of equal-rank sheaves

\[
F_j\subset G_j\otimes H,
\qquad
c_1(F_j)\le c_1(G_j)+\operatorname{rank}(G_j)H.
\tag{4}
\]

All inequalities below compare numerical coefficients of \(H\). In particular \(c_1(F_0)\le H\).

## Global contraction

Let \(\mathcal A\subset T_X\) be the saturated rank-one subsheaf whose generic fiber is \(L\ell\). On the smooth variety \(X\), it is a line bundle; equivalently, one may take the rank-one reflexive extension and use its inclusion into \(T_X\). Stability and primitivity give

\[
c_1(\mathcal A)\equiv-aH,
\qquad a\in\mathbf Z_{\ge1}.
\tag{5}
\]

Remove a subset of codimension at least two so that \(\mathcal A\) is a line subbundle of \(T_X\). On this big open set, the dual map has an exact sequence

\[
0\longrightarrow W\longrightarrow\Omega_X^1
\longrightarrow\mathcal A^*\longrightarrow0,
\qquad
c_1(W)\equiv-aH.
\tag{6}
\]

The line inclusion defines a regular contraction on all of \(X\),

\[
C_j:\operatorname{Sym}^j\Omega_X^1
\longrightarrow
\operatorname{Sym}^{j-1}\Omega_X^1\otimes\mathcal A^*.
\tag{7}
\]

On the big open set of (6), its kernel is \(\operatorname{Sym}^jW\). This follows by splitting (6) locally and differentiating the polynomial in the quotient direction; characteristic zero ensures that the nonzero differentiation coefficients are invertible.

Suppose no annihilator of order at most \(k\) has symbol outside \((\ell)\). For every \(1\le j\le k\),

\[
B_j\subset\ell S_{j-1}.
\tag{8}
\]

Consequently \(G_{j,\eta}\) contains \(\operatorname{Sym}^jW_\eta\). Saturation promotes this generic containment to containment on the big open set: the quotient of the ambient symmetric power by \(G_j\) is torsion-free. Thus the kernel of \(C_j|_{G_j}\) there is exactly \(\operatorname{Sym}^jW\).

Let \(Q_j\) be its image and put \(r_j=\operatorname{rank}(Q_j)\). Computing determinants on the big open set loses no first Chern class. Since a rank-two bundle satisfies

\[
c_1(\operatorname{Sym}^jW)
=\frac{j(j+1)}2c_1(W),
\]

we obtain

\[
\operatorname{rank}(G_j)=j+1+r_j,
\qquad
c_1(G_j)=-a\frac{j(j+1)}2H+c_1(Q_j).
\tag{9}
\]

Crucially, contraction gives a genuine sheaf inclusion

\[
Q_j\otimes\mathcal A
\subset\operatorname{Sym}^{j-1}\Omega_X^1.
\]

Slope semistability therefore implies

\[
c_1(Q_j)\le ar_jH.
\tag{10}
\]

For \(j=1\), the target is \(\mathcal O_X\); its rank-one subsheaves also have nonpositive first Chern class, so (10) still applies. We require neither surjectivity onto a prescribed residual inverse system nor equality of its rank with \(r_j\).

Combining (4), (9), and (10) gives the central estimate

\[
\boxed{
c_1(F_j)\le
\left[-a\left(\frac{j(j+1)}2-r_j\right)+j+1+r_j\right]H.
}
\tag{11}
\]

The positive factor twist in the quotient is precisely \(ar_jH\). It is controlled by the same \(a\) that occurs with a quadratic negative coefficient in the kernel. No coefficient-pole or branch-divisor twist has been introduced.

## The order-eight bound

Because \(q=\ell h\) is an actual principal symbol, the ideal \(B\) contains \((\ell h)\). The elementary exact sequence

\[
0\longrightarrow S/(h)(-1)
\xrightarrow{\ \ell\ }S/(\ell h)
\longrightarrow S/(\ell)\longrightarrow0
\tag{12}
\]

shows that the full inverse space of \((\ell h)\) has dimension \(2j+1\) in degree \(j\ge1\). Since \(G_{j,\eta}\) is contained in this space and its contraction kernel has dimension \(j+1\),

\[
0\le r_j\le j.
\tag{13}
\]

For \(j\ge1\), the coefficient \(j(j+1)/2-r_j\) is nonnegative. Using \(a\ge1\) in (11), followed by (13), gives

\[
c_1(F_j)\le
\left(3j+1-\frac{j(j+1)}2\right)H.
\tag{14}
\]

If no symbol cuts \(\ell\) through order eight, add (14) and the bound for \(F_0\):

\[
\begin{aligned}
c_1(E_8)
&\le\left[1+\sum_{j=1}^{8}
\left(3j+1-\frac{j(j+1)}2\right)\right]H\\
&=(1+108+8-120)H=-3H.
\end{aligned}
\tag{15}
\]

This contradicts global generation of \(E_8\), whose determinant has a nonzero section and hence nonnegative degree. This proves the order-eight version of (1).

The argument uses the actual spaces \(B_j\) throughout. New equations divisible by \(\ell\) can only decrease \(r_j\) and improve the estimate. There is no assumption about saturation of \((\ell h)\), a finite residual scheme, or the full graded ideal \(B\).

## The second factor gives order five

Let \(\mathcal B\subset T_X\) be the saturated line generated by \(h\), with \(c_1(\mathcal B)=-bH\), \(b\ge1\), and set

\[
U=\ker(\Omega_X^1\longrightarrow\mathcal B^*).
\]

On a big open set this is a rank-two bundle with \(c_1(U)=-bH\). Write \(d=H^3\). Since \(T_X\) is stable, its dual \(\Omega_X^1\) is stable. Every rank-one subsheaf of \(U\) therefore has degree at most \(-d\), while \(\mu_H(U)=-bd/2\). Considering the possible ranks of its maximal destabilizing subsheaf gives

\[
\mu_{\max,H}(U)\le-\frac d2.
\tag{15a}
\]

Tensor products of semistable torsion-free sheaves in characteristic zero are semistable; see [Schnell, *On a theorem of Campana and Păun*, Theorem 5](https://epiga.episciences.org/3871/pdf#page=4). Applying that theorem to the Harder–Narasimhan graded pieces, and using the symmetric power as a direct summand of the tensor power, gives

\[
\mu_{\max,H}(\operatorname{Sym}^{j-1}U)
\le-\frac{j-1}{2}d.
\tag{15b}
\]

Reflexive hulls are understood where needed; they do not alter slopes or codimension-one determinant calculations.

The equation \(q=\ell h\) supplies more than the rank bound (13). Contraction of \(G_j\) by \(\ell\), followed by contraction by \(h\), is zero: generically it pairs against \(qS_{j-2}\subset B_j\). Consequently

\[
Q_j\otimes\mathcal A
\subset(\operatorname{Sym}^{j-1}U)^{**}.
\]

This is a genuine sheaf inclusion in codimension one. Both factor lines are primitive there, and the kernel of contraction by \(h\) is saturated; generic vanishing therefore extends. For \(j=1\), the target is \(\mathcal O_X\), and the same statement uses degree zero. Equation (15b) improves (10) to

\[
c_1(Q_j)\le
\left(a r_j-\frac{r_j(j-1)}2\right)H.
\]

Combining with (4) and (9), then using \(a\ge1\), yields

\[
c_1(F_j)\le
\left[j+1-\frac{j(j+1)}2+\frac{5-j}{2}r_j\right]H.
\]

For \(1\le j\le5\), the coefficient of \(r_j\) is nonnegative. Substituting \(r_j\le j\) gives

\[
c_1(F_j)\le(3j+1-j^2)H.
\tag{15c}
\]

If every symbol through order five remained divisible by \(\ell\), then

\[
c_1(E_5)\le
\left[1+\sum_{j=1}^{5}(3j+1-j^2)\right]H
=(1+3+3+1-3-9)H=-4H.
\]

Global generation again gives a contradiction, proving (1) in its stated order-five form. This proof permits \(\ell=h\), so double factors are included.

## The pencil bound

Suppose now that \(B\) contains \(\ell h_1\) and \(\ell h_2\), with \(h_1,h_2\) independent. Replace (12) by

\[
0\longrightarrow S/(h_1,h_2)(-1)
\xrightarrow{\ \ell\ }S/(\ell h_1,\ell h_2)
\longrightarrow S/(\ell)\longrightarrow0.
\tag{16}
\]

The first quotient has dimension one in every nonnegative degree. Thus, as long as all actual symbols remain divisible by \(\ell\),

\[
r_j\le1\qquad(j\ge1).
\]

Equation (11) gives

\[
c_1(F_j)\le
\left(j+3-\frac{j(j+1)}2\right)H.
\]

If \(\ell\) is not cut through order five, then

\[
c_1(E_5)\le(1+3+2+0-3-7)H=-4H,
\tag{17}
\]

again contradicting global generation. This proves (2).

## Coprime extraction

In the very ample primitive Calabi–Yau setting, a generic second-jet rank-eight common-factor pencil has symbols \(\ell\langle h_1,h_2\rangle\), with \(h_1,h_2\) independent. By (2), choose an annihilator with symbol \(r\) of degree at most five, not divisible by \(\ell\). Only finitely many lines in \(\langle h_1,h_2\rangle\) can be linear factors of \(r\). Choose \(h\) outside them. The quadratic symbol \(\ell h\) and \(r\) are coprime. The complete-intersection bound in [the termination note](primitive-characteristic-termination.md) with initial degrees \((2,\le5)\) gives

\[
\boxed{H^3\le7999999999494}
\tag{18}
\]

for this rank-eight residual branch. Coprime rank-eight pencils already have the smaller initial pair \((2,2)\).

For a generic rank-nine split or double quadratic symbol, apply (1) to each distinct rational linear factor of \(q\). The resulting annihilators have orders at most five. To make their orders equal, choose a rational vector field whose linear symbol is proportional to none of those factors and left-multiply each operator by a suitable power of that vector field. This raises every order to five while preserving avoidance of its designated factor. A general \(L\)-linear combination then avoids all the finitely many factors simultaneously: divisibility by any fixed factor imposes a proper linear condition on the coefficients. Consequently this branch has a coprime symbol pair of degrees \((2,5)\) and satisfies the same bound (18).

If the rank-nine quadratic is irreducible over \(L\), including the nonsplit tensor-rank-two case, use [the original prolongation argument](primitive-prolongation-obstruction.md): its twist satisfies \(a\ge1\), so it supplies an annihilator of order at most eight whose symbol is not a multiple of \(q\). Irreducibility over \(L\) makes that symbol coprime to \(q\). Absolute irreducibility is unnecessary for this coprimality statement.

These coprime pairs place the indicated branches within the finite-characteristic termination theorem. The line-cut argument itself requires no constant-rank hypothesis on any jet evaluation and does not address the generic rank-ten branch, where no quadratic annihilator exists.
