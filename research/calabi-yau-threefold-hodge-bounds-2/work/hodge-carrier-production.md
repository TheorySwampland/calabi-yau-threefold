# A source-preserving Hodge carrier for an arbitrary admissible model

Date: 2026-10-28. Assigned baseline: `8620a6a`. Status: new source-prime noncontraction theorem, exact degree-two kernel description, and a full-Hodge consequence for the actual unequal-weight nodal overlap; pending separate mathematical review. The general carrier theorem does not require a morphism from the admissible model to the source. It does retain the actual small ample model of its trace divisor. No unrestricted Hodge bound is asserted.

## General carrier theorem

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $T$ be any smooth projective threefold birational to $X$. Regard both as models of the same function field, and use the source volume form to choose

$$
K=K_T^\Omega\ge0.
$$

Let $L$ and $A=L-K$ be integral nef-big divisors. Put $\nu=L^3$. Let $H$ be the actual divisor trace of $L$ on $X$, and assume that it has the small ample presentation

$$
f:X\longrightarrow Y_H,\qquad H=f^*H_Y,
\tag{1}
$$

where $H_Y$ is ample Cartier. When the source Euler–Chern inequality is used below, retain the established terminal Gorenstein $K$-trivial target in (1). The source trace is not replaced by a different minimum or an unspecified polarization.

Set $q=1536$. The accepted effective basepoint-free theorem makes $qL$ generated. Let

$$
g:T\longrightarrow Z,
\qquad qL=g^*B
\tag{2}
$$

be its connected ample contraction, with $Z$ normal projective and $B$ ample generated Cartier. The map $g$ is birational because $L$ is big. It is not presumed small.

**Theorem A.** No prime divisor represented on $X$ is contracted by the rational map $X\dashrightarrow Z$.

Let $\mathcal A_Z$ be the prime divisors represented on $Z$ but not on $X$. For a resolution $\widetilde E$ of such a divisor put

$$
P_2(\mathcal A_Z)=\mathbf Q(-1)^{|\mathcal A_Z|},
\qquad
P_3(\mathcal A_Z)=\bigoplus_{E\in\mathcal A_Z}H^1(\widetilde E,\mathbf Q)(-1).
$$

There are noncanonical split injections of pure rational Hodge structures

$$
\boxed{
H^k(X,\mathbf Q)\oplus P_k(\mathcal A_Z)
\hookrightarrow IH^k(Z,\mathbf Q),
\qquad k=2,3.
}
\tag{3}
$$

Thus the full source $H^3$, including its divisor-supported part, is controlled by the specified carrier's intersection cohomology without a positive source-divisor correction. Equation (3) is not an ordinary-cohomology pullback assertion for the unresolved rational map $X\dashrightarrow Z$.

There is also an exact kernel statement for a general smooth $S\in|qL|$. Let

$$
a_T=\#\{\text{prime components of }K\},\qquad
p_L=\#\{\text{prime divisors of }T\text{ contracted by }g\text{ to points}\},
\qquad r_L=a_T-p_L.
\tag{4}
$$

Then $r_L\ge0$, and

$$
\boxed{
\operatorname{im}\bigl[H^2(T)\longrightarrow H^2(S)\bigr]
\simeq H^2(X)\oplus\mathbf Q(-1)^{r_L}.
}
\tag{5}
$$

The splitting is noncanonical, but the restriction map and its kernel below are actual cohomological maps. In particular,

$$
\boxed{
h^{1,1}(X)+r_L
\le2\,417\,113\,856\,\nu+46\,080.
}
\tag{6}
$$

These conclusions apply to arbitrary overlapping or infinitely near modifications when the final two nef-big conditions and the same small trace (1) are present. They do not by themselves bound the target middle intersection cohomology or the source Chern pairing in terms of $\nu$.

## Canonical support identifies the additional primes

Every prime divisor of $X$ is represented on smooth $T$. To see this, take a common smooth resolution

$$
W\xrightarrow{a}X,\qquad W\xrightarrow{b}T.
$$

If a source prime were absent on $T$, its strict transform $E$ on $W$ would be $b$-exceptional but not $a$-exceptional. Its order in the pulled-back source volume form would be zero. On the other hand,

$$
\operatorname{div}_W\Omega=b^*K_T^\Omega+K_{W/T}
$$

has positive coefficient at $E$: the first term is effective and smoothness of $T$ gives positive discrepancy at a $b$-exceptional prime. This is a contradiction.

