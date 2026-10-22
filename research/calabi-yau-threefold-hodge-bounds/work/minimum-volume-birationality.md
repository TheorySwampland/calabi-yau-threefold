# Birationality of a minimum-volume selector

Date: 2026-10-23. Status: new synthesis using the accepted movable realization, curve-family multiplicity propagation and effective point-separation input. The new steps replace both uses of Picard number one and construct a common open set for point separation. No unchanged proof is independently re-audited. The conclusion reduces a potentially unbounded class to a degree-one complete map; it does not prove global freeness or the unrestricted Hodge bound.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. There is no restriction on $\rho(X)$. Define the positive integral movable-volume minimum

$$
v_X=\min\{\operatorname{vol}(D):
0\ne D\in\overline{\operatorname{Mov}}^1(X)\cap N^1(X)_{\mathbf Z}\}.
$$

The accepted realization theorem makes every volume in this set a positive integer. Choose a smooth nef representative $L$ attaining the minimum, and put $V=L^3=v_X$. Then

$$
\boxed{V\ge730\quad\Longrightarrow\quad
|L|\text{ defines a birational map}.}
\tag{1}
$$

More precisely, there is a nonempty **Zariski open** subset $U\subset X$ such that $|L|$ separates every two distinct points of $U$. Thus the argument treats pairs lying in the same hypothetical general finite fibre; it does not merely separate independently chosen very general points.

The geometric input is a rank-independent covering-degree bound for this actual selector. If an algebraic family of integral curves covers $X$ and its general member has $L$-degree $e$, then

$$
\boxed{V\le27e^3.}
\tag{2}
$$

The absence of a fibred smooth model is used in proving (2). It makes every nonzero rational movable class big and rules out the rational quotient that would obstruct chain connectivity.

The complementary branch $v_X\le729$ has a uniformly bounded integral movable volume and hence belongs to the accepted birational and Hodge-bounded saturation. Together with the already bounded fibred class, the remaining unrestricted problem may therefore be posed for a minimum-volume nef divisor whose complete map is birational. Base curves and singularities of its degree-one image remain unresolved.

## A mixed-intersection bound from the actual minimum

Every nonzero rational closed movable class has a nef trace by [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md). If that trace were nonbig, accepted semiampleness would give a fibred smooth model. Thus every such class is big in the current setting.

For every nonzero integral closed movable divisor $S$,

$$
\boxed{L^2S\ge V^{2/3}\operatorname{vol}(S)^{1/3}\ge V.}
\tag{3}
$$

For completeness, $g(D)=\operatorname{vol}(D)^{1/3}$ is concave and homogeneous of degree one on the big cone. Its supporting tangent at the nef big $L$ therefore satisfies $g(S)\le dg_L(S)$. The volume differentiability formula gives

$$
dg_L(S)=\frac{L^2S}{V^{2/3}}.
$$

