# Nonextracting production for a canonical image field

Date: 2026-10-28. Starting state: `876fc24`. Status: new finite-model production and a non-Galois extension of the original-polarization jet bound, with proofs below; pending separate mathematical review. The accepted minimal-model and abundance inputs and the inherited selector results retain their recorded scope. This note does not infer purity merely from descent of a volume form.

## Result

For the specified one-fewer-point full jet system, the combined field-production conclusion is now the following. Outside the inherited bounded alternatives and for $V\ge73^{12}$, its complete adjoint canonical field satisfies

$$
\boxed{R=\mathbf C(X)\quad\text{or}\quad
2\le[\mathbf C(X):R]\le9\text{ and }R\text{ is uniruled}.}
\tag{A}
$$

In the finite-fundamental-group sector the latter field has a rationally connected projective model. This is an actual field from the original adjoint space. **The birational canonical-image case $R=\mathbf C(X)$ remains unresolved**; it retains the original selector trace and supplies no smaller integral movable class. The rationally connected alternative still needs the established extraction or normal-closure control to give a source Hodge bound. The proof of (A), including the non-Galois cubic and the corrected canonical-index argument, is given below.

Let $X$ be a smooth strict projective Calabi–Yau threefold, put $F=\mathbf C(X)$, and let $R\subset F$ have finite degree $e$. Let $L/R$ be its normal closure, and write

$$
G=\operatorname{Gal}(L/R),\qquad H_0=\operatorname{Gal}(L/F).
$$

Assume first that the nowhere-zero source volume form $\Omega_X$ is the pullback of a rational three-form $\eta_R$ of $R$. This is the actual conclusion of the positive-geometric-genus case of [the canonical-core theorem](low-degree-canonical-core.md).

**Canonical-normalization production.** If $\operatorname{Norm}_L(X)$ has canonical singularities, then

$$
\boxed{\kappa(L)\ne3.}
\tag{1}
$$

If $\kappa(L)=1$ or $2$, the inherited normal-closure theorem gives a fibred smooth Calabi–Yau flop model and its uniform Hodge bound. If $X$ is outside that sector, then $\kappa(L)=0$ and there are normal projective models

$$
Y_0\longrightarrow X_0=Y_0/H_0\longrightarrow Q_0=Y_0/G
\tag{2}
$$

of $L,F,R$, respectively, with the following properties:

* $Y_0$ is terminal, $X_0,Q_0$ are canonical, and all three canonical divisors are Cartier and linearly trivial.
* All maps in (2) are finite and quasi-étale; the second has degree $e$, and $X_0=\operatorname{Norm}_F(Q_0)$.
* $X\dashrightarrow X_0$ extracts no divisor. After smooth projective flops it is an actual projective crepant contraction from a smooth model of $X$.
* Every component of the reduced branch support of $L/F$ on the original $X$ is contracted on $X_0$.

This produces a finite nonextracting endpoint. It does not assert that $X_0$ is smooth or that the map from the original $X$ is finite. In the non-Galois cubic case, the canonical-normalization hypothesis is exactly

$$
\boxed{(X,\tfrac12 B_L)\text{ is klt},}
\tag{3}
$$

where $B_L$ is the reduced branch divisor of the double extension $L/F$.

There is a stronger conclusion under an unramified-normal-closure condition, which preserves the actual original polarization. Let $H$ be the integral nef-big minimum movable-volume selector, put $V=H^3$, and let

$$
U\subseteq A\subseteq H^0(X,H),\qquad
R=\mathbf C(a/a_0:a\in A)
\tag{4}
$$

be the actual full jet and adjoint spaces, with three-dimensional image. If $\operatorname{Norm}_L(X)\to X$ is étale, then the original ample model of $H$ has a finite degree-$e$ morphism to a projective model of $R$, with an ample rational Cartier Weil polarization $B$ of cube $V/e$. There are only finitely many possible such polarized target fields for fixed $(X,H)$ and bounded $e$, before the jet points are chosen. For the original reserve-$186$ point count this gives

$$
\boxed{V<\max\{128,27e^2+3\}^4.}
\tag{5}
$$

