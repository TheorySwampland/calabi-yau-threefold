# Selection from an arbitrary Chern-zero prime

**Dependency correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) restricts the earlier positive-cube and two-flop arguments for a negative-Chern prime. Any conclusion in this note using that shortcut, or the resulting universal negative-prime nullity theorem, is conditional on the required Chern and cubic bounds along its actual program; arbitrary nonnormal terminal type III is not covered by the cited classification. Assertions proved without that dependency retain their stated scope. In particular, no universal bound of two or three null flops is currently justified by that route.

Date: 2026-10-23. Status: derived selector for every prime divisor in the Chern-zero face, including nonnormal primes; independent mathematical review remains pending. The argument retains the conductor and resolution corrections and controls them by surface geometry. It does not produce a Chern-zero prime from the remaining numerical assumptions, and unrestricted deformation finiteness remains unresolved.

Subsequent update: the remaining [prime-free branch](general-prime-free-null-selection.md) has a uniform strict slope gap for all irreducible tangent tensor representations, persisting after every finite étale cover. In the Euler-zero case, an exact tautological threshold matches forced second-cohomology growth for displaced symmetric powers. These constraints do not produce the missing prime or foliation.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(c_2(X)\ne0\), and suppose that \(\alpha\) is nef of numerical dimension two with

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0.
\tag{1}
\]

Let \(E\subset X\) be any prime divisor satisfying \(c_2(X)E=0\). No normality or smoothness assumption is imposed on \(E\). Then one of the following occurs.

* There is a nonzero rational nef class \(D\) with \(D^3=c_2(X)D=0\). Accepted numerical semiampleness gives a fibration.
* There is a nef class \(\beta\) of numerical dimension two in the full Chern-zero face such that \(\beta|_E\equiv0\). The established fully null prime argument then gives a crepant divisorial contraction after at most three \(\beta\)-trivial flops, unless it already gives the first alternative.

If \(\alpha|_E\equiv0\), take \(\beta=\alpha\). If \(\alpha|_E\not\equiv0\), the conclusion is more precise: either \(E\) itself is nef with cube zero, or

\[
E|_E\equiv-c\,\alpha|_E,\qquad c>0,
\qquad
\beta=\alpha+\frac1cE.
\tag{2}
\]

Numerical equivalence on a possibly nonnormal \(E\) means equality of degrees on all curves; it can equivalently be checked after resolving its normalization. The shift (2) need not stay in the minimal rational envelope of \(\alpha\). No assertion that it preserves all original \(\alpha\)-null curves is made.

