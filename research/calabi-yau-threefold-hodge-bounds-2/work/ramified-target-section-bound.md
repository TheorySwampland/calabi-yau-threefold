# A section bound for a ramified finite target

Date: 2026-10-28. Starting state: f2a94a1. Status: new actual index-cover construction and target section bound, with proofs below, pending separate mathematical review. The construction uses the original smooth Picard-one minimum and its pulled-back Cartier divisor. It does not produce a successful common frame.

An actual finite image with nonzero divisorial ramification has a canonical Gorenstein Fano cover of controlled degree and volume. Its inherited first section space has dimension at most $39$, independently of the degree of the map from the source. This gives explicit bounds for the ramified outputs of the [common-projection test](common-projection-repair.md). A quasi-étale image with noncanonical singularities can still be uniruled; that separate case is not covered by the new Fano argument.

## The actual finite-image theorem

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, and let $H$ be its ample positive integral movable-volume minimum. Suppose there is an actual finite surjective morphism

$$
h:X\longrightarrow S,\qquad H=h^*A,
\tag{1}
$$

where $S$ is normal and $A$ is ample generated Cartier. Put $D=\deg h$ and $v=A^3$. No normality assumption is imposed on an earlier raw projective image: in that application, $S$ is its normalization and $A$ is the pulled-back hyperplane bundle.

**Theorem.** The target is $\mathbf Q$-factorial and klt. Let $R_h$ be the integral ramification divisor in

$$
K_X=h^*K_S+R_h.
\tag{2}
$$

There is an integer $m\ge0$ with $R_h\equiv mH$, and $m=0$ exactly when $h$ is quasi-étale.

If $R_h\ne0$, then

$$
-K_S\sim_{\mathbf Q}mA,\qquad 1\le m\le4.
\tag{3}
$$

Let $\ell$ be the order of $K_S+mA$ in the Weil divisor class group. There is an actual connected cyclic quasi-étale cover

$$
\pi:S'\longrightarrow S,\qquad \deg\pi=\ell,
\qquad A'=\pi^*A,
\tag{4}
$$

such that $S'$ is canonical Gorenstein Fano and

