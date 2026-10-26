# Contraction finiteness for a reducible intersection cubic

Date: 2026-10-12. This note proves a restriction on primitive divisorial contractions when the projective intersection cubic is reducible. The rank calculation and its geometric consequences are deductions recorded pending independent review. Reducibility refers to the intersection form, not to the Calabi–Yau threefold.

Scope repair: 2026-10-27. The unrestricted Chern upper bound and finiteness conclusion are retained by replacing the smooth-centre calculation with relative vanishing over the actual reduced integral centre. Its arithmetic genus, rather than the genus of its normalization, enters the formula. The extra normalized double-cover description remains restricted to the explicit semismooth conic class.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold, with

\[
V=N^1(X)_{\mathbf Q},\qquad n=\rho(X)\ge4,\qquad
F(v)=v^3.
\]

Assume that $F$ is geometrically reducible. Then it factors over $\mathbf Q$ as $F=\ell Q$, with $\ell$ linear and $Q$ quadratic, and the following hold.

* Every primitive type-III exceptional divisor $E$, including a nonnormal one, satisfies

    \[
    \boxed{\ell(E)=0,\qquad E^3=0,\qquad HE^2<0}
    \tag{1}
    \]

    for every ample $H$.
* Its reduced integral centre $C$ has arithmetic genus $g=p_a(C)$, and

    \[
    \boxed{c_2(X)E=12(1-g)\le12.}
    \tag{2}
    \]

    In particular, if $E$ is smooth and has $N$ ordinary reducible conic fibres, then

    \[
    \boxed{(g,N)=(0,8)\quad\text{or}\quad(1,0).}
    \tag{3}
    \]
* There is no primitive type-II contraction on $X$.

If in addition

\[
c_2(X)D>0\qquad\text{for every }0\ne D\in\operatorname{Nef}(X)_{\mathbf R},
\tag{4}
\]

then $X$ has only finitely many primitive divisorial contractions. This finiteness does not require the absence of small contractions.

Consequently, under (4), if $\rho(X)>40$ and there is no small extremal contraction, reducibility of the intersection cubic forces a proper algebraic fibration. This closes the reducible-cubic branch of [the high-rank wall-accumulation alternative](high-rank-cubic-boundary.md). The irreducible singular-cubic case is outside this result.

## Nonconicality and factorization

Let $T$ be the symmetric trilinear intersection form, so $F(v)=T(v,v,v)$. For an ample class $H$, the form

\[
q_H(u,v)=T(H,u,v)
\]

is nondegenerate by Hodge index. If the directional derivative $D_vF$ vanished identically, polarization would give $T(v,-,-)=0$, and then $q_H(v,-)=0$. Thus $v=0$. The cubic is nonconical, including after extension to $\mathbf C$.

A geometrically reducible cubic is either a linear form times a geometrically irreducible quadratic, or a product of three linear forms with multiplicity allowed. The latter depends on at most three linear coordinates and is conical when $n\ge4$. In the former case the linear factor is unique, hence its hyperplane is Galois invariant. It can therefore be chosen over $\mathbf Q$, and the quadratic factor is rational as well.

Write

\[
Q(v)=B(v,v)
\]

for a symmetric rational bilinear form $B$. Nonconicality immediately gives

\[
\operatorname{rad}B\cap\ker\ell=0,
\qquad\operatorname{rank}B\ge n-1.
\tag{5}
\]

Indeed, the directional derivative of $F=\ell Q$ along a vector in that intersection vanishes identically. The second assertion follows because a subspace of dimension at least two would meet the hyperplane $\ker\ell$ nontrivially.

## Rank-two Hessian locus

For $e\in V$, put $q_e=T(e,-,-)$. Polarization gives

\[
3q_e(u,v)=\ell(e)B(u,v)+\ell(u)B(e,v)+\ell(v)B(e,u).
\tag{6}
\]

Suppose $a=\ell(e)\ne0$. If $v\in\ker q_e\cap\ker\ell$, substitute $u=e$ in (6) to get

\[
2aB(e,v)=0.
\]

Equation (6) then gives $B(v,-)=0$. By (5), $v=0$. Hence $\ell$ is injective on $\ker q_e$, and

