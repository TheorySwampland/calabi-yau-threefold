# Chern-poor determinant restriction

Date: 2026-10-23. Status: new conditional reduction, pending separate mathematical review. This note replaces the rank-one Picard computation in the negative-tangent argument by an exhaustive instability alternative. For a very ample minimum-volume selector, its rank-two alternative is confined to ambient rigid divisors or a precisely identified restriction obstruction. In the branch $c<2V$, any lifted determinant has at most three prime components counted with multiplicity once $V\ge730$. No arbitrary-rank negative-tangent vanishing, volume bound, or Hodge bound is asserted.

## Surface alternative

Let $S$ be a smooth projective surface with ample canonical class $K$, $q(S)=0$, and

$$
V=K^2>0,\qquad c=c_2(S)-V\ge0.
$$

Fix $m\in\{2,3,4\}$ and suppose

$$
c<(m-1)V,\qquad H^1(S,T_S(-mK))\ne0.
\tag{1}
$$

Then at least one of the following occurs.

* There is a saturated line subbundle $A\hookrightarrow\Omega_S^1$ with

    $$
    \boxed{\frac{1-m}{3}V<KA\le\frac V2,\qquad
    h^0(S,A)=0,\qquad\kappa(A)\le1.}
    \tag{2}
    $$

* There is a nonzero effective divisor $D$ on $S$ with

    $$
    \boxed{0<KD\le V\tau_m(c/V)<V,}
    \qquad
    \tau_m(x)=\frac{2m+1-\sqrt{(2m+1)^2-9-12x}}3.
    \tag{3}
    $$

The second alternative is the determinant divisor of a rank-two semistable subbundle of the extension defining the chosen class. It has the stronger exact identity (7) below. The alternatives describe every nonzero class satisfying (1); they need not be disjoint.

In particular the Chern-poor interval $c<2V$ uses $m=3$ and confines the determinant degree to $V\tau_3(c/V)<V$. This is a degree bound proportional to $V$, not an absolute degree bound.

## Instability calculation

A nonzero twisted tangent class gives a nonsplit extension

$$
0\longrightarrow\mathcal O_S(-mK)\longrightarrow E
\longrightarrow\Omega_S^1\longrightarrow0.
\tag{4}
$$

Its Chern classes are $c_1(E)=(1-m)K$, $c_2(E)=c+(1-m)V$, and

$$
\Delta(E)=6c-2(m-1)(m+2)V<0.
$$