$$
-K_{S'}\sim mA',\qquad
\boxed{m^3\ell v\le72.}
\tag{5}
$$

In particular, $\ell\le72$ and

$$
\boxed{h^0(S,A)\le39.}
\tag{6}
$$

The following sharper section bounds retain the ramification coefficient:

| $m$ | Bound for $(A')^3=\ell v$ | Bound for $h^0(S,A)$ |
| --- | --- | --- |
| $1$ | $72$ | $39$ |
| $2$ | $9$ | $11$ |
| $3$ | $2$ | $5$ |
| $4$ | $1$ | $4$ |

These are target bounds. The source itself satisfies only

$$
\boxed{H^3=Dv\le\frac{72D}{m^3\ell}}
\tag{7}
$$

from this theorem alone. An uncontrolled branched-cover degree is not removed by (5).

## Finite norm gives the divisor descent

First, every Weil divisor on $S$ is $\mathbf Q$-Cartier. Here is the finite-norm argument, which does not assume flatness of $h$.

For a prime Weil divisor $B$ on $S$, define its pullback cycle using the ramification indices at the height-one discrete valuation rings. It is an integral Weil divisor on smooth $X$, hence Cartier. Near the finite fibre over any chosen point of $S$, that Cartier divisor has one rational local equation: an invertible module over the corresponding semilocal ring is free. Shrink the target so that the equation is valid on its whole inverse image. Its field norm has divisor

$$
h_*h^*B=D B
\tag{8}
$$

on that open set. Thus $DB$ is locally principal. This proves $\mathbf Q$-factoriality and makes $K_S$ and the pullback in (2) well defined.

At every height-one point of $S$, the ordinary ramification formula gives the nonnegative integral coefficient $e-1$ in $R_h$. Hence $R_h$ is effective and integral on $X$.

For a divisorial valuation $u$ over $S$, choose a divisorial extension $w$ to $\mathbf C(X)$ with ramification index $e_w$. Comparing canonical divisors on the normalized base change of a model carrying $u$ gives the log-discrepancy formula

$$
e_w A_S(u)=A_X(w)+\operatorname{ord}_w(R_h).
\tag{9}
$$

The right side is positive, since $X$ is smooth and $R_h$ is effective Cartier. In fact it is at least one and $e_w\le D$. Thus $S$ is klt, with log discrepancies at least $1/D$. No canonical-singularity conclusion is inferred from (9).

The minimum property makes $H$ primitive in the numerical Cartier lattice modulo torsion. Indeed, any smaller positive integral generator is ample at Picard rank one and would have smaller positive movable volume. Therefore

$$
R_h\equiv mH,\qquad m\in\mathbf Z_{\ge0}.
\tag{10}
$$

Since $H$ is ample, an effective divisor has zero $H^2$-degree only if it is zero. This proves $m=0\iff R_h=0$.

Strictness gives $\operatorname{Pic}^0(X)=0$, so a numerically trivial Cartier divisor is torsion. Consequently $R_h\sim_{\mathbf Q}mH$. Equations (1)–(2) imply

$$
h^*(K_S+mA)\sim_{\mathbf Q}0.
$$

Pushing a principal multiple down by the field norm gives

$$
\boxed{K_S+mA\sim_{\mathbf Q}0.}
\tag{11}
$$

For $m>0$, this also proves that $-K_S$ is ample. The integral value of $m$ is essential: replacing the original minimum by a high multiple would replace it by a small positive rational number and would lose the section bound below.

## The actual cyclic Fano cover

Assume $m>0$, and set $B=K_S+mA$. It is an integral $\mathbf Q$-Cartier Weil divisor which is $\mathbf Q$-linearly trivial. Choose the least $\ell>0$ with $\ell B$ principal. The usual cyclic algebra

$$
\bigoplus_{i=0}^{\ell-1}\mathcal O_S(-iB)
\tag{12}
$$

with multiplication defined by a trivialization of $\ell B$, followed by normalization, constructs (4). Minimality of $\ell$ makes this cover connected: a proper power of its defining rational function would make a smaller positive multiple of $B$ principal.

At every codimension-one point, $B$ is Cartier and the construction is the root of a unit after choosing a local generator. It is therefore étale there. This proves quasi-étaleness, without introducing a global smooth cover.

Finite discrepancy comparison preserves klt singularities under this quasi-étale cover. Moreover,

$$
K_{S'}+mA'=\pi^*(K_S+mA)\sim0.
\tag{13}
$$

Thus $K_{S'}$ is Cartier. Klt singularities with Cartier canonical divisor are canonical: discrepancies are integral and strictly greater than $-1$. It follows that $S'$ is canonical Gorenstein Fano.

The bound for canonical Gorenstein Fano threefolds is

$$
(-K_{S'})^3\le72;
\tag{14}
$$

see [Prokhorov, *On the degree of Fano threefolds with canonical Gorenstein singularities*, Theorem 1.5](https://arxiv.org/pdf/math/0405347#page=2). Substituting (13) proves (5). Since $A$ is ample Cartier and generated, $v=A^3$ is a positive integer. Hence $m^3\le72$ and $m\le4$.

## The first section count

Put $a=(A')^3=\ell v$ and

$$
P(t)=\chi(S',\mathcal O_{S'}(tA')).
$$

This is a cubic polynomial with leading coefficient $a/6$. Klt Fano vanishing gives $P(0)=1$. Gorenstein Serre duality and (13) give

$$
P(t)=-P(-m-t).
$$

Comparing coefficients yields the exact polynomial

$$
\boxed{
P(t)=\frac a6t^3+\frac{ma}{4}t^2+
\left(\frac{m^2a}{12}+\frac2m\right)t+1.
}
\tag{15}
$$

Kawamata–Viehweg vanishing applies to $A'=K_{S'}+(m+1)A'$, so

$$
\boxed{
h^0(S',A')=
\frac{(m+1)(m+2)}{12}a+1+\frac2m.
}
\tag{16}
$$

Together with $m^3a\le72$ and integrality of $a$, this gives the table above. In particular the maximum is $39$ at $m=1$. Pullback of sections along the finite dominant $\pi$ is injective, proving (6).

Equivalently, a nonzero section of $A'$ embeds $H^0(S',A')$ into $H^0(S',mA')$, and (15) gives

$$
h^0(S',-K_{S'})=\frac{(-K_{S'})^3}{2}+3\le39.
$$

The polynomial argument supplies the finer rows without a classification of the individual Fano targets.

## Consequence for an actual common component

Return to the [common quotient](common-quotient-production.md)

$$
q:X\longrightarrow T,\qquad H=q^*A_T,\qquad
d=\deg q,\qquad w=A_T^3,\qquad r=h^0(T,A_T).
\tag{17}
$$

Let an actual subsystem $E\subset H^0(T,A_T)$ contain the original four-frame and define a finite map

$$
f:T\longrightarrow S,\qquad e=\deg f>1,\qquad
A_T=f^*A_S.
$$

Write $n=\dim E$ and $k=r-n$. Apply the theorem to the actual composite $h=fq:X\to S$.

If that composite has nonzero divisorial ramification, then

$$
\boxed{
n\le39,\qquad
r\le k+39,\qquad
w\le6(k+39).
}
\tag{18}
$$

The last inequality uses the inherited $w\le6r$ on the common canonical quotient. For a maximal component of the full-algebra coefficient locus, $E$ is the entire first section space of the normalized target; for any smaller subsystem, the inequality $n\le h^0(S,A_S)$ is sufficient.

There is also a degree-based version, with no codimension hypothesis:

$$
\boxed{
w=eA_S^3\le\frac{72e}{m^3\ell}\le72e.
}
\tag{19}
$$

A uniform bound for $e$ therefore bounds the inherited common-quotient cube explicitly in this ramified branch. The earlier [degree-independent theorem](common-quotient-production.md#bounded-target-volume-bounds-the-degree-as-well) applies to $q$, which is quasi-étale, and then bounds the original source. It is not applied to the branched composite $h$.

If the component satisfies the accepted half-dimension condition

$$
r\le2n-3,
$$

then the ramified branch has the sharper absolute bounds

$$
\boxed{r\le75,\qquad w\le450.}
\tag{20}
$$

These two constants are asserted only for the ramified branch.

For comparison, if the normalized image is nonuniruled, the earlier [common-frame cyclic-character theorem](common-defect-production.md#the-cyclic-eigensheaf-count-bounds-the-defect) gives

$$
r\le2(k+1).
\tag{21}
$$

Thus, for a nonbirational projection whose composite is ramified **or** whose normalized image is nonuniruled,

$$
\boxed{r\le\max\{k+39,\ 2k+2\}.}
\tag{22}
$$

This explicitly states the disjunction needed for that combined estimate. Under the half-dimension condition, the nonuniruled alternative is already impossible by (21).

## The quasi-étale noncanonical remainder

If $R_h=0$, the norm argument gives only $K_S\sim_{\mathbf Q}0$. It gives no Fano cover and no bound (6). In particular, quasi-étale quotients of Calabi–Yau varieties can be uniruled when their singularities are noncanonical. For finite group quotients, the exact distinction is [Kollár–Larsen, *Quotients of Calabi–Yau varieties*, Theorem 10](https://math.nyu.edu/~tschinke/.manin/submitted/kollar.pdf#page=4): nonuniruledness requires both absence of divisorial ramification and canonical singularities.

Consequently (18), (20), and (22) are not universal estimates for every nonbirational common projection. The quasi-étale noncanonical uniruled case remains outside this new section bound. The existing common-defect theorem still bounds a supplied half-dimension component by its previous degree-at-most-thirty argument; no explicit value $450$ is substituted in that remaining case.

No step here forces the coefficient locus to have a useful component. A finite ramified target is now constrained by the actual minimum and an actual index cover, while finding a successful frame or another source-field operation remains open.
