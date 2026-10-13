# Many negative directions force an extension

Date: 2026-10-14. Status: new sufficient integration theorem, pending review.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and let $H$ be very ample. Set

$$
v=h^1(X,T_X(-H)),\qquad
b_k=h^1(X,\Omega_X^1(kH)),\qquad
b=b_2+b_3+b_4.
$$

If

$$
v>b,
\tag{1}
$$

then $X$ occurs as an ample anticanonical Cartier divisor in a normal canonical Gorenstein Fano fourfold $Y$, with normal bundle $H$. The fourfold is smooth near $X$; smoothness away from $X$ is not asserted.

More precisely, after choosing a graded Kuranishi slice, there are homogeneous polynomial maps

$$
\kappa_k:V\longrightarrow W_k\qquad(k=2,3,4),
\tag{2}
$$

where

$$
V=H^1(X,T_X(-H)),\qquad
W_k=H^1(X,\Omega_X^1(kH))^*,
$$

and $\kappa_k$ has ordinary polynomial degree $k$. Every nonzero common zero $\eta$ of (2) is the first-neighborhood class of such an extension. If (1) holds, the projective common zero locus is nonempty and has dimension at least $v-b-1$.

This replaces total obstruction vanishing by a comparison of dimensions. The polynomial maps depend on choices, and their zero locus need not contain every integrable first-order direction. It is a sufficient locus obtained by setting the other tangent coordinates of a chosen Kuranishi slice to zero.

## Graded deformation complex

Let

$$
U=\operatorname{Tot}(H^{-1})\setminus X.
$$

Choose a finite invariant affine cover with affine intersections, and let $L$ be the Thom–Whitney differential graded Lie algebra of its tangent Čech semicosimplicial Lie algebra. It has a second grading, the fiber-scaling weight. The differential preserves weight and the bracket adds weights.

The cohomology and deformation identifications are

$$
H^i(L)=H^i(U,T_U),
\qquad \operatorname{Def}_L\simeq\operatorname{Def}_U.
\tag{3}
$$

