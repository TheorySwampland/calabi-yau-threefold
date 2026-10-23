# Picard marking and negative obstruction

Date: 2026-10-23. Status: new geometric refinement of the negative-weight integration criterion, pending separate mathematical review. Marking line bundles on the punctured cone preserves its deformation functor while replacing every negative obstruction space by an explicit smaller subspace. This controls all obstruction orders in a suitable Kuranishi presentation, rather than only the primary bracket. No uniform bound for the remaining quotient dimensions is proved.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and $H$ a very ample line bundle. Write

$$
R_k=H^0(X,kH),\qquad B_k=H^1(X,\Omega_X^1(kH)),\qquad
V_i=H^1(X,T_X(-iH)).
$$

Strictness and the Lefschetz $(1,1)$ theorem identify

$$
B_0=c_1(\operatorname{Pic}(X))\otimes_{\mathbf Z}\mathbf C.
$$

Use the ordinary cohomology multiplication map to define

$$
J_k=\operatorname{im}(R_k\otimes B_0\longrightarrow B_k),
\qquad Q_k=B_k/J_k,\qquad q_k=\dim Q_k.
\tag{1}
$$

There is a graded Kuranishi construction for negative cone deformations whose tangent spaces are the same $V_i$ as before, but whose obstruction target in weight $-k$ is exactly $Q_k^*$. In particular, with $v_i=\dim V_i$,

$$
\boxed{v_1+v_2>q_2+q_3+q_4
\quad\text{or}\quad v_2>q_4}
\tag{2}
$$

produces a normal canonical Gorenstein Fano fourfold containing $X$ as an ample anticanonical Cartier divisor with normal bundle $H$ or $2H$. The first inequality with $v_1$ alone gives normal bundle $H$.

