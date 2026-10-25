# Null incidence and ample-section transfer

Date: 2026-10-25. Status: a proposed geometric characterization of the ample-section condition, its invariance through a small morphism, and a resulting closure of the singular small-target Euler-zero case. The deductions await independent review. Unrestricted deformation finiteness remains unresolved.

## Result

Let \(Y\) be a normal projective threefold, and let \(\beta\in N^1(Y)_{\mathbb R}\) be nef with \(\beta^2H>0\) for an ample divisor \(H\). Say that a prime divisor \(E\subset Y\) is fully null if the pullback of \(\beta|_E\) to a resolution of its normalization is numerically trivial. This condition is independent of that resolution.

**Incidence theorem.** The following conditions are equivalent:

1. There is no fully null prime divisor.
2. For every very ample Cartier divisor \(A\), the restriction \(\beta|_S\) is ample for a general normal member \(S\in|2A|\).
3. The restriction \(\beta|_S\) is ample on some ample Cartier surface \(S\).

In condition 2, general means a nonempty Zariski-open subset. If \(Y\) is smooth, \(S\) can be chosen smooth. Neither rationality of \(\beta\) nor the absence of a covering family of null curves is required.

Consequently, if \(f:X\to Y\) is a projective small birational morphism between normal projective threefolds and \(\alpha=f^*\beta\), then the ample-section condition holds for \(\alpha\) if and only if it holds for \(\beta\). Here it is enough that \(\beta\) has numerical dimension two; the preceding positive-square hypothesis holds on both models.

**Selection consequence.** Let \(Y\) be a singular projective Gorenstein terminal Calabi–Yau threefold with a smooth strict projective small crepant resolution \(f:X\to Y\). Let \(\beta\) be nef of numerical dimension two, let

\[
c_Y(D)=c_2(X)f^*D,
\qquad c_Y(\beta)=0,
\tag{1}
\]

and let \(W\) be its minimal rational linear envelope. If \(Y\) has no fully \(\beta\)-null prime, then rational nef Chern-zero classes span \(W\). They annihilate every original \(\beta\)-null curve and retain the equations from any preceding null-flop history. There is no Euler or smoothability restriction. If \(\beta^2W=0\), a nonzero selected class gives a fibration under the accepted numerical-semiampleness input.

This removes the smoothable, nonnodal, virtual-Euler-zero exception from the preceding small-target selection theorem. The [failure of universal projective nodalization](general-small-contraction-deformation.md) does not obstruct this argument.

The complementary [full-null contraction theorem](general-full-null-contraction.md) now produces a canonical target with no fully null prime from every attained nef numerical-dimension-two class on a smooth strict Calabi–Yau threefold. It supplies a compatible smooth crepant source by lifting each canonical flip over its actual base, and preserves the minimal rational envelope, its nef cone and Chern pairing. The incidence theorem therefore makes the ample-section condition automatic on that target. The remaining condition is the target's singular geometry, to which the [dual-ideal selector](general-dual-ideal-singular-selection.md) applies in its stated ranges.

## A family through one point

We first prove the geometric input on an arbitrary normal projective threefold. A curve means an integral curve, and a null curve has degree zero for \(\beta\).

**Lemma.** A positive-dimensional algebraic family of distinct null curves passing through one fixed point \(y\in Y\) sweeps out a fully null prime divisor after restriction to a suitable one-dimensional subfamily.

Work in a fixed projective Chow space and in its closed locus of cycles containing \(y\). Choose a complete integral parameter curve \(B\) whose general point represents an integral member of the given nonconstant family. Normalize \(B\). Take the closure of the universal family over its integral-member locus and resolve the component dominating \(B\). This gives a smooth projective surface \(Z\) and morphisms

\[
p:Z\longrightarrow B,
\qquad q:Z\longrightarrow Y.
\tag{2}
\]

The image \(E=q(Z)\) has dimension two: infinitely many distinct curves cannot all have the same one-dimensional support. Thus \(q:Z\to E\) is generically finite. A general fiber \(F\) of \(p\) maps onto one of the chosen null curves. Put \(L=q^*\beta\). Then

\[
L\text{ is nef},\qquad F\text{ is nef},\qquad
F^2=LF=0.
\tag{3}
\]

