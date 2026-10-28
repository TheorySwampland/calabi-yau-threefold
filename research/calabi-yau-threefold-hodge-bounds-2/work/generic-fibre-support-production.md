# Boundedness from the canonical volume of a rational pencil

Date: 2026-10-28. Status: new boundedness criterion with complete derivation below, pending separate mathematical review. A bound for the canonical volume of the generic surface of an actual rational pencil gives birational and Hodge boundedness of its strict Calabi–Yau threefold source, with no hypothesis on the pencil's base scheme or extraction support. The argument bounds a relative pluricanonical image of the graph; it does not infer an upper bound from the volume of a pushed divisor whose section ring may grow.

## Result

Let $X$ be a smooth connected complex projective threefold satisfying

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
$$

Suppose $X$ admits a dominant rational map to a projective curve. Resolve its graph and take Stein factorization:

$$
a:W\longrightarrow X,
\qquad g:W\longrightarrow T,
\qquad g_*\mathcal O_W=\mathcal O_T,
\tag{1}
$$

where $W$ is smooth projective and $T$ is a smooth projective curve. Then $T\simeq\mathbf P^1$: Leray injects $H^1(T,\mathcal O_T)$ into $H^1(W,\mathcal O_W)=0$.

Let $Y=W_\eta$ be the smooth projective generic surface over $\mathbf C(T)$. If $Y$ is of general type, put

$$
v=\operatorname{vol}_Y(K_Y)>0,
\qquad L=K_{W/\mathbf P^1}.
$$

**Theorem.** The complete system $|5L|$ is birational and

$$
\boxed{0<\operatorname{vol}_W(L)\le6v.}
\tag{2}
$$

Its image is an integral projective threefold $Z\subset\mathbf P^N$ satisfying

$$
\boxed{\deg Z\le750v,
\qquad N\le105v+30.}
\tag{3}
$$

Consequently, for every fixed $G\ge0$, the strict Calabi–Yau threefolds admitting an actual rational pencil whose resolved generic surface has canonical volume at most $G$ form a birationally and Hodge-bounded collection. The zero-volume branch uses the previously proved nongeneral-type generic-fibre theorem; the positive-volume branch uses (3).

The theorem requires a bound for the intrinsic canonical volume of the generic surface, not for the self-intersection of its canonical divisor on an arbitrary nonminimal resolution. It makes no assumption on the degree of a separate map to a rationally connected threefold.

## Exact global-generation input

For $n\ge1$, define

$$
E_n=g_*\omega_{W/\mathbf P^1}^{\otimes n}.
\tag{4}
$$

The direct image is torsion free, hence locally free on the smooth curve. Its rank is the generic plurigenus

$$
r_n=h^0(Y,nK_Y).
\tag{5}
$$

