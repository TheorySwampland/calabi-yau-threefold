# Nonsquare primitive flat factor bound

## Status

New exploration result, 2026-10-14; complete argument below, pending human or separately commissioned review. This note gives a conditional bound on the larger residual rank of an ordinary expected determinantal Calabi–Yau threefold in terms of its smaller residual rank. It uses simple connectivity, a primitive hyperplane generator of the Picard group, and linear normality. It does not settle unrestricted Calabi–Yau boundedness.

## Theorem

Let $E\to F$ be a map of algebraic vector bundles on $\mathbf P^N$, whose entire rank-$k$ degeneracy scheme $X$ is a smooth connected Calabi–Yau threefold of expected codimension. Write

$$
a=\operatorname{rk}E-k,\qquad b=\operatorname{rk}F-k,\qquad ab=N-3,
$$

and transpose the presentation if necessary so that $b>a$. Assume that $X$ is simply connected, that

$$
\operatorname{Pic}(X)=\mathbf Z[H],\qquad H=\mathcal O_X(1),
$$

and that the embedding is nondegenerate and linearly normal. Then

$$
\boxed{a\ge3\quad\Longrightarrow\quad b<100a(a+1).}
\tag{1}
$$

The constant is deliberately coarse. For every fixed $a\ge3$, this bounds both the residual rank $b$ and the ambient dimension $N=ab+3$. It leaves the cases $a=1,2$ uncontrolled and does not bound $a$ itself.

## Normal factor

Put

$$
c=ab,\qquad n=c+4=N+1,\qquad d=\int_XH^3,\qquad q=\int_Xc_2(X)H.
$$

The whole smooth expected-locus assumption gives constant rank $k$ along $X$. Thus the bundles

$$
U=\ker(E|_X\to F|_X)^*,\qquad V=\operatorname{coker}(E|_X\to F|_X)
$$

have ranks $a,b$ and satisfy

$$
N_{X/\mathbf P^N}=U\otimes V,\qquad [V]-[U^*]=[F-E]|_X.
\tag{2}
$$

Write $c_1(U)=sH$ and $c_1(V)=tH$, where $s,t\in\mathbf Z$. Adjunction gives

$$
bs+at=ab+4.
\tag{3}
$$

Use formal determinant normalization

$$
U_0=U(-sH/a),\qquad V_0=V(-tH/b),\qquad \tau=\frac4{ab}.
$$

No root of a line bundle on $X$ is assumed to exist. The Euler sequence and the normal sequence show that $N_{X/\mathbf P^N}(-1)$ is globally generated, hence nef, and (3) gives

$$
N_{X/\mathbf P^N}(-1)=U_0\otimes V_0(\tau H).
\tag{4}
$$

Both rationally twisted bundles $U_0(\tau H)$ and $V_0(\tau H)$ are nef. Indeed, on any smooth projective curve mapping to $X$, each determinant-normalized factor has degree zero and minimum Harder–Narasimhan slope at most zero. Minimum slopes of tensor products add in characteristic zero. Nefness of (4) therefore bounds the minimum slope of each normalized factor below by $-\tau\deg H$.

Set

$$
\xi=\frac{\int_X\operatorname{ch}_2(U_0)H}{d}.
$$

Since $c_1(U_0(\tau H))=4H/b$, the two degree-two nef Schur inequalities give

$$
-\frac8{b^2}\left(1+\frac1a\right)
\le\xi\le
\frac8{b^2}\left(1-\frac1a\right).
\tag{5}
$$

For completeness, if $R=U_0(\tau H)$, then $0\le c_2(R)H\le c_1(R)^2H$, so $|\operatorname{ch}_2(R)H|\le8d/b^2$. Subtracting the twist contribution $a\tau^2d/2=8d/(ab^2)$ yields (5). These normalized-nef calculations also appear in [Nonsquare adjacent rank bound](nonsquare-adjacent-rank-bound.md).

## Slope lattice

If

$$
b>4(a-1),
\tag{6}
$$

