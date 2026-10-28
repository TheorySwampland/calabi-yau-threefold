# Hodge transfer with exceptional divisor cancellation

Date: 2026-10-28. Status: new general deduction from the Hodge decomposition theorem, mixed-Hodge support, and the smooth blowup formula; the argument below awaits separate mathematical review. It gives a direct reduction of the general-type normal-closure branch to invariant intersection cohomology and specified source divisors. It does not establish a uniform bound for those data.

## Result

Let $X$ be a smooth connected complex projective threefold and let $Z$ be a normal projective threefold birational to $X$. Both varieties are regarded as models of the same function field. Define two finite sets of divisorial valuations:

* $\mathcal A$: the prime divisors represented on $Z$ but not on $X$.
* $\mathcal B$: the prime divisors represented on $X$ but not on $Z$.

For any finite set $\mathcal T$ of prime divisors on a projective model, choose a smooth projective resolution $\widetilde D$ of each $D\in\mathcal T$ and put

$$
P_2(\mathcal T)=\mathbf Q(-1)^{\oplus|\mathcal T|},
\qquad
P_3(\mathcal T)=\bigoplus_{D\in\mathcal T}H^1(\widetilde D,\mathbf Q)(-1).
\tag{1}
$$

These pure Hodge structures depend only on the divisorial function fields. Write $q(D)=h^{1,0}(\widetilde D)$ and $q(\mathcal T)=\sum_{D\in\mathcal T}q(D)$.

**Theorem.** For $k=2,3$ there is a noncanonical split injection of rational polarizable pure Hodge structures

$$
\boxed{
H^k(X,\mathbf Q)\oplus P_k(\mathcal A)
\ \lhook\joinrel\longrightarrow
IH^k(Z,\mathbf Q)\oplus P_k(\mathcal B).
}
\tag{2}
$$

Consequently,

$$
\boxed{
\begin{aligned}
h^{1,1}(X)+|\mathcal A|
&\le ih^{1,1}(Z)+|\mathcal B|,\\
h^{2,1}(X)+q(\mathcal A)
&\le ih^{2,1}(Z)+q(\mathcal B).
\end{aligned}}
\tag{3}
$$

Here $ih^{p,q}(Z)$ denotes the $(p,q)$ dimension of the pure intersection Hodge structure in degree $p+q$.

In particular, if no prime divisor on $X$ is contracted by $X\dashrightarrow Z$, then $\mathcal B=\varnothing$ and

$$
\boxed{
H^k(X)\oplus P_k(\mathcal A)
\text{ is a direct summand of }IH^k(Z),\qquad k=2,3.
}
\tag{4}
$$

The smooth source need not be Calabi–Yau. Formula (2) concerns intersection cohomology of the actual normal model $Z$; it asserts neither an ordinary-cohomology injection into $H^3(Z)$ nor a canonical pullback for the rational map. The correction terms are part of the theorem, rather than an assumption that ordinary $H^3$ is birationally invariant.

## Input

