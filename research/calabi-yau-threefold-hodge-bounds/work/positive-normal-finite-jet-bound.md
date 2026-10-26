# Positive normal bundle and finite jet bound

Date: 2026-10-27. Status: complete conditional deduction, pending separate mathematical review. Actual powers of the curve ideal give a finite section bound whenever the normal bundle has positive minimum slope. No extension of a primitive neighborhood, formal algebraization, containing divisor, or section-atomic hypothesis is required for that bound.

## Result

Let $X$ be a smooth integral projective threefold over $\mathbf C$ with $\omega_X\simeq\mathcal O_X$, and let $H$ be a line bundle. Let $C\subset X$ be a smooth integral curve contained in the base scheme of the complete linear system $|H|$. Write

$$
r=h^0(X,H),\qquad L=H|_C,\qquad e=\deg L>0,
\qquad g=g(C)\ge2,\qquad b=g-1.
\tag{1}
$$

Put $N=N_{C/X}$. Adjunction gives $\det N=\omega_C$ and $\deg N=2b$.

Suppose first that $N$ is semistable. Define

$$
\gamma(d)=
\begin{cases}
0,&d<0,\\
1,&d=0,\\
d,&d>0.
\end{cases}
\tag{2}
$$

Then

$$
\boxed{r\le \sum_{j=1}^{\lfloor e/b\rfloor}(j+1)\gamma(e-jb).}
\tag{3}
$$

An empty sum is zero. In the section-atomic setting, the known vanishing $H^1(C,L)=0$ identifies $a=e-b$ with $h^0(C,L)$. For any $a=e-b\ge0$, put $q=\lfloor a/b\rfloor$ and let $\epsilon=1$ if $b\mid a$, and $\epsilon=0$ otherwise. Formula (3) becomes

$$
\boxed{
r\le U(a,b):=
\frac{a(q+1)(q+4)}2
-\frac{bq(q+1)(2q+7)}6
+\epsilon(q+2).
}
\tag{4}
$$

In particular, $a=b$ gives $r\le2a+3$, and $(g,e)=(2,3)$ gives $r\le11$. These are conditional normal-bundle bounds; the separate [fixed-component analysis](one-section-base-curve-obstruction.md) has hypotheses adapted to the actual canonical surface.

There is also a bound without semistability. If $\mu_{\min}(N)>0$, then

$$
\boxed{r\le {e+2\choose3}+1.}
\tag{5}
$$

Consequently, if $r>{e+2\choose3}+1$, then $N$ is unstable and its Harder–Narasimhan filtration has an actual line-bundle quotient of degree at most zero. In particular, the remaining branch is not removed by finite-jet vanishing.

## Integer-slope section estimate

Let $F$ be a semistable vector bundle of rank $n$ and integer slope $d$ on a smooth projective curve of genus at least one. Then

$$
h^0(C,F)\le n\gamma(d).
\tag{6}
$$

For $d<0$, a nonzero section would saturate to a line subbundle of nonnegative degree, contradicting semistability. For $d=0$, any section vanishing at a prescribed point would saturate to a positive-degree line subbundle. Evaluation at that point is therefore injective and gives $h^0(F)\le n$.

Suppose $d>0$. Any line subbundle of $F$ of degree $d$ occurs among the stable factors of a Jordan–Hölder filtration of $F$, so only finitely many isomorphism classes of such line bundles occur. The line bundles $\mathcal O_C(D)$ for effective divisors $D$ of degree $d$ vary in a positive-dimensional family: fix $d-1$ points and vary the last point, using that the degree-one Abel map is nonconstant on a positive-genus curve. Choose $D$ so that $\mathcal O_C(D)$ is not one of those finitely many factors.

The bundle $F(-D)$ is semistable of slope zero. A nonzero section would give a saturated trivial line subbundle and hence a line subbundle $\mathcal O_C(D)\subset F$, contrary to the choice. Thus $H^0(F(-D))=0$. Restriction to the degree-$d$ divisor injects $H^0(F)$ into a space of dimension $nd$, proving (6).

The proof also proves $h^0(A)\le\gamma(\deg A)$ for every line bundle $A$ on a smooth curve of positive genus.

## Actual ideal filtration

Let $I=I_C$ and set

$$
V_j=H^0(X,I^j\otimes H),\qquad j\ge1.
\tag{7}
$$

The base-scheme assumption gives $V_1=H^0(X,H)$. Since $C\hookrightarrow X$ is a regular immersion, its actual ideal powers satisfy

$$
I^j/I^{j+1}\simeq\operatorname{Sym}^jN^*.
\tag{8}
$$

Consequently there is an injection

$$
V_j/V_{j+1}\hookrightarrow
H^0(C,F_j),\qquad
F_j=L\otimes\operatorname{Sym}^jN^*.
\tag{9}
$$

Moreover,

$$
\bigcap_{j\ge1}V_j=0.
\tag{10}
$$

