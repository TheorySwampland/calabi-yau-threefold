# Obstruction to a small-curve Chern budget

Let $X$ be a smooth projective threefold with $K_X\simeq\mathcal O_X$, let $H$ be very ample, and put $c=c_2(X)\cdot H$. This note records two limitations of extending the divisorial logarithmic Chern budget to small contractions. First, blowing up curves and modifying the pulled-back cotangent bundle gives a nonnegative exceptional contribution to the discriminant. Second, at the fixed value $c=72$, a polarized Schoen threefold has infinitely many primitive small rays, with unbounded $H$-degree. A suitable example even has infinitely many pairwise disjoint curves of this kind.

These statements do **not** rule out a bound on the dimension of the span of the exceptional curve classes, on the relative Picard number of a single contraction, or a special theorem when $c=12$.

## Codimension-two extension

There is no torsion-free analogue of the divisor residue sequence of the form

$$
0\longrightarrow\Omega_X^1\longrightarrow\mathcal V\longrightarrow\mathcal Q\longrightarrow0,
\qquad
0\ne\mathcal Q,\quad\operatorname{codim}_X\operatorname{Supp}\mathcal Q\ge2.
$$

Indeed, if $\mathcal V$ were torsion-free, then $\mathcal V^{**}$ and $\Omega_X^1$ would be reflexive sheaves identified away from a subset of codimension at least two. The identification extends uniquely, so the composite $\Omega_X^1\to\mathcal V\to\mathcal V^{**}\simeq\Omega_X^1$ is the identity. Since $\mathcal V\hookrightarrow\mathcal V^{**}$, this forces $\mathcal V=\Omega_X^1$ and $\mathcal Q=0$.

Thus a nonzero quotient supported on exceptional curves cannot be inserted into the usual residue construction while preserving torsion-freeness.

## Blowup calculation

Let $C_1,\ldots,C_m$ be disjoint smooth curves, let $\pi:W\to X$ be their blowup, and write

$$
F=\sum_iF_i,\qquad A=\pi^*H,\qquad s=\sum_iH\cdot C_i.
$$

Then

$$
K_W=F,\qquad F^2\cdot A=-s,\qquad c_2(W)\cdot A=c+s.
$$

