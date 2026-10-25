# Riemann–Roch on the actual canonical section

Date: 2026-10-25. Status: new extension of the actual minimum criterion, pending separate mathematical review. Nefness on the actual Du Val member of the minimum system controls second cohomology on the threefold. An equality argument then removes the cubic flop-cost condition from the earlier competing-divisor test, and a paired Riemann–Roch identity removes the unknown individual cubic and Chern terms. Exact ambient restriction remains a hypothesis.

## Canonical-section cohomology

Let $X$ be a smooth strict projective Calabi–Yau threefold, and suppose

$$
h:X\longrightarrow Y,\qquad H=h^*A,
\tag{1}
$$

where $h$ is a projective birational morphism, every fiber has dimension at most one, and $A$ is ample Cartier. Let $S\in|H|$ be normal Du Val and put

$$
K=K_S=H|_S.
$$

Thus $K$ is nef and big. For an integral divisor $D$ on $X$, write

$$
L=D|_S,\qquad
\delta(L)=h^1(S,\mathcal O_S(-L)).
\tag{2}
$$

The following conclusions hold.

* If $L$ is nef and big, then

    $$
    \boxed{H^2(X,\mathcal O_X(D))=0.}
    \tag{3}
    $$

* More generally, if $K+L$ is nef and big, then

    $$
    \boxed{h^2(X,\mathcal O_X(D))\le\delta(L).}
    \tag{4}
    $$

In particular (4) applies whenever $L$ is nef, whether or not it is big. If $H^2D>0$, then $H^3(X,\mathcal O_X(D))=0$, and therefore

$$
\boxed{h^0(X,\mathcal O_X(D))
\ge\chi(X,\mathcal O_X(D))-\delta(L).}
\tag{5}
$$

For a nef-big $L$, one has $\delta(L)=0$. The condition concerns the restriction to the actual divisor $S$, not a nef class obtained by adding unaccounted exceptional curves on a resolution.

## Propagation to a vanishing twist

For every coherent sheaf $\mathcal F$ on $X$, the fiber-dimension hypothesis gives $R^jh_*\mathcal F=0$ for $j\ge2$. By projection formula and Serre vanishing on $Y$, the Leray spectral sequence consequently gives

$$
H^2(X,\mathcal F(kH))=0\qquad(k\gg0).
\tag{6}
$$

Indeed, the only possible terms of total degree two are $H^2(Y,h_*\mathcal F\otimes A^k)$ and $H^1(Y,R^1h_*\mathcal F\otimes A^k)$, and both vanish for large $k$. No Nakano vanishing or ampleness of $H$ on $X$ is being assumed.

Suppose first that $L$ is nef and big. For every $k\ge1$, the divisor sequence is

$$
0\longrightarrow\mathcal O_X(D+(k-1)H)
\longrightarrow\mathcal O_X(D+kH)
\longrightarrow\mathcal O_S(L+kK)
\longrightarrow0.
\tag{7}
$$

Since

$$
L+kK=K+\bigl(L+(k-1)K\bigr),
$$

Kawamata–Viehweg vanishing on the Du Val surface gives $H^1(S,\mathcal O_S(L+kK))=0$. Thus (7) injects the second cohomology of its first term into that of its second. Iterating and using (6) proves (3).

If only $K+L$ is nef and big, apply (3) to $D+H$ and then use (7) with $k=1$. It gives a surjection

$$
H^1(S,\mathcal O_S(K+L))
\twoheadrightarrow H^2(X,\mathcal O_X(D)).
\tag{8}
$$

Serre duality on the Gorenstein surface identifies the dimension on the left with $\delta(L)$, proving (4). Finally, $H^2D>0$ excludes an effective $-D$ by nefness of $H$, so Serre duality on $X$ gives $H^3(X,D)=0$. Riemann–Roch then proves (5).