Thus $E$ is not $K$-slope semistable. Let $F$ be the first saturated Harder–Narasimhan term. It is locally free on the smooth surface, semistable, and has rank one or two. The canonical polarization makes $\Omega_S^1$ polystable: see [Guenancia, *Semistability of the tangent sheaf of singular varieties*, §1.2, Corollary (i), printed p. 509](https://content.algebraicgeometry.nl/2016-5/2016-5-024.pdf#page=2), or Theorem A(i) with empty boundary. Duality transfers the tangent statement to the cotangent bundle. Every cotangent line subsheaf consequently has $K$-degree at most $V/2$.

If $F$ has rank one, the projection $F\to\Omega_S^1$ is nonzero: otherwise $FK\le-mV$, contrary to $FK>(1-m)V/3$. Saturating its image gives $A$ satisfying the degree bounds in (2). Bogomolov–Sommese gives $\kappa(A)\le1$. Since $q(S)=0$, a nonzero section of $A$ would compose to a nonzero holomorphic one-form, so $h^0(S,A)=0$. The cotangent-line exclusion and twisted-extension method are also used in [Naie–Reider, *Twisted Kodaira–Spencer classes and the geometry of surfaces of general type*, §2](https://arxiv.org/pdf/1109.1189#page=6).

Suppose $F$ has rank two. Its map to $\Omega_S^1$ has generic rank two. Indeed, if its image had rank one with saturated image $A$, its kernel would be a rank-one subsheaf of $\mathcal O_S(-mK)$. Hence

$$
c_1(F)K\le AK-mV\le(1/2-m)V
<\frac{2(1-m)}3V,
$$

contrary to the destabilizing slope inequality. This eliminates the generic-rank-one projection without any Picard-rank assumption.

The determinant of the generic isomorphism $F\to\Omega_S^1$ gives

$$
\det F=\mathcal O_S(K-D),\qquad D\ge0.
$$

If $D=0$, the determinant is a nonzero constant, so the map is everywhere invertible and splits (4). Therefore $D\ne0$. Put $e=KD>0$. The slope inequality says

$$
\frac{V-e}{2}>\frac{1-m}{3}V,
\qquad 0<\frac eV<\frac{2m+1}{3}.
\tag{5}
$$

Write the rank-one torsion-free quotient as

$$
E/F=\mathcal I_Z(D-mK),\qquad \ell=\operatorname{length}(Z)\ge0,
$$

and set $\Delta_F=4c_2(F)-c_1(F)^2\ge0$ by Bogomolov–Gieseker. Comparing second Chern classes in this sequence gives

$$
c+(1-m)V
=\frac{(K-D)^2+\Delta_F}{4}
+(K-D)(D-mK)+\ell.
\tag{6}
$$

Define the nonnegative Hodge-index defect $\delta=e^2/V-D^2$. Expanding (6) proves the exact identity

$$
\boxed{
\frac cV=-\frac34+\left(m+\frac12\right)t-\frac34t^2
+\frac{3\delta+\Delta_F+4\ell}{4V},
\qquad t=\frac eV.
}
\tag{7}
$$

The quadratic $p_m(t)=-3/4+(m+1/2)t-3t^2/4$ is strictly increasing on the interval (5), and $p_m(1)=m-1$. Consequently (1) forces $t<1$. Solving $p_m(t)\le c/V$ on that interval gives (3). The square root is real because $c/V<m-1$, and at the endpoint $x=m-1$ it equals $2(m-1)$, giving $\tau_m(m-1)=1$.

This proves the surface alternative. Unlike a calculation replacing $\det F$ by a multiple of $K$, (7) retains the full Hodge-index defect and the quotient's zero-dimensional contribution.

## Ambient minimum-volume restriction

Now let $X$ be a smooth strict projective Calabi–Yau threefold outside the fibred smooth-birational class. Assume that an actual minimum positive integral movable-volume representative $L$ is **very ample**. Put $V=L^3$ and $c=c_2(X)L$. For very general $S\in|L|$, adjunction and vanishing give the surface data above. The same Noether–Lefschetz input as in [canonical-surface-negative-tangent-bound.md](canonical-surface-negative-tangent-bound.md#picard-group-of-the-surface) identifies $\operatorname{Pic}(X)$ with $\operatorname{Pic}(S)$, without requiring either group to have rank one.

The minimum gives

$$
L^2M\ge V
\quad\text{for every nonzero integral closed movable class }M,
\tag{8}
$$

by [minimum-volume-birationality.md](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum). Therefore every effective integral divisor $B$ with $L^2B<V$ satisfies

$$
\boxed{h^0(X,B)=1.}
\tag{9}
$$

If it had at least two sections, its nonzero complete moving part $M$ would satisfy $L^2M\ge V$, while nefness of $L$ and effectivity of $B-M$ give $L^2B\ge L^2M$, a contradiction. More generally $h^0(X,nB)=1$ whenever $n\ge1$ and $nL^2B<V$. This is only a finite-range rigidity assertion; it does not rule out movement of sufficiently large multiples.

In the first surface alternative, let $A_X|_S=A$. The bound $L^2A_X\le V/2$ makes $H^0(X,A_X-L)=0$. Since $H^0(S,A)=0$, the restriction sequence then gives

$$
\boxed{H^0(X,A_X)=0.}
\tag{10}
$$

In particular $A_X$ is not a nonzero integral closed movable class: accepted nef realization and nef-big Riemann–Roch would give such a class a section. There is no assertion that $A_X$ is not pseudoeffective or that no positive multiple has sections.

In the determinant alternative let $B|_S=D$, and let $s$ define $S$. Its degree is $L^2B=e<V$, so $H^0(X,B-L)=0$. The restriction sequence gives the exact segment

$$
0\longrightarrow H^0(X,B)\longrightarrow H^0(S,D)
\xrightarrow{\partial_s}H^1(X,B-L)
\xrightarrow{\cdot s}H^1(X,B).
\tag{11}
$$

For the particular determinant section $d\in H^0(S,D)$, there are exactly two possibilities.

* If $\partial_s(d)=0$, it lifts to an effective ambient divisor $B$. Equation (9) makes this entire ambient system fixed. Every prime component has $L^2$-degree below $V$. The fixed-model finiteness statement in [minimum-volume-birationality.md](minimum-volume-birationality.md#finitely-many-small-prime-surfaces) places its support in a finite set depending on $(X,L)$.
* If $\partial_s(d)\ne0$, the determinant section supplies a nonzero element of $\ker(s:H^1(X,B-L)\to H^1(X,B))$. No effective ambient divisor is inferred from the effective restriction.

The lifting condition holds, for example, if $L-B$ is nef and big: Serre duality and Kawamata–Viehweg vanishing give $H^1(X,B-L)=H^2(X,L-B)^*=0$. The scalar inequality $L^2B<V$ does not prove this nefness, so this sufficient condition is retained explicitly.

## A uniform support count in the lifting branch

Put $r=h^0(X,L)=(2V+c)/12$. Minimality supplies a second restriction, valid for every nonzero effective integral divisor $E$:

$$
\boxed{h^0(X,L-E)\le1.}
\tag{12}
$$

Indeed, two independent sections would give a nonzero integral moving part $M$ of $|L-E|$. It is big because no fibred smooth model exists, while $L-M\ge E>0$. The strict-decrement theorem used in [section-preserving-volume-replacement.md](section-preserving-volume-replacement.md#the-actual-replacement) would give $0<\operatorname{vol}(M)<V$, contradicting the actual minimum.

If $E$ is prime, its image under the very ample embedding by $L$ spans a projective space of dimension at least $r-2$: the kernel of restriction on sections is $H^0(X,L-E)$ and has dimension at most one. An integral nondegenerate surface in $\mathbf P^N$ has degree at least $N-1$, by the degree–codimension inequality recalled in [Eisenbud–Green–Hulek–Popescu, *Small Schemes and Varieties of Minimal Degree*, introduction, equation (*)](https://eisenbud.github.io/papers/pdfs/2006-002.pdf#page=1). Consequently

$$
\boxed{L^2E\ge r-3\qquad\text{for every prime }E\subset X.}
\tag{13}
$$

This uses the actual very ample selector, not a high multiple. It requires no normality of the prime surface.

The quadratic bound (7) has a convenient weaker form

$$
\boxed{e=KD\le\frac{V+c}{m}.}
\tag{14}
$$

To check it, put $x=c/V\in[0,m-1)$ and $z=(1+x)/m\le1$. Direct substitution gives

$$
\begin{aligned}
p_2(z)-x&=\frac{(1-x)(3x+5)}{16},\\
p_3(z)-x&=\frac{4-x^2}{12},\\
p_4(z)-x&=\frac{(3-x)(3x+7)}{64}.
\end{aligned}
$$

All three are nonnegative in the indicated interval. Monotonicity of $p_m$ then gives $\tau_m(x)\le z$, proving (14).

Suppose now that the determinant section lifts and write its unique ambient divisor as $B=\sum_i a_iE_i$, with $a_i\ge1$. Its total prime multiplicity $a(B)=\sum_i a_i$ satisfies

$$
\boxed{a(B)(r-3)\le e\le V\tau_m(c/V)\le\frac{V+c}{m}.}
\tag{15}
$$

In particular, at the research selector threshold $V\ge730$,

$$
\boxed{
\begin{array}{c|c|c}
m&\text{Chern range}&a(B)\text{ at most}\\\hline
2&c<V&4\\
3&c<2V&3\\
4&c<3V&2
\end{array}}
\tag{16}
$$

For the first row, $a(B)\ge5$ would contradict (15), since

$$
5(r-3)-\frac{V+c}{2}=\frac{4V-c}{12}-15>\frac V4-15>0.
$$

For the second and third rows the corresponding differences are

$$
4(r-3)-\frac{V+c}{3}=\frac V3-12>0,
\qquad
3(r-3)-\frac{V+c}{4}=\frac V4-9>0.
$$

Thus the support count is uniform even though the identities of the finitely many possible fixed-model primes are not. It bounds the particular determinant divisor, not the total Picard number or all rigid prime divisors on $X$. The nonlifting and cotangent-line branches remain unaffected.

## Conditional vanishing and scope

For a surface as above with $c<(m-1)V$, the vanishing $H^1(S,T_S(-mK))=0$ follows if both of the following hold.

* No saturated cotangent line $A$ occupies the degree interval in (2).
* Every nonzero effective divisor on $S$ has canonical degree at least $V$.

The original primitive rank-one proof verifies these conditions through $\operatorname{Pic}(S)=\mathbf ZK$, regularity, and Bogomolov–Sommese. At higher rank, minimum movable volume verifies neither condition. Its actual contribution is (9)–(16): a low determinant cannot lift to a moving ambient divisor, and the exact alternative is a fixed ambient divisor of uniformly bounded total prime multiplicity or a nonzero restriction class. The finite set of possible support primes in the lifting branch is not uniform across threefolds.

The surface result needs ample $K$, and the ambient application has deliberately retained a very ample minimum selector. The known selector is only nef and big in general; its Chern-poor general section need not be smooth or have the stated Picard restriction isomorphism. Passing to a high multiple would destroy the minimum-volume hypothesis and is not used. Even in the stated very ample branch, the cotangent line, fixed-divisor, and restriction-cohomology alternatives remain open. No original Hodge-bound claim is reduced to these sufficient hypotheses without proving them.

## Current closure for actual ambient classes

The [surface determinant exclusion](negative-tangent-determinant-exclusion.md) eliminates the rank-two maximal HN alternative at every $m\ge3$, including a nonlifting determinant. More decisively, the [complete ambient HN argument](ambient-negative-tangent-annihilator.md) starts with an actual class in $H^1(X,T_X(-mH))$ and forces a generically surjective quotient $\Omega_X^1\to\mathcal O_D(D-mH)$ with $0<H^2D<H^3$. The [ambient curve exclusion](ambient-determinant-curve-exclusion.md) rules out that quotient for every $m\ge2$ under the very ample minimum-selector hypotheses. Thus $c_2(X)H<(m-1)H^3$ implies vanishing of the actual ambient negative tangent group, without a remaining cotangent-line or lifting alternative. For an arbitrary very ample $H$, the same conclusion holds at $m\ge3$.

The abstract surface rank-one alternative is not independently eliminated, and the general nef-big selector remains outside the new ambient theorem. The small-support divisor and ruled-surface calculations retain their independent geometric content, but they are no longer needed to resolve a hypothetically lifted maximal-HN determinant in this very ample negative-tangent range. Weight-minus-one existence and integration, including the distinct groups $H^1(X,\Omega_X^1(kH))$ for $k=2,3,4$, remain separate.
