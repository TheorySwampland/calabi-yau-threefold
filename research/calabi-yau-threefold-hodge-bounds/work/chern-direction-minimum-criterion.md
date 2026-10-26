# A Chern direction for a minimum selector

Date: 2026-10-25. Scope corrected: 2026-10-27. Status: a geometric restriction criterion and a conditional integral competing-class test, pending separate mathematical review. The direct mixed-intersection criterion remains independent of the prime Chern floor. Its specialization to the distinguished Chern direction requires the explicit floor hypothesis below; the unrestricted floor is not established after [the Type III source correction](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor). The positive-cube hypothesis is also retained.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be its actual integral nef-big minimum positive movable-volume selector. Assume that its full-ring ample-model morphism is small, equivalently

$$
H^2E>0\qquad\text{for every prime divisor }E\subset X.
$$

For the Chern-direction test, assume in addition the current-model floor

$$
(\mathrm{PF}_X)\qquad c_2(X)E\ge-6\quad\text{for every prime divisor }E\subset X.
$$

Only this model is used; no floor on other flop models is needed. The [corrected floor proof](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor) supplies sufficient endpoint conditions for a prime, but does not prove $(\mathrm{PF}_X)$ without restriction. A generic transverse $A_1$ or $A_2$ label is not a substitute for those conditions. The independent geometric criterion (4)–(9) below assumes its mixed inequality directly and remains valid without $(\mathrm{PF}_X)$.

Put

$$
V=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12},
$$

