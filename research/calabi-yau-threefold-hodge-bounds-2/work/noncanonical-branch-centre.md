# Noncanonical branch centre and field descent

Date: 2026-10-28. Status: new conditional degree reduction and proved obstruction, pending separate mathematical review. This continues the source-normalization criterion at commit 3000d31. It distinguishes non-klt normalization, which no finite enlargement can repair over the fixed source, from klt but noncanonical normalization, which admits a local index-one repair. It also extends the normalizer descent test from source divisors to exceptional valuations. No uniform Hodge bound for the remaining class is proved.

## Setting

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and let $K\subset F$ have degree $e\le M$ and a rationally connected projective model. Let $L/K$ be the normal closure and put

$$
G=\operatorname{Gal}(L/K),\qquad
H=\operatorname{Gal}(L/F),\qquad
d=|H|.
\tag{1}
$$

Normalize the fixed original source:

$$
q:Z=\operatorname{Norm}_L(X)\longrightarrow X.
$$

For a prime $D\subset X$, write $r_D$ for its ramification index in $L/F$, and define

$$
\Delta=\sum_D\left(1-\frac1{r_D}\right)D.
\tag{2}
$$

For an arbitrary primitive divisorial valuation $v$ over $X$, denote the common ramification index of its extensions to $L$ by $r(v)$. Using the source volume form to choose $K_X=0$, one has

$$
K_Z=q^*\Delta,
\qquad
\boxed{A_Z(w)=r(v)A_{X,\Delta}(v)}
\tag{3}
$$

for each extension $w$ of $v$. Since every $r_D$ divides $d$, $dK_Z$ is Cartier. Furthermore, the faithful permutation action of $G$ on the $e$ source embeddings places $H$ inside $S_{e-1}$, so

$$
d\mid(e-1)!\mid N:=(M-1)!.
\tag{4}
$$

