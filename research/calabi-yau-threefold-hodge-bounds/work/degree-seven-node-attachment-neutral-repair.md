# Neutral repair of a degree-seven node attachment

Date: 2026-10-25. Status: new conditional two-step geometric transition, pending separate mathematical review. An ordinary attachment at the node of a primitive degree-seven conic fibre admits a neutral repair if the two resulting curves have an actual projective contraction to two ordinary nodes. That common-ray exposure and the ordinary-node condition are explicit hypotheses; neither follows here from the curve diagram alone.

## Result and geometric hypothesis

Let $X$ be a smooth strict projective Calabi–Yau threefold with a carried semismall full-ring morphism $f:X\to Y$. Suppose a smooth rational divisor $E$ admits a primitive type-III contraction over $Y$, with $E^3=7$. Its unique simple reducible conic fibre is $A+B=F$. Let an ordinary floppable curve $C$ outside $E$ meet $E$ transversely once, at the node $A\cap B$.

After its ordinary flop, the transformed surface is

$$
E'=\operatorname{Bl}_{A\cap B}E,
\qquad (E')^3=6.
\tag{1}
$$

Write $A',B'$ for the strict transforms and $L$ for the new exceptional curve on the surface. Assume that on this resulting smooth projective model there is an actual primitive small contraction over $Y$ whose entire exceptional locus is $A'\sqcup B'$, and whose target $W$ has two ordinary nodes at their images.

Then the small contraction has a projective smoothing to a smooth $T$ carrying a smooth rational degree-six divisor $E_T$. That divisor admits an actual primitive normal type-III contraction over the continued full-ring model. Smoothing this second contraction gives $T_2$, with total change

$$
\boxed{
(\Delta h^{1,1},\Delta h^{2,1})=(-2,+2),
\qquad \Delta S=0,
\qquad e_{T_2}\le e_X-1.
}
\tag{2}
$$

The carried Hilbert polynomial and actual minimum above forty-eight are retained under the established nonfibred-source transport hypotheses. This is a conditional repair of the singular-fibre attachment; it is not a proof that all such attachments supply the required two-node face.

## The surface and the common numerical class

Blowing up the node of $A+B$ gives the scheme fibre

$$
F=A'+B'+2L,
\qquad
(A')^2=(B')^2=-2,
\quad L^2=-1.
\tag{3}
$$

The curves $A'$ and $B'$ are disjoint and meet $L$ at distinct points. Adjunction gives

$$
E'A'=E'B'=0,
\qquad E'L=-1.
\tag{4}
$$

Primitivity of the original degree-seven contraction gives $[A]=[B]=F/2$ in ambient numerical homology. Under the flop identification,

$$
[A']=[B']=\alpha=F/2+[C],
\qquad [L]=-[C].
\tag{5}
$$

The classes $F,[C]$ are independent: a positive proportionality contradicts their opposite intersections with $E$, and a negative proportionality contradicts an ample class. In particular $\alpha\ne0$.

Equations (3)–(5) alone do not prove that either curve is ordinary. Its normal bundle fits into

$$
0\longrightarrow\mathcal O_{\mathbf P^1}(-2)
\longrightarrow N_{A'/X'}
\longrightarrow\mathcal O_{\mathbf P^1}
\longrightarrow0,
\tag{6}
$$

and likewise for $B'$. A split extension is possible at the level of this calculation. This is why the result explicitly assumes the actual two-ODP contraction, rather than inferring it from the self-intersection numbers.

## The first smoothing preserves a surface divisor

The relation $[A']-[B']=0$ has full support. The accepted nodal smoothing criterion therefore gives a projective smoothing of $W$, with both local node parameters nonzero to first order. Its Hodge change is $(-1,+1)$.

By (4), $E'$ descends to a Cartier divisor $\bar E$ on $W$. Locally at an ordinary node, the class of a Weil divisor is detected by its degree on the small-resolution curve; degree zero is the Cartier class. The surface $\bar E$ has two $A_1$ rational double points and is smooth elsewhere: its resolution by $E'$ contracts exactly the two disjoint $(-2)$-curves.

The line bundle $\mathcal O_W(\bar E)$ extends across the smoothing because $H^2(W,\mathcal O_W)=0$. Its defining section extends as well. Indeed rationality of $E'$ and adjunction give

$$
H^1(X',\mathcal O_{X'}(E'))
=H^1(E',\omega_{E'})=0,
\tag{7}
$$

and projection formula and rational singularities identify this group with $H^1(W,\mathcal O_W(\bar E))$.

The resulting Cartier divisor $E_T$ is smooth. At each node, a Cartier $A_1$ surface section is a nondegenerate three-variable quadratic section of the ambient node. A nonzero first-order ambient smoothing parameter smooths that surface section; varying its defining section changes the critical value only at higher order. Away from the two points, openness of smoothness applies. The divisor remains connected and irreducible, and

$$
K_{E_T}^2=6,
\qquad q(E_T)=p_g(E_T)=0.
\tag{8}
$$

It is rational. For example choose an ample class on $\bar E$ with negative canonical intersection and extend it. Such a class exists because $E'$ is rational with $K_{E'}^2=6$ and has a nef ruling class $F$ with $K_{E'}F=-2$. The negative canonical intersection persists on $E_T$, so its Kodaira dimension is negative; together with $q=0$, the surface classification gives rationality.

## The vertical ambient span becomes one-dimensional

All homology in this argument has rational coefficients. Before the first smoothing, the ambient image of the vertical curve space of $E'$ is

$$
V=\langle F,[C]\rangle,
\qquad \dim V=2.
\tag{9}
$$

The conifold transition identifies $H_2(T)$ with $H_2(X')/\langle\alpha\rangle$. This is the exceptional-curve quotient in [Rossi, *Homological Type of Geometric Transitions*, proof of Theorem 4.3, p. 19](https://arxiv.org/pdf/1001.0457#page=19).

Compatibility with the surface is essential here. The maps from $E'$ and $E_T$ to the central surface $\bar E$ identify their homology away from the two local surgeries. The extra two-dimensional surface vanishing cycles lie inside the ambient node Milnor fibres, whose second homology is zero. Thus these additional surface classes map to zero in $H_2(T)$. The ambient image of $H_2(E_T)$ is exactly the image of $H_2(E')$ modulo $\alpha$.

The carried polarization is zero on the vertical classes and nonzero on a horizontal class. Hence the ambient span of the new carried-null curves inside $E_T$ is exactly

$$
V/\langle\alpha\rangle,
\qquad \dim=1.
\tag{10}
$$

The surface remains a null prime mapping to a curve: the carried full-ring map is still semismall, and its restriction has square zero and nonzero degree on a horizontal class. All its contracted curves are therefore positive multiples of one class $\gamma$, with $E_T\gamma<0$.

This ray is extremal over the continued full-ring target. Every contracted curve outside $E_T$ has nonnegative intersection with the effective Cartier divisor $E_T$. The relative cone is generated by $\gamma$ and these outside classes. In a putative decomposition of $\gamma$, collect the outside terms into $w=(1-a)\gamma$, with $a\ge0$. Intersection with an ample divisor gives $1-a\ge0$, whereas $E_Tw\ge0$ and $E_T\gamma<0$ give $1-a\le0$. Thus $w=0$, and both summands lie on the ray. This proves extremality.

The finite relative Fano-type framework supplies its projective primitive contraction. No outside curve can lie on this ray, since its $E_T$-degree would be negative. Its entire exceptional locus is therefore the smooth rational divisor $E_T$ of cube six.

## The second neutral transition and the remaining issue

The established [primitive degree-six type-III smoothing](finite-minimum-type-iii-smoothing.md) now applies. It has Hodge change $(-1,+1)$ and decreases the null-prime count. The first small smoothing has zero null-prime intersection matrix, but the existing specialization theorem still prevents an increase in that count. Combining the two steps proves (2).

The unresolved step is not the homological rank-one conclusion after the stated two-node smoothing. It is the actual common-ray exposure, preservation of the marked surface geometry during any required preliminary flops, and the ordinary-node local type. Smooth-point attachments to an already singular fibre, nonordinary contractions of the zero-degree curves, and nonnormal image centres are not covered by this conditional repair. The unconditional [attachment transversality theorem](reduced-fibre-attachment-transversality.md) supplies a separate advance without those additional hypotheses.

The subsequent [common-ray repair](degree-seven-common-ray-repair.md) removes the ordinary-node and exact two-curve support hypotheses. The two marked curves may give finite-width pagodas, and additional cDV fibres are allowed; the continued surface only needs to remain normal Du Val. What remains is an actual small extremal contraction of the marked ray on the model carrying the known degree-six surface, or a proof that preliminary flops preserve the data needed by that argument.