The Hodge-compatible decomposition theorem supplies a splitting of the cohomology of a smooth projective resolution into intersection cohomology of the target and terms supported over its exceptional image. The required compatibility is [de Cataldo–Migliorini, *Hodge-theoretic aspects of the Decomposition Theorem*, Theorem 2.8.1, arXiv:0710.2708v1](https://arxiv.org/pdf/0710.2708v1). Their §3.4 also gives the finite-map and finite-quotient intersection-Hodge identities used below.

The support argument uses mixed-Hodge strictness and the weights of the homology of a proper variety, from [Deligne, *Théorie de Hodge III*, §8](https://www.numdam.org/item/PMIHES_1974__44__5_0/). The same weight argument is spelled out in the proof of [de Cataldo–Migliorini, *Intersection forms, topology of maps and motivic decomposition for resolutions of threefolds*, Lemma 5.0.2, arXiv:math/0504554v1](https://arxiv.org/pdf/math/0504554v1); below it is used in degree three as well as degree two.

Only the classical smooth blowup formula and semisimplicity of rational polarizable pure Hodge structures are needed in addition. No polarization-volume bound, semiampleness assertion, or boundedness theorem enters the proof of (2).

## The support lemma

Let $W$ be a smooth projective threefold, let $T\subset W$ be a proper closed subset, and let $E_1,\ldots,E_r$ be its two-dimensional irreducible components. For smooth projective resolutions $\widetilde E_i\to E_i$ let $j_i:\widetilde E_i\to W$ be the composite. Then

$$
\begin{aligned}
\ker\bigl(H^2(W)\to H^2(W\setminus T)\bigr)
&=\sum_i\operatorname{im}\bigl((j_i)_*:H^0(\widetilde E_i)(-1)\to H^2(W)\bigr),\\
\ker\bigl(H^3(W)\to H^3(W\setminus T)\bigr)
&=\sum_i\operatorname{im}\bigl((j_i)_*:H^1(\widetilde E_i)(-1)\to H^3(W)\bigr).
\end{aligned}
\tag{5}
$$

In particular, the two kernels are quotients of $P_2(\{E_i\})$ and $P_3(\{E_i\})$ in the category of pure Hodge structures.

To see this, localization and Poincaré duality identify the kernel in degree $k$ with the image of

$$
H_{6-k}(T,\mathbf Q)(-3)\longrightarrow H^k(W,\mathbf Q).
\tag{6}
$$

The target is pure of weight $k$. Strictness therefore says that the image in (6) already comes from the lowest possible weight $-(6-k)$ in $H_{6-k}(T)$. For a proper variety, this lowest-weight homology is the image of the homology of a resolution of its irreducible components. Components of dimension at most one have neither $H_4$ nor $H_3$, so only the $E_i$ contribute. Poincaré duality on the smooth surfaces gives

$$
H_4(\widetilde E_i)(-3)\simeq H^0(\widetilde E_i)(-1),
\qquad
H_3(\widetilde E_i)(-3)\simeq H^1(\widetilde E_i)(-1),
$$

which proves (5). This proof also accounts for singular or intersecting divisors: their additional mixed-weight data cannot contribute to the pure weight-two or weight-three image in $H^*(W)$.

## The decomposition complement

Choose a diagram

$$
W\xrightarrow{a}X,
\qquad
W\xrightarrow{h}Z,
\tag{7}
$$

where $W$ is smooth projective, $a$ is a composition of blowups of smooth connected centers of codimension at least two, and $h$ is a projective birational morphism. Such a diagram is obtained by resolving the rational map from the smooth $X$ to the projective $Z$.

Because $Z$ is normal, $h$ is an isomorphism over an open subset $U\subset Z$ whose complement has codimension at least two. Shrink $U$ further inside the smooth locus if needed. Put $T=W\setminus h^{-1}(U)$. Its prime divisor components are exactly the $h$-exceptional divisors; any remaining components have dimension at most one.

The decomposition theorem has the unique full-support summand $IC_Z$ and a complementary complex supported on $Z\setminus U$. Choosing a Hodge-compatible splitting gives

$$
H^k(W)\simeq IH^k(Z)\oplus R_k,
\qquad k=2,3,
\tag{8}
$$

where $R_k$ is a polarizable pure Hodge structure whose image restricts to zero on $h^{-1}(U)$. By (5), $R_k$ is a subquotient of $P_k(\operatorname{ExcDiv}(h))$. Semisimplicity makes it a direct summand, so there is another pure Hodge structure $F_k$ with

$$
R_k\oplus F_k\simeq P_k(\operatorname{ExcDiv}(h)).
\tag{9}
$$

This formulation handles curve-supported and point-supported decomposition terms at once. In degree three they all lie in Hodge structures supplied by $H^1$ of resolutions of exceptional surfaces. One does not need to bound the number of local systems, singular strata, or resolution centers separately.

## Cancellation of the blowup contribution

For a single blowup of a smooth threefold along a smooth connected curve $C$,

$$
H^2(\operatorname{Bl}_C V)\simeq H^2(V)\oplus\mathbf Q(-1),
\qquad
H^3(\operatorname{Bl}_C V)\simeq H^3(V)\oplus H^1(C)(-1).
\tag{10}
$$

A point blowup adds $\mathbf Q(-1)$ in degree two and nothing in degree three. Each exceptional prime of the composition $a$ is birational either to a projective-line bundle over the curve at the step where it was created or to a projective plane. Its $H^1$ is therefore the corresponding $H^1(C)$ or zero, and subsequent blowups preserve this $H^1$. Applying (10) step by step gives

$$
H^k(W)\simeq H^k(X)\oplus P_k(\operatorname{ExcDiv}(a)),
\qquad k=2,3.
\tag{11}
$$

Partition the exceptional divisors on $W$ into those exceptional for both maps, denoted $\mathcal C$, and the two one-sided sets. The strict-transform identification gives

$$
\operatorname{ExcDiv}(a)=\mathcal C\sqcup\mathcal A,
\qquad
\operatorname{ExcDiv}(h)=\mathcal C\sqcup\mathcal B.
\tag{12}
$$

For example, an $a$-exceptional divisor that is not $h$-exceptional is the strict transform of a prime on $Z$ absent from $X$, hence belongs to $\mathcal A$. A divisor on $X$ absent from $Z$ gives the converse one-sided case $\mathcal B$.

Combining (8), (9), and (11) yields

$$
H^k(X)\oplus P_k(\mathcal C)\oplus P_k(\mathcal A)\oplus F_k
\simeq
IH^k(Z)\oplus P_k(\mathcal C)\oplus P_k(\mathcal B).
\tag{13}
$$

Finite-dimensional polarizable pure Hodge structures form a semisimple category. Canceling $P_k(\mathcal C)$ in (13) proves

$$
H^k(X)\oplus P_k(\mathcal A)\oplus F_k
\simeq IH^k(Z)\oplus P_k(\mathcal B),
\tag{14}
$$

and hence (2). No canonical identification of $F_k$ or of the resulting injection is asserted. Formula (14) is the reason arbitrarily many blowups used only to resolve the rational map do not create an uncontrolled positive correction for the original $X$.

## Finite cover and source divisor saturation

Suppose $f:X\dashrightarrow S$ is a generically finite rational map to a normal projective threefold, of degree $e$, and let $p:Z\to S$ be the normalization of $S$ in $\mathbf C(X)$. On a dense smooth open $U\subset S$ over which $p$ is étale, let

$$
\mathcal L=(p|_{p^{-1}(U)})_*\mathbf Q
\tag{15}
$$

be its rank-$e$ permutation local system, regarded as a weight-zero variation of Hodge structure. A finite map is small, and its intersection-complex pushforward is the intermediate extension of its generic local system. Thus

$$
p_*IC_Z=IC_S(\mathcal L),
\qquad
IH^k(Z)\simeq IH^k(S,\mathcal L)
\tag{16}
$$

as pure Hodge structures. See [de Cataldo–Migliorini, §3.4](https://arxiv.org/pdf/0710.2708v1) for the finite-map identification and its Hodge compatibility. The trace splitting gives

$$
\mathcal L=\mathbf Q_U\oplus\mathcal L_0,
\qquad\operatorname{rank}\mathcal L_0=e-1.
\tag{17}
$$

Consequently, the full-support datum is $IH^k(S)\oplus IH^k(S,\mathcal L_0)$; the covering degree bounds the rank of the local system, but does not bound its intersection cohomology.

The [source divisor saturation construction](extraction-production.md#source-divisor-saturation) produces a smooth projective target $S_*$ of the same lower function field such that every prime of $X$ has divisorial center on $S_*$. Normalize $S_*$ in $\mathbf C(X)$, obtaining $Z_*$. Since $Z_*\to S_*$ is finite, every prime of $X$ then has divisorial center on $Z_*$. Equivalently, $\mathcal B=\varnothing$ for $X\dashrightarrow Z_*$. Therefore

$$
\boxed{
H^k(X)\oplus P_k(\mathcal A_*)
\text{ is a direct summand of }IH^k(Z_*)
\simeq IH^k(S_*,\mathcal L_*),\quad k=2,3.
}
\tag{18}
$$

In particular,

$$
h^{1,1}(X)+h^{2,1}(X)
\le ih^{1,1}(Z_*)+ih^{2,1}(Z_*)-|\mathcal A_*|-q(\mathcal A_*).
\tag{19}
$$

The target modification preserves the degree and rational connectedness when the original target is rationally connected. It may increase the intersection cohomology of the normalization. No uniform bound for the right side of (19), or its unsubtracted version, follows merely from the existence of saturation.

## General-type normal closure

Let $F=\mathbf C(X)$, let $K\subset F$ have finite degree $e$, and let $L/K$ be its normal closure. Set

$$
G=\operatorname{Gal}(L/K),\qquad H=\operatorname{Gal}(L/F),\qquad |G|\le e!.
\tag{20}
$$

Assume $\kappa(L)=3$. Let $Y_{\mathrm{can}}$ be the canonical model of a smooth projective model of $L$. Its canonical ring is intrinsic, so the $G$-action is regular on $Y_{\mathrm{can}}$. The good-model construction in [non-general-type-normal-closure.md](non-general-type-normal-closure.md#a-finite-group-good-model-from-the-ordinary-pair-theorem), followed by the canonical morphism in the big case, supplies such a model using the accepted MMP and abundance inputs. Put

$$
Z_{\mathrm{can}}=Y_{\mathrm{can}}/H.
\tag{21}
$$

This is a normal projective model of $F$, hence is birational to $X$. For a finite quotient of a normal projective variety, the invariant summand of the pushed-forward intersection complex is the intersection complex of the quotient. With the induced Hodge structures,

$$
\boxed{IH^k(Z_{\mathrm{can}})\simeq IH^k(Y_{\mathrm{can}})^H.}
\tag{22}
$$

The finite Galois argument proving this identity appears in the proof of [de Cataldo–Migliorini, Theorem 3.4.1](https://arxiv.org/pdf/0710.2708v1). It requires neither a free action nor a smooth quotient.

Define $\mathcal A_{\mathrm{can}}$ and $\mathcal B_{\mathrm{can}}$ for the two models $X$ and $Z_{\mathrm{can}}$ exactly as above. Equations (2) and (22) give

$$
\boxed{
H^k(X)\oplus P_k(\mathcal A_{\mathrm{can}})
\ \lhook\joinrel\longrightarrow
IH^k(Y_{\mathrm{can}})^H\oplus P_k(\mathcal B_{\mathrm{can}}),
\quad k=2,3,
}
\tag{23}
$$

again as a noncanonical split injection. Write

$$
i_H^{p,q}(Y_{\mathrm{can}})=\dim IH^{p,q}(Y_{\mathrm{can}})^H.
$$

For a strict smooth Calabi–Yau source this proves the direct estimate

$$
\boxed{
\begin{aligned}
h^{1,1}(X)+h^{2,1}(X)
\le\;&i_H^{1,1}(Y_{\mathrm{can}})+i_H^{2,1}(Y_{\mathrm{can}})
\\
&+|\mathcal B_{\mathrm{can}}|+q(\mathcal B_{\mathrm{can}})
-|\mathcal A_{\mathrm{can}}|-q(\mathcal A_{\mathrm{can}}).
\end{aligned}}
\tag{24}
$$

The canonical model removes dependence on arbitrary blowups of the normal closure. Source divisors contracted by the rational map to its quotient remain a possible positive term. The canonical quotient need not satisfy source divisor saturation, and no step identifies its ordinary cohomology with its intersection cohomology.

## Missing datum

A uniform bound for the following quantity would complete the Hodge estimate on the general-type branch of any already chosen bounded-degree rational-map class:

$$
\boxed{
i_H^{1,1}(Y_{\mathrm{can}})+i_H^{2,1}(Y_{\mathrm{can}})
+|\mathcal B_{\mathrm{can}}|+q(\mathcal B_{\mathrm{can}}).
}
\tag{25}
$$

Alternatively, after source divisor saturation, it suffices to bound the two full-support intersection Hodge numbers in (18); no positive exceptional-divisor correction remains there. Either criterion is independent of choosing a bounded polarization volume on $X$.

Neither $e\le M$, the group-order bound $|G|\le M!$, the rank bound in (17), nor rational connectedness of a model of $K$ supplies (25). They do not bound the multiplicities of the invariant intersection-Hodge pieces or the number and irregularity of the source divisors contracted to the canonical quotient. The direct theorem isolates those geometric data and cancels resolution artifacts; it does not yet control them uniformly. The unrestricted Calabi–Yau Hodge-bound proposition remains unresolved.
