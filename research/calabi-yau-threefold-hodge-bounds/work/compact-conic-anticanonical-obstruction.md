# A compact conic divisor without an anticanonical pencil

Research date: 2026-10-12. There are smooth strict projective Calabi–Yau threefolds with a primitive type-III contraction whose exceptional divisor $E$ is a smooth rational conic bundle with exactly eight ordinary reducible fibres, such that $-K_E$ is nef but not semiample. In the same family, $-K_E$ can instead have arbitrarily large finite semiampleness index. These are compact primitive examples, with a fixed very ample polarization $P$ satisfying

\[
\boxed{P^3=52,\qquad c_2(X)P=100,\qquad\rho(X)=2.}
\tag{1}
\]

Thus $N=8$ does not force an anticanonical elliptic pencil, or even an elliptic pencil after any multiple. When a multiple does give a pencil, its first possible multiple cannot be bounded using just this compact primitive setting and the fixed polarized invariants (1). The construction and its proof are recorded below pending independent review.

This is an obstruction to a proposed reduction, not an unbounded Hodge family or an example of vanishing adjoint Chern weights.

## Compact construction

Work over $\mathbf C$. Let $Q\subset\mathbf P^5$ be a smooth quadric fourfold, let $L\subset Q$ be a line, and put

\[
\beta:V=\operatorname{Bl}_LQ\longrightarrow Q.
\]

Write $B$ for its exceptional divisor and $H=\beta^*\mathcal O_Q(1)$. Hyperplanes containing $L$ define the globally generated class $H-B$. The blowup is the graph of this projection inside $Q\times\mathbf P^3$, so

\[
P=2H-B=H+(H-B)
\]

is very ample. The codimension-three blowup formula gives

\[
-K_V=4H-2B=2P.
\tag{2}
\]

Thus $V$ is Fano, and a general member $X\in|2P|$ is smooth. Adjunction gives $K_X\simeq\mathcal O_X$; the standard restriction sequence and Kodaira vanishing give $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. The smooth ample-divisor Lefschetz theorem gives

\[
\operatorname{Pic}(X)\simeq\operatorname{Pic}(V)=\mathbf ZH\oplus\mathbf ZB.
\tag{3}
\]

