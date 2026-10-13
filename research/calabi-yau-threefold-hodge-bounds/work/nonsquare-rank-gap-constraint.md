# Nonsquare rank-gap constraint

## Status

Exploration result, 2026-10-14; pending human or separately commissioned review. For an arbitrary ordinary nonsquare expected-rank presentation of an entire smooth Calabi–Yau threefold, the smaller residual rank is less than one hundred times the square of the residual-rank difference. This uses only ambient Chern data through degree three, even when the maximal-minor host has codimension greater than three. The constant is deliberately coarse. The result bounds residual ranks for every fixed difference, but does not bound that difference or the higher-codimension host degree.

## Statement

Let a morphism of arbitrary vector bundles $E\to F$ on $\mathbf P^N$ have an entire smooth connected expected-rank locus $X=D_k(E\to F)$ of dimension three and with $K_X\simeq\mathcal O_X$. After transposition, put

$$
a=\operatorname{rk}E-k,\qquad b=\operatorname{rk}F-k>a,\qquad t=b-a,\qquad c=ab=N-3.
$$

Then

$$
\boxed{a<100t^2.}
\tag{1}
$$

Neither primitive $\mathcal O_X(1)$, Picard rank one, linear normality, nor vanishing of $H^1(\mathcal O_X)$ is required. The conclusion is a restriction on a presentation, rather than a universal Hodge bound for all Calabi–Yau threefolds.

## Normalization and lattice

Write $H=\mathcal O_X(1)$, $d=H^3>0$, $n=c+4=N+1$, and $\mu=a+b$. Smoothness and expected codimension exclude the lower rank locus. Therefore the kernel $K$ and cokernel $V$ along $X$ are bundles, and, with $U=K^*$,

$$
N_{X/\mathbf P^N}=U\otimes V,\qquad [V]-[U^*]=[F-E]|_X.
$$

Put $c_1(F-E)=Dh$ on $\mathbf P^N$. A common formal twist by $-D/t$ normalizes the virtual ambient difference to a rank-$t$ class $\mathcal A$ with

$$
\operatorname{ch}_1\mathcal A=0,\qquad \operatorname{ch}_2\mathcal A=Bh^2,\qquad \operatorname{ch}_3\mathcal A=Ch^3.
$$

The induced opposite twists on $U,V$ preserve their tensor product. Adjunction and the difference identity imply

$$
c_1(U)=pH,\qquad c_1(V)=-pH,\qquad p=\frac nt.
$$

These are rational Chern-character operations, not an assumption that fractional roots exist on $X$.

The normalized ambient characters lie in discrete lattices:

$$
\boxed{2tB\in\mathbf Z,\qquad 6t^2C\in\mathbf Z.}
\tag{2}
$$

Indeed, write $c_2(F-E)=e_2h^2$ and $c_3(F-E)=e_3h^3$, where $D,e_2,e_3$ are integers. Expanding the formal twist gives

$$
2tB=(t-1)D^2-2te_2,
$$

$$
6t^2C=(t^2-3t+2)D^3+(-3t^2+6t)De_2+3t^2e_3.
$$

The lattice information comes from the ambient bundles; it does not require integral generation of the cohomology of $X$ by $H$.

## Positivity estimate

Define determinant-normalized formal factors $U_0,V_0$ by $c_1(U_0)=c_1(V_0)=0$. The Euler sequence makes $N(-1)$ globally generated, and

$$
N(-1)=U_0\otimes V_0\left(\frac4cH\right).
$$

Both $U_0(4H/c)$ and $V_0(4H/c)$ are nef as rationally twisted bundles. On every smooth curve, the minimum slopes of the two degree-zero normalized factors are nonpositive; tensor-product minimum slopes add. Their sum is at least $-4\deg H/c$, so each is at least that value.

Set

$$
\xi=\frac{\int_X\operatorname{ch}_2(U_0)H}{d},\qquad
\upsilon=\frac{\int_X\operatorname{ch}_2(V_0)H}{d},\qquad
\zeta=\frac{\int_X\operatorname{ch}_3(U_0)}d,\qquad
\theta=\frac{\int_X\operatorname{ch}_3(V_0)}d.
$$

The nef Schur estimates established in [the nonsquare host Chern note](nonsquare-host-chern-gap.md) give

$$
|\xi|\le\frac{8(1+1/a)}{b^2},\qquad
|\upsilon|\le\frac{8(1+1/b)}{a^2},
\tag{3}
$$

$$
|\zeta|\le\frac{32}{3b^3}\left(1+\frac3a+\frac4{a^2}\right),\qquad
|\theta|\le\frac{32}{3a^3}\left(1+\frac3b+\frac4{b^2}\right).
\tag{4}
$$

