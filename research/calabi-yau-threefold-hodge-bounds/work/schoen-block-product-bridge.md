# Product model of a Schoen block smoothing

Research date: 2026-10-14. This is a new geometric deduction using the block description in [schoen-flop-small-transition.md](schoen-flop-small-transition.md) and Kollár's deformation theorem for morphisms. The new conclusion is pending independent review. No cone conjecture or numerical semiampleness conjecture is used.

## Result

Every smoothing of a small target on a projective minimal model of a general Schoen threefold has, sufficiently near that target, a presentation

\[
Y\xrightarrow{\ h\ }W_Y\subset T_a\times T_b,
\qquad W_Y\in|-K_{T_a\times T_b}|,
\tag{1}
\]

where $T_a,T_b$ are smooth del Pezzo surfaces of degrees $2\leq a,b\leq9$, $W_Y$ is nodal, and $h$ is a projective small resolution. In particular:

* Both projections in (1) give actual genus-one fibrations.
* Each has a multisection of degree at most three. A projection has a rational section if the opposite del Pezzo surface contains a $(-1)$-curve.
* If either factor is not $\mathbf P^2$, $Y$ also has an actual K3 fibration obtained by composing with a conic bundle on that factor.
* If $h$ is nontrivial, contracting it and smoothing $W_Y$ gives a further small transition to the anticanonical hypersurface family in $T_a\times T_b$.

The original smoothing can have any number of smoothable blocks and arbitrary relative Picard rank. The presentation is a deformation of a specific projective partial resolution, so projectivity is built into the construction.

## Full grid

Use the notation of the block argument. On the original Schoen model, let $M$ be the negative curves of the support of the chosen small contraction and $Q$ its zero curves. These lie in one grid of mutually disjoint sections. Take all rows and columns used by $M\cup Q$; write their sizes as $a,b$. Blow down the corresponding sections on the two rational elliptic surfaces. The resulting surfaces are smooth del Pezzo surfaces $T_a,T_b$.

The full-grid contraction has image

\[
W=\{s_0t_1-s_1t_0=0\}\subset T_a\times T_b,
\tag{2}
\]

an anticanonical divisor with $ab$ ordinary double points. The original Schoen model and the model obtained by flopping $M$ are projective small resolutions of $W$. Contracting $Q$ on the latter gives a projective factorization

\[
X_M\longrightarrow Z\xrightarrow{\ q\ }W.
\tag{3}
\]

The map $q$ resolves the nodes outside $Q$, and is an isomorphism near the nodes in $Q$. If the zero blocks have dimensions $(a_\ell,b_\ell)$, set

\[
a_0=\sum_\ell a_\ell,\qquad b_0=\sum_\ell b_\ell,
\qquad N=\sum_\ell a_\ell b_\ell,
\qquad r=a_0+b_0-k.
\tag{4}
\]

Thus $Z$ has $N$ nodes, while $q$ has $ab-N$ exceptional curves, each a disjoint $(-1,-1)$-curve in the smooth locus of $Z$. Notice that $a$ and $b$ can exceed $a_0,b_0$: some negative curves may use rows or columns which do not appear in a zero block. This distinction matters in the rank formula below.

## Deformation of the product presentation

