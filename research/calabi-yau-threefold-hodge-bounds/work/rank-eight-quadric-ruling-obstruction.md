# Rank-eight quadric and ruling projection

Research date: 2026-10-22. Status: new deductions, pending separate mathematical review. This note studies a rank-eight route to the unrestricted Hodge question. It proves existence of a low-rank quadratic relation under an absolute Chern threshold and shows that every rank-one sequence whose Hodge sums tend to infinity eventually lies in that range. For every very ample divisor $A$, no power $mA$ with $m\ge25$ can give an embedding into a smooth six-quadric, even though low-rank relations are guaranteed for $m\ge29$ when $c_2(X)A>0$. For an actual smooth embedding in a six-dimensional quadric, it isolates a finite list of possible small ruling degrees and excludes degrees at most four when the resolved ruling projection is finite.

The result does not bound every primitive polarization or settle the unrestricted proposition. The Euler inequalities and the birational quotient theorem used below are accepted inputs from this unit.

Continuation: the [pencil extension bound](rank-eight-ruling-pencil-extension-bound.md) now closes the entire smooth six-quadric embedding class: every such strict Calabi–Yau threefold satisfies $h^{1,1}+h^{2,1}\le\max\{B_{\mathrm{fib}},6422\}$, without a Picard-rank, primitivity or linear-normality assumption. Degree greater than $169$ forces an actual morphism to $\mathbf P^1$, so enters the unit's bounded fibered class. The earlier [halfspinor reduction](rank-eight-halfspinor-reduction.md), which forced a genuine rank-six relation for primitive Picard-rank-one embeddings of degree greater than $169$, is an intermediate result. The calculations below remain useful for the broader unresolved problem of selecting a suitable projection from an arbitrary rank-eight relation.

The [clean point-vertex extension](rank-eight-clean-point-vertex-pencil-bound.md) also permits any number $N$ of reduced isolated coordinate base points: for moving ruling degrees $a+b=H^3-N$, it proves $H^3\le(\min\{a,b\}+1)^2$ or a nonconstant morphism $X\to\mathbf P^1$. The vertex contribution cancels locally, although the smaller moving ruling degree still needs control.

## Quadratic relation

Let $X$ be a smooth strict projective Calabi–Yau threefold and $H$ a very ample divisor. Write

\[
d=H^3,\qquad c=c_2(X)H,\qquad e=\int_Xc_3(X),\qquad n=h^0(X,H).
\]

Riemann–Roch and Kodaira vanishing give

\[
n=\frac d6+\frac c{12},\qquad
h^0(X,2H)=\frac{4d}3+\frac c6.
\tag{1}
\]

Assume $n\ge8$. In the projective space of quadratic forms on the $n$ homogeneous coordinates, the locus $R_8$ of forms of rank at most eight has dimension

\[
\dim R_8=8n-29.
\tag{2}
\]

Indeed a rank-eight symmetric form is specified by its kernel, of Grassmannian dimension $8(n-8)$, and a nondegenerate symmetric form on the quotient, of projective dimension $35$. Its closure is $R_8$. The space of quadrics containing the complete embedding of $X$ has codimension at most $h^0(X,2H)$. Projective intersection dimension therefore gives

\[
\dim\bigl(R_8\cap\mathbf P I_X(2)\bigr)
\ge\frac c2-29
\tag{3}
\]

whenever the right side is nonnegative. In particular,

\[
\boxed{c\ge58,\ n\ge8\quad\Longrightarrow\quad
X\text{ lies on a nonzero quadric of rank at most eight}.}
\tag{4}
\]

No surjectivity of the multiplication map in degree two is needed. The statement does not assert that the relation has rank exactly eight, that its vertex misses $X$, or that projection from the vertex is an embedding. If the vertex misses $X$, the resulting morphism is finite onto its image because its hyperplane pullback is the ample class $H$; injectivity and immersion are separate conditions.

