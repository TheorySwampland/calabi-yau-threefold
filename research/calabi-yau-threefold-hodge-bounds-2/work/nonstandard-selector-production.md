# Quadratic generation for a free minimum selector

Date: 2026-10-28. Starting state: `7c2b350`. Status: new reduction of the actual free nonstandard section-ring sector, pending separate mathematical review. The full ring is generated in degrees one and two, and the second multiple embeds the actual ample model projectively normally. Generation in degree one, a smaller integral movable selector, and an absolute volume bound are not established.

## Actual source hypothesis

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be an integral nef-big divisor, and write

$$
V=H^3,
\qquad c=c_2(X)H,
\qquad r=h^0(X,H)=\frac{2V+c}{12},
\qquad R=\bigoplus_{m\ge0}H^0(X,mH).
\tag{1}
$$

The structural result below requires exactly the following additional hypotheses:

* $|H|$ is free.
* Its complete morphism is birational onto its image.
* $V>r-3$.

For the intended application, $H$ is the actual minimum positive integral movable-volume selector in a nonfibred smooth flop class. One may work in the explicit sector

$$
V\ge730,\qquad 0\le c\le2V,
\qquad |H|\text{ free}.
\tag{2}
$$

The inherited [minimum-selector birationality theorem](../../calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md) supplies the second hypothesis in this sector. Also $r\le V/3$, so the third hypothesis holds. The newer high-volume Chern feedback places the unbounded residual branch inside $c<2V$; it is not necessary to impose its sharper constants for the result here.

Keep the actual full-ring contraction

$$
f:X\longrightarrow Y=\operatorname{Proj}R,
\qquad H=f^*A,
\tag{3}
$$

where $Y$ is normal and $A$ is ample Cartier and free. The inherited full-ring result makes $R$ Cohen–Macaulay Gorenstein with $a$-invariant zero. We do not replace the full ring by the degree-one image ring.

## The generation theorem

**Theorem.** Under the three structural hypotheses above,

$$
\boxed{R=\mathbf C[R_1,R_2].}
\tag{4}
$$

Consequently the only possible failure of standard generation is the actual quadratic multiplication map

$$
\mu_2:\operatorname{Sym}^2H^0(X,H)
\longrightarrow H^0(X,2H).
\tag{5}
$$

More precisely,

$$
\boxed{
R\text{ is generated in degree one}
\quad\Longleftrightarrow\quad
\mu_2\text{ is surjective}.
}
\tag{6}
$$

There are no primitive generators in degree three or above. This conclusion holds for the actual smooth source and its full section ring; it is not an assertion that every abstract Artinian algebra of the same Hilbert vector has this generation property.

### The regular canonical section

Choose a general smooth member $S\in|H|$, defined by $s\in R_1$. Bertini gives smoothness, and the vanishing below gives connectedness. Adjunction gives

$$
K_S=H|_S,
\qquad K_S^2=V,
\qquad p_g(S)=r-1,
\qquad q(S)=0.
\tag{7}
$$

Indeed, nef-big vanishing on $X$ gives $H^i(X,mH)=0$ for $m>0$ and $i>0$. Serre duality, $K_X\simeq\mathcal O_X$, and the strict Calabi–Yau vanishings handle the negative powers and $m=0$ required in

$$
0\longrightarrow\mathcal O_X((m-1)H)
\xrightarrow{\ s\ }\mathcal O_X(mH)
\longrightarrow\mathcal O_S(mK_S)
\longrightarrow0.
\tag{8}
$$

For example, $H^2(X,-H)=H^1(X,H)^*=0$ yields $q(S)=0$, and $H^1(X,-H)=0$ yields connectedness. Since $K_S$ is nef-big, $S$ is a minimal surface of general type. Its canonical system is free because it is the restriction of $|H|$.

The restrictions of the complete first system give the complete canonical system on $S$. The canonical morphism is birational: a general $S$ meets the open subset on which the complete morphism of $X$ is an isomorphism onto its image. Its image lies nondegenerately in $\mathbf P^{r-2}$ and has degree $V$. A surface of minimal degree in this space has degree $r-3$, excluded by hypothesis. The canonical morphism is also not generically two to one onto $\mathbf P^2$.

