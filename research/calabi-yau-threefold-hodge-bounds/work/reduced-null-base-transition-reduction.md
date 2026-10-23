# Reduced null base and a global transition

Date: 2026-10-23. Status: new application of global first-order smoothing to the complete base scheme, pending separate independent mathematical review. Reduced base points at nonnodal isolated hypersurface singularities are removable. For a globally small ample-model contraction, an actual small transition reduces the reduced pure-null base to at most two ordinary curves. The transition can change Hodge numbers and need not preserve the minimum-selector property.

## Global nonvanishing

Let $Y$ be a normal projective threefold with isolated canonical hypersurface singularities,

$$
\omega_Y\simeq\mathcal O_Y,
\qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0,
$$

and let $H$ be ample Cartier with finite complete base scheme $B$. Let $P\subset\operatorname{Supp}B$ consist of the points satisfying both

$$
I_{B,y}=\mathfrak m_y,
\qquad (Y,y)\text{ is not an ordinary double point}.
\tag{1}
$$

Then there is a projective polarized deformation $(Y,H)\rightsquigarrow(Y_t,H_t)$ which removes every base point sufficiently near every point of $P$. In particular,

$$
\boxed{\operatorname{length}\operatorname{Bs}|H_t|
\le\operatorname{length}B-|P|
\quad\text{for sufficiently small general }t\ne0.}
\tag{2}
$$

This is an actual global nonvanishing conclusion. No surjectivity of the full local-to-global deformation map is assumed.