\[
\boxed{\ell(e)\ne0\quad\Longrightarrow\quad
\operatorname{rank}q_e\ge n-1.}
\tag{7}
\]

On the other hand, if $\ell(e)=0$, equation (6) is the symmetric product of the two linear forms $\ell$ and $B(e,-)$, so its rank is at most two. Consequently, for $n\ge4$,

\[
\boxed{\{[e]:\operatorname{rank}q_e\le2\}
=\mathbf P(\ker\ell).}
\tag{8}
\]

For nonzero $e$ in this hyperplane, $B(e,-)\ne0$ by (5). The rank is two unless $B(e,-)$ is proportional to $\ell$, in which case it is one. There is at most one projective rank-one point, since $B$ is injective on $\ker\ell$. Thus the entire rank-two Hessian locus is classified without assuming smoothness of either component of the projective cubic.

## Type-III divisor, including the nonnormal case

Let $f:X\to Y$ be primitive of type III, with exceptional divisor $E$ and reduced integral centre $C=f(E)$. The centre is not assumed smooth. Denote by $\gamma$ a general whole conic fibre over a smooth general point of $C$, including both components when the generic conic is reducible.

The numerical image of $N_1(E)\to N_1(X)$ has dimension two, and $E\gamma=-2$. These statements cover all type-III divisors in [Uehara, Notation (v), p. 4, and Fact (iii), p. 6](https://arxiv.org/pdf/math/0312498#page=4); normality is not assumed there.

It follows that the ambient divisor restriction space has dimension two and $q_E$ has rank at most two. To see that its rank is exactly two even for nonnormal $E$, choose an ample Cartier divisor $A$ on $Y$ and put $D=f^*A$. If $s=2\deg(A|_C)>0$, then

\[
D^2E=0,\qquad DE^2=-s<0.
\tag{9}
\]

The matrix of $q_E$ on the span of $E,D$ has determinant $-s^2$. Thus

\[
\operatorname{rank}q_E=2.
\]

Equations (7)–(8) now force $\ell(E)=0$, hence $E^3=0$.

The sign statement in (1) follows on this same two-dimensional quotient, without a normal-surface calculation. Write

\[
H=xE+yD\pmod{\ker q_E}.
\]

Since $EHD>0$, equation (9) gives $x<0$. Since $EH^2=-2sxy>0$, one has $y>0$. Therefore

\[
HE^2=-sy<0.
\tag{10}
\]

Thus the positive-sign exceptional divisors left over in [the fixed-model sign theorem](fixed-model-conic-sign-finiteness.md) cannot occur for this reducible cubic.

The Euler characteristic does not require the special fibres to be conics or the centre to be smooth. Since the relative cone of $f$ is one ray and $E\gamma=-2$, the divisor $-E$ is relatively ample. Relative Kawamata–Viehweg vanishing gives $R^1f_*\mathcal O_X(-E)=0$. Also

\[
f_*\mathcal O_X(-E)=\mathcal I_C.
\]

Indeed, a regular function on $Y$ pulls back to a function vanishing on the integral Cartier divisor $E$ exactly when it vanishes on the reduced integral centre $C$. This is the [centre-defect calculation](internal-flop-centre-conductor.md#centre-defect-as-a-higher-direct-image), whose vanishing argument does not require normality of $E$.

The target is canonical and has rational singularities, so $R^1f_*\mathcal O_X=0$. Every fibre of a type-III contraction has dimension at most one, hence $R^2f_*\mathcal O_X(-E)=0$. Pushing forward the Cartier sequence

\[
0\longrightarrow\mathcal O_X(-E)\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_E\longrightarrow0
\]

therefore gives, for $p=f|_E$,

\[
p_*\mathcal O_E=\mathcal O_C,\qquad
R^1p_*\mathcal O_E=0,\qquad
\chi(\mathcal O_E)=\chi(\mathcal O_C)=1-p_a(C)\le1.
\]

The last inequality uses that $C$ is an integral projective curve, so $h^0(\mathcal O_C)=1$ and $p_a(C)=h^1(\mathcal O_C)\ge0$. Since $E$ is a Cartier surface in the smooth threefold, adjunction and threefold Riemann–Roch give

\[
2E^3+c_2(X)E=12\chi(\mathcal O_E).
\tag{11}
\]

Combining this with $E^3=0$ proves (2).

For a smooth conic surface, the centre is smooth and $E^3=8(1-g)-N$, so (3) follows. More generally, [Wilson, Lemma 3.2, p. 8](https://arxiv.org/pdf/alg-geom/9707008#page=8) identifies $8(1-g)-E^3$ with a nonnegative weighted count of the singular fibres of a normal conic surface. Thus the normal singular case also has $g\le1$ and total weighted count at most eight. These fibre-count assertions are not applied to an arbitrary vertically nonnormal exceptional divisor.

For a nonnormal divisor satisfying the full [semismooth smooth-centre conic setup](nonnormal-type-iii-budget.md#geometric-setup), there is a stronger description. With $g'$ the genus of the base of its normalized ruling, [Uehara, Remark 2.5, p. 12](https://arxiv.org/pdf/math/0312498#page=12) gives $E^3=7-3g'-4g$. Hence $3g'+4g=7$, and nonnegative integral genera force $g=g'=1$. The normalized double cover of the base is then unramified, and $c_2(X)E=0$. The unrestricted conclusion for other nonnormal divisors is (2), with arithmetic genus; this double-cover classification is not inferred from it.

## Type-II exclusion

Suppose instead that $f:X\to Y$ were primitive of type II, contracting its exceptional divisor $E$ to a point. The image of $N^1(X)$ on $E$ is one-dimensional: pullbacks from $Y$ restrict numerically trivially, and the relative Picard number is one. It is generated by $E|_E$.

Moreover, $-E|_E$ is ample, so $E^3>0$. This holds for a nonnormal exceptional surface as well, since it only uses the degree of an ample Cartier divisor on a projective surface. Therefore $q_E$ has rank one. Equation (7) forces $\ell(E)=0$, contradicting $E^3=\ell(E)Q(E)>0$.

Thus no primitive type-II contraction exists. In this step alone the rank estimate already suffices for $n\ge3$ when a nonconical factorization $F=\ell Q$ is given.

## Strict Chern positivity and fibration

Under (4), compactness of the nef slice $H^2D=1$ gives a constant $\varepsilon>0$ with $c_2(X)D\ge\varepsilon H^2D$ for every nef $D$. The [independent nef-correction theorem after finite discard](type-iii-positive-sign-finiteness.md#uniform-nef-correction-after-finite-discard), from Uehara's Lemma 1.6, gives $E+2H$ nef for all but finitely many primitive type-III contractions. This does not require the semismooth classification. For that tail, (2) yields

\[
\varepsilon(H^2E+2H^3)
\le c_2(X)(E+2H)
\le12+2c_2(X)H.
\]

Thus $H^2E$ is bounded. The same tail-correction argument places the integral classes $E+2H$ in a bounded nef slice, giving finitely many numerical classes. A class cannot contain two distinct exceptional primes: a general ruling component of one has negative intersection with it, whereas its intersection with a distinct effective prime is nonnegative. Each prime supports at most two primitive contraction rays. Adding the finitely many discarded contractions proves finiteness for normal and nonnormal divisors together.

There are therefore finitely many primitive divisorial contractions, while type II is absent altogether. If additionally $n>40$ and no small extremal contraction exists, [the high-rank cubic-boundary theorem](high-rank-cubic-boundary.md) says that absence of a proper fibration would force infinitely many primitive birational walls. The available types have all been excluded or made finite, a contradiction.

The strict positivity hypothesis is used for finiteness, not for the rank classification, the sign in (1), the individual conic bound (3), or the type-II exclusion. The argument does not control small contractions, and it does not prove a uniform Hodge bound across different threefolds. Its new conclusion is that the strictly Chern-positive, high-rank, nonfibred, no-small-contraction residual case must have an irreducible intersection cubic.

Status: complete conditional deduction as written, pending independent review. Only this new note was created; no summary, old note, or commit was changed.
