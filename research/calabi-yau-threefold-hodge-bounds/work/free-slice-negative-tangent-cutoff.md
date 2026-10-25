# A free-slice cutoff for a small ample-model contraction

Date: 2026-10-25. Status: a new nef-big negative-tangent cutoff and an explicit null-curve correction, pending separate mathematical review. A free double of the original polarization suffices to remove all smooth-source negative tangent weights at most minus three when its ample-model contraction is small and the Chern ratio is below two. The proof retains the original polarization and its volume. With exceptional divisors, null curves on the slice supply a quantified extra term rather than a vanishing theorem.

## Result

Let $X$ be a smooth projective threefold with $K_X\simeq\mathcal O_X$, and let $H$ be integral nef and big. Write

$$
V=H^3,\qquad c=c_2(X)H,\qquad f:X\longrightarrow Y
\tag{1}
$$

for its full-ring ample-model contraction. Suppose $f$ is small and $qH$ is globally generated for an integer $q\ge2$. Then

$$
\boxed{
0\le c<qV
\quad\Longrightarrow\quad
H^1(X,T_X(-mH))=0\qquad(m\ge q+1).
}
\tag{2}
$$

In particular,

$$
\boxed{
f\text{ small},\quad |2H|\text{ free},\quad c<2V
\quad\Longrightarrow\quad
H^1(X,T_X(-mH))=0\quad(m\ge3).
}
\tag{3}
$$