The primary input is [Friedman–Laza, *Deformations of singular Fano and Calabi–Yau varieties*, arXiv:2203.04823v7, Corollary 2.13, Lemma 5.6 and the first part of the proof of Theorem 5.8](https://arxiv.org/html/2203.04823v7#S5). In dimension three every isolated canonical hypersurface singularity other than a node is strongly $1$-irrational. Their construction supplies a global tangent class whose component in $T^1_{Y,y}$ is a unit at each nonnode. One may take its component at every node to be zero. The proof lifts specified classes in $\bigoplus_yK'_y$, which lie in the kernel of the global obstruction map; it does not lift arbitrary local classes. Unobstructedness integrates the tangent class.

To spell out the application, trivialize $H$ near $y\in P$ and represent a chosen one-parameter deformation locally by

$$
F(x_1,x_2,x_3,x_4;t)=F_0(x)+tG(x)+O(t^2)=0,
\qquad G(0)\ne0.
\tag{3}
$$

The sections of $H$ extend because $H^1(Y,H)=0$. Four central sections have independent ambient first jets, by $I_{B,y}=\mathfrak m_y$. If their lifts are $S_1,\ldots,S_4$, their unique simultaneous zero is $x=\gamma(t)$, where $\gamma(0)=0$. Since $dF_0(0)=0$,

$$
F(\gamma(t);t)=tG(0)+O(t^2).
\tag{4}
$$

It is nonzero for small $t\ne0$. Thus even these four lifted sections have no common zero on $Y_t$ near $y$. The argument is simultaneous at the finitely many chosen points. The line bundle extends because $H^2(\mathcal O_Y)=0$, stays ample, and realizes the integrated deformation projectively. The finite relative base scheme and upper semicontinuity of its fibre length give (2). This uses the elimination theorem in [null-base-rank-and-persistence-obstruction.md](null-base-rank-and-persistence-obstruction.md#a-measurable-base-point-persistence-map).

In the language of that note, the constant smoothing component of $\mathfrak p_y$ is now proved nonzero for every point in (1). The arbitrary-rank local $cA_n$ chain therefore cannot be a globally persistent **reduced** base point in this projective isolated-hypersurface scope. Its local resolution by itself had not supplied this global conclusion.

## An actual small-transition reduction

Assume more specifically that

$$
f:X\longrightarrow Y,\qquad L=f^*H
\tag{5}
$$

is a projective small contraction from a smooth strict projective Calabi–Yau threefold, and that the finite complete base $B$ of $|H|$ is reduced. The target has isolated terminal cDV hypersurface singularities. Retain the high-Chern selector bounds

$$
\beta=L^3-d\le5-j\le5,
\tag{6}
$$

where $d$ is the degree of the birational first image and $j\ge0$.

Call a node curve a nodal coloop when its rational homology class is independent of all the other exceptional component classes of $f$. The accepted [nodal-coloop factorization](nodal-coloop-flop-obstruction.md) gives a projective factorization

$$
X\xrightarrow{h}Z\xrightarrow{q}Y
\tag{7}
$$

which contracts all nonnodal fibres and all node curves which are not coloops, while retaining the coloop curves resolved. Its target $Z$ is smoothable. The full-support relation in that construction, together with the same first-order smoothing theorem, gives a smoothing of $Z$ whose total space is smooth at every singular point of $Z$. Thus the chosen deformation direction has a nonzero constant local component at **all** the contracted nodes as well as at all nonnodes.

Put $L_Z=q^*H$. It is nef and big. On $Z$, the central base consists of reduced points at the contracted base fibres, reduced ordinary curves over retained base nodes, and any smooth isolated base points already present. At every singular point of $Z$ lying under $B$, its local ideal is still the maximal ideal, because $q$ is an isomorphism there. Formula (4) removes all of these point bases in the smoothing.

The line bundle $L_Z$ extends to the projective smoothing and remains nef and big. Indeed, choose a globally generated positive multiple of $L_Z$. Nef-big vanishing makes all its sections extend, and surjectivity of evaluation is open over the proper central fibre. The extended multiple remains generated. Its positive cube is constant. Applying the same vanishing to $L_Z$ itself also identifies the complete section spaces throughout the family.

Every retained coloop curve has normal bundle $\mathcal O_{\mathbf P^1}(-1)^{\oplus2}$. It persists uniquely in the smoothing, with this normal bundle; its resolved-node neighbourhood is locally rigid. The same persistence and contraction argument is used in the proof of [Friedman–Laza, Corollary 5.10(i)](https://arxiv.org/html/2203.04823v7#S5). The relative base locus is closed. Away from the retained base curves and the smooth isolated base points it is therefore empty on all sufficiently small fibres. Near an isolated smooth base point the three independent first jets allow at most an isolated moving point. Near a retained ordinary curve, the local resolved-node description allows a base curve only on its unique deformation.

Consequently, either $h$ is the identity and the conclusion already holds on $X$, or there is an actual projective small transition

$$
X\longrightarrow Z\rightsquigarrow X'
\tag{8}
$$

to a smooth strict projective Calabi–Yau threefold carrying an integral nef-big line bundle $L'$ such that

$$
\boxed{
(L')^3=L^3,\qquad c_2(X')L'=c_2(X)L,
\qquad h^0(X',L')=h^0(X,L).
}
\tag{9}
$$

Every base curve of $|L'|$ is among the retained coloop ordinary curves originally lying over $B$. The equalities follow from rationality, flatness of the family line bundle, and Calabi–Yau Riemann–Roch, as in [integral-picard-small-smoothing.md](integral-picard-small-smoothing.md#polynomial-and-section).

There are at most two such curves. Indeed, the exact finite-base multiplicity identity from [finite-base-multiplication-and-deformation.md](finite-base-multiplication-and-deformation.md#the-small-selector-obstruction-space) gives

$$
\beta=\sum_{y\in B}e(\mathfrak m_y).
\tag{10}
$$

A smooth point contributes one, and a cDV point contributes two. Thus

$$
\boxed{
\#\{\text{base curves of }|L'|\}
\le\#(B\cap\operatorname{Sing}Y)
\le\left\lfloor\frac{\beta}{2}\right\rfloor
\le\left\lfloor\frac{5-j}{2}\right\rfloor\le2.
}
\tag{11}
$$

These curves are disjoint ordinary $(-1,-1)$ curves. If $B$ consists only of points over fibres contracted by $h$, the entire system $|L'|$ is free. The claim concerns the actual complete system, not a locally chosen subsystem.

The global smallness in (5) is substantive. A pure-null base alone does not exclude exceptional divisors mapping onto singular curves elsewhere on the ample model. This note does not apply the isolated-hypersurface smoothing theorem to such a nonisolated target.

## The Hodge cost remains separate

Write $S(W)=h^{1,1}(W)+h^{2,1}(W)$. For the actual transition (8), let $r=\rho(X)-\rho(X')$, and let $n_p,\mu_p$ denote the exceptional component count and Milnor number at every singular point of $Z$. The accepted transition formula and [universal cDV root–Milnor bound](cdv-root-milnor-bound.md) give

$$
\begin{aligned}
S(X)-S(X')
&=2r-\frac12\sum_p(n_p+\mu_p)\\
&\le\sum_p\frac{3n_p-\mu_p}{2}
\le\#\operatorname{Sing}Z.
\end{aligned}
\tag{12}
$$

The last step uses $\mu_p\ge n_p^2$ and $n_p\ge1$. A positive local upper contribution occurs only for a node or an ordinary-plane-triple suspension, as classified in the cited bound. No Hodge-monotonicity claim is made.

If a projective factor can be chosen which contracts **only fibres over $B$**, and whose target has a first-order smoothing at every contracted point, then (10) gives the useful conditional estimate

$$
\boxed{S(X)\le S(X')+\left\lfloor\frac{5-j}{2}\right\rfloor
\le S(X')+2.}
\tag{13}
$$

In particular this applies to the maximal smoothable factor when all exceptional fibres of $f$ lie over $B$.

For a general $f$, the maximal smoothable factor (7) can also contract many fibres away from $B$. Their number and node span are not bounded by (10). Nor is it automatic that the fibres over $B$ generate a projectively contractible numerical face. Hence (13) is not an unconditional cost bound for (8). Equations (9) likewise do not imply that $L'$ is a minimum-volume selector on $X'$. The transition reduction supplies a simpler actual base configuration, but an endpoint Hodge bound still needs control of the transition cost or the existing bounded-predecessor theorem with its required bounded endpoint family.

## Why the reduced hypothesis cannot be dropped locally

There is a uniform local obstruction already at base length two. For any $N\ge3$, choose distinct $a_1,\ldots,a_N$ and consider

$$
\mathcal Y=\left\{xy+\prod_{j=1}^N(z-a_jw)+t=0\right\},
\qquad I=(x-y,z,w).
\tag{14}
$$

The total space is smooth, and its base scheme is exactly

$$
x=y=u,\qquad z=w=0,\qquad t=-u^2.
\tag{15}
$$

It is finite flat of degree two over the $t$-disc. The central quotient is $\mathbf C[[u]]/(u^2)$, whereas a nearby fibre has two reduced points. The central cDV germ has a small crepant resolution with $N-1$ exceptional components by the construction in [the arbitrary-chain note](null-base-rank-and-persistence-obstruction.md#the-hypersurface-and-its-small-resolution). Thus constant smoothing terms, smooth total space, length two and embedding dimension one still permit ramified persistence with arbitrary central null rank. No compact realization by a complete minimum polarization is asserted.

For a reduced central point, the four independent section jets prohibit this ramification and give (4). For a thick base, global completeness or a further selector mechanism must do additional work. The present result closes the reduced nonnodal persistence test and leaves this genuinely different thick-base case, the retained ordinary curves, and the transition-cost issue explicit.

## Controlled-rank follow-up

The [controlled-rank transition](null-base-controlled-rank-transition.md) resolves the projective-face and Hodge-cost limitations above in the globally small scope. Directed flops expose exactly the numerical span of selected nonnodal base fibres. Auxiliary contracted fibres cannot increase the rank, so the Hodge loss is at most two even when those fibres lie away from the base. The construction allows arbitrary thick finite bases, leaves at most two ordinary base curves, and retains a globally small Cartier ample model. It removes the nonnodal curve fibres; it does not assert disappearance of ramified point bases or preservation of minimum volume. The [small-length classification](thick-base-flat-persistence-classification.md) controls the surviving parameter ideals separately.
