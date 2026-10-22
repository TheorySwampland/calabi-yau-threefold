# Exceptional normalization and fibre budget

Research date: 2026-10-22. Status: new general deductions, pending separate mathematical review. This note gives uniform divisor, fibre-genus and conductor bounds in the nonnormal exceptional-surface branch. It does not eliminate that branch or bound the primitive cube.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, and let $L$ be a numerically primitive ample line bundle. Set

$$
d=L^3\ge730,\qquad r=h^0(X,L),\qquad
\phi:X\dashrightarrow Y\subset\mathbf P^{r-1}.
$$

The map $\phi$ is birational by [the primitive birationality theorem](primitive-birationality-divisible-dual-span.md). Suppose $B$ is a conductor component of a general member of $|L|$ with $e_B=L\cdot B>2$. The [preceding stable-section argument](primitive-stable-section-exceptional-surface.md) produces a nonnormal prime divisor $P$ containing $B$, contracted by $\phi$ onto a curve $Y_0$, and covered by integral curves $C$ such that

$$
L\cdot C=2,\qquad
C\cap\operatorname{Bs}|L|=\{b\},\qquad
\operatorname{div}(s|_{C^\nu})=2b
\tag{1}
$$

for every nonzero restricted section. Here $b\in B$ varies, and $C$ is smooth at $b$.

Write $P\equiv aL$, let $\nu:S\to P$ be its normalization and put $M=\nu^*L$. Then:

* One has $a\le4$. More generally, if $P_i\equiv a_iL$ are all prime divisors contracted by $\phi$, their coefficients in one nonzero first-jet determinant satisfy $\sum_i m_i a_i\le4$ with $m_i\ge1$.
* There is a morphism $f:S\to T$ with connected fibres, where $T$ is a smooth projective curve, whose general fibre $F$ normalizes the corresponding $C$. It satisfies

    $$
    M\cdot F=2,\qquad p_a(C)\le1,\qquad g(F)\le1.
    \tag{2}
    $$

* There is a unique curve component $H$ of $\nu^{-1}(B)$; it is a section of $f$. Put $k=\deg(H\to B^\nu)$. If $\Delta$ is the conductor divisor on $S$, with its actual multiplicities, then

    $$
    \boxed{\Delta\cdot F=2a-2g(F)+2\le10,
    \qquad 2\le k\le2a-2g(F)+3\le11.}
    \tag{3}
    $$

* The finite map $T\to Y_0^\nu$ has degree

    $$
    \boxed{\delta\le3a\le12.}
    \tag{4}
    $$

* A single $P$ contains at most one complete-base curve whose $L$-degree exceeds two. Consequently the number of conductor components $B$ with $L\cdot B>2$ is at most four.
* The rational map $\phi|_P$ cannot extend at the generic point of $B$. If it did, the remaining vertical and isolated indeterminacy would extend automatically; a quantitative pencil-extension argument would then contradict $\rho(X)=1$. In particular, the case $k=1$ is excluded.

The conductor $\Delta$ of $P$ need not be reduced or define a log-canonical pair. It is distinct from the reduced conductor of the general stable section used to prove (2). The bounds do not identify the normalization fibration with a morphism on $P$.

## A first-jet determinant bounds the exceptional divisor

Choose four sections $s_0,\ldots,s_3$ of $L$ giving a generically finite rational map to $\mathbf P^3$. Such a choice exists by a general linear projection of the three-dimensional image of $\phi$. Their first jets give a determinant section

$$
\sigma=s_0^{(1)}\wedge\cdots\wedge s_3^{(1)}
\in H^0(X,\det J^1(L)).
$$

The exact jet sequence gives

$$
\det J^1(L)=\det(\Omega_X^1\otimes L)\otimes L
=K_X\otimes L^4\simeq L^4.
\tag{5}
$$

On the open set $s_0\ne0$, the determinant is, up to a nonzero local trivialization, $s_0^4$ times the Jacobian of $(s_1/s_0,s_2/s_0,s_3/s_0)$. It is nonzero because the map is generically finite in characteristic zero.

