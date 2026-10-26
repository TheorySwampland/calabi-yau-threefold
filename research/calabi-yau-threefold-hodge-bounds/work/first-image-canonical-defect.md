# Canonical defect of the actual first image

Date: 2026-10-27. Status: new duality and complete-base-resolution theorem, pending separate mathematical review. Point-supported non-Cohen–Macaulay defects separate from the canonical-module defect without assuming Cohen–Macaulayness. When the entire base is resolved by the specified two blowups along each smooth rank-zero elliptic curve and one blowup at each ordinary point, all curve-supported nonrationality is accounted for by the elliptic image lines. A $\mathbf Q$-Gorenstein hypothesis then removes every remaining point defect, including at special points of those lines.

## Setting

Use the actual nonfibred minimum-selector source $(X,H)$ with $H^3=V\ge730$ and $r=h^0(X,H)\ge122$. The source is smooth strict Calabi–Yau, $H$ is integral nef and big, $|H|$ has no fixed divisor and is birational, and a general member is Du Val. Let

$$
\pi:W\longrightarrow X,\qquad f:W\longrightarrow Y
$$

be a smooth resolution of the actual first map and its morphism to the normalization $Y$ of the first image $Y_0$. Put

$$
\begin{gathered}
A=\nu^*\mathcal O_{Y_0}(1),\qquad
\pi^*H=M+B,\qquad M=f^*A,\quad B\ge0,\\
d=M^3,\qquad \beta=V-d,\qquad t=K_WM^2,\qquad
\mathcal F=f_*\omega_W,\qquad
\mathcal T=R^1f_*\mathcal O_W.
\end{gathered}
\tag{1}
$$

Choose $K_W$ using the original nowhere-vanishing Calabi–Yau form. It is effective and exceptional over $X$. Its pushforward defines the effective canonical Weil divisor

$$
K_Y=f_*K_W=\sum_j a_jP_j,\qquad a_j\in\mathbf Z_{>0}.
\tag{2}
$$

The [global first-image theorem](elliptic-line-global-cohomology.md) gives $R^2f_*\mathcal O_W=0$, without a Cohen–Macaulay or $\mathbf Q$-Gorenstein hypothesis.

Let $\mathcal T_0$ be the maximal subsheaf of $\mathcal T$ supported at finitely many points, and put $\mathcal T_1=\mathcal T/\mathcal T_0$. The sheaf $\mathcal T_1$ is pure of dimension one, unless it is zero. Set $u=\operatorname{length}\mathcal T_0$.

## The point defect and the canonical-module defect

Let $\omega_Y^\bullet$ be the dualizing complex normalized by the structural morphism to $\operatorname{Spec}\mathbf C$. For a coherent Cohen–Macaulay sheaf $\mathcal G$ of pure dimension one, write

$$
\mathcal G^{\dagger}
=\mathcal H^{-1}R\mathcal Hom_Y(\mathcal G,\omega_Y^\bullet).
\tag{3}
$$

This is its one-dimensional dual. It is again Cohen–Macaulay and pure of dimension one. For a finite sheaf $\mathcal V$, write $\mathcal V^\vee$ for its zero-dimensional dual; it has the same length.

There are canonical identifications and an exact sequence

$$
\boxed{
\begin{gathered}
\mathcal H^{-2}(\omega_Y^\bullet)\simeq\mathcal T_0^\vee,\\
Y\text{ is Cohen--Macaulay}\quad\Longleftrightarrow\quad\mathcal T_0=0,\\
0\longrightarrow\mathcal F\longrightarrow\omega_Y
\longrightarrow\mathcal T_1^\dagger\longrightarrow0.
\end{gathered}
}
\tag{4}
$$

In particular, the canonical-module quotient

$$
\mathcal Q=\omega_Y/\mathcal F
\tag{5}
$$

is pure of dimension one. The point defect is absent from this quotient; it remains in the dualizing complex.