[Popa–Schnell, *On direct images of pluricanonical bundles*, Algebra & Number Theory 8 (2014), Theorem 1.4, printed p. 2275](https://msp.org/ant/2014/8-9/ant-v8-n9-p06-p.pdf) applies to a morphism from a smooth projective variety to a projective base and an ample globally generated line bundle $A$ on that base. It makes $g_*\omega_W^{\otimes n}\otimes A^\ell$ globally generated for $\ell\ge n(\dim T+1)$.

Here $A=\mathcal O_{\mathbf P^1}(1)$ and $\ell=2n$. Projection formula identifies this sheaf with $E_n$. Therefore

$$
\boxed{E_n\text{ is globally generated for every }n\ge1.}
\tag{6}
$$

There is no semistability, reduced-fibre, smooth-fibre-over-the-whole-base, or base-change hypothesis. The source $W$ is smooth projective, precisely as required by the cited theorem. The fibres are allowed to degenerate arbitrarily.

## The splitting bound from the Calabi–Yau canonical form

Birational invariance of pluricanonical sections gives

$$
h^0(W,nK_W)=h^0(X,nK_X)=1
\qquad(n\ge1).
$$

Since $K_W=L+g^*K_{\mathbf P^1}$,

$$
\boxed{h^0(\mathbf P^1,E_n(-2n))=1.}
\tag{7}
$$

Write the splitting on $\mathbf P^1$ as

$$
E_n\simeq\bigoplus_{i=1}^{r_n}\mathcal O_{\mathbf P^1}(a_{n,i}).
$$

Global generation in (6) gives $a_{n,i}\ge0$. Equation (7) gives

$$
\sum_i\max\{a_{n,i}-2n+1,0\}=1.
$$

Thus exactly one summand has degree $2n$, and every other summand has degree between zero and $2n-1$. In particular,

$$
\boxed{0\le a_{n,i}\le2n,
\qquad h^0(W,nL)=h^0(\mathbf P^1,E_n)\le2n r_n+1.}
\tag{8}
$$

The upper bound follows by adding one to each splitting degree: the unique top summand contributes $2n+1$, and each of the remaining $r_n-1$ summands contributes at most $2n$.

This controls the total number of sections of every relative pluricanonical multiple through the generic plurigenus. It does not assert that the ranks $r_n$, or the generic canonical volume, are bounded absolutely.

## Relative canonical volume

Let $Y_0$ be a geometric minimal model of the smooth general-type surface $Y$. Then $v=K_{Y_0}^2$ is a positive integer, and $\chi=\chi(Y_0,\mathcal O_{Y_0})=\chi(Y,\mathcal O_Y)$. Plurigenera are unchanged under smooth birational modifications and field extension. For $n\ge2$, surface Riemann–Roch and nef-big vanishing give

$$
r_n=\frac{n(n-1)}2v+\chi.
\tag{9}
$$

Substitution in (8) gives

$$
h^0(W,nL)
\le v n^2(n-1)+2\chi n+1.
\tag{10}
$$

By the definition of divisor volume in dimension three,

$$
\operatorname{vol}_W(L)
=\limsup_{n\to\infty}\frac{6h^0(W,nL)}{n^3}
\le6v.
\tag{11}
$$

No nefness of $L$ is assumed in this calculation. Its bigness follows from the birational map constructed next.

## Birationality of the fifth relative canonical system

[Bombieri, *Canonical models of surfaces of general type*, Publications Mathématiques de l'IHÉS 42 (1973), Main Theorem (i), printed p. 173](https://www.numdam.org/item/PMIHES_1973__42__171_0.pdf) gives birationality of $|5K_Y|$ for every smooth projective general-type surface in characteristic zero. The statement over $\mathbf C(t)$ follows by extension to an algebraic closure and descent of birationality. No extra condition on $p_g$, $q$, or $K^2$ is imposed.

Global generation of $E_5$ implies that the restrictions of global sections of $5L$ span the complete space $H^0(Y,5K_Y)$ over $\mathbf C(t)$. Therefore the rational map of $|5L|$ is birational on the generic surface fibre.

It also recovers the base parameter. Let $\Omega_W$ be the pullback of the nowhere-zero volume form on $X$. Multiplication by $\Omega_W^5$ gives an injective subsystem

$$
\Omega_W^5\cdot g^*H^0(\mathbf P^1,\mathcal O(10))
\subseteq H^0(W,5L),
\tag{12}
$$

because $5L=5K_W+g^*\mathcal O(10)$. Ratios in the subsystem (12) generate $\mathbf C(t)$.

Consequently the function field of the image of $|5L|$ contains the base field, and after adjoining that base field its generic-fibre map is already birational. The function field of the image is therefore all of $\mathbf C(W)$. Thus $|5L|$ is birational. In particular $L$ is big, completing (2).

This argument uses the complete relative pluricanonical system. Selecting only the canonical-form subsystem (12) would recover the curve base but would not recover the generic surface.

## Degree and ambient dimension

Resolve the base ideal of $|5L|$ and write its pullback as a generated moving divisor $M$ plus an effective fixed divisor. The induced morphism is birational onto $Z$, so

$$
\deg Z=M^3\le\operatorname{vol}_W(5L)
=125\operatorname{vol}_W(L)\le750v.
\tag{13}
$$

This is monotonicity of volume before pushing any divisor back to $X$. It does not require an equality of the section rings of a trace on $X$ and a polarization on $Z$.

Equation (8) with $n=5$ gives

$$
N=h^0(W,5L)-1\le10r_5=100v+10\chi.
\tag{14}
$$

The surface Noether inequality $K_{Y_0}^2\ge2p_g(Y_0)-4$ gives

$$
\chi=1-q+p_g\le\frac v2+3.
$$

Combining this with (14) proves $N\le105v+30$, as asserted in (3).

There is also a route avoiding this last surface inequality. The image of a complete linear system is nondegenerate, and an integral nondegenerate threefold in $\mathbf P^N$ has degree at least $N-2$. Thus (13) alone gives $N\le750v+2$, which already suffices for boundedness. The sharper ambient bound is not a dependency of the main conclusion.

## Boundedness consequence

For $0<v\le G$, equations (3) place a birational model of every source in projective space of bounded dimension and with bounded degree. These integral projective images belong to a finite-type Hilbert or Chow bounding family. Hence the sources form a birationally bounded collection.

The accepted [bounded smooth representative theorem](../../calabi-yau-threefold-hodge-bounds/work/bounded-birational-cy-model.md) then supplies bounded smooth Calabi–Yau flop representatives, and therefore uniform Hodge numbers. Equivalently one can use the accepted [birational low-degree Hodge injection](../../calabi-yau-threefold-hodge-bounds/work/birational-calabi-yau-low-degree-hodge-injection.md) after resolving a stratified bounding family. No claim is made that the prescribed graphs $W$ themselves have bounded topology.

If $v=0$, the generic surface has Kodaira dimension zero or one: the restricted pullback volume form gives a nonzero canonical section, excluding negative Kodaira dimension. The [exact graph field theorem](horizontal-surface-production.md) gives

$$
\kappa\bigl(X,a_*g^*\mathcal O(1)\bigr)=1+\kappa(Y)\le2,
$$

and produces a genuine fibration on a smooth Calabi–Yau flop model. The supplied [fibred boundedness theorem](https://arxiv.org/html/2507.00973v1) handles this zero-volume branch. This proves the stated criterion for every fixed $G\ge0$.

One may therefore use the minimum generic canonical volume

$$
\nu_{\rm surf}(X)
=\min\{\operatorname{vol}(K_Y):
Y\text{ is the resolved connected generic surface of a rational pencil on }X\}.
\tag{15}
$$

The set is nonempty, and its values are nonnegative integers, so the minimum exists. The result proves that a uniform bound for (15) is sufficient for the original Hodge target. For collections of strict Calabi–Yau threefolds it is also equivalent to birational boundedness: the converse follows by choosing a bounded very ample polarization on bounded smooth flop representatives, whose general pencil members have bounded canonical square by adjunction.

This is an equivalence with birational boundedness, not a claimed equivalence with the weaker Hodge-bound proposition.

## What the selector does and does not supply

For an actual minimum nef-big movable selector $H$ in the inherited high-volume range, the all-Chern canonical-section theorem makes the general surface of an $H$-pencil normal Du Val with canonical volume $H^3$. Thus this particular pencil supplies

$$
\nu_{\rm surf}(X)\le H^3,
$$

but no independent upper bound for (15). Applying (3) to that same pencil would return a degree bound proportional to the unknown selector volume.

The new [selector-pencil Hilbert theorem](selector-pencil-support.md) makes the obstruction more precise. Section atomicity forces every degree-one pencil to have movable trace $H$, and all of their scheme-theoretic base curves form a whole smooth connected Hilbert component isomorphic to $\operatorname{Gr}(2,H^0(X,H))$. Their arithmetic genus is $H^3+1$. Deforming these embedded base curves on the fixed source therefore does not escape that selector pencil family or produce a smaller trace.

The present theorem provides a bounded alternative for a **different** rational pencil whose intrinsic generic canonical volume is small, even if its base extraction and the volume of its naive trace are uncontrolled. It eliminates the need to compare that trace volume directly with a smaller projective image.

What remains is a production mechanism for such a pencil, or a proof that the alternative of large canonical volume on every rational pencil yields a smaller integral movable selector. A bounded degree for a separate generically finite map does not by itself bound the canonical volume of the induced generic surface: its ramification and extraction still enter the surface canonical divisor. No absolute bound for (15), no automatic nongeneral-type support, and no unrestricted Hodge bound are proved here.
