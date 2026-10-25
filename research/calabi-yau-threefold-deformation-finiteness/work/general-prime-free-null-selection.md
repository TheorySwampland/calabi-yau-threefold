# Stability and cohomology in the prime-free null face

Date: 2026-10-23. Status: derived uniform stability and higher-cohomology constraints on the remaining branch; independent mathematical review remains pending. This note does not construct a rational selector, a covering null family, or a regular foliation. Unrestricted deformation finiteness remains unresolved.

Continuation: [the all-Schur Casimir obstruction](general-schur-casimir-obstruction.md) extends the symmetric-power threshold to arbitrary highest weights and nonnegative mixtures, with errors independent of representation size. On the smooth Euler-zero proportional-square branch, crossing the same threshold forces both threefold second cohomology and ample-surface first cohomology; virtual rank cancellation does not retain the required Euler sign.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(c_2(X)\ne0\). Let \(\alpha\) be nef of numerical dimension two and suppose

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0.
\tag{1}
\]

For the stability statement, impose the remaining-branch hypotheses explicitly:

* Every prime divisor \(E\) satisfies \(c_2(X)E>0\).
* The Chern-zero nef face contains no nonzero rational class.

The first hypothesis is the residual case after [selection from an arbitrary Chern-zero prime](general-singular-null-prime-selection.md). The second excludes the accepted rational nef endpoint. These hypotheses are not consequences of Euler zero alone.

**Uniform stability.** On every connected finite étale cover \(p:Y\to X\), let \(\alpha_Y=p^*\alpha\), and let \(V\) be a nontrivial irreducible tensor representation of the tangent bundle associated to \(\mathrm{SU}(3)\). This includes \(T_Y\), \(\Omega_Y^1\), and all their positive symmetric powers. Put \(r=\operatorname{rk}V\). For every ample class \(H\), every \(\epsilon\ge0\), and every proper saturated subsheaf \(\mathcal F\subset V\) of rank \(s\), one has

\[
\mu_{(\alpha_Y+\epsilon H)^2}(\mathcal F)
\le-\frac{\kappa d_Y}{s}
\le-\frac{2\kappa}{r-1}<0,
\tag{2}
\]

where \(d_Y\) is the positive generator of
\(c_2(Y)\operatorname{Pic}(Y)\subset\mathbb Z\). In particular \(d_Y\ge2\). The slope of \(V\) is zero. Thus stability persists at the rational movable curve ray \(\alpha_Y^2\), after every finite étale cover, with a uniform absolute gap throughout the ample approximation.

There is also a cohomology constraint requiring only (1) and \(c_3(X)=0\), without the two residual hypotheses. For integral approximations just outside the Chern-zero hyperplane, symmetric degree \(m\sim ct\) with

\[
c>\sqrt{6\kappa}
\tag{3}
\]

forces nonzero second cohomology with an explicit lower bound. The reciprocal threshold is exactly the necessary nef threshold of the corresponding tautological class on the projectivized tangent or cotangent bundle over an ample surface. This explains why changing the twist in the symmetric Euler argument does not immediately replace its missing Euler term.

## No rational pseudoeffective null class

Equation (1) makes \(c_2(X)\) nonnegative on the pseudoeffective divisor cone. Its kernel contains no big class, since it is a nonzero supporting functional of that cone.

Suppose \(D\) is rational, pseudoeffective, and \(c_2(X)D=0\). Its divisorial Zariski decomposition is

\[
D=P_\sigma(D)+N_\sigma(D).
\]

Both parts are pseudoeffective, and the negative part is an effective finite real combination of primes. Applying \(c_2(X)\), every term is nonnegative. Strict positivity on every prime forces \(N_\sigma(D)=0\). Thus \(D\) is movable. The accepted [movable Chern-zero nefness theorem](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef) makes it nef. The no-rational-endpoint hypothesis then gives

\[
D\equiv0.
\tag{4}
\]

This exclusion applies to rational pseudoeffective determinant classes even when no effective divisor represents them.

## Finite étale permanence and holonomy

Both residual hypotheses pass to a connected finite étale cover \(p:Y\to X\). For a prime \(E\subset Y\), the projection formula gives

\[
c_2(Y)E=c_2(X)p_*E>0.
\]

If \(D\ne0\) were rational nef and Chern-zero on \(Y\), its norm class \(p_*D\) would be rational nef and Chern-zero on \(X\). Nefness follows either by passing to a Galois closure and averaging or directly by lifting curves under the finite étale map. Moreover,

\[
(p_*D)H_X^2=D(p^*H_X)^2>0,
\]

so the norm class would be nonzero. This is impossible. The argument proving (4) therefore applies on every cover.

