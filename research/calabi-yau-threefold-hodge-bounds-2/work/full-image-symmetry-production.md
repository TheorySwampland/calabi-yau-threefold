# A bounded quotient from an outer point projection

Date: 2026-10-28. Status: new source-geometric field construction, with proof below, pending separate mathematical review. This completes the current batch from commit 7c2b350. It bypasses the special order-three symmetry test when a nonbirational outer projection is available. It does not produce such a projection for every source.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be an integral nef-big divisor whose complete system is free and birational. Assume its actual complete image $C\subset\mathbf P^{n-1}$ is normal. Then $X\to C$ is a birational contraction, $C$ is canonical Gorenstein with $K_C\sim0$, and $H$ is the pullback of $\mathcal O_C(1)$.

Choose $o\notin C$, project from $o$, and let $Y$ normalize the image $T$. Write

$$
C\xrightarrow{p}Y\xrightarrow{\nu}T,\qquad
A=\nu^*\mathcal O_T(1),\qquad
e=[\mathbf C(C):\mathbf C(Y)].
$$

**Theorem.** If the outer projection is nonbirational, then

$$
\boxed{2\le e\le5,\qquad
Y\text{ is canonical Gorenstein Fano},\qquad
-K_Y\equiv(e-1)A.}
\tag{1}
$$

It therefore supplies an actual rationally connected lower field of degree at most five. When $e=3$, this is an actual cubic quotient, without the special trace identities or full-image $S_3$ symmetry of the preceding note.

The canonical Gorenstein Fano volume bound gives

$$
\boxed{
H^3=eA^3
=\frac{e}{(e-1)^3}(-K_Y)^3
\le\frac{72e}{(e-1)^3}\le144.
}
\tag{2}
$$

In particular, $e=3$ gives $H^3\le27$. The source is uniformly Hodge bounded by the existing movable-volume theorem. If $H$ is very ample on smooth $X$, then $C=X$ and $Y$ is smooth as well.

Normality of the complete image is the actual hypothesis. Generation of the full section ring in degree one is not required. The theorem therefore also applies to nonstandard section rings whose projective complete image is normal.

## Input and scope

