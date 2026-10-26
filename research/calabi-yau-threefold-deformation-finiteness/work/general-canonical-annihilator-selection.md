# Canonical annihilator and exceptional base order

Date: 2026-10-23. Status: an actual obstruction to movable pullback on the singular-curve annihilator, an exact exceptional asymptotic multiplicity, and a Chern-zero selection theorem under a finite-cover hypothesis. These deductions await independent mathematical review. The unrestricted deformation-finiteness question remains unresolved.

Subsequent update: the [product-cover theorem](general-product-cover-selection.md) gives a rational semiample Chern-zero selector preserving all null curves when the target has a finite abelian or K3-product cover. Its small-resolution cover criterion also applies when the smooth small resolution acquires positive irregularity after a finite étale cover. The example below still prevents replacing this argument by a general movable-pullback assertion.

## Result

The singular-curve annihilator does not suffice to preserve movability under a smooth crepant resolution. There is a projective strict canonical Calabi–Yau threefold \(Y\), smooth away from one point, a smooth projective crepant resolution \(f:X\to Y\), and a big movable rational Cartier divisor \(D\) such that

\[
\operatorname{Sing}(Y)=\{p\},\qquad
\sigma_E(f^*D)=\frac12,
\qquad c_Y(D)=82,
\tag{1}
\]

where \(E\simeq\mathbb P^2\) is the exceptional divisor. An integral multiple makes \(D\) Cartier. Since there are no singular curves, the annihilator condition is automatic. Thus even the constrained version of “a movable divisor pulls back to a movable divisor” is false. The positive Chern value in (1) does not refute constrained Chern nonnegativity.

