# A genus reduction for successive curve blowup

Date: 2026-10-23. Status: new deductions with the proofs below, pending independent review. This note records the completed part of the successive-centre investigation. It gives degree bounds for several two-centre configurations and eliminates a specific source of negative terms in the genus identity by contracting a curve on the base. It does not claim a bound for every sequence of curve blowups.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with Picard number one, primitive ample numerical generator $L$, and $d=L^3$. Blow up a smooth connected curve $B_1$, and then the strict transform of a different smooth connected curve $B_2$. Assume that $B_1$ and $B_2$ meet transversely in $N>0$ distinct points. Suppose the resulting smooth projective threefold $Y$ has a global morphism

\[
 q:Y\longrightarrow T
\]

with connected fibres onto a normal projective surface. Write $g$ for its general fibre genus, $F$ for a general fibre, $e=p^*L\cdot F$, and $k=2g-2$.

The following are proved below.

* If the second exceptional divisor is horizontal, its multiplicity coefficient satisfies $b_2\leq A^2(E_2\cdot F)$ for every ample Cartier divisor $A$ on $T$.
* If it is vertical and $b_2>0$, then $N\leq k$ and $g(B_2)\leq g$. Its projective normal bundle becomes trivial after an étale cover of degree at most $\lfloor k/N\rfloor^3$.
* If $T=\mathbf P^2$, then $e\leq k^2$ when $E_1\cdot F=0$ or when $b_1=b_2$. If $E_1\cdot F=1$ and $E_2\cdot F>0$, then $e\leq k^2-2$. In genus two the latter case gives $e\leq2$ and $d\leq216$.
* More generally, a terminal vertical curve blowup whose centre has normal bundle of degree zero can be removed after a contraction on the base, provided $q$ is equidimensional, $T$ is smooth, and its image curve $\Gamma$ is smooth. The general fibre and $e$ are unchanged. If $-\Gamma^2=t$ and an original exceptional ruling maps to $\Gamma$ with degree $m$, then

\[
 \boxed{g-1=t m^2\bigl(g(C)-1\bigr).}
\tag{1}
\]

The two-centre statements are made on the model immediately after those two curve blowups. Later point blowups are covered only when the established point-descent argument actually removes all of them. A retained horizontal point divisor after intersecting curve blowups is not included by implication.

## The intersection identity for two transverse centres

Put $h_i=g(B_i)$, $\ell_i=L\cdot B_i$, and $s=A^2$. Write $E_1$ for the total transform of the first exceptional divisor and $E_2$ for the second exceptional divisor. Here the total transform $E_1$ is also its strict transform: the second centre meets, but is not contained in, the first exceptional divisor. As a surface, $E_1$ is the blowup of the original ruled surface at $N$ distinct points.

For $H=p^*L$ and $D=q^*A$, write

\[
 D\equiv aH-b_1E_1-b_2E_2,
 \qquad a\in\mathbf Z_{>0},\quad b_1,b_2\in\mathbf Z_{\geq0}.
\tag{2}
\]

The coefficients are multiplicities of the movable pushdown system. Let $r_i=E_i\cdot F\geq0$. The canonical divisor and fibre identities give

\[
 K_Y=E_1+E_2,\qquad
 r_1+r_2=k,\qquad
 ae=b_1r_1+b_2r_2.
\tag{3}
\]

In particular $g\geq2$, since $a,e>0$ and the right side of the last equality could not otherwise be positive.

For the second centre $C_2\subset Y_1=\operatorname{Bl}_{B_1}X$, one has

\[
 K_{Y_1}\cdot C_2=N,\qquad
 \deg N_{C_2/Y_1}=2h_2-2-N.
\tag{4}
\]

The usual curve-blowup formulas, including $E_1E_2^2=-N$ and $E_1^2E_2=0$, give

\[
 \begin{aligned}
 sr_1&=2b_1\bigl(a\ell_1-b_1(h_1-1)\bigr)-Nb_2^2,\\
 sr_2&=2b_2\bigl(a\ell_2-b_2(h_2-1)\bigr)
       +Nb_2(b_2-2b_1).
 \end{aligned}
\tag{5}
\]

For each intersection point, the strict transform of the old exceptional ruling has $D$-degree $b_1-b_2$. Nefness therefore gives

\[
 b_1\geq b_2.
\tag{6}
\]

If $r_2>0$, the second line of (5) is $b_2$ times a positive integer. Hence

\[
 \boxed{b_2\leq sr_2.}
\tag{7}
\]