There is a direct consequence for the rank-one part of the original question. When $\rho(X)=1$, the Hodge sum is $2-e/2$. The pairing $c$ is even by (1). If $0<c\le56$, the accepted strict inequality $e>-6c$ bounds that sum by $170$; if $c=0$, the Euler inequalities give $e=0$. If instead $n\le7$, (1) gives $d\le42$, and the [polarized Hodge estimate](polarized-bound.md) bounds the sum by $38\cdot42=1596$. Therefore every rank-one threefold with Hodge sum greater than $1596$, and every choice of its very ample $H$, satisfies the hypotheses of (4). Any rank-one sequence whose Hodge sums tend to infinity eventually has rank-at-most-eight relations. This supplies a general reduction without assuming a bound for the polarization.

## Smooth six-quadric

Suppose now that a subsystem of $H^0(X,H)$ gives a closed immersion

\[
X\hookrightarrow Q^6\subset\mathbf P^7,
\tag{5}
\]

where $Q^6$ is smooth. The immersion need not be linearly normal. Let $\alpha,\beta$ be the two classes of maximal linear $\mathbf P^3$'s. Their intersection pairing and hyperplane degrees are

\[
\alpha^2=\beta^2=0,\qquad\alpha\beta=1,
\qquad h^3\alpha=h^3\beta=1.
\]