The source theorem is [Kollár, *Deformations of elliptic Calabi–Yau manifolds*, Theorem 35](https://arxiv.org/html/1206.5721): a proper morphism $f:V\to B$ with $f_*\mathcal O_V=\mathcal O_B$ deforms along every small deformation of $V$ if $\operatorname{Hom}(\Omega_B,R^1f_*\mathcal O_V)=0$. The target is allowed to deform, and the theorem does not require equidimensional fibers.

First apply it to $q:Z\to W$. Both varieties have rational singularities, so

\[
Rq_*\mathcal O_Z=\mathcal O_W.
\tag{5}
\]

This can be checked on a common resolution: both composites have vanishing higher direct images of the structure sheaf. In particular the obstruction group in Theorem 35 is zero. Every sufficiently small smoothing $\mathcal Z\to\Delta$ of $Z$ therefore carries a deformation

\[
\mathcal q:\mathcal Z\longrightarrow\mathcal W
\tag{6}
\]

of the partial resolution, with $\mathcal W\to\Delta$ a flat deformation of $W$.

Next apply the same theorem to the two projections of $W$. The anticanonical exact sequence on $T_a\times T_b$ gives

\[
(p_a)_*\mathcal O_W=\mathcal O_{T_a},\qquad
R^1(p_a)_*\mathcal O_W=K_{T_a}.
\tag{7}
\]

The relevant Hom group is $H^0(T_a,T_{T_a}\otimes K_{T_a})=H^0(T_a,\Omega^1_{T_a})=0$. The same holds for $p_b$. Thus both projections of $\mathcal W$ extend to deformations $\mathcal T_a,\mathcal T_b$ of the two surfaces. After shrinking, these are smooth del Pezzo families of the same degrees and deformation types. Taking the two morphisms together gives

\[
\mathcal W\longrightarrow\mathcal T_a\times_\Delta\mathcal T_b.
\tag{8}
\]

The central fiber of (8) is the closed embedding (2). Closed immersion is open around a proper embedded fiber: first remove the closed image of the non-quasi-finite locus to make the map finite, then apply Nakayama's lemma to the cokernel of $\mathcal O_{\mathcal T_a\times\mathcal T_b}\to j_*\mathcal O_{\mathcal W}$. Consequently (8) remains a closed embedding after shrinking the disk. Since the central image is Cartier and both families are flat, the image is a relative Cartier divisor.

The divisor class remains anticanonical. Indeed, the Picard group of the rational product has no infinitesimal variation, and the central divisor class is $-K_{T_a\times T_b}$. Equivalently, the line bundle $\mathcal O(\mathcal W)\otimes K_{\mathcal T_a\times\mathcal T_b/\Delta}$ is trivial on the central fiber and stays trivial on nearby fibers. This proves the anticanonical part of (1).

## Node and contraction

The partial resolution $q$ is an isomorphism away from finitely many exceptional curves. In the deformed morphism (6), the locus where the fiber dimension is positive is closed. Its intersection with the central source has dimension one. Properness and upper semicontinuity therefore exclude exceptional divisors on nearby fibers. The map is birational near the central generic point and remains birational after shrinking. Hence each nearby $q_t$ is small and birational.

Each of the $ab-N$ exceptional curves of $q$ lies in the smooth locus of $Z$ and has normal bundle $\mathcal O(-1)^{\oplus2}$. It extends uniquely through the deformation: the Hilbert-scheme obstruction and tangent spaces are $H^1(N)=0$ and $H^0(N)=0$. It remains a $(-1,-1)$-curve. A pullback of an ample line bundle on $W_t$ has degree zero on this curve, so $q_t$ contracts it.

A deformation of an ordinary double point is either an ordinary double point or smooth. No new singularities occur away from the original nodes after shrinking. At the $N$ nodes indexed by $Q$, the map $q$ is locally an isomorphism; it stays an isomorphism in a neighborhood in the family, so the smoothing of $Z$ smooths those nodes of $W$. At the remaining nodes, the persisting exceptional curves prevent the corresponding $W_t$ from becoming smooth. Therefore

\[
\#\operatorname{Sing}(W_t)=ab-N,
\tag{9}
\]

and $q_t:Y_t\to W_t$ is their projective small resolution. This proves the full presentation (1), rather than just the persistence of two numerical divisor classes.

## Further small transition

The anticanonical systems of $T_a,T_b$ are base-point-free for $a,b\geq2$. Thus a general anticanonical hypersurface $P_{a,b}$ in their product is smooth, and deformation in that linear system smooths $W_t$. The resulting transition has

\[
n_{\mathrm{next}}=ab-N,
\qquad
r_{\mathrm{next}}=a+b-a_0-b_0+k-1.
\tag{10}
\]

To see the rank, use the Hodge pair of the first smoothing and that of the general product hypersurface:

\[
\begin{aligned}
h^{1,1}(Y_t)&=19-a_0-b_0+k,\\
h^{1,1}(P_{a,b})&=20-a-b.
\end{aligned}
\tag{11}
\]

Their difference is the second expression in (10), consistent with the conifold formula and node count (9). The smoothing belongs to the established product family in [schoen-forward-small-closure.md](schoen-forward-small-closure.md).

For the canonical realization of block data, there are no extra rows or columns, so $a=a_0$, $b=b_0$ and $r_{\mathrm{next}}=k-1$. The two $2\times2$ blocks give the explicit chain

\[
(19,19)\ \xrightarrow{\mathrm{flop}}\ (19,19)
\ \xrightarrow{\ 8\ \mathrm{nodes},\ r=6\ }\ (13,21)
\ \xrightarrow{\ 8\ \mathrm{nodes},\ r=1\ }\ (12,28).
\tag{12}
\]

In the one-block case with no extra rows or columns, $q_t$ is an isomorphism and the first smoothing is already in the product family. A nontrivial further transition is asserted only when $ab-N>0$.

## Fibration and multisection

The general fiber of $Y_t\to T_a$ is an anticanonical curve in $T_b$. It is smooth and connected of genus one. The finite node set of $W_t$ does not meet such a general fiber, so the small resolution does not alter it. The same argument applies to the other projection.

If $T_b$ has a $(-1)$-curve $E$, its divisor class restricts to degree $(-K_{T_b})\cdot E=1$ on the generic genus-one fiber over $\mathbf C(T_a)$. A degree-one line bundle on a smooth genus-one curve over this field has a nonzero section by Riemann–Roch, and its zero divisor is a rational point. Thus this fibration has a rational section.

The only smooth del Pezzo surfaces without $(-1)$-curves are $\mathbf P^2$ and $\mathbf P^1\times\mathbf P^1$. A line in the former restricts to degree three; a ruling in the latter restricts to degree two. Taking the closure of a generic-fiber effective divisor yields a multisection of degree at most three in every case. These statements concern a rational section or a multisection; they do not assert a section which is regular over every point of the base.

Every smooth del Pezzo surface of degree at most eight admits a conic-bundle morphism $T_a\to\mathbf P^1$. If such a factor occurs, compose it with $Y_t\to T_a$. A general conic-bundle fiber $C\simeq\mathbf P^1$ has $(-K_{T_a})\cdot C=2$. The corresponding surface fiber is an anticanonical divisor in $C\times T_b$ and avoids the finite singular set of $W_t$. It is smooth for general $C$, has trivial canonical bundle by adjunction, and has $H^1(\mathcal O)=0$ from the anticanonical exact sequence on the rational threefold $\mathbf P^1\times T_b$. Hence it is a K3 surface. This produces an actual K3 fibration unless both chosen factors are $\mathbf P^2$; no absence of a K3 fibration is asserted in that remaining case.

## Deformation-class and boundedness consequence

The assertions above hold for every sufficiently small smoothing of each target $Z$, and hence give representatives of its smooth projective smoothing class with the stated product model and fibrations. They also hold on an open neighborhood in the full deformation space of each such smooth representative, by applying the same morphism-deformation argument there.

The whole-class successor transport used in [small-deformation-closure.md](small-deformation-closure.md) can therefore transfer conclusions about the **smoothing deformation class** from a suitable general source to these representatives. Hodge numbers are constant in the smooth deformation class. One does not need to prove that the same morphism extends along every path in that entire class in order to transfer the Hodge conclusion.

These classes lie in the fibered regime of the boundedness theorem already recorded in [geometric-reduction.md](geometric-reduction.md). More explicitly, their representatives occur as small resolutions of nodal anticanonical hypersurfaces in a bounded collection of del Pezzo products, and their genus-one fibrations have multisection degree at most three. The argument here does not assert a new global finite-type simultaneous-resolution construction; such a statement would additionally require organizing node labels, ruling choices, and projectivity over the parameter strata.

Finally, the existence of the further transition (10) is an outgoing route from every such representative. It does not classify all of its other outgoing small contractions and does not establish closure under arbitrary repeated flops and transitions.
