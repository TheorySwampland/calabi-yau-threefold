# Minimum-volume Castelnuovo descent

Date: 2026-10-23. Status: new synthesis transferring the accepted primitive conductor and surface-pencil arguments to an arbitrary Picard rank. The new interfaces are canonical Bertini on the singular ample model, lifting of the complete canonical subsystem, and pullback of the descended pencil to an integral Cartier section of the smooth threefold. No smoothness of the ample model is assumed.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold such that no smooth flop model admits a nontrivial fibration. Let $L$ be a nef endpoint of a nonzero integral movable class of minimum positive volume, and put

$$
V=L^3\ge730,\qquad c=c_2(X)L,\qquad
r=h^0(X,L)=\frac{2V+c}{12}.
\tag{1}
$$

The accepted minimum-volume and section-preserving replacement arguments give that $|L|$ has no fixed divisor and defines a birational rational map. Let

$$
f:X\longrightarrow Z,\qquad L=f^*H
\tag{2}
$$

be its full-section-ring contraction, where $Z$ is Gorenstein canonical with $K_Z\sim0$, and $H$ is ample Cartier. Let $D\in|H|$ be general. Write $T_D$ for its reduced nonnormal locus and $e=H\cdot T_D$. Then

$$
\boxed{c\le2V+32.}
\tag{3}
$$

In the range $c\ge2V$, let $\Sigma$ be the smooth minimal model of the boundary resolution of $D$, and put

$$
p=p_g(\Sigma),\quad v=K_\Sigma^2,\quad
j=\frac{c-2V}{4},\quad \delta=V-v.
$$

The full refinement is

$$
\boxed{p=r-1,\quad q(\Sigma)=0,\quad
v\ge3p-5,\quad j+\delta\le8,\quad e\le2.}
\tag{4}
$$

The surface $\Sigma$ has no morphism to a curve with connected general fibre of genus at most four. If $v=3p-5$, its canonical system is not base point free. The conductor alternatives are:

| Reduced conductor degree on $Z$ | Necessary condition |
| --- | --- |
| $e=0$ | $D$ is Du Val and $\delta=0$ |
| $e=1$ | $\delta\ge4$ and $c-2V\le16$ |
| $e=2$ | $c=2V$, $\delta=8$, $v=3p-5$, and $|K_\Sigma|$ is not free |

In the last row the reduced effective isotropic boundary of the primitive theorem also persists. These are structural restrictions; they do not give an absolute upper bound for $V$.

The proof in fact applies to any integral nef big $L$ with no fixed divisor and birational complete map on a nonfibred smooth flop class, once $V\ge730$. Minimum volume supplies these complete-system hypotheses through [minimum-volume-birationality.md](minimum-volume-birationality.md) and [section-preserving-volume-replacement.md](section-preserving-volume-replacement.md).

## The singular ample model and its general section

The Cartier descent (2), its crepancy, and the section identities

$$
H^0(X,nL)=H^0(Z,nH)\qquad(n\ge0)
\tag{5}
$$