For an actual minimum selector of volume at least $730$, the new [all-Chern section theorem](all-chern-canonical-section-normality.md#the-double-is-free) supplies the freeness in (3). Thus (3) applies to every small-contraction source in the remaining low-Chern range. Neither a minimum property nor a very ample property is assigned to $2H$.

These are smooth-source tangent groups. Vanishing in (3) does not imply vanishing of $T_R^1(-m)$ for the singular full cone over $Y$: the established source map is injective under its hypotheses, not generally surjective. The result leaves source weights minus one and minus two and does not produce a nonzero class in either.

## The component estimate on a free slice

Choose a sufficiently general smooth integral $S\in|qH|$ and put

$$
P=H|_S,\qquad P^2=qV,\qquad K_S=qP.
$$

Let $D>0$ be an effective divisor with an actual cotangent morphism

$$
\Omega_X^1\longrightarrow\mathcal O_D(D-mH)
\tag{4}
$$

surjective at the generic point of each component of the divisor scheme. Assume

$$
0<e=H^2D<V,\qquad B=D|_S,\qquad M=mP-B.
$$

Choose $S$ so that the induced map remains generically nonzero on every reduced curve component of $B$. This is the same generic restriction of the actual divisor quotient used in [ambient determinant exclusion](ambient-determinant-curve-exclusion.md#restriction-to-a-curve-component). Multiplicities in $D$ are retained when restricting and reducing to a component.

Write $B=\sum_C a_C C$. For each integral reduced component $C$, dualization gives a nonzero map $\mathcal O_C(M)\to T_X|_C$. The normal sequence for the smooth free slice is

$$
0\longrightarrow T_S|_C\longrightarrow T_X|_C
\longrightarrow\mathcal O_C(qP)\longrightarrow0.
$$

The ambient normal component, the normal component inside $S$, and the tangent component on the normalization of $C$ give, respectively, the exhaustive alternatives

$$
MC\le qPC,\qquad MC\le C^2,\qquad MC\le2-2g(C^\nu)\le2.
\tag{5}
$$

The last alternative uses the regular lift of a characteristic-zero derivation tangent to a reduced curve, as in the cited component proof.

Suppose $PC>0$. Since $P$ is integral and nef, $PC\ge1$. Hodge index for the nef-big class $P$ gives

$$
C^2\le\frac{(PC)^2}{P^2}
\le\frac{PB}{P^2}\,PC
=\frac eV\,PC<PC.
$$

Since $q\ge2$, also $2\le qPC$. Thus every alternative in (5) implies $MC\le qPC$. This does not require $P$ to be ample or $C$ to be smooth.

## The null-curve correction

Let

$$
\ell_0(B)=\sum_{PC=0}a_C
$$

be the sum of the multiplicities of the null curve components of $B$. For such a component, Hodge index gives $C^2\le0$, and (5) gives $MC\le2$. Summing all component estimates, while retaining these multiplicities, yields

$$
MB\le qPB+2\ell_0(B)=q^2e+2\ell_0(B).
$$

On the other hand, Hodge index gives $B^2\le(PB)^2/P^2=q e^2/V$. Therefore

$$
\boxed{
2\ell_0(B)\ge q e\left(m-q-\frac eV\right).
}
\tag{6}
$$

In particular, if $\ell_0(B)=0$ and $m\ge q+1$, then $e<V$ makes the right side strictly positive. Such a divisor quotient cannot exist.

For a general semismall ample-model slice, an exceptional divisor over a curve contributes fibre curves of $P$-degree zero. If it occurs in $D$, their multiplicities must be included in $\ell_0(B)$. For example, at $q=2,m=3$, equation (6) requires

$$
\ell_0(B)\ge e\left(1-\frac eV\right)>0.
$$

Thus a free double alone does not remove a mixed positive-and-null determinant. The numerical extra term is actual slice geometry; it is not eliminated by treating $P$ as ample. A determinant of degree $e=0$ is also outside the positive-degree contradiction.

## Smallness removes that correction

If $f$ is small, its exceptional image is finite. Indeed an exceptional curve moving over a curve would sweep an exceptional divisor. Since the smooth source resolves $Y$, the singular locus of $Y$ is contained in that finite image. A general divisor from the free system $|qH|$ avoids all these points on the image: each point can be avoided by a base-point-free system, and there are finitely many of them.

Consequently $S$ is disjoint from the exceptional locus of $f$. The restriction $f|_S$ is an isomorphism onto its image, so $P$ is ample and every component of $B$ has positive $P$-degree. In particular $\ell_0(B)=0$. Also every nonzero effective divisor on $X$ has positive $H^2$-degree: a divisor of degree zero would be contracted, contradicting smallness.

Suppose now that a group in (2) contains a nonzero class. The [nef-big ambient HN theorem](nef-big-negative-tangent-annihilator.md) supplies an effective nonzero $D$ and the actual quotient (4). Its scalar determinant bound is

$$
\frac{H^2D}{V}
\le\frac{m-\sqrt{m^2-4c/V}}2,
\qquad
c<(m-1)V\Longrightarrow H^2D<V.
\tag{7}
$$

Here $c<qV\le(m-1)V$ and $(m-1)\le m^2/4$, so all HN hypotheses hold. Smallness makes $e>0$. Equation (6), with $m\ge q+1$ and $\ell_0(B)=0$, is contradictory. This proves (2) and (3).

The argument uses the HN filtration for the original twist $-mH$, then slices its actual divisor quotient by $qH$. Applying a minimum-selector theorem to the larger polarization $qH$ is neither required nor valid in general.

## Scope at the low-Chern frontier

The all-Chern normal-section theorem supplies $|2H|$ free for the actual minimum selector, so the remaining hypothesis distinguishing (3) is smallness of its ample-model contraction. The conclusion holds on the given smooth source; no generic deformation or low-genus exceptional-cover assumption is needed for this cutoff.

For a divisorial contraction, equation (6) identifies the extra obstruction to this argument. The existing generic semismall theorem still gives its separately established higher-weight source cutoff, but the present slice proof does not lower that cutoff to three in the presence of null determinant components. Nor does the cutoff force a negative tangent, control the ordinary cotangent obstruction group, or establish a Hodge bound.

The subsequent [mixed HN thickening theorem](mixed-hn-numerical-pullback-thickening.md) bounds the exceptional part relative to the numerical pullback of the positive divisor: \(D\le D^{\mathrm{ceil}}+3E_{\mathrm{red}}\). Its rounded geometric coefficient error has total size at most fourteen. The numerical pullback itself remains in the null-curve term, so the theorem controls excess multiplicity without asserting the divisorial weight-three cutoff.