The [canonical-normalization theorem](cubic-residual-bound.md#result) bounds the source whenever $Z$ is canonical. Its complement is witnessed by an exceptional $v$ with

$$
\boxed{r(v)A_{X,\Delta}(v)<1.}
\tag{5}
$$

Such a valuation has a curve or point as its center on $X$. Normality makes $Z$ regular at its codimension-one points, where (3) equals one.

## Finite enlargement cannot repair a non-klt normalization

**Theorem.** Suppose $Z$ is not klt. For every finite extension $E/L$, the normalization $Z_E$ of the same fixed $X$ in $E$ cannot be canonical. If $Z_E$ is $\mathbf Q$-Gorenstein, it is not klt.

This assertion requires no bound on $[E:L]$ and does not require $E/F$ to be Galois.

There is a finite map $\phi:Z_E\to Z$. When $Z_E$ is $\mathbf Q$-Gorenstein, its ramification divisor is the effective $\mathbf Q$-Cartier divisor

$$
R_\phi=K_{Z_E}-\phi^*K_Z\ge0.
$$

Choose a divisorial valuation $w$ over $Z$ with $A_Z(w)\le0$, and any extension $w'$ to $E$ with ramification index $s$. The finite discrepancy formula, applied to $K_{Z_E}-R_\phi=\phi^*K_Z$, gives

$$
\boxed{
A_{Z_E}(w')
=sA_Z(w)-w'(R_\phi)
\le sA_Z(w)\le0.
}
\tag{6}
$$

Effectiveness of the $\mathbf Q$-Cartier $R_\phi$ gives the middle inequality. Thus $Z_E$ is not klt. If $Z_E$ is not $\mathbf Q$-Gorenstein, it is already outside the canonical-singularity class, proving the theorem in all cases.

There is an especially transparent formulation when $E/F$ is Galois. Its branch boundary $\Delta_E$ on $X$ satisfies $\Delta_E\ge\Delta$, because divisorial ramification indices only increase in a tower. A witness $A_{X,\Delta}(v)\le0$ consequently gives

$$
A_{X,\Delta_E}(v)\le A_{X,\Delta}(v)\le0,
\qquad
A_{Z_E}(w')=r_E(v)A_{X,\Delta_E}(v)\le0.
\tag{7}
$$

The obstruction is attached to the finite normalization over this $X$. Taking a canonical model of the enlarged function field does not change the conclusion about that normalization. Changing the smooth birational source model is a different operation and is not ruled out by (6).

For the non-Galois cubic case, $L/F$ has degree two and its normalization is Gorenstein, as proved in [the cubic branch criterion](cubic-residual-bound.md#the-cubic-branch-criterion). Therefore

$$
Z\text{ noncanonical}
\Longleftrightarrow Z\text{ non-klt}
\Longleftrightarrow (X,B_L/2)\text{ non-klt}.
$$

**Every remaining noncanonical cubic normalization is thus immune to canonical repair by any finite enlargement over the fixed source.** A proposed repair must change something other than merely adding an upper field containing $L$.

## The klt but noncanonical case is different

If $Z$ is klt, the values of exceptional log discrepancies below one belong to the finite set

$$
\left\{\frac1d,\frac2d,\ldots,\frac{d-1}{d}\right\},
\tag{8}
$$

because $dK_Z$ is Cartier. This bounds the denominators and the range of these discrepancy values, not the number or geometry of their centers.

At a point of local canonical index $a\mid d$, the local index-one cover is cyclic of degree $a$, quasi-étale, and has Cartier canonical divisor. The construction is recalled in [Kollár, *Canonical Models*, §50, printed pp. 23–24](https://web.math.princeton.edu/~kollar/book/chap2.pdf). The finite discrepancy formula preserves klt singularities under this quasi-étale cover. Cartier integrality then makes every positive log discrepancy at least one, so the cover is canonical.

Thus a klt but noncanonical germ admits a bounded-degree **local** repair. There is no assertion that these local covers glue to a global cover of $Z$, that their field extension is Galois over $K$, or that the normalization after taking a further normal closure stays canonical. In particular, klt of $(X,\Delta)$ means only klt of $Z$ by (3); it implies canonicality only after a valid Cartier/Gorenstein step.

## Exceptional valuation descent through the normalizer

The following strengthens the source-divisor criterion in [normal-closure-branch-production.md](normal-closure-branch-production.md#degree-reduction-from-inertia-in-the-normalizer).

**Theorem.** Assume $\pi_1(X)$ is finite and $F/K$ is non-Galois. Let $v$ be any primitive divisorial valuation over $X$, let $w$ extend it to $L$, and let $I\subset G$ be the inertia group of $w$ over $K$. Put

$$
J=I\cap N_G(H),\qquad A=I\cap H,
\qquad c=[J:A].
\tag{9}
$$

If

$$
\boxed{c>A_X(v),}
\tag{10}
$$

then $X$ admits a rationally connected quotient of degree $c<e$. The quotient field is an actual intermediate field $F^C$, where

$$
C=J/A\subset N_G(H)/H=\operatorname{Aut}_K(F).
\tag{11}
$$

Indeed, $C$ is cyclic, acts faithfully on $F$, and fixes both $v$ and its residue field. Hence its ramification index at $v$ in $F/F^C$ is $c$.

Regularize this finite birational group on a terminal Gorenstein $K$-trivial model $W$ isomorphic to $X$ in codimension one, using the inherited [finite birational quotient regularization](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md). The common volume form gives $A_W(v)=A_X(v)$. Put $T=W/C$.

If $W\to T$ has a divisorial branch component, $T$ is uniruled by [Kollár–Larsen, Theorem 10](https://math.nyu.edu/~tschinke/.manin/final/kollar/kollar.pdf). If it has none, the map is quasi-étale and $K_W$ pulls back from $K_T$. Let $u$ be the primitive restriction of $v$ to $F^C$. The discrepancy formula gives

$$
\boxed{A_T(u)=\frac{A_X(v)}c<1.}
\tag{12}
$$

In this second case $u$ is exceptional over $T$: a valuation represented by a divisor on $T$ would lift to a represented divisor of $W$, with trivial inertia under the quasi-étale assumption. Therefore $T$ is noncanonical. The same Kollár–Larsen theorem again makes it uniruled.

The finite étale universal cover of $X$ is a simply connected Calabi–Yau threefold without a nontrivial Calabi–Yau product decomposition. Applying [Kollár–Larsen, Theorem 3](https://math.nyu.edu/~tschinke/.manin/final/kollar/kollar.pdf#page=2) to the MRC base of $T$ shows that this base is a point. Hence $T$ is rationally connected.

Finally, non-Galoisness makes $N_G(H)$ a proper subgroup of $G$, because the point stabilizer has trivial core. Thus

$$
c\le[N_G(H):H]=\frac e{[G:N_G(H)]}\le\frac e2<e.
\tag{13}
$$

This proves actual degree reduction. If $\pi_1(X)$ is infinite, the same argument still constructs an uniruled quotient, and the source is already in the inherited Hodge-bounded class; the assertion of rational connectedness is not needed there.

Consequently, a non-Galois map attaining the minimum rationally connected covering degree on a source with finite fundamental group must satisfy

$$
\boxed{[I\cap N_G(H):I\cap H]\le A_X(v)\quad\text{for every }v.}
\tag{14}
$$

For a represented source divisor, $A_X(v)=1$, so (14) recovers the previous normalizer condition. For a curve or point center, $A_X(v)\ge2$ or $A_X(v)\ge3$, respectively. Thus the test does not force descent at an exceptional valuation with small surviving inertia. In particular, (13) makes it ineffective at every exceptional valuation for non-Galois degree at most five.

The branch failure (5) compares $v(\Delta)$ with $A_X(v)$; criterion (10) compares the surviving source automorphism order with $A_X(v)$. These are different quantities. No implication from (5) to (10) has been proved. If $H$ is self-normalizing, then $c=1$ identically and this method provides no field descent. This includes $S_3/C_2$ in the cubic case.

## A bounded power detects the correction, but does not bound it

Let $\mu:Y\to Z$ be a smooth equivariant resolution and $h=q\mu$. The complementary [pluricanonical-ideal theorem](branch-pluricanonical-ideal.md#exact-ideal) constructs a coherent integrally closed ideal $\mathcal I_m$ with

$$
\bigl(h_*\omega_Y^{\otimes m}\bigr)^H
=\omega_X^{\otimes m}(\lfloor m\Delta\rfloor)\otimes\mathcal I_m.
\tag{15}
$$

At a multiple $m$ of $d$, its exact local condition is

$$
\boxed{
g\in\mathcal I_m
\Longleftrightarrow
v(g)\ge m\left(\frac1{r(v)}-A_{X,\Delta}(v)\right)
\text{ for every divisorial }v.
}
\tag{16}
$$

Its support is exactly $q(\operatorname{NCan}(Z))$. Thus the common power $N=(M-1)!$ in (4) detects every noncanonical center. The same proof gives

$$
\mathcal J(X,m\Delta)\subseteq\mathcal I_m\subseteq\mathcal J(X,\Delta),
\qquad \mathcal I_1=\mathcal O_X.
\tag{17}
$$

The term $1/r(v)$ is essential: $\mathcal I_m$ also detects klt but noncanonical normalization, whereas $\mathcal J(X,\Delta)$ may already be the unit ideal. Degree bounds the detection exponent and ramification denominators. It does not bound the right side of (16).

The companion note proves a family-level local obstruction. The degree-four maps

$$
(u,v)\longmapsto(u,s=v^4+u^av),
\qquad a\ge4,\quad a\equiv1\pmod3,
\tag{18}
$$

have actual total monodromy $S_4$ and intermediate stabilizer $S_3$. The source branch is reduced, has ordinary multiplicity six, and has log canonical threshold at least $1/6$. Nevertheless its canonical correction satisfies

$$
\operatorname{length}\bigl(\mathbf C[[u,v]]/\mathcal I_6\bigr)
\ge4a-5.
\tag{19}
$$

Taking a product with a smooth curve gives unbounded transverse correction along a curve in smooth threefold maps of fixed degree. The stabilizer is self-normalizing throughout, so no automorphism in (11) is available.

The [isolated-center version](branch-pluricanonical-ideal.md#an-isolated-noncanonical-center) uses the degree-four threefold maps $s=v^4+(u^a+t^a)v$. Their normalizations are canonical outside the origin, while

$$
\boxed{
\operatorname{length}\bigl(\mathbf C[[u,t,v]]/\mathcal I_6\bigr)
\ge\binom{4a-10}{2}\longrightarrow\infty.
}
\tag{19a}
$$

The ordered-root model is a complete intersection of a nondegenerate quadratic in three root coordinates and a cubic-root relation plus $u^a+t^a$. Away from the origin its singularity is an $A_1$ surface singularity times a smooth curve. At the origin the primitive source weights $(3,3,a)$ give $A_X=a+6$ and $v(\Delta)=3a$; (16) forces weighted order at least $12a-35$ in $\mathcal I_6$. Counting the lower-weight monomials in $u,t$ gives (19a). The fixed degree, $S_4$ monodromy, self-normalizing stabilizer, and threshold bound $\operatorname{lct}(B)\ge1/6$ are all retained. Thus the obstruction concerns point centers as well as curve centers.

These local families do not consist of global projective strict Calabi–Yau sources, and the maps are not of minimum rationally connected degree. Their conclusion is narrower and useful: bounded degree, the known uniform reduced-branch threshold, and the normalizer test do not by themselves bound the correction at a curve or point center. A global optimized-map argument would need information not present in these local data.

## What survives in source Hodge theory

There is a separate cancellation principle, valid even when $Z$ is non-klt. It prevents identifying the size of the ideal correction with an additional source Hodge contribution.

For the finite quotient $q:Z\to X=Z/H$, the finite-map intersection-complex identity gives

$$
\boxed{(q_*IC_Z)^H=IC_X=\mathbf Q_X[3],}
\tag{20}
$$

and hence

$$
\boxed{IH^k(Z,\mathbf Q)^H=H^k(X,\mathbf Q).}
\tag{21}
$$

The Hodge-compatible identity is [de Cataldo–Migliorini, §3.4](https://arxiv.org/pdf/0710.2708v1), also used in the unit's [exceptional-divisor cancellation theorem](decomposition-support-hodge.md). It does not require canonical or klt singularities.

In particular, for $x\in X$ and $z\in q^{-1}(x)$ with stabilizer $H_z$, the invariant stalk cohomology of $IC_Z$ is the smooth stalk:

$$
\mathcal H^j(IC_Z)_z^{H_z}
=
\begin{cases}
\mathbf Q,&j=-3,\\
0,&j\ne-3.
\end{cases}
\tag{22}
$$

Thus no additional proper-support singularity summand survives in (20). On a resolution, however, extra terms can appear. An equivariant Hodge-compatible decomposition gives

$$
H^k(Y)^H\simeq H^k(X)\oplus R_k^H,
\tag{23}
$$

where $R_k$ is supported over the resolution's exceptional image. Those terms must be removed when recovering the source. They are not an additional charge to be placed on the right side of a source Hodge bound without cancellation.

There is an analogous coherent vanishing:

$$
\boxed{\bigl(q_*R^i\mu_*\mathcal O_Y\bigr)^H=0\qquad(i>0).}
\tag{24}
$$

For a direct proof, set $W=Y/H$ and let $\rho:W\to X$ be the induced proper birational map. The finite quotient $W$ has rational singularities by [Boutot, *Singularités rationnelles et quotients par les groupes réductifs*](https://doi.org/10.1007/BF01405091). A resolution of $W$, composed with $\rho$, is a resolution over smooth $X$, so $R\rho_*\mathcal O_W=\mathcal O_X$. Taking invariants is exact in characteristic zero, and the finite quotient $Y\to W$ has invariant direct image $\mathcal O_W$. Applying this to $h=q\mu$ proves (24). No rational-singularity hypothesis on $Z$ is used.

Equations (20)–(24) give exact cancellation, not a uniform bound for $H^{1,1}(X)$ or $H^{2,1}(X)$. The global invariant intersection cohomology in (21) remains uncontrolled. The ideal in (16) measures pluricanonical extension across singularities and has no established numerical equality with that global Hodge structure. Its unbounded local colength therefore supplies no counterexample to the Hodge conjecture.

## Remaining production problem

The new distinctions narrow the next possible step.

* At a non-klt source-normalized center, adding a finite upper field cannot activate the canonical-normalization theorem over the fixed $X$.
* At a klt but noncanonical center, bounded local index-one covers exist, but a compatible global Galois repair is still missing.
* The exceptional-valuation normalizer inequality (10) produces an actual smaller-degree rationally connected field. A general branch discrepancy failure does not force that inequality, and self-normalizing stabilizers evade it completely.
* Bad-center correction ideals are detectable at a bounded exponent but not locally bounded by degree and a reduced-branch threshold. Their resolution contributions also cannot simply be counted as source Hodge contributions, because (20)–(24) cancel the invariant local pieces.

A successful optimized-map argument would have to impose a new global relation between branch multiplicity, source discrepancy, and surviving inertia, or replace the selected lower field by another rationally connected field through a mechanism not supplied by its deck automorphisms. Alternatively it could control the remaining global invariant intersection cohomology directly. None of these production steps is proved here. The unrestricted Hodge bound remains unresolved.