are established in [degree-one-normalization-base-obstruction.md](degree-one-normalization-base-obstruction.md#the-full-ring-cartier-model), using Liu's Lemma 2.1(2). In particular, $Z$ is the full-ring model, not the normalization of the degree-one image.

Canonical singularities are rational, so $R^if_*\mathcal O_X=0$ for $i>0$ and $H^1(Z,\mathcal O_Z)=H^1(X,\mathcal O_X)=0$. The first complete map of $H$ is birational by (5). It has no fixed prime, since such a prime would have a fixed strict transform in $|L|$. Bertini irreducibility for a system with a three-dimensional birational image therefore makes a general $D$ reduced and integral. The ample canonical-Calabi–Yau theorem of Kawamata used in the same note makes $(Z,D)$ log canonical. Adjunction makes $D$ a Gorenstein stable surface, with

$$
K_D=H|_D,\quad K_D^2=V,\quad
h^0(D,\omega_D)=r-1,\quad H^1(D,\mathcal O_D)=0.
\tag{6}
$$

For the section identity use $0\to\mathcal O_Z\to\mathcal O_Z(H)\to\omega_D\to0$. For the final vanishing use $0\to\mathcal O_Z(-H)\to\mathcal O_Z\to\mathcal O_D\to0$, Serre duality on the Gorenstein threefold, and Kawamata–Viehweg vanishing for $H$.

The additional general-member fact required here is

$$
\boxed{D\text{ has only Du Val singularities on }
Z\setminus\operatorname{Bs}|H|.}
\tag{7}
$$

We prove it while retaining the singular ambient variety. Put $U=Z\setminus\operatorname{Bs}|H|$. On $U$ the system is base point free. Since $Z$ is normal of dimension three, its singular locus has dimension at most one. A general section contains no singular-curve component meeting $U$: the subsystem is free there, so containing that component is a proper linear condition. Bertini on the smooth locus makes $D\cap U$ regular in codimension one. It is Cohen–Macaulay, being Cartier in the Cohen–Macaulay $Z$, and is therefore normal.

Choose a resolution $\pi:W\to Z$ which resolves the complete base ideal and has a simple normal crossing exceptional divisor. On $\pi^{-1}U$ the pulled-back system has no fixed part. A general strict member $D_W$ is smooth there and transverse to the exceptional divisor. Since $Z$ is canonical,

$$
K_W=\pi^*K_Z+\sum_i a_iE_i,\qquad a_i\ge0.
$$

A general $D$ contains none of the finitely many exceptional centres on $U$. Thus on this open set $\pi^*D=D_W$, and adjunction gives

$$
K_{D_W}=\pi_D^*K_D+\sum_i a_i(E_i|_{D_W}).
\tag{8}
$$

Each nonempty divisor on the right is exceptional over $D\cap U$, with nonnegative coefficient. Hence $D\cap U$ is canonical. A Gorenstein canonical surface is Du Val, proving (7). This needs neither smoothness of $Z$ nor a local product description of its singular curves.

## The complete canonical subsystem lifts

Take the intrinsic boundary resolution $q:T\to D$ of the Gorenstein stable surface, as in [primitive-conductor-canonical-volume-bound.md](primitive-conductor-canonical-volume-bound.md#holomorphic-canonical-sections-on-the-resolution). The surface classification used there gives

$$
A=q^*(H|_D)=K_T+\Gamma,
\tag{9}
$$

with $\Gamma$ reduced and effective. It contains the strict conductor and exceptional noncanonical boundary; Du Val exceptional curves have coefficient zero.

By (7), every component of $\Gamma$ maps into $\operatorname{Bs}|H|$. Every ambient section of $H$ therefore pulls back to a section of $A$ vanishing at least once on each component of $\Gamma$. Division by this reduced boundary gives

$$
H^0(D,\omega_D)\hookrightarrow H^0(T,K_T).
\tag{10}
$$

Surjectivity of the ambient restriction in (6) is essential. Conversely, holomorphic canonical forms on $T$ descend into $\omega_D$: in the normal case use birational trace; in the nonnormal case their residues along the normalization conductor vanish, so they satisfy the stable-surface residue descent condition. This is the intrinsic trace argument in [primitive-castelnuovo-pencil-descent.md](primitive-castelnuovo-pencil-descent.md#the-canonical-volume-deficit). Consequently

$$
p_g(T)=r-1.
\tag{11}
$$

The rational map of (10) is the restriction of the complete birational map of $H$ to a general $D$. On the dense open where the ambient map is birational, the restriction is birational onto its surface image. Dividing all sections by one common boundary does not change their rational map. Thus $T$ is of general type and its complete canonical map is birational. No smooth ambient hypothesis has entered.

## The conductor and canonical volume budget

Let $\mu:T\to\Sigma$ be the smooth minimal model. Set $P=\mu^*K_\Sigma$, write $K_T=P+E$, and put $Q=E+\Gamma$. Then $A=P+Q$, both $A$ and $P$ are nef and big, and $Q\ge0$. The conductor maps generically two-to-one onto $T_D$; other components of $\Gamma$ map to points. Therefore

$$
A^2=V,\qquad P^2=v,\qquad A\Gamma=2e.
\tag{12}
$$

The birational-canonical-map form of Castelnuovo and Hodge index give exactly the intrinsic inequalities from the primitive conductor proof:

$$
3r-10\le v\le\frac{(V-2e)^2}{V}\le V,
\qquad 0\le e<V/2.
\tag{13}
$$

Assume for now that $c\ge2V$. Then $r\ge V/3$, whence

$$
0\le\delta=V-v\le10,\quad e\le2,\quad
p=r-1\ge243,\quad V=3p+3-j.
\tag{14}
$$

This bounds conductor degree using the ample Cartier $H$ on $Z$. It does not count components by their degree against a merely nef divisor on $X$.

## A small-genus pencil descends on the ample section

Suppose $\Sigma\to B$ has connected general fibre of genus $g\le4$, initially with $B$ rational or elliptic. Pull the pencil back to $T$, and let $F$ be its general fibre. General type excludes $g\le1$. Put $k=PF=2g-2\le6$ and $a=AF=k+QF$. The same three-class Hodge-index argument gives

$$
V(a-k)^2\le\delta a^2\le10a^2.
\tag{15}
$$

If $a\ge k+1$, then $a/(a-k)\le k+1\le7$, contradicting $V\ge730>490$. Thus $a=k$, and every component of $Q$ is vertical.

A $q$-exceptional curve $C$ outside $Q$ has $AC=PC=QC=0$. As in the primitive proof, it is a smooth rational $(-2)$-curve disjoint from the exceptional locus of $\mu$. Projection to the negative definite space orthogonal to $A$ gives

$$
(FC)^2\le\frac{2a^2}{V}\le\frac{72}{730}<1.
\tag{16}
$$

Thus it too is vertical. The pencil descends through the resolution to the normalization $\overline D$.

Every component of the normalization conductor $\overline T_D$ has positive integral degree against the pullback of the ample Cartier $H$. Hence

$$
\#\operatorname{Irr}(\overline T_D)
\le\deg_H\overline T_D=2e\le4.
\tag{17}
$$

All these components are vertical. A finite map $h:B\to\mathbf P^1$ of degree at most four can take their at most four image points to one value. On a rational base use a degree-at-most-four pencil with those zeros; on an elliptic base use a globally generated line bundle of degree between two and four containing them. With no marked points, degree one or two suffices. The composite is constant on the reduced conductor scheme. The stable-surface conductor pushout therefore descends it to

$$
\varphi:D\longrightarrow\mathbf P^1,\qquad
H\cdot F_\varphi=(\deg h)a\le24.
\tag{18}
$$

The conductor reduction occurs before pulling back to $X$. Possible $L$-null curves upstairs do not affect (17).

## Pullback to the actual Cartier section

Put $S=f^*D\in|L|$. It is reduced and irreducible. Its strict transform component is integral because $f$ is birational and $D$ is general integral. Any additional component would be an $f$-exceptional prime $G$ whose centre is contained in a general $D$. That centre would lie in the complete base of $|H|$, so $G$ would occur in every member of $|L|$, contradicting the absence of fixed divisors. Thus $S$ is the actual integral Cartier section required by the nef-big pencil lemma.

The restriction $g=f|_S:S\to D$ is proper and birational, and

$$
\psi=\varphi g:S\longrightarrow\mathbf P^1
\tag{19}
$$

is a morphism generated by two sections of an invertible sheaf on $S$. General fibres need not be connected; the elementary-transform argument only needs this free pencil.

The positive-dimensional fibres of $g$ lie over finitely many points. A general fibre of $\varphi$ avoids these points, the conductor, and the finitely many singular points of the normalization outside the conductor. There $g$ is an isomorphism: a proper quasifinite birational morphism to a normal surface is an isomorphism. A general fibre $C$ of $\psi$ is consequently smooth, possibly disconnected, and projection formula gives

$$
L\cdot C=H\cdot F_\varphi\le24
<\sqrt{730}-1\le\sqrt V-1.
\tag{20}
$$

Apply [the singular-Cartier nef-big pencil lemma](canonical-section-pencil-descent.md#the-pencil-lemma-for-a-singular-cartier-section) on the smooth ambient $X$. Its elementary-transform kernel is locally free because $S$ is Cartier and the two sections generate an invertible sheaf even at singular points. Equation (20) produces a nonzero integral movable class of volume zero. Accepted movable realization and semiampleness then give a fibred smooth flop model, a contradiction.

This replaces the Picard-rank-one contradiction. The ample model was allowed to be singular throughout; the threefold pencil lemma is applied only after returning to the smooth $X$.

## Regularity and the Castelnuovo refinement

The remaining arguments in [primitive-castelnuovo-pencil-descent.md](primitive-castelnuovo-pencil-descent.md#the-irregular-case-is-excluded) concern only the smooth minimal surface $\Sigma$, the budget (14), and the small-genus exclusion just established.

For clarity, irregular Castelnuovo first gives $q(\Sigma)\le10$. If the Albanese image is a surface, Severi and $v\le3p+3$ imply $p\le4q-1\le39$, contrary to $p\ge243$. If its Albanese image is a curve, Konno's inequality gives $q=1$; his small-slope conclusion then gives a genus-three fibration over an elliptic curve. Equations (15)–(20) exclude it. Thus $q(\Sigma)=0$. Any fibration to a positive-genus curve would inject its holomorphic one-forms. Every remaining free small-genus pencil has rational base and is likewise excluded.

The primary classification inputs recorded in the primitive note exclude $v=3p-7$ and $v=3p-6$, because each supplies a free genus-three pencil in our range. They also exclude $v=3p-5$ with free canonical system. Therefore

$$
v\ge3p-5,\qquad
v=3p-5\Longrightarrow |K_\Sigma|\text{ is not free}.
\tag{21}
$$

Using $V=3p+3-j$ gives $j+\delta\le8$, and hence $0\le c-2V\le32$. When $c<2V$, equation (3) is automatic.

If $D$ is normal, (6), (11), and $q(\Sigma)=0$ make the resolution Leray sequence force $R^1q_*\mathcal O_T=0$. Thus $D$ has rational Gorenstein singularities and is Du Val. The resolution is crepant, so $v=V$. For $e=1,2$, equation (13) gives

$$
\delta\ge4e-\frac{4e^2}{V}.
\tag{22}
$$

Integrality and $V\ge730$ imply $\delta\ge4e$. Combining with $j+\delta\le8$ proves the table.

In the $e=2$ row the same integral Hodge-index calculation gives $AP=V-4$, $AQ=PQ=4$, $Q^2=0$, and $AE=0$. Thus $Q=\mu^*R$ for the reduced effective $R=\mu_*\Gamma$ on $\Sigma$, with

$$
R^2=0,\qquad K_\Sigma R=4,\qquad p_a(R)=3.
\tag{23}
$$

This is an actual isotropic boundary. Square zero does not make a multiple move, so it does not contradict the free-pencil exclusion.

## Remaining issue

The primitive surface restrictions now apply to the unrestricted high-volume minimum selector. They leave the same regular near-Castelnuovo range, with the same degree-one or rigid degree-two conductor possibilities. This transfer supplies neither a free pencil on every remaining regular surface nor freeness of the threefold polarization. An absolute bound for $V$, and hence the uniform Hodge conclusion through this route, still requires an additional geometric argument.


## Conductor consequence

The intrinsic [semismooth conductor obstruction](semismooth-conductor-exclusion.md) applies to (6), (11) and the proved regularity. Thus a nonnormal stable ample-model section in the range $c\ge2V$ must have at least one non-semismooth conductor point. Isolated normalization singularities elsewhere do not evade the obstruction. The precise different and normalization-defect budget in that note remains to be bounded.

## Current follow-up

The [moving-image refinement](canonical-image-base-defect-bound.md) bounds the first-image loss by $9-j$, the fourth-degree normalization defect by $99-10j$, and positive-degree base support by the same volume loss. The conductor-degree-two row has exactly one simple canonical base point and no fixed canonical curve. The [conductor normality theorem](primitive-conductor-normality.md) further shows that a nonnormal ample-model section must meet the ambient singular locus; in smooth primitive rank one, all nonnormal rows are excluded. Its nef-big ordinary-crossing extension also handles canonical-degree-zero conductor components when the only conductor singularities are double/triple crossings and pinch points. General degenerate cusps and singular-ambient points remain distinct issues.

## Further geometric refinement

The [full nef-big conductor theorem](nef-big-conductor-normality.md) now makes both the actual section on smooth $X$ and its ample-model section normal Du Val, including all null conductor components upstairs. Thus both former nonnormal rows are excluded and $\delta=0$. The [primary scroll exclusion](primary-canonical-image-scroll-exclusion.md) further sharpens the canonical-image and Chern bounds without assuming canonical freeness. The [isolated-point budget](isolated-base-point-cubic-budget.md) controls actual point orders, while the remaining positive-degree base curves have the small-genus bounds proved in the scroll note.

The [all-Chern canonical-section theorem](all-chern-canonical-section-normality.md) now makes the actual general minimum-selector section normal Du Val without a Chern restriction. It obtains $q=0$ from vanishing for the resolved free big moving system and $p_g=r-1$ directly from ambient adjunction, so the minimal canonical surface has square $V$ and its normalization-volume deficit is zero in every row. This does not remove the separate canonical base loss or supply an absolute volume bound.