Indeed, at any point $p\in C$, a section in the intersection has germ in $\bigcap_j I_p^jH_p=0$ by the Krull intersection theorem for the Noetherian local ring $\mathcal O_{X,p}$. It vanishes on a neighborhood of $p$ and hence everywhere on the integral variety $X$.

Suppose that $H^0(C,F_j)=0$ for every $j>M$. Equation (9) then makes $V_{M+1}=V_{M+2}=\cdots$, and (10) forces this stable space to be zero. Thus every global section is detected on the actual subscheme defined by $I^{M+1}$, and

$$
\boxed{r\le\sum_{j=1}^{M}h^0(C,F_j).}
\tag{11}
$$

Only injectivity into a finite neighborhood is asserted. No section on that neighborhood is claimed to extend to $X$.

## Semistable calculation

In characteristic zero, tensor products of semistable bundles on a smooth projective curve are semistable. This is stated and proved in the geometric discussion of Bost–Chen, [Theorem 1.1 and Section 1.5](https://chenhuayi.lab.westlake.edu.cn/Recherche/bost_chen.pdf), *Concerning the semistability of tensor products in Arakelov geometry*, J. Math. Pures Appl. 99 (2013), 436–488. Symmetric powers are direct summands of tensor powers in characteristic zero, with the same slope, so they are semistable as well.

For the bundle in (9),

$$
\operatorname{rk}F_j=j+1,\qquad
\mu(F_j)=e-jb=a-(j-1)b.
\tag{12}
$$

Thus $H^0(F_j)=0$ for $j>e/b$. Applying (6) and (11) proves (3).

For $a\ge0$, write $a=qb+s$ with $0\le s<b$. Summing the positive-slope contributions, and adding the rank $q+2$ of the possible zero-slope final layer when $s=0$, gives

$$
\begin{aligned}
\sum_{j\ge1}(j+1)\gamma\bigl(a-(j-1)b\bigr)
&=\sum_{k=0}^{q}(k+2)(a-kb)+\epsilon(q+2)\\
&=\frac{a(q+1)(q+4)}2
-\frac{bq(q+1)(2q+7)}6
+\epsilon(q+2).
\end{aligned}
\tag{13}
$$

When $s=0$, the final term in the displayed sum before the correction is zero, so it is not counted twice. This proves (4), including $a=0$.

## Positive minimum slope

If $N$ is unstable and has positive minimum slope, its Harder–Narasimhan sequence is

$$
0\longrightarrow P\longrightarrow N\longrightarrow Q\longrightarrow0,
\qquad n=\deg P>m=\deg Q>0,
\qquad n+m=2b.
\tag{14}
$$

Both $n$ and $m$ are positive integers. The symmetric-power filtration of the dual sequence gives line-bundle quotients of $F_j$ of degrees

$$
e-in-(j-i)m,\qquad 0\le i\le j.
\tag{15}
$$

Equations (6), (9), and (10) give the more precise finite bound

$$
\boxed{
r\le\sum_{j=1}^{\lfloor e/m\rfloor}
\sum_{i=0}^{j}\gamma\bigl(e-in-(j-i)m\bigr).
}
\tag{16}
$$

The same expression with $n=m=b$ is valid in the semistable case by (3); a line-bundle filtration is not asserted there.

In either case, every relevant slope or line degree is at most $e-j$, because $b\ge1$ in the semistable case and $n,m\ge1$ in (14). The function $\gamma$ is nondecreasing on the integers. Therefore

$$
\begin{aligned}
r
&\le\sum_{j=1}^{e}(j+1)\gamma(e-j)\\
&=\sum_{j=1}^{e-1}(j+1)(e-j)+(e+1)\\
&={e+2\choose3}+1.
\end{aligned}
\tag{17}
$$

This proves (5). If its inequality is violated, the semistable case is impossible because its slope is $b>0$. The unstable Harder–Narasimhan quotient must therefore have degree $m\le0$, as claimed.

## Scope and remaining branch

The result applies to every smooth positive-genus base curve with $g\ge2$ and positive minimum normal slope, irrespective of its generic base multiplicity or any embedded base structure. It is a general obstruction and does not by itself bound the degree of a base component or prove a uniform Hodge bound.

The positivity condition is essential to this argument. If the Harder–Narasimhan quotient has degree $m\le0$, the terms $L\otimes Q^{-j}$ in the symmetric-power filtration have degree $e-jm\ge e$ for all $j$. The slope estimate then gives no cutoff for the actual normal jets. This does not prove that such jets or global sections exist; it identifies the branch left open by the method. For $g=1$, even a semistable normal bundle has slope zero, so the same finite cutoff is unavailable; the [elliptic thickening note](elliptic-base-thickening-vanishing.md) records a different cohomological conclusion in that case.

The semistability statement is used on a smooth curve. This note does not automatically transfer (3) or (5) to a singular integral lci curve by declaring its normal bundle semistable. The regular-immersion filtration and Krull argument still hold for such a curve, but a replacement for the symmetric-power slope and section estimate must be supplied. No claim about formal neighborhoods alone is being substituted for an actual ambient ideal.