The intersection form on \(N^1(Z)_{\mathbb R}\) has Lorentz signature. The orthogonal complement of the nonzero nef isotropic class \(F\) is negative semidefinite, with radical \(\mathbb RF\). Since \(L^2\ge0\), (3) implies

\[
L\equiv\lambda F,
\qquad \lambda\ge0.
\tag{4}
\]

Every general curve contains \(y\), so the closure of the universal surface contains \(B\times\{y\}\). Properness ensures that \(q^{-1}(y)\) surjects onto \(B\), including the boundary parameters. Some curve component \(D\subset q^{-1}(y)\) therefore dominates \(B\). It is a multisection, and

\[
LD=0,
\qquad FD>0.
\tag{5}
\]

Equations (4)–(5) force \(\lambda=0\). The pullback of \(\beta|_E\) to \(Z\) is numerically trivial. Numerical triviality descends through a projective generically finite surjection: each curve on a resolution of \(E\) is dominated by a curve on a common resolution after taking suitable ample cuts. Hence \(E\) is fully null.

No smoothness of the individual null curves is used. Boundary Chow cycles may be reducible; their components remain null by nefness and constancy of the total numerical degree. The proof needs only the general integral fiber and the surviving multisection over \(y\).

## A uniform incidence bound

Assume there is no fully null prime. Let \(T\) be an irreducible parameter component of integral null curves, and write \(d=\dim T\). Its universal incidence has dimension \(d+1\). If the swept locus has dimension \(z\), then the family through a general point of that locus has dimension

\[
d+1-z.
\tag{6}
\]

A positive value contradicts the fixed-point lemma. Consequently

\[
d\le z-1\le2.
\tag{7}
\]

One may take the open integral-cycle locus in each Chow component. Numerical degree against \(\beta\) is constant there. The countably many relevant Chow components therefore give countably many parameter spaces satisfying (7). Nonreduced Hilbert structures are not counted as distinct curves.

Fix a very ample Cartier divisor \(A\). For any integral curve \(C\), choose sections \(s_0,s_1\in H^0(Y,A)\) whose ratio on \(C\) is nonconstant. The restrictions of

\[
s_0^2,\quad s_0s_1,\quad s_1^2
\tag{8}
\]

are linearly independent: a constant-coefficient quadratic relation would make the nonconstant rational function \(s_1/s_0\) algebraic over \(\mathbb C\). Thus

\[
\operatorname{rank}\!\left(
H^0(Y,2A)\longrightarrow H^0(C,2A|_C)
\right)\ge3.
\tag{9}
\]

Containing a fixed \(C\) imposes at least three independent linear conditions on \(|2A|\). If \(N=\dim|2A|\), the incidence over any \(T\) in (7) has dimension at most

\[
d+N-3\le N-1.
\tag{10}
\]

Its image has proper Zariski closure. Avoid all these countably many closed subsets, and also the Bertini exceptional subset. A very general normal \(S\in|2A|\) contains no null curve. When \(Y\) is smooth, Bertini makes \(S\) smooth.

On \(S\), the class \(\beta|_S\) is nef and big, because

\[
(\beta|_S)^2=2\beta^2A>0.
\tag{11}
\]

It has positive degree on every integral curve of \(S\), and is therefore ample. The following elementary argument makes the real-class point explicit. For a big nef real class \(M\) on a normal projective surface, take a Kodaira decomposition

\[
M\equiv A_0+G,
\qquad A_0\text{ ample},\quad G\ge0.
\tag{12}
\]

The effective real Cartier divisor \(G\) has finite curve support. For every curve outside this support, \(M-\epsilon A_0\) has positive degree when \(0<\epsilon<1\). On its finitely many components, strict positivity of \(M\) permits one sufficiently small common \(\epsilon>0\). Thus \(M-\epsilon A_0\) is nef and \(M\) is ample. This avoids inferring ampleness of a real class merely from rational approximants.