They hold for this smooth nonproper $U$: properness is not required by [Iacono–Manetti, Theorems 5.2–5.3, pp. 14–15](https://arxiv.org/pdf/0902.0732#page=14). Equivariance is retained throughout because the cover, differential, and bracket are graded.

The calculation in [negative-weight-semiregularity-gap.md](negative-weight-semiregularity-gap.md) gives

$$
H^1(L)_{-1}\simeq V,\qquad
H^2(L)_{-k}\simeq W_k\quad(k>0).
\tag{4}
$$

The accepted [jet-bundle cutoff](jet-bundle-obstruction-cutoff.md) gives

$$
H^2(L)_{-k}=0\qquad(k\ge5).
\tag{5}
$$

Each weight piece in (4) is finite dimensional. No finite-dimensionality assertion about all of $H^1(L)$ is needed.

## Polynomial Kuranishi equation

Choose vector-space complements to boundaries and cycles separately in each weight and each cohomological degree. They give weight-preserving maps

$$
i:H^*(L)\longrightarrow L,\qquad
p:L\longrightarrow H^*(L),\qquad
h:L\longrightarrow L[-1]
$$

satisfying

$$
pi=\mathrm{id},\qquad di=0,\qquad pd=0,
\qquad dh+hd=\mathrm{id}-ip.
\tag{6}
$$

The complements may also be chosen so that $h^2=hi=ph=0$. These are choices in complexes of complex vector spaces; no analytic harmonic theory or semistability hypothesis is involved.

Let $x$ denote the universal vector in the finite-dimensional space $V$. There is a unique formal power series

$$
z(x)=\sum_{n\ge1}z_n(x),\qquad z_1(x)=ix,
$$

solving

$$
z=ix-\frac12h[z,z].
\tag{7}
$$

It is constructed recursively by total polynomial degree. Each $z_n$ is homogeneous of degree $n$ in $x$, lies in cohomological degree one, and has fiber weight $-n$. Define

$$
\kappa(x)=\frac12p[z(x),z(x)].
\tag{8}
$$

Its degree-$n$ part belongs to $H^2(L)_{-n}$ and has $n\ge2$. Equation (5) therefore makes (8) an ordinary polynomial map with only three homogeneous components:

$$
\kappa=\kappa_2+\kappa_3+\kappa_4.
\tag{9}
$$

For example,

$$
\begin{aligned}
z_2&=-\tfrac12h[ix,ix],&
\kappa_2&=\tfrac12p[ix,ix],\\
z_3&=-h[ix,z_2],&
\kappa_3&=p[ix,z_2],\\
&&\kappa_4&=p[ix,z_3]+\tfrac12p[z_2,z_2].
\end{aligned}
\tag{10}
$$

Thus there are at most $b_k$ scalar equations of degree $k$. Some may vanish or be algebraically redundant; $b$ is an upper bound on the number used here.

For completeness, these equations suffice for the full Maurer–Cartan equation, not just for a finite-order lift. Put

$$
F=dz+\frac12[z,z].
$$

From (6)–(8), the derivation identity, and $[[z,z],z]=0$, one obtains

$$
F=i\kappa+h[F,z].
\tag{11}
$$

If $\kappa=0$, equation (11) forces $F=0$ recursively in polynomial degree, since bracketing with $z$ raises that degree. Conversely $pF=\kappa$, so a solution of (7) is Maurer–Cartan exactly when its Kuranishi equation vanishes. This is the algebraic Kuranishi recursion in [Manetti, §4, Definition 4.3 and Proposition 4.6](https://arxiv.org/pdf/math/0507284#page=17); equations (7)–(11) supply the needed argument explicitly in the present grading.

## Dimension and an equivariant arc

Choose bases in $W_2,W_3,W_4$. The scalar components of (2) generate a homogeneous ideal $I$ in the polynomial ring $\operatorname{Sym}(V^*)$ using at most $b$ generators, all of positive degree. Krull's height theorem gives

$$
\dim V(I)\ge v-b.
\tag{12}
$$

When $v>b$, this cone cannot be supported only at the origin. Over $\mathbf C$ it therefore has a nonzero closed point $\eta$. Its projectivization has dimension at least $v-b-1$.

For such $\eta$, substitute $x=t\eta$ in (7). By homogeneity,

$$
\kappa(t\eta)=t^2\kappa_2(\eta)+t^3\kappa_3(\eta)+t^4\kappa_4(\eta)=0.
$$

Thus $z(t\eta)$ is a compatible formal Maurer–Cartan solution with initial class $\eta$. Assign $t$ weight $1$. Each term $t^nz_n(\eta)$ has total weight zero, so (3) produces an equivariant formal deformation of $U$ over $\mathbf C[[t]]$.

Only a formal arc is asserted at this stage. Analytic convergence of $z(x)$ is unnecessary: positive grading gives a separate algebraization below.

## Algebraization and the Fano conclusion

The filling and algebraization steps of [negative-weight-extension-integration.md](negative-weight-extension-integration.md) use the existence of the compatible equivariant formal deformation, rather than vanishing of its obstruction spaces. They therefore apply to the arc just constructed. Here are their inputs and output.

Write $R=\bigoplus_{j\ge0}H^0(X,jH)$. Strictness, Kodaira vanishing, and Serre duality give $H^1(U,\mathcal O_U)=0$. For the Artin truncations $U_a$ of the formal deformation, global sections $R_a=\Gamma(U_a,\mathcal O_{U_a})$ are flat over $\mathbf C[t]/(t^{a+1})$, commute with reduction, and recover $U_a$ on the punctured affine cone. They fit into

$$
0\longrightarrow t^aR\longrightarrow R_a\longrightarrow R_{a-1}\longrightarrow0.
\tag{13}
$$

All graded pieces have nonnegative degree. Since $t$ has degree one, $(R_a)_j$ stabilizes once $a>j$. The graded direct sum of those stable pieces is a finitely generated ordinary algebra $A$, with

$$
A/(t)=R,\qquad A/(t^{a+1})=R_a,
$$

and $t$ a nonzerodivisor. Finite generation follows by lifting homogeneous generators of $R$ and inducting on degree. This is the positive-weight finiteness mechanism of [Pinkham, Proposition 2.3 and §4](https://www.numdam.org/item/AST_1974__20__1_0.pdf), used with the actual formal lift constructed above.

Then $Y=\operatorname{Proj}A$ contains the original $X=(t=0)$ as an ample Cartier divisor, is smooth near $X$, and has normal bundle $H$. The projective degeneration obtained by replacing $t$ with $\lambda u$ has normal projective-cone special fiber and every nonzero fiber isomorphic to $Y$; openness of geometric normality makes $Y$ normal. The nonzero first-order class $\eta$ is exactly its nonsplit conormal extension class, so the generalized-cone alternative is excluded. The accepted [normal ample-extension theorem](ample-fourfold-extension.md) then gives canonical Gorenstein singularities and $K_Y\sim-X$. This proves the claimed Fano extension.

## Second tangent weight

The same construction gives a stronger alternative. Put

$$
V_1=H^1(X,T_X(-H)),\qquad
V_2=H^1(X,T_X(-2H)),\qquad v_i=\dim V_i.
$$

Then

$$
v_1+v_2>b_2+b_3+b_4
\tag{14}
$$

forces a canonical Gorenstein Fano extension with normal bundle either $H$ or $2H$.

To prove this, run (7) with the universal tangent $x+y\in V_1\oplus V_2$ and assign coordinate weights one to $x$ and two to $y$. The obstruction component in $W_k$ is a polynomial of weighted degree $k$, and there are no components with $k\ge5$. Its possible monomial types are

$$
\begin{array}{c|c}
\text{Target}&\text{Monomial type}\\\hline
W_2&x^2\\
W_3&x^3,\ xy\\
W_4&x^4,\ x^2y,\ y^2.
\end{array}
\tag{15}
$$

The resulting polynomial zero locus in the ordinary affine space $V_1\oplus V_2$ has dimension at least $v_1+v_2-b$. Under (14), it has a nonzero complex point $(\eta_1,\eta_2)$. This is a statement about a finite polynomial scheme, rather than only the formal germ at its origin. Weighted homogeneity provides the formal arc

$$
x=t\eta_1,\qquad y=t^2\eta_2.
\tag{16}
$$

If $\eta_1\ne0$, the preceding algebraization argument gives normal bundle $H$.

If $\eta_1=0$, the solution contains only even powers of $t$. Write $s=t^2$. All vector-field coefficients have even fiber weight, so the deformation over $\mathbf C[[s]]$ is invariant under the subgroup $\mu_2\subset\mathbf G_m$, acting trivially on the base. This action remains free on each Artin deformation because it is free on $U$. Taking quotients gives compatible deformations of

$$
U/\mu_2\simeq\operatorname{Tot}(H^{-2})\setminus X.
$$

The quotient is calculated on the invariant affine cover; invariants are exact in characteristic zero and commute with reduction. Equivalently, this is descent along the central finite étale double cover. The nonzero class $\eta_2$ descends to its weight-$-1$ tangent class. For the quotient scaling group, $s$ has weight one. Applying the same algebraization to the polarization $2H$ therefore gives normal bundle $2H$.

The quotient step matters: a weight-$-2$ class has zero first-neighborhood class for normal bundle $H$, so that class alone cannot exclude the generalized cone for that polarization. Descent changes the polarization and supplies a nonzero first-neighborhood class for $2H$.

## Numerical consequence and limitation

The theorem gives a necessary obstruction budget for any polarized threefold outside the canonical-extension class:

$$
\text{no such extension}\quad\Longrightarrow\quad
h^1(X,T_X(-H))\le\sum_{k=2}^4h^1(X,\Omega_X^1(kH)).
\tag{17}
$$

For example, in Picard rank one, $H^3>1024$ excludes such an extension by [rank-one-ample-extension-degree.md](rank-one-ample-extension-degree.md), so (17) necessarily holds. For primitive $H$, the sharper threshold is $H^3>625$. Combining (17) with the section estimate in [negative-tangent-section-bound.md](negative-tangent-section-bound.md) gives

$$
\sum_{k=2}^4h^1(X,\Omega_X^1(kH))
\ge h^{2,1}(X)-h^{1,1}(X)-\frac32H^3-\frac34c_2(X)H.
\tag{18}
$$

For a very ample Picard-one polarization, its right side is at least $h^{2,1}(X)-3H^3-31$. This is a lower bound on the required obstruction dimension in the excluded-extension branch; it is not an upper bound on the actual obstruction maps or a proof that they are nonzero.

Riemann–Roch records exactly what a useful opposite bound must control. Put $v_k=h^1(X,T_X(-kH))$, $a_k=h^0(X,\Omega_X^1(kH))$, $d=H^3$, and $c=c_2(X)H$. Then

$$
b_k=a_k+v_k-\frac{k^3d}{2}+\frac{3kc}{4}
      +h^{1,1}(X)-h^{2,1}(X).
\tag{19}
$$

If $H$ is primitive, $\rho(X)=1$, and $d\ge30$, the accepted index-specific extension argument gives $v_3=v_4=0$. In that range,

$$
b=a_2+a_3+a_4+v_2-\frac{99}{2}d+\frac{27}{4}c
    +3-3h^{2,1}(X).
\tag{20}
$$

The cubic sum is $2^3+3^3+4^3=99$.

The two-weight criterion removes $v_2$ from the large-degree residual. Assume now that $H$ is primitive, $\rho(X)=1$, and $d>625$. The index-specific extension bounds exclude normal bundle $H$ because $d>625$, and normal bundle $2H$ because $d>128$. Thus (14) cannot hold:

$$
v_1+v_2\le b_2+b_3+b_4.
\tag{21}
$$

Use $v_1=\frac12d-\frac34c-1+h^{2,1}-a_1+b_1$ and (20). The $v_2$ terms cancel, giving

$$
4\bigl(h^{2,1}(X)-1\bigr)+50d-\frac{15}{2}c+b_1
\le\sum_{k=1}^4a_k.
\tag{22}
$$

The companion [section-count argument](negative-weight-section-count.md) proves, with $s=a_1$ and $r=h^0(X,H)=(2d+c)/12$,

$$
\sum_{k=1}^4a_k\le10s+12r+45d-12.
$$

Substituting in (22) gives an explicit necessary inequality on this $d>625$ residual:

$$
4h^{2,1}(X)+b_1\le10s+102r-20d-8
=10s-3d+\frac{17}{2}c-8.
\tag{23}
$$

In particular, under the additional condition $H^0(X,\Omega_X^1(H))=0$,

$$
h^{2,1}(X)
\le-\frac34d+\frac{17}{8}c-2-\frac14b_1
\le\frac72d+83.
\tag{24}
$$

The last inequality uses the classical very ample estimate $c\le2d+40$ and $b_1\ge0$. The vanishing of $s$ is an additional hypothesis, not a consequence of primitivity or Picard rank one. Substituting only the general bound $s\le2d$ in (23) is too coarse to improve existing general Hodge-versus-degree estimates. No semistability of a small hyperplane restriction is assumed, and no absolute Hodge bound is claimed.

Finally, the same recursion works for any ample $H$ once the finite obstruction cutoff is substituted: use degrees $2,\ldots,39$, or $2,\ldots,29$ if $H^3>1$, with the corresponding sum of obstruction dimensions. The very ample case is distinguished by the three polynomial degrees in (2).