A prime represented on both models has volume-form order zero. A prime on $T$ exceptional over smooth $X$ has positive order. Consequently,

$$
\boxed{\operatorname{Supp}K
=\{\text{prime divisors on }T\text{ not represented on }X\}.}
\tag{7}
$$

This also makes the divisor trace $H$ unambiguous: its coefficients at every source prime are those of $L$ at the corresponding prime on $T$.

## The full trace system is regular off canonical support

Put

$$
U=T\setminus\operatorname{Supp}K.
$$

For every positive integer $m$, the rational-function section inequalities give

$$
\boxed{
H^0(T,mL)\subseteq H^0(X,mH)
\subseteq H^0(U,mL|_U).
}
\tag{8}
$$

The first inclusion uses the fact that all source primes occur on $T$. For the second, every codimension-one prime of $U$ is a source prime and its $L$-coefficient agrees with the $H$-coefficient. Normality of $U$ extends the resulting rational section over all of $U$.

Choose $m$ sufficiently divisible that $mL$ is generated and $mH_Y$ is very ample. The middle space in (8) generates $mL|_U$, because it contains the generated left-hand subspace. It therefore defines an actual morphism

$$
\boxed{
\psi:U\longrightarrow Y_H,
\qquad \psi^*\mathcal O_{Y_H}(mH_Y)=\mathcal O_U(mL).
}
\tag{9}
$$

On the common birational open it is the composition with $f$. Its image lies in the embedded $Y_H$ because that is the closed image on a dense open. No regularity of the rational map $T\dashrightarrow X$ on all of $T$ is claimed or needed.

## A source prime cannot be contracted by the carrier

Let $\Gamma\subset T$ be an integral complete $L$-null curve not contained in $\operatorname{Supp}K$. Then

$$
0=L\Gamma=A\Gamma+K\Gamma
$$

is a sum of nonnegative numbers. The effective restriction of $K$ to the normalization of $\Gamma$ has degree zero, and therefore has no zero. Hence

$$
\boxed{\Gamma\subset U,\qquad A\Gamma=K\Gamma=0.}
\tag{10}
$$

By (9), $\psi$ contracts $\Gamma$.

Suppose now that a source prime $E$ on $T$ were contracted by $g$ to a curve or a point. It is not a component of $K$. Through a general point of $E\cap U$, a positive-dimensional fibre of $g|_E$ contains a complete integral curve not contained in $K$. Equation (10) applies to this curve. Thus $E\cap U$ is covered by positive-dimensional fibres of $\psi$, and

$$
\dim\psi(E\cap U)\le1.
$$

At the generic point of $E$, however, the source and $T$ divisorial valuations agree. The morphism (9) therefore has the same valuation center as $f$ has for the corresponding source prime. Smallness of $f$ makes that center a divisor, of dimension two. This contradiction proves Theorem A.

Without smallness, the same argument still shows that every source prime contracted by the $L$-carrier is also contracted by the semiample trace. A point-contracted source prime is disjoint from $K$: here $-K|_E=A|_E$ is nef while $K|_E$ is effective, forcing $K|_E=0$. Its trace image is then a point. These statements identify the remaining source kernel when a trace contraction has divisors, rather than silently discarding it.

