# Intersection certificate at a coalesced scalar fiber

Date: 2026-10-27. Status: a finite intersection certificate for the isolated adjacent-target problem, an automatic supported-square theorem for every effective relatively anti-nef point cycle, and an exact interpretation of the horizontal ancestral charge by primary-ideal contact. A one-ordinary-flop comparison cannot directly contract its new flopping curve to a point on the adjacent canonical target. The general multistep charge inequality remains unproved. The deductions await independent mathematical review.

## Result

Use the scalar-source first wall and the absolute decomposition from [adjacent scalar compensation](general-scalar-adjacent-compensation.md):

\[
Y\longrightarrow Z\longleftarrow Y^+,
\qquad
f:X\longrightarrow Y^+,
\qquad
L^+=f^*B=P^++M.
\tag{CI1}
\]

Here \(Y\) has only smooth points or isolated scalar \(\frac13(1,1,1)\) points, \(Y^+\) is \(\mathbb Q\)-factorial, and \(M=N_\sigma(L^+)\) is the absolute negative part. In this note assume that \(Y^+\) has only isolated singularities. Choose a smooth crepant model prepared over \(Y^+\), so that \(P^+\) is \(f\)-nef. Then

\[
M\ge0,\qquad -M\text{ is }f\text{-nef}.
\tag{CI2}
\]

Let \(E_1,\ldots,E_s\) be all exceptional primes of \(f\), and let \(Q=Q_3\) be the fixed effective ancestral curve correction on this model. Put

\[
\mathcal C_f=
\left\{F=\sum_i a_iE_i:\ a_i\ge0,\ -F\text{ is }f\text{-nef}\right\}.
\tag{CI3}
\]

The following statements do not require that the exceptional primes be normal or disjoint.

* Every \(F\in\mathcal C_f\) satisfies \(FA^2\ge0\) for every real divisor \(A\) supported on the exceptional primes. Thus the supported-square condition is automatic on the entire prepared point-cycle cone, not only on actual negative parts.
* The cone \(\mathcal C_f\) is rational polyhedral. If \(G_1,\ldots,G_t\) generate its extremal rays, the sufficient charge condition \(QF\le0\) on all of \(\mathcal C_f\) is equivalent to the finite set of inequalities \(QG_j\le0\).
* For rational \(F\in\mathcal C_f\), a sufficiently divisible multiple gives a point-supported ideal \(I=f_*\mathcal O_X(-mF)\) with \(I\mathcal O_X=\mathcal O_X(-mF)\). The horizontal part of \(QF\) is exactly the weighted contact of this ideal with the wall curves, as in (CI11) below.

If the finite charge condition holds on a model preparing the given absolute \(M\), then the adjacent-target compensation formula proves \(\widehat c_2(Y^+)B\ge0\). The finite relative preparation list makes this a finite collection of cone tests for a fixed adjacent target. No sign for these tests is established here from scalar ancestry alone.

## The supported square from a surface section

**Lemma.** Let \(f:X\to V\) be a projective smooth crepant resolution of a canonical threefold whose singularities are isolated. If \(F\ge0\) is an exceptional real divisor and \(-F\) is \(f\)-nef, then

\[
\boxed{FA^2\ge0}
\tag{CI4}
\]

for every real exceptional divisor \(A\).

