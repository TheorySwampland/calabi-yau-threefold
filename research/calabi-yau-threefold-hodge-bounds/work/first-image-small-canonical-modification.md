# Small canonical modification of the actual first image

Date: 2026-10-27. Status: new consequence of relative threefold abundance and the complete-base geometry, pending separate mathematical review. The actual normalized first image admits a projective small modification that is log canonical and Cohen–Macaulay. The remaining finite defect is exactly the first higher direct image of the structure sheaf under that modification. The argument does not show that the modification is an isomorphism.

## Hypothesis and result

Impose the complete-base hypothesis of [the canonical-defect theorem](first-image-canonical-defect.md#exact-hypothesis-on-the-entire-base). Thus the smooth strict Calabi–Yau source $(X,H)$ has section-atomic $H$, $r=h^0(X,H)\ge122$, and birational complete first map. Its entire base is a disjoint union of smooth generically reduced rank-zero elliptic curves and ordinary simple points. The prescribed two blowups along each curve and one blowup at each point resolve the actual complete system.

Use the resulting morphisms

$$
\pi:W\longrightarrow X,\qquad f:W\longrightarrow Y,
\qquad M=f^*A,
\tag{1}
$$

where $Y$ is the normalization of the actual first image and $A$ is its ample hyperplane pullback. Write $D_i=C_i\times\mathbf P^1$ for the first exceptional strict transforms, $G_i\simeq\mathbb F_1$ for the adjacent exceptional surfaces, and $J_a\simeq\mathbf P^2$ for the exceptional planes. Put $D=\sum_iD_i$, and choose canonical divisors using the original Calabi–Yau form.

There is a factorization

$$
\boxed{
W\xrightarrow{\,h\,}Y^\dagger\xrightarrow{\,p\,}Y
}
\tag{2}
$$

with the following properties.

* The morphism $p$ is projective, birational and small. It is an isomorphism away from finitely many points.
* The normal threefold $Y^\dagger$ is $\mathbf Q$-Gorenstein and log canonical, $K_{Y^\dagger}$ is $p$-ample, and

    $$
    \boxed{K_W+D=h^*K_{Y^\dagger}.}
    \tag{3}
    $$

* Each $\ell_i^\dagger=h(D_i)$ is a copy of $\mathbf P^1$, the lines $\ell_i^\dagger$ are pairwise disjoint, and $p:\ell_i^\dagger\to\ell_i=f(D_i)$ is an isomorphism.
* The threefold $Y^\dagger$ is Cohen–Macaulay and is canonical away from these lines. If $V_i=H^1(C_i,\mathcal O_{C_i})$, then

    $$
    R^1h_*\mathcal O_W
    =\bigoplus_iV_i\otimes\mathcal O_{\ell_i^\dagger},
    \qquad R^2h_*\mathcal O_W=0.
    \tag{4}
    $$

Let $\mathcal T_0$ be the maximal finite subsheaf of $R^1f_*\mathcal O_W$. The finite defect has the concrete description

$$
\boxed{\mathcal T_0=R^1p_*\mathcal O_{Y^\dagger}.}
\tag{5}
$$

The locus where $Y$ is not $\mathbf Q$-Gorenstein is exactly the finite image of the exceptional locus of $p$. Thus the construction isolates the missing Cartier descent in a small morphism.

## Relative nefness

The explicit blowup formula is

$$
\begin{gathered}
K_W=\sum_i(D_i+2G_i)+2\sum_aJ_a,\\
M|_{D_i}=\mathcal O_{C_i}\boxtimes\mathcal O_{\mathbf P^1}(1),\\
M|_{G_i}=A_i+2h_i,\qquad A_i^2=-1,\qquad
M|_{J_a}=\mathcal O_{\mathbf P^2}(1).
\end{gathered}
\tag{6}
$$

In particular, $f|_{G_i}$ and $f|_{J_a}$ are finite. The divisors $D_i$ are smooth and disjoint, so $(W,D)$ is a simple normal crossing, hence divisorial log terminal, pair.

Set

$$
\Lambda=K_W+D
=2\left(\sum_iD_i+\sum_iG_i+\sum_aJ_a\right).
\tag{7}
$$

If an integral curve $\Gamma$ contracted by $f$ lies in $D_i$, then it is an elliptic fibre of $D_i\to\mathbf P^1$. Adjunction gives

$$
\Lambda|_{D_i}=K_{D_i}
\simeq\mathcal O_{C_i}\boxtimes\mathcal O_{\mathbf P^1}(-2),
\qquad \Lambda\Gamma=0.
\tag{8}
$$

If $\Gamma$ is not contained in $D$, it cannot be contained in any $G_i$ or $J_a$, by (6). Intersecting the effective Cartier divisors in (7) with $\Gamma$ gives

$$
\boxed{
\Lambda\Gamma
=2\left(\sum_iD_i\Gamma+\sum_iG_i\Gamma+\sum_aJ_a\Gamma\right)
\ge0.
}
\tag{9}
$$

Every summand in (9) is a nonnegative integer. Consequently $\Lambda$ is $f$-nef. Moreover, for such a curve,

$$
\Lambda\Gamma=0
\quad\Longleftrightarrow\quad
\Gamma\cap\left(D\cup\bigcup_iG_i\cup\bigcup_aJ_a\right)=\varnothing.
\tag{10}
$$

Nothing in this intersection calculation makes the right side automatic.

## Abundance supplies actual descent

Apply [Fujino, *Finite generation of the log canonical ring in dimension four*, Theorem 3.14, pp. 678–679](https://www.math.kyoto-u.ac.jp/~fujino/finite-final.pdf#page=8). Its relative threefold statement makes $K_W+D$ semiample over $Y$, because $(W,D)$ is log canonical and $\Lambda$ is $f$-nef.

Take the normal Stein factor of the resulting relative morphism. It gives (2), connected fibres for $h$, and a $p$-ample $\mathbf Q$-Cartier divisor $B^\dagger$ with $\Lambda\sim_{\mathbf Q}h^*B^\dagger$. Both maps in (2) are birational.

For every elliptic fibre in $D_i$, (8) has degree zero, so $h$ contracts that fibre. It follows that $h_*D=0$. Pushing forward the linear equivalence identifies $B^\dagger$ with $K_{Y^\dagger}$ up to $\mathbf Q$-linear equivalence. Thus $K_{Y^\dagger}$ is $\mathbf Q$-Cartier. The difference $\Lambda-h^*K_{Y^\dagger}$ is exceptional over $h$ and numerically trivial over $h$; the negativity lemma applied to both signs makes it zero. This gives (3) for the chosen canonical divisors. In particular, actual Cartier descent uses semiampleness, not numerical triviality alone.

The equality (3) transfers the discrepancy calculation from the log canonical pair $(W,D)$ to $(Y^\dagger,0)$. Thus $Y^\dagger$ is log canonical. It is canonical wherever the image of $D$ is absent.

## The modification is small

First, $f$ has no two-dimensional fibre. The line bundle $M$ is $\pi$-ample by the complete-base calculation. If a surface $F$ were mapped to a point by $f$, then $\pi|_F$ would have no curve fibre, because $M|_F$ is numerically trivial. Hence $\pi(F)$ would be an original prime $Q\subset X$ mapped to a point by the complete first map. This gives

$$
h^0(X,H-Q)\ge r-1>1,
\tag{11}
$$

contrary to section atomicity.

The canonical divisor of the actual first image is

$$
K_Y=2\sum_iP_i+2\sum_aQ_a,
\qquad P_i=f(G_i),\quad Q_a=f(J_a).
\tag{12}
$$

Each $\ell_i$ lies in $P_i$, because $D_i\cap G_i$ maps onto $\ell_i$. Each embedded $P_i$ spans at most $\mathbf P^4$, and each embedded $Q_a$ is a plane. If an original prime were mapped into one of these surfaces, the hyperplanes containing that surface's span would give at least $r-5>1$ sections of $H-Q$. Atomicity again forbids this. Therefore every $f$-exceptional original prime has generic image outside $\operatorname{Supp}K_Y$.

Over $Y\setminus\operatorname{Supp}K_Y$, the support of $\Lambda$ is absent. Here $\Lambda$ is trivial and $h$ contracts every $f$-fibre. Thus an $f$-exceptional original prime is already contracted by $h$ at its generic point. The same holds for each $D_i$ by (8). The remaining $\pi$-exceptional divisors $G_i,J_a$ are not $f$-exceptional.

Every $f$-exceptional divisor is consequently $h$-exceptional. If $p$ had an exceptional divisor, its strict transform on $W$ would contradict that statement. Hence $p$ is small. A small birational morphism of normal threefolds has exceptional curves over finitely many points. Its fibres have dimension at most one.

## The separated elliptic line

The map $h|_{D_i}$ factors through $D_i\to\mathbf P^1$, because it contracts each elliptic fibre. The resulting morphism $\mathbf P^1\to Y^\dagger$ is a closed immersion: its composition with $p$ is the already established closed immersion $\ell_i\hookrightarrow Y$. This proves the individual line assertion in (2).

Suppose an integral curve $\Gamma$ is contracted by $h$ and is not contained in $D$. Equation (3) gives $\Lambda\Gamma=0$, so (10) says that $\Gamma$ misses all the exceptional divisors in (6).

The morphism $h$ has connected fibres of dimension at most one. An additional component of a fibre meeting an elliptic curve in $D_i$ would therefore violate (10). Hence

$$
\boxed{
\operatorname{Supp}h^{-1}(z)
=C_i\times\{z\}
\quad(z\in\ell_i^\dagger).
}
\tag{13}
$$

The notation on the right uses $\ell_i^\dagger\simeq\mathbf P^1$. If two image lines met, their fibre would contain two disjoint elliptic curves and would require an additional connecting curve. The same argument excludes it. The lines are pairwise disjoint, and set-theoretically $h^{-1}(\ell_i^\dagger)=D_i$.

No assertion is made that the scheme-theoretic fibre in (13) is reduced.

## The entire direct image on the new model

The retained normal bundle is

$$
\mathcal O_{D_i}(-D_i)
=L_i\boxtimes\mathcal O_{\mathbf P^1}(1),
\qquad L_i=H|_{C_i},\quad\deg L_i=1.
\tag{14}
$$

For $n\ge1$, the thickening sequence

$$
0\longrightarrow\mathcal O_{D_i}(-nD_i)
\longrightarrow\mathcal O_{(n+1)D_i}
\longrightarrow\mathcal O_{nD_i}\longrightarrow0
\tag{15}
$$

and $H^1(C_i,L_i^n)=0$ give compatible isomorphisms

$$
R^1h_*\mathcal O_{nD_i}
=V_i\otimes\mathcal O_{\ell_i^\dagger}
\qquad(n\ge1).
\tag{16}
$$

By (13), the $D_i$-adic and pulled-back $\ell_i^\dagger$-adic filtrations are cofinal. [Formal functions](https://stacks.math.columbia.edu/tag/02OC) identifies the completion of $R^1h_*\mathcal O_W$ with the constant system (16). Away from the lines, $Y^\dagger$ is canonical and therefore rational. This proves (4), including at every special point of a line. The assertion about $R^2h_*$ also follows directly from the fibre-dimension bound.

The [dualizing-complex calculation](first-image-canonical-defect.md#the-point-defect-and-the-canonical-module-defect), now applied to $h$, identifies the non-Cohen–Macaulay defect with the dual of the maximal finite subsheaf of $R^1h_*\mathcal O_W$. Formula (4) has no such subsheaf. Thus $Y^\dagger$ is Cohen–Macaulay.

## The finite defect is the small contraction

Apply Leray to $f=p\circ h$. Since $h_*\mathcal O_W=\mathcal O_{Y^\dagger}$ and the fibres of $p$ have dimension at most one, it gives the exact sequence

$$
0\longrightarrow R^1p_*\mathcal O_{Y^\dagger}
\longrightarrow R^1f_*\mathcal O_W
\longrightarrow\bigoplus_iV_i\otimes\mathcal O_{\ell_i}
\longrightarrow0.
\tag{17}
$$

The first sheaf is supported at finitely many points, because $p$ is an isomorphism elsewhere. The last sheaf is pure of dimension one. Therefore the first sheaf is exactly the maximal finite subsheaf $\mathcal T_0$, proving (5).

In particular, if $s$ is the number of curves and $u=\operatorname{length}\mathcal T_0$, then

$$
\begin{gathered}
h^1(Y^\dagger,\mathcal O_{Y^\dagger})=0,\qquad
h^2(Y^\dagger,\mathcal O_{Y^\dagger})=s,\qquad
h^3(Y^\dagger,\mathcal O_{Y^\dagger})=1,\\
0\longrightarrow H^0(Y,\mathcal T_0)
\longrightarrow H^2(Y,\mathcal O_Y)
\longrightarrow H^2(Y^\dagger,\mathcal O_{Y^\dagger})
\longrightarrow0.
\end{gathered}
\tag{18}
$$

The correction $u$ is carried entirely by the small contraction.

## Exact criterion for the original image

The following conditions are equivalent:

* $Y$ is $\mathbf Q$-Gorenstein.
* The morphism $p$ is an isomorphism.
* $\Lambda$ is numerically trivial over $Y$.
* Every $f$-contracted curve outside $D$ misses $D\cup\bigcup_iG_i\cup\bigcup_aJ_a$.

For the first implication, if $K_Y$ is $\mathbf Q$-Cartier on an open set, smallness gives $K_{Y^\dagger}=p^*K_Y$ there. A $p$-ample divisor cannot have degree zero on a positive-dimensional fibre. Thus $p$ is finite and birational on that open set, and is an isomorphism by normality.

Conversely an isomorphism transfers $\mathbf Q$-Gorensteinness from $Y^\dagger$. Equation (3) proves numerical triviality when $p$ is an isomorphism. If $\Lambda$ is numerically trivial over $Y$, the semiample contraction has no remaining curve on which the descended $p$-ample divisor can be positive, so $p$ is finite and hence an isomorphism. The last equivalence is (8)–(10).

The same argument locally identifies the finite non-$\mathbf Q$-Gorenstein locus with the image of $\operatorname{Exc}(p)$. The non-Cohen–Macaulay locus is contained in it by (5); equality of these two loci is not asserted.

## Preserved section data

Put $A^\dagger=p^*A$. This divisor is nef and big, with the same section spaces as $A$:

$$
H^0(Y^\dagger,nA^\dagger)=H^0(Y,nA),\qquad
(A^\dagger)^3=A^3=d,\qquad
K_{Y^\dagger}(A^\dagger)^2=t.
\tag{19}
$$

Its first morphism still factors through the original image. If $p$ is nontrivial, $A^\dagger$ is not ample.

For sufficiently divisible $m$, the pullback equality (3) and smallness give

$$
f_*\mathcal O_W(m\Lambda)
=p_*\mathcal O_{Y^\dagger}(mK_{Y^\dagger})
=\mathcal O_Y(mK_Y).
\tag{20}
$$

Thus $Y^\dagger$ is the relative Proj of a sufficiently divisible Veronese of the reflexive canonical algebra of $Y$. The construction is intrinsic to that canonical algebra once its finite generation has been obtained from the pair $(W,D)$.

Likewise $p_*\omega_{Y^\dagger}=\omega_Y$, so the canonical-section formula and the numerical identities $\beta=7s+k$ and $t=6s+2k$ from the preceding note are preserved. Since $\Lambda$ is effective and exceptional over the smooth $X$, $h^0(W,m\Lambda)=1$. Therefore the sufficiently divisible canonical plurigenera of $Y^\dagger$ and $Y$ are one.

## Remaining obstruction

Relative abundance proves actual Cartier descent to $Y^\dagger$. Descent all the way to $Y$ still requires the absence of the positive curves detected by (9). Their existence is not proved, and their exclusion does not follow from the divisor-level atomicity argument.

The modification removes the finite defect upstairs, while (5) records it exactly downstairs. This does not bound its length, the number of exceptional curves of $p$, or the Cartier index on $Y^\dagger$. The whole result continues to require the stated complete-base resolution; it does not apply to residual base on an adjacent surface, a nonreduced core, or the trivial-character branch.
