# Boundedness of smooth anticanonical caps

Date: 2026-10-12. Status: deduction from Birkar's boundedness theorem under the explicit hypotheses below. No assertion about unrestricted Calabi–Yau threefolds follows.

## Statement

Let \(\mathcal C\) be the class of smooth projective complex threefolds \(Z\) satisfying all three conditions:

1. \(-K_Z\) is big.
2. \(|-K_Z|\) contains a smooth irreducible divisor \(D\).
3. \(h^0(Z,-K_Z)\ge2\).

Then the varieties in \(\mathcal C\) form a bounded family. In particular their Betti numbers, Hodge numbers, Picard numbers, and anticanonical cubic intersection numbers range over finite sets.

The caps considered in [big-cap-obstruction.md](big-cap-obstruction.md) belong to \(\mathcal C\): there \(D\) is a K3 surface and

\[
\mathcal O_D(D)=A+E,
\]

where \(A\) is ample and globally generated and \(E\ge0\). That note proves \(q(Z)=0\), the surjection \(H^0(Z,D)\to H^0(D,A+E)\), and bigness of \(D\), with

\[
h^0(Z,-K_Z)\ge1+h^0(D,A),
\qquad
\operatorname{vol}_Z(-K_Z)\ge A^2.
\]

Consequently the present boundedness statement applies to the original smooth caps even if \(-K_Z\) is not nef. It does not require tracking topology through anticanonical flips.

## Uniform boundary singularity

Smooth integral divisors form an open subset of a complete linear system. This subset is nonempty because it contains \(D\). Since \(\dim|-K_Z|\ge1\), it contains another smooth irreducible divisor \(D_1\ne D\).

Set

\[
\Delta=\frac12(D+D_1).
\]

Then

\[
K_Z+\Delta\sim_{\mathbb Q}0,
\qquad
\Delta\sim_{\mathbb Q}-K_Z,
\]

so \(\Delta\) is big.

The key point is the uniform singularity estimate: \((Z,\Delta)\) is \(1/2\)-log canonical. Write \(a(T,Z,B)\) for the ordinary discrepancy, so the log discrepancy is \(a(T,Z,B)+1\).

For every exceptional divisorial valuation \(T\) over \(Z\), a smooth variety with one smooth reduced boundary component is canonical in the exceptional-discrepancy sense. Thus

\[
a(T,Z,D)\ge0,\qquad a(T,Z,D_1)\ge0.
\]

Linearity in the boundary gives

\[
a(T,Z,\Delta)
=\frac12 a(T,Z,D)+\frac12a(T,Z,D_1)\ge0.
\]

Hence every exceptional valuation has log discrepancy at least \(1\). For prime divisors on \(Z\), the only nonzero boundary coefficients are the two coefficients \(1/2\), so their log discrepancies are at least \(1/2\) as well.

No transversality assumption on \(D\) and \(D_1\) is needed. In particular, possible tangency along a fixed curve does not weaken the uniform \(1/2\)-lc conclusion.

## Boundedness theorem

[Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Corollary 1.4](https://api.repository.cam.ac.uk/server/api/core/bitstreams/d9a01fe9-f588-4ed8-974c-a93ed02f56d2/content#page=3) states that, for fixed dimension \(d\) and \(\epsilon>0\), the projective varieties \(X\) admitting a boundary \(\Delta\) with

\[
(X,\Delta)\text{ is }\epsilon\text{-lc},\qquad
K_X+\Delta\sim_{\mathbb R}0,\qquad
\Delta\text{ big}
\]

form a bounded family. The linked accepted manuscript contains the precise statement on page 3. The article appeared in [*Annals of Mathematics* 193 (2021), 347–405](https://annals.math.princeton.edu/2021/193-2/p01).

Apply this theorem with \(d=3\), \(\epsilon=1/2\), and the boundary constructed above. This proves boundedness of the original varieties \(Z\).

The same application is already covered by [Birkar, *Anti-pluricanonical systems on Fano varieties*, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v190-n2-p01-s.pdf#page=4): its additional lower bound on the positive boundary coefficients is satisfied with \(\delta=1/2\).

## Topological consequence

Boundedness supplies a projective family over a finite-type parameter scheme whose fibers include every \(Z\in\mathcal C\). After flattening stratification and restricting to the smooth-fiber locus, one obtains finitely many smooth projective families over finite-type strata covering these fibers. Refining the strata further if necessary gives smooth bases.

On each connected stratum, proper smooth complex families have locally constant Betti numbers by local topological triviality. Their Hodge numbers are constant as well. There are only finitely many connected components among finitely many finite-type strata. Thus only finitely many Betti and Hodge number tuples occur.

For Picard numbers it is enough to use

\[
0\le\rho(Z)\le h^{1,1}(Z).
\]

This gives a uniform bound even if the Picard number jumps within a stratum. Since it is an integer, its possible values form a finite set. The anticanonical cubic \((-K_Z)^3=\int_Z c_1(T_Z)^3\) is constant in each smooth connected family, hence also has finitely many possible values.

These conclusions are qualitative. No explicit universal numerical bound on \(\rho(Z)\), \(b_3(Z)\), or the minimum of \((-K_Z)^3\) is extracted here.

## Fixed negative curve correction

The boundedness statement closes a particular escape from the volume estimate: adding large multiples of a fixed rational \((-2)\)-curve to a positive normal class.

Suppose \(R\subset D\) is a smooth rational curve with \(R^2=-2\), and suppose the normal line bundle of a cap is

\[
M=A+mR,\qquad m\in\mathbb Z_{\ge0},
\]

with \(A\) ample and globally generated. Then

\[
(-K_Z)^3=D^3=M^2
=A^2+2m(A\cdot R)-2m^2.
\]

For fixed \(A^2\) and \(A\cdot R\), this expression tends to \(-\infty\) as \(m\to\infty\). The left-hand side is bounded below on \(\mathcal C\), so \(m\) must be bounded.

For the Bini–Favale classes \(A=L_n\) and \(R=\rho^*r\), the established intersection data are

\[
A^2=4n+2,\qquad A\cdot R=2n,\qquad R^2=-2.
\]

Thus

\[
(-K_Z)^3=4n+2+4nm-2m^2.
\]

The cap obstruction already restricts \(1\le n\le17\), so \(m\) is uniformly bounded across this finite set of \(n\) as well. This is an existence of a bound; it supplies no numerical maximum for \(m\).

Likewise, a sequence consisting only of nontrivial smooth blowups raises the Picard number at every step. Such a sequence cannot remain indefinitely inside the bounded cap class. This observation does not bound sequences that include compensating contractions, nor does it by itself control the topology of an arbitrary multicomponent degeneration.

## Scope

The hypotheses of bigness and at least two anticanonical sections are retained explicitly. They were proved for the normal classes \(A+E\) used here; this note does not infer them merely from the existence of an arbitrary smooth anticanonical K3 divisor.

The result bounds cap varieties and the displayed fixed-curve correction. It does not establish that every possible semistable completion of a Bini–Favale component has such a cap, and it does not bound arbitrary negative-normal components, the number of components in an unrestricted central fiber, or all smooth Calabi–Yau threefolds.