then $U$ is $H$-slope-semistable. To prove this, suppose otherwise and let $Q$ be its last Harder–Narasimhan quotient, of rank $r\le a-1$. Write $c_1(Q)=jH$, with $j\in\mathbf Z$. Its normalized slope is negative, and integrality gives

$$
\mu_H(Q)-\mu_H(U)
=\frac{aj-rs}{ar}d
\le-\frac{d}{ar}
\le-\frac{d}{a(a-1)}.
\tag{7}
$$

On the other hand, nefness of $U_0(\tau H)$ gives

$$
\mu_H(Q)-\mu_H(U)\ge-\frac{4d}{ab}.
\tag{8}
$$

One can read this inequality on a sufficiently general complete-intersection curve avoiding the non-locally-free locus of $Q$, where the rationally twisted quotient is nef. Equations (7) and (8) contradict (6). This proves semistability.

Define the integral discriminant pairing

$$
D_U=\int_X\left(2a c_2(U)-(a-1)c_1(U)^2\right)H
=-2a\xi d\in\mathbf Z.
\tag{9}
$$

Bogomolov’s inequality gives $D_U\ge0$ whenever (6) holds. Combining this with (5) gives

$$
0\le D_U\le\frac{16(a+1)d}{b^2}.
\tag{10}
$$

## Degree and discriminant

Kodaira vanishing, Riemann–Roch, and linear normality give

$$
ab+4=h^0(X,\mathcal O_X(H))=\frac d6+\frac q{12}.
\tag{11}
$$