For the one-fewer-point count of [the source-contraction theorem](contracted-support-alignment.md), the corresponding bound is

$$
\boxed{V<\max\{128,27e^2+4\}^4.}
\tag{6}
$$

Thus a non-Galois cubic with étale normal closure over the original source is uniformly Hodge bounded, with respective minimum-volume bounds $246^4$ and $247^4$. The Galois case of (5) was proved in [canonical-image-finite-production.md](canonical-image-finite-production.md); the new part is the actual finite polarized realization and finite choice for a non-Galois field whose normal closure is étale over $X$.

## Why canonical normalization excludes a general-type closure

Suppose, for contradiction, that $\kappa(L)=3$. Put $Z=\operatorname{Norm}_L(X)$ and assume it is canonical. The canonical-ring argument of [cubic-residual-bound.md](cubic-residual-bound.md#canonical-rings-and-the-quotient-by-the-source-stabilizer) applies before that note uses rational connectedness. If $Y_{\mathrm{can}}$ is the projective canonical model of $L$, it gives

$$
T=Y_{\mathrm{can}}/H_0
=\operatorname{Proj}R(X,\Delta),
\tag{7}
$$

where $\Delta$ is the branch boundary of $Z\to X$. The effective klt pair $(X,\Delta)$ constructs (7) by a nonextracting minimal-model program followed by its birational semiample contraction. Therefore $T$ is projective and canonical, $K_T=0$ is Cartier, and every prime of $T$ is represented on $X$. These statements require canonicality of the finite normalization of the original $X$, not merely existence of a canonical model of $L$.

Set $Q=Y_{\mathrm{can}}/G$. The intermediate quotient map $p:T\to Q$ is finite of degree $e$. The rational form $\eta_R$ pulls back to the rational form $\Omega_X$ on the field of $T$. Its order at every prime of $T$ is zero, because all these primes are represented on $X$. At a prime of $T$ above a prime of $Q$, with ramification index $r$, the finite top-form formula consequently gives

$$
0=r\bigl(\operatorname{ord}_Q\eta_R+1\bigr)-1.
\tag{8}
$$

The order downstairs is an integer. Thus $r=1$ and that order is zero. This holds over every target prime, so $p$ is quasi-étale and $\operatorname{div}_Q\eta_R=0$; in particular $K_Q=0$ is Cartier.

Inertia in the normal closure acts on the $e$ sheets of $F/R$ with cycle lengths equal to their ramification indices. All these lengths are one by (8). The action is faithful because $L$ is the normal closure. Thus the full quotient $Y_{\mathrm{can}}\to Q$ is also quasi-étale, and its ramification formula gives

$$
K_{Y_{\mathrm{can}}}=\pi^*K_Q=0.
$$

This contradicts the ample canonical divisor of the general-type canonical model, proving (1). The argument uses the actual descended form; it does not require an assertion about pseudoeffectivity of a canonical divisor on a singular target.

For a non-Galois cubic, the Gorenstein double-cover discrepancy calculation in [the same normalization theorem](cubic-residual-bound.md) identifies canonicality of $Z$ with (3). Thus, in the remaining general-type cubic branch, the source half-branch pair necessarily fails to be klt. This is a restriction on the actual branch divisor, not a degree-only singularity bound.

## Constructing the finite endpoint and the source contraction

Assume $\kappa(L)=0$. The finite-group good-model construction in [non-general-type-normal-closure.md](non-general-type-normal-closure.md#a-finite-group-good-model-from-the-ordinary-pair-theorem) gives a projective terminal model $Y_0$ of $L$, a regular $G$-action, and semiample $K_{Y_0}$. The pullback $\Omega$ of $\Omega_X$ is regular and nonzero. Since the canonical dimension is zero, its effective divisor is zero, so $K_{Y_0}=0$ is Cartier.

The form $\Omega$ is $G$-invariant because it comes from $\eta_R$. Divisorial inertia would act nontrivially on its normal differential, contradicting invariance. Therefore both quotient maps from $Y_0$ are quasi-étale. The descended forms have zero divisor; finite discrepancy comparison and Cartier integrality give canonical singularities and Cartier trivial canonical divisors on $X_0$ and $Q_0$. The intermediate map in (2) is finite and quasi-étale as well.

At a represented prime $w$ of $Y_0$, with primitive restriction $v$ to $F$, the source-form order is

$$
0=\operatorname{ord}_w\Omega=r(w/v)A_X(v)-1.
\tag{9}
$$

Hence $r(w/v)=1$ and $A_X(v)=1$. Smoothness of $X$ says precisely that $v$ is represented by a prime on $X$. Every prime of $X_0$ lifts to such a $w$, proving nonextraction. Conversely, a branch prime of $L/F$ on $X$ has ramification index greater than one at all its extensions, so it cannot be represented on $X_0$ by (9). This proves the simultaneous contraction assertion for the entire original branch support.

To realize the rational contraction by projective morphisms, choose a very ample Cartier divisor $C$ on $X_0$ and transfer its generated system to its integral movable trace $D$ on $X$. Since every prime of $X_0$ is represented on $X$, the prime-divisor test gives

$$
R(X,D)=R(X_0,C).
\tag{10}
$$

This is the same two-inclusion transfer used in the zero-dimensional branch of the cited normal-closure theorem. A program directed by a small effective klt multiple of $D$ has only small steps; the inherited smooth threefold flop and abundance inputs yield a smooth projective flop model $X^+$ with $D^+$ nef and semiample. Its ample model, by (10), is $X_0$. Thus $X^+\to X_0$ is an actual projective crepant contraction. In particular the finite endpoint has a projective smooth crepant resolution in the original source field.

The exact source consequence is Hodge invariance under $X\dashrightarrow X^+$. The contraction may have divisorial exceptional contributions, so source cohomology cannot be replaced by the invariant cohomology of the finite quotient alone. No upper Hodge bound is inferred from (2) without an additional bounded polarization or exceptional-geometry input.

## Étale normal closure preserves the original ample model

Now assume $a:Y=\operatorname{Norm}_L(X)\to X$ is étale. It is a connected smooth projective cover, with $K_Y\simeq\mathcal O_Y$ and deck group $H_0$. Let

$$
f:X\to X_H,\qquad H=f^*L_X,
\tag{11}
$$

be the inherited minimum-selector ample model, where $L_X$ is the actual ample Cartier divisor. The Stein factorization of $fa$ is

$$
Y\xrightarrow{g}Y_H\xrightarrow{h}X_H.
\tag{12}
$$

The first map is projective birational and the second is finite. Moreover

$$
a^*H=g^*(h^*L_X),
$$

with $h^*L_X$ ample Cartier, so $Y_H$ is exactly the full-ring ample model of $a^*H$. Invariants in the Stein algebra give

$$
Y_H/H_0=X_H:
\qquad \bigl((fa)_*\mathcal O_Y\bigr)^{H_0}
=f_*\mathcal O_X=\mathcal O_{X_H}.
\tag{13}
$$

The full group $G$ acts birationally on the smooth $K$-trivial $Y$. Such maps are isomorphisms in codimension one. The pullbacks of the section divisors of $A$ have no common prime component, and all their ratios belong to $R=L^G$. Taking their componentwise minimum, exactly as in [the polarized Galois construction](polarized-canonical-quotient.md#the-section-ratios-force-divisor-invariance), proves that $G$ preserves every pulled-back section divisor. In particular it preserves $a^*H$ and its entire section ring.

Consequently $G$ acts regularly on the fixed polarized model $(Y_H,h^*L_X)$. Taking its quotient and using (13) gives an actual finite map

$$
\boxed{q:X_H=Y_H/H_0\longrightarrow Z_R=Y_H/G,
\qquad \deg q=e,\qquad \mathbf C(Z_R)=R.}
\tag{14}
$$

This produces the original field inclusion; it does not replace it by a chosen Galois subfield. Together with (11), it makes the original source map a projective morphism, retaining the original $H$.

The no-fixed-prime valuation argument for the finite map (14) produces an effective integral Weil divisor $B$ with

$$
q^*B=\operatorname{div}_{X_H}(a_0),\qquad
\mathcal O_{X_H}(q^*B)\simeq L_X,
\qquad eB\text{ Cartier},\qquad B^3=V/e.
\tag{15}
$$

The Cartier multiple follows by taking the local norm of an equation for $q^*B$; ample descent makes $B$ ample rational Cartier. All sections in $A$, including the full jet space $U$, descend to $\mathcal O_{Z_R}(B)$. This finite-model step does not use Galoisness of $F/R$ or smoothness of $X_H$.

## Finite choice before the jet points

Because $G$ acts faithfully on $e$ sheets,

$$
[L:F]=|H_0|=|G|/e\le(e-1)!.
\tag{16}
$$

For a fixed smooth projective $X$, there are only finitely many connected étale covers of bounded degree: its topological fundamental group is finitely generated, hence has only finitely many subgroups of bounded index. Each such cover $a:Y\to X$ supplies a fixed model (12), with its fixed ample Cartier polarization.

The polarized automorphism group of $(Y_H,h^*L_X)$ is finite. Indeed it is linear algebraic after a very ample embedding, and a positive-dimensional faithful linear action would cover the nonuniruled variety $Y_H$ by rational curves. Thus only finitely many subgroups $G$ containing the fixed deck group $H_0$ can occur. Their invariant fields $R$, quotient models, and descended polarization classes form a finite list for fixed $(X,H)$ and bounded $e$.

For the last assertion, linearisations of a fixed ample line bundle for a fixed finite group differ by a character. Its character group is finite, so the choice of an invariant section does not introduce a continuously varying descended polarization class.

The points defining $U$ can therefore be chosen simultaneously very generally for this finite list, in the isomorphism locus of (11) and the smooth étale loci of (14). Their target images are distinct very general smooth points, and their multiplicity-$m$ jets descend without a Cartier-index loss. This resolves the dependence of the eventual lower field on the chosen jet points in the present non-Galois class.

## The resulting source-volume bound

The remaining argument is the same real-intersection packing estimate as in [canonical-image-finite-production.md](canonical-image-finite-production.md#quotient-positivity), now justified for (14). For a very general $z\in Z_R$, lifting curve cycles through $z$ and using the inherited source estimate $\epsilon(H;x)\ge V^{1/3}/3$ gives

$$
\epsilon(B;z)\ge\frac{V^{1/3}}{3e}.
\tag{17}
$$

Put $W=B^3=V/e$. The inherited multipoint inequality, applied to a Cartier multiple and divided back, shows that when $N\ge27e^2$ the divisor

$$
\beta^*B-t\sum_{i=1}^N E_i,
\qquad t^3=W\frac{(N-1)^2}{N^3},
$$

is nef at the chosen target points. A nonzero descended section of the full $U$ has order at least $m$ at all these points. Intersecting its effective class $\beta^*B-m\sum E_i$ with the square of the preceding nef divisor yields

$$
\boxed{\frac Ve\ge Nm^3(1-1/N)^4.}
\tag{18}
$$

For the original point count $N=\lfloor(V-186)/(m(m+1)(m+2))\rfloor$, one has $N\ge m-3$. The numerical estimate in the cited packing theorem makes the right side of (18) greater than $V/2$ for $m\ge128$, contradicting $e\ge2$ once also $m\ge27e^2+3$. This proves (5).

For the one-fewer-point count

$$
N'=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-1,
$$

one has $N'\ge m-4$. Since $V<(m+1)^4$, for $m\ge128$,

$$
\begin{aligned}
\frac{N'm^3}{V}(1-1/N')^4
&>\left(1-\frac8m\right)\left(1-\frac4{m-4}\right)\\
&\ge\frac{15}{16}\frac{30}{31}
=\frac{225}{248}>\frac12.
\end{aligned}
$$

If additionally $m\ge27e^2+4$, then $N'\ge27e^2$ and (18) again contradicts this estimate. This proves (6). The inherited bounded-minimum-volume theorem converts these absolute volume bounds into uniform Hodge bounds on the original source.

## The cubic branch is removed in the one-fewer-point system

The independent [canonical fixed-part bridge](cubic-branch-canonical-budget.md) proves the following exact implication. Suppose the actual canonical field is non-Galois cubic, its geometric canonical image has positive geometric genus, and the full $U$-map contracts no genuine source prime. If $u=\dim U$ and $B_L$ is the reduced branch support of $L/F$ on $X$, then

$$
\boxed{B_L\ne0\quad\Longrightarrow\quad
u-3\le v-P^2\le30,}
\tag{19}
$$

where $v$ is the intrinsic canonical volume of the generic surface and $P$ its resolved canonical moving divisor. The proof retains both full base ideals. The paired discrepancy-two extraction has equal $U$ and $A$ vanishing orders by parity, producing a reduced coefficient-one canonical fixed divisor. A unit fixed-component lemma preserves the upper bound $30$ through the minimal-surface contraction. Atomic restriction to its represented source mate supplies the lower bound $u-3$.

For the precise one-fewer-point count and $V\ge73^{12}$, [contracted-support-alignment.md](contracted-support-alignment.md#the-whole-contracted-support-vanishes-in-the-large-volume-remainder) proves that the full $U$-map contracts no source prime. The full jet count gives, with $D_m=m(m+1)(m+2)$,

$$
u\ge D_m/6+6>33.
$$

Thus (19) forces $B_L=0$. Purity over the original smooth $X$ makes $\operatorname{Norm}_L(X)\to X$ étale. The proved finite realization (14), finite choice before the jets, and one-fewer-point packing bound (6) then give $V<247^4$, contradicting $V\ge73^{12}$.

This closes the positive-geometric-genus non-Galois cubic in that specified high-volume construction. It does not substitute the one-fewer-point source-contraction theorem into a different point count.

## A finite subgroup fixing the ratios is enough

There is a small useful strengthening of the Galois packing statement. Let $J\subset\operatorname{Bir}(X)$ be any nontrivial finite group which fixes every ratio $a/a_0$ in the actual adjoint space. It is unnecessary to assume

$$
R=F^J.
$$

It is enough that $R\subseteq F^J$. The coefficientwise-minimum argument for the no-fixed-prime space $A$ makes $J$ preserve each section divisor and hence the original $H$. It therefore acts regularly on the original full-ring polarized model $X_H$. The quotient $X_H\to X_H/J$ is finite of degree $j=|J|$, and the actual sections descend to an ample integral rational Cartier Weil divisor of cube $V/j$.

Every such $J$ belongs to the same fixed finite polarized automorphism group used in [the Galois proof](polarized-canonical-quotient.md#a-fixed-finite-group-before-choosing-the-jets). Thus the simultaneous very-general choice and the descended jet packing are unchanged. For the one-fewer-point count,

$$
\boxed{V<\max\{128,27j^2+4\}^4.}
\tag{20}
$$

Neither descent of $\Omega_X$ nor equality $R=F^J$ is used here. In particular a non-volume-preserving involution fixing the ratios is still excluded at large volume. This distinction is needed in the index-two and index-four cases below.

## The canonical cover lies inside the source field

Suppose $R$ has a nonuniruled projective model. Its smooth canonical divisor is pseudoeffective by [Boucksom–Demailly–Păun–Peternell](https://arxiv.org/abs/math/0405285). The accepted threefold minimal-model and abundance inputs supply a terminal minimal model $Q$ with torsion canonical divisor: pullback of pluricanonical sections gives $\kappa(R)\le\kappa(X)=0$, while pseudoeffectivity and abundance give $\kappa(R)\ge0$.

Let $m$ be the smallest positive integer such that $mK_Q\sim0$. Choose a rational three-form $\omega$ of $R$ and $f\in R^*$ so that

$$
\eta_m=f\omega^m
$$

trivializes $mK_Q$. Terminality implies canonicality, so this pluriform is regular on a resolution and pulls back regularly to a smooth graph model birational to $X$. Its section space is one-dimensional. Hence, for a nonzero constant $c$,

$$
f\,(\omega|_F)^m=c\Omega_X^m,
\qquad
f=c\left(\frac{\Omega_X}{\omega|_F}\right)^m.
\tag{21}
$$

Since $\mathbf C$ contains an $m$th root of $c$, an $m$th root of $f$ belongs to $F$. The connected canonical-cover field

$$
R^\#=R(\sqrt[m]{f})
$$

therefore embeds in $F$. Minimality of $m$ makes this cyclic extension have degree exactly $m$, so

$$
\boxed{R\subseteq R^\#\subseteq F,\qquad
[R^\#:R]=m,\qquad m\mid[F:R].}
\tag{22}
$$

This is the correct canonical-index conclusion. It does **not** prove $m=1$ in general: the canonical cover can already lie inside $F$, so its pullback to $X$ can split. No free-deck Lefschetz argument is used.

When $m=1$, the target has a nonzero regular three-form. Resolve its rational pencil defined by $t\in R$. Dividing this form by $dt$ and restricting to the smooth proper generic fibre gives a nonzero regular two-form there. Thus the geometric generic canonical image has positive geometric genus. Its pullback to $X$ is a nonzero scalar multiple of $\Omega_X$, giving the actual volume-form descent used earlier.

## Eliminating every nonuniruled degree-two-through-four case

Apply (22) to the actual canonical-image field in the one-fewer-point construction.

* For $e=2$, the field extension is quadratic and has a nontrivial deck involution. Equation (20) bounds $V$ without any volume-character assumption.
* For $e=3$, a Galois extension is covered by (20). If it is non-Galois, (22) permits only $m=1$ or $3$. The value $3$ would make $R^\#=F$ and $F/R$ cyclic, a contradiction. Hence $m=1$, the geometric generic image has positive geometric genus, and (19) followed by (6) excludes this case for $V\ge73^{12}$.
* For $e=4$, the value $m=1$ would give positive geometric genus of the generic image. Beauville's degree bound, with $q=0$ and $p_g>33$ here, then gives $e\le3$, a contradiction. If $m=4$, the extension $F/R$ is cyclic and contains a deck involution. If $m=2$, the intermediate field $R^\#$ has index two in $F$; its deck involution fixes $R$ and hence all ratios in $A$. In both cases (20) with $j=2$ bounds $V$.

All constants in these cases are below $73^{12}$. Consequently no nonuniruled canonical-image field of degree two, three, or four survives in that high-volume system. The argument does not assume that every nonuniruled target has canonical index one; the prime-degree and quartic subgroup alternatives are what make (22) effective here.

The same adjoint residue proof applies to the full one-fewer-point $U$. It gives $q(Y)=0$ and $p_g(Y)=\dim A-1\ge u-1>32$. The nondegenerate canonical-image degree inequality and BMY give $e\le9$. If the geometric generic image were nonruled, the stronger surface degree inequality would give $e\le4$. Therefore $e\ge5$ already makes the total field $R$ uniruled, by spreading its ruling curves. Combining this with the preceding degree-two-through-four exclusion proves (A).

In the inherited finite-fundamental-group scope, an uniruled generically finite image of $X$ is rationally connected by the Kollár–Larsen factorization argument in [canonical-orbit-field-descent.md](canonical-orbit-field-descent.md). The infinite-fundamental-group source class was already Hodge bounded. Thus the nonbirational branch of (A) is an actual rationally connected field of degree at most nine in the remaining source class.

## Remaining geometric distinction

Canonical normalization gives (1) and, outside the fibred class, the finite nonextracting endpoint (2). It does not automatically give the étale cover of the original smooth $X$ required in (12): branch divisors may be contracted on $X_0$. The two conclusions must remain separate.

The independent [ruled-branch intersection criterion](cubic-nonextracting-model.md) produces the endpoint (2) under explicit negative whole-support intersections, including stated noncanonical configurations. It likewise does not make the original cover étale by assertion.

For arbitrary maps outside the specified high-volume jet construction, removing the actual source branch or retaining $H$ on a finite model can still be unproved. In the one-fewer-point construction, the exact cubic fixed-part budget and the corrected low-degree canonical-cover argument now supply the necessary production and prove (A).

The unrestricted Hodge problem remains open. Its surviving canonical-field branch is prominently the birational case $R=F$, while the newly produced rationally connected field still requires control of its extraction support or its general-type normal closure. Neither a rationally connected field of bounded degree alone nor a smaller volume on a different source field supplies the missing universal bound.