The [all-Chern section theorem](all-chern-canonical-section-normality.md) supplies the Du Val member for the actual large-volume minimum selector. The [minimum restriction theorem](minimum-selector-positive-prime-degree.md#result) excludes point-contracted primes in that source range, so the full-ring morphism has fibers of dimension at most one. Thus (1)–(8) apply to that source in every Chern row. They do not require a small morphism.

## Rigidity at the minimum mixed degree

Now assume that $X$ has no fibred smooth flop model and that $H$ attains the minimum positive integral movable volume. Put

$$
V=H^3,\qquad c=c_2(X)H,
\qquad r=h^0(X,H)=\frac{2V+c}{12}.
\tag{9}
$$

For every nonzero integral closed-movable class $M$, the accepted [mixed minimum inequality](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum) gives $H^2M\ge V$. Its equality case is rigid:

$$
\boxed{H^2M=V\quad\Longrightarrow\quad M\equiv H.}
\tag{10}
$$

Here is a direct use of the accepted big-nef equality theorem. Take a nef smooth flop trace $M'$ of $M$ and a common smooth resolution

$$
X\xleftarrow{p}W\xrightarrow{q}X'.
$$

Both $p^*H$ and $q^*M'$ are nef and big, and projection formula gives

$$
(p^*H)^2(q^*M')=H^2M=V.
$$

Khovanskii–Teissier gives $\operatorname{vol}(M)\le V$, while the actual minimum gives the reverse inequality. Both cubes are therefore $V$, and equality makes $p^*H\equiv q^*M'$. Pushing forward gives (10). The same equality principle is already used in the [minimum surface-projection theorem](minimum-selector-surface-projection-bound.md#equality-and-the-hodge-bound).

Let $D$ be any integral divisor with $h^0(X,D)\ge2$ and

$$
0<H^2D\le V.
$$

Write $|D|=|M|+N$, with $N\ge0$ fixed and $M\ne0$ integral movable. The nonfibred hypothesis makes $M$ big. The mixed minimum and nefness of $H$ force

$$
H^2D=H^2M=V,\qquad H^2N=0.
$$

Using (10), one obtains

$$
\boxed{D\equiv H+N,\qquad N\ge0,\qquad H^2N=0.}
\tag{11}
$$

Every component of $N$ is exceptional for the full-ring morphism. If that morphism is small, then $N=0$ and $D\equiv H$.

Consequently, under $K+D|_S$ nef and big, (5) gives the actual obstruction

$$
\boxed{0<H^2D<V
\quad\Longrightarrow\quad
\chi(X,D)\le1+\delta(D|_S).}
\tag{12}
$$

At $H^2D=V$, the inequality $\chi(X,D)\ge2+\delta(D|_S)$ instead forces (11). A numerically distinct class outside $H$ plus the cone of effective null divisors is therefore impossible. This sharpens the [earlier Riemann–Roch minimum criterion](wall-minimum-geometric-exclusion.md#actual-minimum-criterion): no upper estimate for the cubic increase under flops is required to exclude a distinct class at exactly the same mixed degree.

## Paired Riemann–Roch cancellation

Suppose an actual ambient divisor $D$ gives

$$
L=D|_S,\qquad C=(H-D)|_S=K-L,
\qquad 0<KL<V.
\tag{13}
$$

Assume $K+L$ and $K+C$ are nef and big. This includes the case that both $L$ and $C$ are nef. Both ambient degrees lie strictly between zero and $V$, so (12) applies to $D$ and $H-D$.

The exact threefold Riemann–Roch identity is

$$
\begin{aligned}
\chi(X,D)+\chi(X,H-D)
&=\frac{D^3+(H-D)^3}{6}+\frac c{12}\\
&=r-\frac12H D(H-D)\\
&=r-\frac12LC.
\end{aligned}
\tag{14}
$$

Thus the individual terms $D^3$ and $c_2(X)D$ cancel. Combining the two inequalities (12) yields

$$
\boxed{LC\ge2r-4-2\delta(L)-2\delta(C).}
\tag{15}
$$

In particular, for two actual nef-big complementary restrictions,

$$
\boxed{L(K-L)\ge2r-4
=\frac V3+\frac c6-4.}
\tag{16}
$$

If a proposed exact ambient splitting violates (15), at least one of $D$ or $H-D$ has at least two actual sections by (5), and hence a nonzero integral moving part of mixed degree below $V$. The contradiction is the construction of a genuine forbidden movable class, rather than a formal Euler-characteristic sign.

## Isotropic restriction and its exact error

Strictness and nef-big vanishing give $q(S)=0$. If $L$ has a nonzero effective Cartier representative $Z$, the divisor sequence on $S$ gives

$$
\boxed{\delta(L)=h^0(Z,\mathcal O_Z)-1.}
\tag{17}
$$

This identity retains nonreduced and disconnected structure. In particular, a connected reduced member gives $\delta(L)=0$. Under the still-required condition that $K+L$ is nef and big, (4) then gives $H^2(X,D)=0$ even if $L^2=0$.

More explicitly, let $f:S\to\mathbf P^1$ have connected fibers and write $F=f^*\mathcal O_{\mathbf P^1}(1)$. For $L=mF$ with $m\ge1$, choose the sum of $m$ distinct smooth fibers as its representative. Equation (17) gives

$$
\boxed{\delta(mF)=m-1=h^0(S,mF)-2.}
\tag{18}
$$

The primitive connected pencil therefore has zero error. For an ambient class $D|_S=mF$, one has $h^2(X,D)\le m-1$.

If additionally $C=K-mF$ is nef and big and $0<mKF<V$, (15) specializes to

$$
\boxed{mKF\ge2r-2m-2.}
\tag{19}
$$

For $m=1$ this is $KF\ge2r-4$. The separate [connected-pencil residual theorem](connected-pencil-residual-lifting.md) uses the zero error to lift the residual canonical section space directly; its resulting bound does not require the residual class to be nef.

## Exact lifting on a free multiple

There is a way to avoid the base-resolution terms in Noether–Lefschetz when the full-ring model of $H$ is small. Assume this additional condition, and let $q\ge2$ be an integer for which $|qH|$ is free and birational. On a very general member

$$
T\in|qH|,\qquad A_T=H|_T,
$$

one has

$$
\boxed{\operatorname{Pic}(X)\xrightarrow{\ \sim\ }
\operatorname{Pic}(T),\qquad A_T\text{ ample},\qquad K_T=qA_T.}
\tag{20}
$$

Indeed, the small morphism $h$ has finitely many exceptional image points, and $T$ avoids their fibers. It is therefore isomorphic to the corresponding smooth ample section of $Y$. The Stein image of $|qH|$ is the full ample model $Y$: the descended free ample system defines a finite birational map to its coordinate image. Apply the [moving Noether–Lefschetz theorem](birational-moving-noether-lefschetz.md#result) to $qH$. Since $h$ is small, $\operatorname{Pic}(X)=\operatorname{Cl}(Y)$; since its general section is smooth and isomorphic to $T$, the resulting class-group isomorphism is exactly (20). The required positive geometric genus follows from $p_g(T)=h^0(X,qH)-1>0$ in the current source range.

Take any nef line bundle $L$ on $T$ whose numerical class is nonzero. By (20), it has an actual ambient lift $B$. Set $e=H^2B$. Amplitude of $A_T$ gives

$$
q e=A_TL>0.
$$

Apply (3), now with canonical section $T\in|qH|$, to the ambient divisor $(q-1)H+B$. Its restriction is $(q-1)A_T+L$, which is nef and big. Thus

$$
H^2(X,(q-1)H+B)=0,
\qquad H^1(X,-(q-1)H-B)=0.
$$

The same negative line bundle has no sections because its $H^2$-degree is negative. The divisor sequence for $T$ therefore gives the complete residual lift

$$
\boxed{H^0(X,H-B)\simeq H^0(T,A_T-L).}
\tag{21}
$$

The actual minimum makes its consequence particularly simple:

$$
\boxed{h^0(T,A_T-L)\le1
\quad\text{for every numerically nonzero nef line bundle }L\text{ on }T.}
\tag{22}
$$

Otherwise (21) produces a nonzero integral moving part of $H-B$ whose mixed degree is at most $V-e<V$. Neither effectivity of $B$ nor a section of $L$ is needed.

In the actual $V\ge730$ source, one may take $q=2$ by the [free-double theorem](all-chern-canonical-section-normality.md#the-double-is-free). Thus $T$ is a smooth surface with $K_T=2A_T$, and every nef class on it has an exact ambient lift. The original $|H|$ may still have a base. Equation (21) supplies a full lift for its half-canonical residual on $T$.

This construction applies throughout an explicit lower-Chern interval. The [exceptional-curve localization theorem](minimum-selector-exceptional-curve-rank.md) shows that a divisorial exceptional center would have polarization degree at least $r-2$ and transverse Chern charge at least $3/2$. Therefore its existence implies

$$
c\ge\frac32(r-2)=\frac{2V+c}{8}-3,
\qquad\text{hence}\qquad7c\ge2V-24.
$$

Point-contracted primes are already excluded in this source range. Consequently

$$
\boxed{V\ge730,\quad7c<2V-24
\quad\Longrightarrow\quad\text{(20)–(22) hold for }q=2.}
\tag{23}
$$

In particular this includes $c\le V/8$. This is an actual class-and-section interface in that range, not yet a contradiction: no nef $L$ violating (22) has been constructed in general.

## Scope of the effective lift

The [moving Noether–Lefschetz theorem](birational-moving-noether-lefschetz.md) generates classes on the moving resolution using ambient classes and exceptional restrictions. Those exceptional terms can have positive carried degree. Equations (3)–(19) apply only after an actual equality $L=D|_S$ has been established on the actual Du Val section; they do not remove an unknown base-resolution correction. The free-multiple construction (20)–(23) removes that issue only in its explicitly small-model scope.

Conversely, once that equality is established, the cohomological statements above genuinely supply ambient sections or control their deficit. They do not require every section of $L$ itself to lift. A numerical value $L^2>0$ also does not replace nefness, or the weaker explicit hypothesis $K+L$ nef and big.

No unrestricted lower bound for $c/V$ follows yet. The remaining production task is an actual ambient complementary pair with a sufficiently small intersection in (15), or a same-degree class outside the null-divisor translate in (11).
