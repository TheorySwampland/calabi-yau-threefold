# Lifting a finite-base cusp tangent direction

Date: 2026-10-23. Status: exact cotangent-complex comparison, pending separate mathematical review. A nonempty finite base produces a graded cusp quotient of the section ring. Its constant sextic deformation is a tangent class of that quotient, not automatically a tangent class of the full cone. A regular linear slice already has an explicit lifting obstruction in weight minus seven. Three slices can involve higher cotangent cohomology in weights minus eight and minus nine as well.

## The cusp quotient

Let $R=\bigoplus_{n\ge0}H^0(Y,nA)$ satisfy the hypotheses of [birational finite-base quadratic freeness](birational-finite-base-quadratic-freeness.md#result), and suppose its complete degree-one base scheme $B$ is nonempty. Choose a closed point $p\in B$ and a trivialization of $A_p$. Evaluation gives a graded homomorphism

$$
R\longrightarrow\mathbf C[t],\qquad \deg t=1.
$$

Its degree-one image is zero. The established restriction surjectivity in degrees two and three supplies nonzero multiples of $t^2$ and $t^3$. Since $R$ is generated in degrees at most three, its image is exactly

$$
D_p=\mathbf C[t^2,t^3]
\simeq\mathbf C[y,z]/(z^2-y^3),
\qquad \deg y=2,\quad\deg z=3.
\tag{1}
$$

This uses only the reduced point $p$; it does not identify the entire possibly nonreduced base algebra with a cusp. The cusp is the closure of the corresponding multiplicative-group orbit in the affine cone, and its singularity is at the cone vertex.

The hypersurface presentation gives

$$
T_{D_p}^1\simeq
\bigl(D_p/(y^2,z)\bigr)(6).
\tag{2}
$$

Consequently

$$
T_{D_p}^1(-6)\simeq\mathbf C,
\qquad T_{D_p}^1(-5)=0,
\qquad T_{D_p}^1(-4)\simeq\mathbf C.
\tag{3}
$$

The first class replaces $z^2-y^3$ by $z^2-y^3-\varepsilon$. It is not yet a compatible homomorphism from the full relation module of $R$ to $R$. Moreover, deforming a quotient algebra requires deforming its quotient map or ideal; a quotient $R\twoheadrightarrow D_p$ by itself does not give an unrestricted tangent map $T_R^1\to T_{D_p}^1$.

## One regular linear slice

For any connected nonnegatively graded finitely generated complex algebra $R$, write

$$
T_R^i(j)=\operatorname{Ext}_R^i(\mathbb L_{R/\mathbf C},R)_j.
$$

Let $s\in R_1$ be a nonzerodivisor and put $S=R/(s)$. For every $q\ge2$, there is a natural exact sequence

$$
\begin{aligned}
T_R^1(-q-1)&\xrightarrow{\ s\ }T_R^1(-q)
\longrightarrow T_S^1(-q)\\
&\longrightarrow T_R^2(-q-1)
\xrightarrow{\ s\ }T_R^2(-q).
\end{aligned}
\tag{4}
$$

To prove this, use the [cotangent transitivity triangle](https://stacks.math.columbia.edu/tag/08QR) and the [regular-quotient identification](https://stacks.math.columbia.edu/tag/08SH)

$$
\mathbb L_R\otimes_R^{\mathbf L}S
\longrightarrow\mathbb L_S
\longrightarrow S(-1)[1].
\tag{5}
$$

After applying $\mathbf R\operatorname{Hom}_S(-,S)$, the only positive relative Ext group is $S(1)$ in degree one. Its weight $-q$ component is $S_{1-q}=0$. Hence

$$
T_S^1(-q)
\simeq\operatorname{Ext}_R^1(\mathbb L_R,S)_{-q}.
\tag{6}
$$

Now apply $\mathbf R\operatorname{Hom}_R(\mathbb L_R,-)$ to $0\to R(-1)\xrightarrow{s}R\to S\to0$ and take weight $-q$. This gives (4).

In the finite-base branch, the [sharper cone cutoff](finite-base-cone-high-weight-koszul-cancellation.md#result) gives $T_R^1(-7)=0$. Thus (4) specializes to

$$
\boxed{
0\longrightarrow T_R^1(-6)
\longrightarrow T_S^1(-6)
\longrightarrow
\ker\!\left[s:T_R^2(-7)\longrightarrow T_R^2(-6)\right]
\longrightarrow0.
}
\tag{7}
$$

Even a genuine weight-minus-six tangent class of a regular slice lifts only when its image in the last term vanishes. The cutoff $T_R^2(-m)=0$ for $m\ge10$ does not remove that term. In contrast, once a nonzero class in $T_R^1(-6)$ exists, its actual deformation obstructions have weights $-12,-18,\ldots$ and vanish. Lifting a class from a slice and integrating an existing full-cone class are different steps.

## Three regular linear slices

Let $s_1,s_2,s_3\in R_1$ be a regular sequence and set $S=R/(s_1,s_2,s_3)$. The same relative-cotangent argument identifies $T_S^1(-q)$ with $\operatorname{Ext}_R^1(\mathbb L_R,S)_{-q}$ for $q\ge2$.

Let $K$ be the Koszul resolution of $S$ over $R$, with $K^{-p}=R(-p)^{\oplus\binom3p}$. Since $K$ is a bounded complex of finite free modules,

$$
\mathbf R\operatorname{Hom}_R(\mathbb L_R,S)
\simeq
\mathbf R\operatorname{Hom}_R(\mathbb L_R,R)
\otimes_R^{\mathbf L}K.
\tag{8}
$$

The finite-column spectral sequence is

$$
E_1^{-p,j}
=T_R^j(-q-p)^{\oplus\binom3p}
\ \Longrightarrow\
\operatorname{Ext}_R^{j-p}(\mathbb L_R,S)_{-q},
\qquad 0\le p\le3.
\tag{9}
$$

For $q=6$, the terms of total degree one are

$$
T_R^1(-6),\qquad
T_R^2(-7)^{\oplus3},\qquad
T_R^3(-8)^{\oplus3},\qquad
T_R^4(-9).
\tag{10}
$$

The filtration on $T_S^1(-6)$ can therefore have additional pieces which are subquotients of the last three groups. In particular, their simultaneous vanishing would make $T_R^1(-6)\to T_S^1(-6)$ surjective. The weights minus seven, minus eight and minus nine are not three pieces of $T_R^2$: the higher groups in (10) must be retained. The known cutoff for $T_R^2$ alone does not control this comparison.

Nor does the generic spectral sequence alone imply injection after several cuts: incoming differentials can in principle reach its $T_R^1(-6)$ edge from terms involving $T_R^2(-8)$ and $T_R^3(-9)$. In the actual bounded presentation, however, there is a separate injection argument. Present $R=P/I$ with variable weights at most three and relation weights at most six. A weight-minus-six tangent homomorphism takes only sextic relations to constants. Quotienting its deformation by fixed lifts of any homogeneous regular parameter sequence is flat. If the quotient tangent class were zero, its presentation homomorphism would come from a weight-minus-six ambient derivation; every such derivation is zero, since all variable weights are at most three and the quotient is nonnegatively graded. The original sextic constants are unchanged by the quotient, so they must all have been zero. Thus the presentation can prove injection into the parameter reduction even though it supplies no surjectivity in the reverse direction.

## The remaining requirement

The cusp quotient (1) and the cubic-generator defect locate a possible local source for a degree-six direction. They do not supply the homomorphism $I/I^2\to R$ required for a full-cone deformation. The regular-slice calculation identifies a concrete obstruction to such a lift even before any further quotient to the base point is taken. No nonzero class in $T_R^1(-5)$ or $T_R^1(-6)$ is forced by this comparison, and no counterexample to that possible geometric forcing statement is asserted here.