Applying the already proved [Hodge cancellation theorem](decomposition-support-hodge.md#result) to the actual normal model $Z$, with its positive source-divisor set now empty, proves (3). There is no need to assume that all components of $K$ are exceptional over $Z$; some may remain as divisors in $\mathcal A_Z$.

## The complete degree-two kernel

Choose a general smooth connected $S\in|qL|$ avoiding the finitely many point images of $g$-exceptional divisors. The standard threefold description of

$$
\ker[L\cup-:H^2(T,\mathbf Q)\longrightarrow H^4(T,\mathbf Q)]
$$

is the span of those point-contracted divisor classes. This is the frozen input already used in [the exceptional-charge synthesis](model-production-route.md#a-three-generator-conductor-forces-positive-exceptional-charge). Restriction followed by Gysin is cup product with $qL$. Conversely, each point-contracted divisor is disjoint from $S$. Therefore

$$
\boxed{
\ker[H^2(T)\longrightarrow H^2(S)]
=\operatorname{span}\{[E]:g(E)\text{ is a point}\}.
}
\tag{11}
$$

All these divisors belong to $\operatorname{Supp}K$ by Theorem A.

There is an exact divisor-trace sequence

$$
0\longrightarrow\mathbf Z^{a_T}
\longrightarrow\operatorname{Pic}(T)
\longrightarrow\operatorname{Pic}(X)
\longrightarrow0.
\tag{12}
$$

Indeed every source prime has a strict transform on smooth $T$, so trace is surjective. Its kernel consists of divisors supported on (7). A principal relation among those exceptional primes would trace to the zero divisor on projective normal $X$; its rational function is consequently constant. Thus those classes are independent. Principal divisors are respected because both models have the same function field.

Both smooth varieties have $h^{1,0}=h^{2,0}=0$. Tensoring (12) with $\mathbf Q$ gives the corresponding exact sequence of pure degree-two Hodge structures. The kernel in (11) is a $p_L$-dimensional subspace of its exceptional kernel. Trace therefore factors through the actual restriction image, giving

$$
0\longrightarrow\mathbf Q(-1)^{a_T-p_L}
\longrightarrow\operatorname{im}[H^2(T)\to H^2(S)]
\longrightarrow H^2(X)\longrightarrow0.
\tag{13}
$$

Semisimplicity proves (5). This accounts for every class lost by the carrier, even when old exceptional planes are contracted to points. No decomposition theorem with mod-two coefficients is invoked, and the earlier half-rank isotropy estimate is not imported into this nonsmall carrier.

## A linear Picard bound without a source Chern comparison

Put $\tau=KL^2$, $\sigma=K^2L$, and $\kappa=c_2(T)L$. The [general admissible-model inequalities](direct-hodge-production.md#a-numerical-bound-on-an-arbitrary-admissible-model) give

$$
0\le\tau\le\nu,\qquad
\sigma\ge2\tau-\nu,\qquad
\kappa\le11\nu+\tau+36.
\tag{14}
$$

Nef-big vanishing makes $q(S)=0$. Smooth surface adjunction and Noether's formula give

$$
h^{1,1}(S)
=\frac{4q^3\nu+3q^2\tau-q\sigma+5q\kappa}{6}.
\tag{15}
$$

Substitution of (14) yields

$$
\boxed{
h^{1,1}(S)
\le\frac{4q^3+3q^2+59q}{6}\nu+30q.
}
\tag{16}
$$

Equations (5) and (16), with $q=1536$, prove (6). This bound controls the full source Picard number for every actual admissible model with the stated small trace, without requiring a disjoint-centre presentation or estimating $c_2(X)H$ first.

## The actual unequal-weight nodal overlap

Now impose the main all-crossing hypotheses of [weighted-overlap-production.md](weighted-overlap-production.md#result). Start with its actual point packing $T_0\to X$, then successively blow up the strict transforms of smooth curves $C_i\subset T_0$. The union has only transverse ordinary double intersections and no triple point; every curve meets an old point plane. Retain the final two nef-big divisors $L_T,A_T=L_T-K_T$ and write $\nu=L_T^3$.

Use that note's data on the original components:

$$
t_i=b_i+1,\qquad
q_i=A_{T_0}C_i,\qquad
s_i=\sum_aE_aC_i\ge1,\qquad
n_i=2g(C_i)-2-2s_i.
$$

At every node the final nefness forces the larger weight $u$ to occur before the smaller weight $v$. Its final strict-surface inequalities are

$$
U_i=A_T^2F_i=2t_iq_i-t_i^2n_i-e_i\ge0,
\tag{17}
$$

where the node contributes $v^2$ to the earlier surface's $e_i$ and $2uv-v^2$ to the later surface's $e_j$. These are actual surface restrictions on the final smooth model, with all unequal-weight interactions retained.

The source trace is still $H$, so Theorem A applies whenever its established small ample presentation is available. The same overlap note proves every strict curve-exceptional surface $F_i$ is $L_T$-big. Therefore the only possible divisors contracted by the new carrier are strict transforms of old point planes. Their smooth normalization models are rational.

The degree-three decomposition complement is a subquotient of the $H^1$ of resolutions of the contracted surfaces, by [the frozen support lemma](decomposition-support-hodge.md#the-decomposition-complement). It is zero in this situation. The actual successive curve blowups consequently give the precise Hodge equality

$$
\boxed{
IH^3(Z,\mathbf Q)\simeq H^3(T,\mathbf Q)
\simeq H^3(X,\mathbf Q)
\oplus\bigoplus_iH^1(C_i,\mathbf Q)(-1).
}
\tag{18}
$$

The isomorphism to intersection cohomology is noncanonical. The curve genera are exactly the visible extra middle-cohomology summands; they are not source contributions or unrecorded kernel terms. Nothing identifies $IH^3(Z)$ with ordinary $H^3(Z)$.

## The node correction also pays the source Chern term

For one blowup $\pi':T'\to T''$ along a smooth curve $C$, with exceptional divisor $F$, smooth divisor adjunction and Riemann–Roch give

$$
c_2(T')\pi'^*D=c_2(T'')D+D\cdot C,
\qquad c_2(T')F=-K_{T''}\cdot C.
$$

Thus the actual update $D'=\pi'^*D-bF$ has

$$
\boxed{
c_2(T')D'=c_2(T'')D+D\cdot C+bK_{T''}\cdot C.
}
\tag{19}
$$

In the nodal configuration, each preceding node of weight $u$ subtracts $u-1$ from the moving degree of the later curve and adds one to its current canonical degree. Starting from the point model, whose Chern pairing with its moving class is $c=c_2(X)H$, summation of (19) gives the exact formula

$$
\boxed{
c_2(T)L_T
=c+\sum_i(q_i+2t_is_i)-\sum_{\rm node}(u-v).
}
\tag{20}
$$

The correction cannot simply be omitted. It is controlled by the two final nef surface inequalities. At a node,

$$
u-v\le\frac{v^2}{2u}+\frac{2uv-v^2}{2v}.
$$

Sum this inequality over nodes and use (17):

$$
\sum_{\rm node}(u-v)
\le\sum_i\frac{e_i}{2t_i}
\le\sum_iq_i-\frac12\sum_it_in_i
=\sum_iq_i+\sum_it_i(s_i+1-g(C_i)).
\tag{21}
$$

Equations (20)–(21) prove the new source comparison

$$
\boxed{
c_2(X)H
\le c_2(T)L_T-\sum_it_i\bigl(g(C_i)+s_i-1\bigr)
\le c_2(T)L_T.
}
\tag{22}
$$

The last inequality uses the actual all-crossing hypothesis $s_i\ge1$. It is not asserted for an arbitrary attached rational vertex with $s_i=0$.

Combining (22) with the general admissible inequality in (14) gives

$$
\boxed{c_2(X)H\le12\nu+36.}
\tag{23}
$$

In particular the full weighted genus/contact sum in (22) is at most $12\nu+36-c_2(X)H$. No intermediate nefness during the ordered blowups is used; the input is the final surface inequalities (17).

## Full source Hodge bound for the overlap sector

Apply the accepted intrinsic inequality $e(X)+96c_2(X)H\ge0$ on the original small terminal Gorenstein ample model (1). It gives

$$
s(X)\le2h^{1,1}(X)+48c_2(X)H.
$$

Use (6) and (23). In the actual all-crossing nodal-overlap scope,

$$
\boxed{
s(X)\le4\,834\,228\,288\,\nu+93\,888-2r_L.
}
\tag{24}
$$

Here $r_L\ge0$ is the retained degree-two contribution in (4). In this configuration, every new curve-exceptional prime is visible on the carrier, so $r_L$ is at least the number of curve centres. The weaker bound obtained by omitting $-2r_L$ needs no separate count of which old planes collapse.

This is a direct full-Hodge bound from a genuine unequal-weight overlapping construction. It does not require a small carrier, an unproved source-prime injection, or an upper bound for the original minimum volume. The small trace and both final nef-big conditions remain explicit hypotheses.

## Remaining general kernel and charge

For an arbitrary smooth admissible model with small trace, Theorem A has removed every positive source-divisor correction from the carrier's intersection cohomology, and (6) controls the entire source Picard number linearly in $\nu$. A source middle-Hodge bound still needs either control of $IH^3(Z)$ or a source Chern comparison such as the actual nodal calculation (22).

When the trace ample model itself contracts divisors, those source primes can survive as a genuine carrier correction. The morphism (9) identifies their possible location; it does not eliminate a crepant source inventory by calling it canonical support. The general model theorem therefore does not assert that every admissible pair satisfies the full bound (24).

The all-crossing condition in (22), the nodal/no-triple-point geometry, and the actual ordered smooth blowups are retained. Arbitrary rational attachments, nonnodal crossings, and unrestricted infinitely near centres require their own Chern comparison. No small-$A^3$ bound or unrestricted Calabi–Yau Hodge bound is concluded.