Every prime divisor is outside the base locus at its generic point: two independent sections of a primitive numerical class have no common divisor. If a prime $P_i$ is contracted by $\phi$ to a curve or a point, the differential of the chosen projection has rank at most two along its generic point. Thus $P_i$ is a component of $\operatorname{div}(\sigma)$. Since that effective divisor has numerical class $4L$, primitivity gives

$$
\boxed{\sum_i m_i a_i\le4.}
\tag{6}
$$

In particular, there are at most four contracted prime divisors and each has $a_i\le4$. This calculation does not require the degree-one image $Y$ to be normal.

## The normalization has an actual fibration

Lift the covering family $C$ to curves $C'$ on the normal surface $S$. A general $C'$ avoids $\operatorname{Sing}(S)$. Otherwise, one of its finitely many singular points would belong to every general family member. Its image in $P$ cannot be a base point by (1), since $b$ varies; hence $\phi$ would be regular there and would send all the covering curves to the same point. That contradicts $\dim\phi(P)=1$.

Thus a general $C'$ is a Cartier divisor on $S$. The ample line bundle $M$ satisfies

$$
M^2=ad,\qquad M\cdot C'=2.
$$

Hodge index and movability give

$$
0\le(C')^2\le\frac4{ad}<1.
\tag{7}
$$

The self-intersection is integral, so it is zero. The induced rational map from $S$ to the normalization of $Y_0$, followed by Stein factorization on a resolution, has connected general fibres whose images are the curves $C'$. Any genuine indeterminacy point on $S$ would lie on the images of all general fibres: an exceptional component over that point must map nonconstantly to the parameter curve. Two such Cartier members would then have positive local intersection, contradicting (7). A point of $\operatorname{Sing}(S)$ cannot be such a base point because general $C'$ avoids it. The fibration therefore extends to a morphism

$$
f:S\longrightarrow T
\tag{8}
$$

with connected fibres and $T$ smooth projective. A general fibre $F$ lies in the smooth locus of $S$ and is smooth and integral. The finite birational map $\nu|_F:F\to C$ is the normalization of $C$. In particular, $M\cdot F=2$.

This argument does not assume $H^1(S,\mathcal O_S)=0$. The vanishing $H^1(P,\mathcal O_P)=0$ need not survive normalization.

## A stable section bounds the arithmetic genus

Choose a general $D\in|L|$. Its hyperplane cuts the curve $Y_0$, so it contains members $C$ of the covering family. The incidence of these hyperplanes and family members dominates both parameter spaces; a general such pair $(D,C)$ retains (1). By Kawamata's theorem used in [the preceding note](primitive-stable-section-exceptional-surface.md#stable-section-and-chern-bound), $D$ is integral Gorenstein stable, and Bertini makes it smooth away from the complete base locus.

Let $\bar D\to D$ be its normalization, with reduced conductor $T_D$. Take a minimal log resolution $\pi:Z\to\bar D$, and write $q:Z\to D$ for the composite. The log-Gorenstein classification gives

$$
K_Z+\Gamma=q^*K_D=q^*(L|_D),
\tag{9}
$$

where $\Gamma$ is effective and its support contains the entire inverse image of the nonnormal locus of $D$.

Here is the relevant coefficient check. [Liu–Rollenske, *Geography of Gorenstein stable log surfaces*, §2.2, pp. 6–7](https://arxiv.org/pdf/1307.1999#page=6), describe the normalization pair along its reduced boundary as smooth or as a chain of rational curves joining the two strict boundary branches. Giving each chain component coefficient one makes $(K_Z+\Gamma)\cdot E=0$: for $E^2=-c$, the terms are $(c-2)+(-c+2)=0$. Negative definiteness identifies this with the pullback of the Cartier log canonical class. Away from the boundary, canonical singularities have coefficient zero and simple elliptic or cusp resolutions have effective coefficient-one boundary. Thus (9) supplies the full effective boundary needed here.

The curve $C$ meets the complete base locus only at $b$, and is smooth there. Its strict transform $\widehat C\subset Z$ is isomorphic to $C$. Indeed, all modifications are isomorphisms along $C\setminus\{b\}$, while the proper birational morphism of strict-transform curves is finite near $b$ and the target curve is normal there. Since $b$ belongs to the conductor of $D$, one has

$$
\Gamma\cdot\widehat C\ge1.
\tag{10}
$$

Put $A=q^*(L|_D)$. It is nef and big, with $A^2=d$ and $A\cdot\widehat C=2$. Hence

$$
\widehat C^2\le\frac4d<1,
\qquad\widehat C^2\le0.
$$

Adjunction and (9) now give

$$
2p_a(C)-2
=\widehat C^2+K_Z\cdot\widehat C
=\widehat C^2+2-\Gamma\cdot\widehat C<2.
\tag{11}
$$

The left side is even, proving $p_a(C)\le1$. It also follows that

$$
1\le\Gamma\cdot\widehat C\le4.
\tag{12}
$$

One must not assume that the selected $b=b(D,C)$ is an ordinary double point of $D$ merely because a general $D$ is nodal along a general point of $B$. The incidence condition $C\subset D$ can force the quadratic normal term of $D$ to vanish at $b$. Passing to (9) handles this possibility. The boundary $\Gamma$ in (9) is associated with $D$, not with the exceptional divisor $P$.

## The marked point becomes a section

A general fibre $F$ maps birationally onto $C$, and $C$ is smooth at its unique base point $b$. Thus $F$ meets $\nu^{-1}(B)$ at exactly one point. In characteristic zero, this gives one horizontal reduced curve $H\subset S$ of degree one over $T$. The finite birational map $H\to T$ is an isomorphism, so $H$ is a section of $f$.

There is no other curve component of $\nu^{-1}(B)$. Another horizontal component would meet a general fibre at another point. A vertical component $G$ would satisfy $M\cdot G\le M\cdot F=2$, whereas finiteness of $\nu$ gives

$$
M\cdot G=\deg(G\to B)e_B>2.
$$

This is impossible. The map on the section factors as a finite cover $H\simeq T\to B^\nu$ of degree $k$.

The map of $S$ to $Y_0$ factors through $f$ and a finite map $h:T\to Y_0^\nu$. Let $A_T=h^*\mathcal O_{Y_0}(1)$. Its coordinate sections have no common zero on $T$. Comparing them with the restrictions of the original sections to $S$ gives a global common factor and an effective Cartier divisor $E$ such that

$$
M\simeq f^*A_T+E.
\tag{13}
$$

By (1), the only horizontal part of $E$ is exactly $2H$:

$$
E=2H+V,\qquad V\ge0\text{ vertical}.
\tag{14}
$$

If another complete-base curve $B'\subset P$ had $L\cdot B'>2$, its inverse image could not be vertical by the same degree argument. It would supply another horizontal component of $E$, contradicting (14). This proves uniqueness of the high-degree base component on each $P$. Combining it with (6) bounds the number of high-degree conductor components by four.

## Conductor and covering degree

The exceptional divisor $P$ is Cartier in smooth $X$, hence $S_2$ and Gorenstein. Its normalization conductor is an effective Weil divisor $\Delta$ with its actual multiplicities. The general conductor identity gives

$$
K_S+\Delta=\nu^*K_P\equiv aM.
\tag{15}
$$

This is [Reid, *Nonnormal del Pezzo surfaces*, Proposition 2.3, p. 8](https://arxiv.org/pdf/alg-geom/9404002#page=8); the normalization and dualizing-sheaf statement in §2 is for arbitrary finite normalizations and has no del Pezzo hypothesis. Although $S$ can be singular, a general $F$ avoids its singular points. Restricting (15) to $F$ therefore gives, without a resolution correction,

$$
\Delta\cdot F=2a-(2g(F)-2)\le2a+2\le10.
\tag{16}
$$

At a general point of $H$, the pullback of $\mathcal I_B$ has order one. Otherwise every original section, which lies in $\mathcal I_B^2$ near a general $b$, would restrict to a zero of order at least four on $F$, contrary to (1). Since $H\to B$ is generically étale and $F$ is transverse to the section, the normalization is an immersion on each generic transverse branch of $P$ along $B$. Thus, after an étale extension of the generic point of $B$, that transverse plane curve has $k$ smooth branches.

For a plane curve with smooth branches, the conductor order on one branch is the sum of its intersection multiplicities with the other branches. This follows directly by writing its equation as $\prod_i f_i$ and restricting the dualizing residue to the chosen smooth branch. Each other branch contributes at least one. Therefore the coefficient $m_H$ of $H$ in $\Delta$ satisfies

$$
k-1\le m_H\le\Delta\cdot F.
\tag{17}
$$

Equations (16)–(17) give the upper bound in (3). In the elliptic-fibre case the stronger value is $k\le2a+1\le9$. The lower bound $k\ge2$ is proved below.

For the second covering degree, write $D_0=\deg Y_0$ in its projective span and $\delta=\deg(T\to Y_0^\nu)$. Equations (13)–(14) and ampleness of $M$ give

$$
ad=M^2=M\cdot E+2\delta D_0>2\delta D_0.
\tag{18}
$$

The restriction of $H^0(X,L)$ to $P$ has kernel of dimension at most one. Hence $Y_0$ spans a projective space of dimension at least $r-2$, and the elementary degree bound for a nondegenerate curve gives $D_0\ge r-2$. Riemann–Roch and $c_2(X)\cdot L\ge0$ give $r\ge d/6$. Consequently

$$
\delta<\frac{ad}{2(r-2)}
\le\frac{3ad}{d-12}<3a+1
\qquad(d\ge730,\ a\le4).
\tag{19}
$$

Integrality proves $\delta\le3a\le12$.

## An extension lemma for vertical indeterminacy

Let $Q=\nu_*\mathcal O_S/\mathcal O_P$. The divisor sequence on $X$ and Kodaira vanishing give $H^1(P,\mathcal O_P)=0$. Since $P$ and $S$ are integral and projective, their global regular functions are both $\mathbf C$. The normalization sequence therefore gives

$$
\boxed{H^0(P,Q)=0.}
\tag{20}
$$

We use the following elementary extension lemma. Suppose a rational map $u:P\dashrightarrow Z_0$ to a projective curve lifts to a morphism $\widetilde u:S\to Z_0$. Let $Z\subset P$ be the indeterminacy locus of $u$. If $\widetilde u(\nu^{-1}(Z))$ is finite and (20) holds, then $u$ extends to a morphism on $P$.

To prove the lemma, choose an affine open $V\subset Z_0$ containing that finite image, and put

$$
U=P\setminus\nu\bigl(S\setminus\widetilde u^{-1}(V)\bigr).
$$

Finiteness of $\nu$ makes $U$ open, with $Z\subset U$ and $\widetilde u(\nu^{-1}(U))\subset V$. For each generator of $\mathcal O(V)$, its pullback is regular on $\nu^{-1}(U)$. Its class in $Q(U)$ vanishes on $U\setminus Z$, where the map already descends. Glue that class to zero on $P\setminus Z$. This produces a global section of $Q$, hence zero by (20). Every coordinate function therefore descends to $U$. Their relations descend as well because $\mathcal O_P\hookrightarrow\nu_*\mathcal O_S$ is injective. They define a morphism $U\to V$ agreeing with $u$ away from $Z$, and hence a global extension. The target curve need not be normal, and the proof controls the full structure sheaf, including nonreduced conductor data.

## A descended image map contradicts Picard rank one

Suppose $\phi|_P$ extends to a morphism $P\to Y_0$. Its Stein factorization is

$$
P\xrightarrow{g}T_0\longrightarrow Y_0.
$$

The curve $T_0$ is integral and projective. Leray gives $H^1(T_0,\mathcal O_{T_0})\hookrightarrow H^1(P,\mathcal O_P)=0$, so $p_a(T_0)=0$ and $T_0\simeq\mathbf P^1$. The composition $g\circ\nu$ factors through $f:S\to T$ and a finite map $T\to\mathbf P^1$ of degree $\epsilon$. Its further composition to $Y_0^\nu$ is the map of degree $\delta$ above; therefore

$$
\epsilon\le\delta\le3a.
$$

A general fibre divisor $G$ of $g$ consequently has $L\cdot G=2\epsilon$. Its intersection against the normal divisor of $P$ is bounded by

$$
G\cdot P|_P=2a\epsilon\le6a^2
<\sqrt{a^3d}-1=\sqrt{P^3}-1.
\tag{21}
$$

For the strict inequality, $1\le a\le4$ and $d\ge730$ give

$$
\frac{(6a^2+1)^2}{a^3}
=36a+\frac{12}{a}+\frac1{a^3}
\le157<730\le d.
$$

[Paoletti, Theorem 3.1(i)](https://arxiv.org/pdf/alg-geom/9303005#page=9), applies to the reduced irreducible ample divisor $P$ and (21). It extends $g$ to a nonconstant morphism $X\to\mathbf P^1$, contradicting $\rho(X)=1$. Thus the original image map cannot descend globally to $P$. This criterion concerns a descent of $\phi|_P$; it does not assert the same fibre bound for an unrelated morphism from $P$ to another curve.

Suppose now only that $\phi|_P$ extends at the generic point of $B$. Its indeterminacy has no horizontal curve in the normalization: by (13)–(14), every curve component of its preimage lies in $H$ or in a vertical component of $V$, and the assumed generic extension removes $H$. The remaining curve components are vertical, and the remaining points are finite. Thus their image under the morphism $S\to Y_0$ is finite. The extension lemma makes $\phi|_P$ a global morphism, which was just excluded. Therefore

$$
\boxed{\phi|_P\text{ fails to extend already at the generic point of }B.}
\tag{22}
$$

Finally, if $k=1$, the transverse branch calculation preceding (17) shows that $P$ has one smooth branch along a general point of $B$. The normalization is then an isomorphism there, and its morphism to $Y_0$ descends locally. This contradicts (22), proving $k\ge2$.

## Remaining descent problem

These bounds give an actual finite list of possible numerical coefficients and small covering degrees. They do not bound $d$, the degrees of the remaining conductor curves, or the genera of the parameter curves $T$, $B^\nu$ and $Y_0^\nu$.

The remaining obstruction is now at the generic point of the marked base curve itself: (22) rules out a surviving obstruction supported only on vertical curves or finitely many points. In the normalization-conductor square, descent means compatibility on the full conductor schemes, including their nilpotent structure. The relevant pushout is [Ferrand, *Conducteur, descente et pincement*, Theorem 5.4](https://www.numdam.org/item/BSMF_2003__131_4_553_0.pdf#page=18). Agreement only on the reduced support outside the original base locus does not suffice.

The two finite maps $T\to B^\nu$ and $T\to Y_0^\nu$ encode different identifications: the first arises at the marked base section, while the second governs the rational image away from it. Bounded degrees alone do not supply a common nonconstant quotient. Even the two degree-two subfields $\mathbf C(t^2)$ and $\mathbf C((t-1)^2)$ of $\mathbf C(t)$ have intersection $\mathbf C$: a function in the intersection is invariant under both reflections and hence under a nontrivial translation, which no nonconstant rational function is. This is a function-field obstruction to a descent inference, not a Calabi–Yau example.

The next needed input is therefore geometric compatibility of these identifications and the conductor scheme, or a direct bound that uses the uniformly bounded coefficients and degrees without requiring descent. The normalization fibration and its general smooth fibre must not be substituted for a fibration of $P$ or of $X$.

## Follow-up

The [canonical-volume inequality](primitive-conductor-canonical-volume-bound.md) now excludes every high-degree conductor component when $c_2L\ge2L^3$ and $L^3\ge730$: the total reduced conductor degree is at most two. A surviving high-degree multisheeted branch must have $c_2L\le2L^3-8$. Its compatibility in that remaining range is still open.
