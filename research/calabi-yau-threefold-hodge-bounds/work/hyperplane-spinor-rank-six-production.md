# Hyperplane spinor rank-six production

Date: 2026-10-16. Status: new deductions pending independent mathematical review. This note proves genuine rank-six production above a sharp Chern-number threshold, with no condition on the vertex scheme. It leaves the elimination or bounding of an arbitrary fixed vertex curve open.

Continuation, 2026-10-22: [rank-eight-quadric-ruling-obstruction.md](rank-eight-quadric-ruling-obstruction.md) supplies a different general threshold, $c_2H\ge58$ and $h^0(H)\ge8$, for a relation of rank at most eight. Any rank-one target with Hodge sum greater than $1596$ satisfies those conditions for every very ample polarization. Exact rank and a clean vertex projection are not automatic; the follow-up controls specified six-quadric embeddings and proves that high powers cannot give such embeddings at all. The genuine rank-six result below retains its sharper, different hypothesis.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with

\[
\operatorname{Pic}(X)=\mathbb Z[H],
\qquad H\text{ primitive and very ample}.
\]

Use the complete embedding, and write

\[
d=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2d+c}{12}.
\tag{1}
\]

Then

\[
\boxed{c-d>48\quad\Longrightarrow\quad
\text{a genuine rank-six quadric contains }X.}
\tag{2}
\]

The strict inequality is necessary for this universal statement. A smooth \((2,4)\) complete intersection in \(\mathbb P^5\), taken on a rank-five quadric cone and avoiding its vertex, has \((d,c)=(8,56)\) and no rank-six containing quadric.

In particular, in the remaining Chern branch,

\[
\boxed{c\ge2d,\ d>48\quad\Longrightarrow\quad
\text{a genuine rank-six quadric contains }X.}
\tag{3}
\]

This closes the distinction between rank-at-most-six existence and genuine rank-six existence in that large-degree branch. It does not control the vertex of the quadric produced.

The main new input is a hyperplane restriction inequality. For any rank-five or rank-six containing quadric, let \(E,F\) be its reflexive spinor hulls. If both have exactly four sections, then

\[
\boxed{c-d+3s\le48,}
\tag{4}
\]

where \(s\ge0\) is the \(H\)-degree of the one-dimensional cycle of either canonical cokernel. Thus \(c\ge2d\) gives \(d+3s\le48\). This allows arbitrary nonreduced curve structure, curve-plus-point schemes and isolated singularities of the two hulls. No local freeness, lci, reducedness or projection-dimension hypothesis is imposed.

## Canonical sheaf setup

The standard spinor construction used in the [regeneration theorem](global-section-quadric-regeneration.md) gives rank-two reflexive sheaves with

\[
\det E=\det F=\mathcal O_X(H),
\qquad E^*\simeq E(-H),\qquad F^*\simeq F(-H),
\tag{5}
\]

and canonical image sheaves \(E',F'\) fitting into

\[
0\longrightarrow F^*\longrightarrow\mathcal O_X^4
\longrightarrow E'\longrightarrow0,
\qquad E'\subset E,
\]

\[
0\longrightarrow E^*\longrightarrow\mathcal O_X^4
\longrightarrow F'\longrightarrow0,
\qquad F'\subset F.
\tag{6}
\]

These kernel identifications extend across the vertex: the kernels are reflexive and agree with the spinor kernels outside a subset of codimension at least two.

The five or six nonvertex coordinate sections have no common divisor. Indeed, every effective divisor in \(|H|\) is integral, by primitivity and \(\operatorname{Pic}(X)=\mathbb Z[H]\). A common divisor would make all those sections proportional. Hence the canonical cokernels

\[
Q_E=E/E',\qquad Q_F=F/F'
\tag{7}
\]

have support of dimension at most one.

The accepted stability argument does not require a projection dimension: a nonzero dual section would place the generic Plücker image in a Schubert plane, contradicting the five or six independent nonvertex coordinates. Thus

\[
H^0(E^*)=H^0(F^*)=0,
\tag{8}
\]

the four canonical sections of each image are independent, and both hulls are stable. The stability itself will only be needed when invoking regeneration.

Write

\[
\alpha=c_2(E)H,\qquad \beta=c_2(F)H.
\]

Taking the degree-two Chern character in either sequence (6), including its cokernel in the hull, gives

