# A projective Chern budget for primitive point divisors

Date: 2026-10-28. Starting state: `54d1800`. Status: new deduction from a simultaneous nef correction, the threefold divisorial-ray length bound, and minimum-selector atomicity; the proof below awaits separate mathematical review. The exceptional surfaces are allowed to be singular and nonnormal. The estimate controls an actual part of the Wilson resolution charge using the original polarization. It is not an absolute bound for that entire charge.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and $H$ an integral nef-big divisor. Put

$$
V=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12}.
\tag{1}
$$

Let $E_1,\ldots,E_n$ be distinct prime divisors, each the exceptional divisor of a primitive crepant divisorial contraction from $X$ to a point. Assume

$$
c_2(X)E_i<0,\qquad H^2E_i>0.
\tag{2}
$$

The second condition holds for every prime when $H$ has the selected small ample model. Write

$$
d_i=E_i^3,\qquad H|_{E_i}\equiv-a_iK_{E_i},\qquad
w_i=2(d_i-6)a_i.
\tag{3}
$$

**Theorem.** The divisors $E_i$ are pairwise disjoint, $d_i\ge7$, $a_i>0$ is rational, and

$$
\boxed{w_i\in2\mathbf Z_{>0},\qquad w_i\ge2.}
\tag{4}
$$

Their common correction

$$
D=H+\sum_i a_iE_i
\tag{5}
$$

is genuinely nef and big, and it satisfies

$$
\boxed{
D^3=V+\sum_i d_i a_i^3,
\qquad
c_2(X)D=c-\sum_iw_i\ge0.
}
\tag{6}
$$

In particular $2n\le c$. If equality $c_2(X)D=0$ occurs, $X$ belongs to the already bounded birational $c_2$-contraction sector. Outside that sector, the remaining pairing is a positive even integer, so

$$
\boxed{\sum_iw_i\le c-2,\qquad n\le\frac{c-2}{2}.}
\tag{7}
$$

Suppose additionally that $r\ge3$ and the actual minimum-selector condition gives

$$
h^0(X,H-E_i)\le1\qquad(1\le i\le n).
\tag{8}
$$

Set

$$
\alpha(r)=\sqrt{1+\frac{8(r-2)}7}-1.
$$

Then every $w_i\ge\alpha(r)$. Outside the bounded sector,

$$
\boxed{
n\le\left\lfloor
\frac{c-2}{\max\{2,\alpha(r)\}}
\right\rfloor.
}
\tag{9}
$$

For a residual minimum with the inherited feedback $c=O(V^{3/4})$, this gives

$$
\boxed{n=O(c/\sqrt V)=O(V^{1/4}).}
\tag{10}
$$

No class is assumed to descend through the Wilson contraction. The nef divisor (5) is constructed on the original smooth source.

## The point-contraction surface

Fix one primitive point contraction $\phi:X\to T$ with prime exceptional divisor $E$. Its relative numerical curve space is one-dimensional. Negativity gives $E\cdot R<0$ on its contracted ray, so $-E$ is $\phi$-ample. Adjunction gives

$$
\omega_E\simeq\mathcal O_E(E),\qquad -K_E\text{ ample}.
\tag{11}
$$

The integral Cartier surface $E$ is therefore Gorenstein del Pezzo. No normality or smoothness assertion about $E$ is needed.

The target has rational singularities, so $R^j\phi_*\mathcal O_X=0$ for $j>0$. Relative Kawamata–Viehweg vanishing also gives $R^j\phi_*\mathcal O_X(-E)=0$. The restriction sequence then implies

$$
H^j(E,\mathcal O_E)=0\quad(j>0),\qquad
\chi(\mathcal O_E)=1.
\tag{12}
$$

Riemann–Roch on smooth $X$, applied to the sequence defining $E$, gives

$$
\boxed{c_2(X)E=12-2E^3.}
\tag{13}
$$

Thus the negative-Chern hypothesis is exactly $d=E^3\ge7$.

Restriction of numerical divisor classes from $X$ to $E$ has one-dimensional image, since every curve of $E$ lies in the same relative ray. Consequently $H|_E\equiv-aK_E$ for rational $a$. The hypothesis $H^2E>0$ and nefness force $a>0$, so $H|_E$ is ample. Both $H$ and $H-E$ are $\phi$-ample. Relative vanishing applied to their restriction sequence gives

$$
H^j(E,H|_E)=0\quad(j>0).
$$

Again using Riemann–Roch on $X$ to compute the difference of the two Euler characteristics, one obtains

$$
\boxed{
h^0(E,H|_E)=1+\frac d2a(a+1).
}
\tag{14}
$$

This derivation remains valid for a singular or nonnormal $E$; it does not invoke a vanishing theorem on the surface itself.

## Integral quantization of the charge

