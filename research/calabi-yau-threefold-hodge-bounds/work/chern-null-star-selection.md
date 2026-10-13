# Chern-null selection in a small star

Date: 2026-10-14. Status: new deduction, pending independent review.

## Result

The star reduction previously assumed that the nef class was already trivial on every incident prime. For a Chern-null class on a smooth Calabi–Yau threefold, almost all primes in a star satisfy this automatically once the small ray is active. The only remaining surface degree is four after the flop.

Let \(X\) be a smooth strict projective Calabi–Yau threefold, \(S\) an actual small extremal ray, and \(E_1,\ldots,E_p\), \(p\geq2\), incident primitive type-III primes satisfying the two-edge hypothesis of [normal star reduction](normal-star-reduction.md). Let \(D\neq0\) be nef, with

\[
DS=0,
\qquad c_2(X)D=0.
\tag{1}
\]

**Selection theorem.** Flop \(S\), and write \(F_i=E_i^+\). Every \(F_i\) of degree eight or nine is numerically trivial for \(D^+\). Therefore it can be included in the actual rank-decreasing contraction while preserving the nef class, without assuming \(DR_i=0\) beforehand.

If \(D^3=0\) and some \(F_i\) is not \(D^+\)-trivial, then

\[
F_i^3=4,
\qquad
\nu(D)=2,
\qquad
(m,q_i,E_i^3)=(1,2,3).
\tag{2}
\]

In particular, if \(\nu(D)=1\), all the primes in the star are \(D\)-trivial and the full rank drop \(p\) preserves \(D\). This numerical-dimension-one statement in fact holds on a canonical model without a Chern assumption, by the final lemma below.

## Negative Chern prime