There is a complementary positive result. Suppose a canonical target \(Y\) admits a finite quasi-étale cover \(Z\to Y\), and \(Z\) admits a smooth projective **small** crepant resolution. On the singular-curve annihilator, the intrinsic Chern functional is nonnegative on the closed movable cone. Moreover, a movable class there with zero Chern pairing is nef on \(Y\). The cover is permitted to have isolated terminal singularities. This extends the preceding [smooth-cover result](general-canonical-null-selection.md#restricted-positivity-with-a-smooth-finite-cover).

## The projective configuration

Let \(B=\mathbb F_1=\operatorname{Bl}_p\mathbb P^2\). Write \(h\) for the pullback of a line and \(e\) for the exceptional curve, so

\[
h^2=1,\qquad he=0,\qquad e^2=-1,
\qquad K_B=-3h+e.
\tag{2}
\]

Take a smooth projective elliptic Calabi–Yau threefold \(\pi:X^-\to B\) with zero section \(E^-\simeq B\), for which the curve \(e\subset E^-\) admits a projective Atiyah flop. Such a compact configuration is described in [Diaconescu–Hua–Soibelman, *HOMFLY polynomials, stable pairs and motivic Donaldson–Thomas invariants*, §1.3, p. 527](https://archive.intlpress.com/site/pub/files/_fulltext/journals/cntp/2012/0006/0003/CNTP-2012-0006-0003-a001.pdf#page=11). Its local geometry is specified further in §4.3, p. 572. This is the existence input; the divisor and Chern calculations below are deductions from that configuration.

The section normal bundle is \(K_B\). The normal sequence for \(e\) has both end terms \(\mathcal O_{\mathbb P^1}(-1)\), and splits because \(H^1(\mathbb P^1,\mathcal O)=0\). Hence

\[
N_{e/X^-}\simeq\mathcal O(-1)^{\oplus2}.
\]

Let \(X^-\dashrightarrow X\) be the stated projective flop. The transformed section and the flopped curve satisfy

\[
E\simeq\mathbb P^2,\qquad
N_{E/X}\simeq\mathcal O_{\mathbb P^2}(-3),
\qquad
\Gamma\simeq\mathbb P^1,
\qquad E\Gamma=1.
\tag{3}
\]

The curve \(\Gamma\) is again a \((-1,-1)\)-curve and meets \(E\) transversely at one point. The cited compact construction has trivial canonical bundle; the elliptic-surface base is rational, and \(\pi_*\mathcal O_{X^-}=\mathcal O_B\), \(R^1\pi_*\mathcal O_{X^-}=K_B\) give \(H^1(\mathcal O_{X^-})=H^2(\mathcal O_{X^-})=0\). Smooth flops preserve these properties, so \(X\) belongs to the exact smooth class in the problem.

### Contracting the plane

There is a projective contraction of exactly \(E\). To see it directly, choose an ample integral divisor \(A\) on \(X\), with \(A|_E=\mathcal O_{\mathbb P^2}(k)\), and put

\[
Q=3A+kE.
\tag{4}
\]

Then \(Q|_E\) is numerically trivial. On every curve not contained in \(E\), its intersection is positive: \(A\) is ample and an effective Cartier divisor has nonnegative intersection with such a curve. Thus \(Q\) is nef. It is big because it is the sum of an ample class and an effective class. The basepoint-free theorem gives the projective contraction \(f:X\to Y\). Its contracted curves are exactly those in \(E\); all have the same numerical ray, so \(f\) is an elementary divisorial contraction and its target is \(\mathbb Q\)-factorial.

The target is smooth outside \(f(E)\), and the contraction is crepant. Equivalently, the local model is the contraction of the zero section of \(\mathcal O_{\mathbb P^2}(-3)\), yielding the scalar quotient \(\mathbb C^3/\mu_3\) of type \(\frac13(1,1,1)\). The toric neighborhood in the cited §4.3 supplies this local model. It is Gorenstein canonical. The invariant three-form and rationality of canonical singularities give \(K_Y\simeq\mathcal O_Y\) and \(H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0\).

## A movable target divisor

Set

\[
B_0=3h-2e\quad\text{on }B,
\qquad
M^- =\pi^*B_0,
\tag{5}
\]

and denote its strict transform on \(X\) by \(M\). The divisor \(B_0\) is ample and basepoint-free on \(\mathbb F_1\). Consequently \(M^-\) is free, and \(M\) is movable: a flop is an isomorphism in codimension one and introduces no fixed prime component into the transformed system.

The common blowup of the Atiyah flop gives

\[
M|_E=\mathcal O_{\mathbb P^2}(3),
\qquad M\Gamma=-2.
\tag{6}
\]

For example, away from the point \(E\cap\Gamma\), the restriction of the transformed system is the plane cubic system coming from \(|3h-2e|\). Its divisor class on the plane is \(3h\). The second equality is the sign reversal of \(M^-e=2\).

Define \(D=f_*M\), choosing the pushforward of an effective representative. It is rational Cartier because \(Y\) is \(\mathbb Q\)-factorial, and it is movable because the moving representatives of \(M\) push forward without acquiring a fixed prime. Since \(f^*D-M\) is supported on \(E\), equation (6) determines its coefficient:

\[
L:=f^*D=M+E.
\tag{7}
\]

This is an equality of rational divisor classes; it can be made a line-bundle equality after a common integral multiple. In particular,

\[
L|_E\equiv0,
\qquad L\Gamma=-1.
\tag{8}
\]

The target has no one-dimensional singular component. Therefore \(D\) lies in

\[
V_Y=\bigcap_{C\subset\operatorname{Sing}(Y),\ \dim C=1}C^\perp
=N^1(Y)_{\mathbb R}.
\tag{9}
\]

Numerical triviality of \(L\) on the exceptional plane does not make \(L\) movable.

## Exact exceptional asymptotic multiplicity

The strict transform of \(L\) on \(X^-\) is

\[
L^-=E^-+\pi^*B_0.
\tag{10}
\]

**Proposition.** Both \(L^-\) and \(L\) are big, and

\[
\sigma_{E^-}(L^-)=\sigma_E(L)=\frac12.
\tag{11}
\]

For the lower bound, let \(b_m\) be the multiplicity of \(E^-\) in a nonzero member of \(|mL^-|\). Remove that component and restrict to \(E^-\). The resulting section is nonzero there, and its divisor class is

\[
(m-b_m)K_B+mB_0
=3b_mh-(m+b_m)e.
\tag{12}
\]

An effective divisor \(ah-be\) on \(\mathbb F_1\) satisfies \(a\ge0\) and \(a-b\ge0\), because its effective cone is generated by \(e\) and \(h-e\). Applying this to (12) gives

\[
2b_m\ge m.
\tag{13}
\]

For the matching upper bound, put

\[
P^-=\frac12E^-+\pi^*B_0.
\tag{14}
\]

Its restriction to the zero section is \(\frac32(h-e)\), which is nef. On a curve outside the section, both terms have nonnegative intersection. Thus \(P^-\) is nef. The standard section intersections give

\[
(E^-)^3=8,
\qquad (E^-)^2\pi^*B_0=K_BB_0=-7,
\qquad E^-(\pi^*B_0)^2=B_0^2=5,
\]

and hence

\[
(P^-)^3=1-\frac{21}{4}+\frac{15}{2}
=\frac{13}{4}>0.
\tag{15}
\]

It is nef and big, so a sufficiently divisible multiple is basepoint-free. Since \(L^-=P^-+\frac12E^-\), there are effective multiples of \(L^-\) with exceptional multiplicity exactly \(m/2\): choose a member of the free multiple of \(P^-\) which does not contain \(E^-\). This also proves bigness of \(L^-\). Section spaces and divisorial orders are identified across the flop, proving (11) on \(X\). For a big class, this asymptotic order agrees with the numerical multiplicity \(\sigma\) used in the divisorial Zariski decomposition. One can also obtain the lower bound directly from its ample-perturbation definition: replacing \(L^-\) by \(L^-+\epsilon A\) changes the effective-cone inequality \(2b\ge1\) by \(O(\epsilon)\), and then \(\epsilon\to0\). The definition and basic properties are recorded in [Lehmann, *The movable cone via intersections*, §2.1](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/movcone.pdf).

Thus the failure persists asymptotically. It is stronger than the observation that every section in one degree vanishes on the exceptional plane.

## Chern degree and the limit of the obstruction

On \(X^-\), adjunction gives

\[
c_2(X^-)E^-=e(B)-K_B^2=4-8=-4.
\tag{16}
\]

For the vertical divisor \(\pi^*B_0\),

\[
c_2(X^-)\pi^*B_0=12(-K_B)B_0=84.
\tag{17}
\]

One can obtain (17) by taking a smooth general curve in a sufficiently large multiple of \(|B_0|\). Its inverse image is a smooth elliptic surface of canonical square zero and holomorphic Euler characteristic \((-K_B)\) times the curve class, by the elliptic Leray formula. Surface Noether and adjunction then give (17) after dividing by that multiple.

The ordinary Atiyah-flop formulas, with \(e\) on the initial side, are

\[
c_2(X)L=c_2(X^-)L^-+2L^-e,
\qquad
L^3=(L^-)^3-(L^-e)^3.
\tag{18}
\]

They are the single \((-1,-1)\)-curve specialization of [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, §1, (1.1)](https://arxiv.org/pdf/alg-geom/9707008). Here \(L^-e=-1+2=1\), so

\[
c_Y(D)=c_2(X)L=-4+84+2=82,
\qquad
D^3=L^3=(8-21+15)-1=1.
\tag{19}
\]

In particular, the example does not contradict Chern nonnegativity on \(\overline{\operatorname{Mov}}(Y)\cap V_Y\). It disproves the proposed way of proving that statement by ordinary crepant pullback. The obstruction is a negative curve through an isolated canonical point, which is not detected by intersecting divisors with the one-dimensional singular locus.

## Positivity through a small resolution of a cover

Continue with the general canonical-target notation from [the preceding note](general-canonical-null-selection.md#the-intrinsic-riemannroch-functional): \(Y\) has a smooth crepant Calabi–Yau resolution, \(c_Y\) is its intrinsic Cartier Riemann–Roch functional, and \(V_Y\) annihilates its singular curves. Assume that there is a diagram

\[
\widetilde Z\overset{h}{\longrightarrow}Z
\overset{\pi}{\longrightarrow}Y,
\tag{20}
\]

where \(\pi\) is finite quasi-étale and \(h\) is a smooth projective small crepant resolution. No vanishing-irregularity hypothesis is imposed on \(\widetilde Z\).

**Theorem.** For every real class

\[
D\in\overline{\operatorname{Mov}}(Y)\cap V_Y,
\]

one has \(c_Y(D)\ge0\). If \(c_Y(D)=0\), then \(D\) is nef on \(Y\).

Finite pullback preserves movability. The small morphism \(h\) has no exceptional prime divisor, so the pullback of a movable rational Cartier class on \(Z\) is movable on \(\widetilde Z\) as well. Taking limits gives

\[
\widetilde D=h^*\pi^*D
\in\overline{\operatorname{Mov}}(\widetilde Z).
\tag{21}
\]

Because the resolution is small, \(Z\) is smooth in codimension two. Its orbifold Chern functional is the ordinary resolution functional. The finite orbifold projection formula and the singular-curve correction, which vanishes on \(V_Y\), give

\[
c_2(\widetilde Z)\widetilde D
=\widehat c_2(Z)\pi^*D
=(\deg\pi)\widehat c_2(Y)D
=(\deg\pi)c_Y(D).
\tag{22}
\]

The finite projection formula is [Graf–Kirschner, *Finite quotients of three-dimensional complex tori*, Proposition 5.6](https://arxiv.org/pdf/1701.04749); the correction on \(Y\) is the previously established [singular-curve identity](general-canonical-null-selection.md#the-singular-curve-correction).

The smooth movable Chern theorem makes the left side of (22) nonnegative. In the equality case, the [smooth Chern-zero movable theorem](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef) makes \(\widetilde D\) nef. Its proof by smooth directed flops and Chern descent requires \(K\equiv0\), not strictness. Nefness descends under the surjective projective morphism \(\pi h\), so \(D\) is nef on \(Y\). This proves the theorem.

In particular, under this cover hypothesis a nonzero rational movable class in the descended Chern-null rational envelope already gives a nonzero rational nef class on \(Y\), and its crepant pullback is nef on the original smooth source. The difficulty is still obtaining such a rational movable class and establishing the cover hypothesis in the unrestricted case.

## Remaining continuation

The exact exceptional coefficient (11) shows why singular-curve annihilation does not repair arbitrary crepant pullback. A proof of general orbifold movable Chern positivity must retain or control these exceptional coefficients instead of setting them to zero. The example is fibered before the birational operations and supplies no counterexample to deformation finiteness.

The finite-cover theorem gives both positivity and a Chern-zero nef endpoint, but the required cover with a small smooth crepant resolution has not been constructed for an arbitrary canonical target produced by null-divisor contraction. General positivity on the annihilator, rational extraction from the descended envelope, and the tangent-envelope branch remain unresolved.

Continuation on 2026-10-27: [the universal-cluster compensation theorem](general-canonical-escape-cost.md) proves orbifold Chern nonnegativity on the whole closed movable cone of every quotient starting target in the stated crepant setup. It therefore proves intrinsic Chern nonnegativity on the retained singular-curve annihilator without a finite-cover hypothesis. It does not make the original pullback movable or prove equality-to-nef for arbitrary quotient geometry. The [single-fiber certificate](general-single-fiber-chern-selection.md) also covers disjoint nonplane isolated point fibers, including nonquotient ones, and their disjoint union with the established conic sector on that annihilator.
