# Degree-one normalization and the base obstruction

Date: 2026-10-23. Status: new structural deductions for a nef big polarization with birational first complete map. The accepted minimum-volume birationality theorem and the earlier ample stable-section inputs are used without a new audit. The result gives a degree-four freeness test, a precise obstruction to repairing freeness by crepant model changes, and nef-big extensions of the base-valuation and Chern bounds. It does not bound the selected volume.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $L$ be an integral nef big divisor whose complete system has no fixed divisor and defines a birational rational map. Put

$$
V=L^3,\qquad c=c_2(X)L,\qquad r=h^0(X,L),
$$

and distinguish the three graded rings

$$
A=\mathbf C[H^0(X,L)],\qquad
B=\overline A,\qquad
R=\bigoplus_{n\ge0}H^0(X,nL).
\tag{1}
$$

Here $B$ is the integral closure of the degree-one generated algebra $A$ in the common graded fraction field. Birationality of the complete map identifies that field with the graded fraction field of $R$. Then

$$
A\subseteq B\subseteq R,
\qquad
\boxed{|L|\text{ is free}\Longleftrightarrow B=R
\Longleftrightarrow B_4=R_4.}
\tag{2}
$$

If $|L|$ is not free, every positive base valuation supplies a degree-four section outside $B$. In particular, normalizing the first homogeneous coordinate ring does not recover the full section ring. In that case $R$ is not finite over $B$ and their conductor is zero.

Let $Y=\operatorname{Proj}B$ be the normalized first image, with its ample Cartier hyperplane bundle $H_Y$. The failure of freeness also forces an actual divisor on $Y$ extracted from a codimension-at-least-two centre on $X$. The volume form of $X$ gives that divisor a strictly positive coefficient in a canonical Weil divisor of $Y$. Thus the smaller number $H_Y^3<V$ is a polarization volume on a model which is not crepant Calabi–Yau; its trace on $X$ is still $L$.

Two further bounds hold for every integral nef big $L$, without requiring its first map to be birational:

$$
\boxed{v_E(\mathfrak b_{|L|})\le A_X(E)\quad\text{for every divisorial valuation }E,}
\qquad
\boxed{c_2(X)L\le10L^3+24.}
\tag{3}
$$

Consequently, a base curve has generic order at most two and the base ideal has order at most three at every point. The first inequality in (3) compares base order with log discrepancy; it is not an absolute bound for orders of arbitrarily deep exceptional valuations.

## The full-ring Cartier model

