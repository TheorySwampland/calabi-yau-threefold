# Negative-gap normal-section threshold

Date: 2026-10-25. Status: a new extension of the actual source normality theorem to every fixed negative Chern gap, with an explicit fractional threshold, pending separate mathematical review. The argument uses Konno's Albanese theorem with arbitrary positive base genus and retains the full conductor descent. It does not assume that the original degree-one system is free.

The subsequent [all-Chern canonical-section theorem](all-chern-canonical-section-normality.md) removes this numerical threshold by applying vanishing directly to the resolved big moving system. The present note remains an alternate Albanese argument in its stated range; its complementary region is no longer a normality gap for the actual minimum selector.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in a smooth flop class with no nontrivial fibration, and let $H$ be its integral nef-big minimum positive-volume movable selector. Write

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
r=h^0(X,H),\qquad J=\frac{c-2V}{4}=3r-V.
\tag{1}
$$

**Theorem.** Suppose $J\le0$. If

$$
\boxed{V>25(3-J),}
\tag{2}
$$

then a general actual section $S\in|H|$ is normal Du Val and $|2H|$ is base point free. The corresponding general Cartier section on the full-ring ample model is also normal Du Val.

In terms of the original Chern pairing, the sufficient condition is

$$
\boxed{25c>46V+300.}
\tag{3}
$$

The previously established normality theorem covers $J\ge0$. Thus (3) is also a sufficient condition without the separate assumption $J\le0$.

For a fixed integer $d\ge0$, every selector with $J=-d$ and

$$
V>\max\{729,25(d+3)\}
\tag{4}
$$

therefore has the genuine normal-section interface. In particular, failure of that interface in the source range (1) forces $V\le25(d+3)$, rather than being an unrestricted extra hypothesis.

## The actual normalization surface

