# Fibration from horizontal extraction with small generic fibre pole field

Date: 2026-10-28. Status: new criterion with complete derivation below, pending separate mathematical review. Missing horizontal prime inequalities can be tolerated when the functions they permit on the generic fibre have small transcendence degree. This enlarges the horizontal-prime argument in [the extraction-support theorem](extraction-support-bound.md) and needs no bound on a finite-cover degree.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold. Let $Z$ be a normal projective threefold birational to $X$, and let

$$
g:Z\longrightarrow T,
\qquad g_*\mathcal O_Z=\mathcal O_T,
\qquad k:=\dim T\in\{1,2\},
$$

where $T$ is normal projective. Put $K=\mathbf C(T)$ and let $Y=Z_\eta$ be the normal projective generic fibre. Let $R$ be the reduced divisor on $Y$ obtained from precisely those horizontal prime divisors of $Z$ whose valuations are not represented by a prime divisor on $X$.

Define the pole algebra and its field

$$
\mathcal A_R=
\bigcup_{n\ge0}H^0\bigl(Y,\mathcal O_Y(nR)\bigr),
\qquad L_R=\operatorname{Frac}\mathcal A_R,
\qquad r=\operatorname{trdeg}_K L_R.
\tag{1}
$$

For a Weil divisor on normal $Y$, $\mathcal O_Y(nR)$ means the usual divisorial sheaf. This definition requires no $\mathbf Q$-Cartier condition and no finite-generation hypothesis. For Cartier $R$, $r$ is its Iitaka dimension. In all cases $0\le r\le\dim Y$.

Choose a very ample effective Cartier divisor $H$ on $T$ and let $D$ be the integral movable trace of $g^*H$ on $X$. Then

$$
\boxed{k\le\kappa(X,D)\le k+r.}
\tag{2}
$$

If $k+r\le2$, a smooth projective Calabi–Yau flop model of $X$ admits a genuine fibration. Its base dimension lies between $k$ and $k+r$. The resulting collection is uniformly Hodge bounded by the supplied fibred boundedness theorem, independently of the number of omitted primes, their pole orders, or the degree of any preceding generically finite map.

The main new surface case is $k=1$: the omitted horizontal curves may be nonempty and may move in a pencil, provided their pole field has relative transcendence degree at most one. When $r=0$, the fibration has the original base dimension $k$.

## The pole field

Because $R$ is effective, $1\in H^0(Y,\mathcal O_Y(nR))$ and these spaces form an increasing multiplicative union. A rational function belongs to $\mathcal A_R$ exactly when its only divisorial poles lie in $\operatorname{Supp}R$. There are finitely many such components, so one integer $n$ bounds all pole orders of any particular function. Normality gives the equivalent description

$$
\mathcal A_R=H^0\bigl(Y\setminus\operatorname{Supp}R,\mathcal O_Y\bigr).
\tag{3}
$$

The transcendence degree in (1) equals the largest image dimension of the maps defined by $H^0(Y,\mathcal O_Y(nR))$. Indeed, every finite list of elements of the union lies in one such space, together with the section $1$; conversely every ratio from one such space belongs to $L_R$. This proves the agreement with Iitaka dimension when $R$ is Cartier and explains the definition for Weil $R$.

Connected Stein factorization makes $K$ algebraically closed in $\mathbf C(Z)$. Consequently, if $r=0$, then $L_R=K$ and $\mathcal A_R=K$. More generally, a finite algebraic enlargement of the base field causes no increase in transcendence degree; taking Stein factorization absorbs it. There is no need to bound its degree for the fibration conclusion.

The condition is on the **generic fibre**. Global Iitaka dimension zero of an exceptional divisor on a resolution is insufficient: every effective divisor exceptional for a proper birational morphism to normal projective $X$ already has global Iitaka dimension zero, whereas its restriction to a moving generic fibre can be big.

## Proof of the trace bound

Take a common projective resolution

$$
W\xrightarrow{a}X,
\qquad W\xrightarrow{b}Z,
\qquad P=g^*H,
\qquad D=a_*b^*P.
$$

Since $X$ is smooth, $D$ is integral Cartier. The imported linear system has no fixed prime: generation of $P$ permits a member avoiding the centre on $Z$ of each relevant prime valuation. Thus $D$ is movable. Pullback and pushforward of effective divisors give graded injections

$$
R(T,H)\hookrightarrow R(Z,P)\hookrightarrow R(X,D).
\tag{4}
$$

In particular the Iitaka field $K(D)$ contains $K$, and $\kappa(X,D)\ge k$.