The [Beauville decomposition](https://www.numdam.org/article/AST_1985__126__181_0.pdf), Proposition 1 and Théorème 1, now leaves irreducible restricted holonomy \(\mathrm{SU}(3)\). An abelian-threefold cover is excluded by \(c_2(X)\ne0\). An elliptic-curve times K3 cover would supply a rational nef Chern-zero class by averaging a K3 ample pullback, as in [the product-cover selector](general-product-cover-selection.md). Consequently the fundamental group is finite, and its universal finite étale cover is a simply connected irreducible Calabi–Yau threefold.

For every ample polarization, the Ricci-flat connection makes a bundle associated to an irreducible \(\mathrm{SU}(3)\) representation Hermitian–Einstein and stable. More explicitly, equality of slopes for a proper subsheaf would force its second fundamental form to vanish, hence produce a parallel proper subspace of the representation. Irreducibility excludes that subspace. This is the usual degree-formula consequence of the holonomy input, rather than an assertion that Beauville states stability in this form.

## The determinant gap

Let \(\mathcal F\subset V\) be proper and saturated, and let \(Q=V/\mathcal F\). The bundle \(V\) has trivial determinant, so

\[
D:=c_1(Q)=-c_1(\mathcal F)
\tag{5}
\]

is an integral divisor class. It is pseudoeffective by [Campana–Păun, Theorem 1.3](https://arxiv.org/pdf/1508.02456#page=3): \(V\), and hence \(Q\), is a quotient of a cotangent tensor power. Here \(T_Y\simeq\Omega_Y^2\) follows from the trivial canonical bundle, and irreducible tensor representations are holomorphic direct summands of suitable tensor powers.

If \(c_2(Y)D=0\), equation (4) on \(Y\) gives \(D\equiv0\). The resulting zero ample slope for \(\mathcal F\) contradicts the ordinary ample stability just established. Therefore

\[
c_2(Y)D\ge d_Y>0.
\tag{6}
\]

For any integral divisor \(M\), Calabi–Yau Riemann–Roch gives

\[
12\chi(Y,\mathcal O_Y(M))=2M^3+c_2(Y)M.
\]

Thus every integral Chern degree is even, and \(d_Y\ge2\). Since \(D\) is pseudoeffective and \(\alpha_Y,H\) are nef,

\[
D\alpha_YH\ge0,\qquad DH^2\ge0.
\]

Combining these inequalities with (1) and (6) gives

\[
\begin{aligned}
\mu_{(\alpha_Y+\epsilon H)^2}(\mathcal F)
&=-\frac{D\alpha_Y^2+2\epsilon D\alpha_YH
                 +\epsilon^2DH^2}{s}\\
&\le-\frac{\kappa d_Y}{s},
\end{aligned}
\]

which proves (2). The normalization here is the ordinary intersection-theoretic slope, without dividing by the volume of the polarization.

The limiting Harder–Narasimhan or Jordan–Hölder filtration therefore cannot produce a proper zero-slope factor in this residual case, even after finite étale pullback. A foliation cannot be inferred merely by observing vanishing discriminant degree along \(\alpha\).

## A necessary tautological threshold

Let \(E_0=T_X\) or \(E_0=\Omega_X^1\), let \(S\in|H|\) be a smooth ample divisor, and write

\[
\pi:\mathbb P(E_0|_S)\longrightarrow S,
\qquad \xi=c_1(\mathcal O_{\mathbb P(E_0|_S)}(1))
\]

in the quotient convention. This projective bundle has dimension four. Since \(c_1(E_0)=0\) and \(c_2(E_0)=c_2(X)\), its pushforward identities give

\[
\pi_*\xi^2=1,\qquad
\pi_*\xi^3=0,\qquad
\pi_*\xi^4=-c_2(X)|_S.
\]

Consequently, for \(\lambda\ge0\),

\[
\int_{\mathbb P(E_0|_S)}
\bigl(\xi+\lambda\pi^*(\alpha|_S)\bigr)^4
=c_2(X)H\,(6\kappa\lambda^2-1).
\tag{7}
\]

Here \(c_2(X)H>0\) follows from (1) and \(\nu(\alpha)=2\). If the tautological class in (7) is nef, then necessarily

\[
\lambda\ge\frac1{\sqrt{6\kappa}}.
\tag{8}
\]

Ampleness requires a strict inequality. No attainment or sufficiency at this numerical threshold is asserted.

## Forced second cohomology above the reciprocal threshold

Now assume \(c_3(X)=0\). Let \(W\) be the minimal rational envelope of \(\alpha\). The rational Chern functional vanishes on \(W\). Choose integral classes by bounded-error lattice rounding,

\[
P_j=t_j\alpha+\delta_j\in\Lambda_W,
\qquad t_j\to\infty,
\qquad \delta_j\text{ bounded}.
\]

Choose an integral ample divisor \(u\), put \(d=c_2(X)u>0\), and set

\[
L_j=P_j-u,\qquad
m_j=\lfloor ct_j\rfloor,
\qquad c>\sqrt{6\kappa}.
\tag{9}
\]

Because \(\alpha^2\delta_j=\kappa c_2(X)\delta_j=0\),

\[
c_2(X)L_j=-d,
\qquad
L_j^3=-3\kappa d\,t_j^2+O(t_j).
\tag{10}
\]

Put \(r_m=\binom{m+2}{2}\) and \(A_m=m(m+3)/12\). The Chern-character calculation in [the symmetric Euler argument](general-symmetric-euler-selection.md#symmetric-power-euler-characteristic), now retaining the nonzero twist Chern degree, gives

\[
\frac{\chi(X,\operatorname{Sym}^mE_0\otimes L)}{r_m}
=\frac{L^3}{6}
+\left(\frac1{12}-A_m\right)c_2(X)L.
\tag{11}
\]

The two choices of \(E_0\) agree because their degree-three Chern-character difference is proportional to \(c_3(X)\). Equations (9)–(11) imply

\[
\frac{\chi(X,\operatorname{Sym}^{m_j}E_0\otimes L_j)}{r_{m_j}}
=d\left(\frac{c^2}{12}-\frac\kappa2\right)t_j^2+O(t_j).
\tag{12}
\]

Both degree-zero and degree-three cohomology vanish for large \(j\). A nonzero section of a cotangent tensor representation twisted by \(L_j\) would make \(L_j\) pseudoeffective by the same saturated-line and quotient-determinant argument used in the symmetric Euler note. That is impossible because its Chern degree is negative. By Serre duality, degree three is a space of sections of the dual tensor representation twisted by \(-L_j\). This twist is not pseudoeffective either, since

\[
(-L_j)H^2=-t_j\alpha H^2+O(1)<0.
\]

It follows from (12) that

\[
\boxed{
h^2(X,\operatorname{Sym}^{m_j}E_0\otimes L_j)
\ge r_{m_j}\!\left[
d\left(\frac{c^2}{12}-\frac\kappa2\right)t_j^2+O(t_j)
\right].
}
\tag{13}
\]

The leading coefficient is positive. Thus the second cohomology has a positive lower bound of order \(t_j^4\). This is actual forced nonvanishing, not merely a failure to prove a vanishing theorem.

The usual projective-bundle vanishing strategy for (9) would asymptotically require positivity with \(\lambda=t_j/m_j\to1/c\). Condition (3) gives \(1/c<1/\sqrt{6\kappa}\), violating (8). The Riemann–Roch and tautological calculations therefore give the same necessary threshold from two directions. They do not identify the exact nef cone of the projective bundle.

## What remains in the analytic route

For Ricci-flat Kähler metrics in \(\omega_\epsilon=\alpha+\epsilon H\), the relevant Chern–Weil energy is proportional to \(c_2(X)\omega_\epsilon\). The exact topological ratio is

\[
\frac{c_2(X)\omega_\epsilon}{\omega_\epsilon^3}
=\frac{\epsilon\alpha^2H/\kappa}
       {3\epsilon\alpha^2H+3\epsilon^2\alpha H^2+\epsilon^3H^3}
\longrightarrow\frac1{3\kappa}>0.
\tag{14}
\]

Thus vanishing absolute curvature energy occurs together with collapsing volume; it does not imply projective flatness. The uniform slope gap in (2) removes a possible algebraic explanation involving slopes approaching zero, but supplies no noncollapsing metric estimate.

The available [Kobayashi–Hitchin extension of Jinnouchi](https://arxiv.org/abs/2603.10312) assumes a nef and big class. Its equality-case application therefore does not apply to \(\alpha^3=0\). The remaining step would have to control this nonbig limit using the stronger geometric information present here, or produce a different selector. Neither the stability gap nor (14) constructs the required regular distribution.

The earlier [covering-curve criterion](general-proportional-square-selection.md) and [product-cover continuation](general-product-cover-selection.md) remain valid endpoints once their geometry is obtained. The subsequent [null-holonomy theorem](general-null-holonomy-selection.md) shows that every null curve in the residual is Chow-rigid and that no elementary projective null contraction exists. It also lifts the strictly positive Chern functional to the projectivized tangent and cotangent bundles, where ordinary Mori theory supplies only the vertical projection. These restrictions do not construct the missing foliation, product cover or rational selector.