[Liu, *Note on quasi-polarized canonical Calabi–Yau threefolds*, arXiv version 1, Lemma 2.1(2)](https://arxiv.org/pdf/1809.00481v1#page=2), applies to a nef big line bundle on a Gorenstein canonical variety when $aL-K_X$ is nef and big for some positive integer $a$. It gives a birational contraction

$$
f:X\to Z,\qquad L=f^*H_Z,
\tag{4}
$$

where $H_Z$ is an ample **Cartier** line bundle. The Cartier statement is stronger than descent of one multiple: sufficiently large consecutive multiples of $L$ descend, and their difference descends $L$ itself. Since its positive multiple is ample, the descended line bundle is ample.

In the Calabi–Yau case, Liu’s proof of Theorem 1.2 shows that $Z$ has Gorenstein canonical singularities, $K_Z\sim0$, $H^1(Z,\mathcal O_Z)=0$, and

$$
R(X,L)=R(Z,H_Z),\qquad Z=\operatorname{Proj}R.
\tag{5}
$$

The same [Theorem 1.2](https://arxiv.org/pdf/1809.00481v1#page=1) proves that $|nL|$ is globally generated for **every integer $n\ge4$**, for quasi-polarized canonical Calabi–Yau threefolds. We use the case $n=4$ below. This is a theorem about a multiple, not freeness of $|L|$.

The full section ring is normal. The ring $A$ in (1) is its degree-one generated subring. Because the first map is birational and $R$ is normal, the finite normalization $B$ embeds in $R$. The varieties $Y=\operatorname{Proj}B$ and $Z=\operatorname{Proj}R$ must not be identified before freeness is established.

## The normalized first image as a valuation filtration

Resolve the complete base ideal and the induced map to $Y$. On a common smooth projective resolution, write

$$
p:W\to X,\qquad q:W\to Y,\qquad
p^*L=M+F,\qquad M=q^*H_Y,
\tag{6}
$$

where $M$ is globally generated and $F$ is effective and $p$-exceptional. Its exceptionality uses the absence of fixed divisors on $X$.

The finite normalization $B$ is normal and hence satisfies Serre’s $S_2$ condition at its homogeneous vertex. The usual section-ring/local-cohomology correspondence gives

$$
B_n=H^0(Y,nH_Y)=H^0(W,nM)
\qquad(n\ge0).
\tag{7}
$$

The pullback of the hyperplane bundle from the first projective image is the Cartier bundle $H_Y$; no claim that $B$ is generated in degree one is made.

Under (6), the inclusion $B_n\subseteq R_n$ is multiplication by the section of $nF$. If $F=\sum_E b_EE$, it has the exact description

$$
\boxed{
B_n=\{s\in H^0(X,nL):v_E(s)\ge nb_E
\text{ for every component }E\text{ of }F\}.}
\tag{8}
$$

Here $v_E(s)$ means the order of the pulled-back section after locally trivializing $L$ at the generic point of its centre. The coefficients $b_E$ are the corresponding orders of the complete base ideal. The first graded pieces agree: $A_1=B_1=R_1$.

If the system has a base point, choose a positive base valuation $E$ with $b_E>0$. Global generation of $4L$ gives a section $s\in R_4$ nonvanishing at the generic point of its centre, hence $v_E(s)=0$. Equation (8) shows that $s\notin B_4$. The same reasoning works for every divisorial base valuation of positive order: any degree-$n$ element integral over $A$ has order at least $nb_E$, since the associated weighted valuation ring contains $A$ and is integrally closed.

Therefore nonfreeness implies $B_4\ne R_4$. Conversely, if $|L|$ is free, its ample full-ring polarization $H_Z$ defines a finite birational morphism onto the first image. Its normalization is $Z$, and $B=R$. This proves (2).

Equivalently, the degree-four test compares actual section spaces:

$$
|L|\text{ free}\Longleftrightarrow
H^0(Y,4H_Y)=H^0(X,4L)
\quad\text{under the natural inclusion.}
\tag{9}
$$

Riemann–Roch gives the explicit size of the larger space,

$$
h^0(X,4L)=10V+4r.
\tag{10}
$$

There is no nonzero conductor available to turn a nonfree inclusion into a finite normalization problem. Indeed, if $R$ were finite over $B$, then it would be finite over $A$, forcing the degree-one sections to have no common zero on $Z=\operatorname{Proj}R$. This would make $|L|$ free by (4). If a nonzero $b\in B$ satisfied $bR\subseteq B$, then $R\subseteq b^{-1}B$ would be a submodule of a finite $B$-module. Noetherianity would again make $R$ finite over $B$. Hence in the nonfree case

$$
\boxed{R\text{ is not finite over }B,\qquad (B:R)=0.}
\tag{11}
$$

## Freeness cannot be repaired by smooth nef flop traces

Let $L'$ be the strict transform of $L$ on a smooth flop model, and suppose it is nef. Flops identify every section space of every positive multiple, so the graded pair $(R,R_1)$ is unchanged. The two nef big polarizations have the same full-ring model (4)–(5). Thus (2) gives

$$
\boxed{|L'|\text{ free}\Longleftrightarrow |L|\text{ free}.}
\tag{12}
$$

In particular, a free strict transform on another smooth flop model would already imply freeness on the starting nef model. Nefness on the starting model is essential to this conclusion; a nonnef movable divisor can acquire a free system after its negative flops.

## An extracted divisor carries positive canonical order

In (6), the divisor $F$ is $q$-nef: on a curve contracted by $q$, its intersection is that of $p^*L$, which is nonnegative. If every component of $F$ were also $q$-exceptional, the negativity lemma would give $F\le0$, and therefore $F=0$. But then $p^*L=M$ would be free, which descends to freeness of $L$.

Consequently, nonfreeness forces a component $E\subset F$ whose image $G=q(E)$ is a prime divisor on $Y$. Its centre on the smooth $X$ has codimension at least two. Fix the nowhere-vanishing volume form $\omega_X$ of $X$ and regard it as a rational top form on $Y$. Since $q$ is an isomorphism at the generic point of $G$,

$$
\operatorname{ord}_G(\omega_X)=a(E,X)>0.
\tag{13}
$$

Here $a(E,X)=A_X(E)-1$ is the discrepancy; it is a positive integer for an exceptional divisor over smooth $X$. Every divisor on $Y$ corresponding to a prime divisor on $X$ has coefficient zero. Thus the compatible canonical Weil divisor is

$$
K_Y^{\omega_X}=\sum_{G\text{ extracted over }X}a(E_G,X)G\ge0,
\tag{14}
$$

and is nonzero in the nonfree case. This statement does not require $Y$ to be $\mathbf Q$-Gorenstein. It also does not assert that $Y$ has noncanonical singularities: a nonzero effective canonical divisor and noncanonical singularities are different issues.

If $K_Y^{\omega_X}=0$, then a resolution computes nonnegative discrepancies over $Y$ from the smooth model $X$, so $Y$ is canonical with trivial canonical class. In the present setting this is exactly the free case. In particular, a numerically trivial $\mathbf Q$-Cartier $K_Y$ would force (14) to vanish, since a nonzero effective divisor has positive degree against $H_Y^2$.

The moving volume is strictly smaller when the system is nonfree:

$$
\boxed{d:=H_Y^3=M^3<V.}
\tag{15}
$$

Both $M$ and $p^*L$ are nef and big and differ by the nonzero effective $F$. Equality of their volumes would make volume constant on the joining segment by monotonicity; the equality case of nef-volume concavity would then make them numerically equal, contradicting effectivity of $F$. Nevertheless, the trace of $H_Y$ on $X$ is $L$, because $F$ is $p$-exceptional. Hence $d$ is not the volume of a new integral movable class on a crepant Calabi–Yau model.

The distinction is also visible in the ring growth:

$$
\lim_{n\to\infty}\frac6{n^3}\bigl(\dim R_n-\dim B_n\bigr)=V-d>0.
\tag{16}
$$

Thus the fourth-degree defect detects a difference that persists asymptotically; normalization of the first image does not remove it.

## Log canonicity on the nef model

The ample inputs and their exact scopes are recorded in [primitive-stable-section-exceptional-surface.md](primitive-stable-section-exceptional-surface.md#stable-section-and-chern-bound). [Kawamata, *On effective non-vanishing and base-point-freeness*, Proposition 4.2](https://arxiv.org/pdf/math/0003169v2#page=9), applies to a complete Gorenstein canonical threefold with $K_Z\sim0$ and an ample Cartier divisor $H_Z$. It makes $(Z,D)$ log canonical for general $D\in|H_Z|$.

The Cartier full-ring descent (4) places our nef big polarization exactly in this scope. The contraction is crepant, and the corresponding general member $S=f^*D\in|L|$ satisfies

$$
K_X+S=f^*(K_Z+D).
\tag{17}
$$

Therefore $(X,S)$ is log canonical. If $\mathfrak b=\mathfrak b_{|L|}$, then for every divisorial valuation $E$,

$$
v_E(\mathfrak b)\le v_E(S)\le A_X(E).
\tag{18}
$$

Blowing up the smooth generic point of a curve has log discrepancy two; blowing up a point of the smooth threefold has log discrepancy three. Hence

$$
\operatorname{ord}_C\mathfrak b\le2,
\qquad \operatorname{ord}_x\mathfrak b\le3.
\tag{19}
$$

For an extracted divisor in (13), equations (18) and (13) additionally give $b_E\le a(E,X)+1$. They do not bound $a(E,X)$ or the number, depth or total contribution of these divisors.

## The nef-big Chern bound

For general $D\in|H_Z|$, adjunction gives a connected Gorenstein stable surface with

$$
K_D=H_Z|_D,\qquad K_D^2=V,\qquad p_g(D)=r-1.
\tag{20}
$$

Connectedness and the section identity follow from the divisor sequence and vanishing on the canonical threefold $Z$. The [Liu–Rollenske stable-surface inequality, Theorem 4.1](https://arxiv.org/pdf/1307.1999#page=10), in the empty-boundary scope used in the accepted ample note, gives $p_g(D)<V+2$, and hence $r\le V+2$. Combining with $12r=2V+c$ proves

$$
\boxed{c_2(X)L\le10V+24.}
\tag{21}
$$

This extends the previous ample bound to an arbitrary integral nef big polarization by Cartier descent, without claiming that its degree-one system is free or that its general member on $X$ has canonical singularities.

## Remaining selection issue

For the minimum-volume selector with $V\ge730$, [minimum-volume-birationality.md](minimum-volume-birationality.md) already supplies the birational first map. The present result makes the remaining distinction precise: freeness is equivalent to equality with the normalized first-image ring, and failure is witnessed in degree four by actual base valuations and by an extracted divisor carrying positive canonical order.

The smaller hyperplane degree of that image is therefore unavailable to minimum-volume selection on smooth crepant models. Equations (18)–(21) control first orders and Chern degree relative to $V$, but give no absolute bound for $V$, no bound for the total base contribution, and no implication that the fourth-degree ring defect vanishes. These are the remaining geometric requirements; passing to the normalization or to higher free powers does not establish them.

## Castelnuovo consequence

The [arbitrary-rank Castelnuovo synthesis](minimum-volume-castelnuovo-descent.md) now uses this Cartier ample model to prove $c_2L\le2L^3+32$ for a nef big fixed-divisor-free birational system with $L^3\ge730$ outside the fibred smooth-birational class. In the high-Chern range it also gives regular canonical resolution and the conductor refinements. It does not remove the normalized-ring defect established here.

## Current follow-up

The [canonical-image follow-up](canonical-image-base-defect-bound.md) bounds both defects in the nonfibred high-Chern selector range: with $j=(c_2L-2L^3)/4$, the first-image volume loss is at most $9-j$ and $\dim(R_4/B_4)\le99-10j$. It also bounds positive-degree base support and surviving discrepancy-image degree. These bounds do not force the quotient to vanish or make the first-image polarization an eligible minimum-volume replacement.