Here is the duality calculation. Normality and dimension three imply that $\omega_Y^\bullet$ has possible cohomology only in degrees $-3$ and $-2$: its degree $-3$ sheaf is $\omega_Y$, and its degree $-2$ sheaf has finite support. This is the local-duality form of the $S_2$ condition. [Local duality](https://stacks.math.columbia.edu/tag/0A81) also gives

$$
\begin{aligned}
\mathcal H^{-1}R\mathcal Hom_Y(\mathcal T,\omega_Y^\bullet)
&=\mathcal T_1^\dagger,\\
\mathcal H^0R\mathcal Hom_Y(\mathcal T,\omega_Y^\bullet)
&=\mathcal T_0^\vee.
\end{aligned}
\tag{6}
$$

All other cohomology sheaves vanish. This follows by dualizing the exact sequence $0\to\mathcal T_0\to\mathcal T\to\mathcal T_1\to0$: the finite sheaf dual is concentrated in degree zero, while the pure one-dimensional sheaf dual is concentrated in degree $-1$.

Put $\mathscr C=Rf_*\mathcal O_W$. Since $R^2f_*\mathcal O_W=0$, there is a triangle

$$
\mathcal O_Y\longrightarrow\mathscr C
\longrightarrow\mathcal T[-1]\longrightarrow\mathcal O_Y[1].
\tag{7}
$$

[Proper duality](https://stacks.math.columbia.edu/tag/0AU3) and [Grauert–Riemenschneider vanishing](https://homepages.math.uic.edu/~ein/DFEM.pdf#page=130) identify its dual middle term with $\mathcal F[3]$. Taking the cohomology sheaves of the dual triangle and using (6) proves (4). In particular, no unproved reflexive replacement of the dualizing complex by $\omega_Y[3]$ is made.

The Leray calculation from the global theorem becomes

$$
\boxed{
\begin{aligned}
h^1(Y,\mathcal O_Y)&=0,\\
h^2(Y,\mathcal O_Y)&=u+h^0(Y,\mathcal T_1),\\
h^3(Y,\mathcal O_Y)&=1+h^1(Y,\mathcal T_1).
\end{aligned}}
\tag{8}
$$

For a normal projective threefold, proper duality still identifies $H^0(\omega_Y)$ with $H^3(\mathcal O_Y)^*$, even when $Y$ is not Cohen–Macaulay. Thus the last line also computes $h^0(\omega_Y)$.

## A general degree and span criterion

The entire nonrational locus of $Y$ lies in $\operatorname{Supp}K_Y$. Indeed, on its complement the chosen canonical Weil divisor is zero and hence Cartier. On the resolution the canonical divisor there is effective and exceptional over $Y$, so the discrepancies are nonnegative. The complement consequently has canonical, and therefore rational, singularities.

Suppose that every embedded surface $P_{j,0}=\nu(P_j)$ spans a projective space of dimension at most $r-3$. Then no original prime $Q\subset X$ has first image contained in any $P_{j,0}$. If its image spans $\mathbf P^b$, the hyperplanes containing that span give

$$
h^0(X,H-Q)\ge r-b-1.
\tag{9}
$$

Section atomicity allows at most one such section, so necessarily $b\ge r-2$, contrary to the assumed span bound.

A convenient sufficient numerical condition is

$$
\boxed{t<r-3.}
\tag{10}
$$

To check this, use the nondegenerate surface degree bound in its own span:

$$
\dim\operatorname{Span}(P_{j,0})
\le\deg P_{j,0}+1
\le A^2P_j+1
\le t+1<r-2.
\tag{11}
$$

The middle inequality retains the finite degree of $P_j\to P_{j,0}$. The criterion also applies when the individual span bounds are known directly, regardless of the total $t$.

Under this span hypothesis, canonical sections extend across every original prime on $X$. A prime surviving as a prime on $Y$ causes no problem in codimension one. An original prime contracted to a curve has its generic image outside $\operatorname{Supp}K_Y$ by (9), where rational singularities make reflexive canonical forms extend to the resolution. A prime contracted to a point is already excluded by atomicity. Divisorial regularity on the smooth $X$ therefore gives compatible injections

$$
\boxed{
H^0(Y,\omega_Y(nA))\hookrightarrow H^0(X,nH)
\qquad(n\ge0).
}
\tag{12}
$$

The original volume form descends, so $h^0(\omega_Y)=1$. The established adjoint calculation gives $h^0(W,\omega_W(M))=r$, so (12) at $n=1$ is also an equality in dimension:

$$
h^0(Y,\omega_Y(A))=r,\qquad
H^0(Y,\mathcal Q(A))=0,\qquad H^1(Y,\mathcal T_1)=0.
\tag{13}
$$

For $n\ge1$, nef-big vanishing on $W$ and Grauert–Riemenschneider give $H^1(Y,\mathcal F(nA))=0$. Combining (4), (12), the Calabi–Yau Riemann–Roch formula, and the adjoint formula from the global theorem yields

$$
\boxed{
h^0(Y,\mathcal Q(nA))
\le
\frac{\beta}{6}(n^3-n)
-\frac t4(n^2-n).
}
\tag{14}
$$

In particular,

$$
\boxed{h^0(Y,\mathcal Q(2A))\le\beta-\frac t2,\qquad t\le2\beta.}
\tag{15}
$$

These estimates do not identify the primitive quartic quotient with $\mathcal Q(2A)$. They also do not bound the generic length of every nonrationality module: positive-degree layers on a line can be invisible to this twist.

## Exact hypothesis on the entire base

For the remainder impose the following concrete geometric hypothesis.

The set-theoretic complete base is a disjoint union of smooth genus-one curves $C_1,\ldots,C_s$ and $k$ points. Each point has complete base ideal equal to its maximal ideal. Along each $C_i$, the base is generically reduced and is in the rank-zero case of [the normal-jet theorem](rank-zero-base-jet-geometry.md). Perform its two prescribed blowups: first $C_i$, then the exceptional fibre over its unique rank-zero point. Blow up each of the $k$ ordinary base points once. Assume that the transformed complete system is free on the resulting smooth threefold $W$.

Equivalently, after the stated rank-zero local calculations, the remaining condition is that the actual restricted system on every adjacent exceptional $\mathbb F_1$ is free. The original base points and curves are disjoint, so there is no further base support elsewhere. This is a hypothesis on the complete base and its actual transformed sections, not merely generic equality of base ideals.

Write $D_i$ for the first exceptional strict transform, $G_i$ for the adjacent $\mathbb F_1$, and $J_a\simeq\mathbf P^2$ for the exceptional divisor of the $a$th ordinary point. Set $D=\sum_iD_i$.

The local calculation gives

$$
\begin{gathered}
D_i=C_i\times\mathbf P^1,\qquad
M|_{D_i}=\mathcal O_{C_i}\boxtimes\mathcal O_{\mathbf P^1}(1),\\
G_i\simeq\mathbb F_1,\qquad
M|_{G_i}=A_i+2h_i,\qquad A_i^2=-1,\\
M|_{J_a}=\mathcal O_{\mathbf P^2}(1),\\
B=\sum_i(D_i+2G_i)+\sum_aJ_a,\qquad
K_W=\sum_i(D_i+2G_i)+2\sum_aJ_a.
\end{gathered}
\tag{16}
$$

The sheaf $M$ is $\pi$-ample. Its restriction is ample on every fibre of $\pi$: away from the rank-zero point the nontrivial fibre is a $\mathbf P^1$ of degree one, over that point the fibre is $G_i$ with ample class $A_i+2h_i$, and over an ordinary point it is $J_a$ with $\mathcal O(1)$. Thus $W$ itself is the normalized base blowup. Atomicity excludes two-dimensional fibres of $f$, as in the global theorem.

Freeness on $G_i$ forces its image to be a surface, because $(A_i+2h_i)^2=3$. Hence each curve is automatically in the good branch: its normal character is nontrivial and its second normal jet is nonzero. Put

$$
P_i=f(G_i),\qquad Q_a=f(J_a),\qquad \ell_i=f(D_i).
$$

Their weighted degrees and the exact global intersection identities are

$$
\boxed{
A^2P_i=3,\qquad A^2Q_a=1,\qquad
\beta=7s+k,\qquad t=6s+2k.
}
\tag{17}
$$

Indeed the first curve blowup lowers the cube by three, and the following fibre blowup lowers it by four. An ordinary simple point lowers it by one. Formula (16) gives $t$ directly, since $M^2D_i=0$, $M^2G_i=3$ and $M^2J_a=1$.

The embedded image of $P_i$ has degree at most three and spans at most $\mathbf P^4$. It may be a plane covered with degree three; the weighted degree in (17) is retained. The image of $J_a$ is a plane. Since $r-2>4$, all the individual span hypotheses of the preceding section hold without (10), however many components occur.

## All curve-supported nonrationality is accounted for

In this complete-base case,

$$
K_Y=2\sum_iP_i+2\sum_aQ_a.
\tag{18}
$$

Every nonrational curve centre lies in one of these surfaces. By the span argument, no original prime of $X$ can contract to such a curve. The only $\pi$-exceptional divisors that can contract to curves under $f$ are the $D_i$: the ample restrictions in (16) make $G_i\to P_i$ and $J_a\to Q_a$ finite.

Any positive-dimensional fibre over the generic point of a curve on $Y$ spreads out to an $f$-exceptional divisor. Thus the one-dimensional support of $\mathcal T$ is exactly the union of the $\ell_i$, and its generic length on each line is one by [the generic simple-elliptic theorem](elliptic-first-image-singularity.md). This proves support exhaustion from the actual divisor list; it is not an additional assumption.

The [global restriction quotient](elliptic-line-global-cohomology.md#extending-the-line-quotient-through-every-special-point) gives

$$
\mathcal T\twoheadrightarrow
\bigoplus_iV_i\otimes\mathcal O_{\ell_i},
\qquad V_i=H^1(C_i,\mathcal O_{C_i}).
\tag{19}
$$

The quotient kills $\mathcal T_0$. Its induced map from the pure sheaf $\mathcal T_1$ has a point-supported kernel, because it is an isomorphism at every generic line point. Purity makes the kernel zero. Therefore, without assuming Cohen–Macaulayness or $\mathbf Q$-Gorensteinness,

$$
\boxed{
\begin{gathered}
\mathcal T_1\simeq\bigoplus_iV_i\otimes\mathcal O_{\ell_i},\\
\mathcal Q\simeq\bigoplus_iV_i^*\otimes\omega_{\ell_i},\\
h^2(Y,\mathcal O_Y)=s+u,\qquad
h^3(Y,\mathcal O_Y)=h^0(Y,\omega_Y)=1.
\end{gathered}
}
\tag{20}
$$

The one-dimensional factors $V_i$ have been retained to make the duality natural. Choosing their bases gives the simpler notation $\mathcal T_1=\bigoplus_i\mathcal O_{\ell_i}$ and $\mathcal Q=\bigoplus_i\omega_{\ell_i}$.

For $n\ge1$, the canonical section formula is consequently

$$
\boxed{
h^0(Y,\omega_Y(nA))
=rn+\frac d6(n^3-n)+\frac t4(n^2-n)+(n-1)s.
}
\tag{21}
$$

The point defect $u$ changes $h^2(\mathcal O_Y)$ but does not enter this canonical-module formula.

## A Cartier canonical class up to a multiple removes the point defect

Assume additionally that the actual normalization $Y$ is $\mathbf Q$-Gorenstein. The discrepancy identity is then

$$
\boxed{K_W+D=f^*K_Y.}
\tag{22}
$$

For each $D_i$ its discrepancy is $-1$, as already computed at the generic simple-elliptic centre. There are no other $f$-exceptional divisors exceptional over $X$. Every remaining $f$-exceptional prime is the strict transform of an original prime, whose generic image is outside (18) by the span argument. At that generic image $K_Y=0$, and its coefficient in $K_W$ is zero. Its discrepancy is therefore zero. Comparing all divisor coefficients proves (22).

Consider an integral curve $\Gamma$ contracted by $f$ but not contained in $D$. It cannot lie in any $G_i$ or $J_a$, because $M$ restricts amply there. Thus its intersections with every divisor in (16) are nonnegative. Equations (16) and (22) give

$$
0=(f^*K_Y)\Gamma
=2\left(\sum_iD_i+\sum_iG_i+\sum_aJ_a\right)\Gamma.
\tag{23}
$$

Every summand is zero. Consequently $\Gamma$ misses all these exceptional divisors.

Since $f$ has fibres of dimension at most one and connected fibres, (23) implies that the reduced support of the fibre over every point of $\ell_i$ is exactly its elliptic curve $C_i\times\{t\}\subset D_i$. There can be no additional curve meeting it. The lines themselves are pairwise disjoint: an intersection of two lines would give a connected fibre containing two disjoint elliptic curves, which would require an additional connecting curve forbidden by (23).

On $Y\setminus\bigcup_i\ell_i$, equation (22) is crepant, so the target has canonical and hence rational singularities. It remains to compute the whole direct image along the lines, including their special points.

The retained neighborhood gives

$$
\mathcal O_{D_i}(-D_i)=L_i\boxtimes\mathcal O_{\mathbf P^1}(1),
\qquad L_i=H|_{C_i},\qquad\deg L_i=1.
\tag{24}
$$

For every $n\ge1$, $H^1(C_i,L_i^n)=0$. Hence the thickening sequence

$$
0\longrightarrow\mathcal O_{D_i}(-nD_i)
\longrightarrow\mathcal O_{(n+1)D_i}
\longrightarrow\mathcal O_{nD_i}\longrightarrow0
\tag{25}
$$

gives compatible isomorphisms

$$
R^1f_*\mathcal O_{nD_i}
\simeq V_i\otimes\mathcal O_{\ell_i}
\qquad(n\ge1).
\tag{26}
$$

Set-theoretically $f^{-1}(\ell_i)=D_i$, so the $D_i$-adic and pulled-back $\ell_i$-adic filtrations are cofinal. The [theorem on formal functions](https://stacks.math.columbia.edu/tag/02OC) identifies the completion of $\mathcal T$ along $\ell_i$ with the constant inverse system (26). It has no point torsion. Together with rationality off the lines, this proves

$$
\boxed{
\mathcal T_0=0,\qquad
\mathcal T=\bigoplus_iV_i\otimes\mathcal O_{\ell_i},
\qquad Y\text{ is Cohen--Macaulay}.
}
\tag{27}
$$

This is a conclusion of the stated base geometry and $\mathbf Q$-Gorensteinness, rather than an invocation of the earlier conditional Cohen–Macaulay calculation.

## The exact Francia count in this branch

On the minimal resolution of a general source member $S\in|H|$, each good rank-zero point is an $A_1$ singularity, and its actual canonical fixed block is

$$
E_i+2R_i,\qquad
KE_i=1,\quad E_i^2=-1,\quad R_i^2=-2,\quad E_iR_i=1.
\tag{28}
$$

These are the only positive fixed components. Away from the complete base, Bertini applies; a general member is smooth at each ordinary simple base point, and the complete base has no other curve. Thus its full fixed divisor is the disjoint union of the blocks in (28). The [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) and [coefficient-one multiplication](elliptic-chain-quartic-multiplication.md) therefore give

$$
\boxed{
q_4(R)=s
=h^0(Y,\mathcal Q(2A)).
}
\tag{29}
$$

No Cohen–Macaulay or $\mathbf Q$-Gorenstein assumption is needed for this equality of counts in the complete-base case.

The two direct sums are indexed by the same actual ambient curves, but a choice-free isomorphism of their one-dimensional summands has not been constructed. The determinant factors show what such a comparison must preserve. Put $W_i=H^0(C_i,2L_i)$, a two-dimensional space. The free-pencil sequence gives

$$
\frac{H^0(C_i,4L_i)}{\operatorname{Sym}^2W_i}
\simeq \det(W_i)\otimes V_i,
\tag{30}
$$

whereas the $i$th direct summand $\mathcal Q_i$ in (20) gives

$$
H^0\!\left(Y,\mathcal Q_i(2A)\right)
\simeq V_i^*\otimes
H^0\!\left(\ell_i,\omega_{\ell_i}(2A)\right).
\tag{31}
$$

Both factors in (30)–(31) are lines. Equality of their dimensions does not supply the missing determinant comparison. In particular, the full nonrationality sheaf is not being identified with the primitive quartic quotient.

The accepted high-Chern nonfree bound $\beta\le5-j$, where $j=(c_2(X)H-2V)/4\ge0$, combines with (17) to give

$$
7s+k\le5-j.
\tag{32}
$$

Thus this completely resolved case contains no rank-zero elliptic base curve in that branch. In the low-Chern range, (17), (20) and (29) give exact weighted contributions but no absolute bound on $s$.

## Why trivial character can carry a larger first-image contribution

There is a useful distinction outside the complete-base hypothesis. Suppose a smooth generically reduced rank-zero component has trivial normal character. The adjacent divisor then contracts to the image line, so the two blowups cannot already resolve the complete system.

At the generic point of that line, let $g:Z'\to\operatorname{Spec}R$ be the regular transverse surface resolution. Its exceptional fibre contains the smooth elliptic curve $E$, with $E^2=-1$, and the curve $B'$ supplied by a general fibre of the adjacent exceptional surface. The intersection section maps with degree one, so this fibre is connected. On the original $\mathbb F_1$, the moving member has class $A+2h$, of arithmetic genus zero, or is a ruling fibre after removing the sole possible fixed curve $A+h$. Resolving its base does not increase geometric genus. Thus $B'$ is smooth rational and meets $E$ transversely at $p$. One has

$$
\mathcal O_E(-E-B')=
H|_E\otimes\mathcal O_E(-p)=\mathcal O_E.
\tag{33}
$$

The reduced cycle $Z_0=E+B'$ has $h^0=h^1=1$. The cycle $Z_1=2E+B'$ has an exact sequence

$$
0\longrightarrow\mathcal O_E
\longrightarrow\mathcal O_{Z_1}
\longrightarrow\mathcal O_{Z_0}\longrightarrow0.
\tag{34}
$$

Constants lift, so its connecting homomorphism is zero and $h^1(\mathcal O_{Z_1})=2$. Fibre dimension at most one makes restriction from $R^1g_*\mathcal O_{Z'}$ onto $H^1(\mathcal O_{Z_1})$ surjective. Therefore

$$
\boxed{
\operatorname{length}_R R^1g_*\mathcal O_{Z'}\ge2.
}
\tag{35}
$$

No $\mathbf Q$-Gorenstein assumption is needed. Yet the intrinsic coefficient-one Francia block still contributes exactly one primitive quartic. This gives an actual conditional mismatch between the two quantities if this branch occurs. It supplies neither an upper bound on higher-jet persistence nor an exclusion of the trivial character.

## Remaining hypothesis

The complete-base theorem requires smooth generically reduced rank-zero curves, ordinary isolated points, and actual freeness after the stated blowups. Intrinsically singular or nonreduced cores, residual base on an adjacent surface, and the bad or trivial-character branch are outside it. In the completely resolved case, all curve-supported nonrationality is controlled without an extra exhaustion assumption; the remaining Cohen–Macaulay obstruction is exactly the finite sheaf $\mathcal T_0$, removed here by $\mathbf Q$-Gorensteinness.

In the general source, the separate span criterion controls original primes over the canonical image support and the extension of canonical sections. It does not by itself classify all extracted divisors mapping to curves, identify their higher normal layers with Francia multiplication, or turn the exact low-Chern counts into an absolute Hodge bound.