Represent a section of $mD$ by a rational function $u\in\mathbf C(X)=\mathbf C(Z)$. Let $Q$ be a horizontal prime of $Z$ represented on $X$. The vertical divisor $P$ has coefficient zero at $Q$, and its trace has coefficient zero at the corresponding prime of $X$. The section inequality on $X$ therefore implies $\operatorname{ord}_Q(u)\ge0$.

Every codimension-one point of $Y$ outside $R$ arises from such a horizontal prime. Hence the restriction of $u$ to the generic fibre has poles only in $R$, and

$$
u\in\mathcal A_R.
$$

Ratios of all positive-degree sections consequently satisfy

$$
\boxed{K\subseteq K(D)\subseteq L_R.}
\tag{5}
$$

Taking transcendence degrees over $\mathbf C$ proves (2). No bound on the pole order as a function of $m$ is needed: the field inclusion alone bounds Iitaka dimension. Omitted vertical primes still impose no condition on functions along the generic fibre.

If $1\le\kappa(X,D)\le2$, choose a sufficiently small effective klt multiple of $D$. The supplied ordinary minimal-model theorem gives a terminating directed program. Movability excludes negative divisorial contractions, and pseudoeffectivity excludes the Mori-fibre alternative; the threefold program therefore consists of smooth Calabi–Yau flops. Log abundance on the nef endpoint makes the transform of $D$ semiample. Its connected-fibre morphism has base dimension $\kappa(X,D)$, proving the fibration statement.

