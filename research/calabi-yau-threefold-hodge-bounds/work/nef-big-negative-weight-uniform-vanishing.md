# Uniform negative-weight vanishing for a nef-big minimum selector

Date: 2026-10-23. Status: a new synthesis of the actual HN quotient, minimum-selector degree bounds, and semismall Hodge decomposition, pending independent mathematical review. The conclusion concerns the whole smooth-source negative tangent group, including its exceptional contribution.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth birational model. Let $H$ be a nef integral divisor attaining the minimum positive integral movable volume in its smooth birational class. Write

$$
V=H^3,\qquad c=c_2(X)H,\qquad
f:X\longrightarrow Y,\qquad H=f^*A,
\tag{1}
$$

where $A$ is the ample Cartier divisor on the full-ring ample model. Suppose

$$
V\ge137,\qquad 0\le c\le2V+24,
\qquad q(\widetilde E)\le1
\text{ for every }f\text{-exceptional prime divisor }E.
\tag{2}
$$

Here $\widetilde E$ is a smooth projective resolution of the normalization of $E$. Then

$$
\boxed{H^1(X,T_X(-mH))=0\qquad\text{for every integer }m\ge7.}
\tag{3}
$$

No freeness of $|H|$, very ampleness, Picard-rank bound, split monodromy, normality of an exceptional divisor, or smoothness of an exceptional image curve is assumed. No bound on the number or complexity of special fibres is needed.

