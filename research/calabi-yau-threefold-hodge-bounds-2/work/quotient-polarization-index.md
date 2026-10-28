# Polarization character and fixed-curve charge

Date: 2026-10-28. Starting state: `876fc24`. Status: supplementary intersection, character and genus deductions for an actual symplectic involution; pending separate mathematical review. These estimates retain the polarization volume and do not supply an absolute Hodge bound. The stronger very-general canonical-jet production argument is a separate route.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $\tau$ be a nontrivial involution preserving its holomorphic volume form, and let $H$ be an ample line bundle with a chosen $\tau$-linearization. Put

$$
V=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H)=\frac V6+\frac c{12}.
$$

The fixed locus is a disjoint union of smooth curves $C_1,\ldots,C_k$, possibly empty. Write

$$
d_i=HC_i,\qquad g_i=g(C_i),\qquad
\epsilon_i\in\{1,-1\},\qquad
d=\sum_i d_i,\qquad G=\sum_i g_i,
$$

where $\epsilon_i$ is the action on the fibre of $H$ along $C_i$. Then

$$
\boxed{d\le\frac{8V+c}{3},\qquad
G+k\le10d\le\frac{80V+10c}{3}.}
\tag{1}
$$

The genus estimate comes from the actual normal derivatives of eigensections of $8H$. If $V>1$, the constant $10$ can be replaced by $8$, using $6H$. More generally, whenever $mH$ is very ample,

$$
\boxed{g_i-1\le m d_i,\qquad G+k\le(m+2)d.}
\tag{2}
$$

The character data also determine the exact Cartier correction on the crepant quotient resolution. They do not force a primitive invariant $H$ to descend as a Cartier line bundle. A smooth Picard-one quintic below already has both fibre characters.

These assertions do not require that $\tau$ arise from the high-jet canonical field. Consequently they also apply to a fixed symplectic quotient for which no very-general jet presentation has been supplied.

## Local character and descent

A finite-order automorphism is analytically linearizable at a fixed point. The nontrivial derivative of a symplectic involution in dimension three has eigenvalues $(1,-1,-1)$. Its fixed locus is therefore smooth of dimension one. In particular it has neither isolated fixed points nor fixed prime divisors.

Set $T=X/\langle\tau\rangle$. Locally along the image of $C_i$, the quotient is the product of a smooth curve and an $A_1$ surface singularity. A linearized line bundle descends to a Cartier line bundle on $T$ precisely when every stabilizer acts trivially on its fibre. Locally this is the distinction between the trivial module and the nontrivial rank-one reflexive module for the transverse $\mathbf Z/2$ quotient.

Thus the linearization used by an invariant section subsystem has Cartier descent exactly when every $\epsilon_i=1$. Changing the linearization changes all signs simultaneously. The underlying line bundle $H$ admits some Cartier descent if and only if all its fixed-curve characters are equal; when the fixed locus is empty, descent is automatic. An invariant section count alone does not identify the signs.