The needed primary length statement is [Shokurov, *Anticanonical boundedness for curves*, Corollary 1 and its stated threefold sharpening, Appendix to arXiv:alg-geom/9401010v2](https://arxiv.org/html/alg-geom/9401010v2). For an extremal divisorial contraction from a threefold with $K_X$ numerically nonpositive over the target, it supplies a contracted rational curve $C$ with

$$
1\le -E\cdot C\le3.
\tag{15}
$$

Here $X$ is smooth, $K_X\equiv0$, and $(X,E)$ is divisorially log terminal near the generic point of $E$, as required in the cited corollary. The numerical definiteness condition holds because $-E$ is relatively ample. Thus this is a direct application of the length statement, not an extension of a Picard-rank diagram theorem.

Since $H\cdot C=a(-E\cdot C)$ is a positive integer, write $a=k/q$ in lowest terms with

$$
q\in\{1,2,3\}.
$$

The integrality in (14) implies that $w=2(d-6)a$ is an even integer. Explicitly:

* For $q=1$, this is immediate.
* For $q=2$, $k$ is odd and $dk(k+2)/8$ is integral, so $8\mid d$. Then $w=(d-6)k$ is even.
* For $q=3$, the integer $dk(k+3)/18$ forces $9\mid d$. Then $w=2(d-6)k/3$ is even.

Since $d\ge7$ and $a>0$, this proves (4) without classifying exceptional del Pezzo surfaces.

## The simultaneous projective correction

Two distinct primitive point divisors cannot meet. Otherwise an irreducible component of their intersection is a curve contracted by both maps, so its nonzero numerical class lies in both distinct extremal rays. This is impossible. This observation is also the argument in [Oguiso–Peternell, *Calabi–Yau threefolds with positive second Chern class*, Proposition 4.1](https://intlpress.com/site/pub/files/_fulltext/journals/cag/1998/0006/0001/CAG-1998-0006-0001-a005.pdf); that proposition's point-contraction statement does not require strict positivity of $c_2$ on the nef cone.

For a curve contained in $E_i$, disjointness and (3) give $D\cdot C=0$. For a curve not contained in any $E_i$, every $E_i\cdot C\ge0$, and $H\cdot C\ge0$. Hence $D$ is nef. It is big because it is the sum of big $H$ and an effective rational divisor.

All mixed products involving distinct $E_i$ vanish. Also

$$
H^2E_i=a_i^2d_i,\qquad HE_i^2=-a_id_i.
$$

Expansion of (5) proves the cubic identity in (6), while (13) proves its Chern identity. Miyaoka nonnegativity for a nef class on the smooth minimal threefold gives the final inequality in (6).

When $H^2P>0$ for every prime $P$, as for the selected small ample model, the correction has no unlisted exceptional prime. Indeed for $P\ne E_i$ one has

$$
D^2P-H^2P=(D+H)(D-H)P\ge0,
$$

because $(D-H)P$ is an effective curve cycle and $D+H$ is nef. Thus $D^2P>0$. A divisible integral multiple of $D$ defines a birational contraction whose exceptional prime divisors are precisely the chosen $E_i$; additional contracted curves cause no change to this prime-divisor statement.

The equality case $c_2(X)D=0$ lies in the inherited [bounded birational $c_2$-contraction sector](nef-reduction.md#the-second-chern-face). Otherwise, $c$ is even by (1) and every $w_i$ is even by (4), so the positive value $c_2(X)D$ is at least two. This proves (7).

## The atomicity improvement

Restriction of sections and (8) give

$$
r-1\le h^0(E_i,H|_{E_i})
=1+\frac{d_i}2a_i(a_i+1).
$$

Put $T=r-2\ge1$. Then

$$
a_i\ge\frac{\sqrt{1+8T/d_i}-1}{2},
$$

so

$$
w_i\ge(d_i-6)\left(\sqrt{1+\frac{8T}{d_i}}-1\right).
\tag{16}
$$

For real $d\ge7$, the expression on the right is increasing in $d$. One can see this without differentiation by rewriting it as

$$
\frac{8T(1-6/d)}{\sqrt{1+8T/d}+1}:
$$

the positive numerator increases and the denominator decreases. Its minimum is therefore attained at $d=7$, giving $w_i\ge\alpha(r)$. Combining this with (4) and (7) proves (9).

Since $r=(2V+c)/12$ and $c\ge0$, the denominator grows at least on the order of $\sqrt V$. More precisely, if $c/V\to0$, then

$$
\alpha(r)=\left(\frac2{\sqrt{21}}+o(1)\right)\sqrt V.
$$

The [existing minimum-selector feedback](normal-selector-feedback.md) has $c=O(V^{3/4})$ in the residual class, so (10) follows. This is a fourth-root bound in the unknown minimum volume, not an absolute bound.

## Complementary charge

The counted primes must be primitive point divisors on the same current smooth source and have negative $c_2$-pairing. The theorem does not bound point-centred primes that become contractible only after other divisorial steps, nonnegative-Chern point divisors, rational-base curve divisors, or the endpoint's non-Cartier class-group defect. No claim is made that every prime in the Wilson resolution inventory meets the present hypotheses.

The new ingredient is the additive projective Chern budget for the stated actual configuration, together with its minimum-selector improvement. The bound still depends on $c$ and $V$; controlling the complementary charge or forcing a bounded global endpoint remains necessary.
