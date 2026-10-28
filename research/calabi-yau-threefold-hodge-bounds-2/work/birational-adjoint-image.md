# The extracted boundary of a birational adjoint image

Date: 2026-10-28. Starting state: `610b294`. Status: new exact hyperplane decomposition and full discrepancy-weighted extraction budget, proved below and pending separate mathematical review. The original jet construction, its adjoint identification, and the absence of contracted source primes are inherited inputs. This note concerns that original system, not the generated $1536$-multiple construction.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, with its actual nef minimum selector $H$. Let $U\subseteq H^0(X,H)$ be the full jet system under consideration and

$$
A=H^0(X,H\otimes\mathcal J(\mathfrak b_U)).
$$

Assume the $U$-image is three-dimensional, no genuine prime of $X$ is contracted by that map, and the field of ratios of $A$ is $\mathbf C(X)$. The last condition says that the complete canonical map of the resolved general $U$-surface is birational. Write $p=\dim A-1$ and assume $p\ge5$, as holds in the application.

Let $T$ be the normalization of the projective $A$-image in $\mathbf P^p$, and let $L$ be the pullback of its hyperplane line bundle. Thus $L$ is ample Cartier and the associated morphism is finite birational onto that projective image. Put $w=L^3$.

**Theorem.** The rational volume form of $X$ defines an effective canonical Weil divisor

$$
K_T=\sum_{E\text{ extracted over }X}k_EE,
\qquad k_E\in\mathbf Z_{>0}.
\tag{1}
$$

A general hyperplane belonging to the $U$-subsystem splits as

$$
\boxed{L\sim S_T+D_T,\qquad 0\le D_T\le K_T,}
\tag{2}
$$

where $S_T$ is the main canonical surface image and $D_T$ is the entire fixed divisorial part of this subsystem on $T$. If $P$ is the generated canonical moving divisor of the smooth general $U$-surface, then

$$
\boxed{w=P^2+L^2D_T.}
\tag{3}
$$

Define the full discrepancy-weighted extracted degree

$$
\eta:=L^2K_T=\sum_E k_E\deg_L(E).
\tag{4}
$$

Write $w-1=q(p-3)+\epsilon$, with $0\le\epsilon<p-3$, and set

$$
\pi(w,p-2)=\binom q2(p-3)+q\epsilon.
$$

Then

$$
\boxed{
0\le w-P^2\le\eta,
\qquad \eta\in2\mathbf Z_{\ge0},
\qquad \eta\le2\pi(w,p-2)-2-2w.}
\tag{5}
$$

If the image extracts any prime, $\eta\ge2$ and therefore

$$
\boxed{w\ge3p-6.}
\tag{6}
$$

In the precise strip $q=3$, the stronger explicit budget is

$$
\boxed{\eta\le4(w-3p+7).}
\tag{7}
$$

This controls every extracted prime on the normalized image, including primes arising from residual base loci. It does not assume ordinary marked-point singularities, rational singularities of $T$, or a rational Cartier canonical divisor on $T$.

## The two base ideals and the hyperplane divisor

Choose a common smooth resolution $a:W\to X$ of the full base ideals of $U$ and $A$, and of the map to $T$. Write $b:W\to T$ and

$$
a^*H=M_U+B_U=M_A+B_A,
\qquad M_A=b^*L.
$$