These are [Boucksom–Favre–Jonsson, introduction and Theorem A](https://arxiv.org/pdf/math/0608260#page=2); the positive intersection product at a nef class is its ordinary intersection product. Minimality supplies $\operatorname{vol}(S)\ge V$, proving (3). The divisor $S$ need not be nef on the chosen model.

In particular, a prime surface moving in a positive-dimensional algebraic family satisfies (3). Strictness gives $\operatorname{Pic}^0(X)=0$, so such a family has constant line bundle after restricting to a connected parameter component. Its prime members have no fixed divisor and define an integral movable class. This is the substitute for the rank-one formula $S\equiv aL$.

## Covering curves and the quotient obstruction

Use the good normalization-family construction and point-to-curve propagation from [curve-center-multiplicity.md](curve-center-multiplicity.md) and [jet-center-incidence.md](jet-center-incidence.md). After restricting the parameter, one has

$$
Y\xrightarrow{p}X,\qquad q:Y\to T,
\qquad\dim T=2,
$$

with $Y,T$ smooth, $q$ smooth and proper with connected complete curve fibres, $p$ dominant and generically finite, and faithful parametrization of the integral image curves $C_t$. The map $p$ is unramified at the generic point of every remaining fibre. Since $L$ is nef and big and the family covers $X$, the common integer degree $e=LC_t$ is positive.

For every section $s\in H^0(X,kL)$ and any $z,w\in C_t$, the accepted normal-coefficient argument gives

$$
\operatorname{ord}_w(s)\ge\operatorname{ord}_z(s)-ke.
\tag{4}
$$

This argument uses the degree of the line bundle on a complete normalization fibre, so it applies to the present nef $L$ as well as to an ample line bundle.

First consider the case where evaluation is quasi-finite along the good family. It is open by flatness between the smooth equal-dimensional varieties. The chain theorem used in [jet-center-incidence.md](jet-center-incidence.md#three-links-and-picard-number-one) reduces generic chain connectivity to excluding a positive-dimensional rational quotient constant on the general $C_t$.

Suppose such a quotient $f:X\dashrightarrow B$ existed, with $B$ projective. Closing the pullback of a sufficiently ample linear system on $B$ gives a nonzero integral movable divisor $D$ on $X$. A general good curve avoids the indeterminacy locus: quasi-finiteness bounds the dimension of its inverse image, and properness of $q$ allows removal of the corresponding parameter subset. Hence

$$
DC_t=0.
\tag{5}
$$

But $D$ is big by the nonfibred assumption. Write $D\equiv A+G$ with $A$ ample rational and $G$ effective rational. A general covering curve is not contained in $\operatorname{Supp}G$, so $DC_t\ge AC_t>0$, contradicting (5).

Thus the good family is generically chain connecting. The accepted open-evaluation chain theorem gives dense endpoints using three links. Applying (4) along them proves

$$
\operatorname{ord}_x(s)\le3ke
\tag{6}
$$

at a general starting point. This replaces the second rank-one step: it uses bigness of the actual movable pullback, rather than positivity of every effective numerical ray.

## The exceptional-evaluation case

The non-quasi-finite alternatives are exactly those already separated in [curve-center-multiplicity.md](curve-center-multiplicity.md).

If a horizontal exceptional divisor of $p$ maps to a point, two links through that point give the stronger bound $\operatorname{ord}_x(s)\le2ke$ without a Picard-rank hypothesis.

If such a divisor maps to a curve $B$, the faithful family produces prime surfaces

$$
S_b=\overline{\bigcup_{t\in T_b}C_t}
$$

through general points of $X$, with two-link propagation giving multiplicity at least $a_0=\operatorname{ord}_x(s)-2ke$ along $S_b$. After a finite parameter cover and restriction to a covering component, these surfaces form a positive-dimensional algebraic family. They cannot be a fixed finite set of surfaces, since they contain a general point of $X$.

Their classes are integral movable classes, so (3) applies. If $a_0>0$, effectivity of $\operatorname{div}(s)-a_0S_b$ and nefness of $L$ give

$$
0\le kV-a_0L^2S_b\le(k-a_0)V.
$$

Thus $a_0\le k$, and

$$
\operatorname{ord}_x(s)\le k(2e+1)\le3ke.
\tag{7}
$$

If no horizontal exceptional divisor remains, properness of the family permits restriction to the quasi-finite case treated above. These cases exhaust the possible horizontal non-quasi-finite locus.

Consequently the normalized section multiplicity at a very general point satisfies $\mu(L;x)\le3e$. The usual asymptotic jet count for the big line bundle $L$ gives $V^{1/3}\le\mu(L;x)$. This proves (2). No genus bound, uniqueness of a covering member, or assumption that the family is a fibration is used.

## Finitely many small prime surfaces

Fix a very ample integral divisor $H$. Bigness of $L$ gives a numerical decomposition

$$
L\equiv\epsilon H+E,
\qquad\epsilon\in\mathbf Q_{>0},\qquad E\ge0\text{ rational}.
\tag{8}
$$

For a prime surface $S$ which is **not** a component of $\operatorname{Supp}E$, the intersection $ES$ is an effective curve cycle. Therefore

$$
L^2S\ge\epsilon LHS\ge\epsilon^2H^2S.
\tag{9}
$$

Every such prime with $L^2S<V$ has bounded $H^2$-degree. Bounded-degree divisor cycles lie in finitely many projective Chow components. The intersection $L^2S$ is constant in a connected family, and the prime-cycle locus is constructible after the usual family stratification.

An infinite set of these bounded-degree prime cycles would consequently contain a positive-dimensional algebraic family of primes of the same small $L^2$-degree. Since $\operatorname{Pic}^0(X)=0$, this would be a moving divisor class, contradicting (3). Hence only finitely many such primes occur. The components of $\operatorname{Supp}E$ contribute only finitely many additional candidates.

Let $\Sigma$ be the union of all prime surfaces with $L^2S<V$. It is a finite union of proper closed subsets. For every point outside $\Sigma$,

$$
L^2S\ge V\quad\text{for every prime surface through that point}.
\tag{10}
$$

This argument distinguishes isolated rigid primes from moving divisor families. Countability alone would not give the common Zariski open set required below.

## A common open set avoiding small curves

Fix an integer $b\ge1$. For any integral curve $C$ not contained in $\operatorname{Supp}E$, equation (8) gives

$$
LC\ge\epsilon HC.
\tag{11}
$$

Thus every curve with $LC\le b$ that meets $X\setminus\operatorname{Supp}E$ has $H$-degree at most $b/\epsilon$.

Take the finitely many projective Chow components of effective one-cycles of $H$-degree at most $\lfloor b/\epsilon\rfloor$ and total $L$-degree at most $b$. Their universal incidence images have a closed union $Z_b\subset X$. Nefness of $L$ ensures nonnegative degree on every component of such a cycle.

If $Z_b=X$, a component of the incidence dominates $X$. After passing to a finite parameter cover and choosing a component of the general cycle, it supplies a covering family of integral curves of degree $e\le b$. Its degree is positive because $L$ is big. Equation (2) would give $V\le27b^3$.

Consequently, if $V>27b^3$, the set

$$
\boxed{U_b=X\setminus
\bigl(\operatorname{Supp}E\cup\Sigma\cup Z_b\bigr)}
\tag{12}
$$

is nonempty and Zariski open. Every integral curve through any point of $U_b$ has $L$-degree at least $b+1$, by (11) and the definition of $Z_b$. Every prime surface through such a point has $L^2$-degree at least $V$, by (10).

Excluding $\operatorname{Supp}E$ before the degree argument is essential. The divisor $L$ may be nef and big without being ample; its degree alone need not bound degrees of curves contained in its exceptional locus.

## Effective separation and degree one

For $V\ge730$, use (12) with $b=3$. On the common nonempty open set $U_3$, all relevant curve degrees are at least four and all relevant surface degrees are at least $V$.

Apply [Fujita, *Towards a separation theorem of points by adjoint linear systems on polarized threefolds*, §2.1, §2.6 and Theorem 2.7](https://arxiv.org/pdf/alg-geom/9411001#page=5). Its adjoint difference $B=A-K_X$ is required to be **nef**. Here set

$$
A=B=L,\qquad d_1=4,\qquad d_2=V/4,\qquad d_3=V.
\tag{13}
$$

The numerical hypotheses at every two distinct points of $U_3$ follow from (12). The NA1 and NA2 inequalities reduce respectively to

$$
V^2(27V-3456)>8V^3>0,
\qquad
V^2(8V-1728)>V^3>0,
\tag{14}
$$

equivalently $19V>3456$ and $7V>1728$, both valid for $V\ge730$. These are the same exact separation parameters used in [primitive-birationality-divisible-dual-span.md](primitive-birationality-divisible-dual-span.md#separation-with-threshold-730); the new work is the arbitrary-rank construction of the common open set.

The theorem separates every pair of distinct points in $U_3$. Hence the complete map is injective on a nonempty open set and is birational onto its image in characteristic zero. This proves (1). No ampleness of $L$, global generation on all of $X$, or separation of infinitely near points is inferred.

## Remaining unrestricted issue

The [minimum-volume replacement](section-preserving-volume-replacement.md) already removes every fixed divisor from a high-volume selected system. The present result additionally removes every higher-degree or lower-dimensional complete-map alternative once $v_X\ge730$, at arbitrary Picard rank. The no-fibration hypothesis is a legitimate reduction because the fibred birational saturation is already bounded in the accepted input.

The surviving selector is therefore an actual integral nef big divisor of minimum positive movable volume, with no fixed divisor and a birational complete map. The argument leaves its possible base curves and the singularities of the projective image uncontrolled. It neither makes the map a proper morphism nor supplies a uniformly bounded positive integral movable volume in this degree-one branch. Those are the remaining implications needed to reach the unrestricted Hodge conclusion by this route.

## Further continuation

The [degree-one normalization theorem](degree-one-normalization-base-obstruction.md) now makes this remaining base issue explicit: freeness is equivalent to equality of the normalized first-image and full section rings in degree four. A nonfree first image extracts a divisor carrying positive canonical order, and its smaller hyperplane cube is therefore not an eligible crepant minimum-volume replacement. Freeness cannot be repaired by another smooth nef flop trace.
