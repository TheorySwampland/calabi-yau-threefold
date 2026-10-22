# A genus bound for disjoint curve blowup over a normal base

Date: 2026-10-22. Status: a new deduction with a complete intersection and base-geometry argument below, pending independent review. The arbitrary-normal-base gap in [the iterated-blowup theorem](iterated-blowup-covering-genus-bound.md) is removed for any finite collection of disjoint smooth curve centres, followed by arbitrary point blowups. The new ingredients are automatic equidimensionality, descent of every vertical initial curve blowup, and a Picard-number-two base argument using two different ruling pencils. A global fibration is still required.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, primitive ample numerical generator $L$, and $d=L^3$. Let

\[
 p:Y\longrightarrow X
\]

first blow up finitely many pairwise disjoint smooth connected curves, and then perform an arbitrary finite sequence of ordinary point blowups, including infinitely near points. Suppose that

\[
 q:Y\longrightarrow T
\tag{1}
\]

is a global surjective morphism with connected fibres onto a normal projective surface. Let its general smooth fibre have genus $g$ and image degree $e=p^*L\cdot F$.

For every fixed $G\geq2$, the targets with $g\leq G$ have uniformly bounded $e$, $d$, and Hodge sum. More precisely, there exists a constant $V(G)$ depending only on $G$ such that, with

\[
 M(G)=\max\{(G-1)^3,\ 2(G-1)^2V(G)\},
\]

one has

\[
 \boxed{e\leq M(G),\qquad d\leq27M(G)^3.}
\tag{2}
\]

The bound is independent of the number, genera and degrees of the disjoint curve centres, of the number of point blowups, and of their infinitely near depth. No simple-connectedness assumption is added. The strict Calabi–Yau condition supplies $H^1(X,\mathcal O_X)=0$ where the rationality of the base is used.

The constant $V(G)$ is obtained from boundedness of log surfaces; this note does not give its numerical value. Successive curve centres which intersect or lie infinitely near earlier curve centres, and extension of an open curve family to a global morphism (1), remain outside the theorem.

## Reduction to the disjoint curve blowup

The terminal point-descent argument in the preceding note applies without a restriction on the normal base. If it leaves a horizontal point exceptional $\mathbf P^2$, the established norm argument gives $e\leq(g-1)^3$. Otherwise every point blowup descends and the general fibre is unchanged.

It therefore suffices to assume

\[
 Y=\operatorname{Bl}_{B_1\sqcup\cdots\sqcup B_m}X,
\tag{3}
\]

where the curves $B_i$ are smooth, connected and pairwise disjoint. Let $E_i$ be the exceptional divisor, $H=p^*L$, $\ell_i=L\cdot B_i>0$, and $h_i=g(B_i)$. Each $E_i$ is a smooth ruled surface over $B_i$, with Picard number two, and the $E_i$ are disjoint.

For an ample Cartier divisor $A$ on $T$, set $s=A^2$ and write

\[
 D=q^*A\equiv aH-\sum_i b_iE_i,
 \qquad a\in\mathbf Z_{>0},\quad b_i\in\mathbf Z_{\geq0}.
\tag{4}
\]

The positivity and integrality of these coefficients, and the following intersection identities, are established in the disjoint-centre calculation of the preceding note:

\[
 \begin{gathered}
 H^2E_i=0,\quad HE_i^2=-\ell_i,\quad
 E_i^3=-n_i,\quad n_i=2h_i-2,\\
 D^2\equiv sF,\quad D^3=0,\quad
 r_i:=E_i\cdot F\in\mathbf Z_{\geq0},\\
 sr_i=2ab_i\ell_i-b_i^2n_i,
 \qquad ae=\sum_i b_ir_i,
 \qquad \sum_i r_i=2g-2.
 \end{gathered}
\tag{5}
\]

All mixed products of distinct curve exceptional classes vanish. Since $a,e>0$, there is at least one $i$ with $r_i>0$, so $g\geq2$. These indices are exactly the horizontal exceptional divisors, which dominate $T$.

## Equidimensionality with any number of centres

No exceptional divisor $E_i$ can map to a point under $q$. Otherwise $D|_{E_i}$ would be numerically trivial. The identity $DE_iH=b_i\ell_i$ would first give $b_i=0$, while $DE_i^2=-a\ell_i+b_in_i$ would then be nonzero, a contradiction.

Suppose instead that a nonexceptional prime divisor $W$ is contained in a fibre over a point. Its image in $X$ is a prime divisor, and its strict-transform class is

\[
 W\equiv vH-\sum_i w_iE_i,
 \qquad v>0,\quad w_i\geq0,
\tag{6}
\]