and choose a known positive lower bound $\delta$ for $H^2E$ over all prime divisors. The [positive-prime theorem](minimum-selector-positive-prime-degree.md#result) permits

$$
\delta=\max\{1,r-3\}.
\tag{1}
$$

Multiplication by $H$ is nondegenerate on the rational divisor space. Thus there is a unique rational numerical divisor class $F$ such that

$$
HFD=c_2(X)D\qquad\text{for every divisor class }D.
$$

Define

$$
U=F-\frac cV H,\qquad q=-HU^2,\qquad u=U^3,
\qquad
\tau=\frac{\delta}{6+c\delta/V}.
\tag{2}
$$

Then $H^2U=0$, and $q>0$ unless $U=0$. Suppose $U\ne0$. There cannot be a real number $t$ satisfying all five conditions

$$
\boxed{
\begin{gathered}
tU\in N^1(X)_{\mathbf Z},\qquad 0<t<\tau,\\
t^2q<V,\\
V-3t^2q+t^3u>0,\\
2V+c-(6t^2+t)q+2t^3u\ge24.
\end{gathered}}
\tag{3}
$$

Here $N^1(X)_{\mathbf Z}$ means the image of actual line bundles modulo numerical equivalence and torsion. Thus the first condition produces an actual integral divisor $D_t=H+tU$, rather than a rational class with unspecified Cartier multiplier.

The last three tests in (3) are precisely

$$
HD_t^2>0,\qquad D_t^3>0,\qquad
\chi(X,\mathcal O_X(D_t))\ge2.
$$

The strict upper bound on $t$ supplies a uniform mixed margin. Positivity of the segment's cube then keeps the candidate globally big and proves the missing geometric nefness of a surface restriction. That yields actual sections, contradicting the rigidity of the minimum-degree slice. In particular, no condition of the form $D_t^3+(c_2D_t/2)^3<V$ is needed.

## A direct mixed-intersection criterion

The geometric ingredient is useful independently of the Chern construction. Retain a small integral nef-big class $H$ on a smooth strict projective Calabi–Yau threefold, without yet assuming that it is a minimum. Let $D$ be integral and suppose

$$
H^2D>0,\qquad HD^2>0,\qquad D^3>0,
\qquad
HDE\ge bH^2E\quad\text{for every prime }E,
\qquad b>0.
\tag{4}
$$

Then $D$ is big on the original $X$, and there is a smooth very ample surface $T$ such that $D|_T$ is nef and big. Consequently

$$
\boxed{h^0(X,D)\ge\chi(X,D)}
\tag{5}
$$

on the original threefold. No deformation or genericity in moduli is used.

The vanishing calculation follows [Wilson, *Boundedness questions for Calabi–Yau threefolds*, Proposition 4.1](https://arxiv.org/html/1706.01268v8#S4). We do not delete the hypotheses of his subsequent restriction lemma by appealing only to the negative-curve sweeping sentence: a family of negative curves could cover the threefold. Instead, the next two steps prove global bigness before applying the restriction argument. Positivity of the cube prevents a first exit from the big cone, using the same continuity principle as Wilson's second proof of Theorem 0.1 in that section.

## Uniform passage to an ample slice

Fix an ample integral divisor $A$. Kodaira's lemma gives a numerical decomposition

$$
H\equiv\epsilon A+B,\qquad \epsilon>0,\quad B\ge0,
$$

with rational coefficients. If $E$ is not a component of $B$, then the intersections $HBE$ and $ABE$ are nonnegative. Hence

$$
H^2E\ge\epsilon HAE\ge\epsilon^2A^2E.
$$

There are only finitely many prime components of $B$. Smallness gives $H^2E>0$ for each of them, so decreasing the constant supplies

$$
\boxed{H^2E\ge\kappa A^2E\quad\text{for every prime }E}
\qquad(\kappa>0).
\tag{6}
$$

Put $L_s=(1-s)H+sD$ for $0\le s\le1$, and $b_0=\min\{1,b\}>0$. Then

$$
HL_sE\ge b_0H^2E
\quad\text{for all primes and all }s\in[0,1].
$$

Choose an integer $M>0$ such that each of $MA\pm H$ and $MA\pm D$ is ample. Their restrictions to a prime surface, and convexity in $s$, give

$$
|L_sAE|\le M A^2E
\quad\text{for all primes and all }s\in[0,1].
$$

For a sufficiently small positive rational $\eta$, put $P=H+\eta A$. It is ample, and (4)–(6) imply

$$
L_sPE\ge(b_0\kappa-\eta M)A^2E>0
\quad\text{for all primes and all }s\in[0,1],
\qquad 0<\eta<\frac{b_0\kappa}{M}.
\tag{7}
$$

A positive integral multiple $P_0$ of this single $P$ is very ample. Thus one polarization supplies the mixed signs uniformly along the entire compact segment.

## Bigness before restriction nefness

First let $L$ be a rational big class with $LP_0E>0$ for every prime. Kodaira's lemma gives

$$
L\equiv A_L+B_L,\qquad A_L\text{ ample},\quad B_L\ge0,
$$

with rational coefficients. Choose a smooth general $T\in|P_0|$ such that the section $E|_T$ is integral for each of the finitely many primes in $\operatorname{Supp}B_L$. Bertini's theorem permits this simultaneous choice.

The restriction $L|_T$ is big. If an integral curve $C\subset T$ had $LC<0$, then $C$ would have to be a component of $B_L|_T$: outside that support, the effective part has nonnegative intersection and the ample part has positive intersection. Therefore $C=E|_T$ for one of those primes, and $LC=LP_0E>0$, a contradiction. Hence $L|_T$ is nef and big. This argument starts with a globally big $L$ and makes no assertion about the dimension swept out by arbitrary negative curves.

For every positive integer $n$ with $nL$ integral, adjunction $K_T=P_0|_T$ and surface Kawamata–Viehweg vanishing give

$$
H^1(T,\mathcal O_T(nL+kP_0))=0\qquad(k\ge1).
$$

Successive divisor sequences, followed by Serre vanishing, give $H^2(X,nL)=0$. Since $L$ is big, $H^0(X,-nL)=0$. Riemann–Roch therefore gives $h^0(X,nL)\ge\chi(X,nL)$ for all such $n$. Taking the cubic leading coefficient yields

$$
\operatorname{vol}(L)\ge L^3.
\tag{7a}
$$

Apply this to rational points $L_s$ of the segment which are big. Its cube is

$$
L_s^3=(1-s)^3V+3s(1-s)^2H^2D
+3s^2(1-s)HD^2+s^3D^3>0
\quad(0\le s\le1).
\tag{7b}
$$

All four coefficients are positive by (4). The segment starts at the big class $H$. If it had a first exit $s_0$ from the big cone, choose rational $s_j<s_0$ tending to $s_0$. Inequality (7a) holds at each $s_j$ because (7) holds uniformly. Continuity of volume then gives

$$
\operatorname{vol}(L_{s_0})
\ge L_{s_0}^3>0,
$$

contradicting that a class at the first exit is not big. Here we use the standard equivalence between bigness and positive volume, and continuity on the numerical divisor space, also used explicitly in [Wilson's second proof of Theorem 0.1](https://arxiv.org/html/1706.01268v8#S4). Thus the entire segment is big. In particular $D$ is big, and the preceding finite-support restriction argument applies to $D$ itself.

## Vanishing and rigidity of the minimum slice

Work on the original $X$ with the smooth surface just constructed. Adjunction gives $K_T=P_0|_T$. Since $D|_T$ is nef and big, surface Kawamata–Viehweg vanishing gives

$$
H^1(T,\mathcal O_T(D+kP_0))=0\qquad(k\ge1).
$$

The divisor sequences inject $H^2(X,D+(k-1)P_0)$ into $H^2(X,D+kP_0)$. Serre vanishing at large $k$ therefore gives $H^2(X,D)=0$. Also $H^0(X,-D)=0$ because $H^2D>0$ and $H$ is nef. Riemann–Roch proves (5) directly.

Return now to the actual minimum assumptions and suppose additionally that

$$
0<H^2D\le V,\qquad \chi(X,D)\ge2.
\tag{8}
$$

Write $|D|=|M|+N$ on the original $X$. Here $M$ is nonzero integral movable and is big in the nonfibred branch. The [minimum mixed-intersection bound](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum) yields

$$
V\le\operatorname{vol}(M)
\le\frac{(H^2M)^3}{V^2}
\le\frac{(H^2D)^3}{V^2}\le V.
$$

Every inequality is an equality. Therefore $H^2D=V$, $H^2N=0$, and smallness forces $N=0$. Strict log concavity of volume on big movable classes gives

$$
\boxed{D\equiv H.}
\tag{9}
$$

This equality step is already used in the [minimum-selector surface projection argument](minimum-selector-surface-projection-bound.md#equality-and-the-hodge-bound); its primary source is [Lehmann–Xiao, *Positivity functions for curves on algebraic varieties*, Theorem 1.6](https://msp.org/ant/2019/13-6/ant-v13-n6-p01-s.pdf#page=5). Thus a distinct integral class satisfying (4) and (8) is impossible. No computation of its volume after flops is necessary.

## The Chern construction

A small ample-model morphism is semismall. The Hard Lefschetz and Hodge–Riemann theorem for a semiample bundle defining such a map, [de Cataldo–Migliorini, Theorem 2.3.1, printed p. 764](https://www.numdam.org/item/10.1016/s0012-9593%2802%2901108-4.pdf#page=6), says that

$$
B_H(D_1,D_2)=HD_1D_2
$$

is nondegenerate and has signature $(1,\rho-1)$ on the divisor space. It is negative definite on $\ker H^2$. This justifies the rational inverse $F$ and the positivity assertion for $q$ in (2).

The stated current-model floor $(\mathrm{PF}_X)$ gives $c_2(X)E\ge-6$ for every prime on $X$. Therefore for $D_t=H+tU$ and $0<t<\tau$,

$$
\begin{aligned}
HD_tE
&=\left(1-\frac{tc}{V}\right)H^2E+t c_2(X)E\\
&\ge\left(1-\frac{tc}{V}-\frac{6t}{\delta}\right)H^2E.
\end{aligned}
\tag{10}
$$

The coefficient in parentheses is strictly positive. This is exactly the uniform mixed margin in (4).

The identities $H^2U=0$ and $HF=c_2$ also give $c_2U=HU^2=-q$. Expanding the intersections and Riemann–Roch gives

$$
\begin{aligned}
H^2D_t&=V,& HD_t^2&=V-t^2q,\\
c_2D_t&=c-tq,& D_t^3&=V-3t^2q+t^3u,\\
12\chi(X,D_t)&=2V+c-(6t^2+t)q+2t^3u.
\end{aligned}
\tag{11}
$$

Conditions (3) now imply (4) and (8). Equation (9) would give $tU=0$ numerically, contrary to $t>0$ and $U\ne0$. This proves the result.

## Primitive integral form

The direction in (2) is rational. If $U\ne0$, let $Z$ be the primitive integral class on its positive ray, and set

$$
q_Z=-HZ^2>0,\qquad k=-c_2Z>0,\qquad w=Z^3.
$$

Then

$$
U=\frac{k}{q_Z}Z.
$$

The first actual integral step is $D=H+Z$, corresponding to $t=q_Z/k$. Under $(\mathrm{PF}_X)$, the following explicit conjunction is consequently impossible:

$$
\boxed{
\frac{k}{q_Z}>\frac cV+\frac6\delta,
\qquad q_Z<V,
\qquad V-3q_Z+w>0,
\qquad 2V+c-6q_Z+2w-k\ge24.
}
\tag{12}
$$

Both $q_Z$ and $k$ are positive even integers: $c_2Z$ is even by threefold Riemann–Roch, and
$\chi(H+Z)-\chi(H)-\chi(Z)=HZ^2/2$ is integral because $H^2Z=0$. Formula (12) can therefore be tested directly from the actual intersection lattice and Chern functional.

The same theorem tests a later integral step if the first one fails the Euler-characteristic condition; no claim that the first step always suffices is needed.

## Geometric endpoint and remaining issue

The corrected functional

$$
\beta=c_2+\frac6\delta H^2
$$

is nonnegative on every effective divisor under $(\mathrm{PF}_X)$. Its inverse under multiplication by $H$, normalized to $H^2$-degree $V$, is

$$
K=\frac{V}{c+6V/\delta}
\left(F+\frac6\delta H\right)=H+\tau U.
\tag{13}
$$

Every point of the open segment from $H$ to $K$ has the uniform mixed positivity in (10). The proof converts that actual effective-divisor information into nefness on a general surface and then into sections of the integral candidate itself.

Once $(\mathrm{PF}_X)$, or the required mixed margin by another argument, is available, the remaining task is to produce a nontrivial integral point on this segment with positive surface square, positive cube, and Euler characteristic at least two. The bound on $c/V$ alone does not supply such a point or control $U^3$. Without the floor, the mixed margin (10) is an additional unresolved geometric requirement. If $c_2=(c/V)H^2$, then $U=0$ and this construction gives no alternative class. The direct criterion (4)–(9), the rational inverse $F$, and the intersection identities (11) survive this scope correction independently.