We retain the source construction in [near-high-Chern quadratic freeness](near-high-chern-quadratic-freeness.md#the-two-additional-chern-values). The construction precedes its numerical use of $J=-2,-1$: it uses minimum-selector birationality, complete canonical restriction and the log-canonical general-member theorem, and does not require that lower bound on $J$.

Let $f:X\to Y$ be the full-ring contraction, $H=f^*A$, and $D_Y\in|A|$ general. The actual pullback $S=f^*D_Y$ and $D_Y$ are integral Gorenstein slc Cartier surfaces, and

$$
H^1(S,\mathcal O_S)=H^1(D_Y,\mathcal O_{D_Y})=0,
\qquad h^0(\omega_S)=h^0(\omega_{D_Y})=r-1.
\tag{5}
$$

The boundary resolution $\rho:T\to D_Y$ satisfies

$$
A_T=\rho^*(A|_{D_Y})=K_T+\Gamma,
\qquad \Gamma\ge0.
\tag{6}
$$

Its complete canonical map is birational and $p_g(T)=r-1$. The equality of geometric genera follows from complete ambient restriction and trace, with the common boundary divided off, as explained in the cited source construction. It is not an equality inferred from the desired normality conclusion.

Let $\mu:T\to\Sigma$ be the smooth minimal model. Put

$$
p=p_g(\Sigma)=r-1,\qquad q=h^1(\Sigma,\mathcal O_\Sigma),
\qquad v=K_\Sigma^2,\qquad P=\mu^*K_\Sigma.
$$

Both $A_T$ and $P$ are nef and big, and

$$
A_T=P+Q,\qquad Q\ge0,\qquad
V=3p+u,\qquad u=3-J\ge3.
\tag{7}
$$

The birational-canonical Castelnuovo bound gives

$$
3p-7\le v\le V,\qquad
0\le\delta:=V-v\le u+7.
\tag{8}
$$

These inequalities alone do not make $\Sigma$ regular. We now exclude its two possible positive-dimensional Albanese images.

## The Albanese image cannot be a surface

Suppose $q>0$. The irregular Castelnuovo inequality gives

$$
v\ge3p+q-7,\qquad q\le u+7.
\tag{9}
$$

If the Albanese image is a surface, [Pardini's Severi inequality](https://arxiv.org/pdf/math/0403170#page=2) gives $v\ge4\chi(\mathcal O_\Sigma)$. Therefore

$$
3p+u\ge4(p-q+1),
\qquad
p\le4q+u-4\le5u+24,
$$

$$
V=3p+u\le16u+72.
\tag{10}
$$

For $u\ge8$, the right side of (10) is at most $25u$, contradicting (2). For $3\le u\le7$, it is at most $184$, contradicting $V\ge730$. Hence the Albanese image is a curve.

## Konno gives a genus-three Albanese pencil

We use the full form of [Konno, *Non-hyperelliptic fibrations of small genus and certain irregular canonical surfaces*, Theorem 6.1, printed p. 590](https://www.numdam.org/item/ASNSP_1993_4_20_4_575_0.pdf#page=17). A canonical surface in that paper means a smooth minimal surface of general type with birational canonical rational map; freeness of its canonical system is not part of the definition. For an irregular such surface whose Albanese image is a curve, the theorem states

$$
v\ge3\chi(\mathcal O_\Sigma)+10(q-1)
=3p+7q-7.
\tag{11}
$$

It also makes the Albanese pencil nonhyperelliptic of genus three whenever

$$
v<\frac{10}{3}\chi(\mathcal O_\Sigma)
+\frac{122}{7}(q-1)
=\frac{10}{3}p+\frac{296}{21}(q-1).
\tag{12}
$$

Both statements allow arbitrary $q\ge1$; there is no elliptic-base hypothesis.

Equation (11) sharpens (8) in the present irregular branch:

$$
\boxed{\delta+7q\le u+7,\qquad \delta\le u.}
\tag{13}
$$

Furthermore, (2) gives $p=(V-u)/3>8u$, so in particular $p>3u$. Thus

$$
v\le3p+u<\frac{10}{3}p
\le\frac{10}{3}p+\frac{296}{21}(q-1).
\tag{14}
$$

Konno's strict condition (12) holds. The Albanese map is consequently a connected-fibre genus-three fibration over a smooth curve $B$ of positive genus. Its pullback to $T$ has a smooth general fibre $F$ satisfying

$$
F^2=0,\qquad PF=4,\qquad a:=A_TF\ge4.
\tag{15}
$$

## The whole boundary is vertical

The Hodge signature applied to $A_T,P,F$, together with $A_TP\le V$, gives

$$
v a^2+16V\le8a(A_TP)\le8aV.
$$

Equivalently,

$$
V(a-4)^2\le\delta a^2\le u a^2.
\tag{16}
$$

The number $a$ is integral. If $a\ge5$, then $a/(a-4)\le5$, so (16) gives $V\le25u$, contrary to (2). Hence

$$
\boxed{a=4,\qquad QF=0.}
\tag{17}
$$

All components of $Q$, including the boundary $\Gamma$, are vertical. To descend the pencil through the normalization resolution, one must also treat the exceptional curves outside $Q$. Let $C_0$ be such a curve. Since $A_TC_0=0$, nefness of $P$ and effectiveness of $Q$ imply $PC_0=QC_0=0$. The resolution argument in [the preceding normality theorem](near-high-chern-quadratic-freeness.md#irregularity-gives-a-vertical-genus-three-pencil) then identifies $C_0$ as a smooth rational $(-2)$-curve outside the exceptional divisor of $\mu$.

The Hodge-index projection to $A_T^\perp$ gives

$$
(FC_0)^2\le\frac{2a^2}{V}=\frac{32}{V}<1.
\tag{18}
$$

Thus $FC_0=0$ as well. Every resolution exception is vertical, so the connected pencil descends to the normalization of $D_Y$. The inverse image of the complete conductor support maps to finitely many points of $B$.

Apply [scheme-theoretic vertical conductor descent](vertical-conductor-pencil-descent.md#scheme-theoretic-conductor-descent). Its vanishing hypothesis is (5), and it uses the actual conductor quotient, including its nilpotent structure. It forces $B\simeq\mathbf P^1$, contradicting the positive genus of the Albanese base. Therefore

$$
\boxed{q(\Sigma)=0.}
\tag{19}
$$

## Normality and the free double

A resolution of the normalization of the actual source divisor $S$ is birational to $T$. It has irregularity zero and geometric genus $r-1$, equal to $h^0(\omega_S)$. The [nef-big conductor normality theorem](nef-big-conductor-normality.md#result) therefore makes $S$ normal Du Val. Its hypotheses concern the actual integral Gorenstein slc divisor in the smooth Calabi–Yau threefold; no smoothness of the first image is inserted.

Normality descends to $D_Y$ by the same Stein-factorization argument as in the earlier source theorem. The identity $K_S=(f|_S)^*K_{D_Y}$ makes the contraction crepant and gives the Du Val conclusion on $Y$.

Finally [the Reider argument](near-high-chern-quadratic-freeness.md#reider-gives-the-free-double) applies on the minimal resolution of $S$. A base point of its doubled canonical system would require an effective divisor with $(KG,G^2)=(0,-1)$ or $(1,0)$, each contrary to adjunction parity. Restriction from $H^0(X,2H)$ onto $H^0(S,2K_S)$ is surjective by nef-big vanishing; away from $S$, the square of its defining section is nonzero. Thus $|2H|$ is free.

This proves (2). Substituting $J=(c-2V)/4$ into $V>25(3-J)$ gives exactly $25c>46V+300$, proving (3).

## Remaining lower-Chern range

The theorem establishes a genuine normal-section interface beyond every fixed negative row, and in the stated fractional region. It does not give an absolute volume bound there by itself: the canonical moving defect can still grow with $-J$. Parameterized almost-theta and pencil estimates must retain that dependence.

The complementary source region remains

$$
25c\le46V+300.
\tag{20}
$$

Neither the disappearance of the original degree-one base nor a minimum-selector property for $2H$ is asserted. The factor $25$ comes from the first possible nonvertical Albanese fibre degree $a=5$ in (16); excluding that possibility outside the displayed threshold would require further geometry.
