# Ruled rounding and a normality obstruction

Date: 2026-10-23. Status: new deduction from the ruled alternative in [small-support-divisor-rounding.md](small-support-divisor-rounding.md), pending separate mathematical review. The coefficient-three alternative forces the surviving prime divisor to be nonnormal. The proof uses restriction cohomology and a genus comparison, without bounding the genus of its normalization by root-freeness. In the coefficient-one alternative, fixedness of $2F$ forces $F^3\le-1$ and sharpens the base-degree cost to $u\ge V/12$. Neither alternative is completely excluded.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $E\simeq\mathbb F_n$ be a smooth prime divisor, and let $F\ne E$ be an effective prime divisor. Write $s^2=-n$ and $s\cdot f=1$ on $E$, with $f$ a ruling fibre. Assume

$$
P=F+\frac d2E\quad\text{is nef and big},
\qquad d\in\{1,3\},
\qquad P|_E\equiv uf,
\quad u\ge0,
\tag{1}
$$

and that $A=\lceil P\rceil$ satisfies $h^0(X,A)=1$. These are the conclusions of the rational-base ruled branch of the preceding note. Since $E$ is smooth, Kawamata–Viehweg vanishing for $(X,\tfrac12E)$ gives $H^i(X,A)=0$ for $i>0$. Also $h^0(X,F)=1$, because $F\le A$ and $F$ is effective.

Put $C=F\cap E$, with its effective Cartier divisor structure on $E$, and write $q(F)=h^1(F,\mathcal O_F)$, whether or not $F$ is normal. Then

$$
\begin{array}{c|c|c|c}
d&q(F)&p_a(C)&\text{additional consequence}\\ \hline
1&0&0&\text{none obtained here}\\
3&2u+4&2u+4&n\le2u+4,\quad F\text{ is nonnormal}.
\end{array}
\tag{2}
$$

In both cases $h^2(F,\mathcal O_F)=0$. In particular the second row excludes every normal surviving prime, including one with arbitrary normal surface singularities; it does not assume rational singularities. If $d=1$ and also $h^0(X,2F)=1$, as in the actual fixed-prime application, then

$$
F^3\le-1,\qquad c_2(X)P\ge12,
\qquad V\le12u
\tag{3}
$$

whenever $V$ is the intrinsic minimum positive integral movable volume.

## Restriction cohomology

Adjunction on $E$ gives

$$
E|_E=K_E=-2s-(n+2)f,
\qquad
C\sim ds+\left(u+\frac{d(n+2)}2\right)f.
\tag{4}
$$

The numerical class determines the line bundle on $\mathbb F_n$, so the displayed fibre coefficient is an integer. For either value of $d$,

$$
A|_E\sim-s+\left(u-\frac{n+2}2\right)f.
\tag{5}
$$

A line bundle of fibre degree $-1$ on a $\mathbb P^1$-bundle has zero direct image and zero first higher direct image. Consequently all cohomology of (5) vanishes. The sequence for $E\subset X$ shows that $A-E$ has the same cohomology as $A$.

If $d=1$, then $A-E=F$, so $H^i(X,F)=0$ for $i>0$. The sequence $0\to\mathcal O_X(-F)\to\mathcal O_X\to\mathcal O_F\to0$ and Serre duality give $q(F)=0$ and $h^2(\mathcal O_F)=0$.

Suppose $d=3$, and put $G=A-E=F+E$. Both $F$ and $G$ have one section, and $G$ has no higher cohomology. Because $F$ is integral and projective, $H^0(F,\mathcal O_F)=\mathbb C$. The same divisor sequence and Serre duality therefore give

$$
h^2(X,F)=h^3(X,F)=0,
\qquad
h^1(X,F)=q(F),
\qquad
h^2(F,\mathcal O_F)=h^0(X,F)-1=0.
\tag{6}
$$

In the sequence

$$
0\longrightarrow\mathcal O_X(F)
\longrightarrow\mathcal O_X(G)
\longrightarrow\mathcal O_E(G)
\longrightarrow0,
\tag{7}
$$

the first map on $H^0$ is an isomorphism. Thus