The inputs are *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, 2026-09-24, [Corollary `cor:ordinary`](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), and *Log abundance in characteristic zero*, 2026-09-24, [Theorem `thm:main`](../input/openai/log-abundance/sections/introduction.tex), both at supplied source commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`. They are used directly under their effective-boundary hypotheses. [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2/8.3](https://arxiv.org/html/2507.00973v1) then gives the uniform Hodge bound for these fibred flop models and therefore for $X$.

## A smooth model for the fibre support

The pole algebra can be computed after resolution without losing track of exceptional valuations. Let

$$
\pi:\widetilde Y\longrightarrow Y
$$

be a projective resolution over $K$, and let $\widetilde R$ be the union of the strict transform of $R$ and **all** $\pi$-exceptional primes. Then

$$
\boxed{\mathcal A_R=\mathcal A_{\widetilde R},
\qquad L_R=L_{\widetilde R}.}
\tag{6}
$$

A function regular away from $R$ pulls back regularly there; any additional pole on the resolution must lie among the listed exceptional primes. Conversely, a function whose poles upstairs lie only in $\widetilde R$ has nonnegative valuation at every prime of $Y$ outside $R$. Normality of $Y$ makes it regular on the whole complement. This proves (6), even when an exceptional prime was added over the complement of $R$.

Thus the criteria below may be checked on a smooth projective generic fibre model, provided the full exceptional correction in (6) is retained. They are unchanged by a finite algebraic extension of $K$: sections of the proper divisorial systems commute with flat field extension, and their Iitaka dimensions do not change.

## Geometric tolerance criterion

Each of the following gives a usable bound for $r$.

**An actual exceptional support.** Suppose there is a proper birational morphism $\pi:Y\to Y_0$ to a normal projective variety and every component of $R$ is $\pi$-exceptional. Any $u\in\mathcal A_R$ has nonnegative valuation at every prime of $Y_0$, hence is globally regular there. The constant field is $K$ after Stein factorization. Therefore $r=0$. A merely rational further model is insufficient; missing divisorial inequalities on the other side must not be discarded.

**A vertical support on a surface.** Suppose $\dim Y=2$ and $Y$ admits a proper morphism to a curve for which every component of $R$ is vertical. Restricting $u\in\mathcal A_R$ to that morphism's normal proper generic fibre makes it constant there. After its Stein factorization, $L_R$ is contained in the function field of the curve, so $r\le1$. This permits the main theorem with $k=1$.

**A nef annihilator on a surface.** Suppose $Y$ is smooth projective of dimension two over the algebraic closure of $K$, and there is a nonzero nef real divisor class $Q$ such that $QR=0$. Then $R$ is not big. Otherwise a decomposition $R\equiv A+G$ with $A$ ample rational and $G$ effective rational gives $QR=QA+QG>0$, a contradiction. Thus $r\le1$. If additionally $Q^2>0$, then $r=0$: any nonzero movable part $M$ of a multiple of $R$ has $QM=0$, and Hodge index gives $M^2<0$, contradicting $M^2\ge0$ for a movable system. No rationality or semiampleness of $Q$ is needed for this test.

**A negative-semidefinite curve configuration.** Suppose $Y$ is a smooth projective surface and the intersection matrix of the geometric irreducible components $C_i$ of $R$ is negative semidefinite. Then $r\le1$. Indeed, if some $|mR|$ had two-dimensional image, remove its fixed part. One member of the resulting movable system is an effective divisor supported on the $C_i$, since the particular member $mR$ contains the fixed part. Its square would be positive for a generically finite surface system, contradicting the matrix sign. If the matrix is negative definite, every nonzero movable part would instead have negative square; hence all $|mR|$ consist of a single divisor and $r=0$.

For the last test, a convenient certificate is a positive vector $w$ with $Qw\le0$, where $Q=(C_iC_j)$. Since the off-diagonal entries are nonnegative, writing $x_i=w_i y_i$ gives

$$
x^TQx
=\sum_i w_i(Qw)_i y_i^2
-\sum_{i<j}Q_{ij}w_iw_j(y_i-y_j)^2\le0.
\tag{7}
$$

If each connected component of the intersection graph contains an index with $(Qw)_i<0$, equality forces $x=0$, so the matrix is negative definite. The number of components need not be bounded.

These conditions concern the whole support, not just the self-intersection or birational type of each component separately. Uniruledness of a horizontal threefold divisor by itself does not supply any of the required matrix, contraction, or nef-annihilator data.

## The curve fibre limitation

When $k=2$, the generic fibre is a normal projective curve. Any nonzero effective $R$ has positive degree and therefore $\kappa(Y,R)=1$. Hence the full pole algebra criterion gives $k+r=3$ as soon as a genuine horizontal omission remains. At this base dimension, a support-only tolerance theorem cannot improve on completeness without additional information restricting which permitted poles actually occur in source sections.

This is a limitation of the upper bound, not a claim that every such source divisor is big. In particular, the actual source section field may be a proper subfield of $L_R$ when $Z$ also contracts prime divisors of $X$.

## Restoring source inequalities on a graph

The correction in (6) preserves the pole field of a **fixed** open generic fibre. It does not say that every resolution-exceptional prime should be omitted from the actual source section test.

On a common smooth graph $W\xrightarrow{a}X$, $W\xrightarrow{b}Z$, a prime exceptional for $b$ may be represented by a prime on $X$. Its valuation inequality is then a genuine source condition and must be retained. Let $R_X$ on the generic fibre of $W\to T$ consist only of the horizontal $a$-exceptional restrictions. It is contained in the strict transform of $R$ together with the $b$-exceptional support, but some of those added primes can be absent from $R_X$.

Applying (2) on the graph with $R_X$ therefore gives a potentially stronger bound than first allowing all poles in the resolution correction (6). In particular, it can yield a fibration even when the original normal-model pole field has full relative transcendence degree. The stronger graph theorem below identifies the resulting field exactly. This supplies a precise version of tolerating omitted valuations after a further model: the further model must restore the inequalities at actual divisors of $X$, rather than merely discard additional exceptional divisors.

## Relation to a smooth graph and the remaining gap

On a smooth graph resolution $a:W\to X$ with a connected morphism $g:W\to T$, let $Y=W_\eta$ and let $R$ be the restriction of all horizontal $a$-exceptional primes. Triviality of $K_X$ gives

$$
K_W=\sum_i a_iE_i,
\qquad a_i\in\mathbf Z_{>0},
$$

and restriction to the generic fibre gives $K_Y\sim\sum_{E_i\text{ horizontal}}a_i(E_i|_Y)$. This effective divisor has support exactly $R$, so

$$
\kappa(Y,R)=\kappa(Y).
\tag{8}
$$

The stronger field equality and its detailed vertical-pole-clearing proof are recorded in [the generic-surface production note](horizontal-surface-production.md). It gives the exact formula

$$
\boxed{\kappa(X,D)=k+\kappa(Y).}
\tag{9}
$$

Thus, over a curve, generic surface Kodaira dimension zero produces a surface fibration, while Kodaira dimension one produces a genus-one fibration, on smooth flop models. Generic surface Kodaira dimension two gives a big movable trace and remains outside this boundedness argument. The linked note also derives a sufficient condition from the arithmetic genera and total intersection valences of the actual canonical support.

These conclusions concern an actual rational quotient with complete projective generic fibre; a covering family of curves without such a quotient is a different situation.

The present criterion is useful even when the reduced image of extraction on a finite target is big: it tests the actual omitted sheets on the normalization's generic fibre. A big target image does not itself prove that this smaller sheet support has maximal pole field.

No general mechanism producing one of these relative support conditions for every strict projective Calabi–Yau threefold has been proved. In the remaining sector, the omitted horizontal support may admit a pole field of full generic-fibre dimension. Further progress needs a production theorem for a contraction, a nef annihilator, or a nonbig generic support, or a bound on the actual source section field despite a large permitted pole field. The unrestricted Hodge-bound question remains unresolved.