\[
\operatorname{ch}_2(Q_E)=\operatorname{ch}_2(Q_F)
=H^2-c_2(E)-c_2(F).
\tag{9}
\]

For a coherent sheaf supported in dimension at most one on a smooth threefold, this Chern-character component is its effective one-dimensional cycle, with the generic module lengths as coefficients. Put

\[
s=H\operatorname{ch}_2(Q_E)=H\operatorname{ch}_2(Q_F)\ge0.
\]

Then

\[
\boxed{\alpha+\beta=d-s.}
\tag{10}
\]

The number \(s\) is defined by the cokernel cycle. For a reduced lci vertex curve it equals its usual \(H\)-degree. For an arbitrary vertex it need not equal the degree of its full Fitting scheme. Point-supported parts do not contribute to (9).

## Restriction to a canonical surface

Let

\[
n=h^0(E),\quad m=h^0(F),\quad
u=h^0(E')-4,\quad v=h^0(F')-4.
\tag{11}
\]

Thus \(n,m\ge4\), \(0\le u\le n-4\), and \(0\le v\le m-4\). Strictness and (6)–(8) give the exact numerical identities

\[
h^1(E^*)=v,\qquad h^1(F^*)=u.
\tag{12}
\]

For example, \(H^1(\mathcal O_X)=0\) makes \(H^1(E^*)\) the cokernel of the injective canonical map \(\mathbb C^4\to H^0(F')\).

Choose a general smooth \(S\in|H|\) avoiding the finite singular loci of both reflexive hulls. Then

\[
K_S=H|_S,\qquad q(S)=0,\qquad p_g(S)=r-1,
\qquad \chi(\mathcal O_S)=r.
\tag{13}
\]

The restrictions \(E_S=E|_S\) and \(F_S=F|_S\) are vector bundles with determinant \(K_S\). By (5), their restriction sequences are

\[
0\longrightarrow E^*\longrightarrow E\longrightarrow E_S\longrightarrow0,
\qquad
0\longrightarrow F^*\longrightarrow F\longrightarrow F_S\longrightarrow0.
\tag{14}
\]

Consequently

\[
h^0(E_S)\le n+v,\qquad h^0(F_S)\le m+u.
\tag{15}
\]

The rank-two determinant identities on \(S\) give

\[
E_S^*\otimes K_S\simeq E_S,
\qquad F_S^*\otimes K_S\simeq F_S.
\]

Serre duality therefore yields \(h^2(E_S)=h^0(E_S)\), and likewise for \(F_S\). Surface Riemann–Roch now gives

\[
2r-\alpha=\chi(S,E_S)
=2h^0(E_S)-h^1(E_S)\le2(n+v),
\]

\[
2r-\beta\le2(m+u).
\tag{16}
\]

Adding these and using (1) and (10) proves the unrestricted section estimate

\[
\boxed{c-d+3s\le6(n+m+u+v).}
\tag{17}
\]

It is unnecessary to restrict the original evaluation complex to \(S\); no vanishing of its possible Tor terms is used. Only the two individual hull restriction sequences (14) enter the proof.

If both hulls have exactly four sections, then their image sheaves also have exactly four sections. Thus \(n=m=4\) and \(u=v=0\), giving (4). Equivalently, (12) makes both dual first cohomology groups vanish; (14) then gives exactly four sections on each surface restriction, and (16) reads \(\alpha,\beta\ge2r-8\).

More generally, with total hull section excess \(e=(n-4)+(m-4)\), (17) gives

\[
\boxed{c\ge2d\quad\Longrightarrow\quad d+3s\le48+12e.}
\tag{18}
\]

When both canonical image sheaves are known to have four sections, \(u=v=0\) improves the right side to \(48+6e\). Thus a bound on total hull section excess bounds the degree for arbitrary vertex schemes, without first bounding their isolated reflexive defects.

## Exact low-rank count

Put \(I_2=H^0(\mathbb P^{r-1},\mathcal I_X(2))\). Kodaira vanishing and Riemann–Roch give

\[
h^0(X,2H)=d+2r,
\qquad
\dim I_2\ge\binom{r+1}{2}-d-2r.
\tag{19}
\]

This inequality does not assume quadratic normality. A failure of surjectivity of ambient quadratic sections only increases \(\dim I_2\).

In the projective space of all quadratic forms on an \(r\)-dimensional vector space, the locus \(\Sigma_6\) of forms of rank at most six has codimension

\[
\frac{(r-6)(r-5)}2.
\]

The projective dimension theorem, as in the accepted [low-rank calculation](primitive-low-rank-quadric-bound.md#existence-of-low-rank-quadrics), therefore gives

\[
\dim\bigl(\mathbb P(I_2)\cap\Sigma_6\bigr)
\ge4r-d-16
=\frac{c-d-48}{3}.
\tag{20}
\]

Here \(c-d>48\) implies \(r>4\). For \(r=5\), \(\Sigma_6\) is the whole ambient space and (20) follows directly from (19), with codimension zero. For \(r\ge6\), it is the usual symmetric determinantal codimension calculation.

For completeness, primitivity excludes every rank-at-most-four nonzero quadric through \(X\). A rank-four relation can be written \(s_1s_2=s_3s_4\) with four independent sections. Every divisor \((s_i=0)\) is integral, so equality of these sums of prime divisors forces the factors to pair up. The resulting proportional sections contradict independence. The rank-three form \(s_1s_2=s_3^2\) has the same contradiction. Rank one or two is impossible on an integral nondegenerate \(X\). Thus every quadric supplied by (20) has rank five or six.

Suppose \(c-d>48\), and take one such quadric. If it has rank six, (2) is proved. If it has rank five and both hulls have four sections, (4) contradicts \(c-d>48\), since \(s\ge0\). Hence one hull has at least five sections. It is stable by the accepted argument recalled above. The [five-section regeneration lemma](global-section-quadric-regeneration.md#five-sections-produce-six-independent-determinants) then supplies a four-dimensional section space with six independent determinants. Their Plücker relation is a genuine rank-six quadric through \(X\). This proves (2), and \(c\ge2d\), \(d>48\) implies (3).

The production step uses neither the dimension of the old projection image nor any hypothesis on its vertex. In particular it does not assume that the low-rank intersection in (20) already has a rank-six general point.

## Sharp boundary example

Let \(Q\subset\mathbb P^5\) be a rank-five quadric, with its unique vertex point \(p\). Choose a general quartic hypersurface \(T\) avoiding \(p\), and set

\[
X=Q\cap T.
\tag{21}
\]

Bertini on the smooth locus of \(Q\) gives a smooth threefold. It is a complete intersection of degrees two and four, so adjunction gives \(K_X=\mathcal O_X\), and the complete-intersection cohomology gives strictness. One can choose \(T\) smooth; Lefschetz applied first to \(T\subset\mathbb P^5\), then to its smooth ample quadric section \(X\), gives \(\operatorname{Pic}(X)=\mathbb Z[H]\). Its hyperplane embedding is complete.

Its degree and Chern class are

\[
d=2\cdot4=8,
\qquad
c(T_X)=\frac{(1+H)^6}{(1+2H)(1+4H)},
\qquad c_2(X)=7H^2.
\]

Thus

\[
(d,c,r)=(8,56,6),\qquad c-d=48.
\tag{22}
\]

The homogeneous ideal is generated by its quadratic and quartic equations. Its degree-two part is one-dimensional, generated by the rank-five equation of \(Q\). There is therefore no rank-six quadric through \(X\). This elementary smooth example shows that the strict inequality in (2) cannot be replaced by \(c-d\ge48\). No new deformation-family classification is asserted.

## Remaining obstruction

The former requirement of producing genuine rank six is now removed whenever \(c\ge2d\) and \(d>48\). The no-extra-section estimate is also independent of all vertex regularity assumptions: restricting away from the finite hull singularities avoids the three-dimensional local Ext correction terms.

The new quadric can still have a fixed evaluation curve. A fifth section produces six independent determinants, but it need not be nonzero on every component of a cokernel, and point-supported quotient sections may leave every curve component fixed. Inequality (18) only bounds the degree after the total section excess is bounded; it does not provide such a bound.

Accordingly the remaining global problem in this branch is the geometry of the genuine rank-six vertex, especially arbitrary nonreduced fixed curves and curve-plus-point structures. The finite-vertex theorem and the integral lci curve theorem remain accepted inputs; neither is reproved here. The original absolute Hodge-sum proposition is still unresolved.