**Proof.** First take rational \(F\), and work over an affine neighborhood of one singular point. Relative basepoint-freeness makes \(\mathcal O_X(-mF)\) generated over \(V\) for a sufficiently divisible \(m\). This is the same relative generation used in [the positive-cube argument](general-crepant-extraction-compensation.md#strict-cube-on-the-real-anti-nef-exceptional-cone): the morphism is birational and \(K_X\equiv_V0\).

Write

\[
I=f_*\mathcal O_X(-mF)\subseteq\mathcal O_V,
\qquad
I\mathcal O_X=\mathcal O_X(-mF).
\tag{CI5}
\]

Choose finitely many local generators of \(I\). Their pullbacks generate the indicated line bundle. A general linear combination \(g\) therefore has

\[
\operatorname{div}(f^*g)=mF+S,
\tag{CI6}
\]

where \(S\) is smooth near the compact exceptional fiber and contains no exceptional prime. Bertini on \(V_{\mathrm{reg}}\) makes \(T=\{g=0\}\) smooth away from the distinguished point. The canonical threefold \(V\) is Cohen–Macaulay, so its Cartier surface \(T\) is Cohen–Macaulay as well. Its possible singular locus is zero-dimensional; Serre's criterion makes it normal. Consequently \(S\to T\) is a resolution near that point.

The restriction \(A|_S\) is a real divisor supported on curves exceptional for \(S\to T\). Their intersection matrix is negative definite, by [Mumford's surface intersection theorem, Section I](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1961a--TopSingSurface-NumDam.pdf#page=2). Hence

\[
(A|_S)^2\le0.
\]

The principal divisor in (CI6) has zero intersection with the compact cycle \(A^2\). Thus

\[
-mFA^2=SA^2=(A|_S)^2\le0,
\]

which proves (CI4) for rational \(F\). The argument applies separately over each point fiber; the different fibers are disjoint.

The [finite relative-model theorem](general-crepant-extraction-compensation.md#a-finite-collection-of-relative-preparation-models) makes the cone of effective anti-nef exceptional cycles rational polyhedral. Every real member is a limit of rational members. Intersection continuity proves (CI4) for real \(F\). \(\square\)

In matrix form the conclusion is

\[
\boxed{(FE_iE_j)_{i,j}\succeq0\quad(F\in\mathcal C_f).}
\tag{CI7}
\]

For rational \(F\), the proof also identifies the matrix kernel: on a chosen general surface section it consists precisely of the supported combinations whose restriction is zero as an exceptional curve class. The matrix need not be positive definite. The separate strict-cube theorem still gives \(F^3>0\) for every nonzero \(F\in\mathcal C_f\).

Thus, once an isolated point fiber has been relatively prepared, imposing the known supported-square inequalities does not further shrink its anti-nef cone. The fact that \(M\) is an absolute negative part must supply information beyond those inequalities if it is to control the remaining wall charge.

## The horizontal charge is ideal contact

Split the actual effective cycle into

\[
Q=Q_{\mathrm v}+Q_{\mathrm h},
\tag{CI8}
\]

where \(Q_{\mathrm v}\) consists of curves contracted by \(f\), and every component of \(Q_{\mathrm h}\) maps onto a curve on \(Y^+\). Since the exceptional divisors map to isolated points, no component of \(Q_{\mathrm h}\) is contained in their support. For every \(F\in\mathcal C_f\),

\[
Q_{\mathrm v}F\le0,
\qquad
Q_{\mathrm h}F\ge0.
\tag{CI9}
\]

The second inequality is ordinary effective-divisor intersection with a curve not contained in that divisor. It has a more precise interpretation.

Take rational \(F\), choose \(m,I\) as in (CI5), and let \(\widetilde\Gamma\) be the normalization of a component \(\Gamma\) of \(Q_{\mathrm h}\). Pulling the equality of ideals in (CI5) to this normalization gives

\[
I\mathcal O_{\widetilde\Gamma}
=\mathcal O_{\widetilde\Gamma}
\bigl(-m\,F|_{\widetilde\Gamma}\bigr).
\]

The zero divisor is supported at the finitely many contacts with the point fibers. Therefore

\[
\boxed{
F\Gamma=
\frac1m\operatorname{length}
\left(\mathcal O_{\widetilde\Gamma}/
I\mathcal O_{\widetilde\Gamma}\right).
}
\tag{CI10}
\]

Here the length is the sum over all normalization branches and contact points. This retains singular and tangential curve contacts. A horizontal curve maps birationally onto its image because its generic point lies in the smooth locus of the isolated target, so the same normalization can be used downstairs.

Writing \(Q_{\mathrm h}=\sum_\Gamma q_\Gamma\Gamma\) and \(v_F=-Q_{\mathrm v}F\ge0\), the exact formula is

\[
\boxed{
QF=
\frac1m\sum_\Gamma q_\Gamma
\operatorname{length}
\left(\mathcal O_{\widetilde\Gamma}/
I\mathcal O_{\widetilde\Gamma}\right)
-v_F.
}
\tag{CI11}
\]

For an isolated target the ADE term vanishes, and the first-wall identity is

\[
Q L^+=15\gamma_g(B)>0.
\tag{CI12}
\]

The vertical part pairs trivially with \(L^+=f^*B\). Hence \(Q_{\mathrm h}\ne0\), and (CI12) measures the \(B\)-degrees of its image curves. In contrast, (CI11) measures orders of an absolute point ideal along those curves. Relative ampleness of \(B\) fixes the former sign; it does not bound the latter orders.

## A finite numerical certificate

Because \(Y^+\) is \(\mathbb Q\)-factorial, the exceptional divisor span maps isomorphically onto \(N^1(X/Y^+)\). Indeed, subtracting the pullback of the \(\mathbb Q\)-Cartier pushforward of any Cartier divisor leaves an exceptional divisor. An exceptional divisor numerically trivial over \(Y^+\) is zero by the negativity lemma applied to both signs.

Under this identification every relative nef class has the form \(-F\) for a unique \(F\in\mathcal C_f\): the negativity lemma makes an exceptional relatively nef divisor nonpositive. Thus

\[
\mathcal C_f=-\operatorname{Nef}(X/Y^+)
\tag{CI13}
\]

in the exceptional coordinates. Let \(G_1,\ldots,G_t\) be rational generators of this cone. Then

\[
\boxed{
QF\le0\ \text{for every }F\in\mathcal C_f
\quad\Longleftrightarrow\quad
QG_j\le0\ \text{for every }j.
}
\tag{CI14}
\]

There is an equivalent curve-cone formulation. Define \(\pi_f(Q)\in N_1(X/Y^+)\) by the exceptional pairings

\[
E_i\cdot\pi_f(Q)=E_iQ\qquad(1\le i\le s).
\tag{CI15}
\]

The isomorphism above makes this relative numerical class well defined and unique. It is a projection defined by these pairings, not the actual vertical subcycle \(Q_{\mathrm v}\). Duality of the relative nef and curve cones gives

\[
\boxed{
\text{(CI14)}
\quad\Longleftrightarrow\quad
\pi_f(Q)\in\overline{\operatorname{NE}}(X/Y^+).
}
\tag{CI16}
\]

Although \(Q\) is effective on \(X\), its projection in (CI15) need not be effective on the relative curve cone. Horizontal contact in (CI11) is exactly what can obstruct (CI16).

For the actual prepared \(M\), the established adjacent-target identity reads

\[
15\widehat c_2(Y^+)B
=C_3^++H_3-QM,
\qquad C_3^+,H_3\ge0.
\tag{CI17}
\]

Therefore (CI14) is a sufficient target-positivity certificate. There are only finitely many prepared models over the fixed \(Y^+\). Repeating (CI14) with the corresponding ancestral cycle on each model gives a finite sufficient test for all such absolute classes. Its numerical signs have not been established for arbitrary coalescing scalar ancestry.

Conversely, the hypothetical isolated-target equality failure in the [real first-wall comparison](general-scalar-adjacent-compensation.md#consequence-for-a-real-scalar-equality-limit) has a coefficient limit \(M_\infty\in\mathcal C_f\) satisfying

\[
QM_\infty\ge15\gamma_g(D_0^+)>0.
\tag{CI18}
\]

It would therefore force a positive extremal-ray value \(QG_j>0\), or equivalently

\[
\pi_f(Q)\notin\overline{\operatorname{NE}}(X/Y^+).
\tag{CI19}
\]

This is a necessary numerical obstruction on one of the finitely many prepared point-fiber models, stronger than merely recording that the absolute fixed part is nonzero.

## What the point ideal does not bound

Every rational ray generator \(G_j\) in (CI14) is realized by an ideal as in (CI5). At any point over which it is nonzero, that ideal is primary to the maximal ideal. Its powers satisfy

\[
I^k\mathcal O_X=\mathcal O_X(-kmG_j).
\tag{CI20}
\]

Thus \(kG_j\) remains effective and anti-nef, has the automatic supported-square sign, and has positive cube. The horizontal contact lengths in (CI11) scale exactly by \(k\). If \(QG_j>0\), its complete pairing \(Q(kG_j)=kQG_j\) is unbounded as well.

These are actual primary ideals and their actual pullback divisors on the fixed exceptional geometry. Hence fixed ancestry, relative generation, the supported-square condition and positivity of the exceptional cube cannot by themselves bound the contact term. One must either prove the finite signs (CI14), or use additional information coupling the absolute section ideal to \(B\) and to the transport budget in (CI17).

This does not assert that \(kG_j\) is the absolute negative part of the pullback of one fixed \(B\), or that it occurs as an absolute negative part on a compact Calabi–Yau threefold. That global realization is precisely additional information absent from the local point-cycle conditions.

The relative divisor \(R\) remains distinct throughout:

\[
L^{\mathrm{str}}=L^++R,
\qquad N^{\mathrm{str}}=R+M.
\tag{CI21}
\]

Identifying \(R\) does not identify the ideal in (CI5) for \(M\). Even a sign established on one relative cycle would not certify all extremal rays of a multiprime cone. No replacement of \(R+M\) by \(R\), and no bound for the actual \(M\) from finiteness of the local model list, is used here.

## A restriction on a one-flop comparison

There is one precise restriction on the abstract bridge construction in which an ordinary flop turns two disjoint planes into two intersecting \(\mathbb F_1\) surfaces.

Suppose the entire comparison of the chosen smooth crepant models is a single ordinary flop with curves \(C,C^+\), the old curve is not contained in any old exceptional plane, and

\[
LC<0.
\]

Then \(f(C^+)\) on the adjacent target cannot be a point. Otherwise \(L^+C^+=0\), and (CI21) together with ordinary-flop degree reversal would give

\[
RC^+=L^{\mathrm{str}}C^+=-LC>0.
\tag{CI22}
\]

On the other hand write \(R=\sum_i r_iE_i^+\), with \(r_i\ge0\). Effectivity and the noncontainment of the old curve give \(E_iC\ge0\), while flop degree reversal gives \(E_i^+C^+=-E_iC\). Hence

\[
RC^+=-\sum_i r_iE_iC\le0,
\tag{CI23}
\]

a contradiction.

Thus contractibility of the intersecting surfaces alone does not realize that one-step selected-wall diagram. This argument does not exclude a multistep comparison in which later flops change the curve incidence and degrees. The general isolated coalescence problem, and the missing coupling in (CI17), remain open.
