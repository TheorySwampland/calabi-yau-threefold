# Negative tangent determinant exclusion

Date: 2026-10-23. Status: new deduction from the actual extension morphism and the component argument of Naie–Reider, pending separate mathematical review. This closes the entire rank-two maximal-destabilizer alternative of [chern-poor-determinant-restriction.md](chern-poor-determinant-restriction.md) at twists at least three, including both lifting and nonlifting determinants. It leaves the sectionless cotangent-line alternative and does not assert a Hodge bound.

## Result

Let $S$ be a smooth projective surface with ample canonical divisor $K$, and put

$$
V=K^2,\qquad c=c_2(S)-V.
$$

For an integer $m\ge2$, assume $c<(m-1)V$ and take a nonzero class in $H^1(S,T_S(-mK))$. Its extension

$$
0\longrightarrow\mathcal O_S(-mK)\longrightarrow\mathcal E
\longrightarrow\Omega_S^1\longrightarrow0
\tag{1}
$$

is unstable. If its maximal Harder–Narasimhan term has rank two, let $D>0$ be the determinant divisor of its map to $\Omega_S^1$, and write $D=\sum a_iC_i$ with $C_i$ reduced and irreducible. Then

$$
\boxed{D\text{ is nef},\qquad
(m-1)KD<2\sum_i a_i.}
\tag{2}
$$

Since $K$ is ample and integral, $KD\ge\sum_i a_i$. Thus

$$
\boxed{m\ge3,\quad c_2(S)<mK^2
\quad\Longrightarrow\quad
\text{every nonzero class in }H^1(S,T_S(-mK))
\text{ has a rank-one maximal HN term}.}
\tag{3}
$$

At $m=2$, a rank-two maximal term requires a component with $KC_i=1$. In the very ample minimum-selector application, each lifted prime section has $KC_i\ge h^0(X,L)-3\ge2$. Therefore no rank-two determinant section lifts to an ambient effective divisor in that application either.

For the main Chern-poor branch $c_2(X)L<2L^3$, a smooth ample canonical section uses $m=3$. The entire rank-two determinant alternative is excluded before asking whether the determinant lifts. Consequently none of the two-prime ruled configurations developed from a hypothetically lifted $m=3$ determinant can actually arise from its maximal HN subbundle. Their independent divisor geometry remains valid.

## Actual quotient along the determinant