[Gallego–Purnaprajna, *On the canonical ring of covers of surfaces of minimal degree*, Corollary 2.8](https://arxiv.org/pdf/math/0111052#page=10), incorporating the Ciliberto–Green result, therefore applies: a smooth regular surface with free canonical system has canonical ring generated in degrees at most two when neither of those two exceptional image conditions occurs. Hence

$$
R(S,K_S)=\mathbf C[H^0(S,K_S),H^0(S,2K_S)].
\tag{9}
$$

### Lifting back to the full ring

For every $m\ge1$, (8) has surjective restriction on global sections. For $m=1$ this uses $H^1(X,\mathcal O_X)=0$, and for $m\ge2$ it uses nef-big vanishing. In degree zero, the connectedness of $S$ gives the same quotient statement. Thus these compatible restrictions identify graded rings:

$$
\boxed{R/(s)\simeq R(S,K_S).}
\tag{10}
$$

Lift degree-one and degree-two generators from the right side to $R$. Any homogeneous element of $R_m$ is a polynomial in these lifts modulo $sR_{m-1}$. Induction on $m$ expresses the remainder using the same lifts together with $s\in R_1$. This proves (4). Equation (6) follows immediately.

This argument also applies when $H$ contracts a divisor or curve. It takes the smooth section on $X$, where Bertini and adjunction apply, and does not require the first image or its hyperplane section to be normal.

## The exact nonstandard residue

Choose four general linear parameters $t_0,\ldots,t_3\in R_1$. Freeness on the threefold $Y$ gives a parameter system, and Cohen–Macaulayness makes it a regular sequence. The Artinian ring

$$
B=R/(t_0,t_1,t_2,t_3)
\tag{11}
$$

is Gorenstein of socle degree four, with the inherited Hilbert vector

$$
\boxed{
h_B=(1,a,b,a,1),
\qquad a=r-4,
\qquad b=V-2r+6=4a+22-\frac c2.
}
\tag{12}
$$

The theorem makes $B$ generated in degrees one and two. If $g$ denotes its number of primitive quadratic generators, then

$$
\boxed{
g=\dim\frac{B_2}{B_1^2}
=\dim\frac{R_2}{R_1^2}
=V+2r-\operatorname{rank}\mu_2.
}
\tag{13}
$$

The middle equality holds because every parameter product $t_iR_1$ already lies in $R_1^2$. The last equality uses $h^0(X,2H)=V+2r$.

Thus $g=0$ is exactly the standard Artinian sector studied in [the inverse-quartic theorem](apolar-selector-geometry.md). If $g>0$, an ordinary quartic inverse form in only $a$ variables does not represent the full algebra: degree-two generator data remain necessary. The present theorem eliminates primitive cubic data but neither bounds $g$ nor forces $g=0$.

There is a stronger module statement in the working sector (2), where $a>0$. Quadratic algebra generation gives $B_3=B_1B_2$, while the perfect Gorenstein pairing $B_1\otimes B_3\to B_4$ gives $B_4=B_1B_3$. The higher graded pieces vanish. Lifting these identities through the linear parameters proves

$$
\boxed{R_m=R_1R_{m-1}\qquad(m\ge3).}
\tag{13a}
$$

If $T=\mathbf C[R_1]$ and $q_1,\ldots,q_g\in R_2$ lift a basis of the primitive quadratic quotient, graded induction consequently gives the actual finite module identity

$$
\boxed{R=T+\sum_{j=1}^{g}Tq_j.}
\tag{13b}
$$

Thus the normalization module is generated in degree two. If the projective first image is normal, $R/T$ is supported only at the vertex and has finite length, but (13b) bounds neither that length nor $g$.

Finally, the exact dual description of the primitive quotient is

$$
\left(B_2/B_1^2\right)^*
\simeq\{q\in B_2:qB_1=0\text{ in }B_3\}.
\tag{13c}
$$

Indeed, orthogonality to $B_1^2$ under the perfect pairing on $B_2$ is equivalent to orthogonality of $qB_1$ to $B_1$ under the perfect $B_3\times B_1$ pairing. A lift of such $q$ satisfies $qR_1\subseteq\sum_i t_iR_2$. This is only a multiplication constraint in degree three; it supplies no subfield or smaller selector by itself.

There is also an exact simplification of the projective-model distinction in [the weighted projection note](weighted-normalization-projection.md#the-three-different-projective-models). In the present free birational sector, both $\mathbf C[R_1,R_2]$ and $\mathbf C[R_1,R_2,R_3]$ equal $R$. Their projective models are the actual $Y$. The degree-one image $\operatorname{Proj}\mathbf C[R_1]$ may still have a nontrivial normalization defect. None of these statements changes the degree of the finite projection supplied by four linear parameters, which remains $V$.

## The second multiple is standard

**Corollary.** The full second Veronese

$$
R^{(2)}=\bigoplus_{m\ge0}R_{2m}
\tag{14}
$$

is generated by its first graded piece $R_2$. Consequently $2A$ is very ample on $Y$ and its complete embedding is projectively normal.

**Proof.** Express an element of $R_{2m}$ as a polynomial in generators of weights one and two, using (4). In each monomial, the number of weight-one factors is even. Pair these factors and keep each weight-two factor separately. Each resulting factor lies in $R_2$, proving generation of (14) in degree one. The ring is the full section ring of $2A$, and $\operatorname{Proj}R^{(2)}=Y$. Its normality follows from normality of the full section ring. The complete standard presentation therefore gives the asserted projectively normal closed embedding. $\square$

This recovers the relevant conclusion of [Gallego–Purnaprajna, *Very ampleness and higher syzygies for algebraic surfaces and Calabi–Yau threefolds*, Part 2, Theorem 1.7 and its canonical-singularity extension](https://arxiv.org/pdf/alg-geom/9703036#page=37), directly from (4).

The corollary preserves the original minimum class $H$ in every selector estimate. It does not make $2H$ a minimum: its cube is $8V$. In general $2H$ is the pullback of the embedding of $Y$ and need not be very ample on $X$. If $H$ is ample, however, $Y=X$ and $2H$ is very ample on the actual smooth source. In particular this holds when $\rho(X)=1$.

## A direct Picard-one Hodge consequence

Assume $\rho(X)=1$. The preceding corollary makes $2H$ very ample on smooth $X$, irrespective of the primitive quadratic defect $g$.

The accepted polarized Chern inequality recorded with its exact scope in [the apolar note](apolar-selector-geometry.md#the-precise-hodge-input), from [Kanazawa, Theorem 5.3](https://arxiv.org/html/2609.17513v2#S5.SS2), can therefore be applied to $2H$. It gives

$$
e(X)+12c\ge0,
\tag{15}
$$

with strict inequality if $c>0$. Since $e(X)=2(1-h^{2,1}(X))$ in Picard rank one, integrality yields

$$
\boxed{
c>0\Longrightarrow h^{2,1}(X)\le6c;
\qquad c=0\Longrightarrow h^{2,1}(X)\le1.
}
\tag{16}
$$

Thus a uniform bound on the original $c_2(X)H$ would give a direct Hodge bound throughout this free Picard-one sector, including nonstandard rings. This application is valid for a nonminimum very ample multiple because the polarized Chern inequality does not require minimum selection. In contrast, the minimum-selector feedback and the actual-source apolar theorem cannot simply be reapplied with $2H$ as their minimum.

The existing sublinear estimate $c=O(V^{3/4})$ remains unbounded as $V$ grows, so (16) does not resolve the full sector. Nor can the Picard-one conclusion be extended to arbitrary Picard rank merely from (15), which bounds a Hodge-number difference.

## Remaining production requirement

The actual free nonstandard problem now has a single generator-degree defect: surjectivity of (5). Cubic and higher generators are absent, and the full second multiple is an ordinary projectively normal embedding. What remains is to control the quadratic defect using minimum selection, to produce a smaller actual integral movable class, or to obtain a bounded Chern pairing or direct Hodge estimate without bounding the original volume.

The reduction supplies none of those further conclusions. In particular, changing the polarization to $2H$ is not a descent step, and generation of a Veronese ring is not a substitute for standard generation of the original minimum ring. No absolute volume bound or unrestricted Hodge bound has been proved here.