where $w_i$ is the multiplicity of the image divisor along $B_i$. Since $D|_W$ is numerically trivial,

\[
 0=DWE_i
 =\ell_i(aw_i+vb_i)-n_ib_iw_i.
\tag{7}
\]

Combining this with (5) gives

\[
 \boxed{sr_iw_i=b_i\ell_i(aw_i-vb_i).}
\tag{8}
\]

For every horizontal index, $r_i>0$ implies $b_i>0$. Equation (7) then rules out $w_i=0$, and (8) forces

\[
 \frac{b_i}{a}<\frac{w_i}{v}.
\tag{9}
\]

But $D\cdot F=0$ and $W\cdot F=0$ say respectively

\[
 ae=\sum_i b_ir_i,\qquad ve=\sum_iw_ir_i.
\]

Summing the strict inequalities (9) against the positive horizontal $r_i$ gives $e<e$. Thus no such $W$ exists. All fibres of $q$ have dimension one.

The vertical exceptional divisors may still map onto curves. Neither their number nor their multiplicities were bounded or discarded in this argument.

## Descent of the vertical curve blowup

There is a stronger consequence for a vertical prime divisor $E$. For any ample Cartier $A$ on $T$,

\[
 (q^*A)E^2\leq0.
\tag{10}
\]

To prove this, replace $A$ by a sufficiently large multiple and take a general smooth curve $C$ in its linear system, avoiding the singular points of $T$. Bertini gives a smooth surface $S=q^{-1}(C)$. If $q(E)$ is a point, choose $C$ to avoid it. Otherwise $E|_S$ is supported on fibres of the surface fibration $S\to C$, so it is orthogonal to the nef square-zero general fibre class. The Hodge index theorem gives $(E|_S)^2\leq0$, proving (10). This argument makes no smoothness or reducedness assumption on the special fibres.

Apply this to an initial exceptional divisor $E_i$ with $r_i=0$. If $b_i>0$, (5) gives $b_in_i=2a\ell_i$, and hence

\[
 DE_i^2=-a\ell_i+b_in_i=a\ell_i>0,
\]

contrary to (10). Therefore every vertical $E_i$ has $b_i=0$. The degree of $q^*A$ on every ruling fibre of $E_i\to B_i$ is zero, so $q$ is constant on those ruling fibres. The same reduced-graph descent argument used for point blowups gives a global factorization through the blowdown of $E_i$.

Because the initial curve centres are disjoint, these blowdowns can be performed independently. The general fibre is unchanged. After removing them, every remaining curve exceptional divisor is horizontal, and

\[
 \boxed{\#\{\text{remaining curve centres}\}
 \leq\sum_i r_i=2g-2.}
\tag{11}
\]

Thus the possible vertical ruled surface transverse to its original ruling does not occur for an initial disjoint curve centre in this global setting. The following base argument works either before or after this descent.

## The base has Picard number at most two

Choose any horizontal $E_i$. Its map

\[
 f_i=q|_{E_i}:E_i\longrightarrow T
\]

is proper, surjective and generically finite, of degree $r_i$. Pullback on numerical Cartier divisor classes is injective: test a target divisor against a curve downstairs using any inverse-image curve that dominates it. Since $\rho(E_i)=2$,

\[
 \boxed{\rho(T)\leq2.}
\tag{12}
\]

If $\rho(T)=2$, this pullback is an isomorphism of real numerical divisor spaces. A curve contracted by $f_i$ would then have zero intersection with every numerical divisor class on $E_i$, including an ample class. Consequently every horizontal $f_i$ is finite in this case.

## Two ruling pencils in Picard number two

Assume $\rho(T)=2$. For each horizontal $E_i$, let $P_i$ denote a ruling fibre of the projective bundle $E_i\to B_i$, and form the Cartier line bundle

\[
 A_i=\operatorname{Norm}_{f_i}\mathcal O_{E_i}(P_i).
\tag{13}
\]