For the actual finite canonical field, [divisor descent](canonical-field-descent.md#an-actual-finite-model-forces-divisor-descent) supplies an integral Weil divisor $B$ on $T$ with

$$
q^*B\sim H,\qquad 2B\text{ Cartier},\qquad B^3=V/2.
\tag{3}
$$

Choose the linearization for which the descended subsystem is invariant. At $C_i$ with $\epsilon_i=-1$, its local equations are odd in the two normal coordinates and hence vanish along $C_i$. This is a curve base locus, consistent with the absence of a fixed prime divisor.

## Lefschetz trace

The holomorphic fixed-component formula is [Atiyah–Singer, *The index of elliptic operators: III*, §4, formula (4.6)](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf). For completeness, all the terms needed here can be computed in degree one on each curve.

Let $t=c_1(T_{C_i})$ and let $x_1,x_2$ be the formal Chern roots of $N_{C_i/X}$. Adjunction gives $t+x_1+x_2=0$. The local factor for $H^n$ is

$$
\epsilon_i^n e^{nH|_{C_i}}
\frac{\operatorname{td}(C_i)}{(1+e^{-x_1})(1+e^{-x_2})}.
$$

Modulo terms of degree greater than one, the last fraction is $\tfrac14(1+(t+x_1+x_2)/2)=\tfrac14$. Hence, for every integer $n$,

$$
\boxed{L_\tau(H^n)=\frac n4\sum_i\epsilon_i^n d_i.}
\tag{4}
$$

For $n>0$, Kodaira vanishing makes this the trace on $H^0(X,nH)$. In particular,

$$
\dim H^0(X,H)^\pm
=\frac r2\pm\frac18\sum_i\epsilon_i d_i,
\qquad
\operatorname{Tr}(\tau|H^0(X,2H))=d/2.
\tag{5}
$$

The trace of an involution has absolute value at most the vector-space dimension. Applying this at $2H$, where $h^0(X,2H)=4V/3+c/6$, proves the first inequality in (1).

The exterior-power formula makes the limitation of this calculation explicit. Put

$$
d_n=\sum_i\epsilon_i^n d_i,\qquad
a_n=\sum_i\epsilon_i^n(g_i-1).
$$

Then the same expansion gives

| Bundle | Equivariant Euler characteristic |
| --- | --- |
| $H^n$ | $nd_n/4$ |
| $\Omega_X^1\otimes H^n$ | $-nd_n/4+a_n$ |
| $\Omega_X^2\otimes H^n$ | $-nd_n/4-a_n$ |
| $\Omega_X^3\otimes H^n$ | $nd_n/4$ |

If $\rho(X)=1$, the $n=0$ row for $\Omega_X^1$ yields

$$
\operatorname{Tr}(\tau|H^{2,1}(X))=G-k+1.
\tag{6}
$$

This is the usual fixed-curve Hodge identity. The twisted rows are alternating traces; they cannot be replaced by dimensions of sections without the appropriate higher-cohomology vanishing. Formula (4) itself has no genus term, because adjunction cancels it exactly.

## Normal derivative bounds the genus

Suppose $mH$ is very ample. At a fixed curve $C_i$, every section in the eigenspace opposite to the fibre character $\epsilon_i^m$ vanishes on $C_i$. Its first normal derivative is consequently a section of

$$
N_{C_i/X}^*\otimes mH|_{C_i}.
\tag{7}
$$

Very ampleness separates tangent vectors. Projecting the first-jet evaluation to the opposite eigenspace shows that these derivatives generate the rank-two bundle (7). Its determinant is

$$
K_{C_i}^{-1}\otimes 2mH|_{C_i},
$$

of degree $2m d_i-2g_i+2$. A generated line bundle has nonnegative degree, proving $g_i-1\le m d_i$. In fact generic rank two of the normal-derivative map already suffices: two generically independent derivatives have a nonzero wedge in this determinant line bundle.

Since $H$ is integral and ample, $d_i\ge1$, so $k\le d$. Summing the genus inequality gives $G+k\le m d+2k\le(m+2)d$.

[Gallego–Purnaprajna, *Very Ampleness and Higher Syzygies for Algebraic Surfaces and Calabi–Yau Threefolds*, version 3, Part 2, Corollary 1.10, printed p. 38](https://arxiv.org/pdf/alg-geom/9703036v3#page=38), makes $8H$ very ample, and makes $6H$ very ample when $H^3>1$. These are ample-source statements; a merely nef-big selector on a contracted model is not substituted into this argument. Equations (1)–(2) follow.

If $H$ itself is very ample, there is a second improvement. Each eigensystem has no base point outside the fixed locus: otherwise the complete embedding would send a nonfixed point into one projective eigenspace, making its image fixed. Hence neither eigensystem has a fixed prime divisor. Two general opposite-character sections meet properly and their intersection contains the corresponding fixed curves. Intersecting with $H$ gives $\sum_{\epsilon_i=1}d_i\le V$ and $\sum_{\epsilon_i=-1}d_i\le V$. Thus

$$
\boxed{H\text{ very ample}\quad\Longrightarrow\quad d\le2V,\qquad G+k\le6V.}
\tag{2a}
$$

## Exact correction on the resolution

Blow up all fixed curves, $b:W\to X$, with exceptional divisors $F_i$. The lifted involution fixes each $F_i$ pointwise. Its quotient $p:W\to Z$ is smooth, and $r:Z\to T$ is the projective crepant resolution of the transverse $A_1$ singularity. Let $E_i=r^{-1}(q(C_i))$. Thus

$$
p^*E_i=2F_i,\qquad E_i\simeq\mathbf P(N_{C_i/X}),\qquad K_Z\sim0.
$$

For the divisor in (3), set $P=r^*B$. The pointwise character determines its fractional exceptional coefficient. If $I_-=\{i:\epsilon_i=-1\}$ and $E_-=\sum_{i\in I_-}E_i$, then

$$
\boxed{D:=\lfloor P\rfloor=P-\tfrac12E_-}
\tag{8}
$$

is integral Cartier. Indeed, along $F_i$ the order of an invariant local equation of $q^*B$ has parity $0$ or $1$ according to $\epsilon_i$; its coefficient along $E_i$ is half that order. This calculation uses the actual linearization, not just the bound on the Cartier index.

The blowup intersection formula gives

$$
\boxed{P^3=V/2,\qquad P^2E_i=0,\qquad
PE_i^2=-2d_i,\qquad E_i^3=8(1-g_i).}
\tag{9}
$$

For example, $b^*H\,F_i^2=-d_i$ and $F_i^3=-\deg N_{C_i/X}=2-2g_i$; pullback under the degree-two map $p$ gives (9). Distinct exceptional divisors are disjoint.

There are equally precise Chern identities:

$$
\boxed{c_2(Z)P=\frac{c+3d}{2},\qquad
c_2(Z)E_i=4(g_i-1).}
\tag{10}
$$

For the first identity, $2nP$ is nef-big Cartier and its sections are the invariant sections of $2nH$. Apply vanishing, Riemann–Roch and (4), then compare the coefficients of $n$. For the second, adjunction and Riemann–Roch give $c_2(Z)E_i=12\chi(\mathcal O_{E_i})-2E_i^3$, and the ruled surface has $\chi(\mathcal O_{E_i})=1-g_i$.

Write $d_-=\sum_{I_-}d_i$, $G_-=\sum_{I_-}g_i$, and $k_-=|I_-|$. Equations (8)–(10) yield

$$
\boxed{
D^3=\frac V2-\frac32d_-+G_--k_-,\qquad
c_2(Z)D=\frac{c+3d}{2}-2(G_--k_-).
}
\tag{11}
$$

The genus terms cancel again in Riemann–Roch:

$$
\chi(Z,D)=\frac r2+\frac{d-2d_-}{8}.
\tag{12}
$$

These formulas do not assert that $D$ is nef or that its raw cube is its volume. They isolate the correction that is absent if one replaces the Weil polarization by a Cartier polarization without checking its fibre character.

## Mixed character occurs on a primitive ample class

A single familiar example is enough to rule out automatic Cartier descent. Let $X\subset\mathbf P^4$ be a general smooth invariant quintic for

$$
\tau[x_0:x_1:x_2:x_3:x_4]=[-x_0:-x_1:x_2:x_3:x_4].
$$

Its invariant equation vanishes identically on the fixed line $\mathbf P^1=\{x_2=x_3=x_4=0\}$. A general choice is smooth along that line: its three normal derivatives are general binary quartics with no common zero. On the fixed plane $\mathbf P^2=\{x_0=x_1=0\}$ it cuts a smooth plane quintic, and away from these loci ordinary Bertini gives smoothness. The determinant of the ambient involution and its action on the defining equation are both $1$, so it preserves the residue volume form.

Lefschetz gives $\operatorname{Pic}(X)=\mathbf ZH$ for $H=\mathcal O_X(1)$. The two fixed curves are the line and the plane quintic. Their $H$-fibre characters are opposite. Changing the linearization exchanges the signs and cannot make both positive. Thus the primitive ample $H$ admits no Cartier descent to $T$.

This example is used only to separate invariance from Cartier descent. Its degree is five, and its invariant first subsystem has two-dimensional image; it is not a counterexample to the large-volume, three-dimensional high-jet production argument.

## Scope

The fixed-curve geometry now has an explicit polarization-dependent charge bound, and every character contribution to the rounded quotient divisor has an exact cubic and Chern value. The bounds still grow with $V$, and none forces the stabilizer characters to coincide. The very-general jet packing route uses extra information absent here: the prescribed points remain very general on one of finitely many polarized quotient models. Its volume exclusion should not be replaced by these weaker character counts.