For comparison, the countable-null-curve version for Cartier classes is [Liu–Svaldi, arXiv version 1, Lemma 2.4](https://arxiv.org/html/2010.12233#S2.SS3). The fixed-point argument and the quadratic section system here allow two-dimensional families of null curves and treat real classes directly.

## Openness and the converse

The preceding argument supplies one normal surface \(S_0\in|2A|\) with ample restriction. The inverse image of its ample cone under

\[
N^1(Y)_{\mathbb R}\longrightarrow N^1(S_0)_{\mathbb R}
\tag{13}
\]

is an open neighborhood of \(\beta\). Choose finitely many rational classes in this neighborhood whose positive convex hull contains \(\beta\), and choose Cartier multiples representing them. Each chosen line bundle restricts amply to \(S_0\). Ampleness in the projective universal Cartier-divisor family is open, so all of these restrictions remain ample over one common Zariski-open neighborhood of \(S_0\). Their positive real combination \(\beta\) also remains ample there. This proves condition 2 in the stated Zariski-general sense.

Conversely, if a fully null prime \(E\) exists, an ample Cartier surface meets it in a nonzero effective curve cycle, unless it equals \(E\). In the former case the cycle has zero \(\beta\)-degree and contradicts ample restriction. In the latter case the restriction is already numerically trivial and cannot be ample. This proves that condition 3 implies condition 1 and completes the incidence theorem.

The same proof permits \(\nu(\beta)=3\), provided \(\beta^2A>0\); the later selection application uses numerical dimension two. For \(\nu(\beta)=1\), every surface restriction has square zero, so the theorem does not apply.

## Transfer through a small morphism

Let \(f:X\to Y\) be projective, birational and small, and let \(\alpha=f^*\beta\). Every prime divisor of \(X\) maps birationally onto a prime divisor of \(Y\), and conversely every prime of \(Y\) has such a strict transform. On a common resolution of their normalizations, the restricted classes are equal pullbacks. Thus

\[
\alpha|_{E_X}\equiv0
\quad\Longleftrightarrow\quad
\beta|_{E_Y}\equiv0.
\tag{14}
\]

Nefness and numerical dimension are preserved by birational pullback. Applying the incidence theorem on both models proves the ample-section transfer assertion. The surface on \(X\) is chosen in its own ample system; it need not be the inverse image of the surface on \(Y\).

For a smooth strict Calabi–Yau \(X\), let \(\alpha\) be nef of numerical dimension two, Chern-zero, with no fully null prime. If \(c_3(X)\ne0\), the [growing symmetric-power vanishing](general-symmetric-euler-selection.md#vanishing-with-a-growing-symmetric-power) applies on the surface supplied above. The smooth specialization of the [Euler selection argument](general-orbifold-euler-selection.md) gives a rational nef Chern-zero span of its minimal rational envelope \(W_X\), with no tangency requirement for spanning.

For clarity, that last extension uses the same exact formula

\[
\frac{\chi(X,\operatorname{Sym}^m E\otimes L)}{\binom{m+2}{2}}
=\frac{L^3}{6}\mathbin{\pm}
\frac{m(m+3)(2m+3)}{120}c_3(X),
\qquad L\in W_X,
\tag{15}
\]

where \(E=T_X\) or \(\Omega_X^1\) supplies the chosen sign. If the rational pseudoeffective span were proper, bounded-error lattice approximants \(L_j=t_j\alpha+O(1)\) outside that span would have no twisted tensor section. The higher-cohomology vanishing gives \(\chi\le0\). Choosing \(m_j\sim t_j^{3/4}\) makes the positive Euler term dominate \(L_j^3=O(t_j^2)\), a contradiction. The established [small-fixed-part selection](general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class) makes the resulting pseudoeffective span nef. This is the existing symmetric argument applied after the new geometric transfer, not an assumption of nef integral approximation.

## The zero-Euler small target

Return to the Calabi–Yau setup (1). Gorenstein terminal threefold singularities are isolated hypersurface singularities. The established [virtual Euler formula](general-adjoint-singular-selection.md#virtual-euler-estimate) gives

\[
\eta_Y=\int_Yc_3^{\mathrm{vir}}(Y)
=e(X)-\sum_{p\in\operatorname{Sing}Y}
\bigl(\mu_p+e(F_p)-1\bigr),
\qquad F_p=f^{-1}(p).
\tag{16}
\]

Every summand on the right is positive. One can see the needed fiber fact directly from rationality and smallness. The fibers are connected and have dimension at most one. Rational singularities give \(R^1f_*\mathcal O_X=0\). The [theorem on formal functions](https://stacks.math.columbia.edu/tag/02OC), with the surjective transition maps on first cohomology of the fiber thickenings, gives \(H^1(F_p^{\mathrm{red}},\mathcal O)=0\). The transition maps are surjective because all kernel sheaves have support of dimension at most one. The reduced connected curve consequently has only rational components and no topological one-cycle. If \(r_p\) is its number of irreducible components, then

\[
e(F_p)=1+r_p\ge2,
\qquad
\mu_p+e(F_p)-1=\mu_p+r_p>0.
\tag{17}
\]

The exceptional fiber over a singular point is positive-dimensional: a proper birational quasi-finite map to a normal target is an isomorphism. Also \(\mu_p>0\) at a hypersurface singularity. Thus the sum in (16) is strictly positive whenever \(Y\) is singular.

If \(\eta_Y\ne0\), the [direct adjoint selector](general-adjoint-singular-selection.md) already gives the required rational nef span on \(Y\). Its ample-section assumption follows from the incidence theorem.

If \(\eta_Y=0\), equations (16)–(17) give

\[
c_3(X)=e(X)
=\sum_p(\mu_p+r_p)>0.
\tag{18}
\]

Smallness transfers absence of fully null primes to \(X\), hence supplies the ample restriction there. Apply the smooth selector following (15) to \(\alpha=f^*\beta\). The minimal rational envelope is exactly

\[
W_X=f^*W,
\tag{19}
\]

because \(f^*\) is an injective rational linear map and its image is a rational subspace. Every selected rational nef class therefore descends numerically to \(W\), and is nef downstairs: any curve on \(Y\) is dominated by a curve on \(X\). Its Chern degree vanishes by (1).

Every curve equation with \(\beta C=0\) is rational and vanishes on the minimal rational envelope. The same observation applies to the equations retained from a preceding null-flop history. Thus all selected classes preserve those constraints. If \(\beta^2W=0\), nefness and the mixed Hodge inequalities make every selected class nonbig; the [accepted numerical-semiampleness and retained-history argument](general-orbifold-euler-selection.md#smooth-selection-and-retained-null-constraint) gives the fibration conclusion.

This proof uses the original smooth source. It does not deform the contraction, alter the target to nodes, or assume that its local smoothing parameters globalize.

## Remaining boundary

The incidence theorem identifies the ample-section obstruction exactly: a fully null prime divisor. The full-null contraction theorem removes all such primes on a compatible canonical target, while preserving selection inside the minimal rational envelope. Neither statement by itself constructs a rational nef class in arbitrary canonical geometry. The existing Chern-zero and negative-Chern prime arguments retain their own hypotheses.

For a crepant resolution with exceptional divisors, the transfer in (14) fails precisely at those extra primes. An exceptional divisor mapping to a point is fully null for every pullback class. A divisor mapping to a singular curve is also fully null for a Chern-zero pullback when the canonical singular-curve correction forces zero degree on that curve. The present smooth-source transfer therefore cannot replace a selector formulated directly on the divisorial target.

There is nevertheless a useful restriction on that divisorial residual. If \(\beta\) has an ample surface restriction on \(Y\), every negative-Chern prime on \(X\) is \(f\)-exceptional. Indeed, the [negative-prime theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null) makes it fully \(\alpha\)-null, whereas a nonexceptional such prime would descend to a fully \(\beta\)-null prime and contradict the incidence theorem. If all exceptional primes have nonnegative Chern degree and \(c_2(X)\ne0\), the [full-face product theorem](general-full-chern-face-selection.md#the-full-face-product-structure) gives \(\alpha^2=\kappa c_2(X)\), \(\kappa>0\). Every fully null exceptional prime then has Chern degree zero. In particular, a positive-Chern exceptional component forces the existence of a negative-Chern exceptional component.

An exceptional divisor alone cannot supply a new globally nef direction. If an exceptional real divisor \(E\) were nef, relative negativity would give \(E\le0\). A nonzero such divisor has negative intersection with an ample square, contrary to global nefness. Thus any successful selector from this exceptional geometry must also supply a horizontal numerical direction; an arbitrary effective combination of exceptional primes cannot be declared nef.

The prime-free proportional-square branch already has Chow-rigid null curves, so it satisfies the ample-section condition even in \(|A|\). At smooth Euler number zero, this geometric conclusion supplies no missing positive Euler term. Square-zero classes also remain outside the positive-square incidence theorem. Actual nef attainment, a universal primitive movable-volume bound, and finiteness of all ordinary smooth models of a fixed birational class remain unresolved.