For the last equality, take a general $S\in|H|$. Its inverse image $T$ is the blowup of $S$ at $s$ reduced points. Adjunction gives $c_2(T)=(c_2(W)-c_1(W)A+A^2)\cdot A=c_2(W)\cdot A+H^3$, since $F\cdot A^2=0$. On the other hand, $e(T)=e(S)+s=c+H^3+s$. This also agrees with the general blowup Chern formula in [Aluffi, §1.9.2](https://arxiv.org/pdf/0809.2425).

For $\mathcal V=\Omega_W^1(\log F)$, the residue sequence gives

$$
c_1(\mathcal V)=2F,\qquad c_2(\mathcal V)=c_2(W)+2F^2.
$$

Writing $\Delta(\mathcal V)=6c_2(\mathcal V)-2c_1(\mathcal V)^2$, one obtains

$$
\boxed{\Delta(\mathcal V)\cdot A=6c+2s.}
$$

The sign is positive. If the curves are simultaneously contracted by a projective small contraction $f:X\to Y$, take $D=\pi^*f^*L$ for an ample divisor $L$ on $Y$. Then $K_W+F=2F$ is effective and $c_1(\mathcal V)\cdot D\cdot A=0$. Generic semipositivity makes $\mathcal V$ semistable for the movable curve class $DA$, and the nef-polarization Bogomolov inequality gives only $6c+2s\ge0$. The applicable results are [Campana–Păun, Theorem 1.3](https://arxiv.org/pdf/1508.02456) and [Langer, Theorem 3.13](https://arxiv.org/pdf/2107.03125).

Changing to an orbifold boundary $\sum_i b_iF_i$ has the same sign. Its Chern expressions are

$$
c_1^{\mathrm{orb}}=\sum_i(1+b_i)F_i,
\qquad
c_2^{\mathrm{orb}}=c_2(W)+2\sum_i b_iF_i^2,
$$

and hence

$$
\Delta^{\mathrm{orb}}\cdot A
=6c+2\sum_i(b_i-2)^2H\cdot C_i.
$$

This applies to the usual orbifold coefficients $b_i=1-1/n_i$ and the logarithmic value $b_i=1$; the displayed polynomial is positive throughout $0\le b_i\le1$.

## Exceptional modification

The sign obstruction holds for every locally free modification supported on the exceptional divisor, regardless of semistability.

**Surface lemma.** Let $p:T\to S$ be the blowup of a smooth projective surface at distinct points $p_j$, with exceptional curves $E_j$. Let $V$ be a rank-$r$ vector bundle on $S$, and let $M$ be a rank-$r$ vector bundle on $T$ identified with $p^*V$ away from the $E_j$. Then

$$
\int_T\Delta(M)\ge\int_S\Delta(V),
\qquad
\Delta=2r c_2-(r-1)c_1^2.
$$

To prove this, tensor $M$ by an exceptional line bundle until

$$
c_1(M)-p^*c_1(V)=\sum_jk_jE_j,
\qquad 0\le k_j<r.
$$

Tensoring by a line bundle leaves the discriminant unchanged. The identification off the exceptional curves embeds $p_*M$ in the reflexive sheaf $V$; its quotient has finite length. Set

$$
\ell_j=\operatorname{length}_{p_j}(V/p_*M)
+\operatorname{length}_{p_j}(R^1p_*M)\ge0.
$$

Leray and surface Riemann–Roch give

$$
\chi(T,M)=\chi(S,V)-\sum_j\ell_j,
\qquad
\int_Tc_2(M)-\int_Sc_2(V)
=\sum_j\left(\frac{-k_j^2+k_j}{2}+\ell_j\right).
$$

Here $K_T=p^*K_S+\sum_jE_j$ and $E_j^2=-1$. Substituting in the discriminant yields the exact formula

$$
\boxed{\int_T\Delta(M)-\int_S\Delta(V)
=\sum_j\bigl(k_j(r-k_j)+2r\ell_j\bigr)\ge0.}
$$

Apply the lemma to a general $S\in|H|$, its inverse image $T$, and the restriction of any rank-$r$ vector bundle $\mathcal M$ on $W$ identified with $\pi^*\mathcal B$ off $F$, where $\mathcal B$ is a vector bundle on $X$. It follows that

$$
\boxed{\Delta(\mathcal M)\cdot\pi^*H\ge\Delta(\mathcal B)\cdot H.}
$$

In particular, for $\mathcal B=\Omega_X^1$, the right side is $6c$. Thus no such locally free exceptional modification, including a chain of elementary transforms whose final sheaf is locally free, produces a negative curve contribution against $\pi^*H$. A different bundle, a different pairing, or additional geometry would be needed.

## Fixed polarized example

Take two general rational elliptic surfaces $f_i:S_i\to\mathbf P^1$, presented as pencils of plane cubics, and identify their bases so that the two discriminant sets are disjoint. Their fiber product is the smooth Schoen threefold

$$
X=S_1\times_{\mathbf P^1}S_2
\subset\mathbf P_x^2\times\mathbf P_t^1\times\mathbf P_y^2,
$$

a complete intersection of multidegrees $(3,1,0)$ and $(0,1,3)$. Adjunction gives $K_X\simeq\mathcal O_X$. The Koszul resolution, together with the acyclicity of $\mathcal O(-3,-1,0)$ and $\mathcal O(0,-1,-3)$ and the top cohomology of $K_{\mathbf P^2\times\mathbf P^1\times\mathbf P^2}$, gives $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. These smooth Schoen fiber products are also simply connected; see [Bouchard–Donagi, §1.2](https://arxiv.org/pdf/0704.3096).

Let $x,t,y$ denote the restrictions of the three hyperplane classes. Then $H=x+t+y$ is very ample. In the ambient Chow ring,

$$
[X]=(3x+t)(t+3y),\qquad x^3=t^2=y^3=0,\qquad\int x^2ty^2=1.
$$

The normal sequence gives

$$
c_2(X)=3x^2+3y^2+3xt+3ty,
\qquad
\boxed{H^3=c_2(X)\cdot H=72.}
$$

Each $S_i$ has infinitely many sections: for a general cubic pencil its Mordell–Weil group has rank eight, since all twelve singular fibers are irreducible and the Shioda–Tate formula gives $10-2=8$. The section construction and the extension of section translations to automorphisms are described in [Grassi–Morrison, pp. 1–3](https://arxiv.org/pdf/alg-geom/9212004). For any pair of sections $e_i\subset S_i$, the fiber-product curve

$$
C=e_1\times_{\mathbf P^1}e_2\simeq\mathbf P^1
$$

has $N_{C/X}\simeq\mathcal O_{\mathbf P^1}(-1)^{\oplus2}$. Indeed, each section is a $(-1)$-curve on its rational elliptic surface, and both maps are smooth along their sections; the normal bundle of the fiber-product section is the direct sum of the two normal line bundles.

Every such $C$ admits a primitive projective small contraction. Blow down $e_i$ to a point by $q_i:S_i\to T_i$, and choose an ample divisor $A_i$ on $T_i$. The divisor

$$
D_C=\operatorname{pr}_1^*q_1^*A_1+\operatorname{pr}_2^*q_2^*A_2
$$

is semiample and big on $X$, and its only contracted curve is $C$. This follows by restricting $q_1\times q_2$ to $X$: outside $e_1\times e_2$ the restriction has no positive-dimensional fiber, while $X\cap(e_1\times e_2)=C$. The resulting Stein factorization is birational and contracts exactly $C$, so the relative numerical rank is one. Distinct such curves give distinct rays, since the divisor $D_C$ is positive on every other curve.

This recovers the infinite-ray phenomenon explicitly recorded in [Namikawa, introduction, p. 151](https://doi.org/10.1215/kjm/1250519897), and discussed in [Uehara, pp. 6–7](https://arxiv.org/pdf/math/0312498). The numerical polarization calculation above is independent of those references.

The $H$-degrees of these curves are unbounded. Otherwise their Hilbert polynomials $dm+1$ would range over a finite set. Each curve is an isolated point of its Hilbert scheme because $H^0(C,N_{C/X})=0$, whereas a finite-type scheme has only finitely many isolated points. Thus even the degree of one primitive small exceptional curve is not bounded by a function of $c$ alone.

## Disjoint refinement

One can choose a single example above with infinitely many pairwise disjoint such curves. Choose infinite-order sections $P_i$ of $S_i$, with zero sections $0_i$, and set

$$
T_i(k)=\{t\in\mathbf P^1:kP_i(t)=0_i(t)\},\qquad k\ne0.
$$

Each $T_i(k)$ is finite because the two sections are distinct. Sections lie in the smooth locus of their elliptic fibration, including over the nodal fibers, so equality of two multiples is equivalent to their difference specializing to zero.

Choose the base identification $g\in\operatorname{PGL}_2(\mathbf C)$ so that the discriminant sets are disjoint and

$$
T_1(k)\cap g(T_2(k))=\varnothing\quad\text{for every }k\ne0.
$$

Such a $g$ exists: each forbidden coincidence $g(t)=s$ is a proper closed subset, and a countable union of proper closed subsets cannot cover $\operatorname{PGL}_2(\mathbf C)$. With this one choice, the curves

$$
C_n=(nP_1,nP_2)\subset X,\qquad n\in\mathbf Z,
$$

are pairwise disjoint, have normal bundle $\mathcal O(-1)^{\oplus2}$, and are individually primitive projectively contractible by the preceding construction. The change of base identification preserves the complete-intersection presentation and $c_2(X)\cdot H=72$.

Consequently, a fixed positive $c$ does not bound the number of individually contractible disjoint small curves either. This refinement is a deduction from the explicit construction, not a quoted assertion from the cited papers. No simultaneous projective contraction is asserted. The curves $C_n$ lie in one automorphism orbit under section translations, so this example also gives no obstruction to a bound on automorphism orbits. Since $X$ is fixed, its Néron–Severi rank is finite and the classes in sufficiently large collections are necessarily dependent. Controlling their independent numerical rank remains a separate problem.