Their underlying positivity source is [Demailly–Peternell–Schneider, Theorem 2.5 and Corollary 2.6](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/dps1.pdf#page=21). Rational twists can be handled on a finite cover clearing the required line-bundle roots and then divided by the cover degree, as in [Fulton–Lazarsfeld, Appendix B](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Fulton.Laz.PPAVB.pdf).

The ambient difference identity, expanded in these normalized factors, is

$$
B=-\frac{n^2}{2ct}+\upsilon-\xi
=-\frac c{2t}-\frac4t-\frac8{ct}+\upsilon-\xi,
\tag{5}
$$

$$
C=\frac{\mu n^3}{6c^2t^2}+\frac nt\left(\frac\xi a-\frac\upsilon b\right)+\zeta+\theta.
\tag{6}
$$

## Exclusion of a large smaller rank

Suppose, to obtain a contradiction, that $a\ge100t^2$. In particular, $a\ge100$ and $t\le a$. Let

$$
B_0=-\frac c{2t}-\frac4t.
$$

By (3) and (5),

$$
|B-B_0|\le\frac8{ct}+\frac{8(1+1/a)}{b^2}+\frac{8(1+1/b)}{a^2}
\le\frac{40}{a^2}<\frac1{2t}.
$$

Both $B$ and $B_0$ lie in $(2t)^{-1}\mathbf Z$, so necessarily

$$
B=B_0,\qquad \upsilon-\xi=\frac8{ct}.
\tag{7}
$$

Substituting (7) into (6), and expanding $n=c+4$, yields the exact identity

$$
C=C_0+R+\frac nc\xi+\zeta+\theta,
\tag{8}
$$

where

$$
C_0=\frac{\mu(c+12)}{6t^2},\qquad
R=\frac8{at^2}+\frac{32(t-a)}{3a^2t^2b^2}.
$$

Since $a\ge100$ and $b\ge a$, (3) and (4) imply

$$
\left|\frac nc\xi\right|\le\frac9{a^2},\qquad
|\zeta+\theta|\le\frac{32}{a^3},\qquad
\left|\frac nc\xi+\zeta+\theta\right|<\frac{10}{a^2}.
\tag{9}
$$

Also $t\le a$ gives

$$
\frac7{at^2}<R\le\frac8{at^2}.
$$

Combining this with $a\ge100t^2$ proves

$$
0<\frac{7-1/10}{at^2}<C-C_0<\frac{8+1/10}{at^2}
\le\frac{81}{1000t^2}<\frac1{6t^2}.
$$

But both $C$ and $C_0$ lie in $(6t^2)^{-1}\mathbf Z$. This contradiction proves (1).

## Chern ratio

The same positivity estimate also restricts the intrinsic numerical data of any surviving sequence with $a\to\infty$. Put $q=c_2(X)H$ and $e=\chi_{\mathrm{top}}(X)$. Expanding the tangent-normal sequence in determinant-normalized factors gives

$$
\frac qd=2+\frac8c+b\xi+a\upsilon,
\tag{10}
$$

$$
\frac ed=\frac n3-\frac{n^3}{3c^2}
-\frac{2n}{c}(b\xi+a\upsilon)-2(b\zeta+a\theta).
\tag{11}
$$

For example, (10) follows by comparing $\operatorname{ch}_2(N)=(n/2)H^2+c_2(X)$ with the second character of $U_0\otimes V_0(nH/c)$. Equation (11) follows from $\operatorname{ch}_3(N)=(n/6)H^3-c_3(X)/2$ in the same way.

Consequently,

$$
\left|\frac qd-2\right|\le\frac8a+\frac8b+\frac{24}{ab},
\tag{12}
$$

and (3)–(4) give $b\xi+a\upsilon\to0$ and $b\zeta+a\theta\to0$ as $a\to\infty$, uniformly for $b\ge a$. Since

$$
\frac n3-\frac{n^3}{3c^2}=-\frac83-\frac{16}{c}-\frac{64}{3c^2},
$$

every such sequence must satisfy

$$
\boxed{\frac{c_2(X)H}{H^3}\longrightarrow2,\qquad
\frac{\chi_{\mathrm{top}}(X)}{H^3}\longrightarrow-\frac83.}
\tag{13}
$$

These are necessary numerical limits, not a contradiction or an existence claim.

## Remaining parameter

For every fixed difference $t$, only finitely many pairs $(a,b)$ survive. In particular, a sequence of admissible presentations whose smaller residual rank tends to infinity must have $t>\sqrt{a}/10$. The stronger [separate calculation for differences one and two](nonsquare-adjacent-rank-bound.md) gives $a\le8$ and, together with their bounded-degree hosts, bounds the corresponding threefold families.

For differences at least three, (1) does not bound the difference itself. Nor does it bound $c_{t+1}(F-E)$, the expected maximal-minor host class. The host has codimension at least four, so its higher ambient Chern data are not determined by the character equations on a threefold, and excess host components away from $X$ have not been excluded. Those are genuine remaining gaps; the arithmetic argument is not an unbounded-family construction or a proof of Hodge boundedness for these remaining presentations.