Let $\mathcal F\subset\mathcal E$ be a rank-two maximal HN term. The preceding [instability calculation](chern-poor-determinant-restriction.md#instability-calculation) applies for every $m\ge2$. Namely, $\mathcal F$ is locally free and semistable, and its map to $\Omega_S^1$ is generically an isomorphism. If that map had generic rank one, canonical cotangent semistability would give

$$
c_1(\mathcal F)K\le(1/2-m)V<2(1-m)V/3,
$$

contrary to the destabilizing slope. Here canonical cotangent semistability is the dual of [Guenancia, §1.2, Corollary (i)](https://content.algebraicgeometry.nl/2016-5/2016-5-024.pdf#page=2).

Write

$$
\det\mathcal F=\mathcal O_S(K-D),\qquad
\mathcal E/\mathcal F=\mathcal I_Z(D-mK),
\tag{4}
$$

where $Z$ is finite. The map from $\mathcal O_S(-mK)$ to this quotient is the determinant section $d$ of $D$. In particular $d\in H^0(S,\mathcal I_Z(D))$, so $Z\subset D$. The snake lemma gives

$$
\operatorname{coker}(\mathcal F\to\Omega_S^1)
=\mathcal I_Z(D-mK)/d\mathcal O_S(-mK)
\hookrightarrow\mathcal O_D(D-mK).
\tag{5}
$$

This map is generically surjective onto the target along every component of $D$, including one with multiplicity greater than one, since $Z$ is finite. More explicitly, at the generic point of a component of multiplicity $a$, the local ring of $S$ is a DVR with parameter $t$ and the target is $R/(t^a)$. The composite from $\Omega_S^1$ is surjective there. Tensoring with $R/(t)$ preserves surjectivity, so it cannot vanish on the reduced component. Put $M=mK-D$. Reducing (5) to each reduced component $C$ and dualizing produces a nonzero morphism

$$
\tau_C:\mathcal O_C(M)\longrightarrow T_S|_C.
\tag{6}
$$

This is the additional geometric information absent from the numerical determinant identity alone.

## Component dichotomy

Compose (6) with the normal derivative map $T_S|_C\to\mathcal O_C(C)$. There are two cases.

* If this composition is nonzero, it gives a nonzero section of $\mathcal O_C(C-M)$, hence

    $$
    C^2\ge MC.
    \tag{7}
    $$

* If it is zero, (6) is a derivation tangent to the reduced curve $C$. Such derivations lift regularly to its normalization in characteristic zero. For $\nu:\widetilde C\to C$, the resulting nonzero map $\nu^*\mathcal O_C(M)\to T_{\widetilde C}$ gives

    $$
    MC\le2-2g(\widetilde C)\le2.
    \tag{8}
    $$

The argument permits singular reduced components. To see the regular normalization lift directly over $\mathbf C$, trivialize $\mathcal O_C(M)$ locally and lift the resulting tangent derivation to a holomorphic vector field on the smooth ambient surface. For a local reduced equation $f$ of $C$, tangency says $v(f)=hf$. Its local holomorphic flow therefore preserves $C$. The flow lifts uniquely to the normalization, with the identity lift at time zero, and differentiation gives a regular vector field there. Changes of the local line-bundle trivialization scale this lift by the pulled-back unit, so the lifts glue to the asserted map from $\nu^*\mathcal O_C(M)$. It is nonzero at the generic point. This is also the normal/tangent component construction and degree comparison in [Naie–Reider, *Twisted Kodaira–Spencer classes and the geometry of surfaces of general type*, §3, equations (3.2)–(3.3)](https://arxiv.org/pdf/1109.1189#page=10), applied to the line bundle $M$ arising in (6). Their additional numerical hypotheses used later in that paper are not used here.

If an irreducible curve $C$ had $DC<0$, it would be a component of $D$ and would have $C^2<0$. But $MC=mKC-DC\ge m+1\ge3$, excluding (8), while (7) would require $C^2>0$. This proves that $D$ is nef.

## Positive-cone estimate

Set $e=KD>0$ and $t=e/V$. The nonsplit extension has $D\ne0$, and destabilization gives $0<t<(2m+1)/3$. With $\Delta_{\mathcal F}=4c_2(\mathcal F)-c_1(\mathcal F)^2\ge0$ and $\ell=\operatorname{length}(Z)\ge0$, the exact Chern identity is

$$
c=-\frac34V+\left(m+\frac12\right)e-\frac34D^2
+\frac{\Delta_{\mathcal F}}4+\ell.
\tag{9}
$$

Hodge index and the increasing quadratic in the earlier note give $t<1$: if $t\ge1$, then (9) and $D^2\le e^2/V$ would force $c/V\ge m-1$. Moreover (9) gives

$$
D^2\ge -V+\frac{4m+2}{3}e-\frac43c.
\tag{10}
$$

Using $e<V$ and $c<(m-1)V$, equation (10) yields the simpler positive-cone estimate

$$
\begin{aligned}
M^2
&\ge(m^2-1)V-\frac{2(m-1)}3e-\frac43c\\
&>\left(m^2-1-\frac{2(m-1)}3-\frac{4(m-1)}3\right)V\\
&=(m-1)^2V\ge V>\frac{e^2}{V}.
\end{aligned}
\tag{11}
$$

Thus $M^2>e^2/V>0$, and $MK=mV-e>0$. The class $M$ lies in the same positive cone as $K$; it need not be nef.

Suppose a normal-type component satisfying (7) had $MC>0$. Then $C^2\ge MC>0$. The Hodge-index inequality for the positive class $M$ gives $(MC)^2\ge M^2C^2$, hence $MC\ge M^2$ and $C^2\ge M^2$. Applying Hodge index with $K$ now gives

$$
KC\ge\sqrt{VC^2}\ge\sqrt{VM^2}>e.
\tag{12}
$$

This is impossible because $C$ is a component of the effective divisor $D$, so $KC\le KD=e$. Therefore every normal-type component has $MC\le0$, while every tangent-type component has $MC\le2$ by (8). Summing with the multiplicities in $D$ gives

$$
(m-1)e<me-\frac{e^2}{V}\le me-D^2=MD
\le2\sum_i a_i.
\tag{13}
$$

This proves (2). Since each integer $KC_i$ is at least one, (13) is contradictory for $m\ge3$, proving (3). For $m=2$, it forces at least one component of canonical degree one.

## Consequence for the research branch

In the very ample actual minimum-selector setting of [chern-poor-determinant-restriction.md](chern-poor-determinant-restriction.md), let $V=L^3$, $c=c_2(X)L$, and take very general $S\in|L|$. If $c<2V$, then every nonzero class in $H^1(S,T_S(-3K_S))$ has a rank-one maximal HN term. Saturating its image in $\Omega_S^1$ gives

$$
-\frac23V<K_SA\le\frac V2,
\qquad h^0(S,A)=0,\qquad\kappa(A)\le1.
\tag{14}
$$

By the existing Noether–Lefschetz restriction identification, $A$ extends to an ambient line bundle $A_X$ with $H^0(X,A_X)=0$; it is not a nonzero integral closed movable class. This is the remaining alternative. The new argument does not prove its absence.

For $m=2$ and $c<V$, a lifted determinant also cannot occur. Very general hyperplane sections of distinct ambient prime divisors remain integral, and the minimum-selector prime-span bound gives $KC_i\ge r-3$, where $r=h^0(X,L)\ge5$ because $L$ is very ample on a threefold with trivial canonical bundle. Hence $e\ge2\sum_i a_i$, contradicting (13). A nonlifting $m=2$ determinant may still contain canonical-degree-one curves, and is not excluded here.

This deduction does not make the general minimum selector very ample, prove that a Chern-poor nef-big section is smooth, or transport its HN subbundle through arbitrary flops. It excludes the original smooth-surface determinant before the ambient support contraction program is run. The ruled and sequential-rounding calculations remain valid theorems about their stated divisor configurations, but they are no longer residual configurations of a rank-two $m=3$ maximal HN determinant. The original uniform Hodge-sum proposition remains unresolved.