The following boundary version uses the same nef correction as the [type-II Chern budget](type-ii-chern-budget.md#positive-cost). The new application is to the transformed star and to a Chern-null nef class, with normal Du Val surfaces allowed.

**Lemma.** Let \(F\) be a prime on a smooth projective \(K\)-trivial threefold, with one-dimensional ambient restriction image and \(-F|_F\) ample. If \(D\) is nef, \(c_2(X)D=0\), and \(c_2(X)F<0\), then \(D|_F\equiv0\).

**Proof.** Suppose the restriction is nonzero. The rank-one restriction image and nefness give a real \(a>0\) with

\[
D|_F\equiv-aF|_F.
\]

The divisor \(L=D+aF\) is nef. It is trivial on every curve of \(F\), while on every curve outside \(F\) both \(D\) and the effective Cartier divisor \(F\) have nonnegative intersection. Miyaoka nonnegativity, extended from ample to nef classes by continuity, gives \(c_2(X)L\geq0\). But

\[
c_2(X)L=a\,c_2(X)F<0,
\]

a contradiction. ∎

No contraction, smoothing, abundance theorem, or assumption on \(D^3\) is needed in this lemma. The needed positivity is the smooth case of [Graf–Kirschner, Proposition 6.9, pp. 905–906](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=25), followed by approximation of nef classes by ample classes. Its role here is to test the new nef class \(D+aF\), not merely \(D\) itself.

For a normal Du Val del Pezzo divisor \(F\), adjunction and the divisor exact sequence give

\[
F^3=K_F^2=d,
\qquad
\chi(\mathcal O_F)=1,
\qquad
c_2(X)F=12-2d.
\tag{3}
\]

For clarity, (3) follows from threefold Riemann–Roch and \(\chi(\mathcal O_X)=0\):

\[
1=\chi(\mathcal O_F)
=\frac{F^3}{6}+\frac{c_2(X)F}{12}.
\]

Thus degrees eight and nine have Chern pairings \(-4\) and \(-6\), respectively, and fall under the lemma.

## Application to the star

The actual star flop preserves nefness of \(D\), because \(DS=0\). Its Chern correction is a multiple of \(DS\), hence

\[
c_2(X^+)D^+=0.
\]

The transformed primes are pairwise disjoint normal Du Val del Pezzo surfaces with rank-one ambient curve images. Their possible degrees are four, eight, and nine. Applying the lemma to every degree-eight or degree-nine prime proves the first assertion.

These selected primes can be contracted simultaneously by the explicit nef divisor construction in [normal star reduction](normal-star-reduction.md#actual-contraction). Since \(D^+\) is trivial on them, the contraction descends \(D^+\) and preserves its Hessian rank. For the original primes, the common-resolution pullback comparison also gives \(D|_{E_i}\equiv0\) whenever \(D^+|_{F_i}\equiv0\).

If \(D^+\) is nontrivial on one of the remaining degree-four primes, its restriction is a positive multiple of \(-K_{F_i}\). Consequently

\[
(D^+)^2F_i>0.
\]

When \((D^+)^3=0\), this forces numerical dimension two. The star degree table gives the unique original row in (2). In particular, the total flop coefficient is \(m=1\). Every other incident prime then belongs either to the same cubic-surface row or to the degree-eight original row; primes in the latter row become degree-nine surfaces and are \(D\)-trivial.

There is no claim that a degree-four prime is itself \(D\)-trivial. Its Chern pairing is \(+4\), so the nef perturbation used in the lemma yields no contradiction.

## One incident prime in numerical dimension one

The automatic restriction in numerical dimension one does not need a second incident prime.

**Lemma.** Let \(Y\) be projective, \(\mathbf Q\)-factorial and canonical, with \(K_Y\sim0\). Let \(S\) be an actual primitive small ray, and \(E\) an actual primitive divisorial prime contracted to a curve, with

\[
ES<0,
\qquad
\overline{\operatorname{NE}}(Y,E)=\operatorname{cone}(R,S).
\]

If \(D\) is nef, \(\nu(D)=1\), and \(DS=0\), then \(D|_E\equiv0\).

**Proof.** Choose positive curve generators \(f\) of \(R\) and \(\eta\) of \(S\). The surface restriction argument from [canonical star reduction](canonical-star-reduction.md#incident-form) gives

\[
q_E=A f\otimes f+B(f\otimes\eta+\eta\otimes f).
\tag{4}
\]

Let \(L\) be the pullback of an ample divisor from the actual small-contraction target. Its restriction to \(E\) has positive square: the small contraction is birational on the surface \(E\), so its image is a surface and \(L^2E>0\). Moreover \(L\eta=0\) and \(Lf>0\). Equation (4) therefore gives

\[
A=\frac{L^2E}{(Lf)^2}>0.
\]

Since \(D^2\equiv0\) and \(D\eta=0\),

\[
0=D^2E=A(Df)^2.
\]

Hence \(Df=0\), and the two-edge condition proves that \(D\) is trivial on every curve of \(E\). ∎

This lemma identifies more eligible divisor support for a \(D\)-trivial birational reduction. It does not itself turn a one-prime configuration into the one-flop rank-one contraction supplied by the star theorem.

## Degree-four boundary

The residual degree-four case has an exact section-theoretic formulation in [degree-four critical restriction](degree-four-critical-restriction.md). For rational \(D\), write \(D|_F\equiv-aK_F\), \(a>0\), and \(L=D+aF\). Then

\[
L^3=4a^3,
\qquad c_2(X)L=4a.
\]

For divisible \(m\), with \(r=ma\in\mathbf Z\), the restriction map

\[
H^0(X,mL)\longrightarrow H^0(rF,\mathcal O_{rF}(mL))
\]

has source and target of the same dimension \((2r^3+r)/3\), and kernel \(H^0(X,mD)\). Thus this calculation supplies no dimension surplus forcing a section. Singularity of one such restriction map would give nonvanishing and then the usual effective-nef abundance conclusion; invertibility for every divisible \(m\) is the precise remaining possibility in this reduction.

The comparison uses the actual infinitesimal neighbourhood \(rF\). It does not assume that the big nef class \(L\) contracts exactly \(F\), and it does not replace a contraction by a smoothing through which \(D\) has not descended.