$$
h^0(E,G|_E)=q(F),\qquad H^1(E,G|_E)=0.
\tag{8}
$$

Write $b'=u+(n+2)/2$. Since $G|_E\sim s+b'f$, pushforward to $\mathbb P^1$ gives

$$
p_*\mathcal O_E(G)
\simeq\mathcal O_{\mathbb P^1}(b')
\oplus\mathcal O_{\mathbb P^1}(b'-n),
\qquad R^1p_*\mathcal O_E(G)=0.
\tag{9}
$$

The vanishing in (8) implies $b'-n\ge-1$, hence $n\le2u+4$. Each summand in (9) has degree at least $-1$, so

$$
q(F)=2b'-n+2=2u+4.
\tag{10}
$$

Finally, adjunction for (4) gives $p_a(C)=0$ for $d=1$ and $p_a(C)=2u+4$ for $d=3$. No threefold Riemann–Roch identity is needed for these conclusions.

## Cohomology of the intersection curve

Continue with $d=3$ and write

$$
C\sim3s+bf,
\qquad b=u+\frac{3(n+2)}2,
\qquad p_a(C)=2b-3n-2=2u+4.
\tag{11}
$$

The acyclicity of $\mathcal O_X(G)$ and $h^0(X,G)=1$, together with the sequence for $G\subset X$ and Serre duality, give

$$
H^0(G,\mathcal O_G)=\mathbb C,
\qquad H^1(G,\mathcal O_G)=H^2(G,\mathcal O_G)=0.
\tag{12}
$$

The union sequence $0\to\mathcal O_G\to\mathcal O_F\oplus\mathcal O_E\to\mathcal O_C\to0$ now implies

$$
\boxed{H^0(C,\mathcal O_C)=\mathbb C,
\qquad H^1(F,\mathcal O_F)\xrightarrow{\sim}H^1(C,\mathcal O_C).}
\tag{13}
$$

For every reduced irreducible component $H\subset C$, the surjection $\mathcal O_C\to\mathcal O_H$ induces a surjection on $H^1$, since its kernel is supported in dimension at most one. Thus

$$
g(H^\nu)\le p_a(H)\le h^1(C,\mathcal O_C)=q(F)=p_a(C).
\tag{14}
$$

There is at most one component $H$ whose normalization has positive genus. If such a component exists, it has multiplicity one and fibre degree two or three: a reduced irreducible curve of fibre degree one is a section, hence rational. Every other component is rational. These conclusions allow $C$ to be reducible or nonreduced.

## Exclusion of a normal surviving prime

Assume for contradiction that $F$ is normal, and let $\mu:T\to F$ be a smooth projective resolution. Normality gives $\mu_*\mathcal O_T=\mathcal O_F$, so Leray injects $H^1(F,\mathcal O_F)$ into $H^1(T,\mathcal O_T)$. Moreover $R^1\mu_*\mathcal O_T$ is supported at finitely many points and $R^2\mu_*\mathcal O_T=0$. Since $H^2(F,\mathcal O_F)=0$, Leray gives $H^2(T,\mathcal O_T)=0$. Therefore

$$
p_g(T)=0,\qquad q(T)\ge q(F)=2u+4\ge4,
\qquad\chi(\mathcal O_T)<0.
\tag{15}
$$

The classical classification of complex projective surfaces implies that a smooth surface with negative holomorphic Euler characteristic is birationally ruled. Equivalently, nonruled minimal projective surfaces have nonnegative $\chi(\mathcal O)$, by the classification and Noether's formula. This is the surface-classification input; see the classification in [McKernan, *Classification of Surfaces*, Theorem 12.7](https://www.math.ucsd.edu/~jmckerna/Teaching/14-15/Spring/207A/l_12.pdf). Thus $T$ has a ruling $r:T\to B$ with

$$
g(B)=q(T)\ge2u+4.
\tag{16}
$$

Every $\mu$-exceptional curve is vertical for this ruling. Indeed, if an exceptional curve $Z$ were horizontal, its normalization $Z^\nu\to B$ would be finite and surjective. Pullback $H^1(B,\mathcal O_B)\to H^1(Z^\nu,\mathcal O_{Z^\nu})$ is injective in characteristic zero, by the trace map. Since $r^*:H^1(B,\mathcal O_B)\simeq H^1(T,\mathcal O_T)$, restriction from $T$ to $Z^\nu$ would also be injective. But the nonzero subspace $H^1(F,\mathcal O_F)$ pulls back to zero on $Z^\nu$, because $Z^\nu\to F$ is constant. This is a contradiction.

Consequently a general ruling fibre $\ell\simeq\mathbb P^1$ avoids the exceptional locus of $\mu$. Its image lies in $F_{\mathrm{reg}}$, and $K_F\cdot\ell=K_T\cdot\ell=-2$. Adjunction and nefness of $P$ now imply

$$
0\le P\cdot\ell
=\left(K_F+\frac32C\right)\cdot\ell
=-2+\frac32(C\cdot\ell),
\qquad C\cdot\ell\ge2.
\tag{17}
$$

Here $C$ is viewed as the Cartier divisor $E|_F$. No rational component of $C$ can dominate $B$, because $g(B)\ge4$. Thus the unique positive-genus component $H$ must dominate $B$, with degree $e=C\cdot\ell\ge2$. Riemann–Hurwitz gives

$$
g(H^\nu)\ge e(g(B)-1)+1
\ge2g(B)-1
\ge2(2u+4)-1
>2u+4=p_a(C),
\tag{18}
$$

contradicting (14). Hence $F$ is nonnormal.

## A negative cube in the coefficient-one case

Suppose now $d=1$, and add the hypothesis $h^0(X,2F)=1$. This follows from the all-multiples-fixed prime property in the determinant application. Since $2P=2F+E$ is integral nef and big, the sequence

$$
0\longrightarrow\mathcal O_X(2F)
\longrightarrow\mathcal O_X(2P)
\longrightarrow\mathcal O_E(2uf)
\longrightarrow0
\tag{19}
$$

gives

$$
h^0(X,2P)\le1+h^0(E,2uf)=2u+2.
\tag{20}
$$

Here $2u$ is a nonnegative integer. The first row of (2) gives $\chi(\mathcal O_F)=1$, and threefold Riemann–Roch therefore yields $c_2(X)F=12-2F^3$. Using $P^2E=0$, $PE^2=-2u$, $E^3=8$, and $c_2(X)E=-4$, one obtains

$$
P^3=F^3+\frac32u+1,
\qquad c_2(X)P=10-2F^3.
\tag{21}
$$

Vanishing and Riemann–Roch for $2P$ give

$$
h^0(X,2P)=\frac{(2P)^3}{6}+\frac{c_2(X)(2P)}{12}
=F^3+2u+3.
\tag{22}
$$

Combining (20) and (22) proves $F^3\le-1$, hence $c_2(X)P\ge12$ and $P^3\le3u/2$. If $V$ is the minimum movable volume, then $V\le(2P)^3\le12u$, proving (3). The same sequence also gives the exact identities

$$
h^1(X,2F)=-F^3-1,
\qquad h^2(X,2F)=0.
\tag{23}
$$

## Scope of the remaining case

This obstruction uses the rational base of $E$, but does not require the root-free hypothesis elsewhere in its proof. It also does not infer a bound for the irregularity of the normalization of $F$. Such an inference would be invalid: the classification of a nonnormal type-III exceptional divisor over a rational curve allows its normalization to be ruled over a double cover whose genus is not bounded by the root-free condition. The root condition concerns the conic-fibration base, not that double cover. No global family realizing unbounded cover genus is asserted here.

The coefficient-three alternative is therefore reduced to a nonnormal prime with $q(F)=p_a(F\cap E)=2u+4$ and $n\le2u+4$. Controlling its conductor, or excluding the required nonnormality from the original determinant construction, remains necessary to bound $u$. The coefficient-one alternative has $q(F)=p_a(F\cap E)=0$, $F^3\le-1$, and the stronger lower bound $u\ge V/12$, but no upper bound for $u$ from this argument.