This divisibility argument applies to any terminal horizontal curve exceptional divisor, without requiring the corresponding term $\delta_i$ in the telescoping identity to be nonnegative. It does not bound coefficients of earlier divisors which have subsequently been modified.

## A vertical second exceptional divisor

Assume $r_2=0$ and $b_2>0$. The image $\Gamma=q(E_2)$ is a curve: the positive $D$-degree $b_2$ on every original ruling excludes a point image. The morphism from an original ruling $\mathbf P^1$ onto $\Gamma$ shows that its normalization is rational. Let $m\geq1$ denote the degree of this map; the degree is independent of the ruling.

Each of the $N$ curves in $E_1\cap E_2$ is an original ruling of $E_2$. Viewed on $E_1$, these are $N$ disjoint exceptional curves of its surface blowup, and each maps onto $\Gamma$ with degree $m$. On the other hand, $E_1\to T$ is generically finite of degree $r_1=k$. Over the generic point of $\Gamma$ it is finite. Counting the $Nm$ points supplied by these distinct curves gives

\[
 \boxed{Nm\leq k.}
\tag{8}
\]

This argument allows ramification and additional inverse-image curves; both can only increase the total generic degree.

Here is a second restriction. For any vertical prime divisor $E$ and $D=q^*A$ one has $DE^2\leq0$. Indeed, cut by a general pullback of a sufficiently ample curve on the base. On the resulting smooth surface, the restriction of $E$ is vertical for a curve fibration, so the fibre intersection form is negative semidefinite. This is the same argument used in the [disjoint-centre descent](disjoint-curve-base-genus-bound.md#descent-of-the-vertical-curve-blowup).

Write $D=\pi_2^*D_1-b_2E_2$, $u=D_1\cdot C_2$, and $n=\deg N_{C_2/Y_1}$. Since $D^2E_2=0$,

\[
 2u=b_2n,
 \qquad
 DE_2^2=-u+b_2n=u\leq0.
\tag{9}
\]

Thus $n\leq0$. Combining (4), (8), and (9) yields

\[
 N\leq k,
 \qquad
 h_2\leq\frac N2+1\leq g.
\tag{10}
\]

There is also a bound on the twisting of the ruled surface. Take the Stein factorization of $E_2\to\Gamma$,

\[
 E_2\xrightarrow{\psi}\mathbf P^1\longrightarrow\Gamma.
\]

Let $G$ be a general smooth connected fibre of $\psi$ and let $w$ be the degree of $G\to C_2$. This is also the degree of an original ruling under $\psi$, so $w\leq m$. Adjunction on a ruled surface, using $G^2=0$, gives

\[
 2g(G)-2=w(2h_2-2).
\tag{11}
\]

Consequently $G\to C_2$ is étale by Riemann–Hurwitz. Choose three distinct smooth fibres $G_1,G_2,G_3$ of $\psi$, and take a connected component $C'$ of their fibre product over $C_2$. It is an étale cover of degree at most $w^3$. On $E_2\times_{C_2}C'$, the three fibres give three disjoint sections. A projective-line bundle with three disjoint sections is trivial: the unique fibrewise projective coordinate sending them to $0,1,\infty$ gives a global trivialization. Therefore

\[
 E_2\times_{C_2}C'\simeq C'\times\mathbf P^1,
 \qquad
 \deg(C'/C_2)\leq\left\lfloor\frac{k}{N}\right\rfloor^3.
\tag{12}
\]

The elementary transformation of the normal bundle at the transverse intersection points has the exact sequence

\[
 0\longrightarrow N_{C_2/Y_1}
 \longrightarrow N_{B_2/X}
 \longrightarrow\bigoplus_{P\in B_1\cap B_2}k_P
 \longrightarrow0.
\tag{13}
\]

Locally this follows by choosing coordinates with $B_1=(y,z)$ and $B_2=(x,z)$: on the blowup chart along $B_2$, the normal coordinate $z$ is replaced by $z/y$, so the normal-bundle map has determinant vanishing once. Thus the modification length, the centre genus, and the étale degree needed to trivialize the projective normal bundle are all bounded in this vertical case. The degree $L\cdot B_2$ is not bounded by this argument.

## Degree bounds over the projective plane

Assume $T=\mathbf P^2$ and take $A=\mathcal O_{\mathbf P^2}(1)$, so $s=1$.

If $r_1=0$, then $r_2=k>0$. Equations (3) and (7) immediately give

\[
 e\leq b_2k\leq k^2.
\tag{14}
\]

If $b_1=b_2=b>0$, the first line of (5) becomes

\[
 r_1=b\bigl(2a\ell_1-b(2h_1-2+N)\bigr).
\]

When $r_1>0$, this gives $b\leq r_1$; when $r_1=0$, (7) instead gives $b\leq r_2$. In either case $e\leq bk\leq k^2$. The same proof over an arbitrary normal base gives the polarization-dependent estimate $e\leq A^2k^2$.

There is a sharper calculation when $r_1=1$ and $r_2>0$. The morphism $f= q|_{E_1}:E_1\to\mathbf P^2$ is then birational. Thus $h_1=0$, and for $D_E=D|_{E_1}$,

\[
 D_E^2=1,
 \qquad K_{E_1}\cdot D_E=-3.
\tag{15}
\]

The second equality follows from the relative canonical divisor of the birational morphism: every exceptional curve has zero intersection with $f^*A$.

Before the $N$ surface point blowups, the restricted divisor has square $2b_1(a\ell_1+b_1)$ and canonical intersection $-2a\ell_1-4b_1$. Hence (15) reads

\[
 \begin{aligned}
 2b_1(a\ell_1+b_1)-Nb_2^2&=1,\\
 -2a\ell_1-4b_1+Nb_2&=-3.
 \end{aligned}
\]

Eliminating $N$ gives the useful exact identity

\[
 \boxed{2(b_1-b_2)(a\ell_1+b_1-b_2)
 =(b_2-1)(2b_2-1).}
\tag{16}
\]

It first excludes $b_2=0$. Since $a\ell_1\geq1$ and $b_1\geq b_2$, it implies $b_1\leq2b_2-1$. Now $b_2\leq r_2$, and $r_2=k-1$, so

\[
 \begin{aligned}
 e&\leq b_1+b_2r_2\\
  &\leq(r_2+2)b_2-1\\
  &\leq r_2(r_2+2)-1
   =k^2-2.
 \end{aligned}
\tag{17}
\]

The accepted [covering-degree inequality](curve-center-multiplicity.md) $d\leq27e^3$ converts (14) and (17) into volume, and hence boundedness and Hodge, bounds for these classes. In particular, $(g,r_1,r_2)=(2,1,1)$ gives $e\leq2$ and $d\leq216$.

## Descent when the terminal normal bundle has degree zero

The following lemma is independent of the two-centre assumption. Its extra hypotheses are stated explicitly.

Let $W$ be a smooth projective threefold, let $\pi:Y=\operatorname{Bl}_C W\to W$ blow up a smooth connected curve $C$ of genus $h$, and let $E$ be the exceptional divisor. Suppose

* $q:Y\to T$ is a global equidimensional morphism with connected fibres onto a smooth projective surface;
* its general smooth fibre has genus $g\geq2$;
* $\Gamma=q(E)$ is a smooth curve;
* for an ample Cartier $A$ on $T$, $q^*A=\pi^*D_0-bE$ with $b>0$;
* $\deg N_{C/W}=0$.

Then there is a projective birational contraction $\beta:T\to T_0$ and a global morphism $q_0:W\to T_0$ with connected fibres such that

\[
 q_0\circ\pi=\beta\circ q.
\tag{18}
\]

The exceptional locus of $\beta$ is exactly $\Gamma$, and $q_0$ is still equidimensional. Its general fibre agrees with that of $q$. If $W$ also maps birationally to the original $X$, the degree $e$ is therefore preserved.

To prove the lemma, put $u=D_0\cdot C$ and $n=\deg N_{C/W}=0$. Since $E$ is vertical, $D^2E=0$ for $D=q^*A$, and the blowup formula gives $2bu-b^2n=0$. Thus

\[
 u=0,\qquad DE^2=-u+bn=0.
\tag{19}
\]

Cut by a general ample base curve meeting $\Gamma$ transversely. On the resulting smooth fibred surface, $E$ restricts to a vertical divisor of square zero. The kernel of the intersection matrix of a connected fibre is generated by its full fibre cycle. Each restriction therefore has the whole fibre as its support. It follows that, over the generic point of $\Gamma$, no component of a $q$-fibre lies outside $E$.

Equidimensionality now matters. Every divisor in $q^{-1}(\Gamma)$ must dominate $\Gamma$; a divisor mapping to a point would be a two-dimensional fibre. Since $q^*\Gamma$ is Cartier on the smooth $Y$, the preceding generic conclusion gives globally

\[
 q^*\Gamma=cE
 \qquad\text{for some integer }c\geq1.
\tag{20}
\]

For an original ruling $P\simeq\mathbf P^1$ of $E\to C$, the equality $D\cdot P=b>0$ shows that $P\to\Gamma$ is nonconstant. Since $\Gamma$ is assumed smooth, it is $\mathbf P^1$. Let the degree be $m\geq1$. Intersecting (20) with $P$, using $E\cdot P=-1$, gives

\[
 m\Gamma^2=-c.
\tag{21}
\]

Thus $\Gamma^2=-t$ for an integer $t\geq1$, and $c=mt$.

For completeness, the required projective contraction follows directly from a contraction theorem for a klt surface pair. For an ample Cartier divisor $A_T$ on $T$, the rational divisor

\[
 H_T=A_T+\frac{A_T\cdot\Gamma}{t}\Gamma
\]

is nef and big and its zero face is exactly $\mathbf R_{\geq0}[\Gamma]$. Set $\Delta=(1-1/t)\Gamma$. The pair $(T,\Delta)$ is klt and

\[
 (K_T+\Delta)\cdot\Gamma=-1.
\]

After clearing denominators in $H_T$, [Fujino, Theorem 16.4](https://www.math.kyoto-u.ac.jp/~fujino/fundamental-rims-final.pdf) contracts exactly this face to a normal projective surface $T_0$. Its non-log-canonical-locus condition is empty here.

The composite $\beta q$ is constant on every fibre of $\pi$: the only nontrivial fibres are the original rulings in $E$, and all map into the contracted $\Gamma$. The reduced graph over $W$ is proper and quasi-finite, hence finite; it is birational to the normal $W$, so is an isomorphism. This proves (18). The identities $\pi_*\mathcal O_Y=\mathcal O_W$, $q_*\mathcal O_Y=\mathcal O_T$, and $\beta_*\mathcal O_T=\mathcal O_{T_0}$ give connected fibres for $q_0$. Over $\beta(\Gamma)$ the support of the fibre is exactly $C$, by (20); elsewhere equidimensionality is unchanged. Thus $q_0$ is equidimensional.

There is a precise genus cost. Equation (20) and connectedness show that $E\to\Gamma$ has connected fibres. Let $G$ be its general smooth fibre. It has degree $m$ over $C$, and ruled-surface adjunction with $n=0$ gives

\[
 E\cdot G=0,
 \qquad
 K_Y\cdot G=K_E\cdot G=2m(h-1).
\]

On a general transverse base curve, the special fibre cycle is $cG$, whereas a general fibre has canonical degree $2g-2$. Thus

\[
 g-1=cm(h-1)=tm^2(h-1),
\tag{22}
\]

as asserted in (1). In particular $h\geq2$, $t\leq g-1$, and $m^2\leq g-1$. For $g=2$, necessarily $t=m=c=1$ and $h=2$; the base contraction is then an ordinary $(-1)$-curve contraction.

In terms of the successive-blowup identity, $n=0$ means $K_W\cdot C=2h-2$, and (19) gives

\[
 \delta=D_0\cdot C-b(h-1)=-b(h-1).
\]

This can be a negative term of arbitrarily large magnitude as the base polarization varies. The lemma removes the entire blowup and contracts the redundant base curve, while preserving the general genus and degree. It provides an actual cancellation mechanism, rather than assuming all $\delta_i$ nonnegative.

## Remaining restriction

For two transverse centres, the general unequal-multiplicity case with $r_1\geq2$ is not bounded here, including the vertical second-divisor case. The intersection count, centre genus, and projective normal-bundle twisting are controlled in that vertical case, but the embedding degree and earlier multiplicity can still enter (5) through cancellation.

For the degree-zero descent lemma, smoothness of $\Gamma$ and the stated equidimensionality and base smoothness hypotheses are additional assumptions. They have not been proved automatic for an arbitrary resolution of a rational fibration. A terminal vertical centre with negative normal-bundle degree can occur as only part of the fibre over its image curve; equation (20), and therefore this descent argument, does not follow in that case.

These conclusions leave the general successive or infinitely near curve-centre bound, and the separate passage from an open covering family to a global morphism, unresolved.

## Further continuation

The [normal-base descent theorem](normal-base-vertical-descent.md) removes the base and image-curve smoothness assumptions from the degree-zero lemma. A finite transverse surface proves the image boundary is plt, hence a smooth rational curve. The contraction and descent work directly over the normal base, preserving global equidimensionality, genus and degree, with $g-1=cm(h-1)$. The negative-normal-degree case remains outside the theorem.