The result does not assume \(c_3(X)=0\). It extends [the smooth-prime criterion](general-euler-zero-geometry.md#a-smooth-chern-zero-prime) to every prime divisor and eliminates that criterion's possible direct-contraction branch when the original restriction is nonzero.

## An obstruction to a negative null curve

Assume \(\alpha|_E\not\equiv0\). There cannot be a curve \(C\subset X\) with

\[
\alpha C=0,\qquad EC<0.
\tag{3}
\]

Indeed, take a sufficiently small positive rational \(\epsilon\) with \((X,\epsilon E)\) klt. The cone theorem extracts an \(\alpha\)-null, \(E\)-negative extremal ray from (3). Every summand in a cone decomposition has nonnegative \(\alpha\)-degree, so a negative extremal summand stays in the same null face. The contraction cannot have fiber type, since an effective divisor cannot be negative on a covering family of curves.

If the contraction is small, perform its smooth flop. The transformed class \(\alpha^+\) remains nef and Chern-zero, whereas

\[
c_2(X^+)E^+
=2(E\eta)\sum_{d>0}d\,n_d<0.
\tag{4}
\]

The [negative-Chern prime nullity theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null) then gives \(\alpha^+|_{E^+}\equiv0\). Equal nef pullbacks on a common resolution transfer this nullity back to \(E\), a contradiction.

If the contraction \(f:X\to Y\) is divisorial, its exceptional prime is \(E\). Write \(\alpha=f^*\gamma\). The [canonical Chern comparison](general-canonical-null-selection.md#the-singular-curve-correction) has the form

\[
0=c_2(X)f^*\gamma
=\widehat c_2(Y)\gamma
+\sum_i\left(r_i+1-\frac1{|G_i|}\right)\gamma C_i,
\tag{5}
\]

with all terms nonnegative. If \(f(E)\) is a curve, it lies in the singular locus and (5) makes its \(\gamma\)-degree zero. If \(f(E)\) is a point, nullity is immediate. In either case \(\alpha|_E\equiv0\), again a contradiction. This proves the obstruction.

The same argument excludes a class \(z\in\overline{\operatorname{NE}}(X)\) with \(\alpha z=0\) and \(Ez<0\). One can use a small ample perturbation of \(\epsilon E\) to take a finite cone decomposition in the negative region before selecting the extremal summand.

## Conductor and resolution correction

Let

\[
T\xrightarrow{\pi}S\xrightarrow{\nu}E
\tag{6}
\]

be the minimal resolution of the normalization, and write \(\mu=\nu\pi\). Put

\[
\ell=\mu^*(\alpha|_E),\qquad
A=\mu^*(E|_E)=\mu^*K_E.
\tag{7}
\]

The surface \(E\) is Cartier in a smooth threefold, hence is Gorenstein and Cohen–Macaulay; adjunction gives \(\omega_E=\mathcal O_E(E)\). Normalization duality gives

\[
\nu^*K_E=K_S+B,
\tag{8}
\]

where \(B\ge0\) is the divisorial conductor, with its actual multiplicities. Formula (8) is an equality of Weil divisors whose left-hand side is Cartier; it does not require \(K_S\) alone to be \(\mathbb Q\)-Cartier. This is [Reid, *Nonnormal del Pezzo surfaces*, Proposition 2.3](https://arxiv.org/pdf/alg-geom/9404002), whose normalization-duality statement is not restricted to del Pezzo surfaces.

On \(T\), one obtains

\[
A=K_T+\Delta,\qquad \Delta=B_T+Z\ge0,
\tag{9}
\]

where \(B_T\) is the strict conductor and \(Z\) is exceptional for \(\pi\). Here the effectivity of the entire correction needs justification. Each exceptional irreducible curve \(F\) on the minimal resolution has

\[
K_TF=2p_a(F)-2-F^2\ge0;
\]

the only possible negative case would be a smooth rational \((-1)\)-curve, excluded by minimality. Also \(B_TF\ge0\). Thus the exceptional divisor

\[
K_T+B_T-A=-Z
\]

is \(\pi\)-nef. The negative definiteness of the exceptional intersection matrix, equivalently the surface negativity lemma, gives \(Z\ge0\). In particular, \(\Delta\) is an effective integral divisor. If \(E\) is nonnormal, its conductor has a divisorial component because \(E\) satisfies \(S_2\), so \(\Delta\ne0\).

The Euler correction is retained separately. Define

\[
Q=\nu_*\mathcal O_S/\mathcal O_E,
\qquad
p=\sum_{s\in\operatorname{Sing}S}
\dim(R^1\pi_*\mathcal O_T)_s\ge0.
\]

The normalization sequence and Leray give

\[
\chi(\mathcal O_E)
=\chi(\mathcal O_T)+p-\chi(Q).
\tag{10}
\]

Threefold Riemann–Roch, applied to
\(0\to\mathcal O_X(-E)\to\mathcal O_X\to\mathcal O_E\to0\), gives

\[
A^2=E^3=6\chi(\mathcal O_E)
=6\bigl(\chi(\mathcal O_T)+p-\chi(Q)\bigr).
\tag{11}
\]

Thus neither the geometric genera of the normalization singularities nor the conductor Euler characteristic has been discarded. No sign is assumed for \(\chi(Q)\).

## Vanishing of the canonical pairing

Since \(\alpha^2E=0\), one has \(\ell^2=0\). The Hodge index form \(q_\alpha\) gives

\[
\ell A=\alpha E^2\le0.
\tag{12}
\]

In fact equality holds. If it were negative, regard the nef surface class \(\ell\) as a class in \(\overline{\operatorname{NE}}(T)\), by approximating it with ample classes. Its pushforward \(z=\mu_*\ell\) would satisfy

\[
\alpha z=\ell^2=0,
\qquad Ez=\ell A<0,
\]

contradicting the negative-null-class obstruction. Therefore

\[
\ell A=0,
\qquad
A^2\le0,
\qquad
\chi(\mathcal O_E)\le0.
\tag{13}
\]

The second inequality is surface Hodge index. Also, for every curve \(C\subset T\),

\[
\ell C=0\quad\Longrightarrow\quad AC\ge0.
\tag{14}
\]

A curve contracted by \(\mu\) has both degrees zero. Any other curve violating (14) would descend to a curve excluded by (3).

## A pseudoeffective adjoint class

Suppose \(A\) is pseudoeffective. Take its surface Zariski decomposition

\[
A=P+N,
\qquad P\text{ nef},\quad N\ge0.
\]

Because \(\ell\) is nef and \(\ell A=0\), both \(\ell P\) and \(\ell N\) vanish. Every component of \(N\) is consequently \(\ell\)-null. A curve with negative \(A\)-degree must be a component of \(N\), since \(P\) is nef and \(N\) has nonnegative intersection with curves outside its support. Such a curve would contradict (14). Hence \(A\) is nef.

Surface Zariski decomposition in this form is also recalled in [Boucksom, *Divisorial Zariski decompositions on compact complex manifolds*, the surface case](https://arxiv.org/abs/math/0204336).

In particular this argument applies whenever \(\kappa(T)\ge0\), because (9) then makes \(A=K_T+\Delta\) pseudoeffective.

## Negative canonical degree on the resolution

Suppose \(\ell K_T<0\). A nonzero nef isotropic surface class with negative canonical pairing is a positive multiple of the fiber class of a rational ruling,

\[
f:T\longrightarrow C_0,
\qquad \ell=aF,\quad a>0.
\tag{15}
\]

One way to see this is to decompose the curve class \(\ell\) by the surface cone theorem. A \(K_T\)-negative extremal summand must be \(\ell\)-null because \(\ell^2=0\). Contract a corresponding \((-1)\)-curve when the contraction is birational; \(\ell\) descends nef, its square remains zero, and its canonical pairing remains negative. The process cannot end with nef canonical class or with a Picard-rank-one surface, so it ends with a rational ruling. Pulling its fibers back gives (15).

By (13), \(AF=0\). By (14), \(A\) is nonnegative on every component of every fiber. Consequently its degree on each such component is zero. On a ruled surface, the section, fiber, and exceptional classes of fiber blowups generate the numerical divisor space. The preceding degrees therefore force

\[
A\equiv b\ell
\tag{16}
\]

for some real \(b\). This proves the required alternative in this branch: \(b\ge0\) gives nefness of \(A\), while \(b<0\) gives (2).

## Zero canonical degree on a ruled resolution

It remains to consider \(\kappa(T)=-\infty\) and \(\ell K_T=0\). Equation (9) then gives

\[
\ell\Delta=0.
\tag{17}
\]

Write \(T\) as a succession of blowups of a relatively minimal ruled surface over a curve of genus \(g\). In the rational case, \(\mathbb P^2\) itself is excluded by the nonzero isotropic class; a blowup presentation over \(\mathbb P^2\) with at least one blowup factors through the ruled surface \(\mathbb F_1\). The ruled-surface intersection conventions are those of [Beauville, *Complex Algebraic Surfaces*, Chapter III](https://www.cambridge.org/core/books/complex-algebraic-surfaces/E242F9DDB71DFB9B060ED6311400B5FA). Let \(F\) denote the fiber class and put \(a=\ell F\). If \(a=0\), all exceptional multiplicities vanish and \(\ell\) is a positive multiple of \(F\), contradicting \(\ell K_T=0\). Thus \(a>0\).

Let \(m_i\) be the multiplicities of \(\ell\) in the total-transform exceptional basis. Pushforward preserves nefness at every stage. The exceptional curve and the remaining part of its ruling fiber give

\[
0\le m_i\le a.
\]

Using \(\ell^2=0\) to eliminate the section coefficient in the usual ruled-surface intersection formulas gives

\[
0=\ell K_T
=2a(g-1)+\sum_i m_i\left(1-\frac{m_i}{a}\right).
\tag{18}
\]

Every summand is nonnegative, so \(g\le1\). This excludes all ruled resolutions over higher-genus curves without imposing a condition on their conductor.

## The rational resolution

Suppose \(T\) is rational, so \(\chi(\mathcal O_T)=1\). If \(\Delta\ne0\), surface Riemann–Roch and (9) give

\[
\chi(\mathcal O_T(A))
=1+\frac12 A(A-K_T)
=1+\frac12 A\Delta.
\tag{19}
\]

All components of \(\Delta\) are \(\ell\)-null by (17). Thus (14) gives \(A\Delta\ge0\). Moreover,

\[
h^2(T,\mathcal O_T(A))
=h^0(T,\mathcal O_T(-\Delta))=0.
\]

Equation (19) forces \(h^0(T,\mathcal O_T(A))\ge1\). Hence \(A\) is effective, and the pseudoeffective argument proves that it is nef. This is the conductor control in the rational branch; no estimate of \(\chi(Q)\) is needed.

If \(\Delta=0\), the conductor is zero, so \(E\) is normal and \(Q=0\). Formula (10) would give

\[
\chi(\mathcal O_E)=1+p>0,
\]

contradicting (13). Thus this last subcase does not occur.

## The elliptic ruled resolution

Suppose \(g=1\). Formula (18) forces each \(m_i\) to be either \(0\) or \(a\). It follows inductively through the blowups that every ruling fiber has exactly one component of positive \(\ell\)-degree. That component has degree \(a\) and fiber multiplicity one; every other component is \(\ell\)-null. For a blowup with \(m_i=0\), the new component is null. For \(m_i=a\), nefness forces the center to lie on the unique positive component away from its intersections with null components; the positive degree transfers to the new exceptional component.

Every reducible fiber contains an \(\ell\)-null \((-1)\)-curve. Otherwise each null component \(C\) would satisfy \(K_TC=-2-C^2\ge0\), whereas the unique positive component, of multiplicity one, would have \(K_T\)-degree at least \(-1\). This contradicts \(K_TF=-2\).

Contract such null \((-1)\)-curves until a minimal elliptic ruled surface \(T_0\) is reached. The class \(\ell\) descends at every step. On \(T_0\), Hodge index and the fiber degree give \(K_{T_0}\equiv-(2/a)\ell_0\). Pulling back yields

\[
K_T\equiv-\frac2a\ell+N_0,
\qquad N_0\ge0,
\qquad \ell N_0=0,
\tag{20}
\]

where \(N_0\) is the full effective discrepancy divisor of this contraction chain. Set \(G=N_0+\Delta\). Then

\[
A\equiv-\frac2a\ell+G,
\qquad G\ge0,
\qquad \ell G=0.
\]

For each component \(C\) of \(G\), equation (14) gives \(GC=AC\ge0\). Outside its support, effectivity gives nonnegative intersection. Therefore \(G\) is nef. Surface Hodge index forces \(G\equiv t\ell\) with \(t\ge0\). Hence \(A\) is proportional to \(\ell\), proving (16) in the final branch as well.

## The resulting class on the threefold

The preceding argument proves that either \(A\) is nef or \(A\equiv-c\ell\) for some \(c>0\).

If \(A\) is nef, then \(E\) is nef on \(X\). Curves contained in \(E\) can be lifted to \(T\), while curves outside \(E\) have nonnegative intersection with the effective Cartier divisor \(E\). Since \(E^3=A^2\le0\) and \(E\) is nef, its cube is zero. The nonzero integral class \(E\) is the rational Chern-zero endpoint.

If \(A\equiv-c\ell\), define \(\beta\) by (2). Its restriction to \(E\) is numerically zero. On a curve outside \(E\), both \(\alpha\) and \(E/c\) have nonnegative degree. Thus \(\beta\) is nef, and \(c_2(X)\beta=0\). Also \(E^3=0\), \(\alpha^2E=\alpha E^2=0\), and for every ample \(H\),

\[
\beta^3=0,
\qquad
\beta^2H
=\alpha^2H+\frac1c\alpha EH>0.
\tag{21}
\]

Here \(E^2H=-c\alpha EH\) follows by restriction to \(T\). Consequently \(\nu(\beta)=2\). The [fully null prime argument](general-irrational-euler-selection.md#a-nonzero-euler-endpoint-in-the-proportional-square-branch), whose local proof does not use its surrounding Euler or rank assumptions, supplies the asserted fibration or attained divisorial contraction after at most three null flops.

## Consequence for the remaining branch

Within the proportional-square branch, absence of both a rational nef endpoint and the attained canonical reduction now excludes every Chern-zero prime divisor, including singular and nonnormal ones. The conductor does not create an additional prime-divisor obstruction.

What remains is the production of such a prime, a different rational selector, or a covering family in the rational square ray; alternatively, an attained canonical target must be continued with its inherited curve constraints. The argument neither constructs the required prime from Euler zero nor proves that every canonical target has a product cover. The latter continuation is treated separately in [the product-cover selector](general-product-cover-selection.md).