Here $q>0$. A Ricci-flat Kähler metric in the class $H$ exists by [Yau’s theorem](https://doi.org/10.1002/cpa.3160310304), and the Chern–Weil formula expresses $q$ as a positive multiple of its total squared curvature. Equality would make the metric flat; a positive-dimensional compact flat manifold cannot be simply connected. In particular,

$$
d<6(ab+4).
\tag{12}
$$

Suppose now that $a\ge3$ and $b\ge100a(a+1)$. Condition (6) holds, and (10)–(12) imply

$$
0\le D_U
<\frac{96(a+1)(ab+4)}{b^2}
\le\frac{24}{25}+\frac{384}{10000a^2(a+1)}
\le\frac{1802}{1875}<1.
\tag{13}
$$

Since $D_U$ is an integer, it vanishes.

## Flat factor

Semistability and $D_U=0$ imply that $\operatorname{End}(U)$ is nef by [Fulger–Langer, Theorem 1.1](https://arxiv.org/pdf/2112.14929). The bundle is self-dual, so it is numerically flat. A numerically flat bundle has a filtration by vector subbundles with Hermitian-flat quotients; this is the Demailly–Peternell–Schneider theorem, stated with its exact attribution in [Druel, Theorem 2.3](https://druel.perso.math.cnrs.fr/textes/fol_proj_flat.pdf).

Simple connectivity makes every Hermitian-flat quotient trivial. Since $H^1(X,\mathcal O_X)=0$, all extensions between these trivial quotients split. Hence

$$
\operatorname{End}(U)\simeq\mathcal O_X^{\oplus a^2}.
\tag{14}
$$

This implies $U\simeq L^{\oplus a}$ for a line bundle $L$. Explicitly, evaluation identifies the algebra of global endomorphisms with the full matrix algebra in any fiber: (14) makes evaluation a vector-space isomorphism, and composition is preserved. Global matrix units therefore split $U$ into isomorphic rank-one subbundles. As $\operatorname{Pic}(X)=\mathbf Z[H]$, write $L=\mathcal O_X(\lambda H)$ with $\lambda\in\mathbf Z$.

Substituting $s=a\lambda$ in (3) now gives

$$
a(b\lambda+t)=ab+4,
\qquad\text{so}\qquad a\mid4.
\tag{15}
$$

Under $a\ge3$, the only remaining possibility is $a=4$.

## Rank four

Suppose $a=4$ and $U=\mathcal O_X(\lambda H)^{\oplus4}$. Set

$$
W=V((\lambda-1)H).
$$

Then

$$
N_{X/\mathbf P^N}(-1)=W^{\oplus4},\qquad \operatorname{rk}W=b,\qquad c_1(W)=H.
\tag{16}
$$

In particular $W$ is globally generated. The second identity in (2) also gives an integral ambient $K$-class restricting to $[W]$:

$$
[W]=\left[(F-E)(\lambda-1)+4\mathcal O_{\mathbf P^N}(-1)\right]\big|_X.
\tag{17}
$$

Consequently

$$
c_2(W)=mH^2\qquad\text{for some }m\in\mathbf Z.
\tag{18}
$$

The normal sequence, (16), and $N+1=4b+4$ give

$$
c_2(X)=4H^2-4c_2(W),\qquad \frac qd=4-4m.
\tag{19}
$$

Nefness of $W$ gives $m\ge0$, while $q>0$ gives $m<1$. Thus $m=0$.

Choose $b-1$ general global sections of $W$. Their rank-drop scheme is either empty or a codimension-two effective scheme with cycle class $c_2(W)$. Global generation ensures the expected transversality, and the deeper rank stratum has expected codimension six and is empty on the threefold. Since $c_2(W)H=0$, the codimension-two scheme must also be empty. The sections therefore yield an exact sequence of vector bundles

$$
0\longrightarrow\mathcal O_X^{\oplus(b-1)}
\longrightarrow W
\longrightarrow\mathcal O_X(H)
\longrightarrow0.
\tag{20}
$$

It splits because

$$
\operatorname{Ext}^1(\mathcal O_X(H),\mathcal O_X)
=H^1(X,\mathcal O_X(-H))
=H^2(X,\mathcal O_X(H))^*=0
$$

by Serre duality and Kodaira vanishing. Since $b>4$, (20) implies $H^0(X,W^*)\ne0$, hence

$$
H^0\bigl(X,N_{X/\mathbf P^N}^*(1)\bigr)\ne0.
\tag{21}
$$

This contradicts nondegeneracy. Indeed, the conormal sequence injects $N^*(1)$ into $\Omega^1_{\mathbf P^N}(1)|_X$, and the restricted Euler sequence identifies

$$
H^0\bigl(X,\Omega^1_{\mathbf P^N}(1)|_X\bigr)
=\ker\!\left(H^0(\mathbf P^N,\mathcal O(1))\longrightarrow H^0(X,\mathcal O_X(H))\right)=0.
\tag{22}
$$

Thus $a=4$ is also impossible once $D_U=0$. Equation (13) proves (1).

## Scope

The new input is the combination of the primitive slope lattice, the linear-normality degree bound, and the integral discriminant. It turns the $O(b^{-2})$ normalized second-Chern estimate into exact vanishing when $b$ is sufficiently large compared with $a^2$. The rank-four exclusion additionally uses the integral ambient $K$-class (17); nefness alone does not give the integer $m$ in (18).

Simple connectivity cannot simply be replaced by finiteness of the fundamental group in the splitting argument: a finite group can have nontrivial linear or projective monodromy, and a line-bundle factor on the universal cover need not descend to $X$. No such replacement is asserted here. Linear normality is used in (11), while primitivity and the full Picard-group hypothesis are used in (7), (15), and (17). The theorem gives a conditional exclusion of very unequal residual ranks, rather than an absolute bound for all determinantal formats.

## Residual rank two

There is a further necessary numerical restriction under the same geometric hypotheses when $a=2$ and $b\ge600$. The preceding semistability argument applies because $b>4$. Its integral discriminant estimate is

$$
|D_U|\le\frac{288(2b+4)}{b^2}
\le\frac{602}{625}<1,
$$

so $D_U=0$ and the same splitting argument gives $U=L^{\oplus2}$. Set $W=V\otimes L(-1)$. Then $W$ is globally generated, $N(-1)=W^{\oplus2}$, and $c_1(W)=2H$. The same integral ambient $K$-class construction as in (17) gives integers $\ell,m$ such that

$$
c_2(W)=\ell H^2,\qquad c_3(W)=mH^3.
\tag{23}
$$

The normal Chern identities yield

$$
\frac qd=6-2\ell,\qquad
\frac ed=-16+8\ell-2m.
\tag{24}
$$

Here $e=\chi_{\mathrm{top}}(X)$. Since $q>0$ and $W$ is nef, initially $\ell\in\{0,1,2\}$. The case $\ell=0$ is excluded exactly as in the rank-four argument: $b-1$ general sections give a split extension of $\mathcal O_X(2H)$ by a trivial bundle, contradicting (22).

Ambient $K$-theory also forces $m$ to be even. For an integral ambient $K$-class, its third-character coefficient minus one sixth of its first-character coefficient is an integer, by the congruence $r^3\equiv r\pmod6$ for line-bundle twists. Applied to $W$, this reads

$$
\frac{8-6\ell+3m}{6}-\frac26
=1-\ell+\frac m2\in\mathbf Z.
\tag{25}
$$

The Khovanskii–Teissier inequality on $\mathbf P(W)$ gives a sharper constraint than the degree-three Schur inequalities alone. Let $z=c_1(\mathcal O_{\mathbf P(W)}(1))$ and let $h$ be the pullback of $H$. Both are nef. The first four Segre intersection numbers are

$$
\int z^{b-1}h^3=d,\quad
\int z^b h^2=2d,\quad
\int z^{b+1}h=(4-\ell)d,\quad
\int z^{b+2}=(8-4\ell+m)d.
$$

Log-concavity of these mixed intersections implies

$$
(4-\ell)^2\ge2(8-4\ell+m),
\qquad\text{hence}\qquad 2m\le\ell^2.
\tag{26}
$$

Together with $m\ge0$ and (25), the only remaining pairs are $(\ell,m)=(1,0),(2,0),(2,2)$.

The pair $(1,0)$ is also impossible. Since $c_3(W)=0$, $b-2$ general sections of the globally generated bundle $W$ are everywhere independent; their expected codimension-three degeneracy scheme has zero degree and is empty. They give a rank-two globally generated quotient $Q$ with $c_1(Q)=2H$ and $c_2(Q)=H^2$. This $Q$ is slope-semistable. Otherwise its saturated destabilizing line subsheaf has the form $\mathcal O_X(kH)$ with $k\ge2$, and its rank-one quotient has the form $\mathcal I_Z((2-k)H)$. Global generation forces $k\le2$; for $k=2$ it forces $Z$ empty. The resulting extension of $\mathcal O_X$ by $\mathcal O_X(2H)$ splits by Kodaira vanishing, contradicting $c_2(Q)=H^2$. Thus $Q$ is semistable with zero discriminant. Simple connectivity and the previous flatness argument give $Q=\mathcal O_X(H)^{\oplus2}$. The extension

$$
0\longrightarrow\mathcal O_X^{\oplus(b-2)}\longrightarrow W
\longrightarrow Q\longrightarrow0
$$

then splits because $H^1(X,\mathcal O_X(-H))=0$. Again $W$ has a trivial quotient, contradicting (22).

Consequently only the following necessary numerical possibilities remain for $a=2$, $b\ge600$:

| $(\ell,m)$ | $d=H^3$ | $q=c_2(X)H$ | $e$ | $(h^{1,1},h^{2,1})$ |
| --- | --- | --- | --- | --- |
| $(2,0)$ | $6b+12$ | $2d$ | $0$ | $(1,1)$ |
| $(2,2)$ | $6b+12$ | $2d$ | $-4d$ | $(1,12b+25)$ |

The degree follows from linear normality and Riemann–Roch, $2b+4=d/6+q/12$. These are necessary data, not existence claims. The first possibility cannot produce unbounded Hodge numbers. The second is the sole remaining growing numerical possibility in this large-$b$, rank-two, conditional regime; it also attains equality in (26). No bound on $b$ or geometric realization of that possibility is proved here.