These facts, and the description of each family of maximal planes as another smooth six-quadric, are given in [Borisov–Viaclovsky, Proposition 2.1 and Proposition 3.2](https://sites.math.rutgers.edu/~borisov/pubs/pdf/Z1p.pdf#page=2). Write

\[
[X]=a\alpha+b\beta,\qquad 0\le a\le b.
\]

Then $d=a+b$ and $[X]^2=2ab$. The tangent sequence gives

\[
c(TQ^6)=\frac{(1+h)^8}{1+2h}
=1+6h+16h^2+24h^3+\cdots.
\tag{6}
\]

In particular the third coefficient is **24**. Dividing by $c(TX)=1+c_2(X)+c_3(X)$, and using the self-intersection formula for the rank-three normal bundle of (5), gives the exact identity

\[
\boxed{2ab=24d-6c-e.}
\tag{7}
\]

The accepted [Euler inequalities](fixed-chern.md#small-positive-pairing) give $-6c\le e\le15c$, with strict upper inequality when $c>0$. Thus

\[
ab\le12(a+b),\qquad (a-12)(b-12)\le144.
\tag{8}
\]

If $a\ge13$, put $u=a-12\ge1$ and $v=b-12\ge u$. Then $uv\le144$, whence $u+v\le145$ and

\[
d\le169.
\tag{9}
\]

Order zero gives only a linear $\mathbf P^3$; the smooth order-one classification gives only $\mathbf P^3$, a smooth three-quadric, and $\mathbf P^1\times\mathbf P^2$. None has trivial canonical bundle. See [Borisov–Viaclovsky, the introduction and Theorem 2.10](https://sites.math.rutgers.edu/~borisov/pubs/pdf/Z1p.pdf#page=5). Consequently

\[
\boxed{d>169\quad\Longrightarrow\quad 2\le a\le12.}
\tag{10}
\]

This is a degree bound for the subclass $a\ge13$, not a bound for all embeddings (5). In that bounded-degree subclass, the unit's [polarized Hodge estimate](polarized-bound.md) also bounds the Hodge sum uniformly.

There is a sharper description of the remaining numerical tail. Rewriting (7) gives

\[
e+6c=(24-2a)d+2a^2.
\tag{11}
\]

For $a\le11$, the upper Euler inequality implies

\[
\frac cd>\frac{24-2a}{21}\ge\frac2{21}.
\tag{12}
\]

Here $c=0$ is already impossible by (11) and $e=0$. Thus, if $d>169$ and $c/d\le2/21$, the only remaining possibility is

\[
\boxed{a=12,\qquad e+6c=288.}
\tag{13}
\]

Neither (10) nor (13) controls $b$.

The exact branch (13) also satisfies $c^2\le1920d$. Indeed [Kanazawa, Theorem 5.3](https://arxiv.org/html/2609.17513v2#S5.SS2) gives $e\ge40d[(1-c/(10d))^{3/2}-1]$. The elementary inequality $(1-x)^{3/2}\ge1-\tfrac32x+\tfrac38x^2$ for $0\le x\le1$, together with $c\le10d$, yields $e+6c\ge3c^2/(20d)$. Substituting (13) proves the claim. It forces $c/d\to0$ along an unbounded-degree sequence in this branch, but does not bound $c$ or the Hodge sum. In primitive Picard rank one, the separate halfspinor argument cited above gives the stronger reduction to a genuine rank-six relation.

## High power obstruction

Fix $X$ and an ample divisor $A$. Put $d_0=A^3>0$ and $c_0=c_2(X)A\ge0$. There are only finitely many positive integers $m$ for which $mA$ is the hyperplane pullback of a closed immersion $X\hookrightarrow Q^6\subset\mathbf P^7$.

To prove this, suppose an unbounded sequence of such $m$ exists. The corresponding ordered bidegrees satisfy $a_m\le24$, by (8), and

\[
(12-a_m)m^3d_0
=3mc_0+\frac e2-a_m^2.
\tag{14}
\]

The right side is $O(m)$. Since $a_m$ is integral, (14) forces $a_m=12$ for every sufficiently large $m$ in the sequence. Equation (14) then becomes

\[
3mc_0+\frac e2=144.
\tag{15}
\]

If $c_0>0$, this holds for at most one $m$. If $c_0=0$, the Euler inequalities applied to a sufficiently large very ample multiple give $e=0$, contradicting (15). This proves the assertion.

When $c_0>0$, (4) nevertheless supplies rank-at-most-eight relations for all sufficiently large $m$, with the lower bound (3) growing linearly in $m$. Therefore even an arbitrarily large family of low-rank relations does not guarantee a vertex projection that embeds $X$ into a smooth six-quadric. This is a general obstruction on powers of every fixed polarization, not an isolated example. It leaves open a useful selection statement for primitive polarizations.

There is also a threshold independent of $X$ and $A$ once $A$ is very ample:

\[
\boxed{m\ge25\quad\Longrightarrow\quad
mA\text{ is not the hyperplane pullback of any closed immersion }X\hookrightarrow Q^6.}
\tag{15a}
\]

Indeed the [first-jet Schur inequality](polarized-bound.md#an-elementary-degree-estimate) gives $c_0\le10d_0$, while the accepted [Euler inequalities](fixed-chern.md#small-positive-pairing) give $-6c_0<e<15c_0$ when $c_0>0$. Integrality in (1) gives $c_0\in2\mathbf Z$, so $c_0\ge2$ in this case. If an embedding existed with $m\ge25$, its degree would exceed $169$, so $2\le a\le12$. For $a\le11$, (11) would give

\[
2m^3d_0
\le e+6mc_0
<(6m+15)c_0
\le(60m+150)d_0,
\]

which is impossible already for $m\ge7$. For $a=12$, the same identity would give

\[
288=e+6mc_0>6(m-1)c_0\ge12(m-1)\ge288,
\]

again impossible. If $c_0=0$, then $e=0$; (11) contradicts $a\le12$ directly. This proves (15a).

For $c_0>0$ and $m\ge29$, one simultaneously has $mc_0\ge58$ and $h^0(X,mA)\ge8$, so (4) guarantees the low-rank relations that cannot produce a clean six-quadric embedding. This uniform statement strengthens the fixed-polarization obstruction while leaving the primitive case open.

## Ruling projection

Return to (5), with $2\le a\le b$. Choose a general maximal plane $\Lambda\simeq\mathbf P^3$ from the family whose intersection number with $X$ is $b$. Homogeneity and generic transversality give

\[
X\cap\Lambda=\{p_1,\ldots,p_b\}
\]

scheme-theoretically, with distinct transverse points. Projection from $\Lambda$ is resolved on

\[
\mu:Y=\operatorname{Bl}_{\{p_1,\ldots,p_b\}}X\longrightarrow X.
\]

Write $E_i\simeq\mathbf P^2$ for the exceptional planes, $\overline H=\mu^*H$, and

\[
L=\overline H-\sum_iE_i.
\]

The four projection coordinates generate $L$, and

\[
f:Y\longrightarrow\mathbf P^3,\qquad
L=f^*\mathcal O_{\mathbf P^3}(1),\qquad
L^3=d-b=a,\qquad K_Y=2\sum_iE_i.
\tag{16}
\]

Thus $f$ is surjective and generically finite of degree $a$. Finiteness is not automatic: $L$ is initially only nef and big.

Each $E_i$ maps isomorphically to a plane $P_i\subset\mathbf P^3$, and these planes are distinct. For an explicit verification, write the ambient form as $q(x,y)=x\cdot y$, with $\Lambda=\{y=0\}$. At $p_i=(x_i,0)$, transversality identifies the differential of the four $y$-coordinates on $T_{p_i}X$ with the three-dimensional hyperplane $x_i\cdot y=0$. Its projectivization is precisely $E_i\to P_i$. Distinct $p_i\in\mathbf P^3_x$ give distinct dual planes $P_i$.

The unbounded quantity $b$ is therefore retained as the number of exceptional planes, and as the canonical discrepancy in (16). A bounded $a$ does not supply a bounded-volume divisor on a smooth Calabi–Yau model: $L$ lives on $Y$, whose canonical divisor is generally nonzero.

## Finite projection exclusion

**Proposition.** In the ruling setup above, if $f:Y\to\mathbf P^3$ is finite, then $a\ge5$.

Here is a proof that allows ramification along the exceptional planes and nonreduced inverse curves. A finite morphism from smooth $Y$ to smooth $\mathbf P^3$ of equal dimension is flat, by the Cohen–Macaulay flatness criterion. In particular its degree is constant and $L$ is ample.

Choose two exceptional planes $E_i,E_j$, which exist since $b\ge a\ge2$, and put $\ell=P_i\cap P_j$. The scheme

\[
C=f^{-1}(\ell)
\]

is a connected Gorenstein complete-intersection curve of two ample divisors in $|L|$. Connectedness also follows directly from the Koszul complex and Kodaira vanishing: $H^1(Y,-L)=H^2(Y,-2L)=0$. Adjunction and (16) give

\[
\omega_C=\mathcal O_C(K_Y+2L)=\mathcal O_C(2\overline H),
\qquad p_a(C)=d+1.
\tag{17}
\]

The degree calculation in (17) uses $\overline H L^2=d$. Inside $C$ are the two disjoint reduced lines

\[
C_i=E_i\cap f^{-1}(\ell),\qquad
C_j=E_j\cap f^{-1}(\ell),
\]

where these expressions mean the lines in the exceptional planes, rather than their possibly thicker structures in $C$. Both lines map isomorphically to $\ell$.

Choose a plane $P\supset\ell$ different from every $P_k$, and let $S=f^{-1}(P)$. The surface $S$ is smooth along the entirety of $C_i\cup C_j$: restriction to $E_i$ or $E_j$ is the equation of a line in a plane, with nonzero differential. Thus these lines are Cartier divisors on $S$, and adjunction gives

\[
C_i^2=C_j^2=-1,\qquad
K_S C_i=K_S C_j=-1,\qquad
C C_i=C C_j=1.
\tag{18}
\]

Write, as Cartier divisors on $S$,

\[
C=mC_i+nC_j+R,\qquad m,n\ge1,
\tag{19}
\]

where $R$ contains neither line. The residual scheme $R$, when nonempty, is Cohen–Macaulay and finite over $\ell$, hence flat. Its degree is $a-m-n$. Equations (18) give

\[
R C_i=m+1,\qquad R C_j=n+1.
\]

The exact sequence for a sum of Cartier divisors, or equivalently adjunction on $S$, now gives

\[
\boxed{p_a(C)=p_a(R)+\frac{m(m+1)}2+\frac{n(n+1)}2.}
\tag{20}
\]

For completeness, a thickness $mC_i$ has Euler characteristic $m(m+1)/2$, since its successive conormal quotients are $\mathcal O_{\mathbf P^1}(k)$ for $0\le k<m$. Its intersection length with $R$ is $m(m+1)$; the analogous assertion holds for $nC_j$, and the two thickened lines are disjoint. This proves (20) without assuming that $C$ or $R$ is reduced.

If $a=2$, the two lines exhaust the degree and $C$ is disconnected. If $a=3$, a multiplicity greater than one again exhausts the degree on disjoint supports. Otherwise $m=n=1$ and $R\to\ell$ has degree one, hence is an isomorphism. Formula (20) gives $p_a(C)=2$, contrary to (17) and $d=a+b\ge6$.

Suppose $a=4$. If $m+n=4$, connectedness fails. If $m+n=3$, the residual curve has degree one and genus zero, so (20) gives $p_a(C)=4$, contrary to $d\ge8$. It remains that $m=n=1$ and

\[
\pi:R\longrightarrow\ell\simeq\mathbf P^1
\]

is finite flat of degree two. It may be reducible or nonreduced. It contains no other exceptional line. Indeed such a line can occur only when another $P_k$ contains $\ell$. If the remaining degree is exhausted on exceptional lines, the support of $C$ is disconnected. Otherwise $C$ consists of three simple exceptional lines and a residual curve of degree one. Applying the same calculation (20) to all three disjoint exceptional lines gives $p_a(C)=3$, again impossible. This argument does not require that no three planes $P_k$ contain the same line.

Formula (20) gives $p_a(R)=d-1$. Put $M=\mathcal O_R(\overline H)$. Because $\overline H$ has degree zero on the exceptional lines,

\[
\deg M=d,\qquad\chi(R,M)=2.
\tag{21}
\]

Consequently $F=\pi_*M$ is a rank-two vector bundle of degree zero on $\mathbf P^1$, so

\[
F\simeq\mathcal O(s)\oplus\mathcal O(-s),\qquad s\ge0.
\tag{22}
\]

The line bundle $M$ is globally generated. If $s>0$, all its sections come from $\mathcal O(s)$. Global generation therefore makes the evaluation $\pi^*\mathcal O(s)\to M$ a surjection between line bundles, hence an isomorphism. Its complete linear system factors through the degree-two map $\pi$. If $s=0$, it has only two sections, so its complete system maps to $\mathbf P^1$ and cannot be generically a closed immersion on a curve of degree $d\ge8$.

Both conclusions contradict the geometry of $M$. The subsystem induced by $H^0(X,H)$ gives the blowdown $R\to X$, followed by the embedding of $X$. Since $R$ contains none of the exceptional lines, this morphism is an isomorphism onto its image away from finitely many points, including the generic scheme structure of every component. Enlarging to the complete linear system preserves that property. This proves the proposition.

Combining it with (10), an embedding of degree $d>169$ whose chosen ruling projection is finite has

\[
\boxed{5\le a\le12.}
\tag{23}
\]

The proposition excludes finite maps of the specified blowup form. It does not exclude all embedded threefolds of ruling degree three or four: their ruling maps can have positive-dimensional fibers.

## Quotient branch and remaining issue

The accepted [rationally connected quotient theorem](rationally-connected-quotient-bound.md), together with [birational regularization](birational-quotient-regularization.md), gives a further closure that does not require finiteness of the resolved ruling map. If the field extension of the ruling projection is Galois, its deck group acts birationally on $X$ with rational invariant field. The Hodge sum is therefore uniformly bounded by the existing quotient theorem, independently of $a,b$ and the original polarization. In particular every degree-two ruling projection is in that bounded subclass. For finite fundamental group and Picard rank one, the same accepted theorem bounds the primitive ample cube and Chern pairing.

Thus the ruling-projection analysis alone leaves nongalois ruling degrees $3\le a\le12$; under the additional finite-projection hypothesis, it leaves $5\le a\le12$. The small-Chern-ratio branch is the exact identity (13). These are intermediate necessary conditions, not constructions of an unbounded family. The subsequent pencil extension theorem closes the Hodge bound for all embeddings in (5), including these branches.

The remaining general selection gap is that (4) does not produce a rank-eight relation whose vertex projection embeds the original threefold; the high-power obstruction shows that such selection is false for arbitrary polarizations. Projection from a maximal plane can also contract curves, and a bounded ruling degree alone does not control its base-point discrepancy. The subsequent pencil theorem bypasses this second difficulty for embeddings in (5). For non-embedding maps, control of the covering degree, ramification or vertex contribution is still needed; the [bounded-degree ramified finite-map theorem](bounded-degree-ramified-finite-map.md) closes one conditional branch without a Galois assumption.

The usual codimension-two quadric boundedness theorem does not fill this gap: [Fania–Ottaviani](https://arxiv.org/abs/alg-geom/9705015) concerns $X^n\subset Q^{n+2}$, whereas (5) has codimension three. Likewise, arithmetically Gorenstein classifications in $\mathbf P^7$ cannot be applied to a projection without proving the required projective normality. No isolated Calabi–Yau examples or Hodge tables were added.