Since $q_k\le\dim B_k$, (2) refines the previous [dimension criterion](negative-direction-dimension-criterion.md) and its [pure second-weight alternative](weighted-obstruction-duality-model.md#weight-criterion). It can improve them only where actual multiplication by Picard classes has nonzero image. It yields no improvement in Picard rank one, because $R_kc_1(H)=0$ for every $k>0$.

## Scalar cohomology and line-bundle extension

Let

$$
\pi:U=\operatorname{Tot}(H^{-1})\setminus X\longrightarrow X
$$

be the punctured cone of the full section ring, with $(\pi_*\mathcal O_U)_j=\mathcal O_X(jH)$. Strictness, Kodaira vanishing and Serre duality give

$$
H^1(X,jH)=H^2(X,jH)=0\quad(j\in\mathbf Z).
$$

Since $\pi$ is affine and cohomology of quasi-coherent sheaves commutes with these direct sums, it follows that

$$
\boxed{H^1(U,\mathcal O_U)=H^2(U,\mathcal O_U)=0.}
\tag{3}
$$

Choose line bundles $D_1,\ldots,D_\rho$ whose complex Chern classes span $B_0$, and put $\mathcal L_a=\pi^*D_a$. For a small extension of Artin rings with kernel $I$, the obstruction to lifting a line bundle over a given deformation of $U$ belongs to $H^2(U,\mathcal O_U)\otimes I$, and its isomorphism classes of lifts form a torsor under $H^1(U,\mathcal O_U)\otimes I$. This is the multiplicative thickening sequence of [Stacks, Lemma 37.4.1](https://stacks.math.columbia.edu/tag/0C6Q). Induction using (3) therefore proves

$$
\operatorname{Def}(U;\mathcal L_1,\ldots,\mathcal L_\rho)
\xrightarrow{\ \sim\ }\operatorname{Def}(U)
\tag{4}
$$

on functors of isomorphism classes. Scalar automorphisms of the lifted line bundles remain, so (4) is not claimed as an equivalence of deformation groupoids with unchanged automorphism groups.

The markings consequently impose no extra condition on which deformations exist. Their role is to supply a smaller complete obstruction space.

## Simultaneous Atiyah sheaf

Let $\mathcal A$ be the fiber product over $T_U$ of the Atiyah sheaves of the $\mathcal L_a$. It is a locally free sheaf of Lie algebras with the common symbol map, fitting into

$$
0\longrightarrow\mathcal O_U^{\oplus\rho}
\longrightarrow\mathcal A\longrightarrow T_U\longrightarrow0.
\tag{5}
$$

The extension components are $c_1(\mathcal L_a)$. The natural fiber-scaling linearizations preserve (5), so its Čech or Thom–Whitney deformation complex has the same integer weight grading as the original tangent complex.

The simultaneous Atiyah complex controls the marked deformations in (4). A direct local description avoids a properness assumption on $U$: choose an invariant affine cover trivializing all $\mathcal L_a$, and describe a deformation by scheme transition automorphisms together with the transition units of the line bundles. Across a small extension, their joint cocycle error is a two-cocycle in (5); correcting it is precisely the obstruction problem. The one-line-bundle construction is [Altmann–Christophersen, Theorem 3.1(ii)–(iv) and its Čech proof](https://arxiv.org/pdf/0901.2502#page=5). Their projectivity hypothesis for the hull and effectivity assertions is not invoked; the displayed affine-cover obstruction construction applies here. Taking fiber products supplies the finite tuple.

Equation (3) turns the long cohomology sequence of (5) into

$$
H^1(U,\mathcal A)\simeq H^1(U,T_U)
\tag{6}
$$

and

$$
H^2(U,\mathcal A)
=\ker\left(H^2(U,T_U)
\longrightarrow H^3(U,\mathcal O_U)^{\oplus\rho}\right).
\tag{7}
$$

Thus no negative tangent direction is lost.

## Exact negative target

For $k>0$, the existing [punctured-cone calculation](negative-weight-semiregularity-gap.md#exact-obstruction-space) gives

$$
H^2(U,T_U)_{-k}\simeq H^2(X,T_X(-kH))\simeq B_k^*.
\tag{8}
$$

Under (8), the connecting map in (7) is cup product with the classes $c_1(D_a)$. Its Serre dual is

$$
R_k^{\oplus\rho}\longrightarrow B_k,
\qquad(s_1,\ldots,s_\rho)\longmapsto
\sum_a s_a c_1(D_a).
\tag{9}
$$

For an explicit degreewise description, push (5) to $X$. The weight-zero sheaf is the simultaneous base Atiyah sheaf for $(H,D_1,\ldots,D_\rho)$, with the $H$ factor recording the vertical Euler field. Twist it by $-kH$. Its connecting map has one $H$ component and the $\rho$ components in (9). The $H$ component is zero: the first-jet sequence for $kH$ gives $s\,c_1(kH)=0$ for every $s\in R_k$, hence $s\,c_1(H)=0$ in characteristic zero. The remaining components are exactly (9).

Therefore (7) gives the canonical identification

$$
\boxed{H^2(U,\mathcal A)_{-k}=J_k^\perp\simeq Q_k^*.}
\tag{10}
$$

This also proves independence of the choice of spanning line bundles. If $\rho(X)=1$, then $B_0=\mathbf Cc_1(H)$ and the first-jet identity makes $J_k=0$. At higher rank that identity kills only the polarization direction; it does not show that (9) vanishes on every other divisor class.

## Polynomial integration

Apply the weight-preserving Kuranishi recursion from [negative-direction-dimension-criterion.md](negative-direction-dimension-criterion.md#polynomial-kuranishi-equation) to the simultaneous Atiyah complex. Equations (6) and (10) replace its cohomology spaces without changing the recursion. The [jet-bundle cutoff](jet-bundle-obstruction-cutoff.md) gives $B_k=0$ for $k\ge5$, so the new obstruction groups vanish there as well.

On $V_1\oplus V_2$, assign coordinate weights one and two. The obstruction equations take values in $Q_2^*,Q_3^*,Q_4^*$ and retain exactly the permitted monomial types

$$
\begin{array}{c|c}
Q_2^*&x^2\\
Q_3^*&x^3,xy\\
Q_4^*&x^4,x^2y,y^2.
\end{array}
\tag{11}
$$

They have at most $q_2+q_3+q_4$ scalar components. The height theorem gives a nonzero common zero under the first inequality in (2). On $x=0$, only at most $q_4$ quadratic equations in $v_2$ variables remain, giving the second inequality. A nonzero zero supplies an equivariant formal deformation of the marked punctured cone; forgetting the markings gives the required deformation of $U$ with the same tangent class.

The filling, positive-weight algebraization and nonconical Fano-extension arguments from [negative-weight-extension-integration.md](negative-weight-extension-integration.md) now apply unchanged. If $x\ne0$, the nonzero first neighborhood has normal bundle $H$. If $x=0$ and $y\ne0$, even-weight descent gives normal bundle $2H$, as established in the two-weight criterion. No extension of the markings over the filled vertex or over the compactified fourfold is required for this conclusion.

Equation (10) controls all obstruction orders of this marked construction. It does not assert that an arbitrarily chosen earlier Kuranishi map already has values in the displayed subspace without changing its choices. The new Kuranishi presentation and the equivalence (4) are sufficient for the integration theorem.

## Remaining issue

Outside the canonical-extension class, the necessary budget sharpens to

$$
v_1+v_2\le q_2+q_3+q_4,\qquad v_2\le q_4.
\tag{12}
$$

If another accepted argument gives $V_2=0$, this becomes $v_1\le q_2+q_3+q_4$. Vanishing of negative tangent groups in weights at least three, or in weight two, does not itself make any $Q_k$ vanish.

The remaining task is to control the actual multiplication images $R_kB_0$ or the quotients $Q_k$ in the unbounded residual. No lower bound for their ranks follows here from the Picard number alone. The result supplies a geometric restriction not contained in abstract dimensions, cyclicity or weight bookkeeping, while preserving the Picard-rank-one limitation and the unrestricted Hodge problem.