The moving divisors are generated. The [exact adjoint fixed-part identity](cubic-branch-canonical-budget.md#exact-canonical-fixed-coefficient-on-the-generic-surface) gives

$$
\Delta:=B_U-B_A\ge0,
\qquad F:=K_W-\Delta\ge0,
\tag{8}
$$

where $K_W$ is the divisor of the pulled-back source volume form. For a smooth general member $Y\in|M_U|$,

$$
P=M_A|_Y,\qquad K_Y=P+F|_Y,
\tag{9}
$$

and this is the complete canonical moving/fixed decomposition. All normalization and further base corrections remain in (8).

Because $U\subseteq A$, a source prime with two-dimensional $U$-image also has two-dimensional $A$-image. Thus no prime of $X$ is contracted by the birational map to $T$. The primes on $T$ not represented on $X$ have positive integral discrepancy over the smooth $X$. Pushing $K_W$ down to $T$ proves (1). Pushing $M_A=Y+\Delta$ gives (2), with $S_T=b_*Y$ and $D_T=b_*\Delta$. The inequality $D_T\le K_T$ follows from (8).

The subsystem on $T$ has no further fixed prime: after subtracting $D_T$, its strict transform is the generated $U$-system. Intersecting (2) with $L^2$ gives (3), since $L^2S_T=M_A^2M_U=P^2$. This explains exactly how an ambient hyperplane can contain extracted surface components in addition to the main canonical surface.

At a represented first blowup of a marked smooth point, $k_E=2$. If that prime survives on $T$, its coefficient in $D_T$ is an integer $j\in\{0,1,2\}$, while its generic intersection with $Y$ has canonical fixed coefficient $2-j$. This is only a coefficient statement; it does not assert that every first exceptional plane survives or that its image has a prescribed degree.

## The complete extracted support is rigid

Every genuine prime of $X$ is represented on $T$, and $K_T$ has coefficient zero at those primes. Consequently a rational function representing a section of $\mathcal O_T(nK_T)$ has no pole at any prime of $X$. Normality and projectivity of $X$ make it constant. Hence

$$
\boxed{h^0(T,\mathcal O_T(nK_T))=1\quad\text{for every }n\ge0.}
\tag{10}
$$

Here $\mathcal O_T(nK_T)$ is the divisorial sheaf; no Cartier hypothesis is needed. Every effective divisor supported on the extracted primes is bounded above by a sufficiently large multiple of $K_T$, so all its positive multiples also have exactly one section. In particular the full extracted support, $D_T$, and $K_T-D_T$ have divisorial Iitaka dimension zero when nonzero.

Thus the fixed hyperplane support in (2) cannot itself supply a positive-dimensional Iitaka map. This does not make it contractible on a chosen projective model, and it does not imply that $T$ has canonical or even rational singularities.

## The smooth sectional curve gives the full budget

Take two sufficiently general hyperplanes and let $C$ be their complete-intersection curve on $T$. Since $T$ is normal, its singular locus has dimension at most one. The two general hyperplanes avoid that locus in their intersection. Bertini gives a smooth integral $C\subset T_{\rm reg}$. Its image is an integral nondegenerate degree-$w$ curve in $\mathbf P^{p-2}$, and the finite normalization map is birational on this curve. The image curve may be singular; its normalization is $C$.

Nondegeneracy can also be checked on $T$: a linear form vanishing on $C$ restricts on the first integral hyperplane section to a scalar multiple of the second, and their difference is a scalar multiple of the first. Thus exactly the two chosen linear equations vanish identically on $C$.

Adjunction takes place entirely in the smooth locus, and gives

$$
\boxed{2g(C)-2=2w+L^2K_T=2w+\eta.}
\tag{11}
$$

This proves parity in (5). The classical Castelnuovo bound for the geometric genus of a nondegenerate degree-$w$ curve in $\mathbf P^{p-2}$ gives $g(C)\le\pi(w,p-2)$. The same bound applies if the projective image curve is singular, since its geometric genus is no larger than its arithmetic genus. For a primary account of the genus-bound argument, see [Eisenbud–Green–Harris, *Higher Castelnuovo theory*, §1](https://eisenbud.github.io/papers/pdfs/1993-002.pdf). Substitution in (11) proves the final inequality in (5); the first follows from $D_T\le K_T$.

If $K_T\ne0$, ampleness of $L$ and (1) give $\eta>0$, hence $\eta\ge2$. The explicit Castelnuovo formula then forces (6): for $q\le2$ the right side in (5) is negative, and for $q=3$ it equals

$$
4\epsilon-4=4(w-3p+7).
$$

Positive even $\eta$ forces $\epsilon\ge2$. Values $q\ge4$ already satisfy (6) for $p\ge5$. This also proves (7).

## A uniform sublinear budget in the specified system

For the actual one-fewer-point system of [the source-alignment theorem](contracted-support-alignment.md), put

$$
m=\lfloor V^{1/4}\rfloor,\qquad D_m=m(m+1)(m+2),\qquad
N=\left\lfloor\frac{V-36}{D_m}\right\rfloor-1.
$$

The recorded large-volume range ensures $m\ge27$, absence of contracted source primes, and the inherited nefness of $a^*H-(m-2)\sum E_i$. The adjoint valuation inequalities at the marked points give, on the common resolution, an effective difference between the pullback of this nef divisor and $M_A$. Since both are nef,

$$
w=M_A^3\le V-N(m-2)^3<V.
\tag{12}
$$

The floor estimate $N\ge(V-36)/D_m-2$ and $V<(m+1)^4$ imply

$$
w<11m^3+24m^2+78m+56+9/m<12m^3.
\tag{13}
$$

Meanwhile the full jet count and the adjoint section injection give

$$
p\ge\dim U-1\ge\frac{V-ND_m}{6}-1
\ge\frac{D_m}{6}+5,
\qquad p-3>m^3/6.
\tag{14}
$$

The elementary estimate $\pi(w,p-2)\le(w-1)^2/(2(p-3))$ in the Castelnuovo formula now yields the complete weighted support bound

$$
\boxed{\eta<\frac{w^2}{p-3}<864m^3\le864V^{3/4}.}
\tag{15}
$$

In particular the number of extracted primes on $T$ is less than $864V^{3/4}$, since every $k_E$ and every $\deg_L(E)$ is a positive integer. The constant is deliberately coarse; the exact bound (5) is stronger.

There must be an extracted prime here. Otherwise no source prime is contracted or extracted, so the prime-divisor tests identify the full section spaces of $nL$ on $T$ and $nH$ on $X$ for every $n$, giving $w=V$, contrary to (12). Thus (6) applies to this specified birational branch.

## Remaining geometric requirement

The new control is on the full discrepancy-weighted degree of every extracted boundary component, not only on a marked collection or a prescribed ordinary singularity. It is compatible with arbitrary residual base and nonnormality of the projective image before normalization.

No argument here forces the narrow $q=3$ strip, bounds $w,p$, or turns the rigid extracted support into a new integral movable source class. The general budget (15) still has the same sublinear scale as the produced canonical surface. Nor does (10) provide the singularity and Cartier hypotheses needed to run a canonical program directly on $T$. These are genuine remaining requirements; no contraction, fibration, or unrestricted Hodge bound is inferred from the hyperplane decomposition alone.