[ENTRY.md](../ENTRY.md) was reread in full. The source contraction statement is the existing [nonextracting Calabi–Yau lemma](cubic-residual-bound.md#a-nonextracting-calabiyau-model). The finite-map norm boundary and discrepancy estimate are those of [the effective norm-pair argument](cubic-residual-bound.md#the-effective-rationally-connected-norm-pair), used for degree $e$.

The commutative-algebra descent used below is [Stacks Project, Lemma 47.21.9](https://stacks.math.columbia.edu/tag/0DW6). The numerical anticanonical bound is [Prokhorov, *The degree of Fano threefolds with canonical Gorenstein singularities*, Theorem 1.5, arXiv:math/0405347v2](https://arxiv.org/abs/math/0405347). The resulting source-volume bound enters the inherited [movable-volume boundedness theorem](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md).

This is a different operation from preserving only the conic relation in [new-frame-cubic-production.md](new-frame-cubic-production.md). Its input is an actual nonbirational outer projection. The target singularities, Fano property, and degree bound are conclusions.

## The projection is finite

Take coordinates with $o=[1:0:\cdots:0]$. Projection is defined everywhere on $C$. A positive-dimensional fibre would be the entire projective line through $o$, since a positive-dimensional closed subset of that line is the line. This would put $o$ in $C$. Hence all fibres are finite, and the projective projection is finite.

Its factorization through $Y$ is finite. The line bundle $A$ is ample and generated, and

$$
\mathcal O_C(1)=p^*A.
\tag{3}
$$

The complement $\mathbf P^{n-1}\setminus\{o\}$ is the total space of $\mathcal O_{\mathbf P^{n-2}}(1)$ over the projection target. The omitted coordinate is its line-bundle fibre coordinate.

## Normality gives a monogenic flat cover

On an affine projection chart, let $R_0$ be the coordinate ring of the image, $B$ that of its inverse image in $C$, and $w$ the omitted coordinate. The actual projection gives

$$
B=R_0[w].
$$

Let $R$ be the normalization of $R_0$ in its own fraction field. Every element of $R$ is integral over $B$ and belongs to its fraction field. Normality of $B$ therefore gives $R\subset B$, so

$$
R_0[w]\subseteq R[w]\subseteq B=R_0[w],
\qquad B=R[w].
\tag{4}
$$

The element $w$ is integral. The coefficients of its monic minimal polynomial over $\operatorname{Frac}(R)$ are integral over $R$, and hence lie in normal $R$. Monic polynomial division then proves

$$
B\simeq R[w]/(w^e+a_1w^{e-1}+\cdots+a_e),
\tag{5}
$$

with free $R$-basis $1,w,\ldots,w^{e-1}$. Thus $p$ is finite flat.

On overlaps, $w$ transforms as the fibre coordinate of $A$. Uniqueness of the monic polynomial makes $a_i$ a global section of $iA$. The presentation glues to a monic hypersurface in the total space of $A$, and

$$
p_*\mathcal O_C
=\bigoplus_{i=0}^{e-1}\mathcal O_Y(-iA).
\tag{6}
$$

Normality of the actual source image is essential here. If $C$ were nonnormal, normalizing $R_0[w]$ could add generators, and (4)–(6) would not follow.

## The target is canonical Fano

Gorensteinness descends through the faithfully flat maps (5), using the cited flat-local descent result. Equivalently, the relative hypersurface has invertible relative dualizing module, and faithful flatness descends invertibility of the base canonical module. Thus $Y$ is Gorenstein.

Adjunction for the global monic hypersurface gives

$$
\omega_C\simeq
p^*(\omega_Y\otimes\mathcal O_Y((e-1)A)).
\tag{7}
$$

Since $K_C\sim0$, numerical pullback under the finite map yields

$$
K_Y+(e-1)A\equiv0.
\tag{8}
$$

Use the nowhere-zero canonical form on $C$ to form the norm boundary $\Gamma$ on $Y$. Its coefficients and discrepancy identity are

$$
\gamma_P=1-\frac1e\sum_{w\mid P}f_w\ge0,
\qquad e(K_Y+\Gamma)\sim0,
$$

$$
A_{Y,\Gamma}(v)
=\frac1e\sum_{w\mid v}f_wA_C(w)\ge\frac1e.
\tag{9}
$$

The first inequality uses $\sum r_wf_w=e$ and zero canonical-form order at actual primes of $C$. The second uses canonicality of $C$.

Hence $(Y,\Gamma)$ is klt. Since $K_Y$ is Cartier and $\Gamma$ is effective, $Y$ is klt; integral discrepancies make it canonical. Equation (8), with $e\ge2$ and $A$ ample, makes $-K_Y$ ample.

When $C$ is smooth, regularity also descends through the faithfully flat local maps (5), giving the smooth-target assertion. Smoothness is not needed for the rest of the proof.

## The degree and volume bound

For every integer $1\le j\le e-2$, the Cartier divisor $-jA$ has no global section, while

$$
-jA-K_Y\equiv(e-1-j)A
$$

is ample. Kawamata–Viehweg vanishing on klt $Y$ therefore gives

$$
\chi(Y,-jA)=0\qquad(1\le j\le e-2).
\tag{10}
$$

The Hilbert polynomial $\chi(Y,tA)$ has degree three and positive leading coefficient $A^3/6$. Its $e-2$ distinct roots in (10) force $e\le5$.

Prokhorov's canonical Gorenstein Fano bound $(-K_Y)^3\le72$, together with (3) and (8), proves (2). The composition $X\to C\to Y$ is an actual proper generically finite morphism to a rationally connected target. Independently, the bounded integral nef-big source volume directly gives the Hodge bound.

## Consequence for the symmetry search

In the free-birational, normal-complete-image sector, any nonbirational outer one-point projection already solves a bounded quotient problem. No special cubic coefficient identities are needed. A sequence with unbounded selector volume in this sector must therefore have every outer point projection birational.

This constrains the full-image $S_3$ test. Its subsystem

$$
\langle s_0+3s_1,s_2,\ldots,s_{n-1}\rangle
$$

is projection from one point. If the centre is outer and the subsystem is birational, its ratios generate $F$ and the constructed field is $K_*=F$. If the outer projection is nonbirational, the present theorem gives boundedness directly. Thus an unbounded normal-image residual source cannot be reached by forcing symmetry through an outer centre.

An inner centre, a nonnormal complete image, or a different adjoint field remains outside the theorem. Normalizing a nonnormal image only after projection does not restore the argument: extra conductor generators can destroy monogenicity.

The high-jet and adjoint-section constructions have produced actual subsystems and low-degree fields, but not a nonbirational outer one-point projection or a monogenic algebra for their higher-codimension projections. Those constructions are not substituted into this proof.

## Remaining requirement

The theorem gives an actual low-degree rationally connected quotient and a source-volume bound from concrete projection geometry, including normal-image cases without degree-one generation of the full section ring. It also identifies a further restriction on where successful full-image symmetry could occur in an unbounded residual sequence.

No nonbirational outer centre is forced for every source. The inner-centre and nonnormal-image sectors remain, together with the singularity problem for the low-degree adjoint field. No unrestricted Hodge bound is concluded.
