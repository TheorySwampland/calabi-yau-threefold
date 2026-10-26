# Fixed-model finiteness for a conic sign

Scope correction: 2026-10-27. The normal-divisor theorem below is retained. The former unconditional finite discard of all nonnormal type-III divisors is replaced by a finite discard only for the explicit semismooth double-cover conic model. [Brown–Wemyss, Proposition 9.14 and Remark 9.17](https://arxiv.org/html/2610.31073v1#S9.SS4) show that the smooth-centre classification does not cover every crepant divisor-to-curve contraction.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold over $\mathbf C$, and assume

\[
c_2(X)D>0\qquad\text{for every }0\ne D\in\operatorname{Nef}(X)_{\mathbf R}.
\tag{1}
\]

Fix an ample integral divisor $H$. Then only finitely many normal exceptional divisors $E$ of primitive type-III contractions satisfy

\[
\boxed{HE^2\leq0.}
\tag{2}
\]

The normal conic surfaces may have Du Val singularities, their base genera may vary, and no bound on their discriminant degrees is assumed. In particular, the result is not restricted to the smooth $N\leq7$ range. The proof is a deduction from a uniform nef-threshold bound, the two-dimensional ambient restriction space, and bounded-degree Hilbert schemes. It does not use the adjoint differential-sheaf budget.

Moreover, the nonnormal type-III exceptional divisors with the full semismooth conic geometry of [the normalization setup](nonnormal-type-iii-budget.md#geometric-setup) form a finite set under (1), by the Chern calculation in that scope. Consequently, any infinite sequence consisting of normal divisors and divisors in that specified conic class must, after removing finitely many terms, consist of normal surfaces with

\[
HE^2>0.
\tag{3}
\]

For an unrestricted sequence, there is an additional alternative: infinitely many nonnormal divisors outside that conic class. Thus the high-rank nonfibred branch in [the cubic-boundary reduction](high-rank-cubic-boundary.md) cannot escape through infinitely many normal divisors of the sign charged by the adjoint budget. This note does not remove either (3) or the additional nonnormal alternative.

## Uniform nef correction

Replace $H$ by a positive multiple if necessary so it is very ample; the sign in (2) is unchanged. Put

\[
h=H^3,\qquad c=c_2(X)H.
\]

Strict positivity on the entire real nef cone, together with compactness of its slice $H^2D=1$, gives a constant $\varepsilon>0$, depending on $X,H$, such that

\[
c_2(X)D\geq\varepsilon H^2D
\qquad(D\text{ nef}).
\tag{4}
\]

For the normal type-III exceptional divisors used in the theorem, [Uehara, Lemma 1.7, arXiv p. 8](https://arxiv.org/pdf/math/0312498#page=8) gives

\[
E+4H\quad\text{nef}.
\tag{5}
\]

Hence, writing $m=H^2E$,

\[
\varepsilon(m+4h)\leq c_2(X)E+4c.
\tag{6}
\]

This use of (1) is essential. Positivity only on integral nef classes, or on a selected face, is not substituted for the uniform inequality (4).

## Balanced restriction identity

Let $p:E\to B$ be the normal conic exceptional surface, let $g=g(B)$, and let $f$ be a general fibre. Set

\[
M=H|_E,\qquad d=Mf=Hf>0,\qquad a=-MK_E=-HE^2.
\]

The image of $N^1(X)\to N^1(E)$ has dimension two. Indeed, all vertical curves map to the one contracted numerical ray, and a horizontal curve adds at most one dimension. Restrictions of a pullback ample divisor from the target and of $E$ itself are independent: they span $f$ and $K_E$, since $K_Ef=-2$. This is also the numerical image statement in [Uehara, Fact (iii), arXiv p. 6](https://arxiv.org/pdf/math/0312498#page=6).

Consequently, for some real number $b$,

\[
M\equiv-\frac d2K_E+b f.
\tag{7}
\]

The standard intersection pairing of Cartier divisors on the normal surface applies here; alternatively pull everything back to its Du Val resolution. Using $f^2=0$ and $K_Ef=-2$, (7) gives

\[
m=d a-\frac{d^2}{4}K_E^2.
\tag{8}
\]

The conic morphism has $p_*\mathcal O_E=\mathcal O_B$ and $R^1p_*\mathcal O_E=0$, so $\chi(\mathcal O_E)=1-g$. Adjunction and threefold Riemann–Roch therefore give

\[
c_2(X)E=12(1-g)-2E^3=12(1-g)-2K_E^2.
\]

Combining this with (8),

\[
\boxed{c_2(X)E=12(1-g)+\frac{8m}{d^2}-\frac{8a}{d}.}
\tag{9}
\]

For the sign $a\geq0$, and for every $g\geq0$, this implies

\[
c_2(X)E\leq12+\frac{8m}{d^2}.
\tag{10}
\]

No bound on $g$, the number of singular fibres, or the number of Du Val points is needed in this estimate.

## Two bounded-degree alternatives

Put $B_0=12+4c>0$. From (6) and (10), after dropping the positive term $4\varepsilon h$,

\[
\left(\varepsilon-\frac8{d^2}\right)m\leq B_0.
\tag{11}
\]

Every divisor under consideration therefore satisfies at least one of

\[
\boxed{m\leq\frac{2B_0}{\varepsilon}}
\qquad\text{or}\qquad
\boxed{d^2<\frac{16}{\varepsilon}.}
\tag{12}
\]

The first alternative contains only finitely many exceptional divisors. One may use [Uehara, Lemma 1.8(ii), arXiv p. 8](https://arxiv.org/pdf/math/0312498#page=8), with the interior curve class $z=H^2$. Geometrically, it is the bounded-degree finiteness of these rigid prime divisors.

For completeness, the second alternative also gives finiteness, by a different boundedness argument. For each positive integer $d$ below the bound in (12), the Hilbert scheme of curves in the fixed polarized $X$ with polynomial $dt+1$ has finitely many irreducible components. A general fibre $f\simeq\mathbf P^1$ of $p$ avoids the singularities of $E$ and has normal sequence

\[
0\longrightarrow\mathcal O_{\mathbf P^1}
\longrightarrow N_{f/X}
\longrightarrow\mathcal O_{\mathbf P^1}(-2)
\longrightarrow0.
\]

It splits because $H^1(\mathbf P^1,\mathcal O(2))=0$. Thus

\[
h^0(N_{f/X})=1.
\tag{13}
\]

The fibres of $p$ already give a nonconstant one-dimensional family through $[f]$. Equation (13) says that the Hilbert scheme is smooth of dimension one there and has a unique local irreducible component. The open family of smooth fibres is dense in that component, and the image of its universal family is exactly $E$. Distinct exceptional divisors must therefore use distinct Hilbert components. There are finitely many allowed $d$ and finitely many such components for each $d$, proving finiteness in the second alternative.

Together, the alternatives prove (2).

## Nonnormal divisor

For the full semismooth smooth-centre conic model specified in [the budget note](nonnormal-type-iii-budget.md#geometric-setup), the proof of [Uehara, Proposition 2.4, arXiv pp. 10–11](https://arxiv.org/pdf/math/0312498#page=10) gives, on the fixed threefold,

\[
7-7h^{2,1}(X)\leq E^3\leq7,
\qquad
-2\leq c_2(X)E\leq6h^{2,1}(X)-2
\tag{14}
\]

for every member of that specified class. Under (1), the functional $c_2(X)$ lies in the interior of the closed cone of curves. Lemma 1.8(ii) then makes this set finite. The application of Uehara's Theorem 2.7(ii) to all nonnormal members used the same classification input; it is not an independent replacement for the omitted vertical nonnormal case. The retained finiteness conclusion does not require the absence of small contractions.

The recorded proof therefore controls the specified nonnormal conic family, while an unrestricted vertical nonnormal family remains unbounded by this argument. Normal singular divisors satisfying (2) are included in the theorem.

## Consequence and remaining case

Assume in addition that $\rho(X)>40$, there is no small extremal contraction, and no proper fibration exists. If the wall-accumulation deduction in [the cubic-boundary note](high-rank-cubic-boundary.md) supplies infinitely many type-III contractions, the present result gives the following alternative for every chosen fixed ample $H$: infinitely many normal exceptional divisors with $HE^2>0$, or infinitely many nonnormal divisors outside the specified conic class. It does not force the first alternative alone.

If the additional nonnormal alternative is independently known to be finite, then one ample $H$ with only finitely many positive-sign normal members would close this wall-accumulation argument. Without that extra input, the claimed fibration implication is not established here.

For a smooth conic surface, the remaining sign is $M K_E>0$. It is compatible with sufficiently large discriminant degree, so the primitive restriction identity alone does not rule it out. The coefficient $-8a/d$ in (9) then has the opposite sign, and the upper bound (10) is unavailable. The theorem supplies a fixed-model finiteness result for a broad sign-defined class, not a bound for all exceptional conic surfaces or a uniform Hodge bound across models.

For normal contractions, the remaining sign is finite if $\operatorname{Sing}(V(F))\cap R_2=\varnothing$, by [the singular-cubic extension](singular-cubic-type-iii-finiteness.md) of the earlier smooth-cubic argument; this normal-contraction theorem does not require strict Chern positivity. The [reducible-cubic](reducible-cubic-contraction-finiteness.md) and [linear-Hessian](linear-hessian-contraction-finiteness.md) arguments give further restrictions on the normal subsequence. Any application of those notes to discard all nonnormal divisors by the present note requires the additional conic-scope or finiteness hypothesis just stated. A normal residual infinite sequence must use a nonlinear component on an irreducible cubic with low-rank singularities.

[The conic-accumulation note](conic-hessian-accumulation.md) records a further condition on such a sequence. For $m=H^2E$, $s=HE^2>0$, and a general fibre $f$, the split rank-two form gives a positive integer $j=2m/(Hf)$ satisfying $c_2(X)E\,m-4js=12(1-g)m+2j^2$. At a normalized nef limit $\alpha$, numerical dimension two allows $j$ to be fixed after extraction; numerical dimension one forces $j\to\infty$ and produces a real nef point of $\operatorname{Sing}(V(F))\cap R_2$. These necessary conditions do not yet give finiteness in the nonlinear residual branch.

Status: the normal theorem and the explicitly scoped nonnormal deduction are retained, pending independent review. The unrestricted nonnormal finite-discard and its unconditional fibration consequence are not established by the recorded proof.