The degree-$r_i$ norm exists because $f_i$ is finite and $T$ is normal; see [Stacks, Lemmas 31.18.7 and 31.18.2](https://stacks.math.columbia.edu/tag/0BCX). The divisor of a normed rational section is the pushforward of its divisor, so $c_1(A_i)=(f_i)_*[P_i]$. The projection formula gives $(f_i)_*f_i^*=r_i$ on numerical divisor classes. Because $f_i^*$ is an isomorphism in Picard number two, it follows that

\[
 f_i^*A_i\equiv r_iP_i.
\tag{14}
\]

In particular $A_i$ is nonzero and nef, and $A_i^2=0$. It is also semiample. Indeed, $\mathcal O_{E_i}(P_i)$ is pulled back from a positive-degree line bundle on the base curve $B_i$, so a fixed positive power is globally generated. At any point of $T$, choose a section of this power nonvanishing at all points of its finite inverse image. Its norm is a section of the corresponding power of $A_i$ nonvanishing at that point. This proves global generation of that power of $A_i$.

The ruling pencils $A_i$ cannot all lie on the same numerical ray. If they did, fix one of them, $A_0$, and write

\[
 q^*A_0\equiv a_0H-\sum_j b_{0j}E_j.
\]

Its restriction to each horizontal ruling curve has degree zero by (14), so $b_{0j}=0$ for every horizontal index. The identity $q^*A_0\cdot F=0$ would therefore give $a_0e=0$.

Here $a_0>0$: a sufficiently large basepoint-free power of $A_0$ has an effective member whose pullback contains no exceptional divisor, by choosing the member to contain none of the finitely many images $q(E_j)$ of dimension at most one. The pushforward to the rank-one $X$ is then a nonzero effective divisor. This contradicts $a_0e=0$.

Hence there are two linearly independent nef semiample classes $A_1,A_2$ of square zero. Each gives, after Stein factorization, a morphism

\[
 \varphi_i:T\longrightarrow C_i
\]

with connected fibres onto a smooth curve. The equidimensionality result allows the accepted local-quotient theorem to be applied to $q$; thus $T$ has rational singularities, and connected fibres give $H^1(T,\mathcal O_T)\hookrightarrow H^1(Y,\mathcal O_Y)=0$. Therefore $C_i\simeq\mathbf P^1$.

For the horizontal exceptional divisor which supplied $A_i$, (14) shows that $\varphi_i\circ f_i$ is constant on each ruling fibre. Since $f_i$ is finite, those ruling fibres map onto fibres of $\varphi_i$. Thus the general fibre $C'_i$ of $\varphi_i$ is a smooth rational curve. It avoids the finitely many singular points of $T$, and adjunction gives

\[
 K_T\cdot C'_i=-2.
\tag{15}
\]

The product $(\varphi_1,\varphi_2):T\to\mathbf P^1\times\mathbf P^1$ is finite: a contracted curve would have zero intersection with both $A_1$ and $A_2$, which span $N^1(T)$. Since $A_i$ is a positive multiple of the corresponding fibre class, (15) implies $-K_T\cdot A_i>0$ for both $i$. Writing $-K_T$ in the basis $A_1,A_2$, with $A_1A_2>0$, gives positive coefficients. A positive combination of the two fibre classes is ample by the finite product map. Therefore

\[
 \boxed{\rho(T)=2\quad\Longrightarrow\quad -K_T\text{ is ample}.}
\tag{16}
\]

The ruling pencils supplied by different horizontal exceptional divisors are essential. One arbitrary ruling pencil alone would not exclude a Hirzebruch-type base with an uncontrolled invariant.

## Uniform boundedness of the base

The [local quotient and genus lemma](iterated-blowup-covering-genus-bound.md#the-genus-bounds-the-local-quotient-group) applies now that equidimensionality has been proved. Its hypotheses are a smooth total threefold, a normal surface base, connected genus-$g$ general fibres and a global proper morphism. It gives quotient singularities and

\[
 |G_t|\mid(g-1)
\]

for every local quotient group. Hence for $g\leq G$ the bases are uniformly $\epsilon$-log terminal with the fixed choice $\epsilon=1/[2(G-1)]$.

If $\rho(T)=2$, (16) and [Alexeev, Theorem 6.9](https://arxiv.org/pdf/alg-geom/9402007) give boundedness directly. If $\rho(T)=1$, the [normal-base boundedness argument](iterated-blowup-covering-genus-bound.md#boundedness-of-the-normal-base) applies unchanged: a horizontal ruled surface makes a resolution of $T$ uniruled, its irregularity is zero, and hence that resolution is rational. The quotient-resolution tree calculation gives $e_{\mathrm{top}}(T)=3$. For $-K_T$ nef, use Alexeev's Theorem 6.9; its Du Val numerically trivial exception cannot have rational resolution. For $K_T$ ample, orbifold Bogomolov–Miyaoka–Yau gives $K_T^2\leq9$, and Alexeev's Theorem 7.7 applies with this fixed square bound and zero boundary.

Thus both possible Picard numbers give a bounded family of bases. In particular there is a constant $V(G)$ such that every base in the disjoint-curve case admits an ample Cartier divisor $A$ with $A^2\leq V(G)$.

For this choice of $A$, (5) gives, whenever $r_i>0$,

\[
 sr_i=2b_i\bigl(a\ell_i-b_i(h_i-1)\bigr)
 \quad\Longrightarrow\quad b_i\leq\frac{s r_i}{2}.
\]

The parenthesis is a positive integer; indices with $r_i=0$ make no contribution to $ae=\sum b_ir_i$. Therefore

\[
 e\leq\frac{s}{2}\sum_i r_i^2
 \leq\frac{s}{2}\left(\sum_i r_i\right)^2
 \leq2(G-1)^2V(G).
\tag{17}
\]

Together with the already handled horizontal-point alternative and $d\leq27e^3$, this proves (2).

For genus two, the local quotient groups are trivial. The base after the curve reduction is therefore smooth and rational. In Picard number one it is $\mathbf P^2$. In Picard number two it is a smooth del Pezzo surface with two distinct nef square-zero ruling rays, hence $\mathbf P^1\times\mathbf P^1$; the other smooth rational Picard-number-two del Pezzo surface, $\mathbb F_1$, has only one such ray. Thus $V(2)\leq2$, using $\mathcal O_{\mathbf P^2}(1)$ or $\mathcal O_{\mathbf P^1\times\mathbf P^1}(1,1)$, and

\[
 \boxed{g=2\quad\Longrightarrow\quad e\leq4,\qquad d\leq1728}
\tag{18}
\]

throughout the disjoint-curve-then-point class. The retained horizontal-point alternative already has $e\leq1$ in this genus.

## An exact identity for successive curve centres

For a general sequence of smooth curve and point blowups, there is a useful way to record the remaining obstruction without listing every mixed intersection. Let $D_n=q^*A$ on the final model, let $D_i$ be its pushdown to the $i$th model, and write

\[
 D_i=\pi_i^*D_{i-1}-b_iE_i.
\]

The coefficients $b_i$ are nonnegative: after taking a basepoint-free multiple upstairs, they are the multiplicities along the successive centres of its movable pushdown system. Nefness of the pushdown through a curve blowup is not asserted.

For a curve centre $C_i$ of genus $h_i$, define

\[
 \delta_i=D_{i-1}\cdot C_i-b_i(h_i-1).
\]

The curve-blowup formulas and $\deg N_{C_i/Y_{i-1}}=2h_i-2-K_{Y_{i-1}}\cdot C_i$ give

\[
 K_{Y_i}D_i^2-K_{Y_{i-1}}D_{i-1}^2=2b_i\delta_i.
\]

A point blowup instead contributes $2b_i^2$. The terms involving $K_{Y_{i-1}}\cdot C_i$ cancel exactly. Since $K_X\sim0$, summing yields

\[
 \boxed{A^2(g-1)=
 \sum_{i\ \mathrm{curve}}b_i\delta_i
 +\sum_{i\ \mathrm{point}}b_i^2.}
\tag{19}
\]

For the total exceptional class $E_i^*$, put $r_i=E_i^*\cdot F\geq0$ and let $\lambda_i=1$ for a curve centre and $\lambda_i=2$ for a point centre. The canonical and pullback identities remain

\[
 \sum_i\lambda_ir_i=2g-2,\qquad ae=\sum_i b_ir_i.
\tag{20}
\]

If every $\delta_i\geq0$ and every curve index contributing to the second sum in (20) has $\delta_i\geq1$, then (19) bounds its coefficient by $A^2(g-1)$. Point coefficients are at most $\sqrt{A^2(g-1)}$. Equations (19)–(20) consequently give

\[
 e\leq2A^2(g-1)^2.
\tag{21}
\]

This is a conditional extension of the degree calculation, not an unconditional bound for successive centres. What is missing is control of negative $\delta_i$, or of a horizontal total curve exceptional class with $\delta_i=0$, together with a bounded base polarization in that more general setting. Movability alone has not supplied these properties.

## Remaining restriction

The arbitrary-normal-base and multiple-disjoint-centre obstruction is removed in the global-fibration setting. The proof uses the actual ruled exceptional surfaces and the absence of mixed products between distinct curve centres. It does not apply those calculations to later intersecting or infinitely near curve centres. It also supplies no theorem extending an arbitrary open bounded-genus covering family to the required global morphism. These remain separate obstacles to an unrestricted genus-to-volume or Hodge bound.

## Follow-up

The [successive-centre follow-up](successive-curve-genus-reduction.md) bounds several two-transverse-centre configurations and provides a degree-zero-normal-bundle descent after a base contraction under explicit equidimensionality and smoothness assumptions. It preserves genus and covering degree. The general unequal-multiplicity or negative-normal-degree successive case is not closed.