The final condition in (2) is available on the jointly generic representative supplied by [exceptional-surface.md](exceptional-surface.md#literature-input) and [generic-root-free-representative.md](generic-root-free-representative.md). Choose that representative first, then choose its actual minimum selector. Every exceptional prime is nonmovable, so the stated Wilson classification gives resolution irregularity at most one. This choice preserves the Hodge numbers. The theorem does not assert that (3) holds for every special deformation representative with unrestricted exceptional-surface irregularity.

The [generic-period orthogonality theorem](generic-period-orthogonality-and-semismall-genus.md) supplies another sufficient choice, with the stronger conclusion $q(\widetilde E_i)=0$. On a period-general representative of the full smooth Calabi–Yau Kuranishi family, $H^3(X,\mathbf Q)$ has no nonzero rational sub-Hodge structure supported in types $(2,1)$ and $(1,2)$. Semismall decomposition makes every $H^1(C_i,\mathbf Q)(-1)$ such a summand. Hence every component-label curve $C_i$ is $\mathbf P^1$, and (9) gives the required irregularity condition. This representative can be chosen before the minimum selector, and the period property persists on the smooth flop model carrying its nef realization. These operations preserve the Hodge numbers.

In particular, on the generic representative in this large-volume range, the only potentially nonzero negative tangent weights are

$$
-1,-2,-3,-4,-5,-6.
\tag{4}
$$

This removes the curve-supported high-weight remainder in [nef-big-locally-trivial-weight-cutoff.md](nef-big-locally-trivial-weight-cutoff.md). It is stronger than eventual vanishing and stronger than vanishing of $H^1(Y,T_Y(-mA))$ alone.

## A criterion independent of the minimum

The mechanism has the following more general form. Let $X$ be a smooth projective threefold with $K_X\simeq\mathcal O_X$, let $H=f^*A$ be nef and big, and assume that the ample-model contraction $f$ has fibres of dimension at most one. For every exceptional prime $E_i$, write

$$
\widetilde E_i\longrightarrow C_i\xrightarrow{\nu_i}Y
\tag{5}
$$

for the Stein factorization of a smooth resolution over its image curve. Thus $C_i$ is smooth and projective. Suppose $\delta>0$ is a lower bound for $H^2E$ over all prime divisors with positive $H^2$-degree. If an integer $m\ge2$ satisfies

$$
\boxed{
m>\frac c\delta+\frac\delta V,\qquad
m\deg(\nu_i^*A)>2g(C_i)-2\quad\text{for every }i,
}
\tag{6}
$$

then $H^1(X,T_X(-mH))=0$.

For $q(\widetilde E_i)=g(C_i)\le1$, the final inequality in (6) holds for every positive $m$, because $\deg\nu_i^*A>0$. The universal integral degree floor $\delta=1$ therefore gives whole-group vanishing whenever

$$
m\ge2,\qquad c<m-\frac1V,
\tag{7}
$$

under the semismall and irregularity assumptions. The minimum-selector degree floor is what improves this to the absolute cutoff seven.

## The exact curve quotient

The [semismall cotangent direct-image theorem](semismall-cotangent-direct-image.md#result) gives

$$
R^1f_*T_X
\simeq\bigoplus_i(\nu_i)_*\omega_{C_i}\oplus P,
\qquad \dim\operatorname{Supp}P\le0.
\tag{8}
$$

The splitting need not be chosen canonically, but $P$ is intrinsically the maximal zero-dimensional subsheaf. The quotient by it is exactly the displayed sum of finite pushforwards. There is no positive modification at a branch point, a nonnormal image curve, or a special fibre.

The theorem follows from semismall Hodge-module decomposition and the Kebekus–Schnell support bound. It includes the full finite permutation cover of the geometric transverse exceptional curves. For that reason $C_i$ can cover the normalization of $f(E_i)$ with degree greater than one. Its genus is

$$
g(C_i)=q(\widetilde E_i),
\tag{9}
$$

because $\widetilde E_i$ is birational over $C_i$ to a projective-line bundle. Equation (9) uses the resolution irregularity of the original exceptional prime; it does not replace it by the arithmetic genus of the image curve.

Tensor (8) by $A^{-m}$ and apply the projection formula. Under the final condition in (6),

$$
\boxed{
H^0\!\left(Y,(R^1f_*T_X/P)\otimes A^{-m}\right)
\simeq\bigoplus_i H^0\!\left(C_i,
\omega_{C_i}\otimes\nu_i^*A^{-m}\right)=0.
}
\tag{10}
$$

The point sheaf $P$ can be nonzero and is not bounded here. The next argument proves that an actual HN class in the relevant range cannot have its entire Leray image in $P$.

## Exceptional poles give a curve-generic Leray class

Let $D>0$ be an effective $f$-exceptional Cartier divisor, with arbitrary multiplicities. There is an equality of sheaves on $Y$,

$$
\boxed{f_*T_X(D)=f_*T_X=T_Y.}
\tag{11}
$$

To prove it, use the compatible volume forms to identify vector fields with two-forms. A section of $T_X(D)$ has possible poles only along exceptional divisors. On the isomorphism locus it gives a regular two-form on $Y_{\mathrm{reg}}$. The canonical target is klt, so the extension theorem identifies its reflexive two-forms with pushforwards of regular two-forms on $X$. The extended form therefore lifts to a holomorphic two-form on all of $X$. It agrees generically with the original meromorphic form, hence agrees everywhere as a meromorphic section. This proves (11). The extension input and the identification with $T_Y$ are the same ones recorded in [nef-big-locally-trivial-weight-cutoff.md](nef-big-locally-trivial-weight-cutoff.md#cartier-descent-and-tangent-pushforward).

Set

$$
\mathcal Q_D=T_X(D)|_D,
\qquad J_D=f_*\mathcal Q_D.
$$

Push forward

$$
0\longrightarrow T_X\longrightarrow T_X(D)
\longrightarrow\mathcal Q_D\longrightarrow0.
\tag{12}
$$

The first map of direct images in (12) is the isomorphism (11). The connecting map therefore gives an actual injection of coherent sheaves

$$
\boxed{J_D\hookrightarrow R^1f_*T_X.}
\tag{13}
$$

After twisting by $A^{-m}$, the projection formula gives the same injection with the twist. A section

$$
v\in H^0\!\left(D,T_X(D-mH)|_D\right)
\tag{14}
$$

whose associated map $\Omega_X^1\to\mathcal O_D(D-mH)$ is generically surjective on every component of $D$ pushes forward to a section of $J_D\otimes A^{-m}$ that is generically nonzero along the image of every component. Indeed, generic surjectivity includes a coefficient that is a unit at the generic point of the reduced component, even when $D$ has multiplicity there. Restriction over the generic point of its image curve cannot therefore annihilate the section.

All prime components of $D$ map to curves, since $f$ has no two-dimensional fibre. Thus the image of (14) under (13) is generically nonzero along some image curve. Its class in the quotient by $P$ is nonzero. This contradicts (10).

This is the additional information furnished by the actual HN quotient. An arbitrary section of $R^1f_*T_X\otimes A^{-m}$ could lie in $P$ and would not be eliminated by (10). The generic surjectivity of the HN quotient excludes precisely that possibility.

## The HN degree forces exceptional support

Assume, toward a contradiction, that

$$
0\ne\xi\in H^1(X,T_X(-mH))
$$

and that (6) holds. Completing the square gives

$$
m\delta-\frac{\delta^2}{V}\le\frac{m^2V}{4},
$$

so the [nef-big negative tangent annihilator](nef-big-negative-tangent-annihilator.md#result) applies. It supplies $D>0$ and the actual section $v$ of (14), with boundary class $\xi$ up to sign, such that the associated map is generically surjective on every component and

$$
e:=H^2D<\frac{mV}{2},
\qquad
c\ge me-\frac{e^2}{V}.
\tag{15}
$$

If $e>0$, some prime component has positive degree and hence $e\ge\delta$. When $\delta\ge mV/2$, this immediately contradicts (15). Otherwise the function $x\mapsto mx-x^2/V$ is increasing on $[0,mV/2]$, and (15) contradicts the equivalent form of the first inequality in (6),

$$
c<m\delta-\frac{\delta^2}{V}
\le me-\frac{e^2}{V}.
\tag{16}
$$

Thus $e=0$, and all components of $D$ are exceptional for $f$. The contradiction obtained from (10)–(14) now eliminates $\xi$. This proves the general criterion (6).

Equivalently, the connecting section in (13) is the Leray edge image of the original class. The proof does not need to assume that the point-supported part of that edge map is zero for all cohomology classes; it proves that the particular HN class has a nonzero curve component.

## The minimum-selector numerical threshold

Return to the assumptions of the main theorem. By [the exceptional-image theorem](minimum-selector-positive-prime-degree.md#exceptional-image-and-fibre-dimension), $h^0(H)\ge3$ excludes every divisor contracted to a point. This section count holds here because $V\ge137$, so $f$ has fibres of dimension at most one.

The same [positive prime-degree theorem](minimum-selector-positive-prime-degree.md) supplies

$$
\delta=r-3=\frac{2V+c-36}{12}>0,
\qquad H^2E\ge\delta
\quad\text{for every prime }E\text{ with }H^2E>0.
\tag{17}
$$

Under $c\le2V+24$, one has $\delta\le V/3-1$. The calculation already established in [the locally trivial cutoff](nef-big-locally-trivial-weight-cutoff.md) gives

$$
7\delta-\frac{\delta^2}{V}-c
\ge\frac{2V}{9}-\frac{91}{3}-\frac1V>0
\qquad(V\ge137).
\tag{18}
$$

For completeness, the left-hand side decreases with $c$ at fixed $V$, so its minimum occurs at $c=2V+24$, where $\delta=V/3-1$; substitution gives the right-hand side. Thus every $m\ge7$ satisfies the numerical inequality in (6). The resolution-irregularity condition in (2), together with (9), supplies its curve-degree inequality. Applying (6) proves (3).

The separate [total transverse ADE-rank bound](minimum-selector-exceptional-curve-rank.md) is compatible with this proof but is not needed for it. The cutoff uses the exact curve sheaf and its genus, rather than a bound on the number of exceptional components.

## Scope for the boundedness program

The constant tail in [nef-big-negative-weight-local-tail.md](nef-big-negative-weight-local-tail.md) already vanishes for an actual minimum of volume at least thirteen, because its ample-model fibres have dimension at most one. The new conclusion supplies a uniform onset, $m=7$, on the generic representative under the stated Chern ceiling.

This does not bound the dimensions of the six remaining negative-weight groups, prove that any one of them is nonzero, or establish vanishing of the separate obstruction groups $H^1(X,\Omega_X^1(kH))$. It therefore does not by itself integrate a negative tangent class into a fourfold extension or prove the absolute Hodge bound. It does close the high-weight smooth-source vanishing problem in this minimum-selector range, without an unbounded conductor or special-fibre correction.

The subsequent [cone comparison and source-injection theorem](semismall-cone-tangent-source-injection.md) identifies the actual cone group with $T_R^1(-m)\simeq\operatorname{Ext}_Y^1(\mathbb L_Y,A^{-m})$ and proves that the natural map from $H^1(X,T_X(-mH))$ is injective for every $m>0$ under the semismall low-genus hypotheses. It does not make that map surjective. Thus the cutoff proved here does not transfer to the full cone merely through that map. A separate [weighted Koszul cancellation](finite-base-cone-high-weight-koszul-cancellation.md) now proves full-cone $T_R^1(-m)=0$ for $m\ge7$ and $T_R^2(-m)=0$ for $m\ge10$ in the birational finite-base branch. Under the Chern ceiling, the [cyclotomic restriction](highest-cone-weight-cyclotomic-restriction.md) also removes weight minus six; with a length-one base and the stated residual general position, [the single-sextic theorem](sextic-relation-count-and-single-base-tangent.md) removes weight minus five. These are independent algebraic improvements with additional scope, and the [intrinsic integration criterion](nef-big-negative-weight-extension-integration.md#an-intrinsic-cone-obstruction-criterion) still requires control of the surviving obstruction classes.

The newer [full-cone cDV HN theorem](cdv-full-cone-negative-tangent-vanishing.md) proves the same tangent cutoff $m\ge7$ directly on the canonical ample model of the actual minimum under $V\ge137$ and $c\le2V+24$, without the finite-base or exceptional-genus assumptions. Its [orbifold Chern comparison](cdv-cotangent-extension-orbifold-chern.md) applies to the ordinary-cotangent extension itself. This broader cone theorem still does not prove smooth-source vanishing for higher-genus exceptional curves: the [exact source-kernel formula](semismall-special-point-cotangent-duality.md) retains the curve terms $H^0(C_i,\omega_{C_i}\otimes\nu_i^*A^{-m})$.