The classical Picard statement is recalled in [Ravindra–Srinivas, opening paragraph](https://arxiv.org/pdf/math/0511134#page=1). It applies to every smooth member under consideration, including the special members constructed below.

The image $Y=\beta(X)\subset Q$ is a quartic section with multiplicity two along $L$, hence a singular complete intersection of type $(2,4)$ in $\mathbf P^5$. It is smooth away from $L$ for the choices below and therefore normal, by the complete-intersection property and Serre's criterion. The restriction

\[
f:X\longrightarrow Y
\]

is an isomorphism away from $E=B\cap X$ and contracts $E$ onto $L$. Its fibres on $E$ are connected conics. Since $\rho(X)=2$ and the nef class $H$ has nonzero cube, its contracted curve space is one-dimensional. Consequently $f$ is a primitive type-III contraction. Crepancy follows either from (2) and adjunction or from cancellation of ambient blowup discrepancy two with hypersurface multiplicity two.

## Exceptional surface

The normal bundle of the line is

\[
\mathcal N=N_{L/Q}\simeq\mathcal O_{\mathbf P^1}(1)^{\oplus2}\oplus\mathcal O_{\mathbf P^1}.
\tag{4}
\]

For example, use coordinates

\[
Q=\{x_0x_2+x_1x_3+x_4x_5=0\},\qquad
L=\{x_2=x_3=x_4=x_5=0\}.
\]

The normal sequence maps $\mathcal O(1)^{\oplus4}$ onto $\mathcal O(2)$ by $(v_2,v_3,v_4,v_5)\mapsto x_0v_2+x_1v_3$. Its kernel is (4).

Use the convention that $B=\mathbf P_L(\mathcal N)$ parametrizes lines, with tautological subbundle $\mathcal O_B(-1)\subset p^*\mathcal N$. Set

\[
\zeta=c_1(\mathcal O_B(1)),\qquad F=p^*c_1(\mathcal O_{\mathbf P^1}(1)).
\]

Then

\[
B|_B=-\zeta,\qquad H|_B=F,\qquad
E\in|2\zeta+4F|,\qquad K_B=-3\zeta-4F.
\]

Adjunction therefore gives

\[
\boxed{K_E=-\zeta|_E.}
\tag{5}
\]

A general defining quadratic form is a section of $\operatorname{Sym}^2\mathcal N^*\otimes\mathcal O_L(4)$. Its determinant has degree

\[
3\cdot4-2\deg\mathcal N=12-4=8.
\]

For a general choice its eight zeros are simple, all corresponding to rank-two quadratic forms. The total surface is smooth and has eight ordinary line-pair fibres. Thus $E$ is a smooth rational conic bundle with $N=8$.

The convention above gives $\int_B\zeta^3=-2$ and $\int_B\zeta^2F=1$, so

\[
K_E^2=\zeta^2(2\zeta+4F)=0,\qquad
\zeta F|_E=2.
\tag{6}
\]

## Unique anticanonical curve

The restriction sequence for $\mathcal O_B(\zeta)$ has kernel $\mathcal O_B(-\zeta-4F)$. This kernel is acyclic on every projective-plane fibre, and hence has no cohomology. Since $p_*\mathcal O_B(\zeta)=\mathcal N^*$, we get

\[
h^0(E,-K_E)=h^0(B,\mathcal O_B(\zeta))
=h^0(L,\mathcal N^*)=1.
\tag{7}
\]

Let $\mathcal W=\mathcal O(1)^{\oplus2}\subset\mathcal N$. The unique section in (7) is induced by $\mathcal N\to\mathcal O$, and its zero divisor on $B$ is

\[
R=\mathbf P_L(\mathcal W)\simeq\mathbf P^1\times\mathbf P^1.
\]

Writing the fibre factor first, the restrictions are

\[
\mathcal O_B(\zeta)|_R=\mathcal O_R(1,-1),\qquad
\mathcal O_B(E)|_R=\mathcal O_R(2,2).
\]

Consequently the unique anticanonical divisor is a general smooth elliptic curve

\[
C=E\cap R\in|\mathcal O_R(2,2)|,
\]

and its normal line bundle in $E$ is

\[
\boxed{\mathcal O_C(C)=\mathcal O_C(1,-1)=:\mathcal L\in\operatorname{Pic}^0(C).}
\tag{8}
\]

In particular, $-K_E=C$ is nef: it is a smooth irreducible effective curve with $C^2=0$.

## Prescribing the elliptic curve

Every smooth $(2,2)$ curve can be prescribed in this construction without sacrificing smoothness of the compact threefold. Here is the required jet calculation.

Modulo the square of the ideal of $L$, the normal coordinates can be written

\[
(x_2,x_3)=(-x_1w,x_0w),\qquad x_4=u,\qquad x_5=v,
\]

where $w$ is the direction in the trivial summand of $\mathcal N$, and $u,v$ are the directions in its two $\mathcal O(1)$ summands. Quartics vanishing to order two along $L$ have arbitrary quadratic normal jets

\[
q=A_4w^2+2B_3wu+2C_3wv+D_2u^2+2E_2uv+F_2v^2,
\tag{9}
\]

where subscripts indicate the degrees of the binary coefficients in $x_0,x_1$. Indeed, terms $x_ix_j$ multiplied by arbitrary binary quadratics give all degree-two coefficients directly; the identities involving $x_2=-x_1w$ and $x_3=x_0w$ generate all binary cubics and quartics in the remaining coefficients. This proves surjectivity onto $H^0(L,\operatorname{Sym}^2\mathcal N^*\otimes\mathcal O(4))$.

Fix any smooth $(2,2)$ curve by fixing the block $D_2u^2+2E_2uv+F_2v^2$. Varying $A_4,B_3,C_3$ gives a general smooth $E$ away from $R$, because $A_4$ supplies a nonvanishing variable value at every point with $w\ne0$. Along $C$, smoothness is automatic from smoothness of the restricted equation on $R$. The projection $C\to L$ is a double cover with four simple branch points. Choose $B_3,C_3$ so that the full determinant is nonzero at those four points. Away from them, the fixed two-by-two block is invertible, and varying $A_4$ separates first jets of the determinant. A general choice therefore has eight simple determinant zeros, all away from the four branch points. The invertible block also excludes rank-one fibres there.

Lift the chosen jet to a quartic on $Q$. Keeping that jet fixed, sections of $\mathcal I_L^3(4)$ are still available; they have no base point outside $L$, since cubes of linear forms vanishing on $L$, multiplied by linear forms, generate there. Bertini therefore makes $Y$ smooth away from $L$. Its strict transform is smooth along $E$ because the restriction of its equation to the smooth divisor $B$ defines the smooth surface $E$. This constructs a smooth compact $X$ for every prescribed smooth $(2,2)$ curve, with the same primitivity proof (3).

## Infinite and finite order

The line bundle $\mathcal L$ in (8) can have infinite order, or any prescribed finite order $r\geq2$. To see this, take an elliptic curve $C$ with two distinct degree-two line bundles $A_0,B_0$. Their maps to $\mathbf P^1$ give an embedding

\[
C\hookrightarrow\mathbf P^1\times\mathbf P^1
\]

with image of bidegree $(2,2)$. The two degree-two involutions cannot identify the same pair of distinct points, or have a common ramification point, unless $A_0\simeq B_0$; this proves the embedding assertion. Under it, $\mathcal O_C(1,-1)=A_0\otimes B_0^{-1}$. Fixing $B_0$ and choosing $A_0=B_0\otimes\mathcal L$ realizes every nontrivial $\mathcal L\in\operatorname{Pic}^0(C)$. The preceding section realizes all these curves in smooth compact primitive examples.

If $\mathcal L$ has infinite order, the exact sequences

\[
0\longrightarrow\mathcal O_E((k-1)C)
\longrightarrow\mathcal O_E(kC)
\longrightarrow\mathcal L^k\longrightarrow0
\]

show inductively that $h^0(E,kC)=1$ for every $k\geq1$. Therefore $-K_E$ is not semiample. Infinite order occurs for a very general smooth $(2,2)$ curve: for each positive integer $k$, the condition $\mathcal L^k\simeq\mathcal O_C$ is a proper closed torsion condition in the relative Picard scheme.

If $\mathcal L$ instead has exact order $r\geq2$, the same argument gives $h^0(E,kC)=1$ for $0\leq k<r$. Since $E$ is rational and $C^2=K_EC=0$, Riemann–Roch gives $\chi(E,\mathcal O_E(kC))=1$. Serre duality gives $h^2(E,kC)=h^0(E,-(k+1)C)=0$, so $h^1(E,kC)=0$ for $0\leq k<r$.

At $k=r$, the last term of the sequence is $\mathcal O_C$ and $H^1(E,(r-1)C)=0$. It follows that

\[
h^0(E,rC)=2,
\]

and one section restricts to a nonzero constant on $C$. Together with the section whose divisor is $rC$, it gives a basepoint-free pencil: every possible common zero would have to lie on $C$, where the second section does not vanish. No smaller positive multiple gives a pencil. Its general fibre is connected, since otherwise Stein factorization would give a pencil of smaller class; $K_E$ is primitive in the torsion-free Picard group of this rational surface, as seen after contracting its eight $(-1)$-components. Adjunction gives genus one. Thus $E$ has Halphen index exactly $r$.

## Fixed polarization

Continue to write $H$ and $E$ for their restrictions to $X$. The intersection numbers are

\[
H^3=8,\qquad H^2E=0,\qquad HE^2=-2,\qquad E^3=0.
\]

Hence $P=2H-E$ has $P^3=52$. Sections of $P$ on $V$ are quadrics on $Q$ vanishing on $L$, so

\[
h^0(V,P)=h^0(Q,\mathcal O_Q(2))-h^0(L,\mathcal O_L(2))=20-3=17.
\]

Since $K_V=-2P$, Kodaira vanishing gives $H^1(V,-P)=0$. The restriction sequence for $X\in|2P|$ yields $h^0(X,P)=17$. Finally Kodaira vanishing on $X$ and Calabi–Yau Riemann–Roch give

\[
17=\frac{P^3}{6}+\frac{c_2(X)P}{12},
\]

which proves $c_2(X)P=100$ and (1). Thus all finite indices above, as well as the nonsemiample case, occur among smooth members of one fixed projective linear system, with one fixed very ample polarization.

For comparison with [the adjoint Chern budget](adjoint-conic-budget.md), the restriction is $P|_E=\zeta+2F$, and

\[
(P|_E)^2=8,\qquad -(P|_E)K_E=4,\qquad
\frac{(-(P|_E)K_E)^2}{(P|_E)^2}=2.
\]

This family therefore obstructs the anticanonical-pencil reduction at the first zero-square case $N=8$. It does not make the adjoint weight tend to zero, does not produce unbounded $N$, and does not settle the remaining independent-span problem.
